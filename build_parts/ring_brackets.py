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

FACE_S = 253.0          # HGH15CA mounting face: column radius 311 less the 58.0 of Quinn's drawing (suite flange_face_s_want)
_P = L.params()
T_TOP, T_BOT = L.G(_P, "guide.lift_rail_t"), L.G(_P, "guide.stab_rail_t")   # block rail lines read from params (Step 8.6.4 close, Loftsman F10)
HW = L.G(_P, "top_bracket.foot_t")[1]                                       # top bracket half width in t
TOP_INSERT_ST = C.TOP_FOOT_ST
BOT_INSERT_ST = C.BOT_FOOT_ST
ARM_W = 28.0           # bottom-bracket arm width in t (was 30: 8.55 to the descent post of column c, Step 8.6.4)
ARM_SIDE = C.ARM_SIDE   # one sign table, step8col (Step 8.6.4): bracket arm, stabilizer-ring holes, heads


def print_rot(x):
    """jig frame -> print bed: rotate the column azimuth to +x, then s (+x) onto printer Z (flange face down)."""
    return [[[0, 0, 1], -C.COL[x]], [[0, 1, 0], 90.0]]   # +90: s (+x) to -Z, the flange face (s max) on the bed (O6)


PRINT_PLACEMENT = {f"{b}_{x}": print_rot(x) for b in ("top_bracket", "bottom_bracket") for x in "abc"}


def block_holes(zc, d, tc):
    """HGH15CA 4 x M4 on 26 x 26 about the block centre (column frame t, z)."""
    a = d / 2.0
    return [(tc + t, zc + dz) for t in (-a, a) for dz in (-a, a)]


def build_top(p, x):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    car = q["carriage_a"]["bbox"]
    zc = (car[2] + car[5]) / 2.0                     # block centre 1694.69
    z_bar1 = zc + g("guide.carriage_length") / 2.0   # bar top = carriage top 1725.39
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
        sb = 206.0
        parts.append(C.tbox(sb - bt / 2, sb + bt / 2, sg, t_in, HW, z_bar1 - 0.5, z_ring - pad_h + 0.5))  # radial blade 4
        parts.append(C.tbox(s_in, 222.5, sg, t_in, HW, z_ring - pad_h, z_ring))                 # bolting pad
    body = C.fuse(parts)
    # washer-plate slot 40 wide x 3 deep over the full flange height: plate located by the 4 bolts; keeps the flange face 13 from the screw
    tools = [C.box(s_f0 - 1, s_f0 + wp[0], T_TOP - wp[1] / 2, T_TOP + wp[1] / 2, zc - bp / 2 - 20.0, z_bar1 + 1.0)]
    for t, z in block_holes(zc, bp, T_TOP):
        tools.append(C.scyl(s_f0 - 1, FACE_S + 1, t, z, g("guide.block_bolt_hole") / 2))
    for s, t in TOP_INSERT_ST:
        for sg in (-1, 1):
            tools.append(C.zcyl(s, sg * t, g("ring.bracket_insert_hole") / 2, z_ring - pad_h - 1, z_ring + 1))
    return C.solid(C.place(C.cut(body, tools), x))


