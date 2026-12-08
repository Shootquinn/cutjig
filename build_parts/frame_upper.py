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
    up0, lo0 = q["rail_a"]["bbox"][2], q["rail_low_a"]["bbox"][2]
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
    }


# gusset joints, MEASURED from the 8.5 foot_gusset build (results/probes/step8_parts.json, column frame): tube holes s 290, z_S 121.05 / 161.05;
# flange holes through the foot plate at (s 375, |t| 60) and (s 300, |t| 65)
GUSSET_TUBE_Z = (121.05, 161.05)
GUSSET_PLATE_ST = ((375.0, 60.0), (300.0, 65.0))
CLEAT_S = (280.0, 300.0)          # cleat through-bolts along t (column frame s)
TG_T = 15.0                       # top-guide through-bolts at t +-15


def build_column(p, x):
    d = dims(p)
    w = d["wall"]
    R = d["R"]
    ly, lx = d["plate"]
    tube = C.cut(C.box(S_IN, S_OUT, -T_HALF, T_HALF, d["z_tube0"], d["z_top"]),
                 [C.box(S_IN + w, S_OUT - w, -T_HALF + w, T_HALF - w, d["z_tube0"] - 1, d["z_top"] + 1)])
    plate = C.box(R - ly / 2, R + ly / 2, -lx / 2, lx / 2, d["z_foot"], d["z_tube0"])
    body = C.fuse([tube, plate])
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
    zc = d["arm_z"] + d["arm_t"] / 2
    for s in CLEAT_S:
        tools.append(C.tcyl(sa * (T_HALF - w - 1), sa * (T_HALF + 1), s, zc, d["cleat"][1] / 2))
        tools.append(C.tcyl(-sa * (T_HALF - w - 1), -sa * (T_HALF + 1), s, zc, d["cleat"][2] / 2))
    # top guide: 2 x 9.0 along s through both walls
    for t in (-TG_T, TG_T):
        tools.append(C.scyl(S_IN - 1, S_OUT + 1, t, d["tg_z"], d["tg"][1] / 2))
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
    z0, z1 = d["z_top"], d["z_top"] + d["box_h"]
    outer = Part.makeCylinder(d["r_out"], z1 - z0, C.V(0, 0, z0)).cut(Part.makeCylinder(d["r_in"], z1 - z0 + 2, C.V(0, 0, z0 - 1)))
    void = Part.makeCylinder(d["r_out"] - d["tw"], z1 - z0 - 2 * d["tf"], C.V(0, 0, z0 + d["tf"])).cut(
        Part.makeCylinder(d["r_in"] + d["tw"], z1 - z0, C.V(0, 0, z0 - 1)))
    ring = outer.cut(void)
    w = d["wall"]
    stubs = []
    for x in "abc":   # 60 x 60 x 4 stubs over each column, welded to both flanges (frame_upper.weld_sequence)
        st = C.cut(C.box(S_IN, S_OUT, -T_HALF, T_HALF, z0 + d["tf"], z1 - d["tf"]),
                   [C.box(S_IN + w, S_OUT - w, -T_HALF + w, T_HALF - w, z0, z1)])
        stubs.append(C.place(st, x))
    ring = C.fuse([ring] + stubs)
    vents = []
    for th in (90.0, 210.0, 330.0):   # 3 x D6 vent holes in the bottom flange between the columns (closed welded box)
        r = (d["r_in"] + d["r_out"]) / 2.0
        vents.append(Part.makeCylinder(3.0, d["tf"] + 2, C.V(r * math.cos(math.radians(th)), r * math.sin(math.radians(th)), z0 - 1)))
    return C.solid(C.cut(ring, vents))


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
                     "descent cleat 2 x M8: near wall D14.2, far wall D9.0 at s 280 / 300, z_S %.2f" % (d["arm_z"] + d["arm_t"] / 2),
                     "top guide 2 x D9.0 through both walls along s at t +-15, z_S %.2f" % d["tg_z"],
                     "WELD: foot plate to tube, fillet a4 all round (both faces of the joint); tube top to the tie-ring bottom flange, fillet a4 all round "
                     "(frame_upper.weld_sequence: in the column fixture, top flange last); rails fitted after welding, seat dialled to 0.283 per run"]})
    L.export_part("tie_ring", [("tie_ring", build_tie_ring(p))], {
        "module": "build_parts/frame_upper.py", "make": "steel weldment (with the columns)", "material": "steel",
        "features": ["box ring r 200 to 326, 50 high: flanges 5 (S355 laser-cut annuli), webs 3 (rolled strip) at r 200 to 203 and 323 to 326",
                     "3 internal 60 x 60 x 4 stubs over the columns, welded to both flanges", "3 x D6 vent holes in the bottom flange at 90 / 210 / 330",
                     "WELD: webs to flanges fillet a3 both sides (inside before the top flange), stubs to both flanges fillet a3, column tops to the bottom "
                     "flange fillet a4 all round; top flange last (frame_upper.weld_sequence)"]})
    rails = [(f"rail_upper_{x}", build_rail(p, x, "upper")) for x in "abc"] + [(f"rail_lower_{x}", build_rail(p, x, "lower")) for x in "abc"]
    L.export_part("rail", rails, {
        "module": "build_parts/frame_upper.py", "make": "bought HGR15, cut", "material": "steel",
        "features": ["HGR15 drawn as its 15 x 15 envelope", "upper runs 701.4 (12 holes), lower runs 762.8 (13 holes), cut from HGR15 1200 (two kits)",
                     "catalogue holes D4.5 through, counterbore D7.5 x 5.3, pitch 60, end 20 at the bottom, 21.4 / 22.8 at the cut top end",
                     "M4 x 16 ISO 4762 into the column wall taps"]})


if __name__ in ("__main__", "frame_upper"):
    export()
