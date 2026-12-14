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

ISO4762 = {3: (5.5, 3.0), 4: (7.0, 4.0), 5: (8.5, 5.0), 6: (10.0, 6.0), 8: (13.0, 8.0)}     # dk, k (DECLARED, ISO 4762)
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
    """12.7 jig fastener proxies (lane 16, 2026-12-13): every value from jig2.* / saddle.* / link.* params and the 12.7 records' joint text.
    Column frame (s radial, t tangential, z_S) rotated by place(); start pose. Retired with the 12.7 rework: cleat, tower, load-cell seat,
    descent pad / post, top / bottom bracket, ring-bracket, Dold EBFM nut shoulder screw, roller-carrier and roller-stud heads."""
    g = lambda k: L.G(p, k)
    J = lambda k: L.G(p, "jig2." + k)
    st, mov = [], []

    def add(lst, iid, sh, seats):
        lst.append((iid, C.solid(sh), seats))

    def ring(s, t, ro, ri, z0, z1):
        return C.cut(C.zcyl(s, t, ro, z0, z1), [C.zcyl(s, t, ri, z0 - 1.0, z1 + 1.0)])

    dk6, k6 = ISO4762[6]
    dk5, k5 = ISO4762[5]
    dk3, k3 = ISO4762[3]
    sa, ta = J("drive.screw_axis_st")
    gb, sb, ar, mb = J("drive.guide_block"), J("drive.support_block"), J("drive.axial_retention"), J("drive.motor_bracket")
    stop, bk, nd = {"bolts": J("stop.bolts")}, J("cage.bracket"), J("cage.nut_dims")
    dr = _mod("stabilizer").dims(p)
    zb, zt = dr["z0"], dr["z0"] + dr["t"]                       # stabilizer ring bottom / top at start (982.39 / 1002.39)
    ring_top = L.quinn("start")["ring"]["bbox"][5]               # drill ring top 1756.39
    shim_od, shim_t, col_od, col_l = 16.0, 1.0, 20.0, 10.0       # DIN 988 10 x 16 x 1, DIN 705 A 10 D20 x 10 (DECLARED catalogue)
    for x in "abc":
        col = f"column_{x}"
        # Tr10x8 axial retention: top collar on a shim on the top-guide 6000-2RS inner race (tension); bottom collar on a shim under the screw-support race (up-thrust)
        tz0, tz1 = ar["top_collar_z"]
        add(st, f"collar_top_{x}", C.place(ring(sa, ta, col_od / 2, 5.0, tz0, tz1), x), [f"jackscrew_{x}", f"shim_top_{x}"])
        add(st, f"shim_top_{x}", C.place(ring(sa, ta, shim_od / 2, 5.0, tz0 - shim_t, tz0), x), [f"jackscrew_{x}", f"top_guide_{x}", f"collar_top_{x}"])
        bz0, bz1 = ar["bottom_collar_z"]
        add(st, f"collar_bot_{x}", C.place(ring(sa, ta, col_od / 2, 5.0, bz0, bz1), x), [f"jackscrew_{x}", f"shim_bot_{x}"])
        add(st, f"shim_bot_{x}", C.place(ring(sa, ta, shim_od / 2, 5.0, bz1, bz1 + shim_t), x), [f"jackscrew_{x}", f"screw_support_{x}", f"collar_bot_{x}"])
        # top guide: 4 x M6 x 16 along t into the +t face T-nuts, heads in the D11 counterbores on the t 40 floor
        for j, (s_, z_) in enumerate([(s_, z_) for s_ in gb["bolt_s"] for z_ in gb["bolt_z"]]):
            add(st, f"head_topguide_{x}_{j}", C.place(C.tcyl(gb["flange_t"], gb["flange_t"] + k6, s_, z_, dk6 / 2), x), [f"top_guide_{x}", col])
        # screw support: 2 x M6 x 16 at z 385 on the t 37 counterbore floor; 2 x M6 x 25 at z 420 on the motor-bracket base leg (t 44..47), grip 17
        mb_out = mb["base_t"] + mb["thk"]
        for j, s_ in enumerate(sb["bolt_s"]):
            add(st, f"head_support_{x}_{j}", C.place(C.tcyl(sb["cbore_floor_t"], sb["cbore_floor_t"] + k6, s_, sb["bolt_z"][0], dk6 / 2), x), [f"screw_support_{x}", col])
            add(st, f"head_support_{x}_{2 + j}", C.place(C.tcyl(mb_out, mb_out + k6, s_, mb["slot_z"], dk6 / 2), x), [f"motor_bracket_{x}", f"screw_support_{x}", col])
        # rail stop: 8 x M6 x 16, heads on the leg outer faces t +-40
        for j, (s_, z_, sg) in enumerate([(s_, z_, sg) for sg in (1, -1) for s_ in stop["bolts"]["s"] for z_ in stop["bolts"]["z"]]):
            add(st, f"head_railstop_{x}_{j}", C.place(C.tcyl(sg * 40.0, sg * (40.0 + k6), s_, z_, dk6 / 2), x), [f"rail_stop_{x}", col])
        # cage brackets: 6 x M5 x 55 through upper foot, tongue, lower foot; heads on the upper foot top, ISO 4032 M5 nuts (e 8.79, m 4.7) under the lower foot
        for j, (s_, t_) in enumerate([(s_, t_) for s_ in bk["bolts_s"] for t_ in bk["bolts_t"]]):
            add(mov, f"head_cagebracket_{x}_{j}", C.place(C.zcyl(s_, t_, dk5 / 2, zt + bk["foot"], zt + bk["foot"] + k5), x), [f"cage_bracket_up_{x}"])
            add(mov, f"nut_cagebracket_{x}_{j}", C.place(C.zcyl(s_, t_, 8.79 / 2, zb - bk["foot"] - 4.7, zb - bk["foot"]), x), [f"cage_bracket_low_{x}"])
        # lift nut: 4 x M3 ISO 4762 from below through the flange into the ring taps, PCD 24, 45 deg off the screw radial
        phi = math.atan2(ta, sa)
        for j in range(nd["holes"]):
            a = phi + math.pi / nd["holes"] + j * 2 * math.pi / nd["holes"]
            add(mov, f"head_liftnut_{x}_{j}", C.place(C.zcyl(sa + nd["d5"] / 2 * math.cos(a), ta + nd["d5"] / 2 * math.sin(a), dk3 / 2, zb - k3, zb), x), [f"lift_nut_{x}"])
        # V-wheel bolt, washers and nylock are in the vwheel record (CR-10 kit fasteners modelled with the wheel)
    # PVC link sockets: M5 x 16 heads on the drill ring top (into the top socket inserts), M5 x 25 heads under the stabilizer ring (into the bottom socket inserts)
    for th in g("link.angle"):
        for j, (s_, t_) in enumerate(C.LINK_BOLT_ST):
            w = C.to_world_xy(th, s_, t_)
            add(mov, f"head_linksocket_{int(th)}_top_{j}", _at(C.zcyl(0, 0, dk5 / 2, ring_top, ring_top + k5), w), ["drill_ring"])
            add(mov, f"head_linksocket_{int(th)}_bot_{j}", _at(C.zcyl(0, 0, dk5 / 2, zb - k5, zb), w), ["stabilizer_ring"])
    # stand saddle (lane 6): per half 3 x M6 x 16 ISO 4762 on an ISO 7092 washer (11 x 1.6) on the cheek outer face (x 38), axis along x, lower slot z_S saddle.bolt_z
    cx1 = J("stand.saddle")["cheek"][1]
    _bl, w_od, w_t, hk_d, hk_k = g("saddle.bolt")
    w_od = 11.0                                                  # ISO 7092 small-series M6 washer OD 11 x 1.6: the ISO 7089 OD 12 rim rides the r 5 cheek-tray fillet (lane 16 check)
    for sgn, tag in ((1.0, "p"), (-1.0, "n")):
        seat = ["stand_saddle_plus" if sgn > 0 else "stand_saddle_minus"]
        for j, yy in enumerate(J("stand.saddle")["bolt_y"]):
            stack = C.fuse([L.cyl(L.V(cx1, yy, g("saddle.bolt_z")), L.V(1, 0, 0), w_od / 2.0, w_t), L.cyl(L.V(cx1 + w_t, yy, g("saddle.bolt_z")), L.V(1, 0, 0), hk_d / 2.0, hk_k)])
            add(st, f"head_saddle_{tag}_{j}", _mirror_x(stack) if sgn < 0 else stack, seat)
    return st, mov


