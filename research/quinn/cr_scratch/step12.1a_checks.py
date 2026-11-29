"""Step 12.1a checks T12a-1 to T12a-22 (The Engineer, 2026-11-29).
Plan: step12.1a_test_plan.md (amended R6/R7). Inputs: step12.1a_values.yaml only (plus the files it names
for T12a-1 and T12a-14). Output: step12.1a_check_results.json. Plain Python (PyYAML, numpy).
Each check prints PASS/FAIL (or FLAG/PENDING where the plan says so), measured, threshold, and its
known-bad control, which must fire. Weight-path checks (4, 11, 18) run for configurations A and B.
"""
import ast, json, math, os, re, sys, zipfile
import xml.etree.ElementTree as ET
import numpy as np
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
Y = yaml.safe_load(open(os.path.join(HERE, "step12.1a_values.yaml"), encoding="utf-8"))


def V(path):
    d = Y
    for k in path.split("."):
        d = d[k]
    return d["v"] if isinstance(d, dict) and "v" in d else d


def S(path):
    d = Y
    for k in path.split("."):
        d = d[k]
    return f'{d.get("tag", "")}: {d.get("src", "")}' if isinstance(d, dict) else ""


RESULTS = []


def report(cid, row, cfg, result, measured, threshold, ctrl_desc, ctrl_val, ctrl_fired, src, notes=""):
    r = dict(id=cid, row=row, config=cfg, result=result, measured=measured, threshold=threshold,
             control=dict(desc=ctrl_desc, value=ctrl_val, fired=bool(ctrl_fired)), src=src, notes=notes)
    RESULTS.append(r)
    tag = f"{cid}{'' if cfg is None else ' [' + cfg + ']'}"
    print(f"{tag}: {result} | measured {measured} | threshold {threshold} | control '{ctrl_desc}' -> "
          f"{ctrl_val} fired={bool(ctrl_fired)}")


def rnd(x, n=3):
    return round(float(x), n)


