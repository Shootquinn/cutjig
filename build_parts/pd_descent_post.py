"""Descent posts a, b, c as PartDesign Bodies (Step 8.75, batch B2a): sawn 40 x 15 flat bar, plan = Quinn post outline, bottom on the arm plate top.
Tree: Post (Pad of the 4-vertex (s, t) outline), JointTaps (2 x D5.0 14 deep drilled up from the bottom face: the sketch is turned over, normal -z, sketch y = -t;
step8pd_ext_b2a.off_flip_x), PadTaps (2 x D5.0 12 deep from the top face). Body.Placement = column azimuth; the outline carries SIDE_ARM.
Run: freecadcmd build_parts/pd_descent_post.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b2a as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"descent_post_{x}": ["Post", "JointTaps", "PadTaps"] for x in "abc"}


def main():
    ext.install()
    p = L.params()
    g = lambda k: L.G(p, k)
    LS = pd.load_module("lift_stack")
    C = LS.C
    d = LS.dims(p)
    z1 = g("descent.arm_z") + d["D"] + g("frame_upper.descent_arm_thickness")            # plate top
    zp1 = d["q"]["descent_stop_post_c"]["bbox"][5]                                         # post top
    pbolt = g("descent.post_bolts")
    pb = pd.PartBuild("descent_post", FEATS)
    pb.preflight({f"descent_post_{x}": LS.build_descent_post(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"descent_post_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "PostOutline", "XY", pd.off(0, 0, z1))
        pb.poly(sk, LS.post_pts(x), "p", ("s", "t"))
        pb.pad(b, sk, zp1 - z1, "Post")
        pts = LS.pad_bolt_pts(x)
        sk = pb.sketch(b, "JointTapCentres", "XY", ext.off_flip_x(0, 0, z1))
        sk.Label2 = "Turned over about the sketch x axis (normal -z, drills up): sketch y = -t."
        for i, (s, t) in enumerate(pts):
            pb.circle(sk, s, -t, pbolt[1], f"j{i}")
        pb.hole(b, sk, pbolt[1], "JointTaps", depth=pbolt[4])
        sk = pb.sketch(b, "PadTapCentres", "XY", pd.off(0, 0, zp1))
        for i, (s, t) in enumerate(pts):
            pb.circle(sk, s, t, 5.0, f"u{i}")
        pb.hole(b, sk, 5.0, "PadTaps", depth=12.0)
    pb.save()


pd.run(main)
