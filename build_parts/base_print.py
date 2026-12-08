"""Step 8.5 printed CF-PC base parts (work order 1.2 rows 3 to 5, 6.2 row 5; merge M-2): node wedges (acute 60 deg, obtuse 120 deg) where A and B
meet C, and the foot gusset (one design, printed six times, l and r by flipping at fitting).
Node wedge: hollow triangular prism 60 tall flush with the member top and bottom, legs base.node_bracket_leg on both member side faces,
leg walls 8 (bolt bearing, section 3 rating), hypotenuse wall 5, mid-height web 5, open top and bottom for the driver; 4 x M6 clearance per leg
(foot.m6_hole) in the side slot lines (z 15, 45 above the member bottom) at 30 and 80 from the corner, into roll-in T-nuts (hardware.tnut_*).
Foot gusset: vertical plate 8 on the column side face (2 x M8 through the tube, spacer-sleeved, base.foot_gusset_sleeve), foot flange 10 on the
foot plate overhang (2 x M8, nuts under the plate), two ribs 5 (base.foot_gusset_wall) in the mid-t section; envelope base.foot_gusset_s / _t,
height base.foot_gusset_height. Replaces the retired Step 6 bracket.py (work order 1.5)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step8lib as L  # noqa: E402

COLS = {"a": 150.0, "b": 30.0, "c": 270.0}
LEG_WALL, HYP_WALL, WEB = 8.0, 5.0, 5.0
GV, GH = 8.0, 10.0               # gusset vertical plate and foot flange thickness
GUSSET_HOLES_V = ((290.0, 30.0), (290.0, 70.0))          # (s, z above the foot plate top)
GUSSET_HOLES_H = ((300.0, 35.0), (375.0, 30.0))          # (s, w from the column side face)
GUSSET_RIBS = (325.0, 355.0)                              # rib start s, thickness base.foot_gusset_wall


def _unit(a):
    r = math.radians(a)
    return (math.cos(r), math.sin(r))


def _isect(p1, d1, p2, d2):
    det = d1[0] * (-d2[1]) - d1[1] * (-d2[0])
    rx, ry = p2[0] - p1[0], p2[1] - p1[1]
    t = (rx * (-d2[1]) - ry * (-d2[0])) / det
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])


def _offset_line(a, b, inside, d):
    """Line a-b moved d toward the point `inside`: returns (point, direction)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n, dx / n
    if (inside[0] - a[0]) * nx + (inside[1] - a[1]) * ny < 0:
        nx, ny = -nx, -ny
    return (a[0] + nx * d, a[1] + ny * d), (dx, dy), (nx, ny)


KEY_ROOM, CB_D = 31.0, 11.0        # driver room along the bolt axis in the void: M6 ISO 4762 head 6 + 5 mm L-key short arm 25 (ASSUMED, ISO 2936 class);
                                   # where the void is shorter and the far wall is the hypotenuse: D 11 counterbore from the outside face (head and driver enter there)
BED_CHAMFER = 0.5
HOLE_S = {"acute": (35.0, 85.0), "obtuse": (30.0, 80.0)}   # hole s from the corner; acute s 30 moved to 35 (far wall = the other leg, room >= 31); pitch 50 kept
ROOM_LOG = []                      # (wedge, leg, s, z, room, treatment) per hole, written to the part record


def _exit(pt, nrm, tri):
    """Distance along nrm from pt (on a leg face) to the far side of the triangle, and the index of the edge hit (0 leg C, 1 hypotenuse, 2 leg A)."""
    best, edge = 1e9, None
    for i in range(3):
        a, b = tri[i], tri[(i + 1) % 3]
        d = (b[0] - a[0], b[1] - a[1])
        det = nrm[0] * (-d[1]) - nrm[1] * (-d[0])
        if abs(det) < 1e-12:
            continue
        rx, ry = a[0] - pt[0], a[1] - pt[1]
        tt = (rx * (-d[1]) - ry * (-d[0])) / det
        uu = (nrm[0] * ry - nrm[1] * rx) / det
        if tt > 0.1 and -1e-9 <= uu <= 1 + 1e-9 and tt < best:
            best, edge = tt, i
    return best, edge


