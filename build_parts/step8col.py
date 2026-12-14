"""Step 8.6 column-frame helpers (exploratory pass, LLM-PLM 7.6). Pure python above the FreeCAD section.

Column frame: s = radial distance from the jig axis along the column azimuth, t = tangential (counter-clockwise positive), z = z_S.
World (x, y) = s (cos th, sin th) + t (-sin th, cos th). Column azimuths from Quinn's layout (solids_start.json axis_theta):
a 150, b 30, c 270 (DECLARED, Quinn 12.4). Sides: every leg is a copy of leg b (DN 63 (z), Sean 2026-12-11), so each side table holds one value on a, b, c. Quinn's layout drew load-cell seat, carrier, descent arm and
bottom bracket of leg a (and the arm of leg c) on the other side; the probes and tests that read his solids carry a named exception."""
import math

COL = {"a": 150.0, "b": 30.0, "c": 270.0}
SIDE_SEAT = {"a": -1, "b": -1, "c": -1}      # loadcell_seat_leg_<x> t sign: every leg is a copy of leg b (DN 63 (z), Sean 2026-12-11; Quinn drew a +1)
SIDE_CARRIER = {"a": -1, "b": -1, "c": -1}   # bracket_anchor_<x> t sign (DN 63 (z); Quinn drew a +1)
SIDE_ARM = {"a": -1, "b": -1, "c": -1}        # descent arm and pad t sign (DN 63 (z); pad azimuths 124 / 4 / 244; Quinn drew 176 / 4 / 296)
SIDE_SWITCH = {"a": -1, "b": -1, "c": -1}   # home_switch_<x> t sign
ARM_SIDE = {"a": 1, "b": 1, "c": 1}        # bottom-bracket arm, stabilizer-ring bracket holes and their heads: t sign, opposite the load-cell seat (SIDE_SEAT); ONE table (Step 8.6.4); one value on every leg (DN 63 (z))
POSE_DZ = {"load": 125.0, "start": 0.0, "capture_end": -500.0, "park": 364.69, "top_stop": 369.69}   # moving group; + park_dz 5.16 gives park 369.85, top_stop 374.85 (1000 bar, params jig2.poses, stroke 869.85)


def to_world(x, s, t):
    th = math.radians(COL[x])
    return (s * math.cos(th) - t * math.sin(th), s * math.sin(th) + t * math.cos(th))


def to_col(x, px, py):
    th = math.radians(COL[x])
    return (px * math.cos(th) + py * math.sin(th), -px * math.sin(th) + py * math.cos(th))


# ------------------------------------------------------------------ FreeCAD (local frame builders; rotate once with place())
def V(x, y=0.0, z=0.0):
    import FreeCAD as App
    return App.Vector(x, y, z)


def box(s0, s1, t0, t1, z0, z1):
    import Part
    return Part.makeBox(s1 - s0, t1 - t0, z1 - z0, V(s0, t0, z0))


def tbox(s0, s1, sg, ta, tb, z0, z1):
    """box with t band |t| ta..tb on side sg (+1 / -1)."""
    lo, hi = sorted((sg * ta, sg * tb))
    return box(s0, s1, lo, hi, z0, z1)


def zcyl(s, t, r, z0, z1):
    import Part
    return Part.makeCylinder(r, z1 - z0, V(s, t, z0), V(0, 0, 1))


def scyl(s0, s1, t, z, r):
    """cylinder along +s from s0 to s1 at (t, z)."""
    import Part
    return Part.makeCylinder(r, s1 - s0, V(s0, t, z), V(1, 0, 0))


def tcyl(t0, t1, s, z, r):
    """cylinder along +t from t0 to t1 at (s, z)."""
    import Part
    lo, hi = sorted((t0, t1))
    return Part.makeCylinder(r, hi - lo, V(s, lo, z), V(0, 1, 0))


def poly(pts, z0, z1):
    import Part
    v = [V(a, b, z0) for a, b in pts]
    return Part.Face(Part.makePolygon(v + [v[0]])).extrude(V(0, 0, z1 - z0))


def fuse(shapes):
    s = shapes[0].multiFuse(shapes[1:]) if len(shapes) > 1 else shapes[0]
    return s.removeSplitter()


def cut(base, tools):
    t = tools[0].multiFuse(tools[1:]) if len(tools) > 1 else tools[0]
    return base.cut(t).removeSplitter()


def place(sh, x):
    """column frame -> world (rotate about the jig axis by the column azimuth)."""
    s = sh.copy()
    s.rotate(V(0, 0, 0), V(0, 0, 1), COL[x])
    return s


def solid(sh):
    if len(sh.Solids) != 1:
        raise RuntimeError("expected one solid, got %d" % len(sh.Solids))
    return sh.Solids[0]


# bracket foot bolt points shared by the printed feet (inserts) and the metal rings (clearance), column frame (s, |t|), mirrored in t
TOP_FOOT_ST = [(198.0, 47.35), (214.0, 47.35)]
BOT_FOOT_ST = [(s_, t_) for s_ in (125.0, 135.0, 145.0) for t_ in (37.0, 49.0)]   # arm side only (mirrored for column a): 3 rows x 2; worst hole edge to the ring rim (145, 49) 9.2 >= 1.5 D 8.25 (Step 8.6.4 close, Loftsman F3)


def to_world_xy(th_deg, s, t):
    th = math.radians(th_deg)
    return (s * math.cos(th) - t * math.sin(th), s * math.sin(th) + t * math.cos(th))


LINK_BOLT_ST = [(137.5, -44.0), (137.5, 44.0), (146.5, -44.0), (146.5, 44.0)]   # PVC link socket bolts, link frame (s radial at the link azimuth, t)
