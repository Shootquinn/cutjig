"""Jack screws a, b, c as PartDesign Bodies (Step 8.75 pilot): Tr14x3 bar drawn as stepped diameters, one Revolution of a half-section about a
construction axis at the screw pitch radius. Body.Placement = column azimuth (step8col.COL); the sketch is in the column frame (s, z) on the XZ plane.
Run: freecadcmd build_parts/pd_jackscrew.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"jackscrew_{x}": ["Screw"] for x in "abc"}


def main():
    p = L.params()
    LS = pd.load_module("lift_stack")
    COL = LS.C.COL
    d = LS.dims(p)
    q = d["q"]
    rj = d["rj"]
    z_end = q["screw_end_a"]["bbox"][2]
    zt = z_end + d["bar"]
    an0, an1 = d["an_z"]
    gz0 = q["guide_a"]["bbox"][2] + d["pdz"]
    segs = [(d["end_d"], z_end, an0), (d["jd"], an0, an1), (d["nom"], an1, gz0), (d["jd"], gz0, zt)]
    pts = [(rj, z_end)]
    for dd, a, b in segs:                                      # right-hand outline of the stepped bar, bottom to top
        pts += [(rj + dd / 2, a), (rj + dd / 2, b)]
    pts.append((rj, zt))
    pb = pd.PartBuild("jackscrew", FEATS)
    pb.preflight({f"jackscrew_{x}": LS.build_screw(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"jackscrew_{x}", pd.azimuth(COL[x]))
        sk = pb.sketch(b, "HalfSection", "XZ")
        pb.poly(sk, pts, "p", ("s", "z"))
        pb.axis_line(sk, (rj, z_end), (rj, zt), "ax")
        pb.revolve(b, sk, "Screw", ("Axis0",))
    pb.save()


pd.run(main)
