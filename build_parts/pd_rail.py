"""Rails (two HGR15 per column: lift at t -15, stabilizer at t +15) as PartDesign Bodies (Step 8.75.11, B1b): 15 x 15 x 1200 envelope on the inboard face of the column,
20 catalogue holes D4.5 through with counterbore D7.5 x 5.3 from the carriage (inboard) face, pitch 60, end 20.
Tree: Bar (Pad of the (t, z) rectangle on the YZ plane at s0, 15 along +s), Holes (Hole, one counterbored circle, sketch on the YZ plane turned over so the hole runs along +s),
HoleRow (LinearPattern of Holes, 20 occurrences over 19 x pitch up z). Body.Placement = column azimuth. rail_lift_<x> and rail_stab_<x> are separate Bodies (own sketches; the lift rail
sits 5 higher, S-4). No OCCT tool shapes. Run: freecadcmd build_parts/pd_rail.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import step8pd_ext_b1b as ext  # noqa: E402

KINDS = ("lift", "stab")
HOLE_D, CB_D, CB_DEPTH = 4.5, 7.5, 5.3          # catalogue HGR15 hole, counterbore (literals of frame_upper.build_rail)
FEATS = {f"rail_{k}_{x}": ["Bar", "Holes", "HoleRow"] for k in KINDS for x in "abc"}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    FU = pd.load_module("frame_upper")
    d = FU.dims(p)
    tc = {"lift": g("guide.lift_rail_t"), "stab": g("guide.stab_rail_t")}
    pb = pd.PartBuild("rail", FEATS)
    pb.preflight({f"rail_{k}_{x}": FU.build_rail(p, x, tc[k]) for k in KINDS for x in "abc"})
    W, HALF = FU.RAIL_W, FU.HALF
    s0 = d["R"] - HALF - W                                      # inboard face of the rail (carriage side); the rail is W thick toward the column
    pitch, end, ln = g("guide.rail_bolt_pitch"), g("guide.rail_bolt_end"), g("guide.rail_length")
    for k in KINDS:
        z0 = d["zl0"] if k == "lift" else d["z0"]
        zs = d["zls"] if k == "lift" else d["zs"]
        assert abs(zs[0] - (z0 + end)) < 1e-9 and all(abs(b - a - pitch) < 1e-9 for a, b in zip(zs, zs[1:])), k
        for x in "abc":
            b = pb.body(f"rail_{k}_{x}", pd.azimuth(FU.C.COL[x]))
            sk = pb.sketch(b, "BarProfile", "YZ", pd.off(0, 0, s0))                      # sketch (t, z), normal +s
            pb.poly(sk, [(tc[k] - W / 2, z0), (tc[k] + W / 2, z0), (tc[k] + W / 2, z0 + ln), (tc[k] - W / 2, z0 + ln)], "p", ("t", "z"))
            pb.pad(b, sk, W, "Bar")
            sk = pb.sketch(b, "HoleCentre", "YZ", pd.off(0, 0, s0, flip=True))           # turned over: normal -s, sketch x = -t; the hole runs along +s from the carriage face
            pb.circle(sk, -tc[k], zs[0], HOLE_D, "h")
            h = pb.hole(b, sk, HOLE_D, "Holes", cbore=(CB_D, CB_DEPTH))
            pb._done(ext.linear(b, h, pitch * (len(zs) - 1), len(zs), "HoleRow", "V_Axis", sk))
    pb.save()


pd.run(main)
