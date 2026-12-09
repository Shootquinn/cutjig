"""Step 8.6.3 tie ring (Design Notes 62 (b), 63 (a)): nine printed CF-PC arcs, r 290 to 347, 12 thick, flush with the column tops (z_S 1609.05 to 1621.05),
3 per bay between the tower wings. Arc ends are half-lapped (6 + 6, 30 long, one M5 per lap); the outer arcs of each bay lap onto the tower wing tongue.
Step 8.6.5 (Design Note 63 (i), B1 (ii)): the middle arc of each bay (tie_seg_2, 5, 8) is a printed bridge arc: the two lap tongues, a leg up each tongue's outer
edge to a straight span 10 outboard of Quinn's motor and hood at their highest extent (frame_upper.tie_bridge: clearance, span width). Same lap joints and holes.
Jig frame, z_S. Run through step8_build.py (STEP8_PARTS=tie_ring)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402

BAY_C = (90.0, 210.0, 330.0)          # bay centre azimuths between the columns at 30 / 150 / 270
TOWER_AZ = (150.0, 270.0, 30.0)


def dims(p):
    g = lambda k: L.G(p, k)
    D = g("jig.datum_a_above_floor")
    z0 = g("frame_upper.top_tie_z") + D
    return {"z0": z0, "t": g("frame_upper.tie_ring_thickness"), "ro": g("frame_upper.tie_plate_r_out"), "ri": g("frame_upper.tie_plate_r_in"),
            "lap": g("frame_upper.tie_lap"), "wing": g("tower.wing"), "R": g("frame_upper.radius")}


def sector(a0, a1, z0, z1, rr=600.0):
    n = 6
    pts = [(0.0, 0.0)] + [(rr * math.cos(math.radians(a0 + (a1 - a0) * k / n)), rr * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    return L.prism(pts, z0, z1)


def bridge_solids(p, phi, d, hood_ymax):
    """Bridge arc of the bay centred at azimuth phi: legs and span (the two lap tongues come from the arc builder). Built for the bay at 90 deg, rotated by phi - 90."""
    import Part
    clr, wspan = L.G(p, "frame_upper.tie_bridge")[:2]
    z0, z1 = d["z0"], d["z0"] + d["t"]
    zm = z0 + d["lap"][1]
    y_in = hood_ymax + clr
    y_out = y_in + wspan
    cyl = lambda r: Part.makeCylinder(r, 20, L.V(0, 0, z0 - 5))
    out = []
    for x0, x1, ru, rl in ((75.0, 105.0, d["ro"] - 0.1, d["ro"] + 1.0), (-105.0, -75.0, d["ro"] + 1.0, d["ro"] - 0.1)):    # right leg on the upper tongue at 75, left leg on the lower tongue at 105
        out.append(C.box(x0, x1, 315.0, y_out, zm, z1).cut(cyl(ru)))
        out.append(C.box(x0, x1, 315.0, y_out, z0, zm).cut(cyl(rl)))
    out.append(C.box(-105.0, 105.0, y_in, y_out, z0, z1))
    for i, b in enumerate(out):
        b.rotate(C.V(0, 0, 0), C.V(0, 0, 1), phi - 90.0)
    return out, y_in, y_out


def build_all(p):
    import Part
    d = dims(p)
    hood_ymax = L.quinn("start")["hood_23c"]["bbox"][4]
    z0, t, ro, ri = d["z0"], d["t"], d["ro"], d["ri"]
    tl, tt, hd = d["lap"]
    zm = z0 + tt
    z1 = z0 + t
    rm = (ro + ri) / 2.0
    lam = math.degrees(tl / 2.0 / rm)                                   # half lap in degrees at the mean radius
    ann = lambda a, b, c, e: Part.makeCylinder(ro, e - c, L.V(0, 0, c)).cut(Part.makeCylinder(ri, e - c + 2, L.V(0, 0, c - 1))).common(sector(a, b, c, e))
    w0, w1 = d["wing"]
    t_a, t_b = w0 + (w1 - w0 - tl), w1                                  # wing tongue |t| 50 to 80
    foot = []
    for th in TOWER_AZ:
        b = C.box(250.0, 380.0, -w1, w1, z0 - 1, z1 + 1)
        b.rotate(C.V(0, 0, 0), C.V(0, 0, 1), th)
        foot.append(b)
    out = []
    # bay order CCW: b (30) -> a (150) -> c (270) -> b: bays at 90, 210, 330
    for bi, phi in enumerate(BAY_C):
        j1, j2 = phi - 15.0, phi + 15.0
        lo, hi = phi - 61.0, phi + 61.0
        full = lambda a, b: ann(a, b, z0, z1)
        low = lambda a, b: ann(a, b, z0, zm)
        up = lambda a, b: ann(a, b, zm, z1)
        arcs = [
            [full(lo, j1 - lam), low(j1 - lam, j1 + lam)],
            [up(j1 - lam, j1 + lam), full(j1 + lam, j2 - lam), low(j2 - lam, j2 + lam)],
            [up(j2 - lam, j2 + lam), full(j2 + lam, hi)],
        ]
        # tower-end tongues: the upper half of the arc runs on over the wing tongue (column frame t 50 to 80 on the bay side)
        fc = L.fuse(foot)
        arcs = [[q.cut(fc) for q in parts] for parts in arcs]
        th_prev, th_next = TOWER_AZ[(bi - 1) % 3], TOWER_AZ[bi]
        tg = [(th_prev, +1, 0), (th_next, -1, 2)]
        br, y_in, y_out = bridge_solids(p, phi, d, hood_ymax)
        arcs[1] = [arcs[1][0], arcs[1][2]] + br                          # bridge arc: tongues + legs + span (no ring arc between the tongues)
        for th, sg, ai in tg:
            tb = C.tbox(250.0, 380.0, sg, t_a, t_b, zm, z1)
            tb.rotate(C.V(0, 0, 0), C.V(0, 0, 1), th)
            ring = Part.makeCylinder(ro, t, L.V(0, 0, z0)).cut(Part.makeCylinder(ri, t + 2, L.V(0, 0, z0 - 1)))
            arcs[ai].append(ring.common(tb))
        for ai, parts in enumerate(arcs):
            sh = L.fuse(parts)
            # lap bolts D5.5 at the joints and at the wing tongues
            tools = []
            hs = []
            if ai == 0:
                hs.append(("j", j1))
            if ai == 1:
                hs += [("j", j1), ("j", j2)]
            if ai == 2:
                hs.append(("j", j2))
            for _, a in hs:
                tools.append(Part.makeCylinder(hd / 2, t + 2, L.V(rm * math.cos(math.radians(a)), rm * math.sin(math.radians(a)), z0 - 1)))
            for th, sg, aj in tg:
                if aj == ai:
                    s_, t_ = d["R"], sg * (t_a + tl / 2.0)
                    c = C.to_world_xy(th, s_, t_)
                    tools.append(Part.makeCylinder(hd / 2, t + 2, L.V(c[0], c[1], z0 - 1)))
            sh = sh.cut(L.fuse(tools)) if tools else sh
            out.append((f"tie_seg_{bi * 3 + ai + 1}", L.one_solid(sh.removeSplitter())))
    return out


def export(p=None):
    p = p or L.params()
    d = dims(p)
    arcs = build_all(p)
    L.export_part("tie_segment", arcs, {
        "module": "build_parts/tie_ring.py", "make": "printed CF-PC, 9 in all: 6 ring arcs and 3 bridge arcs (tie_seg_2, 5, 8) outboard of the motors and hood (DN 63 (a), (i), DN 62 (b))", "material": "printed", "print_placement": {i: [] for i, _ in arcs},
        "features": ["annulus r %.0f to %.0f, 12 thick, z_S %.2f to %.2f, 3 arcs per bay between the tower wings (|t| 80)" % (d["ri"], d["ro"], d["z0"], d["z0"] + d["t"]),
                     "half-lap joints 30 long (6 + 6), 1 x D5.5 per lap (M5 x 20 and nut under the lower tongue)",
                     "bridge arcs tie_seg_2, 5, 8: lap tongues, 30 wide legs |x| 75 to 105 out to a straight span 30 wide, 10.0 outboard of the hood at its highest extent (frame_upper.tie_bridge)",
                     "outer arcs of each bay run an upper tongue over the wing tongue of the tower, M5 into the wing insert"]})


if __name__ in ("__main__", "tie_ring"):
    export()
