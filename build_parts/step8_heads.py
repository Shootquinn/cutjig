"""Step 8.6 production (O7): fastener heads, nuts and washer stacks as solids, so the probe and W2 see head clashes.
Cylinder proxies at the standard head size (ISO 4762 dk x k, DIN 7984 low head, ISO 4032 nut as its across-corners cylinder), placed from the
build modules' own joint geometry (column frame s radial, t tangential, z_S). Two parts: fastener_heads (static) and fastener_heads_mov (ride
with the ring group). Each instance lists its seats: the parts it bears on or passes through; contact with a seat is the joint, anything else a
clash. Run through step8_build.py. Material "none" (mass counted in the parts' BOM lines, not here)."""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

ISO4762 = {4: (7.0, 4.0), 5: (8.5, 5.0), 6: (10.0, 6.0), 8: (13.0, 8.0)}     # dk, k (DECLARED, ISO 4762)
DIN7984_M4 = (7.0, 2.8)                                                     # dk, k (DECLARED, DIN 7984)
NUT_M8 = (14.38, 6.8)                                                       # ISO 4032 M8: e min 14.38, m 6.8 (DECLARED)
NUT_M12F = (20.88, 7.0)                                                     # M12x1.5 thin nut, e for AF 19 (catalogue class, ASSUMED)
ISO7379_D5 = (8.0, 3.5)                                                     # shoulder screw d1 5 (M4): head d2 8, k 3.5 (catalogue class, ASSUMED)


