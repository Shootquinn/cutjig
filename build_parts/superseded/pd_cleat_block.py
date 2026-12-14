"""Cleat blocks a, b, c as PartDesign Bodies (Step 8.75, batch B2a): 110 tall steel block from 110 x 35 flat bar, s 288 to 330, |t| 30 to 62.5.
Tree: Block (Pad of the (t, z) rectangle on the YZ plane, along s), TonguePocket (open pocket for the arm plate tongue, full s length),
BoltHoles (12.7: 6 x D6.6 through along t at the -t face slots s 296 / 326, M6 into roll-in T-nuts; was 4 x D9 column through bolts), KeeperClearance (D6.6 from the top face), KeeperTap (D5.0 tap drill, 18 deep from the pocket floor).
Body.Placement = column azimuth; side by SIDE_ARM (-1 on every leg, DN 63 (z)), so the three instances carry the same sketches in the column frame. No OCCT tool shapes.
Run: freecadcmd build_parts/pd_cleat_block.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"cleat_block_{x}": ["Block", "TonguePocket", "BoltHoles", "KeeperClearance", "KeeperTap"] for x in "abc"}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    LS = pd.load_module("lift_stack")
    C = LS.C
    d = LS.dims(p)
    T0, T1 = LS.BLOCK_T0, LS.BLOCK_T1
    zp = g("descent.arm_z") + d["D"] + g("frame_upper.descent_arm_thickness") / 2.0          # arm plate mid-thickness
    bz = [z + d["D"] for z in g("descent.cleat_bolt_z")]
    ch, pw, pdp, s_blk, keeper = g("descent.cleat_block")
    s_end = g("frame_upper.radius") + LS.ARM_END
    za = min(bz) - (ch - (max(bz) - min(bz))) / 2.0
    zb = za + ch
    cm = g("jig2.drive.cleat_mount")                                                      # 12.7: 6 x M6 into roll-in T-nuts, s 296 / 326 x z 1106 / 1156 / 1196
    ks = LS.keeper_s(p)
    zf = zp - pw / 2.0                                                                     # pocket floor
    pb = pd.PartBuild("cleat_block", FEATS)
    pb.preflight({f"cleat_block_{x}": LS.build_cleat_block(p, x) for x in "abc"})
    for x in "abc":
        sa = C.SIDE_ARM[x]
        b = pb.body(f"cleat_block_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "BlockProfile", "YZ", pd.off(0, 0, s_blk))                       # sketch (t, z), normal +s
        pb.poly(sk, [(sa * T0, za), (sa * T1, za), (sa * T1, zb), (sa * T0, zb)], "p", ("t", "z"))
        pb.pad(b, sk, s_end - s_blk, "Block")
        sk = pb.sketch(b, "TonguePocketProfile", "YZ", pd.off(0, 0, s_end + 1.0))          # 1 mm overshoot each end, as the primitive tool
        pb.poly(sk, [(sa * (T1 - pdp), zf), (sa * (T1 + 1.0), zf), (sa * (T1 + 1.0), zp + pw / 2.0), (sa * (T1 - pdp), zp + pw / 2.0)], "q", ("t", "z"))
        pb.pocket(b, sk, s_end - s_blk + 2.0, "TonguePocket")
        t_start = sa * (T0 - 1.0) if sa > 0 else sa * (T1 + 1.0)                           # tool start; XZ sketch normal is -t, so n = -t_start, drilled toward +t
        sk = pb.sketch(b, "BoltCentres", "XZ", pd.off(0, 0, -t_start))
        for i, (s, z) in enumerate((s, z) for s in cm["bolt_s"] for z in cm["bolt_z"]):
            pb.circle(sk, s, z, cm["hole_d"], f"b{i}")
        pb.hole(b, sk, cm["hole_d"], "BoltHoles")
        sk = pb.sketch(b, "KeeperClearanceCentre", "XY", pd.off(0, 0, zb))
        pb.circle(sk, ks, sa * (T1 - pdp / 2.0), keeper[0], "k")
        pb.hole(b, sk, keeper[0], "KeeperClearance", depth=zb - zp)
        sk = pb.sketch(b, "KeeperTapCentre", "XY", pd.off(0, 0, zf))
        pb.circle(sk, ks, sa * (T1 - pdp / 2.0), keeper[1], "k")
        pb.hole(b, sk, keeper[1], "KeeperTap", depth=keeper[2])
    pb.save()


pd.run(main)
