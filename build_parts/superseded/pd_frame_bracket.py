"""Top-frame corner brackets (Detail 12.7 lane 1): Quinn's printed bracket, root 8020_bracket_v2_good.step imported whole as a solid (jig2.frame.top_brackets),
2 per column (6): vertical leg on the column +t / -t face, horizontal leg under the top bar. Ids frame_bracket_<x>_p (+t face), frame_bracket_<x>_m (-t face).
STEP geometry (MEASURED): 60.62 (x) x 136.41 (y) x 136.41 (z); mounting faces y = 0 (normal -y, holes along y at z 42.6 / 82.3 / 122.0) and z = 0 (normal -z, holes
along z at y 42.6 / 82.3 / 122.0), hole lines x 15.3 / 45.3 (30 apart = the 6060 slot pitch); body in y > 0, z > 0.
Column frame map, +t bracket: s = 341.31 - x, t = 30 + y, z_S = 1621.05 - z (180 deg about y, no mirror): y = 0 face on the column +t face, z = 0 face up against the bar
bottom, leg holes on the side slots s 296 / 326 at z_S 1578.45 / 1538.75 / 1499.05 and on the bar bottom slots at t 72.6 / 112.3 / 152.0. The -t bracket is the +t one
turned 180 deg about the column axis. Part::Feature per instance, jig frame (frozen imported solid, no Body).
Run: freecadcmd build_parts/pd_frame_bracket.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import common  # noqa: E402

PLA = 1.24e-6      # kg/mm3


def placed(p, x, side):
    import FreeCAD as App
    import Part
    g = lambda k: L.G(p, k)
    R, ztop = g("frame_upper.radius"), g("jig2.frame.column_z")[1]
    src = common.ROOT / g("jig2.frame.top_brackets")
    s = Part.read(str(src))
    so = s.Solids[0].copy()
    bb = so.BoundBox
    xc = (bb.XMin + bb.XMax) / 2
    so.translate(App.Vector(-xc, 0, 0))                                      # x centred
    so.rotate(App.Vector(), App.Vector(0, 1, 0), 180.0)                       # x -> -x, z -> -z
    so.translate(App.Vector(R, 30.0, ztop))                                  # y = 0 face on t = 30, z = 0 face at the column top
    if side == "m":
        so.rotate(App.Vector(R, 0, 0), App.Vector(0, 0, 1), 180.0)
    so.rotate(App.Vector(), App.Vector(0, 0, 1), pd.load_module("frame_upper").C.COL[x])
    return so


def main():
    p = L.params()
    shapes = [(f"frame_bracket_{x}_{sd}", placed(p, x, sd)) for x in "abc" for sd in "pm"]
    pd.proxy_part("frame_bracket", shapes, "root 8020_bracket_v2_good.step (Quinn), imported whole")
    vol = shapes[0][1].Volume
    L.export_part("frame_bracket", shapes, {
        "module": "build_parts/pd_frame_bracket.py", "source": "root 8020_bracket_v2_good.step (Quinn's printed corner bracket), shape as exported",
        "make": "printed PLA (Quinn's design), 6 off, printed from his STEP", "material": "printed",
        "mass_kg": {i: round(vol * PLA, 4) for i, _ in shapes},
        "features": ["2 per column: vertical leg on the column +t / -t face (side slots s 296 / 326, z_S 1484.64 to 1621.05), horizontal leg under the top bar (bar bottom slots)",
                     "2 x 3 M6 holes per leg (hole lines s 296 / 326) into roll-in T-nuts; no bought 14089"]})
    print("LANE1_EXPORT_OK frame_bracket 6", flush=True)


pd.run(main)
