"""Step 12.1a fit, R6/R7 stack (The Engineer, 2026-11-29).
H4 layout and clearances, ring position and S1/S2 deltas, H6 rod path, H7 joints, H12 masses.
Frame: z_F = 0 at back cap aft face, +Z aft; theta CCW from +X seen from +Z.
Fixed jig parts in z_A (Sean); moving z_F = z_A - (tip_zA + 928.5).
R8 (2026-11-29): back cap 128.5 DECLARED, end walls 12, axial gaps 2.2 each; core 100.10 MEASURED.
Inputs: step12.1a_loftsman/bevel_race_r6.json (Loftsman), docs/sketches/proposed_params.yaml (Sean, read-only).
"""
import json, math, os, sys
from shapely.geometry import Polygon, Point, box as sbox
from shapely import affinity
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
LOFT = json.load(open(os.path.join(HERE, "..", "step12.1a_loftsman", "bevel_race_r6.json")))
REC, ST = LOFT["REC_i6"], LOFT["stack_REC"]

# ---------------- inputs ----------------
CAP_R, CAP_Z = 118.0, (-128.5, 0.0)            # DECLARED R8 (was -128, R6)
TIP_F = CAP_Z[0] - 800.0                        # -928.5, R8 (outer barrel 800 ASSUMED)
R_RIM = REC["od_t3"] / 2                        # 168.58 T12a-3 basis (conservative)
G = 10.0                                        # S2-2 g_min DECLARED
PLATE = 6.0                                     # motor column plate thickness, DECLARED here
FACE_SHIFT = 4.0                                # motor face moved out so column clears rim, DECLARED here
X_TOE, X_HEEL = REC["pin_toe_x"], REC["pin_heel_crown_x"]   # 137.72, 168.83
PIN_HW = REC["pin_half_height"]                 # 33.00
FACE = REC["motor_face_x"] + FACE_SHIFT         # 184.83
COL = (FACE - PLATE, FACE)                      # 178.83 to 184.83
HUB_R = 15.0                                    # pinion hub dia 30, DECLARED here
Z_AX_D, Z_AX_I = LOFT["stack_REC"]["drill_apex"], LOFT["stack_REC"]["iris_apex"]  # -32, 59.91
N23 = dict(L=76.0, hw=57.2 / 2)                 # 23HS30 DECLARED R5
N17 = dict(L=48.0, hw=42.3 / 2)                 # 17HS19 DECLARED R5
TH_M = [90.0, 210.0, 330.0]                     # motor azimuths = Sean pinion.angle (S2-1 phase kept)
TH_S = [30.0, 150.0, 270.0]                     # Sean jackscrew.angle
R_S = 205.0                                     # screw radius, chosen here
SCREW_D, HOUS_D, HOUS_H = 12.0, 50.0, 30.0      # Sean jackscrew.nominal, ring.nut_housing_od/height
ANCH_W, GUIDE_D, ALLOW = 42.0, 42.0, 30.0       # Sean anchor_block_width, guide_block_od, allowances
LM_BODY, LM_L, LM_CPL = 42.0, 48.0, 36.0        # Sean liftmotor body, length, coupling_length
MEM_R, MEM_W = 274.0, 60.0                      # Sean frame_upper.radius, profile.width
ROD_R, ROD_D, TH_ROD = 230.0, 20.0, [0.0, 180.0]  # Sean guide.*
LUG_RO, LUG_HW, BUSH_D, BUSH_DROP = 250.0, 20.0, 40.0, 30.0
RING_T = 12.0
RING_RI = CAP_R + 12.0                          # ring bore r 130, DECLARED here
RING_RO = 200.0                                 # hub annulus outer r, DECLARED here
# Sean poses (z_A tip): s1_summary_r10
POSES = dict(load=959.84, start=834.84, capture_end=184.84, park=959.84)
OLD = dict(pos_above_tip=130.0, anchor_z=265.0, length=900.0, top_guide_z=1165.0, member=1213.0,
           member_rail=1225.0, thread_start=300.0, thread_end=1120.0, anchor_brg=280.0, guide_brg=1150.0,
           rod_len=1200.0, rod_top=1212.0, pitch_r=160.0, ring_od=420.0, clearance_bore=200.0,
           highest_load=1969.84, W_kg=26.25, drill_mass=8.0, s1_5a=192.34)
DATUM = 60.0
CORE_STOP = 42.5
# Cap internal z map (R8). Walls and gaps DECLARED; core faces MEASURED (core_length_r6.json); STEP z of
# internal parts MEASURED (psru_dump.json bboxes). Aft wall underside referenced from z_F 0; core placed by gap 2.2.
END_WALL, AX_GAP, WASHER = 12.0, 2.2, 2.0
CORE = 100.10
STEP_IN_PLATE_TOP, STEP_OUT_PLATE_BOT = 86.3349, -13.7651
IN_TOP_F = -END_WALL - AX_GAP                    # -14.20 input spider plate top
MAP_OFF = IN_TOP_F - STEP_IN_PLATE_TOP          # -100.5349 STEP z -> z_F
def capmap():
    f = lambda z: round(z + MAP_OFF, 2)
    return dict(end_walls=[[CAP_Z[0], CAP_Z[0] + END_WALL], [-END_WALL, 0.0]],
                output_spider_plate=[f(STEP_OUT_PLATE_BOT), f(-1.7651)], output_gears=[f(-0.765), f(28.235)],
                input_gears=[f(44.335), f(73.335)], input_sun_teeth=[f(44.335), f(60.335)],
                input_spider_plate=[f(74.3349), f(STEP_IN_PLATE_TOP)], sun_shaft=[f(-12.715), f(81.335)],
                washer_out_sun=[f(-1.7651), f(-0.765)], ptfe_aft=[f(STEP_IN_PLATE_TOP), f(STEP_IN_PLATE_TOP) + WASHER],
                ptfe_bottom=[CAP_Z[0] + END_WALL, CAP_Z[0] + END_WALL + WASHER],
                gap_bottom=round(f(STEP_OUT_PLATE_BOT) - (CAP_Z[0] + END_WALL), 2), gap_aft=AX_GAP,
                float_each_end=round(AX_GAP - WASHER, 2), map_offset=round(MAP_OFF, 4),
                stack_solid=2 * END_WALL + 2 * WASHER + CORE, margin=round(-CAP_Z[0] - (2 * END_WALL + 2 * WASHER + CORE), 2),
                spigot=[f(STEP_OUT_PLATE_BOT) - 12.0, f(STEP_OUT_PLATE_BOT)],
                socket=[CAP_Z[0], CAP_Z[0] + 10.0], socket_floor=[CAP_Z[0] + 10.0, CAP_Z[0] + END_WALL],
                dowel_z=CAP_Z[0] + 5.0, rod_bottom=f(81.335) - 15.0, socket_floor_sun=f(81.335) - 17.0,
                rod_len=round(31.91 - (f(81.335) - 15.0), 2), rod_alt_input_plate=round(31.91 - (IN_TOP_F + 0) + 15.0, 2))

