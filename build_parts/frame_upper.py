"""Step 8.6 frame_upper: column weldment (M-7: tube 60 x 60 x 4, foot plate 210 x 210 x 10, column-top stub), tie ring weldment (M-8:
two flanges 5, two webs 3, three internal stubs) and the six HGR15 rail runs (3 x 701.4, 3 x 762.8, cut from HGR15 1200).
Work order rows 14, 15, 16 (research/sean/cr_scratch/step8.4_engineer_work_order.md 1.2, 6.2, 7.1). Placement from Quinn's 12.4 solids
(research/quinn/sketch3d/out/solids_start.json, z_S) and params. Built in the column frame (step8col), rotated to each column azimuth.
Run under freecadcmd through build_parts/step8_build.py (STEP8_PARTS=frame_upper)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

S_IN, S_OUT, T_HALF = 260.0, 320.0, 30.0       # tube faces in the column frame (frame_upper.radius 290 +- profile.width / 2)


def dims(p):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    D = g("jig.datum_a_above_floor")
    pitch, end = g("guide.rail_bolt_pitch"), g("guide.rail_bolt_end")
    up0 = q["rail_a"]["bbox"][2]
    lo0 = q["rail_low_a"]["bbox"][5] - g("guide.rail_length_low")      # S4: one cut length; top end kept at Quinn's rail_low top z_S 953.79
    n_up = int(math.floor((g("guide.rail_length") - 2 * end) / pitch + 1e-9)) + 1
    n_lo = int(math.floor((g("guide.rail_length_low") - 2 * end) / pitch + 1e-9)) + 1
    return {
        "D": D, "wall": g("frame_upper.member_wall"), "plate_t": g("frame_upper.foot_plate_thickness"),
        "plate": (g("frame_upper.foot_plate_y"), g("frame_upper.foot_plate_x")),
        "z_foot": D, "z_tube0": D + g("frame_upper.foot_plate_thickness"), "z_top": g("frame_upper.top_tie_z") + D,
        "box_h": g("frame_upper.tie_box_height"), "tf": g("frame_upper.tie_flange_thickness"), "tw": g("frame_upper.tie_web_thickness"),
        "r_out": g("frame_upper.tie_plate_r_out"), "r_in": g("frame_upper.tie_plate_r_in"),
        "rail_up": (up0, g("guide.rail_length")), "rail_lo": (lo0, g("guide.rail_length_low")),
        "z_rail_up": [up0 + end + k * pitch for k in range(n_up)], "z_rail_lo": [lo0 + end + k * pitch for k in range(n_lo)],
        "tap": g("guide.rail_bolt_tap_drill"),
        "seat_s": g("loadcell.clamp_bolt_s"), "seat_z": [z + D for z in g("loadcell.clamp_bolt_z")],
        "near": g("loadcell.hole_near"), "far": g("loadcell.hole_far"),
        "gus_d": g("base.foot_gusset_sleeve")[1],
        "cleat": g("descent.cleat_bolts"), "arm_z": g("descent.arm_z") + D, "arm_t": g("frame_upper.descent_arm_thickness"),
        "tg": g("top_guide.column_bolts"), "tg_z": g("jackscrew.guide_bearing_z") + D,
        "m8": g("foot.m8_hole"), "rows": g("frame_upper.foot_bolt_rows"), "slot": g("frame_upper.foot_bolt_slot_x"),
        "R": g("frame_upper.radius"),
        "cap": g("frame_upper.cap_plate_thickness"), "tie_t": g("frame_upper.tie_ring_thickness"), "tie_b": g("frame_upper.tie_bolts"),
        "cleat_z": [z + D for z in g("descent.cleat_bolt_z")],
    }


# gusset joints, MEASURED from the 8.5 foot_gusset build (results/probes/step8_parts.json, column frame): tube holes s 290, z_S 121.05 / 161.05;
# flange holes through the foot plate at (s 375, |t| 60) and (s 300, |t| 65)
GUSSET_TUBE_Z = (121.05, 161.05)
GUSSET_PLATE_ST = ((375.0, 60.0), (300.0, 65.0))
CLEAT_S = 290.0                   # cleat through-bolts along t on the tube centreline (column frame s; O1, Designer gate 3(a))
TIE_ST = [(272.0, -18.0), (272.0, 18.0), (308.0, -18.0), (308.0, 18.0)]   # S3 tie bolts, column frame
TG_T = 15.0                       # top-guide through-bolts at t +-15


def build_column(p, x):
    d = dims(p)
    w = d["wall"]
    R = d["R"]
    ly, lx = d["plate"]
    zc0 = d["z_top"] - d["cap"]                                      # S3: tube shortened by the cap plate, cap welded on top
    tube = C.cut(C.box(S_IN, S_OUT, -T_HALF, T_HALF, d["z_tube0"], zc0),
                 [C.box(S_IN + w, S_OUT - w, -T_HALF + w, T_HALF - w, d["z_tube0"] - 1, zc0 + 1)])
    cap = C.box(S_IN, S_OUT, -T_HALF, T_HALF, zc0 - 0.01, d["z_top"])
    plate = C.box(R - ly / 2, R + ly / 2, -lx / 2, lx / 2, d["z_foot"], d["z_tube0"])
    body = C.fuse([tube, plate, cap])
    tools, holes = [], []
    # rail runs, M4 tapped through the inboard wall
    for zs, tag in ((d["z_rail_up"], "rail upper"), (d["z_rail_lo"], "rail lower")):
        for z in zs:
            tools.append(C.scyl(S_IN - 1, S_IN + w + 1, 0.0, z, d["tap"] / 2))
            holes.append((tag, d["tap"], "s", S_IN + w / 2, 0.0, z))
    # load-cell seat: near wall 14.2 on the seat side, far wall 9.0
    sg = C.SIDE_SEAT[x]
    for z in d["seat_z"]:
        tools.append(C.tcyl(sg * (T_HALF - w - 1), sg * (T_HALF + 1), d["seat_s"], z, d["near"] / 2))
        tools.append(C.tcyl(-sg * (T_HALF - w - 1), -sg * (T_HALF + 1), d["seat_s"], z, d["far"] / 2))
    # foot gussets: M8 through both side walls
    for z in GUSSET_TUBE_Z:
        tools.append(C.tcyl(-T_HALF - 1, T_HALF + 1, R, z, d["gus_d"] / 2))
    # descent cleat: near wall 14.2 (arm side), far wall 9.0
    sa = C.SIDE_ARM[x]
    for zc in d["cleat_z"]:
        tools.append(C.tcyl(sa * (T_HALF - w - 1), sa * (T_HALF + 1), CLEAT_S, zc, d["cleat"][1] / 2))
        tools.append(C.tcyl(-sa * (T_HALF - w - 1), -sa * (T_HALF + 1), CLEAT_S, zc, d["cleat"][2] / 2))
    # top guide: inboard (near) wall 14.2 for the crush sleeve, outer (far) wall 9.0; heads on the outer face (O2)
    for t in (-TG_T, TG_T):
        tools.append(C.scyl(S_IN - 1, S_IN + w + 1, t, d["tg_z"], d["tg"][1] / 2))
        tools.append(C.scyl(S_OUT - w - 1, S_OUT + 1, t, d["tg_z"], d["tg"][2] / 2))
    # cap plate: 4 x M8 tapped through (S3)
    for s, t in TIE_ST:
        tools.append(C.zcyl(s, t, d["tie_b"][2] / 2, zc0 - 1, d["z_top"] + 1))
    # foot plate: 8 x M8 clearance on the slot lines (+-60, +-90 about R), 4 x gusset flange holes
    for a in d["rows"]:
        for sgn in (-1, 1):
            for t in (-d["slot"], d["slot"]):
                tools.append(C.zcyl(R + sgn * a, t, d["m8"] / 2, d["z_foot"] - 1, d["z_tube0"] + 1))
    for s, t in GUSSET_PLATE_ST:
        for sgn in (-1, 1):
            tools.append(C.zcyl(s, sgn * t, 9.0 / 2, d["z_foot"] - 1, d["z_tube0"] + 1))
    return C.solid(C.place(C.cut(body, tools), x))


def build_tie_ring(p):
    import Part
    d = dims(p)
    z0, z1 = d["z_top"], d["z_top"] + d["tie_t"]                  # S3: flat laser-cut S355 ring on the column cap plates
    ring = Part.makeCylinder(d["r_out"], z1 - z0, C.V(0, 0, z0)).cut(Part.makeCylinder(d["r_in"], z1 - z0 + 2, C.V(0, 0, z0 - 1)))
    tools = []
    for x in "abc":
        for s, t in TIE_ST:
            tools.append(C.place(C.zcyl(s, t, d["tie_b"][1] / 2, z0 - 1, z1 + 1), x))
    return C.solid(C.cut(ring, tools))


def build_rail(p, x, run):
    d = dims(p)
    z0, Lr = d["rail_up"] if run == "upper" else d["rail_lo"]
    zs = d["z_rail_up"] if run == "upper" else d["z_rail_lo"]
    s0, s1 = 245.0, 260.0                     # HGR15 15 x 15 on the inboard face (Quinn rail_<x> s 245 to 260)
    bar = C.box(s0, s1, -7.5, 7.5, z0, z0 + Lr)
    tools = []
    for z in zs:                              # HGR15 catalogue hole: D4.5 through, counterbore D7.5 x 5.3 from the top (carriage) face
        tools.append(C.scyl(s0 - 1, s1 + 1, 0.0, z, 2.25))
        tools.append(C.scyl(s0 - 1, s0 + 5.3, 0.0, z, 3.75))
    return C.solid(C.place(C.cut(bar, tools), x))


def export(p=None):
    p = p or L.params()
    d = dims(p)
    cols = [(f"column_{x}", build_column(p, x)) for x in "abc"]
    L.export_part("column", cols, {
        "module": "build_parts/frame_upper.py", "make": "steel tube weldment (columns + tie ring, one fixture)", "material": "steel",
        "features": ["tube 60 x 60 x 4, z_S %.2f to %.2f, axis r %.1f" % (d["z_tube0"], d["z_top"], d["R"]),
                     "foot plate 210 x 210 x 10, 8 x D9 at +-60 / +-90 on the slot lines +-15 (frame_upper.foot_bolts_<x>), 4 x D9.0 M8 clearance for the gusset flanges (nuts under the plate overhang)",
                     "rail M4 tapped (D3.3) through the inboard wall: 12 upper (z_S %.2f + 60 k), 13 lower (z_S %.2f + 60 k)" % (d["z_rail_up"][0], d["z_rail_lo"][0]),
                     "load-cell seat 2 x M8: near wall D14.2 (spacer sleeve), far wall D9.0 at s 278, z_S %s" % d["seat_z"],
                     "foot gussets 2 x D8.5 through both side walls at s 290, z_S 121.05 / 161.05",
                     "descent cleat 2 x M8: near wall D14.2 (crush sleeve), far wall D9.0 at s 290, z_S %.1f / %.1f" % tuple(d["cleat_z"]),
                     "top guide 2 x M8 at t +-15, z_S %.2f: inboard wall D14.2 (14 OD crush sleeve s 260 to 316), outer wall D9.0, heads outside" % d["tg_z"],
                     "cap plate 60 x 60 x 12 on the tube top, z_S %.2f to %.2f, 4 x M8 tapped (D6.8) for the flat tie ring" % (d["z_top"] - d["cap"], d["z_top"]),
                     "WELD: foot plate to tube, fillet a4 all round (both faces of the joint); cap plate to tube top, fillet a4 all round, outside "
                     "(frame_upper.weld_sequence); rails fitted after, seat dialled on both rail faces (s and t) to 0.283 per run"]})
    L.export_part("tie_ring", [("tie_ring", build_tie_ring(p))], {
        "module": "build_parts/frame_upper.py", "make": "flat S355 ring, laser cut, bolted to the column caps (S3)", "material": "steel",
        "features": ["flat ring r 200 to 326, 12 thick, z_S %.2f to %.2f (Sean S3, 2026-12-08)" % (d["z_top"], d["z_top"] + d["tie_t"]),
                     "3 x 4 x D9.0 on each column cap (s 272 / 308, t +-18): M8 x 25 8.8 into the tapped cap",
                     "2 x D8 H7 dowels per column reamed through ring and cap at fit-up (t +-18, s 290), not cut in the laser blank",
                     "no welds (retires the box's stub and top-flange welds)"]})
    rails = [(f"rail_upper_{x}", build_rail(p, x, "upper")) for x in "abc"] + [(f"rail_lower_{x}", build_rail(p, x, "lower")) for x in "abc"]
    L.export_part("rail", rails, {
        "module": "build_parts/frame_upper.py", "make": "bought HGR15, cut", "material": "steel",
        "features": ["HGR15 drawn as its 15 x 15 envelope", "all six runs 701.4 (12 holes) (Sean S4), one run per HGR15 1200 rail (2 x 701.4 = 1402.8 > 1200), offcut 498.6",
                     "catalogue holes D4.5 through, counterbore D7.5 x 5.3, pitch 60, end 20 at the bottom, 21.4 / 22.8 at the cut top end",
                     "M4 x 16 ISO 4762 into the column wall taps"]})


if __name__ in ("__main__", "frame_upper"):
    export()
