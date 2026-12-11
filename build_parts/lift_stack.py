"""Step 8.6 lift stack per column: anchor block and cover (6061), load-cell carrier (steel), load-cell seat (steel L), top guide (M-4, 6061: guide
block, column bracket, stop face and home-switch tab in one body), descent arm (M-5: 20 plate with the tongue, DN 63 (l)), descent post (sawn 40 x 15 flat bolted to the plate), cleat block, descent pad,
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
    adz = g("jackscrew.anchor_z") + D + g("jackscrew.anchor_allowance") - an[5]      # anchor stack offset from Quinn's drawing: -guide.capture_margin 5 (Step 8.75 S-4, DN 63 (o))
    return {"pdz": L.park_dz(p), "D": D, "rj": rj, "q": q, "adz": adz, "an_z": (an[2] + adz, an[5] + adz), "brg_od": g("jackscrew.anchor_bearing_od"), "brg_w": g("jackscrew.anchor_bearing_width"),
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
    # DN 63 (r): the foot sits on the cell top again (Quinn's foot box, no adz); the wall is flush with the anchor block top (ba top + adz) and the pad stays on the block,
    # so the four M4 holes stay at loadcell.carrier_bolt_z (coaxial with the block taps) and sit 30 / 43 over the carrier bottom (35 / 48 before S-4)
    zw0, zw1 = ba[2], ba[5] + d["adz"]
    hw = d["aw"] / 2
    rj = d["rj"]
    web = C.tbox(177.0, 233.0, sg, 23.0, 33.0, zw0, zw1)
    pad = C.tbox(177.0, 233.0, sg, hw, 23.0, d["an_z"][0], d["an_z"][1] - 7.0)
    sh = L.G(p, "loadcell.cell_shift")["abc".index(x)]                 # outboard shift of the cell (Step 8.6.5, B2 as built)
    foot = C.tbox(174.0, 226.0, sg, 23.0, 62.0 + sh, lf[2], lf[5])
    body = C.fuse([web, pad, foot])
    tools = []
    for ds in (-1, 1):
        for z in d["cb_z"]:
            tools.append(C.tcyl(sg * (hw - 1), sg * 34.0, rj + ds * d["cb_s"], z, 4.5 / 2))
    for s in (202.0, 215.0):                    # M6 into the cell free end, 12 and 25 from the cell end s 190, on the cell centre t 47
        tools.append(C.zcyl(s, sg * (47.0 + sh), 6.6 / 2, lf[2] - 1, lf[5] + 1))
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
    sh = g("loadcell.cell_shift")["abc".index(x)]                         # outboard shift of the cell (Step 8.6.5, B2 as built)
    shelf_b = C.tbox(ss[0], ss[1], sg, lt[1] - 0.5, st[1] + sh, zs0, zs1)
    body = C.fuse([leg, shelf_a, shelf_b])
    tools = []
    for z in [z + D for z in g("loadcell.clamp_bolt_z")]:
        tools.append(C.tcyl(sg * (lt[0] - 1), sg * (lt[1] + 1), g("loadcell.clamp_bolt_s"), z, 6.8 / 2))   # M8 tapped through the leg
    for s in (ss[1] - 12.0, ss[1] - 25.0):      # cell fixed-end M6 from below, 12 and 25 from the cell end s 320
        tools.append(C.zcyl(s, sg * (47.0 + sh), 6.6 / 2, zs0 - 1, zs1 + 1))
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
    r_b, r_s, r_r = g("jackscrew.stop_plate_bore") / 2, bod / 2, bod / 2 + 1.0
    void = L.revolve([(0.0, sz0 - 1), (r_b, sz0 - 1), (r_b, zb - bw / 2), (r_s, zb - bw / 2), (r_s, zb + bw / 2), (r_r, zb + bw / 2), (r_r, gz1 + 1), (0.0, gz1 + 1)])
    void.translate(C.V(rj, 0.0, 0.0))                                                              # one stepped revolve: D18 bore, D26 seat, D28 relief above the seat; no tool starts inside a neighbour
    tools = [void]
    cb = g("tower.cap_bolts")
    import tower_cfg as TC
    for s in TC.CAP_S:
        for t in (-TC.CAP_T, TC.CAP_T):
            tools.append(C.zcyl(s, t, cb[1] / 2, sz0 - 1, gz1 + 1))
    for s in (191.0, 202.0):                    # 2 x M2.5 tapped (D2.1) 8 deep into the switch face for the switch on 8.3 standoffs
        tools.append(C.tcyl(sw * (20.8 - 8.0), sw * (20.8 + 1.0), s, 1908.0 + d["pdz"], 2.1 / 2))
    sh = env_clip(C.place(C.cut(blk, tools), "b"), "b", d["q"], g("frame_upper.radius") - 290.0)   # DN 63 (z): leg b's part, clipped to leg b's layout boxes ...
    if x != "b":                                                                                    # ... rotated onto a and c (a world-axis clip box is not rotation invariant)
        sh = sh.copy()
        sh.rotate(C.V(0, 0, 0), C.V(0, 0, 1), C.COL[x] - C.COL["b"])
    return C.solid(sh)


def env_clip(sh, x, q, dr):
    """Planar clip of a placed part to the layout envelope (union of Quinn's guide, bracket-guide, stop-sleeve and home-switch boxes, grown outward by the
    column shift dr as the suite does): one saw cut on the inboard switch-side corner of the cap (Step 8.6.4)."""
    ids = [f"guide_{x}", f"bracket_guide_{x}", f"stop_sleeve_{x}", f"home_switch_{x}"]
    bb = [min(q[i]["bbox"][k] for i in ids) for k in range(3)] + [max(q[i]["bbox"][k] for i in ids) for k in range(3, 6)]
    c, s_ = math.cos(math.radians(C.COL[x])), math.sin(math.radians(C.COL[x]))
    bb = [bb[0] - dr * max(-c, 0.0), bb[1] - dr * max(-s_, 0.0), bb[2], bb[3] + dr * max(c, 0.0), bb[4] + dr * max(s_, 0.0), bb[5]]
    m = 0.0                                                          # faces on Quinn's boxes: no margin wedge, no sliver (Loftsman F-1)
    return sh.common(C.box(bb[0] + m, bb[3] - m, bb[1] + m, bb[4] - m, bb[2] - 1000.0, bb[5] + 1000.0)).removeSplitter()


def post_pts(x):
    sa = C.SIDE_ARM[x]
    return [(s, sa * t) for s, t in POST_QUINN]


def build_descent_arm(p, x):
    """One 20 thick plate (saw, drill press, file): arm bar from the post, the tie, and a tongue (t 45 to 62.5) that drops into the pocket of the 110 tall steel cleat
    block (build_cleat_block); one D6.6 keeper hole through the tongue. The plate no longer carries the column bolts (Step 8.6.5, B3, Design Note 63 (i))."""
    g = lambda k: L.G(p, k)
    d = dims(p)
    sa = C.SIDE_ARM[x]
    z0 = g("descent.arm_z") + d["D"]
    z1 = z0 + g("frame_upper.descent_arm_thickness")
    q = d["q"]
    R = g("frame_upper.radius")
    ch, pw, pdp, s_blk, keeper = g("descent.cleat_block")
    s_end = R + ARM_END                                              # s 330: suite W3 envelope (Quinn's arm box s 310 grown by R 311 - 290 = 21, less 1)
    bar = C.tbox(173.76, 272.0, sa, 70.96, 110.96, z0, z1)
    tie = C.tbox(263.0, s_end, sa, 62.0, 108.0, z0, z1)
    tongue = C.tbox(s_blk, s_end, sa, BLOCK_T1 - pdp, BLOCK_T1 + 0.5, z0, z1)       # t 45 to 63.0 (0.5 overlap with the tie), s from the block start
    body = C.fuse([bar, tie, tongue])
    tools = [C.zcyl(keeper_s(p), sa * (BLOCK_T1 - pdp / 2.0), keeper[0] / 2.0, z0 - 1, z1 + 1)]
    pb = g("descent.post_bolts")
    for (s, t) in pad_bolt_pts(x):
        tools.append(C.zcyl(s, t, pb[2] / 2.0, z0 - 1, z1 + 1))       # D6.6 through the plate under each post joint bolt (Step 8.7)
    return C.solid(C.place(C.cut(body, tools), x))


def build_descent_post(p, x):
    """Post: saw-cut 40 x 15 flat bar (descent.post_stock), square ends, standing on the plate top and ending at the pad seat (Quinn's descent_stop_post top, z_S 1232.39).
    Plan = POST_QUINN. 2 x M6 tapped (D5.0) 14 deep in the bottom for the joint bolts from under the plate, 2 x M6 tapped 12 deep in the top for the pad (Step 8.7, DN 63 (l))."""
    g = lambda k: L.G(p, k)
    d = dims(p)
    z1 = g("descent.arm_z") + d["D"] + g("frame_upper.descent_arm_thickness")     # plate top
    zp1 = d["q"]["descent_stop_post_c"]["bbox"][5]                               # post top 1232.39
    pb = g("descent.post_bolts")
    post = C.poly(post_pts(x), z1, zp1)
    tools = []
    for (s, t) in pad_bolt_pts(x):
        tools.append(C.zcyl(s, t, pb[1] / 2.0, z1 - 1, z1 + pb[4]))        # joint taps from the bottom
        tools.append(C.zcyl(s, t, 5.0 / 2, zp1 - 12.0, zp1 + 1))           # pad taps from the top
    return C.solid(C.place(C.cut(post, tools), x))


BLOCK_T0, BLOCK_T1 = 30.0, 62.5      # cleat block |t| from the column side face to 62.5 (the old plate block footprint)


def keeper_s(p):
    return L.G(p, "descent.cleat_block")[3] + 9.0       # s 297: 14 from the bolt line at s 311


def build_cleat_block(p, x):
    """110 tall steel cleat block (saw, mill, drill press): s 288 to 330, |t| 30 to 62.5 on the column side face, z_S 1096 to 1206 (10 beyond the end bolts; arm plate pocket z_S 1115.33 to 1135.73). 4 x D9 through along t at the 2 x 2 bolt pattern (s 294.5 / 322.5, z pitch 40); an open pocket in the outboard face
    (20.2 wide in z at the arm plate, 17.5 deep in t, full s length) takes the arm plate tongue; M6 keeper from the top through the tongue into the lower half
    (D6.6 above, D5.0 tapped 18 deep below). Step 8.6.5, Design Note 63 (i), B3."""
    g = lambda k: L.G(p, k)
    d = dims(p)
    sa = C.SIDE_ARM[x]
    zp = g("descent.arm_z") + d["D"] + g("frame_upper.descent_arm_thickness") / 2.0     # arm plate mid-thickness
    bz = [z + d["D"] for z in g("descent.cleat_bolt_z")]
    zm = sum(bz) / len(bz)
    ch, pw, pdp, s_blk, keeper = g("descent.cleat_block")
    s_end = g("frame_upper.radius") + ARM_END
    za = min(bz) - (ch - (max(bz) - min(bz))) / 2.0                         # equal edge distance under the lowest and over the highest bolt
    zb = za + ch
    body = C.tbox(s_blk, s_end, sa, BLOCK_T0, BLOCK_T1, za, zb)
    cb = g("descent.cleat_bolts")
    tools = [C.tbox(s_blk - 1.0, s_end + 1.0, sa, BLOCK_T1 - pdp, BLOCK_T1 + 1.0, zp - pw / 2.0, zp + pw / 2.0)]
    tools += [C.tcyl(sa * (BLOCK_T0 - 1.0), sa * (BLOCK_T1 + 1.0), s, z, cb[2] / 2.0) for s, z in zip(g("descent.cleat_bolt_s"), bz)]
    ks, kt = keeper_s(p), sa * (BLOCK_T1 - pdp / 2.0)
    tools.append(C.zcyl(ks, kt, keeper[0] / 2.0, zp, zb + 1.0))                              # D6.6 clearance from the top face down to the pocket and through the tongue
    tools.append(C.zcyl(ks, kt, keeper[1] / 2.0, zp - pw / 2.0 - keeper[2], zp - pw / 2.0 + 1.0))   # D5.0 tap drill 18 deep in the lower half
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
    z_end = q["screw_end_a"]["bbox"][2] + d["adz"]          # 1107.99 (Quinn 1112.99, anchor stack 5 lower)
    zt = z_end + d["bar"]                                   # 1949.71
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
    dn = dims(p)
    za0, za1, zc0, zc1 = dn["an_z"][0], dn["an_z"][1] - 7.0, min(dn["cb_z"]), max(dn["cb_z"])     # block bottom and top (cover 7 above), carrier tap heights
    L.export_part("anchor_block", [(f"anchor_block_{x}", anc[x][0]) for x in "abc"] + [(f"anchor_cover_{x}", anc[x][1]) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined 6061", "material": "aluminium",
        "features": ["block 56 x 42 x 23 (z_S %.2f to %.2f): D26 seat 16 deep for the 7000 back-to-back pair, D20 outer-race shoulder bore, locknut below" % (za0, za1),
                     "motor: 4 x M3 tapped (D2.5) 8 deep on the 31.0 square in the underside, standoffs 36 (pilot unseated, beam coupling takes the offset)",
                     "carrier: 4 x M4 tapped (D3.3) 13 deep in the flank at s 205 +- 23.5, z_S %.2f / %.2f" % (zc0, zc1),
                     "cover 56 x 42 x 7: D16 bore on the upper outer race, 4 x D4.5 at s 205 +- 15, t +- 14 into M4 tapped (D3.3) 10 in the block"]})
    L.export_part("loadcell_carrier", [(f"loadcell_carrier_{x}", build_carrier(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined steel", "material": "steel",
        "features": ["web s 177 to 233, |t| 23 to 33, z_S 1093.99 (on the cell top) to 1141.99 (flush with the block top); pad |t| 21 to 23 on the block flank, z_S 1118.99 to 1141.99; foot s 174 to 226, |t| 23 to 62 (+ loadcell.cell_shift 41: to 103), 10 thick",
                     "4 x D4.5 through pad and web (M4 x 20 DIN 7984 into the block)", "2 x D6.6 in the foot on the cell centre (M6 into the cell free end)"]})
    L.export_part("loadcell_seat", [(f"loadcell_seat_{x}", build_seat(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined steel L", "material": "steel",
        "features": ["leg s 288 to 320, |t| 30 to 50, z_S 969.99 to 1039.99; shelf z_S 1039.99 to 1059.99 to s 320, |t| 64",
                     "2 x M8 tapped (D6.8) through the leg at s 311, z_S 984.99 / 1044.99 (clamp bolts from the far flank through the hollow 30-6060; no spacer sleeve fits the section, clamp torque snug, 2 N m, under a 25 x 3 x 90 spreader strip)",
                     "2 x D6.6 in the shelf at s 308 / 295 on the cell centre (cell fixed end, M6 from below)"]})
    L.export_part("top_guide", [(f"top_guide_{x}", build_top_guide(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "machined 6061", "material": "aluminium",
        "features": ["guide cap on the tower head, s 180 to 281, z_S 1902.55 to 1949.71; |t| 25 at the screw, 30 over the head",
                     "6000-2RS seat D26 x 8, mid-plane z_S 1934.71 (jackscrew.guide_bearing_z 1853.66 + datum 81.05); D28 relief above; D18 through below",
                     "underside is the stop face z_S 1902.55 (top_guide.stop_face_z): the Dold EBFM14x3 body top lands on it at top_stop",
                     "4 x D6.6 M6 clearance at s 255 / 276, t +-15 into the tower head inserts", "2 x M2.5 tapped (D2.1, no insert in aluminium) for the home switch on 8.3 standoffs; trip on the top-bracket washer plate"]})
    L.export_part("descent_arm", [(f"descent_arm_{x}", build_descent_arm(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "steel plate 20, sawn and drilled, tongue in the cleat block pocket", "material": "steel",
        "features": ["one 20 thick plate: bar |t| 70.96 to 110.96 from s 173.76 to 272, tie |t| 62 to 108 from s 263 to 330, tongue |t| 45 to 62.5 over s 288 to 330 (drops into the cleat block pocket)",
                     "1 x D6.6 keeper hole along z through the tongue at s 297, |t| 53.75 (M6 x 100 into the cleat block)",
                     "2 x D6.6 through the plate at the pad bolt points (post joint bolts M6 from under the plate, DN 63 (l))",
                     "the post is a separate part (descent_post); the column bolts moved to the cleat block (DN 63 (i))"]})
    L.export_part("descent_post", [(f"descent_post_{x}", build_descent_post(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "sawn 40 x 15 S235 flat bar, square ends, 4 tapped holes, bolted to the arm plate", "material": "steel",
        "features": ["40 x 15 x 96.86 at the pad azimuth (124 / 4 / 244, DN 63 (z)), bottom on the plate top, top z_S 1232.39",
                     "bottom 2 x M6 tapped (D5.0) 14 deep for the joint bolts from under the plate", "top 2 x M6 tapped (D5.0) 12 deep for the pad"]})
    L.export_part("cleat_block", [(f"cleat_block_{x}", build_cleat_block(p, x)) for x in "abc"], {
        "module": "build_parts/lift_stack.py", "make": "steel block 110 tall, sawn and milled, bolted through the column", "material": "steel",
        "features": ["block s 288 to 330, |t| 30 to 62.5, 110 tall z_S 1096 to 1206",
                     "4 x D9 through along t on one line at s 311.0, z_S 1106 / 1146 / 1176 / 1196: M8 10.9 x 110 through the column, heads on the block outboard face, nuts on the far flank behind a D16 washer on a 25 x 3 x 110 spreader strip (M8 x 110, 6.1 thread past the nut)",
                     "open pocket 20.2 (z) x 17.5 (t) in the outboard face over the full s length for the arm plate tongue",
                     "keeper: D6.6 from the top face, D5.0 tap drill 18 deep in the lower half (M6 x 100 through the tongue, tap floor 108.6 below the block top)"]})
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
        "module": "build_parts/lift_stack.py", "make": "keep-out prism (not a part)", "material": "none", "not_a_part": True,
        "features": ["42.3 square from the motor mounting face down liftmotor.rear_keepout 95"]})


if __name__ in ("__main__", "lift_stack"):
    export()