# ---------------------------------------------------------------- plan geometry
def rot(x, y, th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    return (x * c - y * s, x * s + y * c)


def rect(x1, x2, hw, th):
    return ("poly", [rot(x1, -hw, th), rot(x2, -hw, th), rot(x2, hw, th), rot(x1, hw, th)])


def circ(r, th, rad):
    c = rot(r, 0.0, th)
    return ("circ", c, rad)


def disc(R):
    return ("disc", R)


def pseg(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def inside(p, poly):
    # convex polygon, CCW or CW: same sign of cross products
    sgn = 0
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        c = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        if abs(c) < 1e-12:
            continue
        s = 1 if c > 0 else -1
        if sgn == 0:
            sgn = s
        elif s != sgn:
            return False
    return True


def seg_x(a, b, c, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (o(a, b, c) * o(a, b, d) < 0) and (o(c, d, a) * o(c, d, b) < 0)


def ppoly(p, poly):
    if inside(p, poly):
        return 0.0
    return min(pseg(p, poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly)))


def dist(A, B):
    ka, kb = A[0], B[0]
    if ka == "disc" and kb == "disc":
        return 0.0
    if kb == "disc":
        A, B = B, A; ka, kb = kb, ka
    if ka == "disc":
        R = A[1]
        if kb == "circ":
            return max(0.0, math.hypot(*B[1]) - B[2] - R)
        return max(0.0, ppoly((0.0, 0.0), B[1]) - R)
    if ka == "circ" and kb == "circ":
        return max(0.0, math.hypot(A[1][0] - B[1][0], A[1][1] - B[1][1]) - A[2] - B[2])
    if kb == "circ":
        A, B = B, A; ka, kb = kb, ka
    if ka == "circ":
        return max(0.0, ppoly(A[1], B[1]) - A[2])
    P, Q = A[1], B[1]
    if any(inside(p, Q) for p in P) or any(inside(q, P) for q in Q):
        return 0.0
    for i in range(len(P)):
        for j in range(len(Q)):
            if seg_x(P[i], P[(i + 1) % len(P)], Q[j], Q[(j + 1) % len(Q)]):
                return 0.0
    return min(min(ppoly(p, Q) for p in P), min(ppoly(q, P) for q in Q))


def zgap(a, b):
    return max(0.0, max(a[0], b[0]) - min(a[1], b[1]))


def clr(A, za, B, zb):
    return max(zgap(za, zb), dist(A, B))


# ---------------------------------------------------------------- bevel helpers
def bevel(Zg, Zp, m):
    i = Zg / Zp
    G = math.degrees(math.atan(Zg / Zp)); g = 90 - G
    R = m * Zg / (2 * math.sin(math.radians(G)))
    aG = m * (0.54 + 0.46 / i ** 2); aP = 2 * m - aG
    return dict(i=i, Gamma=G, gamma=g, R=R, aG=aG, aP=aP, dg=m * Zg, dp=m * Zp)


def pinion_toe(bv, b):
    g = math.radians(bv["gamma"]); k = (bv["R"] - b) / bv["R"]
    return (bv["R"] - b) * math.cos(g) - k * bv["aP"] * math.sin(g)


def od_t3(m, Zg, Gamma):
    return m * Zg + 2 * m * math.cos(math.radians(Gamma))


# ---------------------------------------------------------------- layout per weight-path config
def layout(cfg):
    L = Y["motors_layout"]
    face = V("motors_layout.motor_face_r_A") if cfg == "A" else V("motors_layout.motor_face_r_DECL_B")
    n23, n17 = V("motors_layout.nema23"), V("motors_layout.nema17")
    bvd = bevel(V("bevel.Zg"), V("bevel.Zp"), V("bevel.m"))
    R_rim = od_t3(V("bevel.m"), V("bevel.Zg"), bvd["Gamma"]) / 2
    toe = pinion_toe(bvd, V("bevel.b"))
    heel = V("motors_layout.pinion_heel_crown_x"); phw = V("motors_layout.pinion_box_halfwidth")
    zr = V("motors_layout.ring_zF")[cfg]; zm = 0.5 * (zr[0] + zr[1])
    sc = V("motors_layout.screw"); nh = V("motors_layout.nut_housing")
    mov = {"back_cap": (disc(V("motors_layout.back_cap")["r"]), tuple(V("motors_layout.back_cap")["z"])),
           "drill_bevel": (disc(R_rim), tuple(V("bevel.drill_band_zF"))),
           "iris_bevel": (disc(R_rim), tuple(V("bevel.iris_band_zF")))}
    pins = {}
    for k, th in enumerate(V("motors_layout.pinion_azimuths")):
        mov[f"nema23_{k}"] = (rect(face, face + n23["L"], n23["sq"] / 2, th), tuple(n23["z"]))
        mov[f"nema17_{k}"] = (rect(face, face + n17["L"], n17["sq"] / 2, th), tuple(n17["z"]))
        pins[f"drill_pinion_{k}"] = (rect(toe, heel, phw, th), tuple(V("motors_layout.drill_pinion_z")))
        pins[f"iris_pinion_{k}"] = (rect(toe, heel, phw, th), tuple(V("motors_layout.iris_pinion_z")))
    for k, th in enumerate(sc["th"]):
        mov[f"nut_housing_{k}"] = (circ(sc["r"], th, nh["d"] / 2), (zm - nh["h"] / 2, zm + nh["h"] / 2))
    a = V("motors_layout.anchor_zA")[cfg]; tg = V("motors_layout.top_guide_zA")[cfg]
    lm = V("motors_layout.liftmotor"); gr = V("motors_layout.guide_rod")
    fix = {}
    for k, th in enumerate(sc["th"]):
        fix[f"screw_{k}"] = (circ(sc["r"], th, sc["d"] / 2), (a, tg))
        fix[f"liftmotor_{k}"] = (circ(sc["r"], th, lm["sq"] / 2 * math.sqrt(2)), (a - lm["coupling"] - lm["L"], a - lm["coupling"]))
    for k, th in enumerate(gr["th"]):
        fix[f"guide_rod_{k}"] = (circ(gr["r"], th, gr["d"] / 2), (12.0, V("motors_layout.rod_top_zA")[cfg]))
    return dict(mov=mov, fix=fix, pins=pins, face=face, R_rim=R_rim, toe=toe)


# ---------------------------------------------------------------- T12a-11 body set (fit_r6.py ring/fixed/axi bodies)
def plan_rr(A):
    """radial extent [rmin, rmax] of a plan shape about the drill axis."""
    k = A[0]
    if k == "disc":
        return 0.0, A[1]
    if k == "ann":
        return A[1], A[2]
    if k == "circ":
        r = math.hypot(*A[1]); return max(0.0, r - A[2]), r + A[2]
    if k == "multi":
        rr = [plan_rr(p) for p in A[1]]
        return min(r[0] for r in rr), max(r[1] for r in rr)
    P = A[1]
    return ppoly((0.0, 0.0), P), max(math.hypot(*p) for p in P)


def pdist(A, B):
    """plan distance with composite ('multi') and annulus ('ann') shapes."""
    if A[0] == "multi":
        return min(pdist(p, B) for p in A[1])
    if B[0] == "multi":
        return min(pdist(A, p) for p in B[1])
    if B[0] == "ann":
        A, B = B, A
    if A[0] == "ann":
        lo, hi = plan_rr(B)
        return max(0.0, lo - A[2], A[1] - hi)
    return dist(A, B)


def pip(p, P):
    """point in (possibly non-convex) polygon, boundary counts as inside."""
    x, y = p; c = False
    for i in range(len(P)):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
        if pseg(p, P[i], P[(i + 1) % len(P)]) < 1e-9:
            return True
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


def poly_poly(P, Q):
    """distance between two simple polygons (r-z), 0 if they touch or overlap."""
    if any(pip(p, Q) for p in P) or any(pip(q, P) for q in Q):
        return 0.0
    for i in range(len(P)):
        for j in range(len(Q)):
            if seg_x(P[i], P[(i + 1) % len(P)], Q[j], Q[(j + 1) % len(Q)]):
                return 0.0
    return min(min(pseg(p, Q[j], Q[(j + 1) % len(Q)]) for p in P for j in range(len(Q))),
               min(pseg(q, P[i], P[(i + 1) % len(P)]) for q in Q for i in range(len(P))))


def axi_clr(prof, A, z):
    """fit axi_vs_box: r-z profile of a rotating body against the swept r band of a plan body, z band z."""
    lo, hi = plan_rr(A)
    return poly_poly(prof, [(lo, z[0]), (hi, z[0]), (hi, z[1]), (lo, z[1])])


def plan_clr(A, za, B, zb):
    return max(zgap(za, zb), pdist(A, B))


def fit_bodies(cfg):
    """axi (r-z, z_F), ring-fixed (plan, z_F), fixed (plan, z_A); fit_r6.py configs (A) and (B)."""
    ML = "motors_layout."
    sup = cfg == "A"
    zr = tuple(V(ML + "ring_zF")[cfg]); zm = 0.5 * (zr[0] + zr[1])
    ax = V(ML + "axis_zF"); col = V(ML + "column"); hub = V(ML + "hub"); S = V(ML + "support_A")
    RG = V(ML + "ring"); n23, n17 = V(ML + "nema23"), V(ML + "nema17")
    toe, heel, phw = V(ML + "pinion_toe_x"), V(ML + "pinion_heel_crown_x"), V(ML + "pinion_box_halfwidth")
    sc, nh = V(ML + "screw"), V(ML + "nut_housing"); rb_ = V(ML + "rod_bushing")
    th_m = V(ML + "pinion_azimuths")
    prof = V(ML + "axi_profiles")
    axi = {k: [tuple(p) for p in prof[k]] for k in ("back_cap", "outer_barrel", "drill_bevel", "iris_bevel")}
    if cfg == "B":
        axi["bearing_inner"] = [tuple(p) for p in prof["bearing_inner_B"]]
    # ring plate: annulus plus lobes (A), nut housing pads and bridges, rod lugs
    parts = [("ann", RG["ri"][cfg], RG["ro"])]
    if sup:
        parts += [rect(RG["bridge_r0"], S["lobe_ro"], S["lobe_hw"], th) for th in th_m]
    for th in sc["th"]:
        parts += [circ(sc["r"], th, nh["d"] / 2), rect(RG["bridge_r0"], sc["r"], RG["housing_bridge_hw"], th)]
    for th in rb_["th"]:
        parts.append(rect(RG["bridge_r0"], RG["lug_ro"], RG["lug_hw"], th))
    rb = {"ring": (("multi", parts), zr)}
    face = S["m_plate"][1] if sup else col["r"][1]
    hub_end = S["hub_end"] if sup else hub["end_DECL_B"]
    for k, th in enumerate(th_m):
        for t, za in (("drill", ax["drill"]), ("iris", ax["iris"])):
            rb[f"{t}_pinion_{k}"] = (rect(toe, heel, phw, th), (za - phw, za + phw))
            rb[f"{t}_hub_{k}"] = (rect(heel, hub_end, hub["r_half"], th), (za - hub["r_half"], za + hub["r_half"]))
        if sup:
            rb[f"column_{k}"] = (rect(*S["in_plate"], S["plate_hw"], th), (zr[1], col["z_top"]))
            rb[f"bplate_out_{k}"] = (rect(*S["out_plate"], S["plate_hw"], th), (zr[1], col["z_top"]))
            rb[f"mplate_{k}"] = (rect(*S["m_plate"], S["plate_hw"], th), (zr[1], col["z_top"]))
            for t, za in (("d", ax["drill"]), ("i", ax["iris"])):
                rb[f"coupling_{t}_{k}"] = (rect(*S["cpl"], S["cpl_r"], th), (za - S["cpl_r"], za + S["cpl_r"]))
        else:
            rb[f"column_{k}"] = (rect(*col["r"], col["hw"], th), (zr[1], col["z_top"]))
        rb[f"nema23_{k}"] = (rect(face, face + n23["L"], n23["sq"] / 2, th), tuple(n23["z"]))
        rb[f"nema17_{k}"] = (rect(face, face + n17["L"], n17["sq"] / 2, th), tuple(n17["z"]))
    for k, th in enumerate(sc["th"]):
        rb[f"nut_housing_{k}"] = (circ(sc["r"], th, nh["d"] / 2), (zm - nh["h"] / 2, zm + nh["h"] / 2))
    for k, th in enumerate(rb_["th"]):
        rb[f"bushing_{k}"] = (circ(rb_["r"], th, rb_["d"] / 2), (zr[0] - rb_["drop"], zr[1]))
    a = V(ML + "anchor_zA")[cfg]; tg = V(ML + "top_guide_zA")[cfg]
    an, gb, mb, aw = V(ML + "anchor_block"), V(ML + "guide_block"), V(ML + "member"), V(ML + "arm_w")
    lm, gr, ti = V(ML + "liftmotor"), V(ML + "guide_rod"), V(ML + "ties")
    R_S = sc["r"]
    fx = {}
    for k, th in enumerate(sc["th"]):
        fx[f"screw_{k}"] = (circ(R_S, th, sc["d"] / 2), (a, tg))
        fx[f"anchor_{k}"] = (rect(R_S - an["w"] / 2, R_S + an["w"] / 2, an["w"] / 2, th), (a, a + an["allow"]))
        fx[f"guide_blk_{k}"] = (circ(R_S, th, gb["d"] / 2), (tg - gb["allow"], tg))
        fx[f"liftmotor_{k}"] = (circ(R_S, th, lm["sq"] / 2 * math.sqrt(2)), (a - lm["coupling"] - lm["L"], a - lm["coupling"]))
        fx[f"arm_anchor_{k}"] = (rect(R_S + an["w"] / 2, mb["r"] - mb["w"] / 2, aw / 2, th), (a, a + an["allow"]))
        fx[f"arm_guide_{k}"] = (rect(R_S + gb["d"] / 2, mb["r"] - mb["w"] / 2, aw / 2, th), (tg - gb["allow"], tg))
        fx[f"member_{k}"] = (rect(mb["r"] - mb["w"] / 2, mb["r"] + mb["w"] / 2, mb["w"] / 2, th), (mb["z0"], tg + mb["above_guide"]))
    for k, th in enumerate(gr["th"]):
        fx[f"guide_rod_{k}"] = (circ(gr["r"], th, gr["d"] / 2), (12.0, V(ML + "rod_top_zA")[cfg]))
    for k, (tr, tm) in enumerate(ti["pairs"]):
        p1 = rot(gr["r"], 0.0, tr); p2 = rot(mb["r"], 0.0, tm)
        L = math.hypot(p2[0] - p1[0], p2[1] - p1[1]); ux, uy = (p2[0] - p1[0]) / L, (p2[1] - p1[1]) / L
        nx, ny = -uy * ti["hw"], ux * ti["hw"]
        fx[f"tie_{k}"] = (("poly", [(p1[0] + nx, p1[1] + ny), (p2[0] + nx, p2[1] + ny), (p2[0] - nx, p2[1] - ny), (p1[0] - nx, p1[1] - ny)]),
                          (tg, tg + ti["h"]))
    return axi, rb, fx


def stem(n):
    return n.rsplit("_", 1)[0] if n[-1].isdigit() else n


_BOX = ["column", "bplate_out", "mplate", "coupling_d", "coupling_i", "nema23", "nema17", "drill_hub", "iris_hub"]
SAME_ASSY = {("column", "nema23"), ("column", "nema17"), ("column", "ring"), ("column", "drill_hub"),
             ("column", "iris_hub"), ("drill_pinion", "drill_hub"), ("iris_pinion", "iris_hub"),
             ("drill_hub", "nema23"), ("iris_hub", "nema17"), ("ring", "nut_housing"), ("ring", "bushing"),
             ("bplate_out", "ring"), ("mplate", "ring")}
SAME_ASSY |= {(a, b) for a in _BOX for b in _BOX if a != b and {a, b} not in ({"drill_hub", "iris_hub"}, {"nema23", "nema17"})}


# ================================================================ T12a-1
def t1():
    def parse(p):
        src = open(os.path.join(HERE, p), encoding="utf-8").read()
        tree = ast.parse(src)
        imps, fns = set(), set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                imps |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                imps.add(n.module or "")
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                fns.add(n.name)
        lines = {l.strip() for l in src.splitlines()
                 if len(l.strip()) > 30 and not re.match(r"(import |from \S+ import )", l.strip())}
        return imps, fns, lines

    oi, of, ol = parse(V("files.orch_script"))
    shared_f, shared_l, shared_i = 0, 0, set()
    per = {}
    for p in V("files.intake_scripts"):
        ii, fi, li = parse(p)
        per[os.path.basename(p)] = dict(fn=sorted(fi & of), lines=len(li & ol))
        shared_f += len(fi & of); shared_l += len(li & ol); shared_i |= (ii & oi)
    # tooth counts
    it = json.load(open(os.path.join(HERE, V("files.intake_teeth"))))
    intake_counts = sorted(v["teeth"] for v in it.values())
    ot = json.load(open(os.path.join(HERE, V("files.orch_teeth"))))
    orch_counts = []
    for g in ot:
        if re.search(r"KHG2|60t|Healical", g["label"]):
            orch_counts.append(next(w["teeth_est"] for w in g["wires"] if w["teeth_est"] >= 10))
    orch_counts.sort()
    ok_counts = intake_counts == orch_counts
    _, cf, cl = parse(V("files.orch_script"))
    ctrl = len(cf & of) + len(cl & ol)
    res = "PASS" if (shared_f == 0 and shared_l == 0 and ok_counts) else "FAIL"
    report("T12a-1", "intake", None, res,
           f"shared fn {shared_f}, shared lines {shared_l} over {len(per)} intake scripts; shared imports (reported) {sorted(shared_i)}; "
           f"counts intake {intake_counts} vs orch {orch_counts}",
           "0 shared fn, 0 shared lines; counts equal",
           "orch script vs itself", f"{ctrl} shared", ctrl > 0, S("files.orch_script") + "; " + S("files.intake_teeth"))


# ================================================================ T12a-2
def t2():
    m_t = V("psru.m_n") / math.cos(math.radians(V("psru.beta")))
    out = []
    ok = True
    for name, st, xy in (("out", V("psru.out_stage"), V("psru.out_planet_xy")), ("in", V("psru.in_stage"), V("psru.in_planet_xy"))):
        Zs, Zp, Zr, n = st["Zs"], st["Zp"], st["Zr"], st["np"]
        c1 = Zr == Zs + 2 * Zp
        c2 = (Zr + Zs) % n == 0
        rc = m_t * (Zs + Zp) / 2
        rm = [math.hypot(*p) for p in xy]
        c3 = max(abs(r - rc) for r in rm) <= 0.05
        ang = sorted(math.degrees(math.atan2(p[1], p[0])) % 360 for p in xy)
        gaps = [(ang[(k + 1) % n] - ang[k]) % 360 for k in range(n)]
        c4 = max(abs(g - 360 / n) for g in gaps) <= 0.1
        hs, hp, hr = st["hands"]
        c5 = (hs != hp) and (hp == hr)
        ratio = 1 + Zr / Zs
        ok &= c1 and c2 and c3 and c4 and c5
        out.append(f"{name}: Zr {Zr}=Zs+2Zp {Zs + 2 * Zp} {c1}; (Zr+Zs)/np {(Zr + Zs) / n} {c2}; centre r calc {rc:.3f} vs meas "
                   f"{min(rm):.3f}-{max(rm):.3f} {c3}; spacing {min(gaps):.3f}-{max(gaps):.3f} {c4}; hands {hs}/{hp}/{hr} {c5}; ratio {ratio:.3f}")
    comb = 6.0 / (1 + 100 / 60)
    c6 = abs(comb - V("psru.combined_stated")) < 1e-9
    ok &= c6
    out.append(f"combined 6/(8/3) = {comb:.4f} (rule DECLARED: {V('psru.combination_rule')}); series product would be {6 * (1 + 100 / 60):.1f}")
    # control: output planet 60
    Zs, Zr = 20, 100; Zp = V("psru.ctrl_out_planet")
    cc1 = Zr == Zs + 2 * Zp; rc = m_t * (Zs + Zp) / 2
    fired = (not cc1) and abs(rc - 60.0) > 0.05
    report("T12a-2", "H7", None, "PASS" if ok else "FAIL", "; ".join(out), "exact; 0.05 mm; 0.1 deg",
           "output planet 60", f"Zs+2Zp {Zs + 2 * Zp} vs 100; centre r {rc:.2f} vs 60", fired,
           S("psru.out_stage") + "; " + S("psru.m_n"), f"m_t = m_n/cos(beta) = {m_t:.5f} (DERIVED)")


# ================================================================ T12a-3
def t3():
    m, Zg, Zp = V("bevel.m"), V("bevel.Zg"), V("bevel.Zp")
    G = math.degrees(math.atan(Zg / Zp))
    od = od_t3(m, Zg, G)
    lim = V("bevel.od_limit")
    report("T12a-3", "H1, H2", None, "PASS" if od <= lim else "FAIL",
           f"OD drill {od:.3f}, iris {od:.3f} (same set, mirrored); stated {V('bevel.od_t3_stated')}", f"<= {lim}",
           "OD 342", "342 > 340", 342.0 > lim, S("bevel.od_t3_stated") + "; " + S("bevel.od_limit"))


# ================================================================ T12a-4
def t4(cfg):
    lay = layout(cfg)
    env_r = V("motors_layout.back_cap")["r"]; env_z = tuple(V("motors_layout.back_cap")["z"])
    gmin = V("motors_layout.g_min")
    bvd = bevel(V("bevel.Zg"), V("bevel.Zp"), V("bevel.m"))

    def env_gap(xmin, zb):
        return (xmin - env_r) if zgap(zb, env_z) == 0 else zgap(zb, env_z)

    rows = {}
    rows["drill pinion toe"] = env_gap(lay["toe"], tuple(V("motors_layout.drill_pinion_z")))
    rows["iris pinion toe"] = env_gap(lay["toe"], tuple(V("motors_layout.iris_pinion_z")))
    rows["drill pinion body"] = min(env_gap(ppoly((0.0, 0.0), v[0][1]), v[1]) for k, v in lay["pins"].items() if k.startswith("drill"))
    rows["iris pinion body"] = min(env_gap(ppoly((0.0, 0.0), v[0][1]), v[1]) for k, v in lay["pins"].items() if k.startswith("iris"))
    rows["NEMA 23 body"] = env_gap(lay["face"], tuple(V("motors_layout.nema23")["z"]))
    rows["NEMA 17 body"] = env_gap(lay["face"], tuple(V("motors_layout.nema17")["z"]))
    least_i = min(rows.values())
    # (ii) screws and nut housings
    targets = {"drill_bevel": lay["mov"]["drill_bevel"], "iris_bevel": lay["mov"]["iris_bevel"]}
    targets.update(lay["pins"])
    targets.update({k: v for k, v in lay["mov"].items() if k.startswith("nema")})
    ii = []
    for sk, (sp, _) in [(k, v) for k, v in lay["fix"].items() if k.startswith("screw")]:
        for tk, (tp, tz) in targets.items():
            ii.append((dist(sp, tp), sk, tk))   # screw spans the full travel: z gap 0
    for hk, (hp, hz) in [(k, v) for k, v in lay["mov"].items() if k.startswith("nut_housing")]:
        for tk, (tp, tz) in targets.items():
            ii.append((clr(hp, hz, tp, tz), hk, tk))
    least_ii = min(ii)
    # control: first-pass set
    c = V("bevel.ctrl_first_pass")
    bc = bevel(c["Zg"], c["Zp"], c["m"])
    ctoe = pinion_toe(bc, c["b"])
    cgap = ctoe - env_r
    ok = least_i >= gmin and least_ii[0] >= gmin
    report("T12a-4", "H1, H2, H4", cfg, "PASS" if ok else "FAIL",
           "(i) " + ", ".join(f"{k} {v:.2f}" for k, v in rows.items()) +
           f"; (ii) least {least_ii[0]:.2f} ({least_ii[1]}|{least_ii[2]}); screw radius {V('motors_layout.screw')['r']:.0f}; "
           f"toe recomputed {lay['toe']:.3f} vs stated {V('bevel.pinion_toe_stated')}; aP Gleason {bvd['aP']:.3f}",
           f"(i) >= {gmin}; (ii) >= {gmin}", "first-pass 16/80 m 3.5 toe", f"toe {ctoe:.2f}, gap {cgap:.2f}", cgap < gmin,
           S("motors_layout.back_cap") + "; " + S("motors_layout.g_min") + "; " + S("motors_layout.screw"),
           "Gap rule per plan: radial where z bands overlap, else axial.")


# ================================================================ T12a-5, 6
def t5():
    Zg, Zp, m, mp = V("bevel.Zg"), V("bevel.Zp"), V("bevel.m"), V("bevel.m_pinion")
    Gs, gs = V("bevel.Gamma_stated"), V("bevel.gamma_stated")
    e_tan = abs(math.tan(math.radians(Gs)) / (Zg / Zp) - 1)
    rh = V("bevel.dg_stated") / 2
    apx_d = V("bevel.drill_heel_pitch_zF") - rh / math.tan(math.radians(Gs))
    apx_i = V("bevel.iris_heel_pitch_zF") + rh / math.tan(math.radians(Gs))
    e_ad = abs(apx_d - V("bevel.drill_pinion_axis_zF")); e_ai = abs(apx_i - V("bevel.iris_pinion_axis_zF"))
    e_as = max(abs(apx_d - V("bevel.drill_apex_zF")), abs(apx_i - V("bevel.iris_apex_zF")))
    # pinion heel pitch point z must equal gear heel pitch z
    e_ph = max(abs(V("bevel.drill_pinion_axis_zF") + V("bevel.dp_stated") / 2 - V("bevel.drill_heel_pitch_zF")),
               abs(V("bevel.iris_pinion_axis_zF") - V("bevel.dp_stated") / 2 - V("bevel.iris_heel_pitch_zF")))
    e_d = max(abs(V("bevel.dg_stated") - m * Zg), abs(V("bevel.dp_stated") - mp * Zp))
    one_m = m == mp
    ok = e_tan <= 0.005 and max(e_ad, e_ai, e_as, e_ph) <= 0.5 and e_d <= 0.01 and one_m
    ctrl = abs(math.tan(math.radians(gs)) / (Zg / Zp) - 1)
    report("T12a-5", "H1 to H3", None, "PASS" if ok else "FAIL",
           f"tanG err {100 * e_tan:.4f}%; apex drill {apx_d:.3f} vs pinion axis {V('bevel.drill_pinion_axis_zF')}, iris {apx_i:.3f} vs "
           f"{V('bevel.iris_pinion_axis_zF')} (max err {max(e_ad, e_ai, e_as, e_ph):.3f}); d-mZ max {e_d:.3f}; one m {one_m}",
           "0.5%; 0.5 mm; 0.01 mm; one m", "pitch angles swapped", f"tan err {100 * ctrl:.1f}%", ctrl > 0.005,
           S("bevel.Gamma_stated") + "; " + S("bevel.drill_apex_zF"))
    # T12a-6
    rp = V("bevel.dp_stated") / 2
    x_p = rp / math.tan(math.radians(gs))
    e6 = abs(x_p - rh)
    report("T12a-6", "H3", None, "PASS" if e6 <= 0.05 else "FAIL",
           f"pinion pitch point r {x_p:.3f} vs gear pitch r {rh:.3f}, diff {e6:.3f}", "<= 0.05 mm",
           "pinion moved 0.1 radially", f"diff {abs(x_p + 0.1 - rh):.3f}", abs(x_p + 0.1 - rh) > 0.05,
           S("bevel.gamma_stated") + "; " + S("bevel.dg_stated"), "uses stated gamma (3 dp)")


# ================================================================ T12a-7
def t7():
    R, n, d = V("race.r_pc"), V("race.n"), V("race.ball_d")
    rb = d / 2
    g = 2 * R * math.sin(math.pi / n) - d
    half = V("race.V_included") / 2
    ca_V = 90 - half
    ca_V_ok = abs(ca_V - V("race.contact_stated")["V"]) <= 0.5
    # geometric: ball centre from V apex, contact points, arc crown
    zc_calc = V("race.V_apex_zF") + rb / math.sin(math.radians(half))
    e_zc = abs(zc_calc - V("race.ball_centre_zF"))
    arc_contact_z = V("race.arc_centre_zF") + V("race.arc_R_loft")
    ball_top = V("race.ball_centre_zF") + rb
    e_arc = abs(arc_contact_z - ball_top)
    ca_arc = 90.0 if e_arc <= 0.05 else float("nan")   # arc centre on the ball axis line: contact at the crown, normal along Z
    ca_arc_ok = abs(ca_arc - V("race.contact_stated")["arc"]) <= 0.5
    conf = V("race.arc_R_loft") / rb
    arc_ok = abs(V("race.arc_R_loft") - V("race.arc_R")) <= 0.01 and conf > 1.0 and abs(conf - V("race.conformity_stated")) <= 0.001
    stated = bool(V("race.load_dir_stated")) and V("race.contact_stated") is not None
    ok = g > 0 and ca_V_ok and ca_arc_ok and arc_ok and stated and e_zc <= 0.05
    gc = 2 * R * math.sin(math.pi / (n + 1)) - d
    report("T12a-7", "H5", None, "PASS" if ok else "FAIL",
           f"chord gap {g:.3f} per pitch (n {n}, total {n * g:.2f}); V contact {ca_V:.1f} vs {V('race.contact_stated')['V']}; "
           f"arc contact {ca_arc} (crown z err {e_arc:.3f}); ball centre {zc_calc:.3f} vs {V('race.ball_centre_zF')}; "
           f"arc R {V('race.arc_R_loft')} vs intake {V('race.arc_R')}, conformity {conf:.4f}; directions stated {stated}",
           "g > 0; 0.5 deg; arc R = intake, conformity > 1", "n + 1 = 75 balls", f"gap {gc:.3f}", gc <= 0,
           S("race.r_pc") + "; " + S("race.arc_R") + "; " + S("race.V_included"),
           "Groove is a single circular arc (intake correction 5); intake gives one value, no range.")


# ================================================================ T12a-8, 9, 10
def normal_z(z_apex, r_h, z_h):
    t = (r_h, z_h - z_apex); L = math.hypot(*t)
    n1 = (-t[1] / L, t[0] / L); n2 = (t[1] / L, -t[0] / L)
    to_p = (0.0, z_apex - z_h)
    n = n1 if n1[0] * to_p[0] + n1[1] * to_p[1] > 0 else n2
    return n[1]


def gear_sense(theta, z_axis, z_pitch, r_p, w=1.0):
    th = math.radians(theta)
    er = np.array([math.cos(th), math.sin(th), 0.0]); et = np.array([-math.sin(th), math.cos(th), 0.0])
    Z = np.array([0, 0, 1.0])
    a = -er; om = w * a
    Op = r_p * er + z_axis * Z; P = r_p * er + z_pitch * Z
    v = np.cross(om, P - Op)
    return int(np.sign(v @ et))


def t8_10():
    rh = V("bevel.dg_stated") / 2
    zd_a, zd_h = V("bevel.drill_apex_zF"), V("bevel.drill_heel_pitch_zF")
    zi_a, zi_h = V("bevel.iris_apex_zF"), V("bevel.iris_heel_pitch_zF")
    nd, ni = normal_z(zd_a, rh, zd_h), normal_z(zi_a, rh, zi_h)
    report("T12a-8", "H1, H2", None, "PASS" if (nd < 0 and ni > 0) else "FAIL",
           f"n.Z drill {nd:.3f}, iris {ni:.3f}", "drill < 0; iris > 0", "iris normal reversed", f"{-ni:.3f}", not (-ni > 0),
           S("bevel.drill_apex_zF") + "; " + S("bevel.iris_apex_zF"))
    st = V("bevel.sense_stated")
    sd = {th: gear_sense(th, V("bevel.drill_pinion_axis_zF"), zd_h, rh) for th in V("bevel.azimuths_check")}
    si = {th: gear_sense(th, V("bevel.iris_pinion_axis_zF"), zi_h, rh) for th in V("bevel.azimuths_check")}
    ok = all(v == st["drill"] for v in sd.values()) and all(v == st["iris"] for v in si.values())
    ctrl = gear_sense(90, zi_h - (zi_a - zi_h), zi_h, rh)
    report("T12a-9", "H1 to H3", None, "PASS" if ok else "FAIL",
           f"drill {sorted(set(sd.values()))}, iris {sorted(set(si.values()))} at azimuths {V('bevel.azimuths_check')}; "
           f"equal bevel speeds need n17 = -n23 i_i/i_d", f"Loftsman table drill {st['drill']:+d}, iris {st['iris']:+d}",
           "iris pinion below its bevel", f"{ctrl:+d}", ctrl != st["iris"], S("bevel.sense_stated"))
    td = int(np.sign(zd_h - zd_a)); ti = int(np.sign(zi_h - zi_a))
    drill_below = V("bevel.drill_back_face_zF") < V("bevel.iris_underside_zF")
    comp = td > 0 and ti < 0 and drill_below
    ts = V("bevel.thrust_stated")
    ok = comp and td == ts["drill"] and ti == ts["iris"]
    ci = int(np.sign(zi_h - (zi_h - (zi_a - zi_h))))
    report("T12a-10", "H5", None, "PASS" if ok else "FAIL",
           f"thrust.Z drill {td:+d}, iris {ti:+d}; product {td * ti:+d}; race in compression {comp}",
           "drill > 0; iris < 0", "iris pinion below its bevel", f"iris thrust {ci:+d}", not (ci < 0),
           S("bevel.thrust_stated"), "Straight/Zerol bevel: gear thrust apex to heel. Sun-thrust path is LOFT 5a (not in this check).")


# ================================================================ T12a-11
def t11(cfg):
    """SE FIX 1: body set of fit_r6.py (ring_bodies, fixed_bodies, axi_bodies); fit pair rules."""
    axi, rb, fx = fit_bodies(cfg)
    gmin = V("motors_layout.g_min_T11")
    base = V("motors_layout.tip_to_capface")
    rows = []
    # rotating vs rotating (back cap, bevels): bolted and race joints excluded
    excl_axi = {("back_cap", "drill_bevel"): "bolted joint (flange on cap)", ("drill_bevel", "iris_bevel"): "race joint, face gap 3.91"}
    for a, b in (("back_cap", "iris_bevel"),):
        rows.append((poly_poly(axi[a], axi[b]), a, b, "all"))
    # rotating vs ring-fixed: each pinion against its own bevel (mesh) and the bearing inner race against the ring excluded
    mesh = {("drill_bevel", "drill_pinion"), ("iris_bevel", "iris_pinion"), ("bearing_inner", "ring")}
    for an, prof in axi.items():
        for bn, (B, zb) in rb.items():
            if (an, stem(bn)) in mesh:
                continue
            rows.append((axi_clr(prof, B, zb), an, bn, "all"))
    # ring-fixed vs ring-fixed: SAME_ASSY pairs excluded on one station or against the ring
    names = list(rb)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            sa, sb = stem(a), stem(b)
            if ((sa, sb) in SAME_ASSY or (sb, sa) in SAME_ASSY) and (a[-1] == b[-1] or "ring" in (sa, sb)):
                continue
            rows.append((plan_clr(rb[a][0], rb[a][1], rb[b][0], rb[b][1]), a, b, "all"))
    # moving vs fixed per pose
    for pose, tip in V("motors_layout.poses_tip_zA").items():
        off = tip + base
        for fn, (fp, fz) in fx.items():
            fzF = (fz[0] - off, fz[1] - off)
            for an, prof in axi.items():
                rows.append((axi_clr(prof, fp, fzF), an, fn, pose))
            for bn, (bp, bz) in rb.items():
                if (stem(fn), stem(bn)) in (("screw", "nut_housing"), ("guide_rod", "bushing")) and fn[-1] == bn[-1]:
                    continue  # screw through its nut housing, rod through its bushing
                if (stem(bn), stem(fn)) in (("ring", "screw"), ("ring", "guide_rod")):
                    continue  # screw and rod pass through the ring holes
                rows.append((plan_clr(bp, bz, fp, fzF), bn, fn, pose))
    # fixed vs fixed: screws, lift motors, guide rods across stations (frame structure is one bolted assembly)
    fk = [k for k in fx if stem(k) in ("screw", "liftmotor", "guide_rod")]
    for i in range(len(fk)):
        for j in range(i + 1, len(fk)):
            a, b = fk[i], fk[j]
            if stem(a) != stem(b) and a[-1] == b[-1] and {stem(a), stem(b)} == {"screw", "liftmotor"}:
                continue  # screw and its own lift motor (coaxial drive)
            rows.append((plan_clr(fx[a][0], fx[a][1], fx[b][0], fx[b][1]), a, b, "fixed"))
    rows.sort(key=lambda r: r[0])
    least = rows[0]
    ties = sorted({f"{r[1]}|{r[2]}" for r in rows if r[0] < least[0] + 0.005})
    by_pair = {}
    for d, a, b, pose in rows:
        k = (stem(a), stem(b))
        if k not in by_pair:
            by_pair[k] = (d, a, b, pose)
    near = [f"{k[0]}|{k[1]} {v[0]:.2f} ({v[3]})" for k, v in list(by_pair.items())[:8]]
    # control: NEMA 17 body moved onto a screw axis
    sc = V("motors_layout.screw"); n17 = V("motors_layout.nema17")
    c = rect(sc["r"] - n17["L"] / 2, sc["r"] + n17["L"] / 2, n17["sq"] / 2, sc["th"][0])
    cv = plan_clr(c, (0, 1e5), fx["screw_0"][0], (0, 1e5))
    report("T12a-11", "H4", cfg, "PASS" if least[0] >= gmin else "FAIL",
           f"least {least[0]:.2f} ({least[1]}|{least[2]}, {least[3]}) over {len(rows)} pairs x poses; ties at least: {', '.join(ties)}",
           f">= {gmin}", "NEMA 17 body on a screw axis", f"{cv:.2f}", cv < gmin,
           S("motors_layout.g_min_T11") + "; " + S("motors_layout.column") + "; " + S("motors_layout.support_A") + "; "
           + S("motors_layout.axi_profiles") + "; " + S("motors_layout.ring_zF"),
           "Least by pair type: " + "; ".join(near) + ". Excluded: " + "; ".join(f"{a}|{b} {w}" for (a, b), w in excl_axi.items()) +
           "; each pinion against its own bevel (mesh); fit SAME_ASSY pairs on one station or against the ring; screw|own nut housing, "
           "rod|own bushing, ring|screw, ring|guide rod (pass through); screw|own lift motor; frame structure (anchor, guide block, arms, "
           "members, ties) against itself. Lift motor as circumscribed circle; bevels as r-z profiles swept 360.")
    return least


# ================================================================ T12a-12
def t12():
    d = V("rod.d"); T = 3 * V("rod.T17_hold") * V("rod.i_i")
    tau = 16 * T * 1e3 / (math.pi * d ** 3)
    allow = 0.577 * V("rod.sigma_y") / V("rod.SF")
    Znet = math.pi * d ** 3 / 16 - d ** 2 * V("rod.cross_pin_d") / 6
    tau_net = T * 1e3 / Znet
    tc = 16 * T * 1e3 / (math.pi * (d / 2) ** 3)
    report("T12a-12", "H6", None, "PASS" if (tau <= allow and tau_net <= allow) else "FAIL",
           f"T {T:.2f} N m; tau {tau:.1f} MPa (SF {0.577 * V('rod.sigma_y') / tau:.2f}); cross-pin net section tau {tau_net:.1f} MPa (Kt 12.1b)",
           f"<= {allow:.1f} MPa (4140, sy {V('rod.sigma_y'):.0f}, SF {V('rod.SF'):.0f})", "d halved", f"tau {tc:.0f} MPa", tc > allow,
           S("rod.d") + "; " + S("rod.sigma_y") + "; " + S("rod.T17_hold"))


# ================================================================ T12a-13
def t13():
    dOD = V("cap.od") - V("cap.ring_blank_od"); need = 2 * V("cap.wall")
    stack = 2 * V("cap.end_wall") + 2 * V("cap.gap") + V("cap.core")
    dL = V("cap.len") - stack
    ok = dOD >= need and dL - V("cap.core_tol") >= 0
    short = max(0.0, V("cap.core_tol") - dL)
    core_ctrl = V("cap.core") - 2 * (V("cap.gear_body") - V("cap.gear_face"))
    Lc = 2 * V("cap.end_wall") + 2 * V("cap.gap") + core_ctrl
    report("T12a-13", "H7", None, "PASS" if ok else "FAIL",
           f"OD margin {dOD:.1f} vs 2 x wall {need:.1f} (margin {dOD - need:.1f}); L {V('cap.len'):.1f} - stack {stack:.1f} = {dL:.2f} "
           f"(core {V('cap.core'):.3f} ±{V('cap.core_tol')}: worst {dL - V('cap.core_tol'):.2f}); cap short by {short:.2f}, "
           f"least cap length {V('cap.len') + short:.2f}",
           ">= 2 x wall; dL - core_tol >= 0", "cap sized on 2 x 16 faces against 2 x 29 bodies", f"{Lc:.1f} - {stack:.1f} = {Lc - stack:.1f}", Lc - stack < 0,
           S("cap.core") + "; " + S("cap.wall") + "; " + S("cap.len"))


# ================================================================ T12a-14
def stl_mesh(path):
    with open(path, "rb") as f:
        f.read(80); n = int(np.frombuffer(f.read(4), np.uint32)[0])
        dt = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
        d = np.frombuffer(f.read(n * 50), dt)
    return d["v"].astype(np.float64)


def mf3_mesh(path):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("3D/3dmodel.model"))
    ns = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}
    obj = root.find(".//m:object", ns)
    vs = np.array([[float(v.get("x")), float(v.get("y")), float(v.get("z"))] for v in obj.find(".//m:vertices", ns)])
    ts = np.array([[int(t.get("v1")), int(t.get("v2")), int(t.get("v3"))] for t in obj.find(".//m:triangles", ns)])
    tr = [float(x) for x in root.find(".//m:item", ns).get("transform").split()]
    M = np.array(tr).reshape(4, 3)
    vw = vs @ M[:3] + M[3]
    return vs[ts], vw[ts]


