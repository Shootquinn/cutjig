"""Step 8.6 stabilizer ring (6061-T6 plate 20, machined) and the three steel roller carriers (KRE32 eccentric stud on each). Work order rows 20, 21
(1.2, 6.2). Quinn's 12.4 stabilizer_ring z_S 982.39 to 1002.39 at the start pose; carriers on the ring top. Run through step8_build.py."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402



def dims(p):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    return {"z0": q["stabilizer_ring"]["bbox"][2], "t": g("stabilizer.ring_thickness"), "ro": g("stabilizer.ring_od") / 2, "ri": g("stabilizer.ring_id") / 2,
            "pk_r": g("stabilizer.pocket_r_out"), "pk_hw": g("stabilizer.pocket_half_width"), "link_r": g("link.radius"), "link_th": g("link.angle"),
            "sock_d": g("link.socket_bolts")[1], "m5": g("ring.bracket_bolt_hole"), "cs_r": g("stabilizer.carrier_screw_r"), "cs_t": g("stabilizer.carrier_screw_t"),
            "c_ri": g("stabilizer.carrier_r_in"), "c_ro": g("stabilizer.carrier_r_out"), "c_apex": g("stabilizer.carrier_apex_r"),
            "c_w": g("stabilizer.carrier_width"), "c_t": g("stabilizer.carrier_thickness"), "stud_r": g("stabilizer.stud_r"), "stud_d": g("stabilizer.stud_d")}


def build_ring(p):
    import Part
    d = dims(p)
    z0, z1 = d["z0"], d["z0"] + d["t"]
    ring = Part.makeCylinder(d["ro"], d["t"], C.V(0, 0, z0)).cut(Part.makeCylinder(d["ri"], d["t"] + 2, C.V(0, 0, z0 - 1)))
    tools = []
    for x in "abc":
        loc = [C.box(d["ri"] - 10.0, d["pk_r"], -d["pk_hw"], d["pk_hw"], z0 - 1, z1 + 1)]          # roller pocket, full depth
        for sg in (-1, 1):
            loc.append(C.zcyl(d["cs_r"], sg * d["cs_t"], 2.5, z0 - 1, z1 + 1))                    # ISO 7379 D5 shoulder, H7
        for s, t in C.BOT_FOOT_ST:                                                              # bottom-bracket M5 clearance, arm side C.ARM_SIDE[x]
            loc.append(C.zcyl(s, C.ARM_SIDE[x] * t, d["m5"] / 2, z0 - 1, z1 + 1))
        tools += [C.place(sh, x) for sh in loc]
    for th in d["link_th"]:                              # PVC link socket bolts 4 x M5 clearance per position
        for s_, t_ in C.LINK_BOLT_ST:
            sh = C.zcyl(s_, t_, d["sock_d"] / 2, z0 - 1, z1 + 1)
            sh.rotate(C.V(0, 0, 0), C.V(0, 0, 1), th)
            tools.append(sh)
    return C.solid(C.cut(ring, tools))


def build_carrier(p, x):
    d = dims(p)
    z0 = d["z0"] + d["t"]
    hw = d["c_w"] / 2
    pts = [(d["c_ri"], -hw), (d["c_ro"], -hw), (d["c_apex"], 0.0), (d["c_ro"], hw), (d["c_ri"], hw)]
    bd, bh = L.G(p, "stabilizer.carrier_boss")
    body = C.fuse([C.poly(pts, z0, z0 + d["c_t"]), C.zcyl(d["stud_r"], 0.0, bd / 2, z0 + d["c_t"] - 0.01, z0 + d["c_t"] + bh)])   # shoulder (O5)
    tools = [C.zcyl(d["stud_r"], 0.0, d["stud_d"] / 2, z0 - 1, z0 + d["c_t"] + bh + 1)]     # KRE32-PP eccentric collar bore D15 H7, 12 long
    for sg in (-1, 1):
        tools.append(C.zcyl(d["cs_r"], sg * d["cs_t"], 3.3 / 2, z0 - 1, z0 + d["c_t"] + 1))     # M4 tapped (shoulder screw from below)
    return C.solid(C.place(C.cut(body, tools), x))


def export(p=None):
    p = p or L.params()
    d = dims(p)
    L.export_part("stabilizer_ring", [("stabilizer_ring", build_ring(p))], {
        "module": "build_parts/stabilizer.py", "make": "machined 6061 plate", "material": "aluminium", "moves": True,
        "features": ["ring OD 330 / ID 200 x 20", "3 roller pockets r to 112, 36 wide, full depth, at 30 / 150 / 270",
                     "3 x 4 PVC link socket bolts D%.1f at r 150, 90 / 210 / 330" % d["sock_d"], "3 x 2 carrier shoulder-screw holes D5 H7 at r 104, t +-23",
                     "3 x 8 bottom-bracket M5 clearance D5.5, 2 columns x 4 rows on the arm side step8col.ARM_SIDE (+t on every leg, DN 63 (z)); washer plates under the heads"]})
    L.export_part("roller_carrier", [(f"roller_carrier_{x}", build_carrier(p, x)) for x in "abc"], {
        "module": "build_parts/stabilizer.py", "make": "machined steel", "material": "steel", "moves": True,
        "features": ["chevron 10 thick, r 82 to 107.3 (apex 110.3), 56 wide", "KRE32-PP eccentric-collar bore D15 H7 at r 92.2 through a D26 x 2 shoulder (bore 12 >= collar Be 11); M12x1.5 nut on top, 22 N m",
                     "2 x M4 tapped (D3.3) at r 104, t +-23 for the inverted shoulder screws"]})


if __name__ in ("__main__", "stabilizer"):
    export()
