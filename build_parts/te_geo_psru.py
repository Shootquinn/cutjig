"""Step 12.6.3 PSRU lane (The Loftsman). Pure python, no FreeCAD.

psru(p) returns the dict tests/test_topend.py s3 reads (TE-G6, TE-G7): "members" keyed by the PG member labels
(z, tip_r, root_r, hand and the full definition), "stages" {"in", "out"} with "centre", plus "sun_shaft", "seat", "mesh".
write_samples() writes results/topend/geometry_samples_psru.json: top-level "psru" (helix samples per PG member, TE-G6) and
PSRU entries under "members" (flank points in z_F at the drawn instance, names "psru_*", TE-B15). No "sentinel" key: the bevel
lane writes it and te_geometry.write_samples() refuses a top-level clash.
Definition: research/quinn/cr_scratch/step12.6.3_loftsman_geometry_psru.md. Frame z_F, +Z aft (up); x_F, y_F = STEP x, y.

Helical gears per LO 3: m_t 2.000, beta 21.5, m_n = m_t cos(beta), alpha_n 20, x 0; transverse alpha_t = atan(tan alpha_n / cos beta).
Per-member tip_r, root_r, toothed band and hand from PG (MEASURED). Lead = pi z m_t / tan(beta); hand R: sense +1 (tooth angle rises
with z), hand L: sense -1. Sections are the transverse involute profile turned by sense 360 (z - z_ref) / lead; ruled segments between
section planes at segment twist <= 2 acos(1 - 0.005 / r_max), r_max = max(tip_r, root_r) (LO 3 rule on the outermost flank radius).
Planet phase (LO 3): psi_k = theta_k + pi + pi / z_p + (theta_k - phi_s) z_s / z_p  (mod 2 pi / z_p); ring space phase from each planet,
equal for every k when (z_s + z_r) / n is an integer.

Every value is read through k(p, key). A key absent (or null) in params.yaml returns the value in FALLBACK and prints
"FALLBACK <key>". KEYS_READ lists every key read.
"""
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from build_parts import common  # noqa: E402

OUT = ROOT / "results" / "topend" / "geometry_samples_psru.json"
PG = ROOT / "research" / "quinn" / "cr_scratch" / "step12.1a_intake" / "psru_gears.json"
SEAT_PROBE = "research/quinn/cr_scratch/step12.6.3_psru/sun_seat_probe.json"

