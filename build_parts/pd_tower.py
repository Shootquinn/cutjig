"""Towers a, b, c as PartDesign Bodies (Step 8.75.11, batch B5b). Printed CF-PC tower on each column top in the column frame (s radial, t tangential, z_S),
Body.Placement = column azimuth; heights and offsets in the sketch AttachmentOffset. Every feature is a sketch feature, no Boolean tool shape.
Feature tree: Head (Pad, (s, z) section 60 wide along t, XZ sketch), Buttress (Pad, outer-wall extension above the skirt), Skirt (Pad, U outline open inboard),
Wings (Pad, two ring-level wings), WingRelief (Pocket, tongue relief 30 long over the top half), RodBores (Hole 2 x D9 with a D16 x 10 counterbore in the stop face),
CapInsertsInboard (Hole 2 x D8 at s 255, 8.0 deep: the underside slope leaves 8.42 at the inboard edge) + CapInserts (Hole 2 x D8 at s 276, 12 deep), RailInserts (Hole 2 x D5.6 into the inboard face) + RailInsertPattern (LinearPattern, 4 occurrences at the rail bolt pitch),
SkirtBolts (Hole 2 x D6.6 through the outer wall), WingInserts (Hole 2 x D6.4 in the wing tongues). Sketch handles: corner coordinates p<i>_<axis> and
hole centres and diameters. Run: freecadcmd build_parts/pd_tower.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b5b as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"tower_{x}": ["Head", "Buttress", "Skirt", "Wings", "WingRelief", "RodBores", "CapInsertsInboard", "CapInserts", "RailInserts", "RailInsertPattern", "SkirtBolts", "WingInserts"] for x in "abc"}


def main():
    p = L.params()
    T = pd.load_module("tower")
    C = T.C
    TC = T._TC
    d = T.dims(p)
    s0, s1, hw, zb, zc, zt, sw = d["s0"], d["s1"], d["hw"], d["zb"], d["zc"], d["zt"], d["sw"]
    wo = hw + sw
    s_head = d["head"][0]
    z_ch = d["rail_top"] + 0.6
    w0, w1 = d["wing"]
    tl, tt, _hd = d["lap"]
    t_rel = w0 + (w1 - w0 - tl)                   # tongue relief starts at |t| 50
    pb = pd.PartBuild("tower", FEATS)
    pb.preflight({f"tower_{x}": T.build_tower(p, x) for x in "abc"})
    # rail inserts above the column top: (t, z) of the first insert per rail, count and pitch
    first, cnt = [], None
    for t, rz0 in zip(d["rails_t"], (d["lift_z0"], d["rail_z0"])):
        zs = [rz0 + d["end"] + k * d["pitch"] for k in range(d["n"])]
        zs = [z for z in zs if z > zc]
        first.append((t, zs[0]))
        cnt = len(zs) if cnt is None else cnt
        assert len(zs) == cnt
    for x in "abc":
        b = pb.body(f"tower_{x}", pd.azimuth(C.COL[x]))
        sk = pb.sketch(b, "HeadSection", "XZ", pd.off(0, 0, -hw))            # sketch (s, z); origin at t = +hw, the pad runs toward -t
        pb.poly(sk, [(s0, zc), (s1, zc), (s1, zt), (s_head, zt), (s0, z_ch)], "p", ("s", "z"))
        pb.pad(b, sk, 2 * hw, "Head")
        sk = pb.sketch(b, "ButtressOutline", "XY", pd.off(0, 0, zc - 0.5))
        ext.rect(pb, sk, s1, s1 + sw, -wo, wo, "b", ("s", "t"))
        pb.pad(b, sk, 40.5, "Buttress")
        sk = pb.sketch(b, "SkirtOutline", "XY", pd.off(0, 0, zb))
        g = T.GAP
        pb.poly(sk, [(s0, -wo), (s1 + sw, -wo), (s1 + sw, wo), (s0, wo), (s0, hw + g), (s1, hw + g), (s1, -(hw + g)), (s0, -(hw + g))], "k", ("s", "t"))
        pb.pad(b, sk, zc - zb, "Skirt")
        sk = pb.sketch(b, "WingOutlines", "XY", pd.off(0, 0, zb))
        ext.rect(pb, sk, s0, s1, wo - 0.5, w1, "wp", ("s", "t"))
        ext.rect(pb, sk, s0, s1, -w1, -(wo - 0.5), "wm", ("s", "t"))
        pb.pad(b, sk, zc - zb, "Wings")
        sk = pb.sketch(b, "ReliefOutlines", "XY", pd.off(0, 0, zc + 1.0))
        ext.rect(pb, sk, s0 - 1, s1 + 1, t_rel, w1 + 1, "rp", ("s", "t"))
        ext.rect(pb, sk, s0 - 1, s1 + 1, -(w1 + 1), -t_rel, "rm", ("s", "t"))
        pb.pocket(b, sk, 1.0 + tt, "WingRelief")
        sk = pb.sketch(b, "RodCentres", "XY", pd.off(0, 0, zt))
        ext.circles(pb, sk, [(TC.ROD_S, -TC.ROD_T), (TC.ROD_S, TC.ROD_T)], d["rod"][1], "r")
        pb.hole(b, sk, d["rod"][1], "RodBores", depth=zt - (zc - 1.0), cbore=(16.0, 10.0))
        for fname, skname, k, pre in (("CapInsertsInboard", "CapCentresInboard", 0, "ci"), ("CapInserts", "CapCentres", 1, "c")):
            sk = pb.sketch(b, skname, "XY", pd.off(0, 0, zt))
            ext.circles(pb, sk, [(TC.CAP_S[k], t) for t in (-TC.CAP_T, TC.CAP_T)], d["cap"][2], pre)
            pb.hole(b, sk, d["cap"][2], fname, depth=TC.CAP_DEPTH[k])
        sk = pb.sketch(b, "RailInsertCentres", "YZ", pd.off(0, 0, s0, flip=True))      # sketch (-t, z); normal -s, the holes run toward +s
        ext.circles(pb, sk, [(-t, z) for t, z in first], d["ins"], "i")
        h = pb.hole(b, sk, d["ins"], "RailInserts", depth=T.INSERT_DEPTH)
        ext.linear(pb, b, h, sk, cnt, (cnt - 1) * d["pitch"], "RailInsertPattern")
        sk = pb.sketch(b, "SkirtBoltCentres", "YZ", pd.off(0, 0, s1 + sw))             # sketch (t, z); normal +s, the holes run toward -s
        ext.circles(pb, sk, [(-TC.CAP_T, zb + d["sk"] / 2.0), (TC.CAP_T, zb + d["sk"] / 2.0)], d["skb"][1], "sb")
        pb.hole(b, sk, d["skb"][1], "SkirtBolts", depth=sw + 1.0)
        sk = pb.sketch(b, "WingInsertCentres", "XY", pd.off(0, 0, zc - tt))
        sm = (s0 + s1) / 2.0
        ext.circles(pb, sk, [(sm, -(t_rel + tl / 2.0)), (sm, t_rel + tl / 2.0)], d["lapins"], "wi")
        pb.hole(b, sk, d["lapins"], "WingInserts", depth=8.0)
    pb.save()


pd.run(main)
