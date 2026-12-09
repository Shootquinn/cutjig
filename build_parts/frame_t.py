"""Step 8.6.3 T frame (Design Note 63 (c), (e), (f); rulings 11, 12, 17, 18): whole 30-6060 crossbar 952 and stem 644 on the plywood, three identical printed
foot saddles (one per column) and two stock 8020 inside-corner brackets at the T joint (bought, Design Note 63 (i)). Jig frame z_S (floor 0); the bars lie on 2 mm strips on the
3/4 in plywood, top at datum A (81.05). Replaces star.py (star members), base_print.py (node wedges, foot gussets) and the steel foot plates.
Run through step8_build.py (STEP8_PARTS=frame_t)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import common  # noqa: E402
import step8lib as L  # noqa: E402

COL_DEG = {"a": 150.0, "b": 30.0, "c": 270.0}
SLOT_HALF = 15.0
WINDOW_CLEAR = 0.3          # saddle window clearance per side on the 60 column (60.6 square)
WING_W = 60.0               # saddle plate wing width along the bar (Step 8.6.4)
STOCK_BRK = (57.35, 6.0, 57.0)      # stock 30-series inside-corner bracket 8020-14089 class: leg, plate, width (ASSUMED SKU; 57.35 x 57.35 x 57.0, plate 6.0: bracket_sku in params)


def _apply(sh, m):
    s = sh.copy()
    s.transformShape(m, True)
    return s


def placed_profile(p, length, origin, u, t):
    """30-6060 extrusion: local X -> t, local Y -> world Z, local Z -> u (member lying)."""
    import FreeCAD as App
    sh = common.build_profile(length, p)
    X, Y, Z = App.Vector(t[0], t[1], 0), App.Vector(0, 0, 1), App.Vector(u[0], u[1], 0)
    m = App.Matrix(X.x, Y.x, Z.x, origin.x, X.y, Y.y, Z.y, origin.y, X.z, Y.z, Z.z, origin.z, 0, 0, 0, 1)
    return _apply(sh, m)


def build_bars(p):
    g = lambda k: L.G(p, k)
    D, h = g("jig.datum_a_above_floor"), g("profile.height")
    zc = D - h / 2.0
    xl, yc = g("base.t_crossbar")
    sl, y_end = g("base.t_stem")
    cross = L.one_solid(placed_profile(p, xl, L.V(-xl / 2.0, yc, zc), (1.0, 0.0), (0.0, 1.0)))
    stem = L.one_solid(placed_profile(p, sl, L.V(0.0, y_end, zc), (0.0, 1.0), (-1.0, 0.0)))
    return cross, stem


def column_xy(p, x):
    th, R = math.radians(COL_DEG[x]), L.G(p, "frame_upper.radius")
    return R * math.cos(th), R * math.sin(th)


def saddle_points(p, x):
    """Plan points of the 12 top M6: rows |u| along the bar through the column centre, both slot lines (suite saddle_points)."""
    cx, cy = column_xy(p, x)
    m, n = ((1.0, 0.0), (0.0, 1.0)) if x in "ab" else ((0.0, 1.0), (1.0, 0.0))
    return [(cx + sg * u * m[0] + v * n[0], cy + sg * u * m[1] + v * n[1]) for u in L.G(p, "base.t_foot_bolt_rows") for sg in (-1, 1) for v in (-SLOT_HALF, SLOT_HALF)]


def _xz_prism(pts, y0, y1):
    """Polygon in the (x, z) plane extruded along y from y0 to y1."""
    import Part
    v = [L.V(a, y0, b) for a, b in pts]
    return Part.Face(Part.makePolygon(v + [v[0]])).extrude(L.V(0, y1 - y0, 0))


def build_saddle(p, x):
    """Ribbed saddle (Step 8.6.4): 14 plate, socket of 12 walls (84.6 outside) with four face ribs, and two bar ribs on the plate from the socket to the first
    bolt rows; printed on its across-bar side so every wall and rib bends in the layer plane (base.t_foot_saddle: plate L, W, t, socket height, wall, face rib t,
    face rib depth, bar rib t, bar rib height)."""
    g = lambda k: L.G(p, k)
    D = g("jig.datum_a_above_floor")
    pl, pw, pt, hh, wall, frt, frd, brt, brh = g("base.t_foot_saddle")
    cx, cy = column_xy(p, x)
    w = g("profile.width") + 2 * WINDOW_CLEAR
    ro = w + 2 * wall
    z0 = D + pt
    # bar frame (u along the bar, centred on the column): plate and bar ribs; rotated 90 for column c (stem along y)
    plate = L.fuse([L.box(cx - pl / 2, cx + pl / 2, cy - WING_W / 2, cy + WING_W / 2, D, D + pt),      # bolt wings along the bar, 60 wide (bolt lines at +-15, washer 18)
                    L.box(cx - pw / 2, cx + pw / 2, cy - pw / 2, cy + pw / 2, D, D + pt)])          # central square under the socket and its ribs
    bar_ribs = []
    for sg in (-1, 1):
        u1, u2 = 135.0, 60.0
        r = _xz_prism([(0.0, z0 - 0.5), (sg * u1, z0 - 0.5), (sg * u1, z0), (sg * u2, z0 + brh), (0.0, z0 + brh)], -brt / 2, brt / 2)
        r.translate(L.V(cx, cy, 0))
        bar_ribs.append(r)
    bar = L.fuse([plate] + bar_ribs)
    if x == "c":
        bar.rotate(L.V(cx, cy, 0), L.V(0, 0, 1), 90.0)
    # column frame (rotated on the azimuth): socket and face ribs
    sock = L.box(cx - ro / 2, cx + ro / 2, cy - ro / 2, cy + ro / 2, D, D + hh)
    fr = []
    for k in range(4):
        r = _xz_prism([(ro / 2 - 1.0, z0 - 0.5), (ro / 2 + frd, z0 - 0.5), (ro / 2 + frd, z0), (ro / 2 - 1.0, D + hh - 20.0)], -frt / 2, frt / 2)
        r.translate(L.V(cx, cy, 0))
        r.rotate(L.V(cx, cy, 0), L.V(0, 0, 1), 90.0 * k)
        fr.append(r)
    colp = L.fuse([sock] + fr)
    colp.rotate(L.V(cx, cy, 0), L.V(0, 0, 1), COL_DEG[x])
    win = L.box(cx - w / 2, cx + w / 2, cy - w / 2, cy + w / 2, D - 1.0, D + hh + 1.0)
    win.rotate(L.V(cx, cy, 0), L.V(0, 0, 1), COL_DEG[x])
    body = L.fuse([bar, colp])
    tools = [win] + [L.cyl(L.V(px, py, D - 1.0), L.V(0, 0, 1), g("foot.m6_hole") / 2.0, pt + 2.0) for px, py in saddle_points(p, x)]
    return L.one_solid(L.cut(body, tools))


def build_joint(p, side):
    """Stock 80/20 30-series inside-corner bracket (8020-14089 class, ASSUMED SKU: 57.35 x 57.35 x 57.0, plate 6.0, 8 holes, 4 per leg; docs/reference has no catalogue page) in the
    re-entrant corner of the T, side +1 (x > 30) or -1 (x < -30): one plate on the stem side face, one on the crossbar -y face, 57 high centred on the bar height, 4 x D6.6 per leg
    on the T-slot lines (hole pitch 29.2 ASSUMED, from the printed 68 mm class). Envelope only: the part is bought (Design Note 63 (i))."""
    g = lambda k: L.G(p, k)
    D, h = g("jig.datum_a_above_floor"), g("profile.height")
    z0, z1 = D - h, D
    xl, yc = g("base.t_crossbar")
    y_face = yc - h / 2.0                                  # crossbar -y face, 125.5
    hw = h / 2.0                                           # stem half width 30
    sg = side
    zm = (z0 + z1) / 2.0
    lz0, lz1 = zm - STOCK_BRK[2] / 2.0, zm + STOCK_BRK[2] / 2.0
    leg_stem = L.box(*sorted((sg * hw, sg * (hw + STOCK_BRK[1]))), y_face - STOCK_BRK[0], y_face, lz0, lz1)
    leg_cross = L.box(*sorted((sg * hw, sg * (hw + STOCK_BRK[0]))), y_face - STOCK_BRK[1], y_face, lz0, lz1)
    body = L.fuse([leg_stem, leg_cross])
    tools = []
    d = g("foot.m6_hole")
    for a in (14.0, 14.0 + 29.2):                                                                 # two rows along the leg from the corner, 29.2 apart
        for dz in (-SLOT_HALF, SLOT_HALF):
            tools.append(L.cyl(L.V(sg * (hw - 1.0), y_face - a, zm + dz), L.V(sg, 0, 0), d / 2.0, STOCK_BRK[1] + 2.0))             # stem leg, along x
            tools.append(L.cyl(L.V(sg * (hw + a), y_face + 1.0, zm + dz), L.V(0, -1, 0), d / 2.0, STOCK_BRK[1] + 2.0))              # crossbar leg, along y
    return L.one_solid(L.cut(body, tools))


def export(p=None):
    p = p or L.params()
    g = lambda k: L.G(p, k)
    cross, stem = build_bars(p)
    L.export_part("t_crossbar", [("t_crossbar", cross)], {
        "module": "build_parts/frame_t.py", "make": "whole 30-6060 952, no cut (ruling 17)", "material": "aluminium", "print_placement": {},
        "features": ["whole stock 952 along x, y %.1f centre, on the 2 mm strip over the plywood" % g("base.t_crossbar")[1], "columns a and b stand on it in the saddles"]})
    L.export_part("t_stem", [("t_stem", stem)], {
        "module": "build_parts/frame_t.py", "make": "whole 30-6060 644, no cut (ruling 17)", "material": "aluminium", "print_placement": {},
        "features": ["whole stock 644 along y from the crossbar -y face to y %.1f" % g("base.t_stem")[1], "column c and the stand receiver stand on it"]})
    sad = [(f"foot_saddle_{x}", build_saddle(p, x)) for x in "abc"]
    L.export_part("foot_saddle", sad, {
        "module": "build_parts/frame_t.py", "make": "printed CF-PC, 3 saddles: a and b are mirror images (socket on the bar at +30 / -30 deg), c differs (socket square to the stem); 2 + 1 on the print list (DN 63 (f))", "material": "printed",
        "print_placement": {i: ([[[1, 0, 0], 90.0]] if i[-1] in "ab" else [[[0, 1, 0], 90.0]]) for i, _ in sad},
        "features": ["plate 14 thick: 130 square under the socket and 60 wide wings to 290 along the bar, 60.6 square window for the column foot (0.3 per side)",
                     "socket 84.6 outside, walls 12, to z_S %.2f (120 above the bar top), faces on the column azimuth; four face ribs 12 thick, 20 deep at the plate to the top 20 below the rim; two bar ribs 10 thick, 50 high at the socket tapering to 0 at |u| 135" % (g("jig.datum_a_above_floor") + g("base.t_foot_saddle")[3]),
                     "12 x D6.6 on the two T-slot lines, rows |u| 95 / 115 / 135 (M6 x 22 into roll-in T-nuts in the top slots, M6 fender washer 18 OD under each head)", "print: lying on the across-bar side, so the socket walls bend in the layer plane (yield_xy)"]})
    jt = [("t_joint_0", build_joint(p, 1)), ("t_joint_1", build_joint(p, -1))]
    L.export_part("t_joint", jt, {
        "module": "build_parts/frame_t.py", "make": "bought stock 8020 joining hardware, x2, in place of the printed Qmod bracket (DN 63 (i))", "material": "bought",
        "stock_part": "80/20 30-series 8-hole inside-corner bracket 8020-14089 (confirmed by Sean 2026-12-09, DECLARED); x2, 16 M6 drop-in T-nuts (hardware.tnuts_per_bracket 8)",
        "features": ["envelope only: 2 plates 57.35 x 6 x 57 on the stem side face and the crossbar -y face", "4 x D6.6 per leg on the T-slot lines at 29.2 pitch (ASSUMED)"]})


if __name__ in ("__main__", "frame_t"):
    export()
