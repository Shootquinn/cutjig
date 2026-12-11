"""Descent pads a, b, c as PartDesign Bodies (Step 8.75 pilot): parallelogram Pad from the Quinn post outline, then one Hole feature with
2 x D6.6 through and a D11 x 6.5 counterbore from the top face. Body.Placement = column azimuth; sketches in the column frame (s, t).
All three pads carry the same sketch in the column frame (SIDE_ARM -1 on every leg, DN 63 (z)); pad azimuths 124 / 4 / 244.
Run: freecadcmd build_parts/pd_descent_pad.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"descent_pad_{x}": ["Pad", "BoltHoles"] for x in "abc"}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    LS = pd.load_module("lift_stack")
    COL = LS.C.COL
    q = LS.dims(p)["q"]["descent_stop_c"]["bbox"]
    z0, z1 = q[2], q[5]
    cbd, cbh = g("descent.pad_cbore")
    bd = g("descent.pad_bolts")[1]
    pb = pd.PartBuild("descent_pad", FEATS)
    pb.preflight({f"descent_pad_{x}": LS.build_pad(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"descent_pad_{x}", pd.azimuth(COL[x]))
        sk = pb.sketch(b, "Outline", "XY", pd.off(0, 0, z0))
        pb.poly(sk, LS.post_pts(x), "p", ("s", "t"))
        pb.pad(b, sk, z1 - z0, "Pad")
        sk2 = pb.sketch(b, "BoltCentres", "XY", pd.off(0, 0, z1))
        for i, (s, t) in enumerate(LS.pad_bolt_pts(x)):
            pb.circle(sk2, s, t, bd, f"h{i}")
        pb.hole(b, sk2, bd, "BoltHoles", cbore=(cbd, cbh))
    pb.save()


pd.run(main)
