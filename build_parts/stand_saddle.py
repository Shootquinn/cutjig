"""Step 8.75 DN 63 (aa): the stand saddle. Two printed CF-PC halves on the stem side faces (stand_saddle_plus with the key peg, stand_saddle_minus its mirror print)
and two hand-slid hold-down bars (saddle_bar_plus, saddle_bar_minus). Reference solids for the PartDesign builders (pd_stand_saddle.py, pd_saddle_bar.py) and the
STEP and record writer. Geometry: research/sean/cr_scratch/step8.75_designer_saddle2.md (solids and numbers of build2.py in the scratch folder saddle2); every value is a
params key of the `saddle` section, the stand plinth keys and `stand.key_hole`. Jig frame z_S (floor 0), start pose, nothing in this part moves with the ring group.
Run through step8_build.py (STEP8_PARTS=stand_saddle) under freecadcmd."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402

PRINT_PLACEMENT_Y = [([1, 0, 0], 90.0)]        # lie on a y face: the bolt, rib and bar loads sit in the layer plane (designer saddle 2, Manufacturability)
STAND_SADDLE_IDS = ("stand_saddle_plus", "stand_saddle_minus")
SADDLE_BAR_IDS = ("saddle_bar_plus", "saddle_bar_minus")


def _g(p, k):
    return L.G(p, "saddle." + k)


def _prism_y(pts, y0, y1):
    """Polygon (x, z) extruded from y0 to y1."""
    import Part
    v = [L.V(x, y0, z) for x, z in pts]
    return Part.Face(Part.makePolygon(v + [v[0]])).extrude(L.V(0, y1 - y0, 0))


def _cyl_x(x0, x1, y, z, d):
    return L.cyl(L.V(x0, y, z), L.V(1, 0, 0), d / 2.0, x1 - x0)


def _cyl_z(z0, z1, x, y, d):
    return L.cyl(L.V(x, y, z0), L.V(0, 0, 1), d / 2.0, z1 - z0)


def mirror_x(sh):
    return sh.mirror(L.V(0, 0, 0), L.V(1, 0, 0))


def half_body(p):
    """The +x half without the key peg: cheek on the stem face with its top rail, two windows, 3 bolt holes, two gusset ribs, the tower (side walls, guide floor, roof)
    with the arc cut to the plinth, the roof slot and the detent bump."""
    x0, x1, y0, y1, z0, z1 = _g(p, "cheek")
    y_stop, z_stop = _g(p, "cheek_stop")
    ch = L.box(x0, x1, y0, y1, z0, z1)
    ch = ch.fuse(L.box(x0, x1, y1 - 0.01, y_stop, z_stop, z1))
    wz0, wz1 = _g(p, "cheek_window_z")
    for a, b in _g(p, "cheek_windows"):
        ch = ch.cut(L.box(x0 - 1.0, x1 + 1.0, a, b, wz0, wz1))
    for y in _g(p, "bolt_y"):
        ch = ch.cut(_cyl_x(x0 - 1.0, x1 + 1.0, y, _g(p, "bolt_z"), _g(p, "bolt_hole_d")))
    w0, w1 = _g(p, "wall_y")
    rib = [tuple(a) for a in _g(p, "rib_xz")]
    ribs = [_prism_y(rib, w0, w1), _prism_y(rib, -w1, -w0)]
    tx0, tx1, tz0, tz1 = _g(p, "tower")
    arc = L.cyl(L.V(0, 0, tz0 + 0.5), L.V(0, 0, 1), _g(p, "arc_r"), 40.0)       # tower inner face follows the plinth
    walls = [L.box(tx0, tx1, a, b, tz0, tz1).cut(arc) for a, b in ((w0, w1), (-w1, -w0))]
    fz0, fz1 = _g(p, "floor_z")
    gz0, gz1 = _g(p, "guide_z")
    floor = L.box(tx0, tx1, -w1, w1, fz0, fz1).cut(arc)
    roof = L.box(tx0, tx1, -w1, w1, gz1, tz1).cut(arc)
    h = L.fuse([ch] + ribs + walls + [floor, roof])
    sx0, sx1, sy0, sy1, sz0, sz1 = _g(p, "slot")
    h = h.cut(L.box(sx0, sx1, sy0, sy1, sz0, sz1))
    bx, by, bd, bh = _g(p, "detent_bump")
    h = h.fuse(_cyl_z(gz0, gz0 + bh, bx, by, bd)).removeSplitter()
    return h


def key_peg(p):
    px, py, pd_, pz0, pz1 = _g(p, "peg")
    return _cyl_z(pz0, pz1, px, py, pd_)


def half_plus(p):
    return L.one_solid(half_body(p).fuse(key_peg(p)).removeSplitter())


def half_minus(p):
    return L.one_solid(mirror_x(half_body(p)))


def bar_plus(p):
    tip, back, hy, z0, z1, ch = _g(p, "bar")
    b = L.box(tip, back, -hy, hy, z0, z1)
    b = b.cut(_prism_y([(tip, z0), (tip + ch, z0), (tip, z0 + ch)], -hy - 1.0, hy + 1.0))
    b = b.cut(_prism_y([(tip, z1), (tip + ch, z1), (tip, z1 - ch)], -hy - 1.0, hy + 1.0))
    k0, k1, ky0, ky1, kz0, kz1 = _g(p, "bar_knob")
    b = b.fuse(L.box(k0, k1, ky0, ky1, kz0, kz1))
    dx0, dx1, dd, dh = _g(p, "bar_dimples")
    for xd in (dx0, dx1):
        b = b.cut(_cyl_z(z0 - 0.1, z0 - 0.1 + dh + 0.1, xd, 0.0, dd))
    tx, td, th = _g(p, "bar_tap")
    b = b.cut(_cyl_z(z0 + th, z1 + 0.1, tx, 0.0, td))
    return L.one_solid(b.removeSplitter())


def bar_minus(p):
    return L.one_solid(mirror_x(bar_plus(p)))


def record(p):
    """Fit numbers the tests read back from the record (MEASURED on the built solids by the probe; these are the design values of the params keys)."""
    tip, _back, _hy, _z0, _z1, _ch = _g(p, "bar")
    return {"arc_r": _g(p, "arc_r"), "plinth_r": _g(p, "plinth_r"), "bar_tip_engaged": tip, "bar_travel": _g(p, "bar_travel"),
            "key_peg": _g(p, "peg"), "key_hole": L.G(p, "stand.key_hole")}


def export(p=None):
    p = p or L.params()
    hp, hn = half_plus(p), half_minus(p)
    bp, bn = bar_plus(p), bar_minus(p)
    rec = record(p)
    L.export_part("stand_saddle", [("stand_saddle_plus", hp), ("stand_saddle_minus", hn)], {
        "module": "build_parts/stand_saddle.py", "make": "printed CF-PC, one half per stem side face, minus half = mirror print", "material": "printed",
        "print_placement": {i: PRINT_PLACEMENT_Y for i in STAND_SADDLE_IDS}, "record": rec,
        "features": ["cheek 7 thick on the stem side face with a top rail that stops 0.5 short of the corner bracket leg end", "two lightening windows", "3 x D6.6 bolt holes along x into the lower side slot",
                     "two gusset ribs carry the tower", "tower with side walls, guide floor and roof; inner faces follow the plinth arc r 98.3", "13.8 wide bar guide z 95.1 to 103.0",
                     "roof slot for the M4 retaining screw", "detent bump on the guide floor", "key peg D5 on the +x half only"]})
    L.export_part("saddle_bar", [("saddle_bar_plus", bp), ("saddle_bar_minus", bn)], {
        "module": "build_parts/stand_saddle.py", "make": "printed CF-PC, lying on the y face, hand-slid", "material": "printed",
        "print_placement": {i: PRINT_PLACEMENT_Y for i in SADDLE_BAR_IDS}, "record": rec,
        "features": ["7.6 x 13.4 bar, tip chamfered 1.5, enters the stand drain pocket above the flange", "knob 28 x 23 outside the tower", "two detent dimples 9 mm apart",
                     "M4 tap bore for the retaining screw (self-cut in the CF-PC, fitted once)"]})


if __name__ in ("__main__", "stand_saddle"):
    export()