# (A) support box per azimuth (fix round 1), all DECLARED here: radial stations r along e_r
_C0 = COL[0]                                # 178.833, inner plate face 10 from pinion heel crown
SUP = dict(hub_end=_C0 - 1.5,               # pinion hub face on inner bushing flange (1.5 thick)
           in_plate=(_C0, _C0 + 10),        # inner bushing plate, 10 thick, bushing centre 183.83
           out_plate=(_C0 + 30, _C0 + 40),  # outer bushing plate, 10 thick, bushing centre 213.83
           shaft_d=12.0, bush_od=16.0, bush_l=10.0, flange_t=1.5, stub_end=_C0 + 52,
           cpl=(_C0 + 42, _C0 + 72), cpl_r=12.5,   # jaw coupling Ø25 x 30
           m_plate=(_C0 + 73, _C0 + 79),    # motor plate 6 thick; motor face 257.83
           lobe_ro=262.0, side_t=6.0)
SHAFT23 = (8.0, 21.0)                       # 23HS30 shaft Ø, length, ASSUMED (catalog not on file)
SHAFT17 = (5.0, 24.0)                       # 17HS19 shaft Ø, length, ASSUMED
BRG = dict(ri=76.2, ro=100.0, h=25.0, m=1.5, seat_r=92.0, lip=6.0, seat_depth=6.0)  # Sean bearing.*; seat DECLARED here

def configs():
    # DECL: human R7, drill weight on the drill mesh, pinions on bare motor shafts (control).
    # A: DECL ring; pinion stub shafts in two bronze bushings on a support box per azimuth (DN23), jaw coupling to motor.
    # B: bearing.* (152.4 x 200 x 25) thrust bearing under the cap; ring seat shoulder under the outer race.
    pin_bot = Z_AX_D - PIN_HW                    # -65.0
    decl_top = math.floor(pin_bot - G - 1.0)     # -76
    b_bot = CAP_Z[0] - BRG["h"]                  # -153 outer race bottom face = ring seat shoulder
    b_ring = (b_bot - BRG["lip"], b_bot + BRG["seat_depth"])   # -159 to -147
    return {"DECL": dict(ring=(decl_top - RING_T, decl_top), ring_ri=RING_RI, bearing=None, support=False),
            "A": dict(ring=(decl_top - RING_T, decl_top), ring_ri=RING_RI, bearing=None, support=True),
            "B": dict(ring=b_ring, ring_ri=BRG["seat_r"], bearing=(BRG["ri"], BRG["ro"], b_bot, CAP_Z[0]),
                      support=False, seat_z=b_bot)}

def rbox(x1, x2, hw, th):
    p = sbox(x1, -hw, x2, hw)
    return affinity.rotate(p, th, origin=(0, 0))

def circ(r, th, rad):
    return Point(r * math.cos(math.radians(th)), r * math.sin(math.radians(th))).buffer(rad, 64)

def ring_poly(ri, ro, rs, support=False):
    p = Point(0, 0).buffer(ro, 256)
    if support:
        for th in TH_M:
            p = p.union(rbox(ro - 5, SUP["lobe_ro"], 30.0, th))
    for th in TH_S:
        p = p.union(circ(rs, th, HOUS_D / 2)).union(rbox(ro - 5, rs, HOUS_D / 2, th))
    for th in TH_ROD:
        p = p.union(rbox(ro - 5, LUG_RO, LUG_HW, th))
    return p.difference(Point(0, 0).buffer(ri, 256))

# ---- rotating (axisymmetric) bodies: r-z polygons, z_F ----
def axi_bodies(cfg):
    b = {
        "outer_barrel": Polygon([(73.025, TIP_F), (76.2, TIP_F), (76.2, CAP_Z[0]), (73.025, CAP_Z[0])]),
        "back_cap": Polygon([(0, CAP_Z[0]), (CAP_R, CAP_Z[0]), (CAP_R, 0), (0, 0)]),
        "drill_flange_bevel": Polygon([(118, -4), (124, -4), (124, 0), (ST["drill_toe_tip"][0], ST["drill_toe_tip"][1]),
                                       (ST["drill_heel_tip"][0], ST["drill_heel_tip"][1]), (R_RIM, ST["drill_heel_tip"][1]),
                                       (R_RIM, 12.0), (0, 12.0), (0, 0), (118, 0)]),
        "iris_bevel_flange": Polygon([(114, 15.91), (R_RIM, 15.91), (R_RIM, ST["iris_heel_tip_z"]),
                                      (ST["drill_toe_tip"][0], ST["iris_toe_tip_z"]), (114, ST["iris_toe_tip_z"]),
                                      (114, 31.91), (0, 31.91), (0, 15.91), (15, 15.91)]),
    }
    if cfg["bearing"]:
        ri, ro, z1, z2 = cfg["bearing"]
        b["thrust_bearing_inner"] = Polygon([(ri, z1), (ri + 10, z1), (ri + 10, z2), (ri, z2)])
    return b

