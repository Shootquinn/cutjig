"""T-frame stem as a PartDesign Body (Step 8.75 pilot): the 30-6060 section padded 644 mm along +y from y_end. Sketch on the XZ plane turned over
(flip: x -> -x, normal +y), offset (0, zc, -y_end) places the section centre on the stem centreline.
Run: freecadcmd build_parts/pd_t_stem.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"t_stem": ["Bar"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    FT = pd.load_module("frame_t")
    _, stem = FT.build_bars(p)
    pb = pd.PartBuild("t_stem", FEATS)
    pb.preflight({"t_stem": stem})
    D, h = g("jig.datum_a_above_floor"), g("profile.height")
    sl, y_end = g("base.t_stem")
    b = pb.body("t_stem")
    sk = pb.sketch(b, "Section30x60", "XZ", pd.off(0, D - h / 2.0, -y_end, flip=True))
    n, j = pb.from_face(sk, pd.section_face(p))
    print(f"SECTION {n} edges, {j} Block constraints", flush=True)
    pb.pad(b, sk, sl, "Bar")
    pb.save()


pd.run(main)
