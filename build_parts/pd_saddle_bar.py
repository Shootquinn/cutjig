"""saddle_bar_plus and saddle_bar_minus (Detail 12.7 lane 6): printed PLA hand-slid hold-down bars in the stand saddle towers, geometry of DN 63 (aa)
(saddle.bar, bar_knob, bar_dimples, bar_tap; the towers did not move), r 1 edge breaks on the knob. Jig frame, Body.Placement identity; the -x bar is the mirror.
Tree: Bar (Pad), TipChamfers (Pocket, XZ triangles), Knob (Pad), Dimples (Pocket 2 x D3.4), TapBore (Pocket D3.3, M4 self-tap), Knob breaks (Fillet r 1).
Print: lying on a y face. Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_saddle_bar.py (sentinels STEP8_PD_OK, DRIVE2_RECORD_OK)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = ["saddle_bar_plus", "saddle_bar_minus"]


def poly(pts):
    import Part
    v = [pd.V(a, b, 0) for a, b in pts]
    return Part.Face(Part.makePolygon(v + v[:1]))


def build(pb, iid, s, p):
    import Part
    g = lambda k: D.g(p, k)
    ins = D.Inst(pb, iid)
    bd = ins.bd
    tip, back, hy, z0, z1, ch = g("saddle.bar")
    bd.pad("Bar", "BarPlan", "XY", D.xy(z0), poly([(s * tip, -hy), (s * back, -hy), (s * back, hy), (s * tip, hy)]), z1 - z0, "Bar 13.4 x 7.6.")
    tri = poly([(s * tip, z0), (s * (tip + ch), z0), (s * tip, z0 + ch)]).fuse(poly([(s * tip, z1), (s * (tip + ch), z1), (s * tip, z1 - ch)]))
    bd.pocket("TipChamfers", "TipChamferProfiles", "XZ", pd.off(0, 0, hy + 1.0), Part.makeCompound(tri.Faces), 2.0 * (hy + 1.0), "Tip chamfers 1.5 (x, z).")
    k0, k1, ky0, ky1, kz0, kz1 = g("saddle.bar_knob")
    bd.pad("Knob", "KnobPlan", "XY", D.xy(kz0), poly([(s * k0, ky0), (s * k1, ky0), (s * k1, ky1), (s * k0, ky1)]), kz1 - kz0, "Knob outside the tower.")
    dx0, dx1, dd, dh = g("saddle.bar_dimples")
    bd.pocket("Dimples", "DimpleCentres", "XY", D.xy(z0 + dh), D.circles([(s * dx0, 0.0, dd), (s * dx1, 0.0, dd)]), dh, "Detent dimples (engaged, retracted).")
    tx, td, th = g("saddle.bar_tap")
    bd.pocket("TapBore", "TapBorePlan", "XY", D.xy(z1), D.circles([(s * tx, 0.0, td)]), z1 - (z0 + th), "M4 self-tap bore for the retaining screw.")
    bd.fillet("Knob breaks", 1.0, lambda e: min(abs(e.BoundBox.XMin), abs(e.BoundBox.XMax)) > k0 + 1e-3)
    return ins


def main():
    p = D.params()
    pb = D.new_build("saddle_bar", IDS)
    insts = {}
    with D.B.dup_labels():
        for iid, s in (("saddle_bar_plus", 1.0), ("saddle_bar_minus", -1.0)):
            insts[iid] = build(pb, iid, s, p)
        D.finish(pb, insts, {i: 0.0 for i in IDS})
    old = json.loads((pd.PART_DIR / "saddle_bar.json").read_text(encoding="utf-8"))
    D.write_record("saddle_bar", {
        "module": "build_parts/pd_saddle_bar.py", "make": "printed PLA, lying on the y face, hand-slid", "material": "printed",
        "print_placement": old.get("print_placement", {}), "record": old.get("record", {}),
        "features": ["7.6 x 13.4 bar, tip chamfered 1.5, enters the stand drain pocket above the flange", "knob 28 x 23 outside the tower, r 1 edge breaks",
                     "two detent dimples 9 mm apart", "M4 tap bore for the retaining screw (self-cut in the PLA, fitted once)"]}, IDS)


pd.run(main)
