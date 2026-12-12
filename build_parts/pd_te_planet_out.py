"""te_planet_out: 3 x PETG 40T output planets (Step 12.6.4 lane C3), and the lane C3 PSRU library ("c3lib", loaded by pd_te_planet_in, pd_te_ring_in,
pd_te_ring_out, pd_te_spider_in, pd_te_spider_out and pd_te_sun_shaft through importlib, as lane C2 does with pd_te_drill_flange.py).

Geometry: build_parts/te_geo_psru.py psru(p) (Loftsman 12.6.3, Topologist SIGN WITH EDITS r2); nothing re-derived here. Frame z_F.
Helical teeth (LLM-PLM 2.5 case 3, 2.6; Step 4 record): one closed transverse outline wire per section plane (segments.ends_z of the member),
turned sense x 360 (z - z_ref) / lead about the member axis; a ruled loft through the n + 1 sections; segment twist <= 2 acos(1 - 0.005 / r_max).
  external member  outline of all z teeth, seam at the tip-land midpoint of tooth 0; common with the face blank (r tip_r + 0.5, 0.5 x 45 chamfer
                   cones per end, each revolved with its seam at that end's tooth-0 centre); the toothed solid is fused to the Body in one Boolean.
  ring             cutter outline through all 100 spaces (cutter tip = ring root r 102 with the 0.465 root fillets, cutter root = ring tip r 97.5),
                   seam at the cutter root-land midpoint (phase + 180 / z), cut from a solid disc r 110 in one Boolean.
Transverse profile per member: involute flank (B-spline through N_FLANK points), radial line below r_b where r_b > root_r, root fillet tangent to the
flank and the root circle, root arc, tip arc. Each planet Body is built in its own frame (centre at the origin) with Body.Placement = translation to
the planet centre (the PSRU lane puts every planet of a stage at the same phase psi in that frame).
12.6.5 production (LLM-PLM 5.2.1 Additive, 7.6): planet bore fit (te_psru.planet_bore_clear, bore_lead_in), ring-pin hole flat print roof (lane C1 form);
a part whose FCStd holds the 12.6.4 feature list takes them as features added on the existing FCStd, checked inside the feature tool box (additive()).
Run: freecadcmd build_parts/pd_te_planet_out.py from the repo root. Sentinels STEP8_PD_OK, TE_C3_RECORD_OK."""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402
import te_geo_psru as GP  # noqa: E402

pd, common = B.pd, B.common
GP.common = common          # te_ key reads land in the Body ParamsSlice (step8pd records common.get)
MATERIAL = "PETG"
N_FLANK = 31                # points per involute flank B-spline (te_geo_psru section 2: at least 25)
OVERRUN = 1.0               # DECLARED 12.6.4: cut tools run 1.0 past the faces they open through
SENTINEL = "TE_C3_RECORD_OK"


def params():
    return B.params()


def g(p, k):
    return common.get(p, k)


def V(x=0.0, y=0.0, z=0.0):
    return pd.V(x, y, z)


def lab(f, label):
    f.Label = label
    return f


def geo(p):
    ps = GP.psru(p)
    if ps["fallback_used"]:
        raise RuntimeError(f"te_ keys on FALLBACK: {ps['fallback_used']}")
    return ps


def part_of(m):
    """Registry part id of a member (te_geo_psru gives a planet's instance id in its "part" field)."""
    return {"planet": f"te_planet_{m['stage']}", "ring": f"te_ring_{m['stage']}", "sun": "te_sun_shaft"}[m["role"]]


def members_of(ps, part):
    """Members of registry part `part` (planets: one per instance; sun: out and in sets)."""
    return [m for m in ps["members"].values() if part_of(m) == part]


# ------------------------------------------------------------------ transverse profile (member frame, tooth / space 0 centred on angle 0, z = 0)
def inv(a):
    return math.tan(a) - a


def half(m, rho):
    """Half-angle of the tooth (external) or space (ring) at radius rho; constant below r_b (radial line)."""
    rb = m["r_base"]
    rho = max(rho, rb)
    return m["half_angle_ref"] + inv(math.radians(m["alpha_t_deg"])) - inv(math.acos(rb / rho))


def pol(r, a):
    return (r * math.cos(a), r * math.sin(a))


def flank_xy(m, rho):
    return pol(rho, half(m, rho))


def _dist_flank(m, c, r_lo, r_hi):
    """Least distance from point c to the + flank between radii r_lo and r_hi, and the radius of the foot."""
    best = (1e9, None)
    n = 400
    for i in range(n + 1):
        rho = r_lo + (r_hi - r_lo) * i / n
        x, y = flank_xy(m, rho)
        d = math.hypot(x - c[0], y - c[1])
        if d < best[0]:
            best = (d, rho)
    lo, hi = max(r_lo, best[1] - (r_hi - r_lo) / n), min(r_hi, best[1] + (r_hi - r_lo) / n)
    for _ in range(80):                                   # golden section on the bracket
        a = hi - (hi - lo) * 0.618034
        b = lo + (hi - lo) * 0.618034
        da = math.hypot(flank_xy(m, a)[0] - c[0], flank_xy(m, a)[1] - c[1])
        db = math.hypot(flank_xy(m, b)[0] - c[0], flank_xy(m, b)[1] - c[1])
        if da < db:
            hi = b
        else:
            lo = a
    rho = (lo + hi) / 2
    x, y = flank_xy(m, rho)
    return math.hypot(x - c[0], y - c[1]), rho


def fillet(m, f):
    """Root fillet radius f. External: centre on r root + f in the space, tangent to the flank (or radial line) and the root circle.
    Ring (cutter): centre on r root - f inside the cutter tooth (the ring space), tangent to the flank and the root circle r root_r.
    Returns {centre, t_flank (x, y), rho_t, t_root (x, y), phi}."""
    ring = m["role"] == "ring"
    root, tip = m["root_r"], m["tip_r"]
    rc = root - f if ring else root + f
    r_lo, r_hi = (tip, root) if ring else (root, tip)
    if ring:
        a, b = 0.0, half(m, rc)                         # F(a) > 0 far inside the space, F(b) < 0 on the flank
    else:
        a, b = math.pi / m["z"], half(m, rc)            # F(a) > 0 at the space centre, F(b) < 0 on the flank
    fa = _dist_flank(m, pol(rc, a), r_lo, r_hi)[0] - f
    fb = _dist_flank(m, pol(rc, b), r_lo, r_hi)[0] - f
    if not (fa > 0 > fb):
        raise RuntimeError(f"fillet bracket {m['instance']}: {fa}, {fb}")
    for _ in range(70):
        c = (a + b) / 2
        fc = _dist_flank(m, pol(rc, c), r_lo, r_hi)[0] - f
        if fc > 0:
            a = c
        else:
            b = c
    phi = (a + b) / 2
    cen = pol(rc, phi)
    d, rho_t = _dist_flank(m, cen, r_lo, r_hi)
    if abs(d - f) > 1e-6:
        raise RuntimeError(f"fillet solve {m['instance']}: distance {d} vs {f}")
    if ring and not (tip < rho_t < root):
        raise RuntimeError(f"fillet tangent {rho_t} outside the flank")
    if not ring and not (root < rho_t < tip):
        raise RuntimeError(f"fillet tangent {rho_t} outside the flank")
    if not ring and phi >= math.pi / m["z"]:
        raise RuntimeError("fillets meet: no root land")
    return {"centre": cen, "t_flank": flank_xy(m, rho_t), "rho_t": rho_t, "t_root": pol(root, phi), "phi": phi}


