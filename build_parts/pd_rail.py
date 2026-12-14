"""Rails (Detail 12.7 lane 1): one HGR15 line per column in the inboard slot t -15 (jig2.frame.rail_line_t), rail s 266 to 281, carriage face at s 266.
Lower piece 200 (cut) z_S 221.05 to 421.05, holes 40 / 100 / 160 from its bottom end (jig2.frame.rail_low_holes); upper piece 1200 (whole) z_S 421.05 to 1621.05,
factory end at the column top, holes 20 + 60k (20 holes). Line holes from the column foot: 180, 240, 300 | 360 ... 1520, pitch 60 across the butt.
Holes D4.5 through, counterbore D7.5 x 5.3 from the carriage face (catalogue HGR15). Ids rail_low_<x>, rail_up_<x>; the t +15 stabilizer rail is retired.
Tree per Body: Bar (Pad of the (t, z) rectangle on the YZ plane at s 266, 15 along +s), Holes (counterbored Hole), HoleRow (LinearPattern up z).
Body.Placement = column azimuth. Run: freecadcmd build_parts/pd_rail.py from the repo root (STEP8_PD_REBUILD=1 to replace)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import step8pd_ext_b1b as ext  # noqa: E402

HOLE_D, CB_D, CB_DEPTH = 4.5, 7.5, 5.3
W, HALF = 15.0, 30.0
FEATS = {f"rail_{k}_{x}": ["Bar", "Holes", "HoleRow"] for k in ("low", "up") for x in "abc"}


def pieces(p):
    """[(kind, z0, z1, [hole z_S])] of one line, from jig2.frame."""
    g = lambda k: L.G(p, k)
    z0, z1 = g("jig2.frame.rail_line_z")
    lo, up = g("jig2.frame.rail_pieces")
    pitch, end = g("jig2.frame.rail_hole_pitch"), g("guide.rail_bolt_end")
    zj = z0 + lo
    assert abs(zj + up - z1) < 1e-6, (zj, up, z1)
    low = [z0 + h for h in g("jig2.frame.rail_low_holes")]
    n = int((up - 2 * end) / pitch + 1e-9) + 1
    upper = [zj + end + k * pitch for k in range(n)]
    return [("low", z0, zj, low), ("up", zj, z1, upper)]


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    R, tc = g("frame_upper.radius"), g("jig2.frame.rail_line_t")
    pitch = g("jig2.frame.rail_hole_pitch")
    COL = pd.load_module("frame_upper").C.COL
    pb = pd.PartBuild("rail", FEATS)
    pb.preflight({})
    s0 = R - HALF - W
    for k, z0, z1, zs in pieces(p):
        assert all(abs(b - a - pitch) < 1e-9 for a, b in zip(zs, zs[1:])), k
        for x in "abc":
            b = pb.body(f"rail_{k}_{x}", pd.azimuth(COL[x]))
            sk = pb.sketch(b, "BarProfile", "YZ", pd.off(0, 0, s0))
            pb.poly(sk, [(tc - W / 2, z0), (tc + W / 2, z0), (tc + W / 2, z1), (tc - W / 2, z1)], "p", ("t", "z"))
            pb.pad(b, sk, W, "Bar")
            sk = pb.sketch(b, "HoleCentre", "YZ", pd.off(0, 0, s0, flip=True))
            pb.circle(sk, -tc, zs[0], HOLE_D, "h")
            h = pb.hole(b, sk, HOLE_D, "Holes", cbore=(CB_D, CB_DEPTH))
            pb._done(ext.linear(b, h, pitch * (len(zs) - 1), len(zs), "HoleRow", "V_Axis", sk))
    pb.save()
    foot = g("jig2.frame.column_z")[0]
    lines = [f"{k} z_S {z0:.2f} to {z1:.2f}, holes from the column foot {[round(z - foot, 2) for z in zs]}" for k, z0, z1, zs in pieces(p)]
    export(p, "rail", {"module": "build_parts/pd_rail.py", "make": "bought HGR15: lower 200 cut (3 from one 1200 at 40-240, 280-480, 520-720 from a factory end), upper 1200 whole",
                       "material": "steel", "features": ["one line per column, inboard slot t -15, s 266 to 281"] + lines +
                       ["D4.5 through, counterbore D7.5 x 5.3 from the carriage face; M4 x 16 into drop-in T-nuts"]})


def export(p, part, meta):
    import FreeCAD as App
    d = App.openDocument(str(pd.PART_DIR / f"{part}.FCStd"))
    try:
        inst = [(o.Label, o.Shape.copy()) for o in d.Objects if o.TypeId == "PartDesign::Body"]
        L.export_part(part, inst, meta)
    finally:
        App.closeDocument(d.Name)
    print(f"LANE1_EXPORT_OK {part} {len(inst)}", flush=True)


pd.run(main)