# ---- ring-fixed (non-rotating, moving) bodies: plan polygon + z band, z_F ----
def ring_bodies(cfg):
    zr = cfg["ring"]
    zm = (zr[0] + zr[1]) / 2
    sup = cfg.get("support", False)
    b = {"ring": (ring_poly(cfg["ring_ri"], RING_RO, R_S, sup), zr)}
    face = SUP["m_plate"][1] if sup else FACE
    hub_end = SUP["hub_end"] if sup else FACE - 2
    ztop = Z_AX_I + N17["hw"] + 3
    for k, th in enumerate(TH_M):
        b[f"drill_pinion_{k}"] = (rbox(X_TOE, X_HEEL, PIN_HW, th), (Z_AX_D - PIN_HW, Z_AX_D + PIN_HW))
        b[f"iris_pinion_{k}"] = (rbox(X_TOE, X_HEEL, PIN_HW, th), (Z_AX_I - PIN_HW, Z_AX_I + PIN_HW))
        b[f"drill_hub_{k}"] = (rbox(X_HEEL, hub_end, HUB_R, th), (Z_AX_D - HUB_R, Z_AX_D + HUB_R))
        b[f"iris_hub_{k}"] = (rbox(X_HEEL, hub_end, HUB_R, th), (Z_AX_I - HUB_R, Z_AX_I + HUB_R))
        if sup:
            b[f"column_{k}"] = (rbox(*SUP["in_plate"], 30.0, th), (zr[1], ztop))
            b[f"bplate_out_{k}"] = (rbox(*SUP["out_plate"], 30.0, th), (zr[1], ztop))
            b[f"mplate_{k}"] = (rbox(*SUP["m_plate"], 30.0, th), (zr[1], ztop))
            for tag, za in (("d", Z_AX_D), ("i", Z_AX_I)):
                b[f"coupling_{tag}_{k}"] = (rbox(*SUP["cpl"], SUP["cpl_r"], th), (za - SUP["cpl_r"], za + SUP["cpl_r"]))
        else:
            b[f"column_{k}"] = (rbox(COL[0], COL[1], 30.0, th), (zr[1], ztop))
        b[f"nema23_{k}"] = (rbox(face, face + N23["L"], N23["hw"], th), (Z_AX_D - N23["hw"], Z_AX_D + N23["hw"]))
        b[f"nema17_{k}"] = (rbox(face, face + N17["L"], N17["hw"], th), (Z_AX_I - N17["hw"], Z_AX_I + N17["hw"]))
    for k, th in enumerate(TH_S):
        b[f"nut_housing_{k}"] = (circ(R_S, th, HOUS_D / 2), (zm - HOUS_H / 2, zm + HOUS_H / 2))
    for k, th in enumerate(TH_ROD):
        b[f"bushing_{k}"] = (circ(ROD_R, th, BUSH_D / 2), (zr[0] - BUSH_DROP, zr[1]))
    return b

def fixed_bodies(cfg):
    """z_A. Anchor and guide shift with the ring position (Sean rules)."""
    d = s1_numbers(cfg)
    a, tg = d["anchor_z"], d["top_guide_z"]
    b = {}
    for k, th in enumerate(TH_S):
        b[f"screw_{k}"] = (circ(R_S, th, SCREW_D / 2), (a, tg))
        b[f"anchor_{k}"] = (rbox(R_S - ANCH_W / 2, R_S + ANCH_W / 2, ANCH_W / 2, th), (a, a + ALLOW))
        b[f"guide_blk_{k}"] = (circ(R_S, th, GUIDE_D / 2), (tg - ALLOW, tg))
        b[f"liftmotor_{k}"] = (circ(R_S, th, LM_BODY / 2 * math.sqrt(2)), (a - LM_CPL - LM_L, a - LM_CPL))
        b[f"arm_anchor_{k}"] = (rbox(R_S + ANCH_W / 2, MEM_R - MEM_W / 2, MEM_W / 2, th), (a, a + ALLOW))
        b[f"arm_guide_{k}"] = (rbox(R_S + GUIDE_D / 2, MEM_R - MEM_W / 2, MEM_W / 2, th), (tg - ALLOW, tg))
        b[f"member_{k}"] = (rbox(MEM_R - MEM_W / 2, MEM_R + MEM_W / 2, MEM_W / 2, th), (12.0, tg + 60.0))
    for k, th in enumerate(TH_ROD):
        b[f"guide_rod_{k}"] = (circ(ROD_R, th, ROD_D / 2), (12.0, d["rod_top"]))
    # ties: rod (0 deg) to member at 30; rod (180) to member at 150; 60 wide, at the top-guide level
    for k, (tr, tm) in enumerate([(0.0, 30.0), (180.0, 150.0)]):
        p1 = (ROD_R * math.cos(math.radians(tr)), ROD_R * math.sin(math.radians(tr)))
        p2 = (MEM_R * math.cos(math.radians(tm)), MEM_R * math.sin(math.radians(tm)))
        from shapely.geometry import LineString
        b[f"tie_{k}"] = (LineString([p1, p2]).buffer(30.0, cap_style=2), (tg, tg + 60.0))
    return b

