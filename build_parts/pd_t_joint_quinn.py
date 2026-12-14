"""Base T joint brackets t_joint_0 (x > 30) and t_joint_1 (x < -30) (Detail 12.7): Quinn's printed corner bracket, root 8020_bracket_v2_good.step imported
whole (jig2.frame.top_brackets), one each side of the stem where it meets the crossbar. Replaces the bought 8020-14089 envelope (pd_t_joint.py, superseded).
STEP geometry (MEASURED, see pd_frame_bracket.py): legs on faces y = 0 (normal -y) and z = 0 (normal -z), width along x (60.62, hole lines x 15.3 / 45.3).
Map, t_joint_0: bracket y -> world +x from the stem side face x 30; bracket z -> world -y from the crossbar -y face y 125.5; bracket x -> world -z about the
profile mid-height z 51.05 (proper rotation). t_joint_1 = t_joint_0 turned 180 deg about the line x 0, z 51.05 (bracket symmetric across its width).
Part::Feature per instance (frozen imported solid). Run: freecadcmd build_parts/pd_t_joint_quinn.py from the repo root (STEP8_PD_REBUILD=1)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import common  # noqa: E402

PLA = 1.24e-6      # kg/mm3
STEM_X, CROSS_Y, ZMID = 30.0, 125.5, 51.05


def placed(p, sign):
    import FreeCAD as App
    import Part
    src = common.ROOT / L.G(p, "jig2.frame.top_brackets")
    so = Part.read(str(src)).Solids[0].copy()
    bb = so.BoundBox
    so.translate(App.Vector(-(bb.XMin + bb.XMax) / 2, 0, 0))
    m = App.Matrix(0, 1, 0, STEM_X,
                   0, 0, -1, CROSS_Y,
                   -1, 0, 0, ZMID,
                   0, 0, 0, 1)
    assert abs(m.determinant() - 1.0) < 1e-9
    so.transformShape(m)
    if sign < 0:
        so.rotate(App.Vector(0, 0, ZMID), App.Vector(0, 1, 0), 180.0)
    return so


def main():
    p = L.params()
    shapes = [("t_joint_0", placed(p, 1)), ("t_joint_1", placed(p, -1))]
    for iid, s in shapes:
        bb = s.BoundBox
        print(iid, [round(v, 2) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)], round(s.Volume, 1), s.isValid(), flush=True)
    pd.proxy_part("t_joint", shapes, "root 8020_bracket_v2_good.step (Quinn), imported whole")
    L.export_part("t_joint", shapes, {
        "module": "build_parts/pd_t_joint_quinn.py", "source": "root 8020_bracket_v2_good.step (Quinn's printed corner bracket), shape as exported",
        "make": "printed PLA (Quinn's design), 2 off at the base T, printed from his STEP", "material": "printed",
        "mass_kg": {i: round(s.Volume * PLA, 4) for i, s in shapes},
        "features": ["one each side of the stem at the crossbar: leg on the stem side face (x +-30, slots z 36.05 / 66.05), leg on the crossbar -y face (y 125.5)",
                     "2 x 3 M6 holes per leg into roll-in T-nuts; no bought 14089"]})
    print("TJOINT_QUINN_OK t_joint 2", flush=True)


pd.run(main)