def _rot(pt, a):
    c, s = math.cos(a), math.sin(a)
    return (pt[0] * c - pt[1] * s, pt[0] * s + pt[1] * c)


def _mir(pt):
    return (pt[0], -pt[1])


def _arc_mid(c, p0, p1, r):
    vx, vy = (p0[0] - c[0]) + (p1[0] - c[0]), (p0[1] - c[1]) + (p1[1] - c[1])
    n = math.hypot(vx, vy)
    return (c[0] + r * vx / n, c[1] + r * vy / n)


def tooth_pieces(m, f):
    """Edges of one tooth (external) or cutter tooth (ring) centred on angle 0, + side, from the tip land down to the root circle:
    [("bs", pts), ("line", p0, p1)?, ("arc", p0, pm, p1)] plus the tip half-angle and root fillet angle phi."""
    fl = fillet(m, f)
    ring = m["role"] == "ring"
    tip_r = m["root_r"] if ring else m["tip_r"]            # cutter tip = ring root
    rb = m["r_base"]
    out = []
    if ring:
        # cutter: tip arc r 102 out to the fillet, fillet down to the flank, involute down to r 97.5
        r_top, r_bot = fl["rho_t"], m["tip_r"]
        rhos = [r_top + (r_bot - r_top) * i / (N_FLANK - 1) for i in range(N_FLANK)]
        pts = [flank_xy(m, r) for r in rhos]
        pts[0] = fl["t_flank"]
        fil = ("arc", fl["t_root"], _arc_mid(fl["centre"], fl["t_root"], fl["t_flank"], f), fl["t_flank"])
        return {"fillet": fil, "flank": [("bs", pts)], "tip_half": fl["phi"], "root_half": half(m, m["tip_r"]), "fl": fl, "tip_r": tip_r,
                "root_r": m["tip_r"]}
    r_top = m["tip_r"]
    lo = max(rb, fl["rho_t"])
    rhos = [r_top + (lo - r_top) * (1 - math.cos(math.pi / 2 * i / (N_FLANK - 1))) for i in range(N_FLANK)]
    pts = [flank_xy(m, r) for r in rhos]
    if fl["rho_t"] < rb:
        pts[-1] = flank_xy(m, rb)
        out.append(("bs", pts))
        out.append(("line", flank_xy(m, rb), fl["t_flank"]))
    else:
        pts[-1] = fl["t_flank"]
        out.append(("bs", pts))
    fil = ("arc", fl["t_flank"], _arc_mid(fl["centre"], fl["t_flank"], fl["t_root"], f), fl["t_root"])
    return {"fillet": fil, "flank": out, "tip_half": half(m, m["tip_r"]), "root_half": fl["phi"], "fl": fl, "tip_r": m["tip_r"],
            "root_r": m["root_r"]}


def _xform(e, a, mirror=False, reverse=False):
    def t(pt):
        return _rot(_mir(pt) if mirror else pt, a)
    if e[0] == "bs":
        pts = [t(q) for q in e[1]]
        return ("bs", pts[::-1] if reverse else pts)
    if e[0] == "line":
        a0, a1 = t(e[1]), t(e[2])
        return ("line", a1, a0) if reverse else ("line", a0, a1)
    a0, am, a1 = t(e[1]), t(e[2]), t(e[3])
    return ("arc", a1, am, a0) if reverse else ("arc", a0, am, a1)


def _circ_arc(r, a0, a1):
    return ("arc", pol(r, a0), pol(r, (a0 + a1) / 2), pol(r, a1))


def outline_2d(m, f):
    """Closed CCW outline, member frame, as an edge list starting at the seam vertex.
    External: tip-land midpoint of tooth 0 (angle 0). Ring cutter: cutter root-land midpoint beside space 0 (angle 180 / z)."""
    z = m["z"]
    P = 2 * math.pi / z
    tp = tooth_pieces(m, f)
    ht, hr = tp["tip_half"], tp["root_half"]
    edges = []
    if m["role"] != "ring":
        # + side going down (tip -> root): flank pieces then fillet; - side going up: mirrored, reversed
        down = tp["flank"] + [tp["fillet"]]
        edges.append(_circ_arc(tp["tip_r"], 0.0, ht))
        for k in range(z):
            c0, c1 = k * P, (k + 1) * P
            edges += [_xform(e, c0) for e in down]
            edges.append(_circ_arc(tp["root_r"], c0 + hr, c1 - hr))
            edges += [_xform(e, c1, mirror=True, reverse=True) for e in reversed(down)]
            edges.append(_circ_arc(tp["tip_r"], c1 - ht, c1 if k == z - 1 else c1 + ht))
    else:
        # cutter tooth k: - side going up (root r 97.5 -> fillet -> tip r 102), tip arc, + side going down
        down = [tp["fillet"]] + tp["flank"]                # + side from the tip arc end down to the root: fillet then flank
        edges.append(_circ_arc(tp["root_r"], P / 2, P - hr))
        for k in range(1, z + 1):
            c = k * P
            edges += [_xform(e, c, mirror=True, reverse=True) for e in reversed(down)]
            edges.append(_circ_arc(tp["tip_r"], c - ht, c + ht))
            edges += [_xform(e, c) for e in down]
            edges.append(_circ_arc(tp["root_r"], c + hr, c + (P / 2 if k == z else P - hr)))
    # close every joint exactly (each edge starts where the previous one ends)
    def first(e):
        return e[1][0] if e[0] == "bs" else e[1]

    def last(e):
        return e[1][-1] if e[0] == "bs" else (e[2] if e[0] == "line" else e[3])
    worst = 0.0
    for i, e in enumerate(edges):
        nxt = edges[(i + 1) % len(edges)]
        worst = max(worst, math.hypot(last(e)[0] - first(nxt)[0], last(e)[1] - first(nxt)[1]))
    if worst > 1e-9:
        raise RuntimeError(f"outline {m['instance']}: joint gap {worst}")
    return edges, tp


def outline_wire(m, f):
    """Part.Wire of outline_2d at z = 0 (member frame)."""
    import Part
    edges, tp = outline_2d(m, f)
    es = []
    for e in edges:
        if e[0] == "bs":
            bs = Part.BSplineCurve()
            bs.interpolate([V(x, y, 0) for x, y in e[1]])
            es.append(bs.toShape())
        elif e[0] == "line":
            es.append(Part.LineSegment(V(*e[1], 0), V(*e[2], 0)).toShape())
        else:
            es.append(Part.Arc(V(*e[1], 0), V(*e[2], 0), V(*e[3], 0)).toShape())
    for a, b in zip(es, es[1:] + es[:1]):                 # snap: identical end vertices
        pa, pb_ = a.Vertexes[-1].Point, b.Vertexes[0].Point
        if (pa - pb_).Length > 1e-7:
            raise RuntimeError(f"wire joint {(pa - pb_).Length}")
    w = Part.Wire(es)
    if not w.isClosed():
        raise RuntimeError("outline wire not closed")
    return w, len(es), tp


