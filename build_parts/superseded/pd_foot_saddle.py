"""SUPERSEDED 2026-12-13: Quinn's saddles (build_parts/foot_saddle_quinn.py) replace these stand-ins; running this would overwrite parts_cache/step8/foot_saddle.FCStd. Printed foot saddles a, b, c as PartDesign Bodies (Step 8.75.11, B1a). Body.Placement = column azimuth (150, 30, 270). Each sketch origin sits on the column centre (R, 0) of the Body frame through its AttachmentOffset;
bar-frame sketches are spun by the bar azimuth less the column azimuth (bar along world x for a, b; along world y for c).
Feature tree: Pad Plate (cross-shaped plan outline, 14); Pad Socket (square, 120 tall); Pad BarRibs (one trapezoid profile on a vertical plane in the bar frame, 10 thick, the two primitive
ribs fused at u = 0); Pad FaceRib + PolarPattern FaceRibs (4); Pocket Window (60.6 square, through); Hole BoltHoles (12 x D6.6 through the plate). No Boolean tool shapes.
a and b are separate Bodies (mirror images, own sketches). Run: freecadcmd build_parts/pd_foot_saddle.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import step8pd_ext_b1a as ext  # noqa: E402

FEATS = {f"foot_saddle_{x}": ["Plate", "Socket", "BarRibs", "FaceRib", "FaceRibs", "Window", "BoltHoles"] for x in "abc"}
U1, U2 = 135.0, 60.0          # bar rib: full length and the start of the taper (literals of frame_t.build_saddle)


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    FT = pd.load_module("frame_t")
    D = g("jig.datum_a_above_floor")
    pl, pw, pt, hh, wall, frt, frd, brt, brh = g("base.t_foot_saddle")
    w = g("profile.width") + 2 * FT.WINDOW_CLEAR
    ro = w + 2 * wall
    z0 = D + pt
    d = g("foot.m6_hole")
    ww = FT.WING_W
    pb = pd.PartBuild("foot_saddle", FEATS)
    pb.preflight({f"foot_saddle_{x}": FT.build_saddle(p, x) for x in "abc"})
    for x in "abc":
        th = FT.COL_DEG[x]
        cx, cy = FT.column_xy(p, x)
        R = math.hypot(cx, cy)                    # column centre at (R, 0) in the Body (column) frame
        assert abs(cx - R * math.cos(math.radians(th))) < 1e-6 and abs(cy - R * math.sin(math.radians(th))) < 1e-6, (x, cx, cy, th)
        bar = (90.0 if x == "c" else 0.0) - th   # bar azimuth in the column frame (bar along world y for c, world x for a and b)
        b = pb.body(f"foot_saddle_{x}", pd.azimuth(th))
        # plate: wings 60 wide to +-pl/2 along the bar and the central pw square, one cross-shaped outline in the bar frame (u along the bar, v across)
        a, c, e = pl / 2, ww / 2, pw / 2
        pts = [(-a, -c), (-e, -c), (-e, -e), (e, -e), (e, -c), (a, -c), (a, c), (e, c), (e, e), (-e, e), (-e, c), (-a, c)]
        sk = pb.sketch(b, "PlateOutline", "XY", pd.off(R, 0, D, spin=bar))
        pb.poly(sk, pts, "p", ("u", "v"))
        pb.pad(b, sk, pt, "Plate")
        # socket: square ro on the column frame, from the plate bottom to the rim
        sk = pb.sketch(b, "SocketOutline", "XY", pd.off(R, 0, D))
        axis = sk
        pb.poly(sk, [(-ro / 2, -ro / 2), (ro / 2, -ro / 2), (ro / 2, ro / 2), (-ro / 2, ro / 2)], "s", ("x", "y"))
        pb.pad(b, sk, hh, "Socket")
        # bar ribs: XZ-plane sketch (x_sk = u along the bar, y_sk = height above the plate top), turned by the bar azimuth, plane at +brt/2 so the pad (normal -y) spans +-brt/2
        sk = pb.sketch(b, "BarRibProfile", "XZ", ext.off_vertical(b, "XZ", R, 0.0, v=z0, n=-brt / 2, az=bar))
        pb.poly(sk, [(-U1, -0.5), (U1, -0.5), (U1, 0.0), (U2, brh), (-U2, brh), (-U1, 0.0)], "r", ("u", "h"))
        pb.pad(b, sk, brt, "BarRibs")
        # face rib on the column azimuth face (radial u, height above the plate top), 4 by polar pattern about the column axis
        sk = pb.sketch(b, "FaceRibProfile", "XZ", ext.off_vertical(b, "XZ", R, 0.0, v=z0, n=-frt / 2))
        pb.poly(sk, [(ro / 2 - 1.0, -0.5), (ro / 2 + frd, -0.5), (ro / 2 + frd, 0.0), (ro / 2 - 1.0, hh - pt - 20.0)], "f", ("u", "h"))
        rib = pb.pad(b, sk, frt, "FaceRib")
        pb.polar(b, rib, 4, "FaceRibs", axis_sketch=axis)
        # window for the column foot, through plate and socket (plane 1 mm above the rim, depth hh + 2 as the primitive tool)
        sk = pb.sketch(b, "WindowOutline", "XY", pd.off(R, 0, D + hh + 1.0))
        pb.poly(sk, [(-w / 2, -w / 2), (w / 2, -w / 2), (w / 2, w / 2), (-w / 2, w / 2)], "w", ("x", "y"))
        pb.pocket(b, sk, hh + 2.0, "Window")
        # 12 M6 clearance holes in the wings (bar frame), through the plate from its top face
        sk = pb.sketch(b, "BoltCentres", "XY", pd.off(R, 0, z0, spin=bar))
        k = 0
        for u in g("base.t_foot_bolt_rows"):
            for sg in (-1, 1):
                for v in (-FT.SLOT_HALF, FT.SLOT_HALF):
                    pb.circle(sk, sg * u, v, d, f"h{k}")
                    k += 1
        pb.hole(b, sk, d, "BoltHoles", depth=pt + 1.0)
    pb.save()


pd.run(main)