def build_bottom(p, x):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    sg = ARM_SIDE[x]
    z_top = q["stabilizer_ring"]["bbox"][5]           # ring top 1002.39: the arm stands on it
    zc = z_top + g("guide.stab_stand_offset")         # block centre 200 above the ring top
    h_half = g("guide.carriage_length") / 2.0
    bp = g("guide.block_bolt_pattern")[0]
    wp = g("bottom_bracket.washer_plate")
    arm_t0 = g("bottom_bracket.arm_t_min")            # 31.15
    s_f0 = FACE_S - g("printed.flange_thickness")
    pad = 10.0
    # flange on the block face; leg down to the arm; arm on the ring; gusset in the corner (all t on the arm side by sg)
    fl_z0, fl_z1 = zc - bp / 2 - 13.0, zc + h_half
    parts = [C.box(s_f0, FACE_S, min(T_BOT - 23.0, sg * 52.0), max(T_BOT + 23.0, sg * 52.0), fl_z0, fl_z1)]
    parts.append(C.tbox(s_f0, FACE_S, sg, 40.0, 50.0, z_top, fl_z0 + 0.5))                     # leg, |t| 40 to 50
    parts.append(C.tbox(BOT_INSERT_ST[0][0] - 7.0, FACE_S, sg, arm_t0, arm_t0 + ARM_W, z_top, z_top + pad))   # arm 28 wide on the ring top, s 118 to 253 (10.55 to Quinn's descent post at |t| 69.7; 11.15 to the roller carrier corner, g_min 10)
    gus = [(152.0, z_top + pad - 0.5), (s_f0 + 0.5, z_top + pad - 0.5), (s_f0 + 0.5, z_top + 100.0)]
    parts.append(gus_solid(gus, sg))
    body = C.fuse(parts)
    tools = [C.box(s_f0 - 1, s_f0 + wp[0], T_BOT - wp[1] / 2, T_BOT + wp[1] / 2, zc - wp[2] / 2, zc + wp[2] / 2)]
    for t, z in block_holes(zc, bp, T_BOT):
        tools.append(C.scyl(s_f0 - 1, FACE_S + 1, t, z, g("guide.block_bolt_hole") / 2))
    for s, t in BOT_INSERT_ST:
        tools.append(C.zcyl(s, sg * t, g("ring.bracket_insert_hole") / 2, z_top - 1, z_top + 8.0))
    return C.solid(C.place(C.cut(body, tools), x)), {"zc": zc, "arm_side": sg, "height": fl_z1 - z_top}


def gus_solid(pts, sg):
    import Part
    t0, t1 = sorted((sg * 40.0, sg * 50.0))
    v = [C.V(s, t0, z) for s, z in pts]
    f = Part.Face(Part.makePolygon(v + [v[0]]))
    return f.extrude(C.V(0, t1 - t0, 0))


def export(p=None):
    p = p or L.params()
    tops = [(f"top_bracket_{x}", build_top(p, x)) for x in "abc"]
    L.export_part("top_bracket", tops, {
        "module": "build_parts/ring_brackets.py", "make": "printed CF-PC", "material": "printed", "moves": True,
        "print_placement": {i: PRINT_PLACEMENT[i] for i, _ in tops},
        "features": ["flange 10 on the HGH15CA face s %.0f to %.0f, z_S 1668.69 to 1725.39 (block centre 1694.69 +- 26.7)" % (FACE_S - L.G(p, "printed.flange_thickness"), FACE_S),
                     "4 x D4.5 on 26 x 26; steel washer plate 40 x 40 x 3 in a pocket under the M4 heads (top_bracket.washer_plate)",
                     "two bar halves 10 thick at |t| 17.5 to 59.7 (the screw passes between them, 10.5 clear)",
                     "two radial blades 4 thick (s 204 to 208) to 8 bolting pads under the ring",
                     "4 x D6.4 M5 heat-set insert bores (ring.bracket_insert_hole) at s 198 / 214, |t| 47.35, M5 from the ring top with washer plates",
                     "print: flange face on the bed, s along printer Z"]})
    bots = [build_bottom(p, x) for x in "abc"]
    L.export_part("bottom_bracket", [(f"bottom_bracket_{x}", b[0]) for x, b in zip("abc", bots)], {
        "module": "build_parts/ring_brackets.py", "make": "printed CF-PC", "material": "printed", "moves": True,
        "print_placement": {f"bottom_bracket_{x}": PRINT_PLACEMENT[f"bottom_bracket_{x}"] for x in "abc"}, "record": bots[0][1],
        "features": ["stands on the stabilizer ring top, flipped: block centre 200 above the ring (z_S %.2f), height 230.7" % bots[0][1]["zc"],
                     "flange 10 on the HGH15CA face s 243 to 253, 4 x D4.5 on 26 x 26 at t 2 / 28; steel washer plate 40 x 40 x 3 in a pocket on the inboard face",
                     "leg |t| 40 to 50 down to a 10 thick arm on the ring top (t 31.15 to 59.15, s 118 to 253) with a 10 thick gusset; arm side opposite the load cell (+t on every leg, DN 63 (z))",
                     "6 x D6.4 M5 heat-set insert bores in the arm, 3 s (125 / 135 / 145) x 2 t, M5 from below through the ring",
                     "print: flange face on the bed, s along printer Z"]})


if __name__ in ("__main__", "ring_brackets"):
    export()
