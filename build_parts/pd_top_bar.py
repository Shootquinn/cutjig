"""Top triangle bars (Detail 12.7 lane 1): 3 x 30-6060 980 whole (jig2.frame.top_bar_length), z_S 1621.05 to 1681.05 (jig2.frame.top_bar_z), each lying across one
column top along that column's t axis at s = frame_upper.radius 311, so the centrelines form an equilateral triangle of inradius 311 (vertices at azimuths
90 / 210 / 330, r 622). Each bar sits jig2.frame.top_bar_shift 5 toward its column +t (pinwheel): centred square ends overlap 2.9 at each inner corner.
Tree: Stock (Pad of the frozen 30-6060 section, sketch on the XZ plane at t = 490 + shift, 980 along -t). Body.Placement = column azimuth.
Run: freecadcmd build_parts/pd_top_bar.py from the repo root (STEP8_PD_REBUILD=1 to replace)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"top_bar_{x}": ["Stock"] for x in "abc"}


def main():
    import FreeCAD as App
    p = L.params()
    g = lambda k: L.G(p, k)
    R = g("frame_upper.radius")
    z0, z1 = g("jig2.frame.top_bar_z")
    ln, sh = g("jig2.frame.top_bar_length"), g("jig2.frame.top_bar_shift")
    COL = pd.load_module("frame_upper").C.COL
    pb = pd.PartBuild("top_bar", FEATS)
    pb.preflight({})
    face = pd.section_face(p)
    t_max = ln / 2 + sh
    for x in "abc":
        b = pb.body(f"top_bar_{x}", pd.azimuth(COL[x]))
        sk = pb.sketch(b, "Section30x60", "XZ", pd.off(R, (z0 + z1) / 2, -t_max))   # XZ normal is -t: plane at t = t_max, pad toward -t
        pb.from_face(sk, face)
        pb.pad(b, sk, ln, "Stock")
    pb.save()
    d = App.openDocument(str(pd.PART_DIR / "top_bar.FCStd"))
    try:
        inst = [(o.Label, o.Shape.copy()) for o in d.Objects if o.TypeId == "PartDesign::Body"]
        L.export_part("top_bar", inst, {"module": "build_parts/pd_top_bar.py", "make": "30-6060 980 whole from stock, square factory ends, no cut, no drilling",
                                        "material": "aluminium",
                                        "features": [f"one across each column top along its t axis, z_S {z0:.2f} to {z1:.2f}, t {-ln / 2 + sh:.1f} to {t_max:.1f} (shift {sh:.1f} toward +t, pinwheel)",
                                                     "centrelines: equilateral triangle inradius 311, vertices azimuth 90 / 210 / 330 r 622",
                                                     "joined to the column by 2 of Quinn's printed brackets (frame_bracket) and at the vertices by top and bottom printed gusset plates (top_gusset), all M6 roll-in T-nuts"]})
    finally:
        App.closeDocument(d.Name)
    print("LANE1_EXPORT_OK top_bar 3", flush=True)


pd.run(main)