def theta_deg(m, z):
    return m["phase_deg"] + m["sense"] * 360.0 * (z - m["z_ref"]) / m["lead"]


def helix_loft(m, f):
    """Ruled loft through the member's section planes (segments.ends_z), member frame. Returns (solid, info)."""
    import Part
    t0 = time.time()
    w0, n_edges, tp = outline_wire(m, f)
    wires = []
    for z in m["segments"]["ends_z"]:
        w = w0.copy()
        w.rotate(V(), V(0, 0, 1), theta_deg(m, z))
        w.translate(V(0, 0, z))
        wires.append(w)
    sol = Part.makeLoft(wires, True, True)
    if sol.Volume < 0:
        sol.reverse()
    if not sol.isValid() or sol.Volume <= 0 or len(sol.Solids) != 1:
        raise RuntimeError(f"loft {m['instance']}: valid {sol.isValid()}, volume {sol.Volume}, solids {len(sol.Solids)}")
    tw = [theta_deg(m, b) - theta_deg(m, a) for a, b in zip(m["segments"]["ends_z"], m["segments"]["ends_z"][1:])]
    info = {"edges_per_section": n_edges, "sections": len(wires), "twist_deg": [round(x, 6) for x in tw], "limit_deg": m["segments"]["limit_deg"],
            "fillet_tangent_r": tp["fl"]["rho_t"], "loft_s": round(time.time() - t0, 1), "faces": len(sol.Faces)}
    if max(abs(x) for x in tw) > m["segments"]["limit_deg"] + 1e-9:
        raise RuntimeError(f"segment twist {max(abs(x) for x in tw)} over the limit {m['segments']['limit_deg']}")
    return sol, info


def _rev_piece(pts_rz, seam_deg):
    """Solid of revolution of an (r, z) polygon about +Z, profile placed in the half-plane at seam_deg (the revolve seam)."""
    import Part
    a = math.radians(seam_deg)
    w = Part.makePolygon([V(r * math.cos(a), r * math.sin(a), z) for r, z in pts_rz] + [V(pts_rz[0][0] * math.cos(a), pts_rz[0][0] * math.sin(a), pts_rz[0][1])])
    return Part.Face(w).revolve(V(), V(0, 0, 1), 360.0)


def face_blank(m):
    """External member blank (cross-review PSRU 2): r tip_r + 0.5 over the band, 0.5 x 45 chamfer cones at both ends continued to that radius,
    each end revolved with its seam at that end's tooth-0 centre."""
    bl = m["blank"]
    z0, z1 = bl["z"]
    R, c = bl["r"], bl["chamfer"]["size"]
    rt = m["tip_r"]
    s0, s1 = bl["chamfer"]["seam_deg_at_band_ends"]
    rise = R - (rt - c)                                   # 45 deg: z rise from (rt - c, z_end) to r R
    lo = _rev_piece([(0, z0), (rt - c, z0), (R, z0 + rise), (0, z0 + rise)], s0)
    mid = _rev_piece([(0, z0 + rise), (R, z0 + rise), (R, z1 - rise), (0, z1 - rise)], s0)
    hi = _rev_piece([(0, z1 - rise), (R, z1 - rise), (rt - c, z1), (0, z1)], s1)
    b = lo.multiFuse([mid, hi]).removeSplitter()
    if len(b.Solids) != 1:
        raise RuntimeError("face blank not one solid")
    return b.Solids[0]


def tooth_set(m, f):
    """External member toothed solid, member frame: helix loft common face blank."""
    lo, info = helix_loft(m, f)
    t = lo.common(face_blank(m))
    t = t.removeSplitter()
    if len(t.Solids) != 1 or not t.Solids[0].isValid():
        raise RuntimeError(f"tooth set {m['instance']}: solids {len(t.Solids)}")
    return t.Solids[0], info


def solid1(sh):
    return sh.Solids[0] if len(sh.Solids) == 1 else sh


def local_member(m):
    """Copy of the member with its centre at the origin (planet Body frame; the phase is about the planet's own centre)."""
    mm = dict(m)
    mm["centre_xy"] = [0.0, 0.0]
    return mm


# ------------------------------------------------------------------ sketches
def rz_profile(pb, sk, segs, prefix="p"):
    """Closed (r, z) profile on an XZ sketch: segs [("line", p0, p1) | ("arc", p0, p1, centre)], each starting where the previous ends.
    Every segment's start point is pinned (named DistanceX / DistanceY, PointOnObject on the axis); arcs carry a named Radius. DoF 0."""
    import Part
    import Sketcher
    ids, ends = [], []
    for s in segs:
        if s[0] == "line":
            ids.append(sk.addGeometry(Part.LineSegment(V(*s[1], 0), V(*s[2], 0)), False))
            ends.append((1, 2))
        else:
            p0, p1, c = s[1], s[2], s[3]
            r = math.hypot(p0[0] - c[0], p0[1] - c[1])
            a0, a1 = math.atan2(p0[1] - c[1], p0[0] - c[0]), math.atan2(p1[1] - c[1], p1[0] - c[0])
            cross = (p0[0] - c[0]) * (p1[1] - c[1]) - (p0[1] - c[1]) * (p1[0] - c[0])
            if cross > 0:                                  # CCW from p0 to p1
                while a1 <= a0:
                    a1 += 2 * math.pi
                ids.append(sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(*c, 0), V(0, 0, 1), r), a0, a1), False))
                ends.append((1, 2))
            else:                                          # CW: Sketcher arcs are CCW, so the arc runs p1 -> p0
                while a0 <= a1:
                    a0 += 2 * math.pi
                ids.append(sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(*c, 0), V(0, 0, 1), r), a1, a0), False))
                ends.append((2, 1))
            i = sk.addConstraint(Sketcher.Constraint("Radius", ids[-1], r))
            sk.renameConstraint(i, f"{prefix}{len(ids) - 1}_R")
    n = len(ids)
    for i in range(n):
        sk.addConstraint(Sketcher.Constraint("Coincident", ids[i], ends[i][1], ids[(i + 1) % n], ends[(i + 1) % n][0]))
    for i, s in enumerate(segs):
        x, y = s[1]
        pb._pin(sk, ids[i], ends[i][0], x, y, f"{prefix}{i}_r", f"{prefix}{i}_z")
    return ids


def rz_reference(segs, seam_deg=0.0):
    """OCCT solid of revolution of the same (r, z) profile (reference for the save() check)."""
    import Part
    a = math.radians(seam_deg)

    def P(q):
        return V(q[0] * math.cos(a), q[0] * math.sin(a), q[1])
    es = []
    for s in segs:
        if s[0] == "line":
            es.append(Part.LineSegment(P(s[1]), P(s[2])).toShape())
        else:
            p0, p1, c = s[1], s[2], s[3]
            r = math.hypot(p0[0] - c[0], p0[1] - c[1])
            mid = _arc_mid(c, p0, p1, r)
            es.append(Part.Arc(P(p0), P(mid), P(p1)).toShape())
    f = Part.Face(Part.Wire(es))
    return f.revolve(V(), V(0, 0, 1), 360.0)


def poly_segs(pts):
    return [("line", a, b) for a, b in zip(pts, pts[1:] + pts[:1])]