def s1_numbers(cfg):
    ring_bot_F = cfg["ring"][0]
    pos = ring_bot_F - TIP_F                     # ring underside above the tip
    dlt = pos - OLD["pos_above_tip"]
    d = dict(pos_above_tip=pos, delta=dlt)
    for k in ["anchor_z", "top_guide_z", "thread_start", "thread_end", "anchor_brg", "guide_brg", "rod_top"]:
        d[k] = OLD[k] + dlt
    d["member"] = OLD["member"] + dlt
    d["member_rail"] = OLD["member_rail"] + dlt
    d["rod_len"] = d["rod_top"] - 12.0
    d["frame_top_zS"] = d["top_guide_z"] + 60.0 + DATUM
    top_F = Z_AX_I + PIN_HW                       # iris pinion top 92.91
    d["drill_top_F"] = top_F
    d["highest_zS"] = {p: max(t + (top_F - TIP_F) + DATUM, d["frame_top_zS"]) for p, t in POSES.items()}
    d["drill_top_zS"] = {p: t + (top_F - TIP_F) + DATUM for p, t in POSES.items()}
    ce = POSES["capture_end"]
    d["cap_underside_zA_ce"] = ce + 800.0
    d["inner_ceiling_zA_ce"] = ce + (capmap()["spigot"][0] - TIP_F)
    d["core750_top"] = CORE_STOP + 750.0
    d["core500_top"] = CORE_STOP + 500.0
    d["clr750_cap"] = d["cap_underside_zA_ce"] - d["core750_top"]
    d["clr500_cap"] = d["cap_underside_zA_ce"] - d["core500_top"]
    d["clr750_ceiling"] = d["inner_ceiling_zA_ce"] - d["core750_top"]
    d["ring_zA"] = {p: (t + pos, t + pos + RING_T) for p, t in POSES.items()}
    d["descent_pad_top_zA"] = ce + pos
    return d

# ---------------- distances ----------------
def axi_vs_box(prof, poly, zb):
    if poly.contains(Point(0, 0)):
        rmin = 0.0
    else:
        rmin = poly.exterior.distance(Point(0, 0)) if not poly.interiors else Point(0, 0).distance(poly)
    rmax = max(math.hypot(x, y) for x, y in poly.exterior.coords)
    return prof.distance(sbox(rmin, zb[0], rmax, zb[1]))

def box_vs_box(p1, z1, p2, z2):
    dz = max(z2[0] - z1[1], z1[0] - z2[1], 0.0)
    dp = p1.distance(p2)
    if dz == 0:
        return dp
    if dp == 0:
        return dz
    return max(dz, dp)

EXCL = [("screw", "nut_housing"), ("guide_rod", "bushing")]
SAME_ASSY = {("column", "nema23"), ("column", "nema17"), ("column", "ring"), ("column", "drill_hub"),
             ("column", "iris_hub"), ("drill_pinion", "drill_hub"), ("iris_pinion", "iris_hub"),
             ("drill_hub", "nema23"), ("iris_hub", "nema17"), ("ring", "nut_housing"), ("ring", "bushing")}
_BOX = ["column", "bplate_out", "mplate", "coupling_d", "coupling_i", "nema23", "nema17", "drill_hub", "iris_hub"]
SAME_ASSY |= {(a, b) for a in _BOX for b in _BOX if a != b and {a, b} not in ({"drill_hub", "iris_hub"}, {"nema23", "nema17"})}
SAME_ASSY |= {("bplate_out", "ring"), ("mplate", "ring")}

def stem(n):
    return n.rsplit("_", 1)[0] if n[-1].isdigit() else n

def run(cfg_name, cfg):
    axi, rb, fx = axi_bodies(cfg), ring_bodies(cfg), fixed_bodies(cfg)
    rows = []
    # rotating vs ring-fixed (moving assembly, all poses alike)
    for an, prof in axi.items():
        for bn, (poly, zb) in rb.items():
            if (an, stem(bn)) in [("drill_flange_bevel", "drill_pinion"), ("iris_bevel_flange", "iris_pinion")]:
                continue  # mesh
            if an == "thrust_bearing_inner" and stem(bn) == "ring":
                continue
            rows.append((an, bn, "all", axi_vs_box(prof, poly, zb)))
    # ring-fixed vs ring-fixed
    names = list(rb)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            sa, sb = stem(a), stem(b)
            if (sa, sb) in SAME_ASSY or (sb, sa) in SAME_ASSY:
                if a[-1] == b[-1] or "ring" in (sa, sb):
                    continue
            if sa == sb == "ring":
                continue
            d = box_vs_box(rb[a][0], rb[a][1], rb[b][0], rb[b][1])
            rows.append((a, b, "all", d))
    # moving vs fixed, per pose
    for pose, tip in POSES.items():
        off = tip - TIP_F
        for fn, (fp, fz) in fx.items():
            fzF = (fz[0] - off, fz[1] - off)
            for an, prof in axi.items():
                rows.append((an, fn, pose, axi_vs_box(prof, fp, fzF)))
            for bn, (bp, bz) in rb.items():
                if (stem(fn), stem(bn)) in EXCL and fn[-1] == bn[-1]:
                    continue
                if (stem(bn), stem(fn)) in (("ring", "screw"), ("ring", "guide_rod")):
                    continue  # screw and rod pass through the ring holes (housing, bushing)
                rows.append((bn, fn, pose, box_vs_box(bp, bz, fp, fzF)))
    return rows, axi, rb, fx

def least_by_pair(rows):
    best = {}
    for a, b, pose, d in rows:
        k = (stem(a), stem(b))
        if k not in best or d < best[k][0]:
            best[k] = (d, a, b, pose)
    return dict(sorted(best.items(), key=lambda kv: kv[1][0]))

