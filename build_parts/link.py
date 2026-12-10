"""Step 8.6.3 PVC links (Design Note 63 (d)): three double links at 90 / 210 / 330, r 150, two 3/4 in Sch 40 PVC pipes per link (40 apart in t) between the drill ring
underside and the stabilizer ring top, each end in one printed CF-PC double socket (45 tall, 35 deep bore, 10 floor) bolted to the ring face with 4 x M5 into heat-set
inserts. Link frame: s radial at the link azimuth, t tangential. Run through step8_build.py (STEP8_PARTS=link)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

SOCK_S = (125.0, 175.0)
SOCK_HW = 55.0   # was 45: bolt rows now at |t| 44 (Step 8.6.4 close, Loftsman F1): 7.8 of socket wall outside the insert
BOLT_ST = C.LINK_BOLT_ST


def dims(p):
    g = lambda k: L.G(p, k)
    q = L.quinn("start")
    return {"z_ring": q["ring"]["bbox"][2], "z_stab": q["stabilizer_ring"]["bbox"][5], "r": g("link.radius"), "pitch": g("link.pipe_pitch"), "pipe": g("link.pipe"),
            "h": g("link.socket_height"), "depth": g("link.socket_depth"), "bore": g("link.socket_bore"), "bolts": g("link.socket_bolts"), "az": g("link.angle"),
            "L": g("link.pipe_cut_length")}


def place(sh, az):
    s = sh.copy()
    s.rotate(C.V(0, 0, 0), C.V(0, 0, 1), az)
    return s


def build_pipe(p, az, k):
    d = dims(p)
    t = (-1 if k == 0 else 1) * d["pitch"] / 2.0
    z0 = d["z_stab"] + d["h"] - d["depth"]
    ob = C.zcyl(d["r"], t, d["pipe"][0] / 2, z0, z0 + d["L"])
    ib = C.zcyl(d["r"], t, d["pipe"][2] / 2, z0 - 1, z0 + d["L"] + 1)
    return C.solid(place(ob.cut(ib), az))


def build_socket(p, az, end):
    d = dims(p)
    g = d["bolts"]
    if end == "bot":
        z0, z1 = d["z_stab"], d["z_stab"] + d["h"]
        zb = z1 - d["depth"]                         # bore from the top face down
        bore_z0, bore_z1 = zb, z1 + 1
        ins_z0, ins_z1 = z0 - 1, z0 + 8.0            # insert holes from the ring face (bottom)
    else:
        z1, z0 = d["z_ring"], d["z_ring"] - d["h"]
        bore_z0, bore_z1 = z0 - 1, z0 + d["depth"]   # bore from the bottom face up
        ins_z0, ins_z1 = z1 - 8.0, z1 + 1
    body = C.box(SOCK_S[0], SOCK_S[1], -SOCK_HW, SOCK_HW, z0, z1)
    tools = []
    for sg in (-1, 1):
        tools.append(C.zcyl(d["r"], sg * d["pitch"] / 2, d["bore"] / 2, bore_z0, bore_z1))
    for s, t in BOLT_ST:
        tools.append(C.zcyl(s, t, g[2] / 2, ins_z0, ins_z1))
    return C.solid(place(C.cut(body, tools), az))


def export(p=None):
    p = p or L.params()
    d = dims(p)
    pipes = [(f"link_pipe_{int(a)}_{k}", build_pipe(p, a, k)) for a in d["az"] for k in (0, 1)]
    L.export_part("link_pipe", pipes, {
        "module": "build_parts/link.py", "make": "bought 3/4 in Sch 40 PVC, hacksaw cut (DN 63 (d))", "material": "bought", "moves": True, "mass_kg": {i: round(math.pi / 4 * (d["pipe"][0] ** 2 - d["pipe"][2] ** 2) * d["L"] * 1.4e-6, 5) for i, _ in pipes},   # PVC 1400 kg/m3 ASSUMED
        
        "features": ["OD 26.67, wall 2.87, cut length %.1f, two per link position 40 apart in t, r 150, 35 into each socket" % d["L"]]})
    socks = [(f"link_socket_{int(a)}_{e}", build_socket(p, a, e)) for a in d["az"] for e in ("top", "bot")]
    L.export_part("link_socket", socks, {
        "module": "build_parts/link.py", "make": "printed CF-PC double socket, one per position per end (DN 63 (d))", "material": "printed", "moves": True,
        "print_placement": {f"link_socket_{int(a)}_{e}": [[[0, 0, 1], -float(a)]] for a in d["az"] for e in ("top", "bot")},   # rotated back by the position azimuth so the footprint is square to the bed (as top_bracket); bores stay along Z
        "features": ["45 tall, 110 x 50, two D%.2f bores 35 deep (10 floor), 4 x D%.1f M5 heat-set insert holes to the ring face" % (d["bore"], d["bolts"][2]),
                     "M5 cross pin through socket and pipe at fit-up"]})


if __name__ in ("__main__", "link"):
    export()