def radial_off(theta, r):
    """AttachmentOffset of a YZ-plane sketch: normal = radial unit vector at theta, origin at radius r, sketch x tangential, sketch y = z_F
    (as pd_te_backcap_cup.radial_off)."""
    import FreeCAD as App
    a = math.radians(theta)
    return App.Placement(V(r * math.sin(a), 0.0, r * math.cos(a)), App.Rotation(V(0, 1, 0), theta))


def check_radial(sk, theta, r):
    gp = sk.getGlobalPlacement()
    n = gp.Rotation.multVec(V(0, 0, 1))
    a = math.radians(theta)
    if abs(n.x - math.cos(a)) > 1e-9 or abs(n.y - math.sin(a)) > 1e-9 or abs(n.z) > 1e-9 or (gp.Base - V(r * math.cos(a), r * math.sin(a), 0)).Length > 1e-9:
        raise RuntimeError(f"{sk.Label}: normal {n}, origin {gp.Base}; radial theta {theta} at r {r} expected")


def check_xz_axis(sk):
    """Revolve sketches: XZ plane, sketch V axis = z_F axis, sketch x = +x_F (seam at theta 0)."""
    gp = sk.getGlobalPlacement()
    vx, vy = gp.Rotation.multVec(V(1, 0, 0)), gp.Rotation.multVec(V(0, 1, 0))
    if (vx - V(1, 0, 0)).Length > 1e-9 or (vy - V(0, 0, 1)).Length > 1e-9 or gp.Base.Length > 1e-9:
        raise RuntimeError(f"{sk.Label}: sketch x {vx}, y {vy}, origin {gp.Base}")


# ------------------------------------------------------------------ record
def write_record(part, meta):
    """parts_cache/topend/<part>.json from the saved FCStd (Body Shape, global). meta: ids, module, features, rotates, rotation_axis, print_round,
    record, teeth (record level), instance_extra {iid: {...}}, plus seat_on / tooth_band_z etc. copied as they are."""
    import FreeCAD as App
    import Part
    p = params()
    rho = g(p, "te_mass.density")[MATERIAL]
    path = pd.PART_DIR / f"{part}.FCStd"
    doc = App.openDocument(str(path))
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body"}
        insts, vol = [], 0.0
        for iid in meta["ids"]:
            sh = solid1(Part.getShape(objs[iid]).copy())
            b = sh.optimalBoundingBox(True, False)    # tight box (R-B6-7): Shape.BoundBox runs loose on B-spline solids
            row = {"id": iid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(sh.Volume, 3),
                   "bbox": [round(v, 3) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)], "mass_kg": round(sh.Volume * rho * 1e-6, 4),
                   "com": [round(c, 4) for c in sh.CenterOfMass]}
            row.update((meta.get("instance_extra") or {}).get(iid, {}))
            insts.append(row)
            vol += sh.Volume
    finally:
        App.closeDocument(doc.Name)
    rec = {"module": meta["module"], "part": part, "make": "print", "material": MATERIAL, "moves": True, "rotates": meta["rotates"],
           "rotation_axis": meta["rotation_axis"], "frame": "z_F", "features": meta["features"], "mass_kg": round(vol * rho * 1e-6, 4),
           "mass_basis": f"volume x te_mass.density PETG {rho} g/cm3 (ASSUMED)", "volume_mm3": round(vol, 3),
           "bbox": [round(min(i["bbox"][k] for i in insts), 3) for k in range(3)] + [round(max(i["bbox"][k] for i in insts), 3) for k in range(3, 6)],
           "density_g_cm3": rho, "print_round": meta["print_round"], "step": f"output/topend/{part}.step", "record": meta.get("record", {}),
           "instances": insts}
    for k in ("teeth", "seat_on", "tooth_band_z", "note"):
        if k in meta:
            rec[k] = meta[k]
    out = path.with_suffix(".json")
    out.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"{SENTINEL} {part} {len(insts)} instances volume {vol:.3f} mass {rec['mass_kg']} kg -> {out}", flush=True)
    return rec


def teeth_entry(m, name, centre=(0.0, 0.0)):
    """TE-B7 shell for probe_topend.count_teeth: mid radius between tip and root, about the member axis, band 1.5 inside each face."""
    z0, z1 = m["band_z"]
    return {"name": name, "r": round((m["tip_r"] + m["root_r"]) / 2, 4), "axis": [[centre[0], centre[1], 0.0], [0.0, 0.0, 1.0]],
            "band": [z0 + 1.5, z1 - 1.5]}


def mesh_partners(ps, m):
    """Instance ids this member meshes with (sun with every planet of its stage, planet with the sun and its ring, ring with its planets)."""
    st = m["stage"]
    pl = [x["instance"] for x in ps["members"].values() if x["stage"] == st and x["role"] == "planet"]
    if m["role"] == "planet":
        return ["te_sun_shaft", "te_psru_housing"]   # 12.6.6a: both ring gears are cut in te_psru_housing (te_ring_in / te_ring_out retired)
    return pl


# ------------------------------------------------------------------ planets
def planet_build(stage, script):
    """te_planet_<stage>: one Body per planet, Body.Placement = translation to the planet centre; hub revolve, teeth (one Boolean fuse), bore pocket."""
    import FreeCAD as App
    import Part
    t_start = time.time()
    part = f"te_planet_{stage}"
    p = params()
    ps = geo(p)
    mems = sorted(members_of(ps, part), key=lambda m: m["instance"])
    f = g(p, "te_psru.root_fillet")
    pg = GP.pg()
    lbl = next(k for k, m in ps["members"].items() if part_of(m) == part)
    src = pg[lbl]
    off = g(p, "te_psru.step_to_zF")
    hub_r = src["coax_cyl_r"][1]                             # MEASURED (PG coaxial cylinder radii: bore, hub, tip)
    zb = [src["z"][0] + off, src["z"][1] + off]               # MEASURED body z (PG) in z_F
    band = mems[0]["band_z"]
    bore_d = g(p, f"te_psru.planet_bore_{stage}")
    if stage == "out":
        hub = [(0.0, zb[0]), (hub_r, zb[0]), (hub_r, band[0]), (0.0, band[0])]       # hub below the teeth
    else:
        hub = [(0.0, band[1]), (hub_r, band[1]), (hub_r, zb[1]), (0.0, zb[1])]       # hub above the teeth
    for m in mems:
        if abs(m["band_z"][0] - band[0]) > 1e-9 or abs(m["phase_deg"] - mems[0]["phase_deg"]) > 1e-9:
            raise RuntimeError("planets of one stage differ in band or phase")
    ml = local_member(mems[0])
    teeth, info = tooth_set(ml, f)
    print(f"C3 {part}: tooth set {teeth.Volume:.3f} mm3, {info}", flush=True)
    hub_s = rz_reference(poly_segs(hub), 0.0)
    ref_local = hub_s.fuse(teeth).removeSplitter()
    ref_local = solid1(ref_local).cut(B.cyl_z(bore_d / 2.0, zb[0] - OVERRUN, zb[1] + OVERRUN))
    d0, d1, ch = planet_fit(p, stage)
    ref_local = solid1(ref_local).cut(rz_tool(bore_fit_rz(d0 / 2.0, d1 / 2.0, zb[0], zb[1], ch)))
    ref_local = solid1(ref_local.removeSplitter())
    ids = [m["instance"] for m in mems]
    feats = {i: list(PLANET_FEATS) for i in ids}
    refs = {}
    for m in mems:
        r = ref_local.copy()
        r.Placement = App.Placement(V(m["centre_xy"][0], m["centre_xy"][1], 0), App.Rotation())
        refs[m["instance"]] = solid1(pd._baked(r))
    pb = pd.PartBuild(part, feats)
    pb.refs = refs
    return {"part": part, "p": p, "ps": ps, "mems": mems, "pb": pb, "feats": feats, "refs": refs, "teeth": teeth, "hub": hub, "zb": zb, "band": band,
            "bore_d": bore_d, "hub_r": hub_r, "info": info, "stage": stage, "script": script, "t0": t_start}