def control_rows():
    """Known-bad controls; each must fire (< G)."""
    out = {}
    # T12a-4 control: first-pass pinion toe r 109.80 against cap
    out["T12a-4_first_pass_toe"] = LOFT["ctrl_i5_16_80_m35"]["pin_toe_x"] - CAP_R
    # column plate at the Loftsman motor face (no 4 mm shift)
    col0 = rbox(REC["motor_face_x"] - PLATE, REC["motor_face_x"], 30.0, 90.0)
    out["column_at_loftsman_face"] = axi_vs_box(axi_bodies(configs()["DECL"])["drill_flange_bevel"], col0, (-76.0, 84.0))
    # T12a-11 control: NEMA 17 body moved onto a screw axis
    n17 = rbox(R_S - 24, R_S + 24, N17["hw"], TH_S[0])
    scr = circ(R_S, TH_S[0], SCREW_D / 2)
    out["T12a-11_nema17_on_screw"] = box_vs_box(n17, (38.76, 81.06), scr, (-500, 500))
    # T12a-20 control: PTFE wall 1/16
    out["T12a-20_ptfe_1_16_mismatch"] = 146.05 - (139.70 + 2 * 1.5875)
    # T12a-22 control: rod OD = bore - 2
    out["T12a-22_bore_minus_2_wall"] = (10.0 - 8.0) / 2
    return out

def masses():
    rho_al, rho_st, rho_ptfe = 2700e-9, 7850e-9, 2200e-9   # kg/mm3 ASSUMED
    ann = lambda D, d, L: math.pi / 4 * (D * D - d * d) * L
    cyl = lambda D, L: math.pi / 4 * D * D * L
    m = {}
    m["outer_barrel_810"] = ann(152.4, 146.05, 810) * rho_al
    m["ptfe_sleeve_800"] = ann(146.05, 139.70, 800) * rho_ptfe
    m["inner_barrel_814"] = ann(139.70, 133.35, 814) * rho_al
    m["cap_shell_and_end_walls"] = (ann(236, 220, -CAP_Z[0] - 2 * END_WALL) + 2 * cyl(236, 12)) * rho_al
    m["ring_gears_2"] = 2 * ann(220, 195, 16) * rho_st
    m["out_sun_and_3_planets"] = (cyl(44, 29) + 3 * cyl(82.32, 29)) * rho_st
    m["in_sun_and_5_planets"] = (ann(124, 25, 29) + 5 * cyl(42.68, 29)) * rho_st
    m["spider_plates_2_al"] = (cyl(168, 11.9) + cyl(192, 11.8)) * rho_al
    m["sun_shaft"] = cyl(24.8, 94.05) * rho_st
    m["drill_flange_bevel"] = (cyl(R_RIM * 2, 12) + ann(R_RIM * 2, 277.3, 8)) * rho_al
    m["iris_bevel"] = ann(R_RIM * 2, 228, 22.5) * rho_al
    m["iris_flange"] = (cyl(252, 8) + cyl(30, 8)) * rho_al
    m["balls_74"] = 74 * math.pi / 6 * 12.7 ** 3 * rho_st
    m["rod"] = cyl(8, capmap()["rod_len"]) * rho_st
    drill = sum(m.values())
    lift = {"ring_plate": None, "columns_3": 3 * 6 * 60 * 160 * rho_al, "nema23_3": 3 * 1.0, "nema17_3": 3 * 0.35,
            "pinions_6": 6 * 0.5, "nuts_3": 3 * 0.05, "bushings_2": 2 * 0.2}
    lift["ring_plate"] = ring_poly(RING_RI, RING_RO, R_S).area * RING_T * rho_al
    return m, drill, lift

STEEL_GEARS = ("ring_gears_2", "out_sun_and_3_planets", "in_sun_and_5_planets")
RHO_CFPC = 1250e-9                                    # kg/mm3 ASSUMED (DN24 first prints in CF-PC)

def lift_mass(cfg):
    """Moving mass carried by the ring, per configuration (kg; densities ASSUMED)."""
    rho_al, rho_st = 2700e-9, 7850e-9
    _, _, lift = masses()
    lift = dict(lift)
    zr = cfg["ring"]
    lift["ring_plate"] = ring_poly(cfg["ring_ri"], RING_RO, R_S, cfg.get("support")).area * (zr[1] - zr[0]) * rho_al
    if cfg.get("support"):
        h = Z_AX_I + N17["hw"] + 3 - zr[1]
        plates = (2 * 10 + 6) * 60 * h * rho_al + 2 * SUP["side_t"] * (SUP["m_plate"][1] - SUP["in_plate"][0]) * h * rho_al
        lift["columns_3"] = 3 * plates
        lift["stub_shafts_6"] = 6 * math.pi / 4 * SUP["shaft_d"] ** 2 * (SUP["stub_end"] - X_TOE) * rho_st
        lift["bronze_bushings_12"] = 12 * 0.010
        lift["jaw_couplings_6"] = 6 * 0.050
    if cfg.get("bearing"):
        lift["ring_plate"] -= math.pi * (BRG["ro"] ** 2 - BRG["seat_r"] ** 2) * BRG["seat_depth"] * rho_al
        lift["thrust_bearing"] = BRG["m"]
    return lift

