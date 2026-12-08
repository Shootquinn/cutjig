"""Step 8.5 stand node pad and load-cell box (work order 1.2 rows 6 and 12; 6.2 row 12; 7.1 Designer R-1; merge M-6).
stand_node_pad: steel plate base.stand_node_size on member C's top face under the drill axis, drilled 4 x foot.m6_hole at base.stand_node_bolts
(one set: the M6 ISO 4762 screws pass the stand flange and the pad into roll-in T-nuts in C's top slots at x +-15).
loadcell_box: bought enclosure envelope loadcell.box (80 x 40 plan, 50 tall; 8.5 fix pass, was 80 x 30), one M20 cable gland (loadcell.cable_entry) in the +x wall, at loadcell.box_xy on the plywood top (base.plywood[2]), screwed
down with 4 wood screws from inside; the enable lamp sits in a loadcell.lamp_hole_d hole in the lid (M-6). Box walls 2.5 (ASSUMED envelope)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step8lib as L  # noqa: E402

PRINT_PLACEMENT = {}            # machined and bought parts
BOX_WALL, SCREW_D, SCREW_INSET = 2.5, 4.5, 10.0


def build_pad(p):
    g = lambda k: L.G(p, k)
    sx, sy, sz = g("base.stand_node_size")
    D = g("jig.datum_a_above_floor")
    plate = L.box(-sx / 2, sx / 2, -sy / 2, sy / 2, D, D + sz)
    d = g("foot.m6_hole")
    tools, holes = [], []
    for x, y in g("base.stand_node_bolts"):
        tools.append(L.cyl(L.V(x, y, D - 1.0), L.V(0, 0, 1), d / 2.0, sz + 2.0))
        holes.append({"d": d, "c": [x, y, D + sz / 2.0], "axis": [0, 0, 1]})
    return L.one_solid(L.cut(plate, tools)), holes


def build_box(p):
    g = lambda k: L.G(p, k)
    x0, x1, y0, y1 = g("loadcell.box_xy")
    z0 = g("base.plywood")[2]
    h = g("loadcell.box")[1]                 # [80, 50, 40]: standing 50 tall (plan 80 x 40 = loadcell.box_xy)
    outer = L.box(x0, x1, y0, y1, z0, z0 + h)
    w = BOX_WALL
    inner = L.box(x0 + w, x1 - w, y0 + w, y1 - w, z0 + w, z0 + h - w)
    xc, yc = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    ld = g("loadcell.lamp_hole_d")
    tools = [inner, L.cyl(L.V(xc, yc, z0 + h - w - 1.0), L.V(0, 0, 1), ld / 2.0, w + 2.0)]
    holes = [{"d": ld, "c": [xc, yc, z0 + h - w / 2.0], "axis": [0, 0, 1]}]
    n_ce, d_ce, _ = g("loadcell.cable_entry")            # M20 gland on the +x wall (x1), centred on the box y, at mid-height
    zc_ce = z0 + h / 2.0
    tools.append(L.cyl(L.V(x1 - w - 1.0, yc, zc_ce), L.V(1, 0, 0), d_ce / 2.0, w + 2.0))
    holes.append({"d": d_ce, "c": [x1 - w / 2.0, yc, zc_ce], "axis": [1, 0, 0]})
    for x in (x0 + SCREW_INSET, x1 - SCREW_INSET):
        for y in (y0 + w + 5.0, y1 - w - 5.0):
            tools.append(L.cyl(L.V(x, y, z0 - 1.0), L.V(0, 0, 1), SCREW_D / 2.0, w + 2.0))
            holes.append({"d": SCREW_D, "c": [x, y, z0 + w / 2.0], "axis": [0, 0, 1]})
    return L.one_solid(L.cut(outer, tools)), holes


def export(p=None):
    p = p or L.params()
    pad, ph = build_pad(p)
    L.export_part("stand_node_pad", [("stand_node_pad", pad)], {
        "module": "build_parts/stand.py", "make": "machined steel plate 8", "material": "steel", "holes_design": {"stand_node_pad": ph},
        "features": ["120 x 120 x 8 plate on C top", "4 x 6.6 at base.stand_node_bolts"]})
    box, bh = build_box(p)
    L.export_part("loadcell_box", [("loadcell_box", box)], {
        "module": "build_parts/stand.py", "make": "bought enclosure, 4 wood screws", "material": "bought", "holes_design": {"loadcell_box": bh},
        "features": ["envelope 80 x 30 x 50 on the plywood beside foot c", "lamp hole D16 in the lid (M-6)", "4 x 4.5 wood-screw holes in the floor (pilot 3.0 match-drilled in the plywood)", "cable entry: 1 x M20 gland, hole 20.5 in the +x wall at y -285, z_S 44"]})


if __name__ in ("__main__", "stand"):
    export()
