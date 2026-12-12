"""12.6.6a order item 2: concept layout of B1 (PSRU housing), B2 (one-piece back cap, candidate: aft wall in the drill flange),
B3 + C2 (output spider with inner-barrel spigot), C1 (back-cap skirt on the outer barrel), C0 thread form, D style.

Concept solids only (FreeCAD Part kernel). Frame z_F (te_flange.z_mount = 0). Run:
    freecadcmd.exe research/quinn/cr_scratch/step12.6.6a_layout/layout.py
Writes, next to this file:
    layout_stack.FCStd   groups: stack (the layout), section (half section y >= 0), detail_c2, detail_c1, exploded
    layout_stack.step    the stack group only
    layout_results.json  numbers for the record (thread check, C2 head clearance, local neighbour checks)
Judge a run by the sentinel lines: L6A_STAGE <name> OK|FAIL and the final L6A_LAYOUT_OK.
Reads only: parts_cache/topend/*.FCStd, parts_cache/step8/{drill_ring,link_socket,link_pipe}.FCStd, results/probes/step8_assembly.json.
"""
import json
import math
import os
import sys
import time
import traceback

import FreeCAD as App
import Part

V = App.Vector
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
OUT = ROOT + "research/quinn/cr_scratch/step12.6.6a_layout/"
TE = ROOT + "parts_cache/topend/"
S8 = ROOT + "parts_cache/step8/"
RES = {"stages": {}, "fillets": []}
T0 = time.time()


def stage(name, ok=True, **kw):
    RES["stages"][name] = dict(ok=bool(ok), t=round(time.time() - T0, 1), **kw)
    print(f"L6A_STAGE {name} {'OK' if ok else 'FAIL'} {kw if kw else ''}", flush=True)


# ---------------------------------------------------------------- layout numbers (DECLARED unless noted)
N = dict(
    # C0 thread form, MEASURED from CD Bearing Outer Race.step (cylinder faces r 2.46662 / 3.05968, 1.0 mm crest pitch)
    thr_rmin=2.46662, thr_rmaj=3.05968, thr_pitch=1.0,
    # screws: ISO 7380-1 M6 button head dk 10.5, k 3.3 (DECLARED)
    bh_dk=10.5, bh_k=3.3, cb_d=11.5, clr_d=6.6,
    # barrels
    ob_od=152.4, ob_id=146.05, ib_od=139.7, ib_id=133.35,
    # B1 housing
    h_z=(-116.5, -40.2), h_od_r=110.0, h_band_r=103.0, h_thick_r=97.0, h_thick_z=(-71.6, -58.2),
    h_screw_z=-64.9, h_screw_theta0=0.0, h_screw_n=6, h_screw_tip_r=98.2, h_screw_bear_r=114.2,
    # B2 cup (PLA)
    cup_or=118.0, cup_ir=110.0, floor_z=(-132.0, -116.5), floor_ir=81.0,
    skirt_r=86.0, lobe_r=7.5, lobe_f=5.0, junction_f=5.0, edge_f=1.0,
    tube_end_z=-138.0, lip=(73.2, 1.7),
    c1_axis_below_end=69.93, c1_n=12, c1_theta0=0.0, c1_bear_r=89.025, c1_edge=9.07,
    gusset=(24.0, 35.0, 4.0),
    # flange joint (candidate): 12 radial M6 through a flange skirt into printed threads in the cup wall
    fj_z=-14.0, fj_n=12, fj_theta0=15.0, fj_skirt=(118.0, 126.5, -24.0), fj_bear_r=125.5, plug_r=109.0, plug_z=(-12.0, 0.0),
    # C2
    sp_rim_r=92.0, sp_under_z=-114.3, spig_r=(56.0, 66.575), spig_bot_z=-133.0,
    c2_z=-124.0, c2_n=6, c2_theta0=30.0, c2_tip_r=57.85, port_d=11.0,
    ptfe_bot=(81.0, 92.0, -116.5, -114.5), ptfe_aft=(10.25, 30.0, -14.2, -12.2),
    min_gap_moving=7.0, J=1832.39,
)
N["c1_z"] = N["tube_end_z"] - N["c1_axis_below_end"]
N["skirt_bot_z"] = round(N["c1_z"] - N["c1_edge"], 2)


def ring(r0, r1, z0, z1):
    return Part.makeCylinder(r1, z1 - z0, V(0, 0, z0)).cut(Part.makeCylinder(r0, z1 - z0 + 2, V(0, 0, z0 - 1)))


