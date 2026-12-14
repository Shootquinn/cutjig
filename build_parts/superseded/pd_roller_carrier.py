"""Roller carriers a, b, c as PartDesign Bodies (Step 8.75 B3a). Column frame (s radial, t tangential), Body.Placement = column azimuth.
Feature tree: Pad Chevron (5-vertex outline, c_t thick); Pad Boss (D20 x 1 on the top face); Hole StudBore (D15 H7 through all, at r stud_r);
Hole TappedHoles (2 x D3.3 M4 tap drill, through all, at stabilizer.carrier_screw_r, t +-carrier_screw_t). No Boolean tool shapes.
Run: freecadcmd build_parts/pd_roller_carrier.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"roller_carrier_{x}": ["Chevron", "Boss", "StudBore", "TappedHoles"] for x in "abc"}


def main():
    p = L.params()
    ST = pd.load_module("stabilizer")
    COL = ST.C.COL
    d = ST.dims(p)
    z0 = d["z0"] + d["t"]
    hw = d["c_w"] / 2
    pts = [(d["c_ri"], -hw), (d["c_ro"], -hw), (d["c_apex"], 0.0), (d["c_ro"], hw), (d["c_ri"], hw)]
    bd, bh = L.G(p, "stabilizer.carrier_boss")
    pb = pd.PartBuild("roller_carrier", FEATS)
    pb.preflight({f"roller_carrier_{x}": ST.build_carrier(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"roller_carrier_{x}", pd.azimuth(COL[x]))
        sk = pb.sketch(b, "ChevronOutline", "XY", pd.off(0, 0, z0))
        pb.poly(sk, pts, "p", ("s", "t"))
        pb.pad(b, sk, d["c_t"], "Chevron")
        top = z0 + d["c_t"]
        sk = pb.sketch(b, "BossCircle", "XY", pd.off(0, 0, top))
        pb.circle(sk, d["stud_r"], 0.0, bd, "boss")
        pb.pad(b, sk, bh, "Boss")
        sk = pb.sketch(b, "StudCentre", "XY", pd.off(0, 0, top + bh))
        pb.circle(sk, d["stud_r"], 0.0, d["stud_d"], "stud")
        pb.hole(b, sk, d["stud_d"], "StudBore")
        sk = pb.sketch(b, "TapCentres", "XY", pd.off(0, 0, top))
        for i, sg in enumerate((-1, 1)):
            pb.circle(sk, d["cs_r"], sg * d["cs_t"], 3.3, f"m4_{i}")
        pb.hole(b, sk, 3.3, "TappedHoles")
    pb.save()


pd.run(main)