def planet_make(ctx):
    import FreeCAD as App
    part, p, ps, mems, pb, teeth, hub, zb, bore_d = (ctx[k] for k in ("part", "p", "ps", "mems", "pb", "teeth", "hub", "zb", "bore_d"))
    with B.dup_labels():
        for m in mems:
            b = pb.body(m["instance"], App.Placement(V(m["centre_xy"][0], m["centre_xy"][1], 0), App.Rotation()))
            sk = pb.sketch(b, "HubSketch", "XZ")
            rz_profile(pb, sk, poly_segs(hub))
            lab(pb.revolve(b, sk, "hub"), "hub")
            lab(pb.tool(b, teeth, "teeth", fuse=True), "teeth")      # Boolean reads the tool in Body coordinates (planet frame)
            sk = pb.sketch(b, "BoreSketch", "XY", pd.off(n=zb[1]))
            pb.circle(sk, 0.0, 0.0, bore_d, "bore")
            lab(pb.pocket(b, sk, zb[1] - zb[0] + OVERRUN, "bore"), "bore")
            planet_bore_fit(pb, b, ctx["stage"], p, zb)
            print(f"C3 {part}/{m['instance']}: Body volume {b.Shape.Volume:.3f} (ref {pb.refs[m['instance']].Volume:.3f})", flush=True)
        pb.save()
    st = ctx["stage"]
    insts = {}
    for m in mems:
        c = m["centre_xy"]
        insts[m["instance"]] = {"centre_xy": [round(c[0], 6), round(c[1], 6)], "theta_deg": m["theta_deg"], "phase_deg": m["phase_deg"],
                                "meshes_with": mesh_partners(ps, m), "teeth": [teeth_entry(m, "mid", c)], "pg_label": next(k for k, v in ps["members"].items() if v is m)}
    m0 = mems[0]
    rec = write_record(part, {
        "ids": [m["instance"] for m in mems], "module": f"build_parts/pd_{part}.py", "features": list(PLANET_FEATS), "rotates": True,
        "rotation_axis": "own axis (planet centre, +Z) carried about z_F by the carrier; swept about z_F (amendment 12.6.4 P4a)", "print_round": True,
        "teeth": [dict(teeth_entry(m0, "mid", m0["centre_xy"]), per_instance=True)], "tooth_band_z": m0["band_z"],
        "record": {"z": m0["z"], "hand": m0["hand"], "lead": m0["lead"], "phase_deg": m0["phase_deg"], "tip_r": m0["tip_r"], "root_r": m0["root_r"],
                   "band_z": m0["band_z"], "body_z": ctx["zb"], "hub_r": ctx["hub_r"], "bore_d": bore_d, "segments": m0["segments"],
                   "bore_fit": dict(zip(("on_pin_d", "d", "lead_in"), planet_fit(p, st)), z=ctx["zb"], note="running fit on the pin (12.6.5)"),
                   "loft": ctx["info"], "seam": "loft seam at the tooth-0 tip-land midpoint; chamfer cone seams at each end's tooth-0 centre; hub revolve seam theta 0 (planet frame)",
                   "print_orientation": "axis vertical, hub face on the bed" if st == "out" else "axis vertical, tooth face (z_F -56.20) on the bed"},
        "instance_extra": insts})
    print(f"C3 {part} done {time.time() - ctx['t0']:.1f} s", flush=True)
    return rec


# ------------------------------------------------------------------ rings
def ring_build(stage):
    """te_ring_<stage>: solid disc r 110 over the ring band (pad), minus the full-outline cutter (one Boolean cut), 3 radial blind D4 ring-pin
    holes with flat floors at r 106 (Topologist r2 NOTE 4: flat floor, web 4.0 to the root r 102), z at the band mid-plane."""
    t_start = time.time()
    part = f"te_ring_{stage}"
    p = params()
    ps = geo(p)
    m = members_of(ps, part)[0]
    f = g(p, "te_psru.root_fillet")
    cutter, info = helix_loft(m, f)
    print(f"C3 {part}: cutter {cutter.Volume:.3f} mm3, {info}", flush=True)
    bl = m["blank"]
    R = bl["disc_r"]
    z0, z1 = bl["z"]
    hp = bl["ring_pin_holes"]
    if [round(x, 6) for x in hp["theta_deg"]] != [round(x, 6) for x in g(p, "te_backcap.ring_pin_theta")]:
        raise RuntimeError("ring pin azimuths differ from te_backcap.ring_pin_theta")
    zpin = hp["z"]
    if min(abs(zpin - zz) for zz in g(p, "te_backcap.ring_pin_z")) > 1e-9:
        raise RuntimeError(f"ring pin z {zpin} not in te_backcap.ring_pin_z")
    r_floor = hp["r"][0]
    ref = B.cyl_z(R, z0, z1).cut(cutter)
    for t in hp["theta_deg"]:
        ref = solid1(ref).cut(B.cyl_radial(hp["d"], r_floor, R + OVERRUN, zpin, t))
    for t in hp["theta_deg"]:
        ref = solid1(ref).cut(roof_tool(hp["d"], r_floor, roof_end_r(hp, R, g(p, "te_psru.ring_roof_od_margin")), zpin, t))
    ref = solid1(ref.removeSplitter())
    feats = {part: list(RING_FEATS)}
    pb = pd.PartBuild(part, feats)
    pb.refs = {part: ref}
    return {"part": part, "p": p, "ps": ps, "m": m, "pb": pb, "feats": feats, "refs": pb.refs, "cutter": cutter, "info": info, "R": R, "z": [z0, z1],
            "hp": hp, "zpin": zpin, "r_floor": r_floor, "stage": stage, "t0": t_start}