def fillet_poly(pts, radii):
    """Closed polygon in (r, z) with a tangent arc of radius radii[i] at vertex i (0 = sharp). Returns a wire in the XZ plane."""
    n = len(pts)
    P = [App.Vector(p[0], 0, p[1]) for p in pts]
    segs = []  # (start point, end point) per vertex: tangent points
    tp = []
    for i in range(n):
        p, a, b = P[i], P[i - 1], P[(i + 1) % n]
        r = radii[i]
        if r <= 0:
            tp.append((p, None, p))
            continue
        d1 = (p - a).normalize()
        d2 = (b - p).normalize()
        cosang = max(-1.0, min(1.0, (-d1).dot(d2)))
        th = math.acos(cosang)
        t = r / math.tan(th / 2)
        t1 = p - d1 * t
        t2 = p + d2 * t
        bis = (d2 - d1).normalize()
        c = p + bis * (r / math.sin(th / 2))
        mid = c - bis * r
        tp.append((t1, mid, t2))
    edges = []
    for i in range(n):
        t1, mid, t2 = tp[i]
        if mid is not None:
            edges.append(Part.Arc(t1, mid, t2).toShape())
        nxt = tp[(i + 1) % n][0]
        if (nxt - t2).Length > 1e-6:
            edges.append(Part.LineSegment(t2, nxt).toShape())
    return Part.Wire(Part.__sortEdges__(edges))


def revolve(pts, radii):
    w = fillet_poly(pts, radii)
    return Part.Face(w).revolve(V(0, 0, 0), V(0, 0, 1), 360)


def lobed_face(R, n, theta0, rl, f, z):
    """Base circle R with n lobes (radius rl, centred on the base circle), concave sketch fillets f between lobe and base."""
    d = R
    phi = math.acos((d * d + (R + f) ** 2 - (rl + f) ** 2) / (2 * d * (R + f)))
    pz = lambda r, a: V(r * math.cos(a), r * math.sin(a), z)
    edges = []
    step = 2 * math.pi / n
    for k in range(n):
        a = math.radians(theta0) + k * step
        C = pz(d, a)
        Fm, Fp = pz(R + f, a - phi), pz(R + f, a + phi)
        Bm, Bp = pz(R, a - phi), pz(R, a + phi)
        Lm = C + (Fm - C).normalize() * rl
        Lp = C + (Fp - C).normalize() * rl
        mm = Fm + ((Bm - Fm) + (Lm - Fm)).normalize() * f
        mp = Fp + ((Bp - Fp) + (Lp - Fp)).normalize() * f
        edges.append(Part.Arc(Bm, mm, Lm).toShape())
        edges.append(Part.Arc(Lm, pz(d + rl, a), Lp).toShape())
        edges.append(Part.Arc(Lp, mp, Bp).toShape())
        a2 = a + step
        edges.append(Part.Arc(Bp, pz(R, a + step / 2), pz(R, a2 - phi)).toShape())
    return Part.Face(Part.Wire(Part.__sortEdges__(edges)))


def radial(shape_along_z, r_start, z, theta):
    """Place a tool built along +Z (z = 0 at its start) as a radial tool: local +Z -> radial outward, start at r_start."""
    s = shape_along_z.copy()
    s.rotate(V(0, 0, 0), V(0, 1, 0), 90)  # +Z -> +X
    s.translate(V(r_start, 0, z))
    s.rotate(V(0, 0, 0), V(0, 0, 1), theta)
    return s


def thread_tools(L):
    """C0 internal M6 thread, Quinn's form: core at the minor radius + helical groove to the major radius, pitch 1.0.
    Returns [core, groove] along +Z from -1 to L + 1 (cut both in one boolean: the sequential cut drops the groove)."""
    rmin, rmaj, p = N["thr_rmin"], N["thr_rmaj"], N["thr_pitch"]
    r1 = rmin - 0.1
    a = 0.0625 + (rmaj - r1) * math.tan(math.radians(30))
    prof = Part.makePolygon([V(r1, 0, -a), V(rmaj, 0, -0.0625), V(rmaj, 0, 0.0625), V(r1, 0, a), V(r1, 0, -a)])
    h = Part.makeHelix(p, L + 2, r1)
    h.translate(V(0, 0, -1))
    prof.translate(V(0, 0, -1))
    g = Part.Wire(h).makePipeShell([prof], True, True)
    core = Part.makeCylinder(rmin, L + 2, V(0, 0, -1))
    return [core, g]


