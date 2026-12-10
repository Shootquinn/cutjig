"""Step 12.6.3 back-cap lane (The Loftsman): geometry definition of the back-cap parts, pure python.

backcap(p) -> dict, p = common.load_params(). Frame z_F (M3): z_F 0 = cup aft face = drill flange underside, +Z aft (up), r radial, theta from +X.
Per part id of the PARTS registry (tests/test_topend.py docstring): closed revolve profile as (r, z_F) points, counter-clockwise in the
(r right, z up) half-plane (signed area > 0, material on the left of each directed edge, outward normal on the right), arc list (empty: every
edge is a line), feature list (holes, pockets: count, PCD or position, diameter, depth or through, z_F), dowel and pin positions, and the stack order.

Profile corner points: research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json (BC, LO 4) with the 12.6 changes: rod clearance bore
D20.5 through the aft wall and the aft PTFE washer (Detail 12.6), flange bolts on PCD 221.0 into M6 nuts in radial pockets (LR2 F1), aft and bottom
shims deleted (DN 32 (g)), PETG.

te_ keys are read through key(); a missing key falls back to the Detail 12.6 value with a printed "FALLBACK <key>" line. Keys read: KEYS_READ.
Run: python build_parts/te_geo_backcap.py   (writes results/topend/geometry_samples_backcap.json, top-level key "backcap")
"""
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from build_parts import common  # noqa: E402

OUT = ROOT / "results" / "topend" / "geometry_samples_backcap.json"
SECTION = "research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json"

# Detail 12.6 / LR2 / BC values, used only when the te_ key is absent (FALLBACK)
DETAIL = {
    "te_backcap.length": 128.5, "te_backcap.od": 236.0, "te_backcap.upper_wall_r": [103.0, 118.0],
    "te_backcap.bolt_pcd": 221.0, "te_backcap.bolt_n": 12, "te_backcap.bolt_theta0": 0.0,
    "te_backcap.nut_z": -25.0, "te_backcap.nut_pocket": [10.2, 5.4], "te_backcap.bolt_hole_d": 6.6,
    "te_backcap.dowel_barrel_d": 4.0, "te_backcap.dowel_barrel_l": 45.0, "te_backcap.dowel_barrel_hole_depth": 45.0,
    "te_backcap.dowel_barrel_z": -123.5, "te_backcap.dowel_barrel_theta": [30.0, 90.0, 150.0, 210.0, 270.0, 330.0],
    "te_backcap.dowel_ring_pin_d": 4.0, "te_backcap.dowel_ring_pin_l": 12.0, "te_backcap.dowel_ring_pin_hole_depth": 12.0,
    "te_backcap.ring_pin_z": [-80.3, -48.2], "te_backcap.ring_pin_theta": [90.0, 210.0, 330.0], "te_backcap.ptfe_t": 2.0,
    "te_rod.af": 16.0, "te_rod.clear_bore_d": 20.5,
    "te_flange.z_mount": 0.0, "te_flange.t": 12.0, "te_flange.bolt_cbore": [11.0, 6.0],
    "te_fast.flange_bolt_l": 40.0, "te_fast.m6_nut": [10.0, 5.2],
    "te_psru.spider_in_z": [-26.2, -14.2], "te_psru.spider_out_z": [-114.3, -102.3],
    "te_backcap.lower_wall_r": [110.0, 118.0], "te_backcap.shoulder_z": -40.2, "te_backcap.aft_t": 12.0,
    "te_backcap.plate_t": 12.0, "te_backcap.plate_floor_t": 2.0, "te_backcap.plate_bore_d": 141.0, "te_backcap.socket_d": 152.6,
    "te_backcap.socket_depth": 10.0, "te_backcap.spacer_r": [103.0, 110.0], "te_backcap.spacer_lower_z": [-116.5, -88.3],
    "te_backcap.spacer_mid_z": [-72.3, -56.2], "te_backcap.ptfe_aft_d": [20.5, 60.0], "te_backcap.ptfe_bottom_d": [152.6, 168.0],
    "te_backcap.bolt_hole_z_bottom": -34.4, "te_backcap.nut_pocket_r_in": 104.611027, "te_backcap.wall_min": 1.2,
}
KEYS_READ = tuple(DETAIL)

