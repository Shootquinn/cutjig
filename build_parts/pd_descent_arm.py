"""Descent arms a, b, c as PartDesign Bodies (Step 8.75, batch B2a): 20 thick steel plate (bar, tie, tongue in one outline) and three D6.6 holes.
Tree: Plate (Pad of the 10-vertex (s, t) outline on the XY plane at the plate bottom), Holes (Hole D6.6 through from the plate top: the keeper hole in the tongue
and the two post joint bolt holes). The post is its own part (descent_post). Body.Placement = column azimuth; SIDE_ARM sign per column (a +1, b -1, c +1).
Run: freecadcmd build_parts/pd_descent_arm.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b2a as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"descent_arm_{x}": ["Plate", "Holes"] for x in "abc"}


def main():
    ext.install()
    p = L.params()
    g = lambda k: L.G(p, k)
    LS = pd.load_module("lift_stack")
    C = LS.C
    d = LS.dims(p)
    z0 = g("descent.arm_z") + d["D"]
    th = g("frame_upper.descent_arm_thickness")
    z1 = z0 + th
    ch, pw, pdp, s_blk, keeper = g("descent.cleat_block")
    s_end = g("frame_upper.radius") + LS.ARM_END
    pbolt = g("descent.post_bolts")
    assert abs(keeper[0] - pbolt[2]) < 1e-9, "keeper and post-bolt holes differ in diameter: one Hole feature needs one diameter"
    # union of bar (s 173.76..272, |t| 70.96..110.96), tie (s 263..s_end, |t| 62..108) and tongue (s s_blk..s_end, |t| T1-pdp..T1+0.5), |t| positive
    ol = [(173.76, 70.96), (263.0, 70.96), (263.0, 62.0), (s_blk, 62.0), (s_blk, LS.BLOCK_T1 - pdp), (s_end, LS.BLOCK_T1 - pdp), (s_end, 108.0), (272.0, 108.0), (272.0, 110.96), (173.76, 110.96)]
    pb = pd.PartBuild("descent_arm", FEATS)
    pb.preflight({f"descent_arm_{x}": LS.build_descent_arm(p, x) for x in "abc"})
    for x in "abc":
        sa = C.SIDE_ARM[x]
        b = pb.body(f"descent_arm_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "PlateOutline", "XY", pd.off(0, 0, z0))
        pb.poly(sk, [(s, sa * t) for s, t in ol], "p", ("s", "t"))
        pb.pad(b, sk, th, "Plate")
        sk = pb.sketch(b, "HoleCentres", "XY", pd.off(0, 0, z1))
        pb.circle(sk, LS.keeper_s(p), sa * (LS.BLOCK_T1 - pdp / 2.0), keeper[0], "kp")
        for i, (s, t) in enumerate(LS.pad_bolt_pts(x)):
            pb.circle(sk, s, t, pbolt[2], f"pj{i}")
        pb.hole(b, sk, keeper[0], "Holes")
    pb.save()


pd.run(main)