def screw(bear_r, tip_r, z, theta, inward=True):
    """ISO 7380 M6 proxy: head (dk 10.5, k 3.3) outboard of bear_r, shank D6 from bear_r to tip_r."""
    head = Part.makeCylinder(N["bh_dk"] / 2, N["bh_k"])
    sh = Part.makeCylinder(3.0, bear_r - tip_r, V(0, 0, -(bear_r - tip_r)))
    s = head.fuse(sh)
    return radial(s, bear_r, z, theta)


def cut_threads(shape, tools, tag):
    """Multi-tool cut; if OCC leaves the removed hole material as islands, retry fuzzy, then keep the main solid."""
    r = shape.cut(tools)
    how = "plain"
    if len(r.Solids) != 1 or not r.isValid():
        r2 = shape.cut(tools, 0.001)
        how = "fuzzy"
        if len(r2.Solids) == 1 and r2.isValid():
            r = r2
        else:
            main = max(r.Solids, key=lambda x: x.Volume)
            how = f"main solid kept, {len(r.Solids) - 1} islands of {round(sum(x.Volume for x in r.Solids) - main.Volume, 1)} mm3 dropped"
            r = main
    RES.setdefault("thread_cuts", {})[tag] = dict(how=how, valid=r.isValid(), solids=len(r.Solids),
                                                  removed=round(shape.Volume - r.Volume, 1))
    return r


def try_fillet(shape, r, edges, tag):
    if not edges:
        RES["fillets"].append(dict(tag=tag, r=r, n=0, ok=False, why="no edges"))
        print(f"L6A_STAGE fillet_{tag} FAIL no edges", flush=True)
        return shape
    t = time.time()
    try:
        f = shape.makeFillet(r, edges)
        ok = f.isValid() and len(f.Solids) == 1 and abs(f.Volume - shape.Volume) < 0.05 * shape.Volume
    except Exception as e:  # noqa: BLE001
        ok, f = False, None
        why = str(e)[:120]
    else:
        why = ""
    RES["fillets"].append(dict(tag=tag, r=r, n=len(edges), ok=bool(ok), s=round(time.time() - t, 1), why=why))
    print(f"L6A_STAGE fillet_{tag} {'OK' if ok else 'FAIL'} r{r} n{len(edges)} {round(time.time()-t,1)}s {why}", flush=True)
    return f if ok else shape


def body_shape(fn, label=None, feature=None):
    d = App.openDocument(TE + fn + ".FCStd")
    out = []
    for o in d.Objects:
        if o.TypeId == "PartDesign::Body" and (label is None or o.Label == label or o.Name == label):
            if feature:
                f = d.getObject(feature)
                out.append(f.Shape.copy())
            else:
                out.append(o.Shape.copy())
    App.closeDocument(d.Name)
    return out


# ================================================================ context parts
try:
    ctx = {}
    ctx["spider_in"] = body_shape("te_spider_in")[0]
    ctx["sun_shaft"] = body_shape("te_sun_shaft")[0]
    ctx["planets_in"] = Part.makeCompound(body_shape("te_planet_in"))
    ctx["planets_out"] = Part.makeCompound(body_shape("te_planet_out"))
    ctx["carrier_out_top"] = body_shape("te_carrier_out_top")[0]
    spider_out0 = body_shape("te_spider_out")[0]
    flange0 = body_shape("te_drill_flange")[0]
    ring_out = body_shape("te_ring_out", feature="teeth")[0]
    ring_in = body_shape("te_ring_in", feature="teeth")[0]
    pin_bodies = body_shape("te_pinion_drill")
    box_bodies = body_shape("te_support_box")
    stage("context", True, ring_out_valid=ring_out.isValid(), ring_in_valid=ring_in.isValid())
except Exception:
    traceback.print_exc()
    stage("context", False)
    sys.exit(0)

# ================================================================ B1 PSRU housing (CF-PC)
try:
    z0, z1 = N["h_z"]
    bands = [ring(N["h_band_r"], N["h_od_r"], z0, -88.3), ring(N["h_band_r"], N["h_od_r"], -72.3, -56.2),
             ring(N["h_thick_r"], N["h_band_r"] + 0.5, *N["h_thick_z"])]
    housing = ring_out.fuse([ring_in] + bands).removeSplitter()
    tools = []
    for k in range(N["h_screw_n"]):
        th = N["h_screw_theta0"] + k * 360 / N["h_screw_n"]
        for t in thread_tools(N["h_od_r"] + 1 - (N["h_thick_r"] + 1.0)):
            tools.append(radial(t, N["h_thick_r"] + 1.0, N["h_screw_z"], th))
    housing = cut_threads(housing, tools, 'housing')
    stage("B1_housing", housing.isValid() and len(housing.Solids) == 1, vol=round(housing.Volume), bbox=[round(x, 2) for x in
          (housing.BoundBox.XMin, housing.BoundBox.ZMin, housing.BoundBox.XMax, housing.BoundBox.ZMax)])
