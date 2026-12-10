"""Top brackets a, b, c as PartDesign Bodies (Step 8.75.11, batch B4). Printed CF-PC bracket in the column frame (s radial, t tangential, z_S), Body.Placement identity (jig frame); the sketches carry the column azimuth (ext.col_sketch). Feature tree (every feature a sketch feature, no Boolean tool shape): Flange (Pad on the HGH15CA face, YZ sketch), BarHalves (Pad, two bars 10 thick),
Blades (Pad, two radial blades 4 thick), Pads (Pad, two 8 thick bolting pads under the ring), WasherSlot (Pocket 40 x 40 x 3 on the flange inner face),
BlockHoles (Hole 4 x D4.5 on 26 x 26 through the flange), InsertBores (Hole 4 x D6.4 heat-set insert bores in the pads). Sketch handles: corner coordinates p<i>_<axis>,
hole centres and diameters. Run: freecadcmd build_parts/pd_top_bracket.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b4 as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"top_bracket_{x}": ["Flange", "BarHalves", "Blades", "Pads", "WasherSlot", "BlockHoles", "InsertBores"] for x in "abc"}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    RB = pd.load_module("ring_brackets")
    C = RB.C
    q = L.quinn("start")
    car = q["carriage_a"]["bbox"]
    zc = (car[2] + car[5]) / 2.0
    z_bar1 = zc + g("guide.carriage_length") / 2.0
    z_ring = q["top_bracket_a"]["bbox"][5]
    bt, fl, bp = g("top_bracket.blade_thickness"), g("printed.flange_thickness"), g("guide.block_bolt_pattern")[0]
    wp = g("top_bracket.washer_plate")
    t_in, t_out = g("top_bracket.foot_t")
    s_in = g("top_bracket.foot_s")[0]
    pad_h, s_blade, s_pad = 8.0, 206.0, 222.5
    HW, T_TOP, FACE_S = RB.HW, RB.T_TOP, RB.FACE_S
    s_f0 = FACE_S - fl
    z_fl0 = zc - bp / 2 - 7.0 - 6.0
    pb = pd.PartBuild("top_bracket", FEATS)
    pb.preflight({f"top_bracket_{x}": RB.build_top(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"top_bracket_{x}")
        th = C.COL[x]
        sk = ext.col_sketch(pb, b, "FlangeOutline", "YZ", th, pd.off(0, 0, s_f0))              # sketch (t, z); n = s
        ext.rect(pb, sk, -HW, HW, z_fl0, z_bar1, "f", ("t", "z"))
        pb.pad(b, sk, fl, "Flange")
        sk = ext.col_sketch(pb, b, "BarOutlines", "XY", th, pd.off(0, 0, z_bar1 - 10.0))        # sketch (s, t)
        ext.rect(pb, sk, s_in, s_f0 + 0.5, 17.5, HW, "bp", ("s", "t"))
        ext.rect(pb, sk, s_in, s_f0 + 0.5, -HW, -17.5, "bm", ("s", "t"))
        pb.pad(b, sk, 10.0, "BarHalves")
        sk = ext.col_sketch(pb, b, "BladeOutlines", "XY", th, pd.off(0, 0, z_bar1 - 0.5))
        ext.rect(pb, sk, s_blade - bt / 2, s_blade + bt / 2, t_in, HW, "lp", ("s", "t"))
        ext.rect(pb, sk, s_blade - bt / 2, s_blade + bt / 2, -HW, -t_in, "lm", ("s", "t"))
        pb.pad(b, sk, (z_ring - pad_h + 0.5) - (z_bar1 - 0.5), "Blades")
        sk = ext.col_sketch(pb, b, "PadOutlines", "XY", th, pd.off(0, 0, z_ring - pad_h))
        ext.rect(pb, sk, s_in, s_pad, t_in, HW, "gp", ("s", "t"))
        ext.rect(pb, sk, s_in, s_pad, -HW, -t_in, "gm", ("s", "t"))
        pb.pad(b, sk, pad_h, "Pads")
        sk = ext.col_sketch(pb, b, "WasherSlotOutline", "YZ", th, pd.off(0, 0, s_f0 + wp[0]))     # cut runs toward -s from the slot floor plane to s_f0 - 1
        ext.rect(pb, sk, T_TOP - wp[1] / 2, T_TOP + wp[1] / 2, zc - bp / 2 - 20.0, z_bar1 + 1.0, "w", ("t", "z"))
        pb.pocket(b, sk, wp[0] + 1.0, "WasherSlot")
        sk = ext.col_sketch(pb, b, "BlockCentres", "YZ", th, pd.off(0, 0, FACE_S))
        ext.circles(pb, sk, RB.block_holes(zc, bp, T_TOP), g("guide.block_bolt_hole"), "h")
        pb.hole(b, sk, g("guide.block_bolt_hole"), "BlockHoles", depth=FACE_S - (s_f0 - 1.0))
        sk = ext.col_sketch(pb, b, "InsertCentres", "XY", th, pd.off(0, 0, z_ring))
        ext.circles(pb, sk, [(s, sg * t) for s, t in C.TOP_FOOT_ST for sg in (-1, 1)], g("ring.bracket_insert_hole"), "i")
        pb.hole(b, sk, g("ring.bracket_insert_hole"), "InsertBores", depth=pad_h + 1.0)
    pb.save()


pd.run(main)