# Heads whose underside is not on a modelled solid. None in the 12.7 set: every head and nut bears on a modelled face (foot, flange, floor, washer stack).
UNSEATED = []


# Measured least distance to the built seats where it is not the gap.
MIN_DIST = {}


def unseated_gaps(ids):
    import re
    out = {}
    for i in ids:
        for pat, gap, kind, why in UNSEATED:
            if re.match(pat, i):
                out[i] = {"gap_mm": gap, "seat_kind": kind, "reason": why}
                for mp, md in MIN_DIST.items():
                    if re.match(mp, i):
                        out[i]["min_dist_mm"] = md
    return out


def _mirror_x(sh):
    return sh.mirror(L.V(0, 0, 0), L.V(1, 0, 0))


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
            "seats": {i: se for i, _, se in lst}, "unseated_gap": unseated_gaps([i for i, _, _ in lst]),
            "features": ["ISO 4762 heads dk x k (M3 lift nut, M5 cage bracket / link socket / V-wheel, M6 top guide / screw support z 385 x 16 and z 420 x 25 / rail stop / stand saddle), ISO 4032 M5 nuts, "
                         "DIN 705 A 10 collars and DIN 988 10 x 16 x 1 shims on the Tr10x8; %d instances" % len(lst)]})


if __name__ in ("__main__", "step8_heads"):
    export()