def wedge(P, dC, dA, leg, z0, z1, m6, slot_z, kind="acute", tag=""):
    """Hollow wedge: corner P, leg directions dC (along C) and dA (along A or B). Returns (solid, holes)."""
    Q1 = (P[0] + leg * dC[0], P[1] + leg * dC[1])
    Q2 = (P[0] + leg * dA[0], P[1] + leg * dA[1])
    cen = ((P[0] + Q1[0] + Q2[0]) / 3.0, (P[1] + Q1[1] + Q2[1]) / 3.0)
    l1 = _offset_line(P, Q1, cen, LEG_WALL)
    l2 = _offset_line(P, Q2, cen, LEG_WALL)
    l3 = _offset_line(Q1, Q2, cen, HYP_WALL)
    inner = [_isect(l1[0], l1[1], l2[0], l2[1]), _isect(l1[0], l1[1], l3[0], l3[1]), _isect(l2[0], l2[1], l3[0], l3[1])]
    outer = L.prism([P, Q1, Q2], z0, z1)
    bed = [e for e in outer.Edges if abs(e.BoundBox.ZMax - z0) < 1e-6 and abs(e.BoundBox.ZMin - z0) < 1e-6]
    outer = outer.makeChamfer(BED_CHAMFER, bed)          # bed face (member bottom, z0) outer edges: first-layer flare
    zm = (z0 + z1) / 2.0
    void_lo = L.prism(inner, z0 - 1.0, zm - WEB / 2.0)
    void_hi = L.prism(inner, zm + WEB / 2.0, z1 + 1.0)
    tools, holes = [void_lo, void_hi], []
    for lname, line, d in (("C", l1, dC), ("A/B", l2, dA)):
        nrm = line[2]
        for s in HOLE_S[kind]:
            for zz in slot_z:
                x, y = P[0] + s * d[0], P[1] + s * d[1]
                c0 = L.V(x - nrm[0] * 1.0, y - nrm[1] * 1.0, zz)
                d_exit, edge = _exit((x, y), nrm, [P, Q1, Q2])
                tri = [P, Q1, Q2]
                ea, eb = tri[edge], tri[(edge + 1) % 3]
                ex, ey = eb[0] - ea[0], eb[1] - ea[1]
                sin_far = abs(nrm[0] * ey - nrm[1] * ex) / math.hypot(ex, ey)   # the ray meets the far wall at an angle: its wall
                far = (HYP_WALL if edge == 1 else LEG_WALL) / sin_far          # length along the ray is thickness / sin (Designer gate FIX 4)
                room = d_exit - LEG_WALL - far
                if room >= KEY_ROOM:
                    tools.append(L.cyl(c0, L.V(nrm[0], nrm[1], 0), m6 / 2.0, LEG_WALL + 2.0))
                    how = "head and L-key in the void"
                elif edge == 1:
                    tools.append(L.cyl(c0, L.V(nrm[0], nrm[1], 0), m6 / 2.0, LEG_WALL + 2.0))
                    cb0 = L.V(x + nrm[0] * LEG_WALL, y + nrm[1] * LEG_WALL, zz)
                    tools.append(L.cyl(cb0, L.V(nrm[0], nrm[1], 0), CB_D / 2.0, d_exit - LEG_WALL + 2.0))
                    how = "D%.0f counterbore from the outside of the hypotenuse" % CB_D
                else:
                    raise RuntimeError("wedge %s hole s %.1f: room %.1f < %.0f and the far wall is a leg (blocked by its member)" % (tag, s, room, KEY_ROOM))
                ROOM_LOG.append({"wedge": tag, "leg": lname, "s": s, "z": round(zz, 2), "room": round(room, 2), "far_wall": "hypotenuse" if edge == 1 else "leg",
                                 "treatment": how, "xy": [round(x, 2), round(y, 2)], "room_status": "DERIVED"})
                holes.append({"d": m6, "c": [x + nrm[0] * LEG_WALL / 2.0, y + nrm[1] * LEG_WALL / 2.0, zz], "axis": [nrm[0], nrm[1], 0.0]})
    return L.one_solid(L.cut(outer, tools)), holes