def mesh_stats(T):
    vol = float(np.einsum("ij,ij->i", T[:, 0], np.cross(T[:, 1], T[:, 2])).sum() / 6)
    P = T.reshape(-1, 3)
    lo, hi = P.min(0), P.max(0)
    return abs(vol), lo, hi, P


def key_d(P, zs):
    # zs: z shift into the N42 frame; diameters about the xy bbox centre
    c = 0.5 * (P[:, :2].min(0) + P[:, :2].max(0))
    r = np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]); z = P[:, 2] + zs
    brim = 2 * r[(z > 21.5) & (z < 27.5)].max()
    tube = 2 * r[(z > -18.0) & (z < 5.0)].max()
    bore = 2 * r[(z > 0.0) & (z < 20.0) & (r > 30.0)].min()
    return brim, tube, bore


def t14():
    N = Y["flange_n42"]
    ref = dict(vol=V("flange_n42.volume"), ext=np.array([2 * V("flange_n42.xy_half")] * 2 + [V("flange_n42.z")[1] - V("flange_n42.z")[0]]),
               zlo=V("flange_n42.z")[0], zhi=V("flange_n42.z")[1], d=(V("flange_n42.brim_od"), V("flange_n42.tube_od"), V("flange_n42.bore")))
    T = stl_mesh(os.path.join(HERE, V("files.flange_stl")))
    vol, lo, hi, P = mesh_stats(T)
    ext = hi - lo
    dv = vol / ref["vol"] - 1
    de = np.abs(ext - ref["ext"]).max(); dz = max(abs(lo[2] - ref["zlo"]), abs(hi[2] - ref["zhi"]))
    kd = key_d(P, 0.0)
    dd = max(abs(a - b) for a, b in zip(kd, ref["d"]))
    ok = abs(dv) <= 0.01 and max(de, dz) <= 0.5 and dd <= 0.5
    # R3: Flange.3mf (object frame, z offset back by source_offset_z 3.4595)
    T3o, T3w = mf3_mesh(V("files.flange_3mf"))
    v3, lo3, hi3, P3 = mesh_stats(T3o)
    _, lo3w, hi3w, _ = mesh_stats(T3w)
    zs = ref["zlo"] - lo3[2]
    kd3 = key_d(P3, zs)
    dv3 = v3 / ref["vol"] - 1
    de3 = np.abs(np.sort(hi3 - lo3) - np.sort(ref["ext"])).max()
    dd3 = max(abs(a - b) for a, b in zip(kd3, ref["d"]))
    ok3 = abs(dv3) <= 0.01 and de3 <= 0.5 and dd3 <= 0.5
    # control: N42 scaled 1.02
    cdv = 1.02 ** 3 - 1; cde = 0.02 * ref["ext"].max()
    fired = abs(cdv) > 0.01 or cde > 0.5
    report("T12a-14", "H8", None, "PASS" if (ok and ok3) else "FAIL",
           f"STL vol {vol:.1f} ({100 * dv:+.3f}%), ext {np.round(ext, 3).tolist()} (max dev {max(de, dz):.3f}), "
           f"brim/tube/bore {kd[0]:.2f}/{kd[1]:.2f}/{kd[2]:.2f} (max dev {dd:.3f}); "
           f"3MF vol {v3:.1f} ({100 * dv3:+.3f}%), sorted ext dev {de3:.3f}, diameters dev {dd3:.3f}, placed z {lo3w[2]:.2f} to {hi3w[2]:.2f} (brim down)",
           "bbox 0.5 mm; volume 1%; diameters 0.5 mm", "N42 scaled 1.02", f"vol {100 * cdv:+.2f}%, ext +{cde:.2f}", fired,
           S("flange_n42.volume") + "; " + S("files.flange_stl") + "; " + S("files.flange_3mf"))