# key: (Detail / proposal value, tag, basis).  BC = step12.1b_engineer_back_cap.md; LO = step12.6.0_loftsman_review.md;
# LR2 = step12.6.0_loftsman_materials_r2.md; PG = step12.1a_intake/psru_gears.json; KP = step12.6.3_key_proposals_psru.md
FALLBACK = {
    "te_psru.m_t": (2.0, "DECLARED", "LO 3"),
    "te_psru.beta": (21.5, "DECLARED", "LO 3; MAT correction 2"),
    "te_psru.alpha_n": (20.0, "DECLARED", "LO 3"),
    "te_psru.x": (0.0, "DECLARED", "LO 3, profile shift 0 (KP)"),
    "te_psru.backlash": (0.30, "ASSUMED", "KP: circular, transverse at the reference circle, per mesh; each member thinned by half"),
    "te_psru.z_sun_in": (60, "MEASURED", "PG"),
    "te_psru.z_planet_in": (20, "MEASURED", "PG"),
    "te_psru.z_ring_in": (100, "MEASURED", "PG"),
    "te_psru.n_in": (5, "MEASURED", "PG"),
    "te_psru.z_sun_out": (20, "MEASURED", "PG"),
    "te_psru.z_planet_out": (40, "MEASURED", "PG"),
    "te_psru.z_ring_out": (100, "MEASURED", "PG"),
    "te_psru.n_out": (3, "MEASURED", "PG"),
    "te_psru.centre_in": (80.0, "DERIVED", "m_t (z_s + z_p) / 2"),
    "te_psru.centre_out": (60.0, "DERIVED", "m_t (z_s + z_p) / 2"),
    "te_psru.planet_theta_in": ([90.0, 162.0, 234.0, 306.0, 18.0], "MEASURED", "KP: PG centres, order (a) to (e)"),
    "te_psru.planet_theta_out": ([30.0, 150.0, 270.0], "MEASURED", "KP: PG centres, order (a) to (c)"),
    "te_psru.step_to_zF": (-100.535, "DERIVED", "KP: BC stack, output sun hub bottom STEP -0.765 at z_F -101.30"),
    "te_psru.tool_ext": (1.0, "DECLARED", "KP: section span past each face end (LO 1 practice)"),
    "te_psru.root_fillet": (0.465, "DECLARED", "KP: 0.25 m_n"),
    "te_psru.spider_out_z": ([-114.3, -102.3], "DECLARED", "BC"),
    "te_psru.ring_out_z": ([-88.30, -72.30], "DECLARED", "Topologist KP: output ring band; band of every output-stage tooth set"),
    "te_psru.ring_in_z": ([-56.20, -40.20], "DECLARED", "Topologist KP: input ring band; band of every input-stage tooth set"),
    "te_psru.ring_od": (220.0, "DECLARED", "BC; Topologist KP"),
    "te_psru.blank_ext_r": (0.5, "DECLARED", "Topologist KP: external face blank at tip_r + 0.5"),
    "te_psru.seam_theta": (0.0, "DECLARED", "Topologist KP: revolve seam angle"),
    "te_psru.carrier_nut_z": (-107.30, "DECLARED", "Topologist KP (cross-review PSRU 1)"),
    "te_sun.tie_screw": ([5.0, 50.0], "DECLARED", "KP: ISO 4762 M5 x 50, head under the te_spider_out throat"),
    "te_sun.tie_nut_z": (-63.95, "DECLARED", "Topologist r2: nut centre, pocket z_F -66.45 to -61.25"),
    "te_sun.tie_nut": ([8.0, 5.0], "DECLARED", "DIN 985 M5 nylon-insert nut s, h (Topologist r2)"),
    "te_sun.tie_hole_d": (5.5, "DECLARED", "KP r2: screw clearance in te_sun_shaft"),
    "te_sun.tie_throat": ([6.0, -107.30], "DECLARED", "KP: te_spider_out throat bore d, throat underside z_F"),
    "te_sun.tie_counterbore_d": (13.0, "DECLARED", "KP: te_spider_out counterbore for head and PTFE washer"),
    "te_sun.tie_ptfe": ([5.5, 12.0, 1.0], "ASSUMED", "KP: PTFE washer ID, OD, t between head and throat; sheet on hand"),
    "te_psru.spider_in_z": ([-26.2, -14.2], "DECLARED", "BC"),
    "te_psru.carrier_r": ([30.0, 92.0], "DECLARED", "LR2 F4"),
    "te_psru.carrier_z": ([-71.1, -66.1], "DECLARED", "LR2 F4"),
    "te_psru.post_d": (16.0, "DECLARED", "LR2 F4"),
    "te_psru.post_r": (80.0, "DECLARED", "LR2 F4"),
    "te_psru.post_theta": ([90.0, 210.0, 330.0], "DECLARED", "LR2 F4"),
    "te_psru.pin_out_d": (20.0, "DECLARED", "Detail 12.6"),
    "te_psru.pin_in_d": (16.0, "DECLARED", "Detail 12.6"),
    "te_sun.seat_angle": (90.0, "MEASURED", "PSRU source STEP, included; " + SEAT_PROBE),
    "te_sun.seat_d": (25.0, "MEASURED", "PSRU source STEP, output spider bore at its top face; " + SEAT_PROBE),
    "te_sun.seat_z": (-102.30, "MEASURED", "PSRU source STEP, output spider top -1.7651 + step_to_zF; " + SEAT_PROBE),
    "te_sun.seat_nose": (2.5, "DECLARED", "KP: male cone length below seat_z"),
    "te_sun.seat_depth": (3.0, "DECLARED", "KP: female countersink depth below seat_z"),
    "te_sun.hub_bottom_z": (-101.30, "MEASURED", "PG out sun z[0] + step_to_zF (BC)"),
    "te_sun.waist_d": (52.0, "DECLARED", "KP: waist D52 from z_F -72.00 (0.30 over the output planet tops) to the input sun; D32 neck -72.30 to -72.00"),
    "te_sun.socket_floor": (-51.33, "DERIVED", "Detail 12.6"),
    "te_sun.socket_top_z": (-27.2, "DECLARED", "Detail 12.6 (BC)"),
    "te_sun.socket_af": (16.0, "DERIVED", "te_rod.af"),
    "te_sun.clear_d": (19.5, "DECLARED", "Detail 12.6"),
    "te_sun.clear_z_top": (-19.2, "DECLARED", "BC"),
    "te_sun.journal_top_d": (25.0, "DECLARED", "Detail 12.6"),
}
KEYS_READ = []
FALLBACK_USED = []