def loads(cfg, drill_kg):
    """Shaft and mesh loads per pinion (N, N m). DERIVED from Loftsman geometry."""
    W = drill_kg * 9.81
    a, Gam, gam = math.radians(20), math.radians(REC["Gamma"]), math.radians(REC["gamma"])
    r_mp = REC["dp"] / 2 * (REC["R"] - REC["b"] / 2) / REC["R"]        # pinion mean pitch radius 25.53
    x_mean = (REC["R"] - REC["b"] / 2) * math.cos(gam)                  # 153.2
    T_cap = 10.0 / (3 * 6)                                              # R4 cap, motor torque at drill 10 N m
    Ft = T_cap / (r_mp / 1000)
    V = W / 3
    o = dict(W_N=round(W, 1), per_pinion_N=round(V, 1), T_motor_cap_Nm=round(T_cap, 3), Ft_cap_N=round(Ft, 1))
    if cfg.get("bearing"):
        # weight on the bearing; mesh carries drive only, single flank
        Fr = Ft * math.tan(a) * math.cos(gam)
        Fa = Ft * math.tan(a) * math.sin(gam)
        R = math.hypot(Ft, Fr)
        lever = FACE - x_mean
        o.update(mesh_vertical_N=0.0, Fn_drive_N=round(Ft / math.cos(a), 1), pinion_radial_N=round(R, 1),
                 pinion_axial_out_N=round(Fa, 1), motor_lever_mm=round(lever, 1),
                 motor_equiv_20mm_N=round(R * lever / 20, 1), bearing_axial_N=round(W, 1),
                 bearing_rating_N=2000.0)
        return o
    Fn = V / (2 * math.sin(a) * math.sin(Gam))                          # static, both flanks seated
    dF = Ft / math.cos(a)
    R = math.hypot(V, Ft)
    o.update(mesh_vertical_N=round(V, 1), Fn_static_each_flank_N=round(Fn, 1),
             Fn_drive_flank_N=round(Fn + dF / 2, 1), Fn_coast_flank_N=round(Fn - dF / 2, 1),
             pinion_axial_out_N=round(2 * Fn * math.sin(a) * math.sin(gam), 1),
             single_flank_hold_motor_Nm=round(V / (math.tan(a) * math.sin(Gam)) * r_mp / 1000, 2),
             wear_drop_per_0p1_mm=round(0.1 / (2 * math.tan(a) * math.sin(Gam)), 3), pinion_radial_N=round(R, 1))
    if cfg.get("support"):
        c1 = (SUP["in_plate"][0] + SUP["in_plate"][1]) / 2
        c2 = (SUP["out_plate"][0] + SUP["out_plate"][1]) / 2
        aa, L = c1 - x_mean, c2 - c1
        R1, R2 = R * (1 + aa / L), R * aa / L
        p1 = R1 / (SUP["shaft_d"] * SUP["bush_l"])
        n = 30.0 * 6                                                    # pinion rpm at 30 rpm drill (Motor Designer)
        v = math.pi * SUP["shaft_d"] / 1000 * n / 60
        M = R * aa / 1000
        o.update(motor_shaft_radial_N=0.0, motor_equiv_20mm_N=0.0, overhang_mm=round(aa, 1), span_mm=round(L, 1),
                 bush_inner_N=round(R1, 1), bush_outer_N=round(R2, 1), bush_inner_static_N=round(V * (1 + aa / L), 1),
                 bush_outer_static_N=round(V * aa / L, 1), bush_p_MPa=round(p1, 2), bush_v_ms=round(v, 3),
                 bush_PV=round(p1 * v, 3), PV_limit=1.75, p_limit_MPa=14.0,
                 stub_M_Nm=round(M, 2), stub_sigma_MPa=round(M * 1000 / (math.pi * SUP["shaft_d"] ** 3 / 32), 1),
                 flange_thrust_N=round(2 * Fn * math.sin(a) * math.sin(gam), 1))
    else:
        lever = FACE - x_mean
        o.update(motor_lever_mm=round(lever, 1), motor_equiv_20mm_N=round(R * lever / 20, 1),
                 motor_equiv_20mm_static_N=round(V * lever / 20, 1))
    return o