# ================================================================ T12a-15, 16, 17
def pullout(m, rpm, Vs):
    p = V(f"speed.{m}"); w = rpm * 2 * math.pi / 60; we = V("speed.nr") * w
    kt = p["Th"] / (math.sqrt(2) * p["Ir"]); E = kt * w; Vv = V("speed.mod") * Vs
    Z2 = p["R"] ** 2 + (we * p["L"]) ** 2
    disc_ = (p["R"] * E) ** 2 - Z2 * (E * E - Vv * Vv)
    if disc_ < 0:
        return 0.0
    I = (-p["R"] * E + math.sqrt(disc_)) / Z2
    I = max(0.0, min(I, math.sqrt(2) * p["Ir"]))
    return kt * I


def t15_17():
    i, g, eta, Vs, der = V("speed.i_d"), V("speed.g"), V("speed.eta"), V("speed.Vs"), V("speed.derate")
    n23 = V("speed.drill_rpm") * i * g
    hz = n23 / 60 * 200 * V("speed.microstep")
    load = V("speed.torque_design") / (3 * i * g * eta)
    po = der * pullout("m23", n23, Vs)
    frac = load / po
    m23 = V("speed.m23"); kt23 = m23["Th"] / (math.sqrt(2) * m23["Ir"])
    stall_cap = 3 * i * g * kt23 * V("speed.I_cap")
    po_drill_cap = stall_cap * der * eta
    cut_left = V("speed.pullout_margin") * po_drill_cap
    knee = next(r for r in range(0, 3000) if pullout("m23", r, Vs) < m23["Th"] - 1e-9)
    cpo = der * pullout("m23", 600, Vs)
    report("T12a-15", "H9", None, "PASS" if frac <= V("speed.pullout_margin") else "FAIL",
           f"n23 {n23:.0f} rpm, {hz:.0f} Hz at 1/{V('speed.microstep')}, 48 V; load {load:.3f} / derated pull-out {po:.3f} = {frac:.3f} "
           f"(knee {knee} rpm). R4 capped {V('speed.I_cap')} A: drill stall {stall_cap:.2f}, running pull-out at drill {po_drill_cap:.2f}, "
           f"cutter torque allowed at 0.5: {cut_left:.2f} N m (cutter torque not on file)",
           "<= 0.5 pull-out", "step rate past knee (600 rpm)", f"{load:.3f}/{cpo:.3f} = {load / cpo:.3f}", load / cpo > 0.5,
           S("speed.torque_design") + "; " + S("speed.eta") + "; " + S("speed.derate") + "; " + S("speed.I_cap"),
           "Under R4 the 10 N m is a hold limit; the running load is the cutter torque (PENDING 12.1b, must be <= 3.15 N m).")
    # T12a-16
    n17 = abs(V("speed.n17_idle"))
    po17 = der * pullout("m17", n17, Vs)
    knee17 = next(r for r in range(0, 20000, 10) if pullout("m17", r, Vs) < 0.5 * V("speed.m17")["Th"])
    lc = 0.5 * po17
    cpo17 = der * pullout("m17", knee17, Vs)
    report("T12a-16", "H10", None, "PENDING 12.1b" if V("speed.n17_running_load") is None else "?",
           f"n17 {n17:.0f} rpm; derated pull-out {po17:.3f} N m; running load not stated (MOTOR s4)",
           "<= 0.5 pull-out, PENDING 12.1b if no running load", f"threshold load {lc:.3f} at {knee17} rpm (past knee)",
           f"{lc:.3f}/{cpo17:.3f} = {lc / cpo17:.2f}", lc / cpo17 > 0.5, S("speed.n17_running_load") + "; " + S("speed.m17"),
           "RECHK corr. 3: rod running reaction 7.43 N m loads the capped drill set (12.1b).")
    # T12a-17
    Th = m23["Th"]
    T_hold = 3 * Th * i * g
    flag = "FLAG" if T_hold > V("speed.torque_design") else "no flag"
    capflag = "FLAG" if stall_cap > V("speed.torque_design") + 1e-9 else "no flag"
    c = V("speed.ctrl_flag_inputs")
    cT = 3 * c["T"] * c["i"] * c["g"]
    fired = (cT > 10) and not (3.0 > 10)
    report("T12a-17", "H11", None, f"{flag} (holding); {capflag} at {V('speed.I_cap')} A cap",
           f"3 T23 i g = {T_hold:.1f} N m at holding 1.9; {stall_cap:.2f} N m at the cap", "FLAG above 10 N m, never FAIL",
           "(1.0, 8, 1) = 24 must FLAG; 3 must not", f"{cT:.0f} FLAG; 3 no flag", fired,
           S("speed.torque_design") + "; " + S("speed.I_cap"), "R4: H11 passes when the cap is set.")