def k(p, key):
    if key not in KEYS_READ:
        KEYS_READ.append(key)
    try:
        v = common.get(p, key)
    except KeyError:
        v = None
    if v is None:
        if key not in FALLBACK_USED:
            FALLBACK_USED.append(key)
            print(f"FALLBACK {key} = {FALLBACK[key][0]} ({FALLBACK[key][1]}, {FALLBACK[key][2]})")
        return FALLBACK[key][0]
    return v


def inv(a):
    return math.tan(a) - a


def pg():
    return json.loads(PG.read_text(encoding="utf-8"))


ROLE = {"sun": "z_sun", "planet": "z_planet", "ring": "z_ring"}


def _label_info(label):
    """'out planet 40 (a)' -> ('out', 'planet', 'a'); 'in sun 60' -> ('in', 'sun', None)."""
    w = label.split()
    return w[0], w[1], (label[label.index("(") + 1] if "(" in label else None)


def _member_names(st, role, letter, theta):
    if role == "planet":
        return f"te_planet_{st}_{int(round(theta % 360)):03d}", f"psru_{st}_planet_{int(round(theta % 360)):03d}"
    if role == "sun":
        return "te_sun_shaft", f"psru_sun_{st}"
    return f"te_ring_{st}", f"psru_ring_{st}"


def _wrap(a, period):
    return a - period * math.floor(a / period + 0.5)


