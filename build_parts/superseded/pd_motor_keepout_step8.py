"""Motor keep-out prisms a, b, c as PartDesign Bodies (Step 8.75 B3b). The record marks the part as a keep-out envelope ("keep-out prism (not a part)", material none):
a probe solid, drawn as a Body with one Pad. Column frame (s radial, t tangential), Body.Placement = column azimuth.
Tree: Pad Envelope (42.3 square on the screw axis, liftmotor.rear_keepout = 95 long, from z_face - 95 up to the motor mounting face). No Boolean tool shapes.
Run: freecadcmd build_parts/pd_motor_keepout.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"motor_keepout_{x}": ["Envelope"] for x in "abc"}


def main():
    p = L.params()
    LS = pd.load_module("lift_stack")
    d = LS.dims(p)
    a = d["face"] / 2
    rj, z1 = d["rj"], d["face_z"]
    ko = L.G(p, "liftmotor.rear_keepout")
    pb = pd.PartBuild("motor_keepout", FEATS)
    pb.preflight({f"motor_keepout_{x}": LS.keepout(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"motor_keepout_{x}", pd.azimuth(LS.C.COL[x]))
        sk = pb.sketch(b, "EnvelopeOutline", "XY", pd.off(0, 0, z1 - ko))
        pb.poly(sk, [(rj - a, -a), (rj + a, -a), (rj + a, a), (rj - a, a)], "p", ("s", "t"))
        pb.pad(b, sk, ko, "Envelope")
    pb.save()


pd.run(main)
