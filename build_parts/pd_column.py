"""Columns a, b, c as PartDesign Bodies (Step 8.75.11, B1b): the whole 1540 30-6060 extrusion on the T frame, axis at s = frame_upper.radius in the column frame.
Tree: Stock (Pad of the frozen 30-6060 section, sketch on the XY plane at the datum, 1540 up), SeatHoles (2 x D9 through along t at s 311, Hole ThroughAll),
CleatHoles (4 x D9 through along t at s 311, Hole ThroughAll). Body.Placement = column azimuth; heights, the column radius and the t overshoot live in the sketch AttachmentOffset.
No OCCT tool shapes. Run: freecadcmd build_parts/pd_column.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"column_{x}": ["Stock", "SeatHoles", "CleatHoles"] for x in "abc"}
HALF = 30.0


def main():
    p = L.params()
    FU = pd.load_module("frame_upper")
    d = FU.dims(p)
    pb = pd.PartBuild("column", FEATS)
    pb.preflight({f"column_{x}": FU.build_column(p, x) for x in "abc"})
    face = pd.section_face(p)
    t_start = -(HALF + 1.0)                                   # tool start, 1 mm outside the profile (as the primitive tcyl); XZ sketch normal is -t, so n = -t_start
    for x in "abc":
        b = pb.body(f"column_{x}", pd.azimuth(FU.C.COL[x]))
        sk = pb.sketch(b, "Section30x60", "XY", pd.off(d["R"], 0, d["D"]))
        n, j = pb.from_face(sk, face)
        print(f"SECTION column_{x} {n} edges, {j} Block constraints", flush=True)
        pb.pad(b, sk, d["len"], "Stock")
        sk = pb.sketch(b, "SeatBoltCentres", "XZ", pd.off(0, 0, -t_start))
        for i, z in enumerate(d["seat_z"]):
            pb.circle(sk, d["seat_s"], z, d["near"], f"seat{i}")
        pb.hole(b, sk, d["near"], "SeatHoles")
        sk = pb.sketch(b, "CleatBoltCentres", "XZ", pd.off(0, 0, -t_start))
        for i, (s, z) in enumerate(zip(d["cl_s"], d["cl_z"])):
            pb.circle(sk, s, z, d["cl"][1], f"cleat{i}")
        pb.hole(b, sk, d["cl"][1], "CleatHoles")
    pb.save()


pd.run(main)