# ================================================================ T12a-18
def graph_eval(links, starts=None):
    out = {}
    bad = []
    for a, b, c, f in links:
        if a in out:
            bad.append(f"two outgoing links from {a}")
        out[a] = (b, c, f)
        if c != "C" or not str(f).strip():
            bad.append(f"{a}->{b} class {c} face '{f}'")
    open_ = []
    for s in (starts or list(out.keys())):
        cur, seen = s, set()
        while cur != "frame":
            if cur in seen or cur not in out:
                open_.append(f"{s} stops at {cur}")
                break
            seen.add(cur); cur = out[cur][0]
    return out, bad, open_


def flags(links):
    mp = V("chains.mesh_pairs")
    pairs = {(a, b) for a, b, _, _ in links} | {(b, a) for a, b, _, _ in links}
    return dict(drill_mesh=tuple(mp["drill"]) in pairs, iris_mesh=tuple(mp["iris"]) in pairs,
                bearing=any(a.startswith("bearing.*") or b.startswith("bearing.*") for a, b, _, _ in links))


def t18(cfg):
    C = Y["chains"]
    links = [tuple(x) for x in C[f"i_{cfg}"] + C["ii"] + C["iii"] + C["iv"]]
    starts = ["outer barrel", "PTFE sleeve", "drill flange+bevel", "inner barrel", "rod", "input spider"]
    _, bad, open_ = graph_eval(links, starts)
    fl = flags(links)
    exp = V("chains.expected_flags")[cfg]
    ok = not bad and not open_ and fl == exp
    W = V("weight.drill_kg_steel") * V("weight.gacc"); Wc = V("weight.drill_kg_cfpc") * V("weight.gacc")
    lim = V("weight.motor_shaft_limit")
    bv = bevel(V("bevel.Zg"), V("bevel.Zp"), V("bevel.m"))
    r_mean = bv["dp"] / 2 * (bv["R"] - V("bevel.b") / 2) / bv["R"]
    Ft = V("weight.T_cap_per_motor") * 1e3 / r_mean
    loads = ""
    if cfg == "A":
        res = []
        for tag, w in (("steel", W), ("CF-PC", Wc)):
            Fv = w / 3; F = math.hypot(Fv, Ft)
            a, L = V("weight.A_overhang"), V("weight.A_span")
            Fin = F * (L + a) / L; Fout = F * a / L
            bb = V("weight.A_bush"); p = Fin / (bb["d"] * bb["l"])
            vel = math.pi * bb["d"] * 1e-3 * V("speed.drill_rpm") * V("speed.i_d") / 60
            res.append(f"{tag}: pinion {F:.1f} N, inner bushing {Fin:.1f} N ({p:.2f} MPa, PV {p * vel:.3f}), outer {Fout:.1f} N")
        lm = V("weight.A_bush_limits")
        pmax = (math.hypot(W / 3, Ft) * (V("weight.A_span") + V("weight.A_overhang")) / V("weight.A_span")) / (V("weight.A_bush")["d"] * V("weight.A_bush")["l"])
        vel = math.pi * 0.012 * V("speed.drill_rpm") * V("speed.i_d") / 60
        ok_l = pmax <= lm["p"] and pmax * vel <= lm["PV"] and V("weight.A_motor_overhung") <= lim["F"]
        ok = ok and ok_l
        loads = "; ".join(res) + f"; limits p {lm['p']} MPa, PV {lm['PV']} (ASSUMED); NEMA 23 overhung {V('weight.A_motor_overhung'):.0f} N vs {lim['F']:.0f} (ASSUMED)"
    else:
        eq = V("weight.B_motor_radial") * V("weight.B_motor_lever") / lim["at"]
        loads = f"NEMA 23 equiv at 20 mm {eq:.1f} N vs {lim['F']:.0f} (ASSUMED); bearing axial {W:.1f} N ({Wc:.1f} CF-PC) vs {V('weight.B_bearing_rating'):.0f} (ASSUMED)"
        ok = ok and eq <= lim["F"] and W <= V("weight.B_bearing_rating")
    # controls
    nr = [l for l in links if "race balls" not in (l[0], l[1])]
    _, _, open_c1 = graph_eval(nr, ["rod"])
    ip = [l for l in links if not (l[0] == "iris bevel" and l[1] == "race balls")] + \
         [("iris bevel", "iris pinion", "C", "iris mesh"), ("iris pinion", "ring", "C", "NEMA 17 mount")]
    fired = bool(open_c1) and flags(ip)["iris_mesh"]
    lf = [tuple(x) for x in C["lift_stall_fault"]]
    report("T12a-18", "H12", cfg, "PASS" if ok else "FAIL",
           f"chains closed {not open_}; non-C or unnamed links {len(bad)}; flags {fl}; {loads}; "
           f"lift stall FAULT (not gated): {' -> '.join([lf[0][0]] + [l[1] for l in lf])} -> tip, iris mesh in path {flags(lf)['iris_mesh']}, "
           f"{V('weight.lift_stall_N'):.0f} N",
           f"closed, class C named; flags {exp}", "race removed opens (iii); iris pinion in (iii) reads iris mesh true",
           f"{open_c1}; iris mesh {flags(ip)['iris_mesh']}", fired,
           S("chains.expected_flags") + "; " + S("weight.drill_kg_steel") + "; " + S("weight.motor_shaft_limit"),
           f"Ft at r_mean {r_mean:.2f}: {Ft:.1f} N. Problems: {bad + open_}")


