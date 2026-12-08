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
    ls, fu, rg = _mod("lift_stack"), _mod("frame_upper"), _mod("ring")
    st, mov = [], []

    def add(lst, iid, sh, seats):
        lst.append((iid, C.solid(sh), seats))

    ring_z0 = q["ring"]["bbox"][2]
    ring_t = g("ring.thickness")
    stab_z0 = q["stabilizer_ring"]["bbox"][2]
    stab_t = g("stabilizer.ring_thickness")
    for x in "abc":
        col = f"column_{x}"
        # descent cleat: M8 heads on the plate outer face, nuts on the far flank (O1)
        sa = C.SIDE_ARM[x]
        cp = g("descent.cleat_plate")
        dk, k = ISO4762[8]
        for j, z in enumerate(g("descent.cleat_bolt_z")):
            zs = z + D
            add(st, f"head_cleat_{x}_{j}", C.place(C.tcyl(sa * (30.0 + cp[0]), sa * (30.0 + cp[0] + k), 290.0, zs, dk / 2), x), [f"descent_arm_{x}"])
            add(st, f"nut_cleat_{x}_{j}", C.place(C.tcyl(-sa * 30.0, -sa * (30.0 + NUT_M8[1]), 290.0, zs, NUT_M8[0] / 2), x), [col])
        # top guide: M8 heads on the column outer face (O2)
        zb = g("jackscrew.guide_bearing_z") + D
        for j, t in enumerate((-15.0, 15.0)):
            add(st, f"head_topguide_{x}_{j}", C.place(C.scyl(320.0, 320.0 + k, t, zb, dk / 2), x), [col])
        # load-cell seat clamp: M8 heads on the far flank
        sg = C.SIDE_SEAT[x]
        for j, z in enumerate(g("loadcell.clamp_bolt_z")):
            add(st, f"head_seat_{x}_{j}", C.place(C.tcyl(-sg * 30.0, -sg * (30.0 + k), g("loadcell.clamp_bolt_s"), z + D, dk / 2), x),
                [col, f"loadcell_clamp_low_{x}", f"loadcell_clamp_{x}"])          # Quinn's clamp solids are this clamp hardware's envelope
        # foot gussets: M8 through gusset l, tube, gusset r (head on the l web, nut on the r web); flange bolts heads on the flange top
        zp = q["foot_plate_c"]["bbox"][5]
        for j, zz in enumerate((30.0, 70.0)):
            add(st, f"head_gusset_{x}_{j}", C.place(C.tcyl(-38.0, -38.0 - k, 290.0, zp + zz, dk / 2), x), [f"foot_gusset_l_{x}"])
            add(st, f"nut_gusset_{x}_{j}", C.place(C.tcyl(38.0, 38.0 + NUT_M8[1], 290.0, zp + zz, NUT_M8[0] / 2), x), [f"foot_gusset_r_{x}"])
        for j, (s, w) in enumerate(((300.0, 35.0), (375.0, 30.0))):
            for sgn, side in ((-1, "l"), (1, "r")):
                add(st, f"head_gflange_{x}_{side}{j}", C.place(C.zcyl(s, sgn * (30.0 + w), dk / 2, zp + 10.0, zp + 10.0 + k), x), [f"foot_gusset_{side}_{x}"])
        # flat tie ring: M8 heads on the ring top (S3)
        zt = g("frame_upper.top_tie_z") + D + g("frame_upper.tie_ring_thickness")
        for j, (s, t) in enumerate(fu.TIE_ST):
            add(st, f"head_tie_{x}_{j}", C.place(C.zcyl(s, t, dk / 2, zt, zt + k), x), ["tie_ring"])
        # descent pad: M6 heads in the D11 x 6.5 counterbore, 0.5 below the contact face (O5)
        z1 = q["descent_stop_c"]["bbox"][5]
        dk6, k6 = ISO4762[6]
        for j, (s, t) in enumerate(ls.pad_bolt_pts(x)):
            add(st, f"head_pad_{x}_{j}", C.place(C.zcyl(s, t, dk6 / 2, z1 - 0.5 - k6, z1 - 0.5), x), [f"descent_pad_{x}", f"descent_stop_{x}", "descent_stop"])   # descent_stop: Quinn's pad envelope (named without suffix on column a)
        # top bracket: DIN 7984 M4 on the washer plate, s 222 to 219.2 (O5, R6); bottom bracket: ISO 4762 M4, washer plate s 216 to 219
        bp = g("guide.block_bolt_pattern")[0]
        zc_t = (q[f"carriage_{x}"]["bbox"][2] + q[f"carriage_{x}"]["bbox"][5]) / 2.0
        zc_b = q[f"stab_carriage_{x}"]["bbox"][5] - g("guide.carriage_length") / 2.0
        for j, (t, dz) in enumerate([(a_, b_) for a_ in (-bp / 2, bp / 2) for b_ in (-bp / 2, bp / 2)]):
            add(mov, f"head_topbracket_{x}_{j}", C.place(C.scyl(222.0 - DIN7984_M4[1], 222.0, t, zc_t + dz, DIN7984_M4[0] / 2), x), [f"top_bracket_{x}"])
            add(mov, f"head_botbracket_{x}_{j}", C.place(C.scyl(216.0 - ISO4762[4][1], 216.0, t, zc_b + dz, ISO4762[4][0] / 2), x), [f"bottom_bracket_{x}"])
        # ring: top-bracket M5 heads on 3 washer plates on the ring top; stabilizer: bottom-bracket M5 heads on the stabilizer top
        dk5, k5 = ISO4762[5]
        zr = ring_z0 + ring_t + 3.0
        for j, (s, t) in enumerate([(s_, sg_ * t_) for s_, t_ in C.TOP_FOOT_ST for sg_ in (-1, 1)]):
            add(mov, f"head_ringbracket_{x}_{j}", C.place(C.zcyl(s, t, dk5 / 2, zr, zr + k5), x), ["drill_ring"])
        zs_ = stab_z0 + stab_t + 3.0
        for j, (s, t) in enumerate([(s_, sg_ * t_) for s_, t_ in C.BOT_FOOT_ST for sg_ in (-1, 1)]):
            add(mov, f"head_stabbracket_{x}_{j}", C.place(C.zcyl(s, t, dk5 / 2, zs_, zs_ + k5), x), ["stabilizer_ring"])
        # nut shoulder screws: ISO 7379 d 5 heads under the Dold flange (O3)
        dr = rg.dims(p)
        zf = ring_z0 - g("jackscrew.nut_flange_thickness")
        for j, (s, t) in enumerate(rg.nut_screw_points(dr, x)):
            add(mov, f"head_nutscrew_{x}_{j}", C.place(C.zcyl(s, t, ISO7379_D5[0] / 2, zf - ISO7379_D5[1], zf), x), ["drill_ring"])
        # roller stud nut on the carrier shoulder (O5)
        zc = stab_z0 + stab_t + g("stabilizer.carrier_thickness") + g("stabilizer.carrier_boss")[1]
        add(mov, f"nut_rollerstud_{x}", C.place(C.zcyl(g("stabilizer.stud_r"), 0.0, NUT_M12F[0] / 2, zc, zc + NUT_M12F[1]), x), [f"roller_carrier_{x}", f"roller_stud_{x}"])   # roller_stud: Quinn's D19 stud envelope
    # link rods: lock nut under the ring; DIN 6319 C + D pair, nut and jam nut under the stabilizer (17.5, link.cut_length)
    for th in g("link.angle"):
        c = (g("link.radius") * math.cos(math.radians(th)), g("link.radius") * math.sin(math.radians(th)))
        rid = "link_rod_%d" % int(round(th))
        add(mov, f"nut_linktop_{int(round(th))}", _at(C.zcyl(0, 0, NUT_M8[0] / 2, ring_z0 - 6.5, ring_z0), c), [rid, "drill_ring", "link_%d" % int(round(th))])
        add(mov, f"nut_linkbot_{int(round(th))}", _at(C.zcyl(0, 0, 17.0 / 2, stab_z0 - 17.5, stab_z0), c), [rid, "stabilizer_ring", "link_%d" % int(round(th))])
    # stand flange: 4 x M6 heads on ISO 7093-1 washers (8.5), head bottom z_S 96.65 (stand.bolt_length source)
    for j, (xx, yy) in enumerate(g("base.stand_node_bolts")):
        add(st, f"head_stand_{j}", _at(C.zcyl(0, 0, ISO4762[6][0] / 2, 96.65, 96.65 + ISO4762[6][1]), (xx, yy)), ["stand_receiver"])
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