def ring_make(ctx):
    part, p, ps, m, pb, cutter, R, (z0, z1), hp, zpin, r_floor = (ctx[k] for k in ("part", "p", "ps", "m", "pb", "cutter", "R", "z", "hp", "zpin", "r_floor"))
    with B.dup_labels():
        b = pb.body(part)
        sk = pb.sketch(b, "DiscSketch", "XY", pd.off(n=z0))
        pb.circle(sk, 0.0, 0.0, 2 * R, "disc")
        lab(pb.pad(b, sk, z1 - z0, "disc"), "disc")
        lab(pb.tool(b, cutter, "teeth"), "teeth")
        th0 = hp["theta_deg"][0]
        sk = pb.sketch(b, "RingPinHoleSketch", "YZ", radial_off(th0, R + OVERRUN))
        pb.circle(sk, 0.0, zpin, hp["d"], "ringpin")
        pb.doc.recompute()
        check_radial(sk, th0, R + OVERRUN)
        f = lab(pb.pocket(b, sk, R + OVERRUN - r_floor, "ring_pin_hole"), "ring pin hole")
        lab(pb.polar(b, f, len(hp["theta_deg"]), "ring_pin_hole_pattern"), "ring pin hole pattern")
        ring_roof(pb, b, hp, zpin, r_floor, R, g(p, "te_psru.ring_roof_od_margin"))
        print(f"C3 {part}: Body volume {b.Shape.Volume:.3f} (ref {pb.refs[part].Volume:.3f})", flush=True)
        pb.save()
    rec = write_record(part, {
        "ids": [part], "module": f"build_parts/pd_{part}.py", "features": ctx["feats"][part], "rotates": True,
        "rotation_axis": "z_F axis (pinned to te_backcap_cup, turns with the back cap)", "print_round": True,
        "teeth": [teeth_entry(m, "mid")], "tooth_band_z": m["band_z"],
        "record": {"z": m["z"], "hand": m["hand"], "lead": m["lead"], "space_phase_deg": m["phase_deg"], "tip_r": m["tip_r"], "root_r": m["root_r"],
                   "band_z": m["band_z"], "disc_r": R, "segments": m["segments"], "loft": ctx["info"],
                   **ring_record(hp, zpin, r_floor, R, g(p, "te_psru.ring_roof_od_margin")),
                   "seam": "cutter loft seam at the root-land midpoint beside space 0 (phase + 180 / z), twisting with the helix; disc seam theta 0",
                   "print_orientation": "flat, -z_F face on the bed (build Z = +z_F): ring-pin hole roofs bridge at the build top"},
        "instance_extra": {part: {"meshes_with": mesh_partners(ps, m), "teeth": [teeth_entry(m, "mid")]}}})
    print(f"C3 {part} done {time.time() - ctx['t0']:.1f} s", flush=True)
    return rec


# ------------------------------------------------------------------ 12.6.5 production features (LLM-PLM 5.2.1 Additive, 7.6 Pass 2)
# A part whose FCStd holds the 12.6.4 exploratory feature list takes its production features as Additive edits on that FCStd (5.2.1 step 3):
# the file is opened, the new features go on the Body tip, and the end check compares Body and reference inside the new tool's box only
# (clipped, as P4b / P4d: a full-gear xor peaks at 40 GB). A part with no FCStd, or STEP8_PD_REBUILD=1, builds from params with the same features.
CLIP_GROW = 1.0             # DECLARED 12.6.5: the clipped end check box is the feature tool's box grown 1.0
OUTSIDE_ABS = 1e-4          # DECLARED 12.6.5 B6 (R-B6-2): whole-solid volume change outside the clip boxes must be 0 at volume-integration resolution,
                            # |dV| <= 1e-4 mm3 absolute (measured: planets 2e-8, sun 3.4e-8, B6 ring with the roof inside the OD 2.0e-5; 1/100 of the
                            # 0.01 mm3 sweep gate). The B3 1e-4 relative tolerance (10.6 mm3 on a ring) is retired: the 5.75 mm3 was the roof at the OD.
REVISION = "12.6.5 B6"      # Body property C3Revision: the lane revision a Body's production features were made at
EDGE_RUN = 0.1              # DECLARED 12.6.5: lead-in and fit tools run 0.1 past the faces and bore walls they open


def lead_in_rz(r_h, z_f, s, ch):
    """(r, z) triangle a ch x 45 lead-in removes at the mouth of a bore of radius r_h opening at face z_f.
    s = +1: material below the face (mouth faces +Z); s = -1: material above it. The 45 deg line passes (r_h, z_f - s ch) and (r_h + ch, z_f)."""
    e = EDGE_RUN
    return [(r_h - e, z_f - s * (ch + e)), (r_h + ch + e, z_f + s * e), (r_h - e, z_f + s * e)]


def bore_fit_rz(r0, r1, z0, z1, ch):
    """(r, z) section a bore enlargement r0 -> r1 removes over z0..z1 with a ch x 45 lead-in at both mouths (planet bores)."""
    e = EDGE_RUN
    return [(r0 - e, z0 - e), (r1 + ch + e, z0 - e), (r1, z0 + ch), (r1, z1 - ch), (r1 + ch + e, z1 + e), (r0 - e, z1 + e)]


def journal_fit_rz(r0, r1, z0, z1, ch):
    """(r, z) section a journal reduction r0 -> r1 removes from the shoulder face z0 to the journal end z1, with a ch x 45 lead-in at z1 (sun journal)."""
    e = EDGE_RUN
    return [(r1, z0), (r0 + e, z0), (r0 + e, z1 + e), (r1 - ch - e, z1 + e), (r1, z1 - ch)]


def groove(pb, body, sk, label, refine=True):
    """PartDesign::Groove of an XZ sketch about its V_Axis (= the Body Z axis). Refine off on gear Bodies (a refine pass over 1500 to 3500 faces)."""
    f = body.newObject("PartDesign::Groove", label.replace(" ", "_"))
    f.Profile = sk
    f.ReferenceAxis = (sk, ["V_Axis"])
    f.Angle = 360.0
    f.Refine = refine
    return lab(pb._done(f), label)


def rz_groove(pb, body, pts, sk_label, label, refine=True):
    sk = pb.sketch(body, sk_label, "XZ")
    rz_profile(pb, sk, poly_segs(pts), "f")
    pb.doc.recompute()
    gp = sk.getGlobalPlacement()
    vx, vy = gp.Rotation.multVec(V(1, 0, 0)), gp.Rotation.multVec(V(0, 1, 0))
    if (vx - V(1, 0, 0)).Length > 1e-9 or (vy - V(0, 0, 1)).Length > 1e-9:
        raise RuntimeError(f"{sk.Label}: sketch x {vx}, y {vy}")
    return groove(pb, body, sk, label, refine)


def rz_tool(pts, x=0.0, y=0.0):
    """OCCT solid of revolution of an (r, z) polygon about a z-parallel axis through (x, y), global frame."""
    t = rz_reference(poly_segs(pts), 0.0)
    if x or y:
        t.translate(V(x, y, 0.0))
    return t


def record_meta(part, features, record_update):
    """write_record meta from the part's current record, with the production feature list and record entries."""
    rec = json.loads((pd.PART_DIR / f"{part}.json").read_text(encoding="utf-8"))
    measured = ("id", "valid", "solids", "volume_mm3", "bbox", "mass_kg", "com")
    meta = {k: rec[k] for k in ("module", "rotates", "rotation_axis", "print_round") if k in rec}
    meta.update({k: rec[k] for k in ("teeth", "seat_on", "tooth_band_z", "note") if k in rec})
    meta["ids"] = [i["id"] for i in rec["instances"]]
    meta["features"] = list(features)
    meta["record"] = dict(rec.get("record", {}), **record_update)
    meta["instance_extra"] = {i["id"]: {k: v for k, v in i.items() if k not in measured} for i in rec["instances"]}
    return meta