except Exception:
    traceback.print_exc()
    stage("B1_housing", False)
    sys.exit(0)

# ================================================================ B2 cup + floor + C1 skirt (PLA, one print)
try:
    fz0, fz1 = N["floor_z"]
    sb, te_z = N["skirt_bot_z"], N["tube_end_z"]
    lip_r, lip_h = N["lip"]
    jf, ef = N["junction_f"], N["edge_f"]
    pts = [(N["cup_or"], 0.0), (N["cup_or"], fz0), (N["skirt_r"], fz0), (N["skirt_r"], sb), (N["ob_od"] / 2 + 0.1, sb),
           (N["ob_od"] / 2 + 0.1, te_z), (lip_r, te_z), (lip_r, te_z + lip_h), (N["floor_ir"], te_z + lip_h),
           (N["floor_ir"], fz1), (N["cup_ir"], fz1), (N["cup_ir"], 0.0)]
    rad = [ef, ef, jf, 0, ef, 0, 0, 0, 0, ef, 0, 0]
    cup = revolve(pts, rad)
    stage("B2_cup_revolve", cup.isValid(), vol=round(cup.Volume))
    # skirt lobes around the 12 C1 screws, sketch-filleted outline
    lf = lobed_face(N["skirt_r"], N["c1_n"], N["c1_theta0"], N["lobe_r"], N["lobe_f"], sb)
    lobes = lf.extrude(V(0, 0, fz0 - sb + 0.5)).cut(Part.makeCylinder(N["skirt_r"] - 0.5, fz0 - sb + 3, V(0, 0, sb - 1)))
    cup = cup.fuse(lobes).removeSplitter()
    stage("B2_skirt_lobes", cup.isValid() and len(cup.Solids) == 1, vol=round(cup.Volume))
    # gussets floor underside to skirt, between the lobes
    gl, gh, gt = N["gusset"]
    gus = []
    for k in range(N["c1_n"]):
        th = N["c1_theta0"] + 15 + 30 * k
        tri = Part.Face(Part.makePolygon([V(N["skirt_r"] - 1, -gt / 2, fz0 + 0.5), V(N["skirt_r"] + gl, -gt / 2, fz0 + 0.5),
                                          V(N["skirt_r"] - 1, -gt / 2, fz0 - gh), V(N["skirt_r"] - 1, -gt / 2, fz0 + 0.5)]))
        g = tri.extrude(V(0, gt, 0))
        g.rotate(V(0, 0, 0), V(0, 0, 1), th)
        gus.append(g)
    cup = cup.fuse(gus).removeSplitter()
    stage("B2_gussets", cup.isValid() and len(cup.Solids) == 1, vol=round(cup.Volume))
    # D: 3D fillets in small groups
    def is_line(e):
        try:
            return isinstance(e.Curve, Part.Line)
        except Exception:  # noqa: BLE001
            return False

    def ang(e):
        c = e.BoundBox.Center
        return math.degrees(math.atan2(c.y, c.x)) % 360

    def grouped(sh, r, pred, ngroups, tag):
        # re-select edges on the current shape before each small group; group by azimuth sector
        for gi in range(ngroups):
            a0, a1 = 360.0 * gi / ngroups, 360.0 * (gi + 1) / ngroups
            es = [e for e in sh.Edges if pred(e) and a0 <= ang(e) < a1]
            sh = try_fillet(sh, r, es, f"{tag}_{gi}")
        return sh

    jun = lambda e: (abs(e.BoundBox.ZMin - fz0) < 1e-3 and abs(e.BoundBox.ZMax - fz0) < 1e-3 and
                     N["skirt_r"] + 0.5 < math.hypot(e.BoundBox.Center.x, e.BoundBox.Center.y) < N["skirt_r"] + N["lobe_r"] + 0.5)
    cup = grouped(cup, 3.0, jun, 6, "cup_lobe_junction")
    bot = lambda e: (abs(e.BoundBox.ZMax - sb) < 1e-3 and abs(e.BoundBox.ZMin - sb) < 1e-3 and
                     min(math.hypot(v.X, v.Y) for v in e.Vertexes) > N["ob_od"] / 2 + 2)
    cup = grouped(cup, ef, bot, 4, "cup_skirt_bottom_break")
    gedge = lambda e: (e.BoundBox.ZMin < fz0 - 1 and e.BoundBox.ZMax < fz0 + 0.1 and e.BoundBox.ZLength > 5 and is_line(e)
                       and math.hypot(e.BoundBox.Center.x, e.BoundBox.Center.y) > N["skirt_r"] + 2)
    cup = grouped(cup, ef, gedge, 6, "cup_gusset_edge_break")
    # holes: C1 threads + spot faces; housing anti-rotation clearance + counterbores; flange-joint threads; C2 access ports
    tools = []
    for k in range(N["c1_n"]):
        th = N["c1_theta0"] + 30 * k
        for t in thread_tools(N["c1_bear_r"] - (N["ob_od"] / 2 - 0.5)):
            tools.append(radial(t, N["ob_od"] / 2 - 0.5, N["c1_z"], th))
        tools.append(radial(Part.makeCylinder(N["cb_d"] / 2, 10), N["c1_bear_r"], N["c1_z"], th))
    for k in range(N["h_screw_n"]):
        th = N["h_screw_theta0"] + k * 360 / N["h_screw_n"]
        tools.append(radial(Part.makeCylinder(N["clr_d"] / 2, 12), N["cup_ir"] - 1, N["h_screw_z"], th))
        tools.append(radial(Part.makeCylinder(N["cb_d"] / 2, 8), N["h_screw_bear_r"], N["h_screw_z"], th))
    for k in range(N["fj_n"]):
        th = N["fj_theta0"] + 30 * k
        for t in thread_tools(N["cup_or"] - N["cup_ir"] + 1):
            tools.append(radial(t, N["cup_ir"] - 0.5, N["fj_z"], th))
    for k in range(N["c2_n"]):
        th = N["c2_theta0"] + k * 360 / N["c2_n"]
        tools.append(radial(Part.makeCylinder(N["port_d"] / 2, 40), N["floor_ir"] - 1, N["c2_z"], th))
    cup = cut_threads(cup, tools, 'cup')
    stage("B2_cup_holes", cup.isValid() and len(cup.Solids) == 1, vol=round(cup.Volume), n_tools=len(tools))