# Values with no te_ key: PSRU-lane ring bands (held for the spacers, step12.6.3_key_proposals_psru.md contract note) and the M6 pitch
PSRU_HELD = {"ring_out_z": [-88.3, -72.3], "ring_in_z": [-56.2, -40.2], "ring_od_r": 110.0}
M6_PITCH = 1.0

_fallbacks = []


def key(p, k):
    """te_ (or named) key value; Detail 12.6 value with a printed FALLBACK line when the key is absent or null."""
    try:
        v = common.get(p, k)
        if v is not None:
            return v
    except KeyError:
        pass
    print(f"FALLBACK {k} = {DETAIL[k]}")
    _fallbacks.append(k)
    return DETAIL[k]


def area(poly):
    return 0.5 * sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))


def r3(x):
    return round(x, 4)


def _faces(poly):
    """Face class of each profile edge after the revolve: plane (z const annulus) or cylinder (r const); outward normal side."""
    out = []
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        if abs(a[1] - b[1]) < 1e-9:
            cls = f"plane z_F {r3(a[1])} annulus r {r3(min(a[0], b[0]))} to {r3(max(a[0], b[0]))}"
            n = "+Z" if b[0] < a[0] else "-Z"
        elif abs(a[0] - b[0]) < 1e-9:
            cls = f"cylinder r {r3(a[0])} z_F {r3(min(a[1], b[1]))} to {r3(max(a[1], b[1]))}"
            n = "+r (OD)" if b[1] > a[1] else "-r (bore)"
        else:
            cls, n = "cone", "n/a"
        out.append({"edge": [a, b], "face": cls, "normal": n})
    return out