# ------------------------------------------------------------------ definition
def psru(p):
    src = pg()
    off = k(p, "te_psru.step_to_zF")
    mt, beta = k(p, "te_psru.m_t"), math.radians(k(p, "te_psru.beta"))
    an = math.radians(k(p, "te_psru.alpha_n"))
    at = math.atan(math.tan(an) / math.cos(beta))
    x = k(p, "te_psru.x")
    j = k(p, "te_psru.backlash")
    ext = k(p, "te_psru.tool_ext")
    stages = {}
    for st in ("in", "out"):
        zs, zp, zr, n = (k(p, f"te_psru.{a}_{st}") for a in ("z_sun", "z_planet", "z_ring", "n"))
        rb_ = k(p, f"te_psru.ring_{st}_z")
        z_ref = (rb_[0] + rb_[1]) / 2
        stages[st] = {"z_s": zs, "z_p": zp, "z_r": zr, "n": n, "centre": (zs + zp) * mt / 2, "centre_key": k(p, f"te_psru.centre_{st}"),
                      "theta_deg": list(k(p, f"te_psru.planet_theta_{st}")), "z_ref": z_ref, "sun_phase_deg": 0.0,
                      "carrier_ratio": zs / (zs + zr), "planet_spin_per_sun": zs / (zs + zr) - (1 - zs / (zs + zr)) * zs / zp}
    members = {}
    for label, s in src.items():
        st, role, letter = _label_info(label)
        S = stages[st]
        z = k(p, f"te_psru.{ROLE[role]}_{st}")
        hand = s["hand"]
        sense = 1 if hand == "R" else -1
        r = z * mt / 2
        rb = r * math.cos(at)
        lead = math.pi * z * mt / math.tan(beta)
        half_t = (math.pi * mt / 2 + 2 * x * mt * math.tan(at) - j / 2) / (2 * r)   # tooth (external) or space (ring) uses below
        if role == "ring":
            half_space = (math.pi * mt / 2 + j / 2) / (2 * r)
        theta = None
        if role == "planet":
            idx = "abcde".index(letter)
            theta = S["theta_deg"][idx]
            th = math.radians(theta)
            centre = [S["centre_key"] * math.cos(th), S["centre_key"] * math.sin(th)]
            psi = th + math.pi + math.pi / z + (th - math.radians(S["sun_phase_deg"])) * S["z_s"] / z
            phase = math.degrees(_wrap(psi, 2 * math.pi / z)) % (360.0 / z)
        else:
            centre = [0.0, 0.0]
            phase = S["sun_phase_deg"] if role == "sun" else None
        band = list(k(p, f"te_psru.ring_{st}_z"))   # snapped to the ring band (cross-review PSRU 4); PG parity within 0.01
        assert abs(band[0] - (s["teeth_z"][0] + off)) < 0.01 and abs(band[1] - (s["teeth_z"][1] + off)) < 0.01, label
        rmax = max(s["tip_r"], s["root_r"])
        lim = math.degrees(2 * math.acos(1 - 0.005 / rmax))
        span = band[1] - band[0] + 2 * ext
        total = 360.0 * span / lead
        nseg = max(1, math.ceil(total / lim - 1e-12))
        ends_z = [band[0] - ext + span * i / nseg for i in range(nseg + 1)]
        part, sample_name = _member_names(st, role, letter, theta if theta is not None else 0.0)
        # 12.6.6a: ring teeth are cut in te_psru_housing, so ring samples name that instance; "part" keeps the ring builder name (cutter source)
        m = {"z": z, "tip_r": s["tip_r"], "root_r": s["root_r"], "hand": hand, "stage": st, "role": role, "part": part,
             "instance": "te_psru_housing" if role == "ring" else part, "sample_name": sample_name, "centre_xy": centre, "theta_deg": theta, "r_ref": r, "r_base": rb,
             "alpha_t_deg": math.degrees(at), "lead": lead, "sense": sense, "z_ref": S["z_ref"], "band_z": band,
             "phase_deg": phase, "phase_kind": "space centre" if role == "ring" else "tooth centre",
             "half_angle_ref": half_space if role == "ring" else half_t,
             "segments": {"n": nseg, "twist_deg": total / nseg, "limit_deg": lim, "r_max": rmax, "ends_z": ends_z}}
        if role == "ring":
            m["blank"] = {"kind": "solid disc minus full-outline cutter", "disc_r": k(p, "te_psru.ring_od") / 2, "z": band,
                          "cutter": "one closed outline per section through all spaces (root lands r root_r, tip arcs r tip_r), ruled loft over ends_z",
                          "cutter_seam": "root-land midpoint beside space 0 (phase + 180 / z), twisting with the helix",
                          "ring_pin_holes": {"d": 4.0, "theta_deg": [90.0, 210.0, 330.0], "r": [k(p, "te_psru.ring_od") / 2 - 4.0, k(p, "te_psru.ring_od") / 2],
                                             "z": (band[0] + band[1]) / 2, "blind": True}}
        else:
            th_end = [((phase or 0.0) + sense * 360.0 * (zz - S["z_ref"]) / lead) for zz in band]
            m["blank"] = {"kind": "common with face blank", "r": s["tip_r"] + k(p, "te_psru.blank_ext_r"), "z": band,
                          "chamfer": {"size": 0.5, "cone_to_r": s["tip_r"] + k(p, "te_psru.blank_ext_r"),
                                      "seam_deg_at_band_ends": th_end, "about": "member's own axis"}}
        members[label] = m
    # ring phase from each planet; must agree for every k
    for st in ("in", "out"):
        S = stages[st]
        ring = members[f"{st} ring {S['z_r']}"]
        per = []
        for label, m in members.items():
            if m["stage"] != st or m["role"] != "planet":
                continue
            th = math.radians(m["theta_deg"])
            eps = _wrap(math.radians(m["phase_deg"]) - th, 2 * math.pi / m["z"])
            per.append(math.degrees(th + eps * m["z"] / S["z_r"]) % (360.0 / S["z_r"]))
        pitch = 360.0 / S["z_r"]
        spread = max(abs(_wrap(math.radians(a - per[0]), math.radians(pitch))) for a in per)
        ring["phase_deg"] = per[0]
        S["ring_phase_deg"] = per[0]
        S["ring_phase_spread_deg"] = math.degrees(spread)
        S["assembly_integer"] = (S["z_s"] + S["z_r"]) / S["n"]
    # checks a builder can read: tip lands, radial clearances
    for label, m in members.items():
        rb, ra = m["r_base"], m["tip_r"]
        if m["role"] == "ring":
            aa = math.acos(rb / ra)
            half_sp = m["half_angle_ref"] + inv(math.radians(m["alpha_t_deg"])) - inv(aa)
            m["tip_land"] = 2 * ra * (math.pi / m["z"] - half_sp)
        else:
            aa = math.acos(rb / ra)
            m["tip_land"] = 2 * ra * (m["half_angle_ref"] + inv(math.radians(m["alpha_t_deg"])) - inv(aa))
    mesh = []
    for st in ("in", "out"):
        S = stages[st]
        sun = members[f"{st} sun {S['z_s']}"]
        ring = members[f"{st} ring {S['z_r']}"]
        pl = next(m for m in members.values() if m["stage"] == st and m["role"] == "planet")
        c = S["centre"]
        mesh.append({"stage": st, "pair": "sun-planet", "kind": "external", "hands": [sun["hand"], pl["hand"]],
                     "hands_ok": sun["hand"] != pl["hand"], "centre": c,
                     "root_clear": [c - sun["tip_r"] - pl["root_r"], c - pl["tip_r"] - sun["root_r"]]})
        mesh.append({"stage": st, "pair": "planet-ring", "kind": "internal", "hands": [pl["hand"], ring["hand"]],
                     "hands_ok": pl["hand"] == ring["hand"], "centre": c,
                     "root_clear": [ring["root_r"] - c - pl["tip_r"], ring["tip_r"] - c - pl["root_r"]]})
    return {"members": members, "stages": stages, "mesh": mesh, "seat": seat(p), "sun_shaft": sun_shaft(p, members),
            "keys_read": list(KEYS_READ), "fallback_used": list(FALLBACK_USED)}