def _mod(name):
    spec = importlib.util.spec_from_file_location("heads_" + name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def heads(p):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    D = g("jig.datum_a_above_floor")
    ls, rg, rb = _mod("lift_stack"), _mod("ring"), _mod("ring_brackets")
    st, mov = [], []

    def add(lst, iid, sh, seats):
        lst.append((iid, C.solid(sh), seats))

    ring_z0 = q["ring"]["bbox"][2]
    ring_t = g("ring.thickness")
    stab_z0 = q["stabilizer_ring"]["bbox"][2]
    stab_t = g("stabilizer.ring_thickness")
    zc_col = g("frame_upper.column_top_z") + D
    zt_tower = g("top_guide.stop_face_z") + D
    gz1 = q["guide_a"]["bbox"][5] + L.park_dz(p)
    R = g("frame_upper.radius")
    dk10, k10 = 13.0, 8.0                                                       # ISO 4762 M8 (DECLARED); names kept from the M10 cleat
    for x in "abc":
        col = f"column_{x}"
        sa = C.SIDE_ARM[x]
        # cleat block: 4 x M8 ISO 4762 heads (dk 13, k 8) on the block outboard face t 62.5 to 70.5, nuts on the far flank of the column behind a washer (Step 8.6.5, B3)
        for j, (s_, z_) in enumerate(zip(g("descent.cleat_bolt_s"), [zz + D for zz in g("descent.cleat_bolt_z")])):
            add(st, f"head_cleat_{x}_{j}", C.place(C.tcyl(sa * 62.5, sa * (62.5 + k10), s_, z_, dk10 / 2), x), [f"cleat_block_{x}"])
            ts, wst, lst = g("descent.cleat_strip")                                  # spreader strip t thick on the far flank, then washer D16 x 1.6 and the nut (Step 8.6 Designer FIX 2)
            stack = C.fuse([C.tcyl(-sa * (30.0 + ts), -sa * (30.0 + ts + 1.6), s_, z_, 8.0),
                            C.tcyl(-sa * (30.0 + ts + 1.6), -sa * (30.0 + ts + 1.6 + 6.8), s_, z_, 14.4 / 2)])
            add(st, f"nut_cleat_{x}_{j}", C.place(stack, x), [col, f"nut_cleat_strip_{x}"])
        bzs = [zz + D for zz in g("descent.cleat_bolt_z")]
        zm_ = (min(bzs) + max(bzs)) / 2.0
        strip = C.tbox(g("descent.cleat_bolt_s")[0] - wst / 2.0, g("descent.cleat_bolt_s")[0] + wst / 2.0, -sa, 30.0, 30.0 + ts, zm_ - lst / 2.0, zm_ + lst / 2.0)
        strip = C.cut(strip, [C.tcyl(-sa * 29.0, -sa * (31.0 + ts), s_, z_, 9.0 / 2) for s_, z_ in zip(g("descent.cleat_bolt_s"), bzs)])
        add(st, f"nut_cleat_strip_{x}", C.place(strip, x), [col] + [f"nut_cleat_{x}_{j}" for j in range(4)])
        dk, k = ISO4762[8]
        # guide cap: M6 heads on the cap top
        dk6, k6 = ISO4762[6]
        import tower_cfg as TC
        for j, (s_, t_) in enumerate([(s_, t_) for s_ in TC.CAP_S for t_ in (-TC.CAP_T, TC.CAP_T)]):
            add(st, f"head_topguide_{x}_{j}", C.place(C.zcyl(s_, t_, dk6 / 2, gz1, gz1 + k6), x), [f"top_guide_{x}", f"frame_upper_{x}"])
        # tower: 2 x M6 heads on the outer wall (T-nut bolts), M8 rod nut in the pocket under the cap
        for j, t_ in enumerate((-TC.CAP_T, TC.CAP_T)):
            add(st, f"head_tower_{x}_{j}", C.place(C.scyl(R + 30.0 + 14.0, R + 30.0 + 14.0 + k6, t_, zc_col - g("tower.skirt")[0] / 2.0, dk6 / 2), x), [f"tower_{x}"])
        add(st, f"head_tower_{x}_2", C.place(C.zcyl(R, 0.0, NUT_M8[0] / 2, zt_tower - 8.0, zt_tower - 8.0 + NUT_M8[1]), x), [f"tower_{x}", f"frame_upper_{x}"])
        # load-cell seat clamp: M8 heads on the far flank
        sg = C.SIDE_SEAT[x]
        tss, wss, lss = g("loadcell.clamp_strip")                                   # spreader strip on the far flank under the 2 clamp heads (Step 8.6 Designer FIX 2)
        zcs = [z + D for z in g("loadcell.clamp_bolt_z")]
        for j, z in enumerate(g("loadcell.clamp_bolt_z")):
            add(st, f"head_seat_{x}_{j}", C.place(C.tcyl(-sg * (30.0 + tss), -sg * (30.0 + tss + k), g("loadcell.clamp_bolt_s"), z + D, dk / 2), x),
                [col, f"loadcell_clamp_low_{x}", f"loadcell_clamp_{x}", f"head_seat_strip_{x}"])
        cs = g("loadcell.clamp_bolt_s")
        sstrip = C.tbox(cs - wss / 2.0, cs + wss / 2.0, -sg, 30.0, 30.0 + tss, sum(zcs) / 2.0 - lss / 2.0, sum(zcs) / 2.0 + lss / 2.0)
        sstrip = C.cut(sstrip, [C.tcyl(-sg * 29.0, -sg * (31.0 + tss), cs, z_, 9.0 / 2) for z_ in zcs])
        add(st, f"head_seat_strip_{x}", C.place(sstrip, x), [col, f"head_seat_{x}_0", f"head_seat_{x}_1"])
        # descent pad: M6 heads in the D11 x 6.5 counterbore, 0.5 below the contact face (O5)
        z1 = q["descent_stop_c"]["bbox"][5]
        for j, (s, t) in enumerate(ls.pad_bolt_pts(x)):
            add(st, f"head_pad_{x}_{j}", C.place(C.zcyl(s, t, dk6 / 2, z1 - 0.5 - k6, z1 - 0.5), x), [f"descent_pad_{x}", f"descent_stop_{x}", "descent_stop"])
        # descent post joint: 2 x M6 ISO 4762 heads under the arm plate, bolts from below into the post bottom taps (Step 8.7, DN 63 (l))
        za = g("descent.arm_z") + D
        for j, (s, t) in enumerate(ls.pad_bolt_pts(x)):
            add(st, f"head_post_{x}_{j}", C.place(C.zcyl(s, t, dk6 / 2, za - k6, za), x), [f"descent_arm_{x}", f"descent_post_{x}"])
        # top bracket: DIN 7984 M4 on the washer plate at the inboard flange face s 243; bottom bracket: ISO 4762 M4, same face
        bp = g("guide.block_bolt_pattern")[0]
        zc_t = (q[f"carriage_{x}"]["bbox"][2] + q[f"carriage_{x}"]["bbox"][5]) / 2.0
        zc_b = stab_z0 + stab_t + g("guide.stab_stand_offset")
        fs = rb.FACE_S - g("printed.flange_thickness")
        for j, (t, dz) in enumerate([(a_, b_) for a_ in (-bp / 2, bp / 2) for b_ in (-bp / 2, bp / 2)]):
            add(mov, f"head_topbracket_{x}_{j}", C.place(C.scyl(fs - DIN7984_M4[1], fs, rb.T_TOP + t, zc_t + dz, DIN7984_M4[0] / 2), x), [f"top_bracket_{x}", f"carriage_{x}"])
            add(mov, f"head_botbracket_{x}_{j}", C.place(C.scyl(fs - ISO4762[4][1], fs, rb.T_BOT + t, zc_b + dz, ISO4762[4][0] / 2), x), [f"bottom_bracket_{x}"])
        # ring: top-bracket M5 heads on 3 washer plates on the ring top; stabilizer: bottom-bracket M5 heads under the ring (bolts from below into the arm inserts)
        dk5, k5 = ISO4762[5]
        zr = ring_z0 + ring_t + 3.0
        for j, (s, t) in enumerate([(s_, sg_ * t_) for s_, t_ in C.TOP_FOOT_ST for sg_ in (-1, 1)]):
            add(mov, f"head_ringbracket_{x}_{j}", C.place(C.zcyl(s, t, dk5 / 2, zr, zr + k5), x), ["drill_ring"])
        for j, (s, t) in enumerate(C.BOT_FOOT_ST):
            add(mov, f"head_stabbracket_{x}_{j}", C.place(C.zcyl(s, C.ARM_SIDE[x] * t, dk5 / 2, stab_z0 - k5, stab_z0), x), ["stabilizer_ring"])
        # nut shoulder screws: ISO 7379 d 5 heads under the Dold flange (O3)
        dr = rg.dims(p)
        zf = ring_z0 - g("jackscrew.nut_flange_thickness")
        for j, (s, t) in enumerate(rg.nut_screw_points(dr, x)):
            add(mov, f"head_nutscrew_{x}_{j}", C.place(C.zcyl(s, t, ISO7379_D5[0] / 2, zf - ISO7379_D5[1], zf), x), ["drill_ring", f"nut_{x}", f"nut_housing_{x}"])
        # roller stud nut on the carrier shoulder (O5)
        zc = stab_z0 + stab_t + g("stabilizer.carrier_thickness") + g("stabilizer.carrier_boss")[1]
        add(mov, f"nut_rollerstud_{x}", C.place(C.zcyl(g("stabilizer.stud_r"), 0.0, NUT_M12F[0] / 2, zc, zc + NUT_M12F[1]), x), [f"roller_carrier_{x}", f"roller_stud_{x}"])
    # PVC link sockets: M5 heads on the drill ring top and under the stabilizer ring (bolts into the socket inserts)
    dk5, k5 = ISO4762[5]
    for th in g("link.angle"):
        for j, (s_, t_) in enumerate(C.LINK_BOLT_ST):
            w = C.to_world_xy(th, s_, t_)
            add(mov, f"head_linksocket_{int(th)}_top_{j}", _at(C.zcyl(0, 0, dk5 / 2, ring_z0 + ring_t, ring_z0 + ring_t + k5), w), ["drill_ring", f"link_socket_{int(th)}_top"])
            add(mov, f"head_linksocket_{int(th)}_bot_{j}", _at(C.zcyl(0, 0, dk5 / 2, stab_z0 - k5, stab_z0), w), ["stabilizer_ring", f"link_socket_{int(th)}_bot"])
    # stand flange: 4 x M6 heads on ISO 7093-1 washers (8.5), head bottom z_S 96.65 (stand.bolt_length source)
    for j, (xx, yy) in enumerate(g("base.stand_node_bolts")):
        add(st, f"head_stand_{j}", _at(C.zcyl(0, 0, ISO4762[6][0] / 2, 96.65, 96.65 + ISO4762[6][1]), (xx, yy)), ["stand_receiver", "receiver"])
    return st, mov


def _at(sh, c):
    s2 = sh.copy()
    s2.translate(C.V(c[0], c[1], 0))
    return s2


def export(p=None):
    p = p or L.params()
    st, mov = heads(p)
    for pid, lst, moves in (("fastener_heads", st, False), ("fastener_heads_mov", mov, True)):
        L.export_part(pid, [(i, s) for i, s, _ in lst], {
            "module": "build_parts/step8_heads.py", "make": "bought fasteners (proxies at the standard head size)", "material": "none", "moves": moves,
            "seats": {i: se for i, _, se in lst},
            "features": ["ISO 4762 heads dk x k, DIN 7984 M4 low heads, ISO 4032 M8 nuts as e-diameter cylinders, ISO 7379 d 5 heads, M12x1.5 thin nut, "
                         "DIN 6319 stacks; %d instances" % len(lst)]})


if __name__ in ("__main__", "step8_heads"):
    export()