def backcap(p):
    del _fallbacks[:]
    L = key(p, "te_backcap.length")
    od = key(p, "te_backcap.od")
    ro = od / 2.0
    up_in, up_out = key(p, "te_backcap.upper_wall_r")
    pcd = key(p, "te_backcap.bolt_pcd")
    rb = pcd / 2.0
    nb = int(key(p, "te_backcap.bolt_n"))
    th0 = key(p, "te_backcap.bolt_theta0")
    nut_top = key(p, "te_backcap.nut_z")
    pk_af, pk_h = key(p, "te_backcap.nut_pocket")
    bh_d = key(p, "te_backcap.bolt_hole_d")
    db_d = key(p, "te_backcap.dowel_barrel_d")
    db_l = key(p, "te_backcap.dowel_barrel_l")
    db_depth = key(p, "te_backcap.dowel_barrel_hole_depth")
    db_z = key(p, "te_backcap.dowel_barrel_z")
    db_th = key(p, "te_backcap.dowel_barrel_theta")
    rp_d = key(p, "te_backcap.dowel_ring_pin_d")
    rp_l = key(p, "te_backcap.dowel_ring_pin_l")
    rp_depth = key(p, "te_backcap.dowel_ring_pin_hole_depth")
    rp_z = key(p, "te_backcap.ring_pin_z")
    rp_th = key(p, "te_backcap.ring_pin_theta")
    ptfe_t = key(p, "te_backcap.ptfe_t")
    af = key(p, "te_rod.af")
    rod_bore = key(p, "te_rod.clear_bore_d")
    z0 = key(p, "te_flange.z_mount")
    fl_t = key(p, "te_flange.t")
    cb_d, cb_depth = key(p, "te_flange.bolt_cbore")
    bolt_l = key(p, "te_fast.flange_bolt_l")
    nut_s, nut_m = key(p, "te_fast.m6_nut")
    sp_in = key(p, "te_psru.spider_in_z")
    sp_out = key(p, "te_psru.spider_out_z")
    wall_min = key(p, "te_backcap.wall_min")
    lo_in = key(p, "te_backcap.lower_wall_r")[0]
    zs = key(p, "te_backcap.shoulder_z")
    aft_t = key(p, "te_backcap.aft_t")
    plate_t = key(p, "te_backcap.plate_t")
    floor_t = key(p, "te_backcap.plate_floor_t")
    plate_bore_r = key(p, "te_backcap.plate_bore_d") / 2.0
    socket_r = key(p, "te_backcap.socket_d") / 2.0
    socket_depth = key(p, "te_backcap.socket_depth")
    s_in, s_out = key(p, "te_backcap.spacer_r")
    sl = key(p, "te_backcap.spacer_lower_z")
    sm = key(p, "te_backcap.spacer_mid_z")
    pa_in, pa_out = [d / 2.0 for d in key(p, "te_backcap.ptfe_aft_d")]
    pb_in, pb_out = [d / 2.0 for d in key(p, "te_backcap.ptfe_bottom_d")]
    z_bh_lo = key(p, "te_backcap.bolt_hole_z_bottom")
    pk_r_in = key(p, "te_backcap.nut_pocket_r_in")

    rr = rod_bore / 2.0
    z_aft = z0 - aft_t                         # aft wall underside -12.0
    z_bot = z0 - L                                   # cup rim and plate bottom -128.5
    z_pl = z_bot + plate_t                     # plate top -116.5
    z_sock = z_pl - floor_t              # socket floor underside -118.5
    ro_lo, ro_hi = PSRU_HELD["ring_out_z"]
    ri_lo, ri_hi = PSRU_HELD["ring_in_z"]

    # ---------------------------------------------------------------- revolve profiles, CCW in (r, z_F)
    prof = {
        "te_backcap_cup": [[lo_in, z_bot], [ro, z_bot], [ro, z0], [rr, z0], [rr, z_aft], [up_in, z_aft], [up_in, zs], [lo_in, zs]],
        "te_backcap_plate": [[socket_r, z_bot], [lo_in, z_bot], [lo_in, z_pl], [plate_bore_r, z_pl],
                             [plate_bore_r, z_sock], [socket_r, z_sock]],
        "te_ring_spacer_lower": [[s_in, sl[0]], [s_out, sl[0]], [s_out, sl[1]], [s_in, sl[1]]],
        "te_ring_spacer_mid": [[s_in, sm[0]], [s_out, sm[0]], [s_out, sm[1]], [s_in, sm[1]]],
        "te_ptfe_washer#aft": [[pa_in, sp_in[1]], [pa_out, sp_in[1]], [pa_out, sp_in[1] + ptfe_t], [pa_in, sp_in[1] + ptfe_t]],
        "te_ptfe_washer#bottom": [[pb_in, z_pl], [pb_out, z_pl], [pb_out, z_pl + ptfe_t], [pb_in, z_pl + ptfe_t]],
    }
    prof = {k: [[r3(a), r3(b)] for a, b in v] for k, v in prof.items()}

    # ---------------------------------------------------------------- features
    bolt_th = [th0 + 360.0 * i / nb for i in range(nb)]
    z_pk_lo = nut_top - pk_h                            # pocket floor (print roof) -30.4
    head_under = z0 + fl_t - cb_depth                   # bolt head underside 6.0
    tip = head_under - bolt_l
    db_r_in = ro - db_depth
    cup_feat = [
        {"feature": "bore", "name": "rod clearance bore", "count": 1, "position": "axis", "d": rod_bore, "depth": "through aft wall",
         "z_F": [z_aft, z0], "tag": "DECLARED (te_rod.clear_bore_d; Detail 12.6)"},
        {"feature": "bore", "name": "upper bore D206", "count": 1, "position": "axis", "d": 2 * up_in, "depth": f"z_F {zs} to {z_aft}",
         "z_F": [zs, z_aft], "tag": "DECLARED (BC; te_backcap.upper_wall_r)"},
        {"feature": "bore", "name": "lower bore D220", "count": 1, "position": "axis", "d": 2 * lo_in, "depth": f"z_F {z_bot} to {zs}",
         "z_F": [z_bot, zs], "tag": "DECLARED (BC)"},
        {"feature": "bolt hole", "count": nb, "pcd": pcd, "theta_deg": bolt_th, "d": bh_d, "axis": "z", "depth": "blind from the aft face",
         "z_F": [r3(z_bh_lo), z0], "tag": "DECLARED (LR2 F1; te_backcap.bolt_hole_d); bottom te_backcap.bolt_hole_z_bottom"},
        {"feature": "nut pocket", "count": nb, "pcd": pcd, "theta_deg": bolt_th, "form": "radial slot, width = A/F, opens at the cup OD, inner end half hex about the bolt axis, corners radial",
         "af": pk_af, "height": pk_h, "r": [r3(pk_r_in), ro], "z_F": [r3(z_pk_lo), nut_top],
         "bearing_face": f"roof z_F {nut_top} (nut top bears up on it)", "tag": "DECLARED (LR2 F1; te_backcap.nut_z, nut_pocket); inner corner te_backcap.nut_pocket_r_in"},
        {"feature": "dowel hole", "name": "ring pin hole", "count": len(rp_th) * len(rp_z), "theta_deg": rp_th, "z_F": rp_z, "d": rp_d, "axis": "radial",
         "r": [r3(ro - rp_depth), ro], "depth": f"through the cup wall r {ro} to {lo_in}, continues {r3(lo_in - (ro - rp_depth))} into the ring OD (PSRU lane)",
         "tag": "DECLARED (BC; LO 4; te_backcap.ring_pin_*)"},
        {"feature": "dowel hole", "name": "barrel dowel hole", "count": len(db_th), "theta_deg": db_th, "z_F": db_z, "d": db_d, "axis": "radial",
         "r": [r3(db_r_in), ro], "depth": f"through the cup wall r {ro} to {lo_in}; continues through te_backcap_plate and the barrel wall to r {r3(db_r_in)}",
         "tag": "DECLARED (HO Joints; BC; te_backcap.dowel_barrel_*)"},
    ]
    plate_feat = [
        {"feature": "bore", "name": "floor bore D141", "count": 1, "position": "axis", "d": 2 * plate_bore_r, "depth": "through floor",
         "z_F": [z_sock, z_pl], "tag": "DECLARED (BC)"},
        {"feature": "bore", "name": "barrel socket D152.6", "count": 1, "position": "axis", "d": 2 * socket_r, "depth": r3(z_sock - z_bot),
         "z_F": [z_bot, z_sock], "tag": "DECLARED (BC; R7 barrel OD 152.40 + bond 0.10 a side)"},
        {"feature": "dowel hole", "name": "barrel dowel hole", "count": len(db_th), "theta_deg": db_th, "z_F": db_z, "d": db_d, "axis": "radial",
         "r": [socket_r, lo_in], "depth": "through the socket wall", "tag": "DECLARED (BC)"},
    ]
    feats = {"te_backcap_cup": cup_feat, "te_backcap_plate": plate_feat, "te_ring_spacer_lower": [], "te_ring_spacer_mid": [],
             "te_ptfe_washer#aft": [], "te_ptfe_washer#bottom": []}

    meta = {
        "te_backcap_cup": ("PETG", "print, aft face (z_F 0) on the bed; round part, whole (HR)"),
        "te_backcap_plate": ("PETG", "print, top face (z_F -116.5) on the bed, socket opening up"),
        "te_ring_spacer_lower": ("PETG", "print flat"),
        "te_ring_spacer_mid": ("PETG", "print flat"),
        "te_ptfe_washer#aft": ("PTFE", "cut from sheet on hand (DN 32 (f))"),
        "te_ptfe_washer#bottom": ("PTFE", "cut from sheet on hand (DN 32 (f))"),
    }
    parts = {}
    for pid, poly in prof.items():
        parts[pid] = {"part": pid.split("#")[0], "instance": pid.split("#")[1] if "#" in pid else "0", "material": meta[pid][0], "make": meta[pid][1],
                      "profile": poly, "closed": True, "arcs": [], "signed_area": r3(area(poly)), "faces": _faces(poly), "features": feats[pid],
                      "z_F": [min(q[1] for q in poly), max(q[1] for q in poly)], "r": [min(q[0] for q in poly), max(q[0] for q in poly)]}

    # ---------------------------------------------------------------- dowels and pins (bought steel)
    dowels = {
        "te_dowel_barrel": [{"theta_deg": t, "z_F": db_z, "axis": "radial", "d": db_d, "l": db_l, "r": [r3(ro - db_l), ro],
                             "through": ["te_backcap_cup", "te_backcap_plate", "outer barrel (R14)"]} for t in db_th],
        "te_dowel_ring_pin": [{"theta_deg": t, "z_F": z, "axis": "radial", "d": rp_d, "l": rp_l, "r": [r3(ro - rp_l), ro],
                               "through": ["te_backcap_cup", "te_ring_out" if ro_lo < z < ro_hi else "te_ring_in"]} for z in rp_z for t in rp_th],
    }
    bolts = {"flange_bolt": {"count": nb, "pcd": pcd, "theta_deg": bolt_th, "size": "M6", "l": bolt_l, "head_underside_z_F": r3(head_under),
                             "tip_z_F": r3(tip), "nut_z_F": [r3(nut_top - nut_m), nut_top], "thread_past_nut": r3(nut_top - nut_m - tip),
                             "tip_to_hole_bottom": r3(tip - z_bh_lo)}}

    # ---------------------------------------------------------------- stack (z ascending) and mates
    stack = [
        {"member": "te_backcap_plate", "z_F": [z_bot, z_pl], "r": [plate_bore_r, lo_in]},
        {"member": "te_ring_spacer_lower", "z_F": sl, "r": [s_in, s_out]},
        {"member": "te_ptfe_washer#bottom", "z_F": [z_pl, z_pl + ptfe_t], "r": [pb_in, pb_out]},
        {"member": "te_spider_out (PSRU lane)", "z_F": sp_out, "r": "lane psru"},
        {"member": "te_ring_out (PSRU lane)", "z_F": [ro_lo, ro_hi], "r": "lane psru"},
        {"member": "te_ring_spacer_mid", "z_F": sm, "r": [s_in, s_out]},
        {"member": "te_ring_in (PSRU lane)", "z_F": [ri_lo, ri_hi], "r": "lane psru"},
        {"member": "te_spider_in (PSRU lane)", "z_F": sp_in, "r": "lane psru"},
        {"member": "te_ptfe_washer#aft", "z_F": [sp_in[1], sp_in[1] + ptfe_t], "r": [pa_in, pa_out]},
        {"member": "te_backcap_cup", "z_F": [z_bot, z0], "r": [rr, ro]},
    ]
    mates = [
        ("cup aft face / te_drill_flange underside", z0, key(p, "te_flange.z_mount"), "z", 0.0),
        ("cup rim / plate bottom", z_bot, prof["te_backcap_plate"][0][1], "z", 0.0),
        ("cup bore D220 / plate OD", lo_in, max(q[0] for q in prof["te_backcap_plate"]), "r", 0.0),
        ("cup bore D220 / spacer OD", lo_in, s_out, "r", 0.0),
        ("cup bore D220 / ring OD (PSRU)", lo_in, PSRU_HELD["ring_od_r"], "r", 0.0),
        ("plate top / lower spacer bottom", z_pl, prof["te_ring_spacer_lower"][0][1], "z", 0.0),
        ("plate top / bottom PTFE underside", z_pl, prof["te_ptfe_washer#bottom"][0][1], "z", 0.0),
        ("lower spacer top / output ring bottom", prof["te_ring_spacer_lower"][2][1], ro_lo, "z", 0.0),
        ("output ring top / mid spacer bottom", ro_hi, prof["te_ring_spacer_mid"][0][1], "z", 0.0),
        ("mid spacer top / input ring bottom", prof["te_ring_spacer_mid"][2][1], ri_lo, "z", 0.0),
        ("input ring top / cup shoulder", ri_hi, zs, "z", 0.0),
        ("input spider top / aft PTFE underside", sp_in[1], prof["te_ptfe_washer#aft"][0][1], "z", 0.0),
        ("aft PTFE top to aft wall underside (shim deleted, running gap)", prof["te_ptfe_washer#aft"][2][1], z_aft, "z", 0.2),
        ("bottom PTFE top to output spider underside (shim deleted, running gap)", prof["te_ptfe_washer#bottom"][2][1], sp_out[0], "z", 0.2),
        ("barrel top end / socket floor underside (R14)", z_sock, z_bot + socket_depth, "z", 0.0),
    ]
    mates = [{"pair": n, "a": r3(a), "b": r3(b), "axis": ax, "gap": r3(b - a) if ax == "z" else r3(a - b), "gap_declared": g} for n, a, b, ax, g in mates]

    return {
        "frame": "z_F: 0 = cup aft face, +Z aft (up); r radial; theta from +X",
        "section_source": SECTION, "keys_read": list(KEYS_READ), "fallbacks": list(_fallbacks), "wall_min": wall_min,
        "wall_min_source": "te_backcap.wall_min",
        "rod": {"af": af, "corner_d": r3(af / math.cos(math.radians(30))), "clear_bore_d": rod_bore,
                "radial_clear": r3(rr - af / math.cos(math.radians(30)) / 2.0)},
        "parts": parts, "dowels": dowels, "bolts": bolts, "stack": stack, "mates": mates,
        "stack_extent": [z_bot, z0], "length": L,
        "orientation": "profiles CCW in (r right, z up); revolve about +z_F; outward normal on the right of each directed edge",
    }


if __name__ == "__main__":
    geo = backcap(common.load_params())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"backcap": geo}, indent=1))
    print(f"wrote {OUT.relative_to(ROOT).as_posix()}; parts {sorted(geo['parts'])}; fallbacks {geo['fallbacks']}")