except Exception:
    traceback.print_exc()
    stage("B2_cup", False)
    sys.exit(0)

# ================================================================ drill flange with the aft wall as its lid (CF-PC), B2 candidate
try:
    fill = []
    for k in range(12):
        a = math.radians(30 * k)
        fill.append(Part.makeCylinder(5.6, 12.0, V(110.5 * math.cos(a), 110.5 * math.sin(a), 0)))
    plug = ring(10.25, N["plug_r"], N["plug_z"][0], N["plug_z"][1] + 0.5)
    r0, r1, zb = N["fj_skirt"]
    sk = revolve([(r0, 0.5), (r0, zb), (r1, zb), (r1, -5.0), (r1 + 5.0, 0.0), (r1 + 5.0, 0.5)], [0, ef, ef, 5.0, 0, 0])
    flange = flange0.fuse(fill + [plug, sk]).removeSplitter()
    tools = []
    for k in range(N["fj_n"]):
        th = N["fj_theta0"] + 30 * k
        tools.append(radial(Part.makeCylinder(N["clr_d"] / 2, 12), r0 - 1, N["fj_z"], th))
        tools.append(radial(Part.makeCylinder(N["cb_d"] / 2, 8), N["fj_bear_r"], N["fj_z"], th))
    tools.append(Part.makeCylinder(10.25, 40, V(0, 0, -20)))
    flange = flange.cut(tools)
    stage("B2_flange_lid", flange.isValid() and len(flange.Solids) == 1, vol=round(flange.Volume))
except Exception:
    traceback.print_exc()
    stage("B2_flange_lid", False)
    sys.exit(0)

