"""Step 8.75.11 (batch B6, collets) helpers that step8pd.py does not have. Runs under freecadcmd, on the PartBuild of build_parts/step8pd.py.
  outline_arc  closed outline of lines with ONE circular arc edge (the bore lip fillet): every vertex pinned and named like PartBuild.poly, the arc
               carries a named Radius constraint; DoF 0
  rect_at      rectangle rotated about the sketch origin to an azimuth, vertices pinned and named (several in one sketch: rim notches)
Candidates for step8pd: outline_arc (any revolution profile with one fillet)."""
import math

import step8pd as pd


def _circle3(a, m, b):
    """Centre and radius of the circle through three points."""
    ax, ay = a
    bx, by = m
    cx, cy = b
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy), math.hypot(ax - ux, ay - uy)


def outline_arc(pb, sk, pts, arc_i, mid, prefix, axes=("x", "y"), radius_name="lip_r"):
    """Closed outline through pts (in order); the edge pts[arc_i] -> pts[arc_i + 1] is a circular arc passing through `mid`, every other edge a line.
    Vertex names <prefix><i>_<axis> (as PartBuild.poly); the arc radius is the named constraint `radius_name` (value from the three points).
    The arc is stored counter-clockwise; its end points are pinned, the radius fixes the centre on the side of `mid`."""
    import Part
    import Sketcher
    V = pd.V
    n = len(pts)
    a, b = pts[arc_i], pts[(arc_i + 1) % n]
    cen, R = _circle3(a, mid, b)
    ang = lambda p: math.atan2(p[1] - cen[1], p[0] - cen[0])
    a0, am, a1 = ang(a), ang(mid), ang(b)
    two = 2 * math.pi
    ccw = ((am - a0) % two) < ((a1 - a0) % two)          # A -> mid -> B counter-clockwise
    s, t = (a0, a1) if ccw else (a1, a0)
    if t <= s:
        t += two
    ids = []
    arc_id = None
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        if i == arc_i:
            arc_id = sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(cen[0], cen[1], 0), V(0, 0, 1), R), s, t), False)
            ids.append(arc_id)
        else:
            ids.append(sk.addGeometry(Part.LineSegment(V(*p, 0), V(*q, 0)), False))
    # end of edge i meets start of edge i + 1; the arc's start point is A when ccw, B otherwise
    def end_of(i):
        return (1, 2) if False else None
    for i in range(n):
        j = (i + 1) % n
        pi_ = 2 if not (i == arc_i and not ccw) else 1
        pj_ = 1 if not (j == arc_i and not ccw) else 2
        sk.addConstraint(Sketcher.Constraint("Coincident", ids[i], pi_, ids[j], pj_))
    for i, (x, y) in enumerate(pts):
        if i == arc_i:
            gpos = (arc_id, 1 if ccw else 2)
        elif i == (arc_i + 1) % n:
            gpos = (arc_id, 2 if ccw else 1)
        else:
            gpos = (ids[i], 1)
        pb._pin(sk, gpos[0], gpos[1], x, y, f"{prefix}{i}_{axes[0]}", f"{prefix}{i}_{axes[1]}")
    k = sk.addConstraint(Sketcher.Constraint("Radius", arc_id, R))
    sk.renameConstraint(k, radius_name)
    return ids


def rect_at(pb, sk, az_deg, r0, r1, hw, prefix, axes=("x", "y")):
    """Rectangle spanning radius r0 to r1 and +-hw across, turned to azimuth az_deg about the sketch origin (corners computed, then pinned and named)."""
    a = math.radians(az_deg)
    ca, sa = math.cos(a), math.sin(a)
    corners = [(r0, -hw), (r1, -hw), (r1, hw), (r0, hw)]
    return pb.poly(sk, [(r * ca - t * sa, r * sa + t * ca) for r, t in corners], prefix, axes)