def main():
    out = {}
    cfgs = configs()
    for name, cfg in cfgs.items():
        rows, axi, rb, fx = run(name, cfg)
        lp = least_by_pair(rows)
        fails = {f"{k[0]}|{k[1]}": v for k, v in lp.items() if v[0] < G - 0.05}
        cap_rows = {f"{k[0]}|{k[1]}": round(v[0], 2) for k, v in lp.items() if k[0] in ("back_cap", "outer_barrel")}
        out[name] = dict(ring_zF=cfg["ring"], least=min(v[0] for v in lp.values()),
                         least_pair=min(lp.items(), key=lambda kv: kv[1][0])[0],
                         pairs={f"{k[0]}|{k[1]}": [round(v[0], 2), v[3]] for k, v in lp.items()},
                         fails=fails, cap=cap_rows, s1=s1_numbers(cfg))
    out["capmap"] = capmap()
    out["controls"] = control_rows()
    m, drill, lift = masses()
    out["mass_drill_items"] = {k: round(v, 3) for k, v in m.items()}
    out["mass_drill"] = round(drill, 2)
    out["mass_lift_items"] = {k: round(v, 3) for k, v in lift.items()}
    out["mass_moving"] = round(drill + sum(lift.values()), 2)
    steel = sum(m[k] for k in STEEL_GEARS)
    drill_cf = drill - steel + steel * RHO_CFPC / 7850e-9
    out["gear_basis"] = dict(steel_gears_kg=round(steel, 3), rho_steel=7850, rho_cfpc=1250,
                             drill_steel_kg=round(drill, 2), drill_cfpc_kg=round(drill_cf, 2))
    for n, cfg in cfgs.items():
        lm = lift_mass(cfg)
        out[n]["lift_items"] = {k: round(v, 3) for k, v in lm.items()}
        out[n]["W_moving_steel_kg"] = round(drill + sum(lm.values()), 2)
        out[n]["W_moving_cfpc_kg"] = round(drill_cf + sum(lm.values()), 2)
        out[n]["loads_steel"] = loads(cfg, drill)
        out[n]["loads_cfpc"] = loads(cfg, drill_cf)
    W = drill * 9.81
    alpha, Gam = math.radians(20), math.radians(REC["Gamma"])
    r_mean_g = (168.0 + REC["r_toe_pitch"]) / 2
    x_mean = (REC["R"] - REC["b"] / 2) * math.cos(math.radians(REC["gamma"]))
    out["mesh"] = dict(W_N=round(W, 1), per_pinion_N=round(W / 3, 1),
                       Ft_single_flank_N=round(W / 3 / (math.tan(alpha) * math.sin(Gam)), 1),
                       drill_torque_single_flank_Nm=round(W / (math.tan(alpha) * math.sin(Gam)) * r_mean_g / 1000, 1),
                       motor_torque_single_flank_Nm=round(W / 3 / (math.tan(alpha) * math.sin(Gam)) * r_mean_g / 6 / 1000, 2),
                       Fn_double_flank_per_pinion_N=round(W / 3 / (math.sin(alpha) * math.sin(Gam)), 1),
                       lever_mm=round(FACE - x_mean, 1),
                       equiv_at_20mm_N=round(W / 3 * (FACE - x_mean) / 20, 1),
                       hold_drill_Nm=round(3 * 1.9 * 6, 1))
    T_rod = 3 * 0.59 * 6
    out["spider_torque_Nm"] = round(T_rod * 6, 2)
    out["spider_joint"] = dict(F_tan_N=round(T_rod * 6 / 0.0667, 0),
                               bond_MPa=round(T_rod * 6 * 1000 / 66.7 / (math.pi * 133.3 * 12), 3),
                               pin_bearing_MPa=round(T_rod * 6 * 1000 / 66.7 / 6 / (4 * 3.175), 1))
    out["rod_pin"] = dict(F_plane_N=round(T_rod / 0.008, 0), tau_pin_MPa=round(T_rod / 0.008 / (math.pi / 4 * 9), 1),
                          Z_net_mm3=round(math.pi * 8 ** 3 / 16 - 3 * 8 ** 2 / 6, 1),
                          tau_net_MPa=round(T_rod * 1000 / (math.pi * 8 ** 3 / 16 - 3 * 8 ** 2 / 6), 1))
    stall = 2 * math.pi * 0.45 * 0.33 / 0.003
    out["lift_stall_per_screw_N"] = round(stall, 0)
    # F6 eye limits at capture_end, operator azimuth 90 (Sean operator.watch_r 400)
    d = s1_numbers(cfgs["DECL"])
    ce = POSES["capture_end"]
    def eye(r_obs, z_obs, r_src):
        return ce + (z_obs - ce) * (400 - r_src) / (r_obs - r_src) + DATUM
    zr = ce + d["pos_above_tip"]
    z23 = ce + (Z_AX_D - N23["hw"] - TIP_F)
    out["f6"] = dict(ring_axis=round(eye(RING_RO, zr, 0), 1), ring_rim=round(eye(RING_RO, zr, 88.9), 1),
                     n23_axis=round(eye(FACE + N23["L"], z23, 0), 1), n23_rim=round(eye(FACE + N23["L"], z23, 88.9), 1))
    out["sector_liftmotor"] = round(R_S * math.sin(math.radians(15)) - LM_BODY / 2 * math.sqrt(2), 2)
    json.dump(out, open(os.path.join(HERE, "fit_r6.json"), "w"), indent=1)
    for n, cfg in cfgs.items():
        face = SUP["m_plate"][1] if cfg.get("support") else FACE
        z23c = ce + (Z_AX_D - N23["hw"] - TIP_F)
        out[n]["f6_n23"] = dict(r_out=face + N23["L"], axis=round(eye(face + N23["L"], z23c, 0), 1),
                               rim=round(eye(face + N23["L"], z23c, 88.9), 1))
    json.dump(out, open(os.path.join(HERE, "fit_r6.json"), "w"), indent=1)
    plots(cfgs["DECL"], cfgs["B"], cfgs["A"])
    for n in cfgs:
        L = out[n]["loads_steel"]
        print(n, "least", round(out[n]["least"], 2), out[n]["least_pair"], "fails", list(out[n]["fails"]),
              "| pos", out[n]["s1"]["pos_above_tip"], "| W", out[n]["W_moving_steel_kg"],
              "| motor equiv 20mm", L["motor_equiv_20mm_N"])
    print("controls", out["controls"])
    print("SENTINEL fit_r6 done")