# ================================================================ T12a-19
def t19():
    Zp, Zg = V("bevel.Zp"), V("bevel.Zg")
    st = V("bevel.sense_stated")
    n23, n17 = V("speed.n23_idle"), V("speed.n17_idle")
    wd = st["drill"] * n23 * Zp / Zg
    wi = st["iris"] * n17 * Zp / Zg
    mis = abs(wd - wi) / abs(wd)
    wic = st["iris"] * n17 * Zp / (Zg + 1)
    misc = abs(wd - wic) / abs(wd)
    tol = V("speed.sync_tol")
    report("T12a-19", "H10", None, "PASS" if mis <= tol else "FAIL",
           f"omega_d.Z {wd:+.4f} rpm, omega_i.Z {wi:+.4f} rpm (n23 {n23:+.0f}, n17 {n17:+.0f}); mismatch {mis:.2e}; "
           f"rod iris-to-sun {V('speed.rod_ratio_iris_to_sun'):.0f}:1", f"<= {tol:.0e}", "i_i off by one tooth (Zg 97)",
           f"{misc:.2e}", misc > tol, S("speed.n17_idle") + "; " + S("speed.rod_ratio_iris_to_sun"))


# ================================================================ T12a-20
def t20():
    oid = V("barrels.outer_od") - 2 * V("barrels.outer_wall")
    iid = V("barrels.inner_od") - 2 * V("barrels.inner_wall")
    stack = V("barrels.inner_od") + 2 * V("barrels.ptfe_wall")
    d = abs(stack - oid)
    cl = (iid - V("barrels.core_max")) / 2
    cs = V("barrels.inner_od") + 2 * V("barrels.ptfe_ctrl_wall")
    report("T12a-20", "R7", None, "PASS" if (d <= 0.05 and cl > 0) else "FAIL",
           f"inner OD + 2 PTFE = {stack:.3f} vs outer ID {oid:.3f} (diff {d:.3f}); core radial clearance {cl:.3f} (inner ID {iid:.2f})",
           "0.05 mm; clearance > 0", "PTFE wall 1/16 in", f"diff {abs(cs - oid):.4f}", abs(cs - oid) > 0.05,
           S("barrels.inner_od") + "; " + S("barrels.outer_od"))