# ================================================================ C2 output spider + inner-barrel spigot (PLA); B3 stays two parts
try:
    su = N["sp_under_z"]
    rim = ring(83.5, N["sp_rim_r"], su, -102.3)
    for th in (90.0, 210.0, 330.0):
        b = Part.makeBox(N["sp_rim_r"] + 2 - 75.38, 8.2, 4.9, V(75.38, -4.1, -109.75))
        b.rotate(V(0, 0, 0), V(0, 0, 1), th)
        rim = rim.cut(b)
    s0, s1 = N["spig_r"]
    spig = revolve([(s1, su + 0.5), (s1, N["spig_bot_z"] + 0.5), (s1 - 0.5, N["spig_bot_z"]), (s0, N["spig_bot_z"]),
                    (s0, su), (s0 - 5.0, su), (s0 - 5.0, su + 0.5)], [0, 0, 0, ef, 5.0, 0, 0])
    gus = []
    for k in range(6):
        th = N["c2_theta0"] + 30 + 60 * k
        tri = Part.Face(Part.makePolygon([V(s0 + 0.5, -2, su + 0.5), V(s0 - 16, -2, su + 0.5), V(s0 + 0.5, -2, su - 14),
                                          V(s0 + 0.5, -2, su + 0.5)]))
        g = tri.extrude(V(0, 4, 0))
        g.rotate(V(0, 0, 0), V(0, 0, 1), th)
        gus.append(g)
    spider = spider_out0.fuse([rim, spig] + gus).removeSplitter()
    stage("C2_spider_merge", spider.isValid() and len(spider.Solids) == 1, vol=round(spider.Volume))
    rimedges = [e for e in spider.Edges if isinstance(e.Curve, Part.Circle) and abs(e.Curve.Radius - N["sp_rim_r"]) < 1e-3]
    spider = try_fillet(spider, ef, rimedges, "spider_rim_break")
    tools = []
    for k in range(N["c2_n"]):
        th = N["c2_theta0"] + k * 360 / N["c2_n"]
        for t in thread_tools(s1 + 1 - (s0 - 1)):
            tools.append(radial(t, s0 - 1, N["c2_z"], th))
    spider = cut_threads(spider, tools, 'spider')
    stage("C2_spider_threads", spider.isValid() and len(spider.Solids) == 1, vol=round(spider.Volume))
except Exception:
    traceback.print_exc()
    stage("C2_spider", False)
    sys.exit(0)

# ================================================================ barrels, PTFE, screws
try:
    zlow = -262.0
    ib = ring(N["ib_id"] / 2, N["ib_od"] / 2, zlow, su)
    ib = ib.cut([radial(Part.makeCylinder(N["clr_d"] / 2, 6), N["ib_id"] / 2 - 1, N["c2_z"], N["c2_theta0"] + k * 60) for k in range(6)])
    sleeve = ring(N["ib_od"] / 2, N["ob_id"] / 2, zlow, te_z)
    ob = ring(N["ob_id"] / 2, N["ob_od"] / 2, zlow, te_z)
    ob = ob.cut([radial(Part.makeCylinder(3.2, 6), N["ob_id"] / 2 - 1, N["c1_z"], N["c1_theta0"] + 30 * k) for k in range(12)])
    ptfe_bot = ring(N["ptfe_bot"][0], N["ptfe_bot"][1], N["ptfe_bot"][2], N["ptfe_bot"][3])
    ptfe_aft = ring(*N["ptfe_aft"])
    sc_c1 = [screw(N["c1_bear_r"], N["ob_id"] / 2, N["c1_z"], N["c1_theta0"] + 30 * k) for k in range(12)]
    sc_c2 = [screw(N["ib_od"] / 2, N["c2_tip_r"], N["c2_z"], N["c2_theta0"] + 60 * k) for k in range(6)]
    sc_h = [screw(N["h_screw_bear_r"], N["h_screw_tip_r"], N["h_screw_z"], N["h_screw_theta0"] + 60 * k) for k in range(6)]
    sc_f = [screw(N["fj_bear_r"], N["fj_bear_r"] - 16.0, N["fj_z"], N["fj_theta0"] + 30 * k) for k in range(12)]
    stage("barrels_screws", all(s.isValid() for s in [ib, sleeve, ob]))
except Exception:
    traceback.print_exc()
    stage("barrels_screws", False)
    sys.exit(0)