def seat(p):
    """Sun cone on the output spider cone (DN 32 (g)). Shared cone: r(z) = seat_d / 2 + (z - seat_z) tan(seat_angle / 2)."""
    half = math.radians(k(p, "te_sun.seat_angle") / 2)
    r0, z0 = k(p, "te_sun.seat_d") / 2, k(p, "te_sun.seat_z")
    nose, depth = k(p, "te_sun.seat_nose"), k(p, "te_sun.seat_depth")
    hub = k(p, "te_sun.hub_bottom_z")
    t = math.tan(half)
    r_at = lambda z: r0 + (z - z0) * t  # noqa: E731
    return {"angle_included_deg": math.degrees(2 * half), "seat_d": 2 * r0, "seat_z": z0,
            "male": {"part": "te_sun_shaft", "from": [r_at(z0 - nose), z0 - nose], "to": [r_at(hub), hub], "nose_face_z": z0 - nose},
            "female": {"part": "te_spider_out", "mouth": [r0, z0], "bottom": [r_at(z0 - depth), z0 - depth],
                       "floor": {"z": z0 - depth, "r": [k(p, "te_sun.tie_throat")[0] / 2, r_at(z0 - depth)]},
                       "throat": {"d": k(p, "te_sun.tie_throat")[0], "z": [k(p, "te_sun.tie_throat")[1], z0 - depth]},
                       "counterbore": {"d": k(p, "te_sun.tie_counterbore_d"), "z": [k(p, "te_psru.spider_out_z")[0], k(p, "te_sun.tie_throat")[1]]},
                       "cone_apex_z": z0 - r0 / t},
            "contact": {"r": [r_at(z0 - nose), r0], "z": [z0 - nose, z0]},
            "nose_end_gap": depth - nose, "hub_face_gap": hub - z0, "tie": tie(p)}


