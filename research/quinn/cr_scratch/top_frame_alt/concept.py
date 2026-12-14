"""Build layout at 1540 columns (Quinn 2026-12-13 final): one HGR15 line per column (340 + 1200) on the inboard slot t -15,
jackscrew on the +t side face, top frame = 3 x 980 tangential bars on the column tops (the tee is blocked, see study.md).
Simple solids, z_S. Column frame: s radial, t tangential (+t = azimuth +90)."""
import math
import FreeCAD as App, Part
V = App.Vector
R = 311.0
AZ = {"a": 150.0, "b": 30.0, "c": 270.0}
FOOT, TOP = 81.05, 1621.05
TRAVEL = 914.02                      # capture_end -> top_stop, was 635.16
DZ_TOP = TRAVEL - 500.0              # top_stop dz (capture_end -500 unchanged) = 414.02
RAIL_T = -15.0
JOINT = FOOT + 340.0                 # 340 piece below, 1200 above
SCREW_T = 70.0                       # axis 40 off the +t face
ANCHOR_BRG = 371.99
GUIDE = (1427.42, 1474.58)
BRK_LEG = 136.41                     # 8020_bracket_v2_good.step, MEASURED 60.62 x 136.41 x 136.41


def cf(sh, az):
    s = sh.copy(); s.rotate(V(0, 0, 0), V(0, 0, 1), az); return s


def bracket(t_side):
    """L envelope of Quinn's bracket on a column side face: vertical leg on the face, horizontal leg under the bar."""
    sgn = 1 if t_side > 0 else -1
    v = Part.makeBox(60, 8, BRK_LEG, V(281, 30 if sgn > 0 else -38, TOP - BRK_LEG))
    h = Part.makeBox(60, BRK_LEG, 8, V(281, 30 if sgn > 0 else -30 - BRK_LEG, TOP - 8))
    return v.fuse(h)


def build():
    out = {}
    for k, az in AZ.items():
        out["rail_low_" + k] = cf(Part.makeBox(15, 15, 340, V(266, RAIL_T - 7.5, FOOT)), az)
        out["rail_high_" + k] = cf(Part.makeBox(15, 15, 1200, V(266, RAIL_T - 7.5, JOINT)), az)
        out["bar_" + k] = cf(Part.makeBox(60, 980, 60, V(281, -490, TOP)), az)
        out["brk_p_" + k] = cf(bracket(1), az); out["brk_m_" + k] = cf(bracket(-1), az)
        out["screw_" + k] = cf(Part.makeCylinder(7, GUIDE[1] - (ANCHOR_BRG - 20), V(R, SCREW_T, ANCHOR_BRG - 20)), az)
        out["guide_" + k] = cf(Part.makeBox(60, 70, GUIDE[1] - GUIDE[0], V(281, 30, GUIDE[0])), az)
        out["anchor_" + k] = cf(Part.makeBox(60, 70, ANCHOR_BRG + 15 - 208.0, V(281, 30, 208.0)), az)
    # corner gusset plates at the three outboard vertices (r 622 on the lobe azimuths), printed, top and bottom
    for laz in (90.0, 210.0, 330.0):
        a = math.radians(laz); c = V(622 * math.cos(a), 622 * math.sin(a), 0)
        pts = [c * (1.0), c * (0.80) + V(-math.sin(a), math.cos(a), 0) * 150, c * 0.80 - V(-math.sin(a), math.cos(a), 0) * 150]
        w = Part.makePolygon(pts + [pts[0]]); f = Part.Face(w)
        for z in (TOP - 6, TOP + 60):
            p = f.extrude(V(0, 0, 6)); p.translate(V(0, 0, z)); out["gusset_%d_%d" % (laz, z)] = p
    return out
