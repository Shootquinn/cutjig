"""PTFE washer as a PartDesign Body (Step 8.75 pilot). One instance 'washer'; geometry from step8lib params()/derived() as washer.step8_washer.
Run: freecadcmd build_parts/pd_washer.py from the repo root. Sentinel STEP8_PD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"washer": ["Ring", "TabNotch"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    ref, rec = pd.load_module("washer").step8_washer(p)
    pb = pd.PartBuild("washer", FEATS)
    pb.preflight({"washer": ref})
    z0, t, ri, ro = rec["z0"], g("washer.thickness"), q["washer_ri"], q["washer_ro"]
    b = pb.body("washer")
    sk = pb.sketch(b, "RingProfile", "XZ")                       # (r, z) in the XZ plane, revolved about the jig axis
    pb.poly(sk, [(ri, z0), (ro, z0), (ro, z0 + t), (ri, z0 + t)], "p", ("r", "z"))
    pb.revolve(b, sk, "Ring")
    nd, nw = g("washer.notch_depth"), g("washer.notch_width")     # tab notch at the key azimuth, cut 1 mm over each face
    sk2 = pb.sketch(b, "NotchProfile", "XY", pd.off(0, 0, z0 + t + 1.0, spin=q["key_az"]))
    pb.poly(sk2, [(ro - nd, -nw / 2), (ro + 1.0, -nw / 2), (ro + 1.0, nw / 2), (ro - nd, nw / 2)], "n", ("r", "w"))
    pb.pocket(b, sk2, t + 2.0, "TabNotch")
    pb.save()


pd.run(main)