def additive(part, ids, feats_new, add, record_update, replace=None):
    """LLM-PLM 5.2.1 Additive on parts_cache/topend/<part>.FCStd (its preflight already matched the exploratory list in main()).
    add(pb, body, iid) puts the new features on the Body and returns their OCCT tools (global frame), one solid per separate feature region.
    End check per Body: valid, one solid, feature list; inside each tool's box grown CLIP_GROW (boxes disjoint), xor(Body, pre-edit Body - tool)
    <= 1e-5 of the clipped reference; outside the boxes the whole-solid volume change is 0 (OUTSIDE_ABS).
    replace = label of the Body's last feature to take off first (with its sketch or Boolean tool) and make again by add(): a revision of a
    production feature (B6); the reference is then the Body before that feature.
    The Body build record (ParamsSlice: stored slice plus the keys read now; RefVolume, RefCog, RefMin) is rewritten, the file saved in place."""
    import FreeCAD as App
    import Part
    t0 = time.time()
    pb = pd.PartBuild(part, {i: feats_new for i in ids})
    doc = App.openDocument(str(pb.path))
    pb.doc = doc
    bodies = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body"}
    pre, tools = {}, {}
    with B.dup_labels():
        for iid in ids:
            b = bodies[iid]
            pb.bodies[iid] = b
            if replace:
                drop_last(doc, b, replace)
            pre[iid] = pd._baked(b.Shape)
            tools[iid] = add(pb, b, iid)
            print(f"C3 {part}/{iid}: additive features on the tip ({time.time() - t0:.1f} s)", flush=True)
    doc.recompute()
    out = []
    for iid in ids:
        b = bodies[iid]
        feats = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
        if [x.rstrip("0123456789") for x in feats] != [x.rstrip("0123456789") for x in feats_new]:
            raise RuntimeError(f"{iid}: feature list {feats} differs from {feats_new}")
        sh = pd._baked(b.Shape)
        if sh.isNull() or not sh.isValid() or len(sh.Solids) != 1:
            raise RuntimeError(f"{iid}: valid {sh.isValid() if not sh.isNull() else None}, solids {len(sh.Solids)}")
        xor, mine_in, pre_in, ref_in, boxes = 0.0, 0.0, 0.0, 0.0, []
        for t in tools[iid]:
            bb = App.BoundBox(t.BoundBox)
            bb.enlarge(CLIP_GROW)
            if any(bb.intersect(o) for o in boxes):
                raise RuntimeError(f"{iid}: clip boxes overlap")
            boxes.append(bb)
            box = Part.makeBox(bb.XLength, bb.YLength, bb.ZLength, V(bb.XMin, bb.YMin, bb.ZMin))
            mine_c, pre_c = sh.common(box), pre[iid].common(box)
            ref_c = pre_c.cut(t)
            xor += mine_c.cut(ref_c).Volume + ref_c.cut(mine_c).Volume
            mine_in, pre_in, ref_in = mine_in + mine_c.Volume, pre_in + pre_c.Volume, ref_in + ref_c.Volume
        outside = (sh.Volume - mine_in) - (pre[iid].Volume - pre_in)
        removed = pre[iid].Volume - sh.Volume
        if xor > 1e-5 * ref_in or abs(outside) > OUTSIDE_ABS or removed <= 0.0:
            raise RuntimeError(f"{iid}: clipped check xor {xor:.4g} mm3 (ref {ref_in:.4g}), outside {outside:.4g} mm3, removed {removed:.4g} mm3")
        stored = json.loads(b.ParamsSlice) if "ParamsSlice" in b.PropertiesList else {}
        stored.update(pd.params_slice())
        sl = json.dumps(dict(sorted(stored.items())), sort_keys=True)
        obb = sh.optimalBoundingBox(True, False)
        for name, typ, val in (("ParamsSlice", "App::PropertyString", sl), ("ParamsSha256", "App::PropertyString", hashlib.sha256(sl.encode()).hexdigest()),
                               ("RefVolume", "App::PropertyFloat", sh.Volume), ("RefCog", "App::PropertyVector", sh.CenterOfMass),
                               ("RefMin", "App::PropertyVector", V(obb.XMin, obb.YMin, obb.ZMin)), ("C3Revision", "App::PropertyString", REVISION)):
            if name not in b.PropertiesList:
                b.addProperty(typ, name, "Build")
            setattr(b, name, val)
        out.append((iid, sh.Volume, removed, xor))
        print(f"C3 {part}/{iid}: removed {removed:.3f} mm3, clipped xor {xor:.3g} mm3, outside {outside:.3g} mm3", flush=True)
    doc.save()
    App.closeDocument(doc.Name)
    pb.doc = None
    pb._reload_check()
    print(f"{pd.SENTINEL} {part} additive {len(out)} bodies " + " ".join(f"{i}:{v:.3f}" for i, v, _, _ in out) + f" {time.time() - t0:.1f} s", flush=True)
    return write_record(part, record_meta(part, feats_new, record_update))


