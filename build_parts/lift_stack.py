"""Step 8.6 lift stack per column: anchor block and cover (6061), load-cell carrier (steel), load-cell seat (steel L), top guide (M-4, 6061: guide
block, column bracket, stop face and home-switch tab in one body), descent arm (M-5: arm, cleat, post weldment, bolted to the column), descent pad,
jack screw (Tr14x3 bar, ends turned), coupling sleeve (bent sheet) and the lift motor (17HS19-2004S1, NEMA 17 frame DECLARED to NEMA ICS 16).
Work order rows 22 to 30 (1.2, 6.2). Column frame (step8col), start pose, z_S; every item here is fixed (does not ride the lift).
Run through step8_build.py (STEP8_PARTS=lift_stack)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

COVER_BOLT = (15.0, 14.0)          # anchor cover 4 x M4 at s 205 +- 15, t +- 14 (clear of the carrier bolts at s +- 23.5 and the D26 seat)
ARM_END = 19.0                     # descent arm block and tie end at s = R + 19 (Step 8.6.4)
POST_QUINN = [(170.99, 105.65), (184.47, 112.23), (202.01, 76.27), (188.53, 69.7)]   # descent post / pad plan, column frame, arm side +t (MEASURED,
                                                                                   # Quinn descent_stop_post_c, jig3d_start.step)


def dims(p):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    D = g("jig.datum_a_above_floor")
    rj = g("jackscrew.pitch_radius")
    an = q["anchor_a"]["bbox"]
    return {"pdz": L.park_dz(p), "D": D, "rj": rj, "q": q, "an_z": (an[2], an[5]), "brg_od": g("jackscrew.anchor_bearing_od"), "brg_w": g("jackscrew.anchor_bearing_width"),
            "sh_bore": g("jackscrew.anchor_shoulder_bore"), "cv_bore": g("jackscrew.anchor_cover_bore"), "aw": g("jackscrew.anchor_block_width"),
            "al": g("jackscrew.anchor_block_length"), "lock_t": g("jackscrew.locknut_thickness"), "m3": g("liftmotor.bolt_pattern"),
            "cb_s": g("loadcell.carrier_bolt_s"), "cb_z": [z + D for z in g("loadcell.carrier_bolt_z")], "cb_drill": g("loadcell.carrier_bolt_drill"),
            "face": g("liftmotor.body"), "face_z": g("jackscrew.anchor_z") + D - g("liftmotor.coupling_length"), "mlen": g("liftmotor.length"),
            "pilot": g("liftmotor.pilot"), "shaft": (g("liftmotor.shaft_od"), g("liftmotor.shaft_length")),
            "sl_side": g("liftmotor.coupling_sleeve_side"), "sl_wall": g("liftmotor.coupling_sleeve_wall"), "cpl_len": g("liftmotor.coupling_length"),
            "bar": g("jackscrew.bar_length"), "jd": g("jackscrew.journal_d"), "nom": g("jackscrew.nominal"), "end_d": g("liftmotor.screw_end_d")}


def build_anchor(p, x):
    d = dims(p)
    rj = d["rj"]
    z0, z1 = d["an_z"]                         # 1123.99 to 1153.99
    zc = z1 - 7.0                              # block top / cover bottom: the cover clamps the upper bearing outer race
    zb = zc - 2 * d["brg_w"]                   # bearing seat floor (outer-race shoulder) 1130.99
    s0, s1, hw = rj - d["al"] / 2, rj + d["al"] / 2, d["aw"] / 2
    blk = C.box(s0, s1, -hw, hw, z0, zc)
    sg = C.SIDE_CARRIER[x]
    tools = [C.zcyl(rj, 0, d["brg_od"] / 2, zb, zc + 1), C.zcyl(rj, 0, d["sh_bore"] / 2, z0 - 1, zb + 0.01)]
    for ds in (-1, 1):
        for dt in (-1, 1):
            tools.append(C.zcyl(rj + ds * COVER_BOLT[0], dt * COVER_BOLT[1], 3.3 / 2, zc - 10.0, zc + 1))        # cover M4 tapped 10
            tools.append(C.zcyl(rj + ds * d["m3"] / 2, dt * d["m3"] / 2, 2.5 / 2, z0 - 1, z0 + 8.0))             # motor standoff M3 tapped 8
    for ds in (-1, 1):
        for z in d["cb_z"]:
            tools.append(C.tcyl(sg * (hw + 1), sg * (hw - d["cb_drill"][1]), rj + ds * d["cb_s"], z, d["cb_drill"][0] / 2))   # carrier M4 tapped 13
    blk = C.solid(C.place(C.cut(blk, tools), x))
    cov = C.box(s0, s1, -hw, hw, zc, z1)
    ct = [C.zcyl(rj, 0, d["cv_bore"] / 2, zc - 1, z1 + 1)]
    for ds in (-1, 1):
        for dt in (-1, 1):
            ct.append(C.zcyl(rj + ds * COVER_BOLT[0], dt * COVER_BOLT[1], 4.5 / 2, zc - 1, z1 + 1))
    cov = C.solid(C.place(C.cut(cov, ct), x))
    return blk, cov


def build_carrier(p, x):
    d = dims(p)
    q = d["q"]
    sg = C.SIDE_CARRIER[x]
    ba, lf = q["bracket_anchor_c"]["bbox"], q["loadcell_foot_c"]["bbox"]   # column-c boxes are column-frame aligned (theta 270: t = x, s = -y)
    zw0, zw1 = ba[2], ba[5]
    hw = d["aw"] / 2
    rj = d["rj"]
    web = C.tbox(177.0, 233.0, sg, 23.0, 33.0, zw0, zw1)
    pad = C.tbox(177.0, 233.0, sg, hw, 23.0, d["an_z"][0], d["an_z"][1] - 7.0)
    foot = C.tbox(174.0, 226.0, sg, 23.0, 62.0, lf[2], lf[5])
    body = C.fuse([web, pad, foot])
    tools = []
    for ds in (-1, 1):
        for z in d["cb_z"]:
            tools.append(C.tcyl(sg * (hw - 1), sg * 34.0, rj + ds * d["cb_s"], z, 4.5 / 2))
    for s in (202.0, 215.0):                    # M6 into the cell free end, 12 and 25 from the cell end s 190, on the cell centre t 47
        tools.append(C.zcyl(s, sg * 47.0, 6.6 / 2, lf[2] - 1, lf[5] + 1))
    return C.solid(C.place(C.cut(body, tools), x))


def build_seat(p, x):
    g = lambda k: L.G(p, k)
    d = dims(p)
    sg = C.SIDE_SEAT[x]
    D = d["D"]
    ls, lz, ss, sz = g("loadcell.seat_leg_s"), g("loadcell.seat_leg_z"), g("loadcell.seat_shelf_s"), g("loadcell.seat_shelf_z")
    lt, st = g("loadcell.seat_leg_t"), g("loadcell.seat_shelf_t")
    zs0, zs1 = sz[0] + D, sz[1] + D             # shelf z_S 1039.99 to 1059.99 (loadcell.seat_shelf_z)
    leg = C.tbox(ls[0], ls[1], sg, lt[0], lt[1], lz[0] + D, zs0)          # leg z_S 969.99 to the shelf (loadcell.seat_leg_z bottom)
    shelf_a = C.tbox(ls[0], ss[1], sg, lt[0], lt[1], zs0, zs1)
    shelf_b = C.tbox(ss[0], ss[1], sg, lt[1] - 0.5, st[1], zs0, zs1)
    body = C.fuse([leg, shelf_a, shelf_b])
    tools = []
    for z in [z + D for z in g("loadcell.clamp_bolt_z")]:
        tools.append(C.tcyl(sg * (lt[0] - 1), sg * (lt[1] + 1), g("loadcell.clamp_bolt_s"), z, 6.8 / 2))   # M8 tapped through the leg
    for s in (ss[1] - 12.0, ss[1] - 25.0):      # cell fixed-end M6 from below, 12 and 25 from the cell end s 320
        tools.append(C.zcyl(s, sg * 47.0, 6.6 / 2, zs0 - 1, zs1 + 1))
    return C.solid(C.place(C.cut(body, tools), x))


def build_top_guide(p, x):
    """Guide cap on the tower head (Step 8.6.3): s 180 to 281 (suite W3: Quinn's guide and bracket boxes grown by the column shift), z_S 1902.55 (stop face) to 1949.71."""
    g = lambda k: L.G(p, k)
    d = dims(p)
    rj = d["rj"]
    gz1 = d["q"]["guide_a"]["bbox"][5] + d["pdz"]                     # 1944.55 + 5.16 (Design Note 63 (h))
    sz0 = g("top_guide.stop_face_z") + d["D"]                         # 1897.39: stop face = declared nut top at top_stop (O3)
    zb = g("jackscrew.guide_bearing_z") + d["D"]                      # 1929.55
    bw, bod = g("jackscrew.guide_bearing_width"), g("jackscrew.guide_bearing_od")
    sw = C.SIDE_SWITCH[x]
    tab = g("top_guide.switch_tab")
    hs = tab[1]                                                       # |t| 25 at the screw: 8.3 to Quinn's home switch, as his stop sleeve
    lo_, hi_ = (-20.8, hs) if sw < 0 else (-hs, 20.8)             # switch side |t| 20.8: suite W3 envelope (Quinn's guide box, 9.15 inside the cap at the switch side)
    lo2, hi2 = (-20.8, 30.0) if sw < 0 else (-30.0, 20.8)
    blk = C.fuse([C.box(180.0, 230.0, lo_, hi_, sz0, gz1), C.box(226.0, 281.0, lo2, hi2, sz0, gz1)])
    tools = [C.zcyl(rj, 0, g("jackscrew.stop_plate_bore") / 2, sz0 - 1, zb - bw / 2 + 0.01),
             C.zcyl(rj, 0, bod / 2, zb - bw / 2, zb + bw / 2),
             C.zcyl(rj, 0, bod / 2 + 1.0, zb + bw / 2 - 0.01, gz1 + 1)]                              # D28 relief above the D26 seat
    cb = g("tower.cap_bolts")
    import tower_cfg as TC
    for s in TC.CAP_S:
        for t in (-TC.CAP_T, TC.CAP_T):
            tools.append(C.zcyl(s, t, cb[1] / 2, sz0 - 1, gz1 + 1))
    for s in (191.0, 202.0):                    # 2 x M2.5 tapped (D2.1) 8 deep into the switch face for the switch on 8.3 standoffs
        tools.append(C.tcyl(sw * (20.8 - 8.0), sw * (20.8 + 1.0), s, 1908.0 + d["pdz"], 2.1 / 2))
    return C.solid(env_clip(C.place(C.cut(blk, tools), x), x, d["q"], g("frame_upper.radius") - 290.0))


def env_clip(sh, x, q, dr):
    """Planar clip of a placed part to the layout envelope (union of Quinn's guide, bracket-guide, stop-sleeve and home-switch boxes, grown outward by the
    column shift dr as the suite does): one saw cut on the inboard switch-side corner of the cap (Step 8.6.4)."""
    ids = [f"guide_{x}", f"bracket_guide_{x}", f"stop_sleeve_{x}", f"home_switch_{x}"]
    bb = [min(q[i]["bbox"][k] for i in ids) for k in range(3)] + [max(q[i]["bbox"][k] for i in ids) for k in range(3, 6)]
    c, s_ = math.cos(math.radians(C.COL[x])), math.sin(math.radians(C.COL[x]))
    bb = [bb[0] - dr * max(-c, 0.0), bb[1] - dr * max(-s_, 0.0), bb[2], bb[3] + dr * max(c, 0.0), bb[4] + dr * max(s_, 0.0), bb[5]]
    m = 0.02
    return sh.common(C.box(bb[0] + m, bb[3] - m, bb[1] + m, bb[4] - m, bb[2] - 1000.0, bb[5] + 1000.0)).removeSplitter()


def post_pts(x):
    sa = C.SIDE_ARM[x]
    return [(s, sa * t) for s, t in POST_QUINN]


def build_descent_arm(p, x):
    """One 20 thick plate (saw, drill press, file): arm bar from the post, tie, and the block on the column side face with 2 x M8 10.9 through-bolts on the solid ribs (Step 8.6.4)."""
    g = lambda k: L.G(p, k)
    d = dims(p)
    sa = C.SIDE_ARM[x]
    z0 = g("descent.arm_z") + d["D"]
    z1 = z0 + g("frame_upper.descent_arm_thickness")
    q = d["q"]
    zp1 = q["descent_stop_post_c"]["bbox"][5]                        # post top 1232.39
    R = g("frame_upper.radius")
    cb = g("descent.cleat_bolts")
    s_end = R + ARM_END                                              # s 330: suite W3 envelope (Quinn's arm box s 310 grown by R 311 - 290 = 21, less 1)
    s_blk = min(cb_s for cb_s in g("descent.cleat_bolt_s")) - 11.0   # 11 edge (1.2 x D9) behind the first bolt
    bar = C.tbox(173.76, 272.0, sa, 70.96, 110.96, z0, z1)
    tie = C.tbox(263.0, s_end, sa, 62.0, 108.0, z0, z1)
    block = C.fuse([C.tbox(288.0, s_end, sa, 30.0, 62.5, z0, z1),
                    C.tbox(s_blk, 288.5, sa, 33.0, 62.5, z0, z1)])      # inboard 11 stands 3 off the column face: 10.5 to the stab rail (t 22.5) beside the column section
    post = C.poly(post_pts(x), z1 - 0.5, zp1)
    body = C.fuse([bar, tie, block, post])
    zb = [zz + d["D"] for zz in g("descent.cleat_bolt_z")]
    tools = [C.tcyl(sa * 29.0, sa * 81.0, s, z, cb[2] / 2) for s, z in zip(g("descent.cleat_bolt_s"), zb)]
    tools += [C.tcyl(sa * 80.0, sa * 112.0, s, z, 18.0 / 2) for s, z in zip(g("descent.cleat_bolt_s"), zb)]      # D18 head pocket from the outer face (M8 head)
    for (s, t) in pad_bolt_pts(x):
        tools.append(C.zcyl(s, t, 5.0 / 2, zp1 - 12.0, zp1 + 1))     # M6 tapped 12 in the post top
    return C.solid(C.place(C.cut(body, tools), x))


def pad_bolt_pts(x):
    pts = post_pts(x)
    cs = sum(a for a, _ in pts) / 4.0
    ct = sum(b for _, b in pts) / 4.0
    us, ut = pts[0][0] - pts[3][0], pts[0][1] - pts[3][1]          # long side (40)
    n = math.hypot(us, ut)
    return [(cs + k * 10.0 * us / n, ct + k * 10.0 * ut / n) for k in (-1, 1)]


def build_pad(p, x):
    g = lambda k: L.G(p, k)
    q = dims(p)["q"]
    z0, z1 = q["descent_stop_c"]["bbox"][2], q["descent_stop_c"]["bbox"][5]
    pad = C.poly(post_pts(x), z0, z1)
    cbd, cbh = g("descent.pad_cbore")
    tools = [C.zcyl(s, t, g("descent.pad_bolts")[1] / 2, z0 - 1, z1 + 1) for s, t in pad_bolt_pts(x)]
    tools += [C.zcyl(s, t, cbd / 2, z1 - cbh, z1 + 1) for s, t in pad_bolt_pts(x)]      # head counterbore D11 x 6.5 (O5, R3)
    return C.solid(C.place(C.cut(pad, tools), x))


def build_screw(p, x):
    d = dims(p)
    q = d["q"]
    z_end = q["screw_end_a"]["bbox"][2]          # 1112.99
    zt = z_end + d["bar"]                         # 1944.55
    an0, an1 = d["an_z"]
    gz0 = q["guide_a"]["bbox"][2] + d["pdz"]
    segs = [(d["end_d"], z_end, an0), (d["jd"], an0, an1), (d["nom"], an1, gz0), (d["jd"], gz0, zt)]
    sh = C.fuse([C.zcyl(d["rj"], 0, dd / 2, a, b) for dd, a, b in segs])
    return C.solid(C.place(sh, x))


def build_motor(p, x):
    d = dims(p)
    a = d["face"] / 2
    rj = d["rj"]
    z1 = d["face_z"]
    z0 = z1 - d["mlen"]
    body = C.box(rj - a, rj + a, -a, a, z0, z1)
    ch = []
    for ds in (-1, 1):                            # 45 deg corner chamfers 4.0 (catalogue body)
        for dt in (-1, 1):
            c = C.poly([(rj + ds * a, dt * (a - 4.0)), (rj + ds * a, dt * a), (rj + ds * (a - 4.0), dt * a)], z0 - 1, z1 + 1)
            ch.append(c)
    body = C.cut(body, ch)
    body = C.fuse([body, C.zcyl(rj, 0, d["pilot"][0] / 2, z1 - 0.01, z1 + d["pilot"][1]), C.zcyl(rj, 0, d["shaft"][0] / 2, z1, z1 + d["shaft"][1])])
    tools = [C.zcyl(rj + ds * d["m3"] / 2, dt * d["m3"] / 2, 2.5 / 2, z1 - 4.5, z1 + 0.01) for ds in (-1, 1) for dt in (-1, 1)]
    return C.solid(C.place(C.cut(body, tools), x))


def keepout(p, x):
    """motor_keepout_<x>: 42.3 square from the mounting face down liftmotor.rear_keepout (W11 probe solid, not a part)."""
    g = lambda k: L.G(p, k)
    d = dims(p)
    a = d["face"] / 2
    z1 = d["face_z"]
    return C.solid(C.place(C.box(d["rj"] - a, d["rj"] + a, -a, a, z1 - g("liftmotor.rear_keepout"), z1), x))


def export(p=None):
    p = p or L.params()
    g = lambda k: L.G(p, k)
    anc = {x: build_anchor(p, x) for x in "abc"}
    L.export_part("anchor_block", [(f"anchor_block_{x}", anc[x][0]) for x in "abc"] + [(f"anchor_cover_{x}", anc[x][1]) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined 6061", "material": "aluminium",
        "features": ["block 56 x 42 x 23 (z_S 1123.99 to 1146.99): D26 seat 16 deep for the 7000 back-to-back pair, D20 outer-race shoulder bore, locknut below",
                     "motor: 4 x M3 tapped (D2.5) 8 deep on the 31.0 square in the underside, standoffs 36 (pilot unseated, beam coupling takes the offset)",
                     "carrier: 4 x M4 tapped (D3.3) 13 deep in the flank at s 205 +- 23.5, z_S 1128.99 / 1141.99",
                     "cover 56 x 42 x 7: D16 bore on the upper outer race, 4 x D4.5 at s 205 +- 15, t +- 14 into M4 tapped (D3.3) 10 in the block"]})
    L.export_part("loadcell_carrier", [(f"loadcell_carrier_{x}", build_carrier(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined steel", "material": "steel",
        "features": ["web s 177 to 233, |t| 23 to 33, z_S 1093.99 to 1146.99; pad |t| 21 to 23 on the block flank; foot s 174 to 226, |t| 23 to 62, 10 thick",
                     "4 x D4.5 through pad and web (M4 x 20 DIN 7984 into the block)", "2 x D6.6 in the foot on the cell centre (M6 into the cell free end)"]})
    L.export_part("loadcell_seat", [(f"loadcell_seat_{x}", build_seat(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined steel L", "material": "steel",
        "features": ["leg s 288 to 320, |t| 30 to 50, z_S 969.99 to 1039.99; shelf z_S 1039.99 to 1059.99 to s 320, |t| 64",
                     "2 x M8 tapped (D6.8) through the leg at s 311, z_S 984.99 / 1044.99 (clamp bolts from the far flank through the hollow 30-6060; no spacer sleeve fits the section, clamp torque limited to 10 N m)",
                     "2 x D6.6 in the shelf at s 308 / 295 on the cell centre (cell fixed end, M6 from below)"]})
    L.export_part("top_guide", [(f"top_guide_{x}", build_top_guide(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined 6061", "material": "aluminium",
        "features": ["guide cap on the tower head, s 180 to 281, z_S 1902.55 to 1949.71; |t| 25 at the screw, 30 over the head",
                     "6000-2RS seat D26 x 8, mid-plane z_S 1929.55; D28 relief above; D18 through below",
                     "underside is the stop face z_S 1902.55 (top_guide.stop_face_z): the Dold EBFM14x3 body top lands on it at top_stop",
                     "4 x D6.6 M6 clearance at s 255 / 276, t +-15 into the tower head inserts", "2 x M2.5 tapped for the home switch on 8.3 standoffs; trip on the top-bracket washer plate"]})
    L.export_part("descent_arm", [(f"descent_arm_{x}", build_descent_arm(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "steel plate 20, sawn and drilled, bolted to the column", "material": "steel",
        "features": ["one 20 thick plate: bar |t| 70.96 to 110.96 from s 173.76 to 272, block |t| 30 to 62.5 at s 288 to 330 on the column side face, relieved to |t| 33 over s 275.5 to 288 (10.5 to the stabilizer rail), tie |t| 62 to 108 from s 263 to 330; D18 head pockets from t 112 to 80",
                     "post 40 x 15 x 96.86 at the pad azimuth (176 / 4 / 296), top z_S 1232.39",
                     "2 x D9 through the block along t at s 286.5 / 316.5, z_S 1125.53 (M8 10.9 through the column ribs, head in the D18 pocket at t 80, nut on the far flank)",
                     "post top 2 x M6 tapped (D5.0) 12 deep for the pad",
                     "post 40 x 15 on the bar, one piece (cut from plate, no weld)"]})
    L.export_part("descent_pad", [(f"descent_pad_{x}", build_pad(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined steel", "material": "steel",
        "features": ["40 x 15 x 12, top face z_S 1244.39", "2 x D6.6 (M6 into the post), counterbored D11 x 6.5: heads 0.5 below the contact face", "shims from descent.shim_set under the pad, faces coplanar to 0.05"]})
    L.export_part("jackscrew", [(f"jackscrew_{x}", build_screw(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "bought Tr14x3 bar, ends turned", "material": "steel",
        "features": ["bar 836.72: D8 x 11 into the coupling, D10 journal through the anchor pair (locknut M10x0.75), Tr14x3 drawn as its D14 major "
                     "cylinder to the guide, D10 top journal 30 through the 6000-2RS"]})
    L.export_part("liftmotor", [(f"liftmotor_{x}", build_motor(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "bought NEMA 17 (frame DECLARED, body length open)", "material": "bought",
        "mass_kg": {f"liftmotor_{x}": g("liftmotor.mass") for x in "abc"},
        "features": ["17HS19-2004S1: face 42.3 (chamfered corners), body 48, pilot D22 x 2, shaft D5 x 24, 4 x M3 (D2.5) 4.5 deep on 31.0",
                     "mounting face z_S %.2f; rear keep-out 95 behind the face (probe solid motor_keepout_<x>)" % dims(p)["face_z"]]})
    L.export_part("motor_keepout", [(f"motor_keepout_{x}", keepout(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "keep-out prism (not a part)", "material": "none",
        "features": ["42.3 square from the motor mounting face down liftmotor.rear_keepout 95"]})


if __name__ in ("__main__", "lift_stack"):
    export()