def build_wedges(p):
    g = lambda k: L.G(p, k)
    D = g("jig.datum_a_above_floor")
    h = g("profile.height")
    w2 = g("profile.width") / 2.0
    leg = g("base.node_bracket_leg")
    m6 = g("foot.m6_hole")
    z0, z1 = D - h, D
    slot_z = (z0 + 15.0, z0 + 45.0)
    acute, obtuse = [], []
    for x, theta, sx in (("a", 150.0, -1.0), ("b", 30.0, 1.0)):
        u = _unit(theta)
        # A (B) side faces t = +-30 meet C's face x = sx * 30 at s = 30 / tan 60 (outer, obtuse corner) and 30 / tan 30 (inner, acute corner)
        s_ob, s_ac = w2 / math.tan(math.radians(60.0)), w2 / math.tan(math.radians(30.0))
        tA = (-u[1], u[0])
        t_ac = -w2 if sx < 0 else w2              # acute corner on the +y side of the A (B) axis
        P_ac = (u[0] * s_ac + tA[0] * t_ac, u[1] * s_ac + tA[1] * t_ac)
        P_ob = (u[0] * s_ob - tA[0] * t_ac, u[1] * s_ob - tA[1] * t_ac)
        assert abs(P_ac[0] - sx * w2) < 1e-6 and abs(P_ob[0] - sx * w2) < 1e-6, (P_ac, P_ob)
        sa, ha = wedge(P_ac, (0.0, 1.0), u, leg, z0, z1, m6, slot_z, "acute", f"node_wedge_acute_{x}")
        so, ho = wedge(P_ob, (0.0, -1.0), u, leg, z0, z1, m6, slot_z, "obtuse", f"node_wedge_obtuse_{x}")
        acute.append((f"node_wedge_acute_{x}", sa, ha))
        obtuse.append((f"node_wedge_obtuse_{x}", so, ho))
    return {"node_wedge_acute": acute, "node_wedge_obtuse": obtuse}


def gusset_local(p):
    """One gusset in local (s, w, z): s radial, w = |t| - 30 away from the column side face, z above the foot plate top."""
    g = lambda k: L.G(p, k)
    s0, s1 = g("base.foot_gusset_s")
    t0, t1 = g("base.foot_gusset_t")
    H = g("base.foot_gusset_height")
    W = t1 - t0
    rib = g("base.foot_gusset_wall")
    d8 = g("base.foot_gusset_sleeve")[1]
    col_out = g("frame_upper.radius") + 30.0              # column outboard face s 320
    # local axes: x = s, y = w, z = z
    vpl = L.prism([(s0, 0.0), (s1, 0.0), (s1, GH), (col_out, H), (s0, H)], 0.0, GV)        # (s, z) polygon extruded along w
    import FreeCAD as App
    vpl.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 0, 0), 90))   # local y -> z, z -> -y
    vpl.translate(L.V(0, GV, 0))
    vpl = vpl.copy()
    flange = L.box(s0, s1, 0.0, W, 0.0, GH)
    ztop = lambda s: H - (s - col_out) * (H - GH) / (s1 - col_out)
    ribs = []
    for rs in GUSSET_RIBS:
        zt = ztop(rs + rib) - 2.0
        r = L.prism([(0.0, GH), (W, GH), (0.0, zt)], rs, rs + rib)                               # (w, z) polygon extruded along s
        r.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 1, 1), 120))  # x->y, y->z, z->x
        ribs.append(r.copy())
    body = L.fuse([vpl, flange] + ribs)
    tools, holes = [], []
    for s, z in GUSSET_HOLES_V:
        tools.append(L.cyl(L.V(s, -1.0, z), L.V(0, 1, 0), d8 / 2.0, GV + 2.0))
        holes.append(("t", s, GV / 2.0, z))
    for s, w in GUSSET_HOLES_H:
        tools.append(L.cyl(L.V(s, w, -1.0), L.V(0, 0, 1), d8 / 2.0, GH + 2.0))
        holes.append(("z", s, w, GH / 2.0))
    ch = g("base.foot_gusset_inner_chamfer")              # 6 x 45 along the inner corner (w 0, z 0): clears the a4 foot weld bead (leg 5.66), O5 / R4
    tri = L.prism([(-1.0, -1.0), (ch + 1.0, -1.0), (-1.0, ch + 1.0)], s0 - 1.0, s1 + 1.0)
    tri.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 1, 1), 120))   # x->y (w), y->z, z->x (s)
    tools.append(tri.copy())
    return L.one_solid(L.cut(body, tools)), holes, (s0, s1, t0, t1, H, d8)