# ================================================================ T12a-21
def classify(shaft_max, shaft_min, hole_min, hole_max):
    if hole_min - shaft_max >= 0:
        return "clearance"
    if hole_max - shaft_min <= 0:
        return "interference"
    return "transition"


JOINT_OK = {"clearance": ("bonded", "fastened", "dowel", "bolted", "pinned"), "interference": ("press",), "transition": ("press", "bonded", "dowel")}


def t21():
    sp = V("joints.spigot"); bt = V("joints.barrel_id_tol")
    iso = V("joints.iso286_120_180")
    nom = V("barrels.inner_od") - 2 * V("barrels.inner_wall")
    iso_ok = [sp["es"], sp["ei"]] == iso["f7"] and [bt["ei"], bt["es"]] == iso["H11"]
    smax, smin = sp["d"] + sp["es"], sp["d"] + sp["ei"]
    hmin, hmax = nom + bt["ei"], nom + bt["es"]
    fc = classify(smax, smin, hmin, hmax)
    joint = V("joints.spider_joint")
    cons = any(w in joint for w in JOINT_OK[fc])
    meas = V("joints.spider_interface_measured")
    ok = iso_ok and cons and abs(sp["d"] - nom) < 1e-6
    cfc = classify(140.0, 140.0, hmin, hmax)
    ccons = any(w in "slip" for w in JOINT_OK[cfc])
    report("T12a-21", "R7", None, "PASS" if ok else "FAIL",
           f"spigot Ø{sp['d']} {sp['cls']} in ID {nom:.2f} {bt['cls']}: {fc}, {hmin - smax:.3f} to {hmax - smin:.3f}; joint '{joint}' consistent {cons}; "
           f"ISO 286 values match {iso_ok}; intake MEASURED spider diameters {meas} do not seat (168: {nom - 168:.2f}, 32: {nom - 32:.2f})",
           "fit and joint type stated and consistent; interface diameter present", "spider 140.0 with joint 'slip'",
           f"{cfc}, 'slip' consistent {ccons}", not ccons, S("joints.spigot") + "; " + S("joints.spider_interface_measured"),
           "Interface diameter is DECLARED (new spigot, fit H7); no MEASURED diameter seats.")


