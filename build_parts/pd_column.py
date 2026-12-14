"""Columns a, b, c (Detail 12.7 lane 1): the whole 1540 30-6060 extrusion, plain, no holes (jig2.frame.column_holes "none": rails, lift stack, top guide and
brackets all on T-nuts). Foot z_S 81.05, top z_S 1621.05 (jig2.frame.column_z), axis at s = frame_upper.radius in the column frame.
Tree: Stock (Pad of the frozen 30-6060 section, sketch on the XY plane at the foot, 1540 up). Body.Placement = column azimuth.
Run: freecadcmd build_parts/pd_column.py from the repo root (STEP8_PD_REBUILD=1 to replace)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import common  # noqa: E402

FEATS = {f"column_{x}": ["Stock"] for x in "abc"}


def main():
    import FreeCAD as App
    p = L.params()
    g = lambda k: L.G(p, k)
    R = g("frame_upper.radius")
    z0, z1 = g("jig2.frame.column_z")
    ln = g("jig2.frame.column_length")
    assert abs(z1 - z0 - ln) < 1e-6
    COL = pd.load_module("frame_upper").C.COL
    refs = {}
    for x in "abc":
        s = common.build_profile(ln, p)
        s.translate(App.Vector(R, 0, z0))
        s.rotate(App.Vector(), App.Vector(0, 0, 1), COL[x])
        refs[f"column_{x}"] = s
    pb = pd.PartBuild("column", FEATS)
    pb.preflight(refs)
    face = pd.section_face(p)
    for x in "abc":
        b = pb.body(f"column_{x}", pd.azimuth(COL[x]))
        sk = pb.sketch(b, "Section30x60", "XY", pd.off(R, 0, z0))
        n, j = pb.from_face(sk, face)
        print(f"SECTION column_{x} {n} edges, {j} Block constraints", flush=True)
        pb.pad(b, sk, ln, "Stock")
    pb.save()
    d = App.openDocument(str(pd.PART_DIR / "column.FCStd"))
    try:
        inst = [(o.Label, o.Shape.copy()) for o in d.Objects if o.TypeId == "PartDesign::Body"]
        L.export_part("column", inst, {"module": "build_parts/pd_column.py", "make": "whole 1540 30-6060, no weld, no drilling", "material": "aluminium",
                                       "features": [f"whole stock {ln:.0f}, z_S {z0:.2f} to {z1:.2f}, axis r {R:.1f}, foot in Quinn's printed saddle",
                                                    "no holes: rails on M4 drop-in T-nuts (inboard slots), lift stack, top guide and top brackets on M6 roll-in T-nuts (side slots s 296 / 326)"]})
    finally:
        App.closeDocument(d.Name)
    print("LANE1_EXPORT_OK column 3", flush=True)


pd.run(main)
