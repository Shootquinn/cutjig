"""PVC link pipes (bought 3/4 in Sch 40, ASTM D1785: OD 26.67, wall 2.87) as PartDesign Bodies (Step 8.75 B3a): six instances, two per link position
(t -20 and +20 in the link frame, r 150). Body.Placement = link azimuth (90, 210, 330); sketch in the link frame (s radial, t tangential).
Feature tree: Pad Pipe of an annulus sketch (circles D<od>, D<id>, named). No Boolean tool shapes.
Run: freecadcmd build_parts/pd_link_pipe.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

AZ = (90, 210, 330)
FEATS = {f"link_pipe_{a}_{k}": ["Pipe"] for a in AZ for k in (0, 1)}


def main():
    p = L.params()
    LK = pd.load_module("link")
    d = LK.dims(p)
    z0 = d["z_stab"] + d["h"] - d["depth"]
    pb = pd.PartBuild("link_pipe", FEATS)
    pb.preflight({f"link_pipe_{a}_{k}": LK.build_pipe(p, float(a), k) for a in AZ for k in (0, 1)})
    for a in AZ:
        for k in (0, 1):
            t = (-1 if k == 0 else 1) * d["pitch"] / 2.0
            b = pb.body(f"link_pipe_{a}_{k}", pd.azimuth(float(a)))
            sk = pb.sketch(b, "PipeSection", "XY", pd.off(0, 0, z0))
            pb.circle(sk, d["r"], t, d["pipe"][0], "od")
            pb.circle(sk, d["r"], t, d["pipe"][2], "id")
            pb.pad(b, sk, d["L"], "Pipe")
    pb.save()


pd.run(main)