def plots(cfg, fix, sup=None):
    rb, fx = ring_bodies(cfg), fixed_bodies(cfg)
    fig, ax = plt.subplots(figsize=(10, 10), dpi=150)
    def draw(p, **kw):
        xs, ys = p.exterior.xy
        ax.fill(xs, ys, **kw)
        for h in p.interiors:
            hx, hy = h.xy
            ax.fill(hx, hy, color="white")
    for n, (p, z) in fx.items():
        draw(p, fc="none", ec="0.35", lw=0.8, ls="--")
    draw(Point(0, 0).buffer(R_RIM, 256), fc="#d9e8f5", ec="#1f5fa0", lw=1)
    draw(Point(0, 0).buffer(CAP_R, 256), fc="#b9d3ea", ec="#1f5fa0", lw=1)
    draw(Point(0, 0).buffer(76.2, 128), fc="#9cc0e0", ec="#1f5fa0", lw=1)
    for n, (p, z) in rb.items():
        c = {"ring": "#f2d7b0", "column": "#c08a3e", "nema23": "#e3a85b", "nema17": "#f0c88a"}.get(stem(n), "#e8b878")
        draw(p, fc=c, ec="#7a4b12", lw=0.7, alpha=0.85)
    ax.text(0, 0, "back cap r 118\nbevels r 168.6", ha="center", va="center", fontsize=8)
    for th in TH_M:
        x, y = 222 * math.cos(math.radians(th)), 222 * math.sin(math.radians(th))
        ax.annotate(f"NEMA 23 + 17\ntheta {th:.0f}", (x, y), (1.45 * x, 1.45 * y), fontsize=7, ha="center",
                    arrowprops=dict(arrowstyle="-", lw=0.5))
    for th in TH_S:
        x, y = R_S * math.cos(math.radians(th)), R_S * math.sin(math.radians(th))
        ax.annotate(f"screw r {R_S:.0f}\ntheta {th:.0f}", (x, y), (1.6 * x, 1.6 * y), fontsize=7, ha="center",
                    arrowprops=dict(arrowstyle="-", lw=0.5))
    for th in TH_ROD:
        x = ROD_R * math.cos(math.radians(th))
        ax.annotate("guide rod r 230", (x, 0), (1.45 * x, -40), fontsize=7, ha="center", arrowprops=dict(arrowstyle="-", lw=0.5))
    ax.set_aspect("equal"); ax.grid(lw=0.3)
    ax.set_xlim(-420, 420); ax.set_ylim(-420, 420)
    ax.set_xlabel("X (mm)"); ax.set_ylabel("Y (mm)")
    ax.set_title("Step 12.1a fit r6 plan, view from +Z (DECL). Solid: moving with ring; dashed: fixed frame")
    fig.savefig(os.path.join(HERE, "fit_r6_plan.png")); plt.close(fig)

    # elevation: r-z half sections; +r at motor azimuth 90, -r at screw azimuth 30
    fig, ax = plt.subplots(figsize=(12, 9), dpi=150)
    axi = axi_bodies(cfg)
    for n, p in axi.items():
        for sgn in (1, -1):
            xs, ys = p.exterior.xy
            ax.fill([sgn * x for x in xs], ys, fc="#b9d3ea", ec="#1f5fa0", lw=0.7)
    def rect(x1, x2, z1, z2, **kw):
        ax.fill([x1, x2, x2, x1], [z1, z1, z2, z2], **kw)
    st = dict(fc="#e8b878", ec="#7a4b12", lw=0.7)
    rect(X_TOE, X_HEEL, Z_AX_D - PIN_HW, Z_AX_D + PIN_HW, **st)
    rect(X_TOE, X_HEEL, Z_AX_I - PIN_HW, Z_AX_I + PIN_HW, **st)
    rect(COL[0], COL[1], cfg["ring"][1], Z_AX_I + N17["hw"] + 3, fc="#c08a3e", ec="#7a4b12", lw=0.7)
    rect(FACE, FACE + N23["L"], Z_AX_D - N23["hw"], Z_AX_D + N23["hw"], **st)
    rect(FACE, FACE + N17["L"], Z_AX_I - N17["hw"], Z_AX_I + N17["hw"], **st)
    rect(RING_RI, RING_RO, *cfg["ring"], fc="#f2d7b0", ec="#7a4b12", lw=0.7)
    rect(-RING_RO, -RING_RI, *cfg["ring"], fc="#f2d7b0", ec="#7a4b12", lw=0.7)
    rect(-(R_S + 25), -RING_RO, *cfg["ring"], fc="#f2d7b0", ec="#7a4b12", lw=0.7)
    zm = sum(cfg["ring"]) / 2
    rect(-(R_S + 25), -(R_S - 25), zm - 15, zm + 15, fc="none", ec="#7a4b12", lw=0.9)
    d = s1_numbers(cfg)
    for pose, lab in (("park", "guide block at park"), ("capture_end", "anchor block at capture_end")):
        off = POSES[pose] - TIP_F
        if pose == "park":
            z1, z2 = d["top_guide_z"] - ALLOW - off, d["top_guide_z"] - off
        else:
            z1, z2 = d["anchor_z"] - off, d["anchor_z"] + ALLOW - off
        rect(-(R_S + 21), -(R_S - 21), z1, z2, fc="none", ec="0.3", lw=0.9, ls="--")
        ax.text(-(R_S + 30), (z1 + z2) / 2, lab, ha="right", va="center", fontsize=7)
    ax.plot([-R_S, -R_S], [-260, 140], color="0.3", lw=0.8, ls="-.")
    ax.text(-R_S, 145, f"screw axis r {R_S:.0f}", ha="center", fontsize=7)
    fr = fix["ring"]
    rect(BRG["seat_r"], RING_RO, *fr, fc="none", ec="#a02020", lw=0.9, ls=":")
    rect(76.2, 100, CAP_Z[0] - 25, CAP_Z[0], fc="none", ec="#a02020", lw=0.9, ls=":")
    ax.text(60, fr[0] - 22, f"(B): thrust bearing 152.4x200x25 under cap, seat shoulder z_F {fix['seat_z']:.0f}, ring z_F {fr[0]:.0f}..{fr[1]:.0f}",
            fontsize=7, color="#a02020")
    if sup:
        for x1, x2 in (SUP["in_plate"], SUP["out_plate"], SUP["m_plate"]):
            rect(x1, x2, sup["ring"][1], Z_AX_I + N17["hw"] + 3, fc="none", ec="#207020", lw=0.9, ls=":")
        for za in (Z_AX_D, Z_AX_I):
            rect(*SUP["cpl"], za - SUP["cpl_r"], za + SUP["cpl_r"], fc="none", ec="#207020", lw=0.9, ls=":")
        mf = SUP["m_plate"][1]
        rect(mf, mf + N23["L"], Z_AX_D - N23["hw"], Z_AX_D + N23["hw"], fc="none", ec="#207020", lw=0.9, ls=":")
        rect(mf, mf + N17["L"], Z_AX_I - N17["hw"], Z_AX_I + N17["hw"], fc="none", ec="#207020", lw=0.9, ls=":")
        ax.text(180, 120, "(A): bushing plates, couplings, motors moved out (green dotted)", fontsize=7, color="#207020")
    for z, t in ((0, "cap aft face z_F 0"), (CAP_Z[0], f"cap underside {CAP_Z[0]}"), (12, "drill flange top 12")):
        ax.axhline(z, color="0.6", lw=0.4)
        ax.text(300, z + 1, t, fontsize=7)
    ax.text(150, -205, "+r: section at theta 90 (motors)", fontsize=8)
    ax.text(-390, -205, "-r: section at theta 30 (screw)", fontsize=8)
    ax.set_aspect("equal"); ax.grid(lw=0.3)
    ax.set_xlim(-400, 400); ax.set_ylim(-260, 160)
    ax.set_xlabel("r (mm), signed by section"); ax.set_ylabel("z_F (mm)")
    ax.set_title("Step 12.1a fit r6 elevation (DECL solid; (A) green dotted; (B) red dotted)")
    fig.savefig(os.path.join(HERE, "fit_r6_elevation.png")); plt.close(fig)

if __name__ == "__main__":
    main()
