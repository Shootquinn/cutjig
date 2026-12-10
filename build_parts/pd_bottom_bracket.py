"""Bottom brackets a, b, c as PartDesign Bodies (Step 8.75.11, batch B4). Printed CF-PC bracket in the column frame (s radial, t tangential, z_S), stands on the
stabilizer ring top; arm side sg = step8col.ARM_SIDE (a -t, b and c +t), so each instance has its own sketches (a also has a wider flange). Body.Placement
identity (jig frame); the sketches carry the column azimuth (ext.col_sketch). Feature tree, every feature a sketch feature, no Boolean tool shape:
Flange (Pad on the HGH15CA face, YZ sketch), Leg (Pad, |t| 40 to 50), Arm (Pad on the ring top, 28 wide), Gusset (Pad of the (s, z) triangle, 10 thick in t),
WasherSlot (Pocket 40 x 40 x 3), BlockHoles (Hole 4 x D4.5 on 26 x 26), InsertBores (Hole 6 x D6.4, 8 deep, from the arm top-side plane z_top + 8).
Run: freecadcmd build_parts/pd_bottom_bracket.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b4 as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"bottom_bracket_{x}": ["Flange", "Leg", "Arm", "Gusset", "WasherSlot", "BlockHoles", "InsertBores"] for x in "abc"}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    RB = pd.load_module("ring_brackets")
    C = RB.C
    q = L.quinn("start")
    z_top = q["stabilizer_ring"]["bbox"][5]
    zc = z_top + g("guide.stab_stand_offset")
    h_half = g("guide.carriage_length") / 2.0
    bp = g("guide.block_bolt_pattern")[0]
    wp = g("bottom_bracket.washer_plate")
    arm_t0 = g("bottom_bracket.arm_t_min")
    FACE_S, T_BOT, ARM_W = RB.FACE_S, RB.T_BOT, RB.ARM_W
    s_f0 = FACE_S - g("printed.flange_thickness")
    pad = 10.0
    fl_z0, fl_z1 = zc - bp / 2 - 13.0, zc + h_half
    s_arm = RB.BOT_INSERT_ST[0][0] - 7.0
    pb = pd.PartBuild("bottom_bracket", FEATS)
    pb.preflight({f"bottom_bracket_{x}": RB.build_bottom(p, x)[0] for x in "abc"})
    for x in "abc":
        sg, th = C.ARM_SIDE[x], C.COL[x]
        b = pb.body(f"bottom_bracket_{x}")
        t0, t1 = min(T_BOT - 23.0, sg * 52.0), max(T_BOT + 23.0, sg * 52.0)
        sk = ext.col_sketch(pb, b, "FlangeOutline", "YZ", th, pd.off(0, 0, s_f0))                 # sketch (t, z); n = s
        ext.rect(pb, sk, t0, t1, fl_z0, fl_z1, "f", ("t", "z"))
        pb.pad(b, sk, FACE_S - s_f0, "Flange")
        lo, hi = sorted((sg * 40.0, sg * 50.0))
        sk = ext.col_sketch(pb, b, "LegOutline", "XY", th, pd.off(0, 0, z_top))                   # sketch (s, t)
        ext.rect(pb, sk, s_f0, FACE_S, lo, hi, "g", ("s", "t"))
        pb.pad(b, sk, fl_z0 + 0.5 - z_top, "Leg")
        a0, a1 = sorted((sg * arm_t0, sg * (arm_t0 + ARM_W)))
        sk = ext.col_sketch(pb, b, "ArmOutline", "XY", th, pd.off(0, 0, z_top))
        ext.rect(pb, sk, s_arm, FACE_S, a0, a1, "a", ("s", "t"))
        pb.pad(b, sk, pad, "Arm")
        # gusset triangle in the (s, z) plane XZ (sketch x = s, y = z, normal -t): sketch plane at the +t face of the t band, pad toward -t
        t_plane = hi
        sk = ext.col_sketch(pb, b, "GussetOutline", "XZ", th, pd.off(0, 0, -t_plane))
        pb.poly(sk, [(152.0, z_top + pad - 0.5), (s_f0 + 0.5, z_top + pad - 0.5), (s_f0 + 0.5, z_top + 100.0)], "u", ("s", "z"))
        pb.pad(b, sk, hi - lo, "Gusset")
        sk = ext.col_sketch(pb, b, "WasherSlotOutline", "YZ", th, pd.off(0, 0, s_f0 + wp[0]))     # cut runs toward -s from the slot floor plane to s_f0 - 1
        ext.rect(pb, sk, T_BOT - wp[1] / 2, T_BOT + wp[1] / 2, zc - wp[2] / 2, zc + wp[2] / 2, "w", ("t", "z"))
        pb.pocket(b, sk, wp[0] + 1.0, "WasherSlot")
        sk = ext.col_sketch(pb, b, "BlockCentres", "YZ", th, pd.off(0, 0, FACE_S))
        ext.circles(pb, sk, RB.block_holes(zc, bp, T_BOT), g("guide.block_bolt_hole"), "h")
        pb.hole(b, sk, g("guide.block_bolt_hole"), "BlockHoles", depth=FACE_S - (s_f0 - 1.0))
        sk = ext.col_sketch(pb, b, "InsertCentres", "XY", th, pd.off(0, 0, z_top + 8.0))
        ext.circles(pb, sk, [(s, sg * t) for s, t in RB.BOT_INSERT_ST], g("ring.bracket_insert_hole"), "i")
        pb.hole(b, sk, g("ring.bracket_insert_hole"), "InsertBores", depth=9.0)
    pb.save()


pd.run(main)
