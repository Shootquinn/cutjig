"""Tie segments tie_seg_1 to tie_seg_9 as PartDesign Bodies (Step 8.75.11, batch B5b). Nine printed CF-PC arcs, r 290 to 347, 12 thick, three per bay (bays at 90, 210, 330 deg).
Body.Placement = bay azimuth (rotation about the jig axis); sketches are in the bay frame (s radial at the bay centre, t tangential counter-clockwise), the sketch
AttachmentOffset carries the height. Every feature is a sketch feature, no Boolean tool shape.
Ring arcs (tie_seg 1, 3, 4, 6, 7, 9): LowerLayer (Pad 6, annular sector), UpperLayer (Pad 6, annular sector), BoltHoles (Hole 2 x D5.5, through all).
  Each sector is bounded by a radial line (the half-lap end, +-lam about the joint) and a line parallel to the tower axis (|t| 80 for the lower layer, |t| 50
  for the upper layer: the upper half runs on over the wing tongue). The lap and the wing tongue are the offsets between the two layers.
Bridge arcs (tie_seg 2, 5, 8): Span (Pad 12, rectangle), LegsUpper and LegsLower (Pad 6, two leg outlines each), LapUp and LapLow (Pad 6, annular sectors at the
  two joints), BoltHoles (Hole 2 x D5.5). Sketch handles: vertex coordinates <prefix><i>_<s|t>, arc radii <prefix>a<k>_r, hole centres and diameters.
Run: freecadcmd build_parts/pd_tie_segment.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b5b as ext  # noqa: E402
import step8lib as L  # noqa: E402

RING = ["LowerLayer", "UpperLayer", "BoltHoles"]
BRIDGE = ["Span", "LegsUpper", "LegsLower", "LapUp", "LapLow", "BoltHoles"]
AX = ("s", "t")


def pt(r, a_deg):
    a = math.radians(a_deg)
    return (r * math.cos(a), r * math.sin(a))


def sector(ri, ro, a_of, b_of):
    """Edges of the annular sector between bound A and bound B; a_of(r), b_of(r) = bound angle (deg, bay frame) at radius r."""
    return [("A", ri, pt(ri, a_of(ri)), pt(ri, b_of(ri))), ("L", pt(ri, b_of(ri)), pt(ro, b_of(ro))),
            ("A", ro, pt(ro, b_of(ro)), pt(ro, a_of(ro))), ("L", pt(ro, a_of(ro)), pt(ri, a_of(ri)))]


def leg(rr, ta, tb, y_out):
    """Leg outline: t band [ta, tb], above the circle of radius rr, up to s = y_out."""
    pa, pb_ = (math.sqrt(rr * rr - ta * ta), ta), (math.sqrt(rr * rr - tb * tb), tb)
    return [("A", rr, pa, pb_), ("L", pb_, (y_out, tb)), ("L", (y_out, tb), (y_out, ta)), ("L", (y_out, ta), pa)]


def main():
    p = L.params()
    T = pd.load_module("tie_ring")
    C = T.C
    d = T.dims(p)
    g = lambda k: L.G(p, k)
    z0, t, ro, ri = d["z0"], d["t"], d["ro"], d["ri"]
    tl, tt, hd = d["lap"]
    zm, z1 = z0 + tt, z0 + t
    rm = (ro + ri) / 2.0
    lam = math.degrees(tl / 2.0 / rm)
    w0, w1 = d["wing"]
    t_a = w0 + (w1 - w0 - tl)                                  # wing tongue |t| 50 to 80
    hood_ymax = L.quinn("start")["hood_23c"]["bbox"][4]
    clr, wspan = g("frame_upper.tie_bridge")[:2]
    y_in = hood_ymax + clr
    y_out = y_in + wspan
    J1, J2, TW = -15.0, 15.0, 60.0                             # joints and tower axes, degrees about the bay centre
    # bound angles (bay frame, deg) at radius r of the line |t'| = c parallel to a tower axis, on the bay side: tower at -60 (bay side t' > 0) or at +60 (t' < 0)
    foot_prev = lambda c: (lambda r: -TW + math.degrees(math.asin(c / r)))
    foot_next = lambda c: (lambda r: TW - math.degrees(math.asin(c / r)))
    feats = {}
    for bi in range(3):
        feats[f"tie_seg_{bi * 3 + 1}"] = RING
        feats[f"tie_seg_{bi * 3 + 2}"] = BRIDGE
        feats[f"tie_seg_{bi * 3 + 3}"] = RING
    pb = pd.PartBuild("tie_segment", feats)
    refs = dict(T.build_all(p))
    pb.preflight(refs)
    wing_pt = lambda sg: pt(math.hypot(d["R"], t_a + tl / 2.0), sg * (TW - math.degrees(math.atan2(t_a + tl / 2.0, d["R"]))))      # M5 at (R, +-65) in the tower frame; sg -1 = tower at -60

    def holes(b, pts, z_top):
        sk = pb.sketch(b, "BoltCentres", "XY", pd.off(0, 0, z_top))
        ext.circles(pb, sk, pts, hd, "h")
        pb.hole(b, sk, hd, "BoltHoles")

    def layer(b, label, z, thick, edges, prefix):
        sk = pb.sketch(b, label + "Outline", "XY", pd.off(0, 0, z))
        for k, e in enumerate(edges if isinstance(edges[0], list) else [edges]):
            ext.outline(pb, sk, e, f"{prefix}{k}" if k else prefix, AX)
        pb.pad(b, sk, thick, label)

    for bi, phi in enumerate((90.0, 210.0, 330.0)):
        for ai in range(3):
            iid = f"tie_seg_{bi * 3 + ai + 1}"
            b = pb.body(iid, pd.azimuth(phi))
            if ai == 0:                                         # tower at -60: bay side t' > 0
                layer(b, "LowerLayer", z0, tt, sector(ri, ro, foot_prev(w1), lambda r: J1 + lam), "lo")
                layer(b, "UpperLayer", zm, tt, sector(ri, ro, foot_prev(t_a), lambda r: J1 - lam), "up")
                holes(b, [pt(rm, J1), wing_pt(-1)], z1)
            elif ai == 2:                                       # tower at +60: bay side t' < 0
                layer(b, "LowerLayer", z0, tt, sector(ri, ro, lambda r: J2 + lam, foot_next(w1)), "lo")
                layer(b, "UpperLayer", zm, tt, sector(ri, ro, lambda r: J2 - lam, foot_next(t_a)), "up")
                holes(b, [pt(rm, J2), wing_pt(1)], z1)
            else:
                sk = pb.sketch(b, "SpanOutline", "XY", pd.off(0, 0, z0))
                ext.rect(pb, sk, y_in, y_out, -105.0, 105.0, "sp", AX)
                pb.pad(b, sk, t, "Span")
                # right leg (t -105 to -75): upper half from r ro-0.1, lower half from ro+1; left leg (t 75 to 105) the other way round
                for lab, z, rr_r, rr_l in (("LegsUpper", zm, ro - 0.1, ro + 1.0), ("LegsLower", z0, ro + 1.0, ro - 0.1)):
                    sk = pb.sketch(b, lab + "Outline", "XY", pd.off(0, 0, z))
                    ext.outline(pb, sk, leg(rr_r, -105.0, -75.0, y_out), "lr", AX)
                    ext.outline(pb, sk, leg(rr_l, 75.0, 105.0, y_out), "ll", AX)
                    pb.pad(b, sk, tt, lab)
                layer(b, "LapUp", zm, tt, sector(ri, ro, lambda r: J1 - lam, lambda r: J1 + lam), "lu")
                layer(b, "LapLow", z0, tt, sector(ri, ro, lambda r: J2 - lam, lambda r: J2 + lam), "ll2")
                holes(b, [pt(rm, J1), pt(rm, J2)], z1)
    pb.save()


pd.run(main)