def tie(p):
    """+Z tie of the sun to its spider: M5 from below the te_spider_out throat into a nut in the sun waist; PTFE under the head runs."""
    d, L = k(p, "te_sun.tie_screw")
    th_d, th_z = k(p, "te_sun.tie_throat")
    w = k(p, "te_sun.tie_ptfe")
    head_top = th_z - w[2]
    nz = k(p, "te_sun.tie_nut_z")
    ns, nh = k(p, "te_sun.tie_nut")
    hd = k(p, "te_sun.tie_hole_d")
    floor = nz - nh / 2                            # nut drawn down on the pocket floor
    nut = [floor, floor + nh]
    tip = head_top + L
    return {"screw": f"ISO 4762 M{d:g} x {L:g}", "nut": f"DIN 985 M{d:g} (s {ns:g}, h {nh:g})", "head_z": [head_top - 5.0, head_top],
            "ptfe_z": [head_top, th_z], "ptfe": w,
            "nut_pocket": {"theta_deg": 180.0, "w": ns + 0.2, "z": [floor, floor + nh + 0.2], "r_from": -4.7, "r_to": k(p, "te_sun.waist_d") / 2},
            "nut_z": nut, "tip_z": tip, "thread_past_nut": tip - nut[1], "hole_d": hd, "hole_z": [k(p, "te_sun.seat_z") - k(p, "te_sun.seat_nose"), tip + 0.5],
            "socket_floor_web": k(p, "te_sun.socket_floor") - (tip + 0.5), "pocket_roof_to_socket_floor": k(p, "te_sun.socket_floor") - (floor + nh + 0.2),
            "head_recess_below_spider": head_top - 5.0 - k(p, "te_psru.spider_out_z")[0]}


def sun_shaft(p, members):
    """Axial half-section of te_sun_shaft, bottom to top, z_F; (r, z) corner points of the revolved body before teeth."""
    s = seat(p)
    so, si = members["out sun 20"], members["in sun 60"]
    wr = k(p, "te_sun.waist_d") / 2
    hub = k(p, "te_sun.hub_bottom_z")
    jr = k(p, "te_sun.journal_top_d") / 2
    top = k(p, "te_sun.clear_z_top")
    st = k(p, "te_sun.socket_top_z")
    prof = [
        ("nose face", [0.0, s["male"]["nose_face_z"]], [s["male"]["from"][0], s["male"]["nose_face_z"]]),
        ("seat cone (male)", s["male"]["from"], s["male"]["to"]),
        ("hub bottom face", [s["male"]["to"][0], hub], [15.5, hub]),
        ("hub chamfer 0.5 x 45", [15.5, hub], [16.0, hub + 0.5]),
        ("output hub cylinder", [16.0, hub + 0.5], [16.0, so["band_z"][0] - 1.0]),
        ("hub-to-tooth blend R1.0", [16.0, so["band_z"][0] - 1.0], [17.0, so["band_z"][0]]),
        ("output sun 20T teeth", [so["root_r"], so["band_z"][0]], [so["tip_r"], so["band_z"][1]]),
        ("neck D32", [16.0, so["band_z"][1]], [16.0, so["band_z"][1] + 0.30]),
        ("waist step face (0.30 over the planet tops)", [16.0, so["band_z"][1] + 0.30], [wr, so["band_z"][1] + 0.30]),
        ("waist cylinder", [wr, so["band_z"][1] + 0.30], [wr, si["band_z"][0]]),
        ("input sun 60T teeth", [si["root_r"], si["band_z"][0]], [si["tip_r"], si["band_z"][1]]),
        ("input tooth top face to hub, blend R1.5", [si["root_r"], si["band_z"][1]], [32.5, si["band_z"][1] + 1.5]),
        ("input hub cylinder", [32.5, si["band_z"][1] + 1.5], [32.5, st - 1.0]),
        ("hub top chamfer 1.0 x 45", [32.5, st - 1.0], [31.5, st]),
        ("hub top face (+Z stop)", [31.5, st], [jr, st]),
        ("top journal", [jr, st], [jr, top]),
        ("journal top face", [jr, top], [k(p, "te_sun.clear_d") / 2, top]),
    ]
    return {"profile": [{"name": n, "a": a, "b": b} for n, a, b in prof],
            "socket": {"af": k(p, "te_sun.socket_af"), "z": [k(p, "te_sun.socket_floor"), st]},
            "clear_bore": {"d": k(p, "te_sun.clear_d"), "z": [st, top]},
            "envelope": [2 * si["tip_r"], top - s["male"]["nose_face_z"]], "seam_theta_deg": k(p, "te_psru.seam_theta"),
            "z_span": [s["male"]["nose_face_z"], top]}


