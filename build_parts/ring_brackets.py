"""Step 8.6 printed CF-PC ring brackets: top_bracket (ring to the lift HGH15CA) and bottom_bracket (stabilizer to one HGH15CA, Design Note 55 (4)).
Work order rows 18, 19 (1.2, 6.2: M5 heat-set inserts in the feet, steel washer plates under the M4 heads; Design Note 60 D1: torsion-box top
lowered). Column frame (step8col), start pose, z_S. PRINT_PLACEMENT[<instance>] puts the column radial s on printer Z (flange face on the bed,
top_bracket.print_orientation / bottom_bracket.print_orientation). Run through step8_build.py (STEP8_PARTS=ring_brackets)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

FACE_S = 232.0          # HGH15CA mounting face (carriage_<x> s 232 to 255.7, MEASURED solids_start.json)
HW = 59.69834843183213  # bracket half width in t (top_bracket.foot_t[1], bottom_bracket.half_width)
TOP_INSERT_ST = C.TOP_FOOT_ST
BOT_INSERT_ST = C.BOT_FOOT_ST
BOX_DROP = 47.0         # torsion-box top lowered from Quinn's 899.99 (D1 37.0 + 10: the 10 g_min under the 95 keep-out at top_stop; section 6)


def print_rot(x):
    """jig frame -> print bed: rotate the column azimuth to +x, then s (+x) onto printer Z (flange face down)."""
    return [[[0, 0, 1], -C.COL[x]], [[0, 1, 0], 90.0]]   # +90: s (+x) to -Z, the flange face (s max) on the bed (O6)


PRINT_PLACEMENT = {f"{b}_{x}": print_rot(x) for b in ("top_bracket", "bottom_bracket") for x in "abc"}


def block_holes(zc, d):
    """HGH15CA 4 x M4 on 26 x 26 about the block centre (column frame t, z)."""
    a = d / 2.0
    return [(t, zc + dz) for t in (-a, a) for dz in (-a, a)]


def build_top(p, x):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    car = q["carriage_a"]["bbox"]
    zc = (car[2] + car[5]) / 2.0                     # block centre 1694.69
    z_bar1 = car[5]                                  # bar top = carriage top 1725.39
    z_ring = q["top_bracket_a"]["bbox"][5]           # ring underside 1744.39
    bt = g("top_bracket.blade_thickness")
    fl = g("printed.flange_thickness")
    bp = g("guide.block_bolt_pattern")[0]
    wp = g("top_bracket.washer_plate")
    t_in, t_out = g("top_bracket.foot_t")
    s_in = g("top_bracket.foot_s")[0]
    pad_h = 8.0                                      # bolting pad under the ring (inserts), ASSUMED as bottom_bracket
    s_f0 = FACE_S - fl
    flange = C.box(s_f0, FACE_S, -HW, HW, zc - bp / 2 - 7.0 - 6.0, z_bar1)
    parts = [flange]
    for sg in (-1, 1):
        parts.append(C.tbox(s_in, s_f0 + 0.5, sg, 17.5, HW, z_bar1 - 10.0, z_bar1))                  # bar half, 10 thick, clear of the screw
        sb = (s_in + s_f0) / 2.0
        parts.append(C.tbox(sb - bt / 2, sb + bt / 2, sg, t_in, HW, z_bar1 - 0.5, z_ring - pad_h + 0.5))  # radial blade 4
        parts.append(C.tbox(s_in, s_f0 + 0.5, sg, t_in, HW, z_ring - pad_h, z_ring))                 # bolting pad
    body = C.fuse(parts)
    # washer-plate slot 40 wide x 3 deep over the full flange height: plate located by the 4 bolts; keeps the flange face 13 from the screw
    tools = [C.box(s_f0 - 1, s_f0 + wp[0], -wp[1] / 2, wp[1] / 2, zc - bp / 2 - 20.0, z_bar1 + 1.0)]
    for t, z in block_holes(zc, bp):
        tools.append(C.scyl(s_f0 - 1, FACE_S + 1, t, z, g("guide.block_bolt_hole") / 2))
    for s, t in TOP_INSERT_ST:
        for sg in (-1, 1):
            tools.append(C.zcyl(s, sg * t, g("ring.bracket_insert_hole") / 2, z_ring - pad_h - 1, z_ring + 1))
    return C.solid(C.place(C.cut(body, tools), x))


def build_bottom(p, x):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    sc = q["stab_carriage_a"]["bbox"]
    zc = sc[5] - g("guide.carriage_length") / 2.0    # the one built block: the upper of Quinn's two (centre 788.09)
    qb = q["bottom_bracket_a"]["bbox"]
    z_feet = qb[5]                                   # stabilizer underside 982.39
    bp = g("guide.block_bolt_pattern")[0]
    wp = g("bottom_bracket.washer_plate")
    s0, s1 = g("bottom_bracket.body_s")              # 125, 163
    bw = g("bottom_bracket.box_wall")                # 12
    wall = g("bottom_bracket.wall")                  # 10
    diaph = g("bottom_bracket.diaphragms")           # [163, 192.5, 222]
    blade_t = g("bottom_bracket.blade_thickness")
    blade_h = g("bottom_bracket.blade_height")
    pad_h = 8.0
    fz0, fz1 = zc - bp / 2 - 12.7, zc + bp / 2 + 12.7    # flange 51.4 on one block
    zb0 = fz0 - g("bottom_bracket.box_down")             # box bottom
    zb1 = 899.99 - BOX_DROP                              # box top (Quinn 686.69 + 213.3 = 899.99, less the drop)
    z_body1 = z_feet - pad_h - blade_h                   # body top 942.39
    box = C.box(s0, FACE_S, -HW, HW, zb0, zb1)
    cav = [C.box(s0 + bw, 219.0, -HW + bw, HW - bw, zb0 + bw, zb1 - bw)]
    body = C.cut(box, cav)
    for sd in diaph[:2]:                                 # two t-z diaphragms 6 inside the box (the third at 222 is the flange wall)
        body = C.fuse([body, C.box(sd - 3.0, sd + 3.0, -HW + bw, HW - bw, zb0 + bw, zb1 - bw)])
    up = C.cut(C.box(s0, s1, -HW, HW, zb1, z_body1), [C.box(s0 + wall, s1 - wall, -HW + wall, HW - wall, zb1 + wall, z_body1 - wall)])
    parts = [body, up]
    t_in = 25.0                                          # feet |t| 25 to 59.7, beside the camera (|t| 15 + g 10)
    for sg in (-1, 1):
        sb = (s0 + s1) / 2.0
        parts.append(C.tbox(sb - blade_t / 2, sb + blade_t / 2, sg, t_in, HW, z_body1 - 0.5, z_feet - pad_h + 0.5))
        parts.append(C.tbox(s0, s1, sg, t_in, HW, z_feet - pad_h, z_feet))
    sol = C.fuse(parts)
    tools = [C.box(219.0 - wp[0], 219.0 + 0.01, -wp[1] / 2, wp[1] / 2, zc - wp[2] / 2, zc + wp[2] / 2)]   # washer plate on the inner flange face
    for t, z in block_holes(zc, bp):
        tools.append(C.scyl(215.0, FACE_S + 1, t, z, g("guide.block_bolt_hole") / 2))
        tools.append(C.scyl(s0 - 1, 216.0 - wp[0], t, z, 5.0))          # D10 driver and bolt access through the outer wall and diaphragms
    for s, t in BOT_INSERT_ST:
        for sg in (-1, 1):
            tools.append(C.zcyl(s, sg * t, g("ring.bracket_insert_hole") / 2, z_feet - pad_h - 1, z_feet + 1))
    return C.solid(C.place(C.cut(sol, tools), x)), {"zc": zc, "box": [zb0, zb1], "flange": [fz0, fz1], "body_top": z_body1}


def export(p=None):
    p = p or L.params()
    tops = [(f"top_bracket_{x}", build_top(p, x)) for x in "abc"]
    L.export_part("top_bracket", tops, {
        "module": "build_parts/ring_brackets.py", "make": "printed CF-PC", "material": "printed", "moves": True,
        "print_placement": {i: PRINT_PLACEMENT[i] for i, _ in tops},
        "features": ["flange 10 on the HGH15CA face s 222 to 232, z_S 1668.69 to 1725.39 (block centre 1694.69 +- 26.7)",
                     "4 x D4.5 on 26 x 26; steel washer plate 40 x 40 x 3 in a pocket under the M4 heads (top_bracket.washer_plate)",
                     "two bar halves 10 thick at |t| 17.5 to 59.7 (the screw passes between them, 10.5 clear)",
                     "two radial blades 4 thick (s 204 to 208) to 8 bolting pads under the ring",
                     "4 x D6.4 M5 heat-set insert bores (ring.bracket_insert_hole) at s 198 / 214, |t| 47.35, M5 from the ring top with washer plates",
                     "print: flange face on the bed, s along printer Z"]})
    bots = [build_bottom(p, x) for x in "abc"]
    L.export_part("bottom_bracket", [(f"bottom_bracket_{x}", b[0]) for x, b in zip("abc", bots)], {
        "module": "build_parts/ring_brackets.py", "make": "printed CF-PC", "material": "printed", "moves": True,
        "print_placement": {f"bottom_bracket_{x}": PRINT_PLACEMENT[f"bottom_bracket_{x}"] for x in "abc"}, "record": bots[0][1],
        "features": ["one HGH15CA (upper of Quinn's two, centre z_S %.2f): flange wall 13 (s 219 to 232), 4 x D4.5 on 26 x 26" % bots[0][1]["zc"],
                     "steel washer plate 40 x 40 x 3 on the inner flange face under the M4 heads; 4 x D10 driver holes through the outer wall and diaphragms",
                     "torsion box s 125 to 232, |t| 59.7, walls 12, diaphragms 6 at s 160 / 189.5, z_S %.2f to %.2f (top lowered %.1f)"
                     % (bots[0][1]["box"][0], bots[0][1]["box"][1], BOX_DROP),
                     "closed-box body s 125 to 163, walls 10, to z_S %.2f" % bots[0][1]["body_top"],
                     "two feet |t| 25 to 59.7: blade 5 (s 141.5 to 146.5) x 32, pad 8; 8 x D6.4 M5 heat-set insert bores at s 133 / 151, |t| 34 / 48",
                     "print: flange face on the bed, s along printer Z"]})


if __name__ in ("__main__", "ring_brackets"):
    export()