def build_gussets(p):
    import FreeCAD as App
    g = lambda k: L.G(p, k)
    z_plate = L.quinn("start")["foot_plate_c"]["bbox"][5]      # foot plate top z_S 91.05 (Quinn, MEASURED; plate 10, frame_upper.foot)
    loc, lh, env = gusset_local(p)
    t0 = env[2]
    out = []
    for x in "abc":
        th = COLS[x]
        u = _unit(th)
        t = (-u[1], u[0])
        for side, sg in (("l", -1.0), ("r", 1.0)):
            # local (s, w, z) -> world: s u + sg (t0 + w) t, z + z_plate
            ax_w = (sg * t[0], sg * t[1])
            X = App.Vector(u[0], u[1], 0)
            Y = App.Vector(ax_w[0], ax_w[1], 0)
            Z = App.Vector(0, 0, 1)
            if X.cross(Y).z < 0:                       # mirror image: keep the solid valid by building the mirrored local shape
                shp = loc.mirror(App.Vector(0, 0, 0), App.Vector(0, 1, 0))
                Y2 = Y.negative()
            else:
                shp = loc.copy()
                Y2 = Y
            org = App.Vector(sg * t0 * t[0], sg * t0 * t[1], z_plate)
            m = App.Matrix(X.x, Y2.x, Z.x, org.x, X.y, Y2.y, Z.y, org.y, X.z, Y2.z, Z.z, org.z, 0, 0, 0, 1)
            s2 = shp.copy()
            s2.transformShape(m)
            holes = []
            for kind, s, w, z in lh:
                c = [s * u[0] + sg * (t0 + w) * t[0], s * u[1] + sg * (t0 + w) * t[1], z + z_plate]
                ax = [t[0], t[1], 0.0] if kind == "t" else [0.0, 0.0, 1.0]
                holes.append({"d": env[5], "c": c, "axis": ax})
            out.append((f"foot_gusset_{side}_{x}", L.one_solid(s2), holes, th, sg))
    return out


def print_rot_gusset(theta, sg):
    """Web face on the bed: rotate about z by -theta (s -> x), then about x by +sg 90 (the web face, w 0, to the bed; O6)."""
    return [([0, 0, 1], -theta), ([1, 0, 0], sg * 90.0)]


PRINT_PLACEMENT = {"node_wedge_acute": [], "node_wedge_obtuse": [],     # side face on the bed: the 60 height is already printer Z
                   "foot_gusset": "per instance: print_rot_gusset(theta, side sign); recorded in parts_cache/step8/foot_gusset.json"}


def export(p=None):
    p = p or L.params()
    w = build_wedges(p)
    for pid, inst in w.items():
        L.export_part(pid, [(i, s) for i, s, _ in inst], {
            "module": "build_parts/base_print.py", "make": "printed CF-PC", "material": "printed", "print_placement": {i: [] for i, _, _ in inst},
            "holes_design": {i: h for i, _, h in inst},
            "driver_room": [r for r in ROOM_LOG if r["wedge"].startswith(pid)],
            "features": ["hollow wedge, leg walls %.0f, hypotenuse %.0f, mid web %.0f, open top and bottom" % (LEG_WALL, HYP_WALL, WEB),
                         "4 x M6 clearance 6.6 (ISO 273 medium) per leg at s %s from the corner, slot lines z 15 and 45" % (HOLE_S[pid.split("_")[-1]],),
                         "driver room >= %.0f in the void, else D%.0f counterbore from the outside of the hypotenuse" % (KEY_ROOM, CB_D),
                         "0.5 x 45 chamfer on the bed-face outer edges (first-layer flare)", "60 tall flush with the member top and bottom"]})
    gs = build_gussets(p)
    L.export_part("foot_gusset", [(i, s) for i, s, _, _, _ in gs], {
        "module": "build_parts/base_print.py", "make": "printed CF-PC", "material": "printed",
        "print_placement": {i: print_rot_gusset(th, sg) for i, _, _, th, sg in gs}, "holes_design": {i: h for i, _, h, _, _ in gs},
        "features": ["vertical plate %.0f on the column side face, 2 x M8 through the tube (spacer-sleeved)" % GV,
                     "foot flange %.0f, 2 x M8 through the foot plate overhang, nuts under the plate" % GH, "two ribs at the mid-t section"]})


if __name__ in ("__main__", "base_print"):
    export()
