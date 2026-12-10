"""Step 8.75.11 (batch B4, rings and brackets) helpers that step8pd.py does not have (single batch). Runs under freecadcmd.
  lobed_outline  closed outline of a disc with radial lobes: arcs about the origin and straight lobe sides, DoF 0, named handles
  circles        many circles of one diameter in one sketch (hole centres), every centre named and pinned
  rect           rectangle by its four corners, named p<i>_<axis>; the thin wrapper that keeps the part scripts short
All sketch geometry goes through step8pd.PartBuild (_pin, poly, circle) so the constraint names follow the same rule."""
import math

import step8pd as pd


def lobed_outline(pb, sk, r_base, r_lobe, hw, angles_deg, prefix="lobe"):
    """Outline of a base disc (radius r_base, about the sketch origin) with one lobe at each azimuth in angles_deg (counter-clockwise order): the lobe has
    straight sides at |t| = hw from the disc to the flat end at s = r_lobe. Per lobe: three lines (side, end, side); between lobes one arc.
    Names: <prefix><k>c1_x / _y and <prefix><k>c2_x / _y (the two outer corners of lobe k, sketch frame), <prefix>_r (arc radius of the base disc).
    Perpendicular constraints at the corners hold each side normal to the end line; the side ends on the arcs are found by the solver. Returns DoF-0 sketch."""
    import Part
    import Sketcher
    V = pd.V
    n = len(angles_deg)
    s_in = math.sqrt(r_base ** 2 - hw ** 2)
    lines, arcs, corners = [], [], []
    for th in angles_deg:
        a = math.radians(th)
        u, nn = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        pin = (s_in * u[0] - hw * nn[0], s_in * u[1] - hw * nn[1])
        c1 = (r_lobe * u[0] - hw * nn[0], r_lobe * u[1] - hw * nn[1])
        c2 = (r_lobe * u[0] + hw * nn[0], r_lobe * u[1] + hw * nn[1])
        pout = (s_in * u[0] + hw * nn[0], s_in * u[1] + hw * nn[1])
        corners.append((pin, c1, c2, pout))
    for k in range(n):
        pin, c1, c2, pout = corners[k]
        lines.append([sk.addGeometry(Part.LineSegment(V(*p, 0), V(*q, 0)), False) for p, q in ((pin, c1), (c1, c2), (c2, pout))])
    for k in range(n):
        p0, p1 = corners[k][3], corners[(k + 1) % n][0]
        a0, a1 = math.atan2(p0[1], p0[0]), math.atan2(p1[1], p1[0])
        if a1 <= a0:
            a1 += 2 * math.pi
        arcs.append(sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(0, 0, 0), V(0, 0, 1), r_base), a0, a1), False))
    for k in range(n):
        l1, l2, l3 = lines[k]
        sk.addConstraint(Sketcher.Constraint("Coincident", l1, 2, l2, 1))
        sk.addConstraint(Sketcher.Constraint("Coincident", l2, 2, l3, 1))
        sk.addConstraint(Sketcher.Constraint("Coincident", arcs[k - 1], 2, l1, 1))
        sk.addConstraint(Sketcher.Constraint("Coincident", l3, 2, arcs[k], 1))
        sk.addConstraint(Sketcher.Constraint("Perpendicular", l1, l2))
        sk.addConstraint(Sketcher.Constraint("Perpendicular", l3, l2))
        pb._pin(sk, l2, 1, corners[k][1][0], corners[k][1][1], f"{prefix}{k}c1_x", f"{prefix}{k}c1_y")
        pb._pin(sk, l2, 2, corners[k][2][0], corners[k][2][1], f"{prefix}{k}c2_x", f"{prefix}{k}c2_y")
    for a in arcs:
        sk.addConstraint(Sketcher.Constraint("Coincident", a, 3, -1, 1))
    i = sk.addConstraint(Sketcher.Constraint("Radius", arcs[0], r_base))
    sk.renameConstraint(i, prefix + "_r")
    for a in arcs[1:]:
        sk.addConstraint(Sketcher.Constraint("Equal", arcs[0], a))
    return lines, arcs


def circles(pb, sk, pts, d, prefix):
    """One circle of diameter d at each (x, y) of pts: names <prefix><i>_d / _x / _y. A Hole feature on the sketch takes d as its Diameter."""
    return [pb.circle(sk, x, y, d, f"{prefix}{i}") for i, (x, y) in enumerate(pts)]


def rect(pb, sk, x0, x1, y0, y1, prefix, axes=("x", "y")):
    """Rectangle by its corners (x0, y0), (x1, y0), (x1, y1), (x0, y1); poly() names p<i>_<axis> become <prefix><i>_<axis>."""
    return pb.poly(sk, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], prefix, axes)

