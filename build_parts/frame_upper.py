"""Step 8.6.3 frame_upper: three whole 1540 30-6060 columns at R 311 standing on the T frame (ruling 17, no cut, no weld) and the six uncut HGR15 1200 rails
(two per column, lift rail at t -15, stabilizer rail at t +15 on the inboard face). Replaces the tube column weldment, the foot plates, the cap plates, the
flat tie ring and the cut rail runs (retired). Column frame step8col (s radial, t tangential CCW, z_S). Run through step8_build.py (STEP8_PARTS=frame_upper)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import common  # noqa: E402
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

HALF = 30.0
RAIL_W = 15.0


def dims(p):
    g = lambda k: L.G(p, k)
    D = g("jig.datum_a_above_floor")
    pitch, end = g("guide.rail_bolt_pitch"), g("guide.rail_bolt_end")
    z0, zl0 = g("guide.rail_z")[0] + D, g("guide.lift_rail_z")[0] + D       # stabilizer rail and lift rail bottoms (Step 8.75 S-4, DN 63 (o): lift rails 5 higher)
    n = int(math.floor((g("guide.rail_length") - 2 * end) / pitch + 1e-9)) + 1
    return {"D": D, "R": g("frame_upper.radius"), "len": g("frame_upper.column_length"), "z0": z0, "zl0": zl0, "L": g("guide.rail_length"),
            "zs": [z0 + end + k * pitch for k in range(n)], "zls": [zl0 + end + k * pitch for k in range(n)], "near": g("loadcell.hole_near"), "far": g("loadcell.hole_far"),
            "seat_s": g("loadcell.clamp_bolt_s"), "seat_z": [z + D for z in g("loadcell.clamp_bolt_z")],
            "cl": g("descent.cleat_bolts"), "cl_s": g("descent.cleat_bolt_s"), "cl_z": [z + D for z in g("descent.cleat_bolt_z")]}


def build_column(p, x):
    d = dims(p)
    prof = common.build_profile(d["len"], p)          # section centred on the axis, along +Z from 0
    prof.translate(C.V(0, 0, d["D"]))
    sh = prof.copy()
    sh.translate(C.V(d["R"], 0, 0))                   # column frame: axis at s = R, t = 0
    tools = []
    sg = C.SIDE_SEAT[x]
    for z in d["seat_z"]:                             # load-cell seat clamp bolts through the whole profile (M8 along t)
        tools.append(C.tcyl(-HALF - 1, HALF + 1, d["seat_s"], z, d["near"] / 2))
    for s, z in zip(d["cl_s"], d["cl_z"]):            # cleat block bolts (M8 along t)
        tools.append(C.tcyl(-HALF - 1, HALF + 1, s, z, d["cl"][1] / 2))
    return C.solid(C.place(C.cut(sh, tools), x))


def build_rail(p, x, t_c):
    d = dims(p)
    lift = t_c == L.G(p, "guide.lift_rail_t")
    z0, zs = (d["zl0"], d["zls"]) if lift else (d["z0"], d["zs"])
    s0 = d["R"] - HALF - RAIL_W
    s1 = d["R"] - HALF
    bar = C.box(s0, s1, t_c - RAIL_W / 2, t_c + RAIL_W / 2, z0, z0 + d["L"])
    tools = []
    for z in zs:             # catalogue hole D4.5 through, counterbore D7.5 x 5.3 from the carriage (inboard) face
        tools.append(C.scyl(s0 - 1, s1 + 1, t_c, z, 2.25))
        tools.append(C.scyl(s0 - 1, s0 + 5.3, t_c, z, 3.75))
    return C.solid(C.place(C.cut(bar, tools), x))


def export(p=None):
    p = p or L.params()
    d = dims(p)
    L.export_part("column", [(f"column_{x}", build_column(p, x)) for x in "abc"], {
        "module": "build_parts/frame_upper.py", "make": "whole 1540 30-6060, no weld (rulings 11, 17)", "material": "aluminium",
        "features": ["whole stock 1540, z_S %.2f to %.2f, axis r %.1f, foot on the T frame bar inside the printed saddle" % (d["D"], d["D"] + d["len"], d["R"]),
                     "load-cell seat 2 x D%.1f through the profile at s %.1f, z_S %s" % (d["near"], d["seat_s"], d["seat_z"]),
                     "cleat block %d x D%.1f through the profile along t at s %s, z_S %s (one line at s 311, z pitch 40 / 30 / 20; M8 10.9, heads on the block, nuts on the far flank)" % (d["cl"][0], d["cl"][1], d["cl_s"], d["cl_z"]),
                     "no rail holes, no foot holes: rails sit on M4 drop-in T-nuts in the inboard slots, the saddle on roll-in T-nuts"]})
    rails = [(f"rail_lift_{x}", build_rail(p, x, L.G(p, "guide.lift_rail_t"))) for x in "abc"] + \
            [(f"rail_stab_{x}", build_rail(p, x, L.G(p, "guide.stab_rail_t"))) for x in "abc"]
    L.export_part("rail", rails, {
        "module": "build_parts/frame_upper.py", "make": "bought HGR15, uncut 1200, two per column (ruling 4)", "material": "steel",
        "features": ["HGR15 drawn as its 15 x 15 envelope, 1200 uncut, stabilizer z_S %.2f to %.2f, lift z_S %.2f to %.2f" % (d["z0"], d["z0"] + d["L"], d["zl0"], d["zl0"] + d["L"]),
                     "%d catalogue holes D4.5 through, counterbore D7.5 x 5.3, pitch 60, end 20" % len(d["zs"]),
                     "lift rail t -15, stabilizer rail t +15 (the two inboard slot lines); M4 x 16 into drop-in T-nuts, tower inserts above the column top"]})


if __name__ in ("__main__", "frame_upper"):
    export()