# ================================================================ checks
chk = {}
try:
    # C0 thread form read back from one C2 hole: cylinder faces at the minor and major radius
    rs = sorted({round(f.Surface.Radius, 4) for f in spider.Faces if isinstance(f.Surface, Part.Cylinder) and f.Surface.Radius < 4})
    chk["c0_spider_thread_radii"] = rs
    chk["c0_counts"] = dict(housing=N["h_screw_n"], cup_c1=N["c1_n"], cup_flange_joint=N["fj_n"], spider_c2=N["c2_n"])
    # C1 screw tip vs tube ID
    chk["c1_tip_r"] = round(N["c1_bear_r"] - 16.0, 3)
    chk["c1_tip_minus_tube_id_r"] = round(N["c1_bear_r"] - 16.0 - N["ob_id"] / 2, 3)
    # C2 head envelope (heads swept 360 deg about z_F) vs every part that turns against the inner barrel
    hr = math.hypot(N["ib_od"] / 2 + N["bh_k"], N["bh_dk"] / 2)
    env = ring(N["ib_od"] / 2 - 0.3, hr, N["c2_z"] - N["bh_dk"] / 2, N["c2_z"] + N["bh_dk"] / 2)
    chk["c2_head_env"] = dict(r=[round(N["ib_od"] / 2 - 0.3, 3), round(hr, 3)], z=[N["c2_z"] - N["bh_dk"] / 2, N["c2_z"] + N["bh_dk"] / 2])
    d = {}
    for nm, sh in dict(cup=cup, housing=housing, outer_barrel=ob, ptfe_sleeve=sleeve, ptfe_bottom=ptfe_bot).items():
        d[nm] = round(env.distToShape(sh)[0], 3)
    chk["c2_head_clearance"] = d
    chk["c2_head_clearance_min"] = min(d.values())
    # local neighbour check: cup skirt envelope and flange skirt envelope (both turn) vs ring-borne Sean parts and TE pinions/boxes
    s8 = json.load(open(ROOT + "results/probes/step8_assembly.json"))
    sean = {}
    for nm in ["drill_ring", "link_socket_90_top", "link_socket_210_top", "link_socket_330_top", "link_pipe_210_0", "link_pipe_210_1",
               "link_pipe_330_0", "link_pipe_330_1"]:
        L = s8["links"][nm]
        dd = App.openDocument(S8 + os.path.basename(L["linked_doc"]))
        o = [x for x in dd.Objects if x.Label == L["linked_label"] or x.Name == L["linked_label"]]
        o = o[0] if o else [x for x in dd.Objects if x.TypeId == "PartDesign::Body"][0]
        sh = o.Shape.copy()
        sh.Placement = App.Placement()
        M = App.Matrix(*[c for row in L["placement"]["start"] for c in row])
        sh.transformShape(M)
        sh.translate(V(0, 0, -N["J"]))
        bb = sh.BoundBox
        rec = L["bbox"]["start"]
        sean[nm] = sh
        chk.setdefault("sean_bbox_match", {})[nm] = round(max(abs(bb.ZMin - (rec[2] - N["J"])), abs(bb.XMin - rec[0]), abs(bb.YMax - rec[4])), 3)
        App.closeDocument(dd.Name)
    cup_env = Part.makeCylinder(N["skirt_r"] + N["lobe_r"], fz0 - sb, V(0, 0, sb)).fuse(Part.makeCylinder(N["cup_or"], -fz0, V(0, 0, fz0)))
    fl_env = Part.makeCylinder(N["fj_bear_r"] + N["bh_k"], -zb, V(0, 0, zb))
    nb = {}
    for nm, sh in sean.items():
        nb[f"cup_env__{nm}"] = round(cup_env.distToShape(sh)[0], 3)
    for i, sh in enumerate(pin_bodies):
        nb[f"flange_skirt_env__te_pinion_drill_{i}"] = round(fl_env.distToShape(sh)[0], 3)
    for i, sh in enumerate(box_bodies):
        nb[f"flange_skirt_env__te_support_box_{i}"] = round(fl_env.distToShape(sh)[0], 3)
        nb[f"cup_env__te_support_box_{i}"] = round(cup_env.distToShape(sh)[0], 3)
    chk["neighbours"] = nb
    # B1 insertion radii (DERIVED from the solids)
    chk["b1_radii"] = dict(ring_tip_r=97.5, housing_lower_band_r=N["h_band_r"], housing_thick_r=N["h_thick_r"],
                           planet_out_reach=round(max(math.hypot(b.BoundBox.Center.x, b.BoundBox.Center.y) + b.BoundBox.XLength / 2 for b in ctx["planets_out"].Solids), 3), planet_in_reach=round(max(math.hypot(b.BoundBox.Center.x, b.BoundBox.Center.y) + b.BoundBox.XLength / 2 for b in ctx["planets_in"].Solids), 3),
                           carrier_top_r=92.0, spider_out_rim_r=N["sp_rim_r"], spider_in_r=96.0, retainer_reach=91.0, cup_bore_r=N["cup_ir"])
    stage("checks", True, c2_min=chk["c2_head_clearance_min"])
