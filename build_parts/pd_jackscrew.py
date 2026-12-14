"""Jackscrews a, b, c (12.7 lane 7): ReliaBot RZ028-1000 Tr10x8 plain rod, 1000 long, 304 stainless, threaded full length, no turned ends (Quinn's, on hand),
on the column +t side face, axis s 311 t 70 (jig2.drive.screw_axis_st). One Revolution of the half-section (jig2.drive.screw_steps, one D10 step) about the
sketch V_Axis; the XZ sketch sits at u = s 311, n = -70 (XZ normal is -t, so the plane is t = +70). Body.Placement = column azimuth. Thread drawn as its D10 major cylinder.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_jackscrew.py from the repo root. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"jackscrew_{x}" for x in "abc"]


def main():
    p = D.params()
    s_ax, t_ax = D.g(p, "jig2.drive.screw_axis_st")
    thread, bar = D.g(p, "jig2.drive.screw")
    steps = D.g(p, "jig2.drive.screw_steps")
    z0, z1 = steps[0][1], steps[-1][2]
    assert len(steps) == 1 and abs((z1 - z0) - bar) < 1e-6 and abs(thread - bar) < 1e-6, (z0, z1, bar, thread)
    pts = [(0.0, z0)]
    for d, a, b in steps:
        pts += [(d / 2.0, a), (d / 2.0, b)]
    pts.append((0.0, z1))
    pb = D.new_build("jackscrew", IDS)
    for x in "abc":
        b = pb.body(f"jackscrew_{x}")
        sk = pb.sketch(b, "HalfSection", "XZ", pd.off(s_ax, 0.0, -t_ax))
        pb.poly(sk, pts, "p", ("r", "z"))
        pb.revolve(b, sk, "Screw")
        pb.features[f"jackscrew_{x}"] = ["Screw"]
        b.Placement = pd.azimuth(D.COL[x])
    pb.doc.recompute()
    pb.save()
    ar = D.g(p, "jig2.drive.axial_retention")
    D.write_record("jackscrew", {
        "module": "build_parts/pd_jackscrew.py", "make": "bought: ReliaBot RZ028-1000 Tr10x8 lead screw (Quinn's, on hand), used as supplied, no machining", "material": "304 stainless",
        "features": ["plain Tr10x8 rod %.0f (10 major, 2 pitch, 4 starts, 8 lead), drawn D10, z_S %.2f to %.2f on s %.0f t %.0f, threaded full length" % (bar, z0, z1, s_ax, t_ax),
                     "bottom 10 into the 5-to-10 coupling (top 437.39); bottom collar %s z_S %.2f to %.2f on a 10 x 16 x 1 shim under the lower 6000-2RS (up-thrust)" % (ar["collar"], *ar["bottom_collar_z"]),
                     "hangs from the top guide: upper collar z_S %.2f to %.2f on a 10 x 16 x 1 shim on the upper 6000-2RS inner race (tension), top %.2f over it" % (*ar["top_collar_z"], z1 - ar["top_collar_z"][1])]}, IDS)


pd.run(main)
