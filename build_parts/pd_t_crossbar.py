"""T-frame crossbar as a PartDesign Body (Step 8.75 pilot): the 30-6060 section (common.build_profile, transcribed into a frozen sketch: one Block per edge) padded 952 mm
along +x. Sketch on the YZ plane (x -> y, y -> z, normal +x); offset (yc, zc, -L/2) puts the section centre at the bar centreline.
Run: freecadcmd build_parts/pd_t_crossbar.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"t_crossbar": ["Bar"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    FT = pd.load_module("frame_t")
    cross, _ = FT.build_bars(p)
    pb = pd.PartBuild("t_crossbar", FEATS)
    pb.preflight({"t_crossbar": cross})
    D, h = g("jig.datum_a_above_floor"), g("profile.height")
    xl, yc = g("base.t_crossbar")
    b = pb.body("t_crossbar")
    sk = pb.sketch(b, "Section30x60", "YZ", pd.off(yc, D - h / 2.0, -xl / 2.0))
    n, j = pb.from_face(sk, pd.section_face(p))
    print(f"SECTION {n} edges, {j} Block constraints", flush=True)
    pb.pad(b, sk, xl, "Bar")
    pb.save()


pd.run(main)