# ------------------------------------------------------------------ samples
def _flank_angle(m, rho):
    """Half-angle (rad) at radius rho of the tooth (external) or the space (ring) about its centre line."""
    at = math.radians(m["alpha_t_deg"])
    a = math.acos(m["r_base"] / rho)
    return m["half_angle_ref"] + inv(at) - inv(a)


def _world(m, rho, ang_local, z):
    rot = math.radians(m["phase_deg"]) + m["sense"] * 2 * math.pi * (z - m["z_ref"]) / m["lead"]
    a = rot + ang_local
    cx, cy = m["centre_xy"]
    return [cx + rho * math.cos(a), cy + rho * math.sin(a), z]


def samples(p):
    ps = psru(p)
    out = {"psru": {}, "members": {}}
    for label, m in ps["members"].items():
        seg = m["segments"]
        z0 = m["z_ref"]
        th0 = m["phase_deg"]
        ends = [[m["tip_r"], th0 + m["sense"] * 360.0 * (z - z0) / m["lead"], z] for z in seg["ends_z"]]
        out["psru"][label] = {"lead": m["lead"], "twist_deg": [seg["twist_deg"]] * seg["n"], "ends": ends, "theta0_deg": th0, "z0": z0,
                              "sense": m["sense"], "n_seg": seg["n"], "limit_deg": seg["limit_deg"], "centre_xy": m["centre_xy"]}
        inside = [z for z in seg["ends_z"] if m["band_z"][0] + 0.6 <= z <= m["band_z"][1] - 0.6]
        zs = [inside[0], inside[len(inside) // 2], inside[-1]]
        if m["role"] == "ring":
            lo, hi = m["tip_r"], m["root_r"] - k(p, "te_psru.root_fillet") - 0.2
        else:
            lo, hi = max(m["r_base"], m["root_r"] + k(p, "te_psru.root_fillet")) + 0.2, m["tip_r"] - 0.6
        rhos = [lo + (hi - lo) * f for f in (0.1, 0.5, 0.9)]
        pts = []
        for z in zs:
            for rho in rhos:
                h = _flank_angle(m, rho)
                for sgn in (1, -1):
                    pts.append([round(c, 6) for c in _world(m, rho, sgn * h, z)])
        out["members"][m["sample_name"]] = {"instance": m["instance"], "points": pts, "pg_label": label,
                                            "z": zs, "rho": rhos}
    return out


def write_samples(p=None):
    p = p or common.load_params()
    smp = samples(p)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(smp, indent=1), encoding="utf-8")
    return smp


if __name__ == "__main__":
    p = common.load_params()
    smp = write_samples(p)
    ps = psru(p)
    for st, S in ps["stages"].items():
        print(st, {kk: (round(v, 6) if isinstance(v, float) else v) for kk, v in S.items()})
    for label, m in ps["members"].items():
        sg = m["segments"]
        print(f"{label:20s} {m['instance']:18s} z {m['z']:3d} {m['hand']} lead {m['lead']:9.3f} phase {m['phase_deg']:8.4f} "
              f"band {m['band_z'][0]:.3f}..{m['band_z'][1]:.3f} seg {sg['n']} x {sg['twist_deg']:.3f} (lim {sg['limit_deg']:.3f}) "
              f"tip_land {m['tip_land']:.3f} r_b {m['r_base']:.3f}")
    for ms in ps["mesh"]:
        print("mesh", ms)
    print("seat", ps["seat"])
    print("sun_shaft envelope", ps["sun_shaft"]["envelope"], "z", ps["sun_shaft"]["z_span"])
    print("members", {kk: len(v["points"]) for kk, v in smp["members"].items()})
    print("KEYS_READ", KEYS_READ)
