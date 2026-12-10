"""Step 8.75.11 (batch B5b, tower and tie ring) helpers that step8pd.py does not have. Runs under freecadcmd, on the PartBuild of build_parts/step8pd.py.
  rect, circles   rectangle by its corners; many circles of one diameter in one sketch (named, pinned)
  outline         closed wire of straight lines and arcs about the sketch origin, DoF 0: every line end and every arc-end vertex is pinned by named
                  DistanceX / DistanceY, arcs take a named Radius and a Coincident centre on the origin
  sector          annular sector between two bounds, each bound a radial line (angle) or a straight line offset from a tower axis (the tie ring)
  linear          PartDesign::LinearPattern of a Hole or Pad: occurrences and length are the edit handles
All geometry goes through step8pd.PartBuild._pin so the constraint names follow the pilot rule."""
import math

import step8pd as pd


def circles(pb, sk, pts, d, prefix):
    """One circle of diameter d at each (x, y) of pts: names <prefix><i>_d / _x / _y. A Hole feature on the sketch takes d as its Diameter."""
    return [pb.circle(sk, x, y, d, f"{prefix}{i}") for i, (x, y) in enumerate(pts)]


def rect(pb, sk, x0, x1, y0, y1, prefix, axes=("x", "y")):
    """Rectangle by its corners (x0, y0), (x1, y0), (x1, y1), (x0, y1); names <prefix><i>_<axis>."""
    return pb.poly(sk, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], prefix, axes)


def _key(p):
    return (round(p[0], 6), round(p[1], 6))


def outline(pb, sk, edges, prefix, axes=("x", "y")):
    """Closed wire in the sketch plane. edges: in order around the wire, ("L", p, q) a straight line from p to q, or ("A", r, p, q) an arc of radius r about the
    sketch origin from p to q (the short way round, < 180 deg). Vertices are shared by position (1e-6). Constraints: Coincident at every vertex, arc centre on
    the origin, named Radius <prefix>a<k>_r per arc; a vertex of lines only is pinned by DistanceX and DistanceY (<prefix><i>_<axis>), a vertex on an arc by
    one coordinate, the one that moves faster along the circle (the other follows the radius). Constraint count equals the unknowns: DoF 0."""
    import Part
    import Sketcher
    V = pd.V
    members = {}                       # vertex key -> [(geo, pos)]
    order = []
    pts = {}
    arcs = []
    kinds = {}
    for e in edges:
        if e[0] == "L":
            _, p, q = e
            g = sk.addGeometry(Part.LineSegment(V(p[0], p[1], 0), V(q[0], q[1], 0)), False)
            ends = ((p, 1), (q, 2))
        else:
            _, r, p, q = e
            ap, aq = math.atan2(p[1], p[0]), math.atan2(q[1], q[0])
            ccw = ((aq - ap) % (2 * math.pi)) < math.pi
            a0, a1 = (ap, aq) if ccw else (aq, ap)
            if a1 <= a0:
                a1 += 2 * math.pi
            g = sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(0, 0, 0), V(0, 0, 1), r), a0, a1), False)
            sk.addConstraint(Sketcher.Constraint("Coincident", g, 3, -1, 1))
            i = sk.addConstraint(Sketcher.Constraint("Radius", g, r))
            sk.renameConstraint(i, f"{prefix}a{len(arcs)}_r")
            arcs.append(g)
            ends = ((p, 1 if ccw else 2), (q, 2 if ccw else 1))
        for pt, pos in ends:
            k = _key(pt)
            if k not in members:
                members[k] = []
                order.append(k)
                pts[k] = pt
                kinds[k] = "L"
            members[k].append((g, pos))
            if e[0] == "A":
                kinds[k] = "A"
    for k in order:
        m = members[k]
        assert len(m) == 2, f"vertex {k}: {len(m)} edges"
        sk.addConstraint(Sketcher.Constraint("Coincident", m[0][0], m[0][1], m[1][0], m[1][1]))
    for i, k in enumerate(order):
        x, y = pts[k]
        g, pos = members[k][0]
        nx, ny = f"{prefix}{i}_{axes[0]}", f"{prefix}{i}_{axes[1]}"
        if kinds[k] == "L":
            pb._pin(sk, g, pos, x, y, nx, ny)
        else:
            pb._pin(sk, g, pos, x, y, nx, ny, free=((ny,) if abs(y) >= abs(x) else (nx,)))
    return order


def linear(pb, body, feature, sketch, count, length, label, axis="V_Axis"):
    """PartDesign::LinearPattern of `feature` along the sketch axis (V_Axis = sketch y): `count` occurrences over `length` between the first and the last
    (Extent mode). count and length are the edit handles. A Transformed feature does not take the Tip itself; the next feature must follow it."""
    lp = body.newObject("PartDesign::LinearPattern", label)
    lp.Originals = [feature]
    lp.Direction = (sketch, [axis])
    lp.Mode = "Extent"
    lp.Length = length
    lp.Occurrences = count
    lp.Refine = True
    body.Tip = lp
    return pb._done(lp)