# ================================================================ T12a-22
def t22():
    sun_top = V("rod.sun_shaft_top_intake_z") + V("rod.cap_map_offset")
    bot = sun_top - V("rod.engagement")
    L = V("rod.top_zF") - bot
    dL = abs(L - V("rod.length_model"))
    eng_ok = V("rod.engagement") >= V("rod.engagement_min") and V("rod.socket_depth") >= V("rod.engagement")
    walls = {k: (b - V("rod.d")) / 2 for k, b in V("rod.bores_passed").items()}
    w_ok = min(walls.values()) >= V("rod.wall_min")
    ok = dL <= 0.5 and eng_ok and w_ok
    rod_c = V("rod.bores_passed")["drill_flange"] - 2
    cwall = (V("rod.bores_passed")["drill_flange"] - rod_c) / 2
    mismatch = "pinned" in V("rod.fit_H6_sun_joint_text") and "free" in V("rod.loft_sun_joint_text")
    report("T12a-22", "H6", None, "PASS" if ok else "FAIL",
           f"sun top z_F {sun_top:.2f}, rod bottom {bot:.2f}, length {L:.2f} vs model {V('rod.length_model')} (diff {dL:.3f}); "
           f"engagement {V('rod.engagement'):.0f} in socket {V('rod.socket_depth'):.0f}; walls " +
           ", ".join(f"{k} {v:.2f}" for k, v in walls.items()),
           "length 0.5 mm; engagement >= 15; wall >= 2", "rod OD = bore - 2", f"wall {cwall:.2f}", cwall < V("rod.wall_min"),
           S("rod.length_model") + "; " + S("rod.bores_passed") + "; " + S("rod.cap_map_offset"),
           f"Fit H6 sun row says '{V('rod.fit_H6_sun_joint_text')}'; Loftsman 5a says '{V('rod.loft_sun_joint_text')}'. Text mismatch: {mismatch}.")


# ================================================================ run
def rerun_only(ids):
    """rerun the named checks and replace only their rows in the filed JSON."""
    fn = {4: lambda: [t4(c) for c in ("A", "B")], 11: lambda: [t11(c) for c in ("A", "B")], 13: t13,
          18: lambda: [t18(c) for c in ("A", "B")], 22: t22}
    for i in ids:
        fn[i]()
    out = os.path.join(HERE, "step12.1a_check_results.json")
    J = json.load(open(out, encoding="utf-8"))
    keep = [r for r in J["results"] if int(r["id"].split("-")[1]) not in ids]
    J["results"] = sorted(keep + RESULTS, key=lambda r: (int(r["id"].split("-")[1]), r["config"] or ""))
    J["rerun"] = dict(date="2026-11-29", ids=[f"T12a-{i}" for i in ids], reason=sys.argv[3] if len(sys.argv) > 3 else "SE sign-off FIX 1 to 3")
    json.dump(J, open(out, "w", encoding="utf-8"), indent=1)
    R = J["results"]
    print(f"rerun {ids}: rows {len(RESULTS)}, PASS {sum(r['result'] == 'PASS' for r in RESULTS)}, "
          f"FAIL {sum(r['result'] == 'FAIL' for r in RESULTS)}; controls fired {sum(r['control']['fired'] for r in RESULTS)}/{len(RESULTS)}")
    print(f"file rows {len(R)}: PASS {sum(r['result'] == 'PASS' for r in R)}, FAIL {sum(r['result'] == 'FAIL' for r in R)}")
    print("SENTINEL step12.1a_checks rerun done")


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "--only":
    rerun_only([int(x) for x in sys.argv[2].split(",")])
elif __name__ == "__main__":
    t1(); t2(); t3()
    for c in ("A", "B"):
        t4(c)
    t5(); t7(); t8_10()
    for c in ("A", "B"):
        t11(c)
    t12(); t13(); t14(); t15_17()
    for c in ("A", "B"):
        t18(c)
    t19(); t20(); t21(); t22()
    RESULTS.sort(key=lambda r: (int(r["id"].split("-")[1]), r["config"] or ""))
    out = os.path.join(HERE, "step12.1a_check_results.json")
    json.dump(dict(run="2026-11-29", values="step12.1a_values.yaml", results=RESULTS), open(out, "w", encoding="utf-8"), indent=1)
    n = len(RESULTS)
    npass = sum(r["result"] == "PASS" for r in RESULTS)
    nfail = sum(r["result"] == "FAIL" for r in RESULTS)
    nctl = sum(r["control"]["fired"] for r in RESULTS)
    print(f"rows {n}: PASS {npass}, FAIL {nfail}, other {n - npass - nfail}; controls fired {nctl}/{n}")
    print("SENTINEL step12.1a_checks done")