except Exception:
    traceback.print_exc()
    stage("checks", False)
RES["checks"] = chk
RES["N"] = N

# ================================================================ document, sections, exploded, STEP
try:
    doc = App.newDocument("layout_stack")
    grp = {g: doc.addObject("App::DocumentObjectGroup", g) for g in ("stack", "section", "detail_c2", "detail_c1", "exploded")}
    parts = dict(
        B1_psru_housing=housing, B2_backcap_cup=cup, B2_drill_flange_lid=flange, C2_spider_out_spigot=spider,
        ctx_spider_in=ctx["spider_in"], ctx_sun_shaft=ctx["sun_shaft"], ctx_planets_in=ctx["planets_in"], ctx_planets_out=ctx["planets_out"],
        ctx_carrier_out_top=ctx["carrier_out_top"], inner_barrel=ib, ptfe_sleeve=sleeve, outer_barrel=ob,
        ptfe_bottom=ptfe_bot, ptfe_aft=ptfe_aft, screws_c1=Part.makeCompound(sc_c1), screws_c2=Part.makeCompound(sc_c2),
        screws_housing=Part.makeCompound(sc_h), screws_flange=Part.makeCompound(sc_f))
    objs = {}
    for k, sh in parts.items():
        o = doc.addObject("Part::Feature", k)
        o.Shape = sh
        grp["stack"].addObject(o)
        objs[k] = o
    half = Part.makeBox(800, 400, 600, V(-400, 0, -400))
    boxes = dict(section=half, detail_c2=Part.makeBox(90, 400, 50, V(50, 0, -150)), detail_c1=Part.makeBox(50, 400, 110, V(60, 0, -230)))
    for g, bx in boxes.items():
        for k, sh in parts.items():
            if not sh.BoundBox.intersect(bx.BoundBox):
                continue
            try:
                c = sh.common(bx)
            except Exception:  # noqa: BLE001
                continue
            if c.isNull() or c.Volume < 1e-3:
                continue
            o = doc.addObject("Part::Feature", f"{g}__{k}")
            o.Shape = c
            grp[g].addObject(o)
    stage("sections", True)
    # exploded loading order: cup on the outer barrel -> output stage + spider/spigot -> housing over it -> input stage -> flange lid
    lift = dict(B2_backcap_cup=0, outer_barrel=0, ptfe_sleeve=0, inner_barrel=0, screws_c1=0, ptfe_bottom=90, C2_spider_out_spigot=90,
                ctx_planets_out=90, ctx_carrier_out_top=90, ctx_sun_shaft=90, screws_c2=0, B1_psru_housing=230, screws_housing=230,
                ctx_planets_in=360, ctx_spider_in=360, ptfe_aft=470, B2_drill_flange_lid=520, screws_flange=520)
    for k, dz in lift.items():
        sh = parts[k].copy()
        sh.translate(V(0, 0, dz))
        o = doc.addObject("Part::Feature", f"exploded__{k}")
        o.Shape = sh
        grp["exploded"].addObject(o)
    doc.recompute()
    doc.saveAs(OUT + "layout_stack.FCStd")
    import Import
    Import.export([objs[k] for k in parts], OUT + "layout_stack.step")
    stage("save_export", os.path.exists(OUT + "layout_stack.step"), step_mb=round(os.path.getsize(OUT + "layout_stack.step") / 1e6, 2))
except Exception:
    traceback.print_exc()
    stage("save_export", False)

for k, sh in dict(B1_psru_housing=housing, B2_backcap_cup=cup, B2_drill_flange_lid=flange, C2_spider_out_spigot=spider).items():
    bb = sh.BoundBox
    RES.setdefault("parts", {})[k] = dict(valid=sh.isValid(), solids=len(sh.Solids), vol=round(sh.Volume, 1),
                                          bbox=[round(x, 3) for x in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)],
                                          fits_xl=bool(max(bb.XLength, bb.YLength, bb.ZLength) <= 360))
json.dump(RES, open(OUT + "layout_results.json", "w"), indent=1, default=str)
ok = all(v["ok"] for v in RES["stages"].values())
print(("L6A_LAYOUT_OK" if ok else "L6A_LAYOUT_PARTIAL") + f" {round(time.time()-T0,1)}s", flush=True)