def drop_last(doc, b, label):
    """Take the Body's last feature (Label `label`, the Tip) off with its Profile sketch and Boolean tool objects; Tip goes back to its BaseFeature."""
    feats = [o for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
    f = feats[-1]
    if f.Label.rstrip("0123456789") != label or b.Tip != f:
        raise RuntimeError(f"{b.Label}: last feature {f.Label} (Tip {b.Tip.Label if b.Tip else None}) is not {label}")
    extra = []
    prof = getattr(f, "Profile", None)
    if prof:
        extra.append(prof[0] if isinstance(prof, tuple) else prof)
    if f.TypeId == "PartDesign::Boolean":
        extra += list(f.Group)
    base = f.BaseFeature
    b.Tip = base
    b.removeObject(f)
    names = [f.Name] + [o.Name for o in extra]
    for n in names:
        if doc.getObject(n) is not None:
            if doc.getObject(n) in b.Group:
                b.removeObject(doc.getObject(n))
            doc.removeObject(n)
    doc.recompute()
    print(f"C3 {b.Label}: dropped {names}, Tip {b.Tip.Label}", flush=True)


def revision_of(part, ids):
    """{id: C3Revision} of the Bodies in the part FCStd (opened and closed)."""
    import FreeCAD as App
    doc = App.openDocument(str(pd.PART_DIR / f"{part}.FCStd"))
    try:
        bodies = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body"}
        return {i: getattr(bodies[i], "C3Revision", "") for i in ids}
    finally:
        App.closeDocument(doc.Name)


def production_state(part, ids, feats_old, feats_new, check):
    """'new' (no FCStd or STEP8_PD_REBUILD=1), 'production' (the FCStd already holds feats_new) or 'exploratory' (it holds feats_old: Additive).
    check(want) runs common.preflight_check for every id (called from main(), F-14); anything else stops with the preflight report."""
    if not (pd.PART_DIR / f"{part}.FCStd").is_file() or pd.REBUILD:
        return "new"
    err = None
    for want, state in ((feats_new, "production"), (feats_old, "exploratory")):
        try:
            check(want)
            return state
        except common.PreflightDivergence as e:
            err = e
    raise err


# ---- planets: bore running fit on the pin, lead-in at both mouths
PLANET_FEATS_OLD = ["hub", "teeth", "bore"]
PLANET_FEATS = PLANET_FEATS_OLD + ["bore fit"]


def planet_fit(p, stage):
    """(bore_d, fit_d, lead-in) of te_planet_<stage>: bore on the pin (te_psru.planet_bore_<stage>) plus te_psru.planet_bore_clear (diametral)."""
    d0 = g(p, f"te_psru.planet_bore_{stage}")
    return d0, d0 + g(p, "te_psru.planet_bore_clear"), g(p, "te_psru.bore_lead_in")


def planet_body_z(stage):
    """Planet body z_F (PG body z + step_to_zF), as planet_build reads it."""
    p = params()
    ps = geo(p)
    lbl = next(k for k, m in ps["members"].items() if part_of(m) == f"te_planet_{stage}")
    src = GP.pg()[lbl]
    off = g(p, "te_psru.step_to_zF")
    return p, ps, [src["z"][0] + off, src["z"][1] + off]


def planet_ids(stage):
    p = params()
    return [m["instance"] for m in sorted(members_of(geo(p), f"te_planet_{stage}"), key=lambda m: m["instance"])]


def planet_bore_fit(pb, b, stage, p, zb):
    d0, d1, ch = planet_fit(p, stage)
    return rz_groove(pb, b, bore_fit_rz(d0 / 2.0, d1 / 2.0, zb[0], zb[1], ch), "BoreFitSketch", "bore fit", refine=False)


def planet_additive(stage):
    part = f"te_planet_{stage}"
    p, ps, zb = planet_body_z(stage)
    mems = {m["instance"]: m for m in members_of(ps, part)}
    d0, d1, ch = planet_fit(p, stage)

    def add(pb, b, iid):
        planet_bore_fit(pb, b, stage, p, zb)
        c = mems[iid]["centre_xy"]
        return [rz_tool(bore_fit_rz(d0 / 2.0, d1 / 2.0, zb[0], zb[1], ch), c[0], c[1])]
    return additive(part, sorted(mems), PLANET_FEATS, add,
                    {"bore_fit": {"d": d1, "on_pin_d": d0, "clear": d1 - d0, "lead_in": ch, "z": zb, "note": "running fit on the pin (12.6.5)"}})


# ---- rings: flat print roof on the radial ring-pin holes (lane C1 form, Designer D-2)
RING_FEATS_OLD = ["disc", "teeth", "ring pin hole", "ring pin hole pattern"]
RING_FEATS = RING_FEATS_OLD + ["ring pin hole roof"]


def roof_rect(d, zpin):
    """Radial-sketch rectangle (x tangential, y = z_F) a hole's flat roof adds: x +-d/2, from the axis up to y = zpin + d/2 (the build top when the
    ring prints with its -z_F face on the bed, build Z = +z_F). With the round hole it makes a D: round on the -z_F half, vertical sides, flat roof."""
    r = d / 2.0
    return [(-r, zpin), (r, zpin), (r, zpin + r), (-r, zpin + r)]


def roof_tool(d, r0, r1, zpin, theta):
    """OCCT solid of roof_rect run radially r0..r1 at azimuth theta (global)."""
    import Part
    r = d / 2.0
    box = Part.makeBox(r1 - r0, d, r, V(r0, -r, zpin))
    box.rotate(V(), V(0, 0, 1), theta)
    return box


def plain_tool(pb, body, shape, label):
    """PartDesign::Boolean cut with an OCCT tool, Refine off (gear Bodies). A sketch Pocket plus PolarPattern on te_ring_out ran 346 s at 39 GB
    (12.6.5 B3, stopped); the OCCT cut of the same three boxes runs 3.7 s (diag_ring.py)."""
    t = pb._doc().addObject("Part::Feature", label.replace(" ", "_") + "Tool")
    t.Shape = shape
    f = body.newObject("PartDesign::Boolean", label.replace(" ", "_"))
    f.Type = "Cut"
    f.Group = [t]
    if "Refine" in f.PropertiesList:
        f.Refine = False
    return lab(pb._done(f), label)


def roof_end_r(hp, R, margin):
    """Outer end of the roof box: its corners (r_end, +-d/2) lie at R - margin from the axis, so no roof face reaches the OD (R-B6-2)."""
    return math.sqrt((R - margin) ** 2 - (hp["d"] / 2.0) ** 2)


def ring_roof_tools(hp, zpin, r_floor, R, margin):
    return [roof_tool(hp["d"], r_floor, roof_end_r(hp, R, margin), zpin, t) for t in hp["theta_deg"]]


def ring_roof(pb, b, hp, zpin, r_floor, R, margin):
    import Part
    return plain_tool(pb, b, Part.makeCompound(ring_roof_tools(hp, zpin, r_floor, R, margin)), "ring pin hole roof")


def ring_record(hp, zpin, r_floor, R, margin):
    return {"ring_pin_holes": {"d": hp["d"], "theta_deg": hp["theta_deg"], "z": zpin, "r": [r_floor, R], "floor": "flat (web 4.0 to the root r 102)",
                               "roof": "flat, tangent to the D4 circle on the +z_F side (build top), 4.0 bridge (12.6.5, lane C1 form)",
                               "roof_r": [r_floor, round(roof_end_r(hp, R, margin), 6)], "roof_od_margin": margin,
                               "roof_note": "roof corners end R - margin from the axis: no roof face reaches the OD (R-B6-2); the outer end of each hole is round"},
            "print_orientation": "flat, -z_F face on the bed (build Z = +z_F): ring-pin hole roofs bridge at the build top"}


def ring_additive(stage, replace=None):
    """B3: add the roof to the 12.6.4 ring (replace None). B6: take the B3 roof off and make it again inside the OD (replace "ring pin hole roof")."""
    part = f"te_ring_{stage}"
    p = params()
    m = members_of(geo(p), part)[0]
    bl = m["blank"]
    R, hp = bl["disc_r"], bl["ring_pin_holes"]
    zpin, r_floor = hp["z"], hp["r"][0]
    margin = g(p, "te_psru.ring_roof_od_margin")

    def add(pb, b, iid):
        ring_roof(pb, b, hp, zpin, r_floor, R, margin)
        return ring_roof_tools(hp, zpin, r_floor, R, margin)
    return additive(part, [part], RING_FEATS, add, ring_record(hp, zpin, r_floor, R, margin), replace=replace)


def new_doc(ctx):
    import FreeCAD as App
    ctx["pb"].doc = App.newDocument(ctx["pb"].part)
    return ctx["pb"].doc


def main():
    part, ids = "te_planet_out", planet_ids("out")
    path = pd.PART_DIR / f"{part}.FCStd"

    def check(want):
        for iid in ids:
            common.preflight_check(path, expected_features=want, body=iid, params_lookup=pd.params_now)
    state = production_state(part, ids, PLANET_FEATS_OLD, PLANET_FEATS, check)
    print(f"C3 {part}: FCStd state {state}", flush=True)
    if state == "production":
        print(f"{pd.SENTINEL} {part} production features present, nothing to do", flush=True)
        return
    if state == "exploratory":
        planet_additive("out")
        return
    ctx = planet_build("out", __file__ if "__file__" in globals() else "pd_te_planet_out.py")
    new_doc(ctx)
    planet_make(ctx)


if __name__ in ("pd_te_planet_out", "__main__"):
    pd.run(main)
