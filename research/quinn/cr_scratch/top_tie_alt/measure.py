import sys, math, json, traceback
sys.path.insert(0, "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt")
import FreeCAD as App, Part
import concept as C
OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt/"
L = open(OUT + "measure.txt", "w")
def log(s): L.write(s + "\n"); L.flush()
DZ_TOP, DZ_LO = 135.16, -500.0
try:
    d = App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/output/topend/jig_with_topend.FCStd")
    P = d.getObject("Poses"); log("pose_index saved %s dz %s" % (P.get("B1"), P.get("B2")))
    objs = {}
    for o in d.Objects:
        if o.TypeId != "App::Link": continue
        try: sh = o.Shape
        except Exception: continue
        if sh.isNull(): continue
        mov = any("Poses" in e[1] for e in o.ExpressionEngine)
        objs[o.Name] = (sh, mov)
    log("links %d moving %d" % (len(objs), sum(1 for v in objs.values() if v[1])))
    # 1. caps and towers in their own frame
    for k, az in (("a", 150.0), ("b", 30.0), ("c", 270.0)):
        for p in ("top_guide", "tower"):
            sh = C.rot(objs[f"{p}_{k}"][0], -az); bb = sh.BoundBox
            log(f"{p}_{k} az {az}: s {bb.XMin:.2f}..{bb.XMax:.2f} t {bb.YMin:.2f}..{bb.YMax:.2f} z {bb.ZMin:.2f}..{bb.ZMax:.2f}")
        sh = C.rot(objs[f"top_guide_{k}"][0], -az)
        holes = []
        for f in sh.Faces:
            if isinstance(f.Surface, Part.Cylinder):
                c = f.Surface.Center; a = f.Surface.Axis; bb = f.BoundBox
                holes.append((round(2 * f.Surface.Radius, 2), round(c.x, 1), round(c.y, 1), round(bb.ZMin, 1), round(bb.ZMax, 1), tuple(round(x, 2) for x in a)))
        for h in sorted(set(holes)): log(f"  cyl {k}: D {h[0]} s {h[1]} t {h[2]} z {h[3]}..{h[4]} axis {h[5]}")
        # tower top face pockets
        tw = C.rot(objs[f"tower_{k}"][0], -az)
        for f in tw.Faces:
            if isinstance(f.Surface, Part.Cylinder) and f.BoundBox.ZMax > 1880:
                log(f"  tower_{k} cyl D {2*f.Surface.Radius:.2f} at s {f.Surface.Center.x:.1f} t {f.Surface.Center.y:.1f} z {f.BoundBox.ZMin:.1f}..{f.BoundBox.ZMax:.1f}")
        if k != "c": continue
    # 2. keep-out: moving parts at top_stop
    log("--- moving parts reaching z >= 1902.55 at top_stop (top z, r range in plan at all z)")
    bins = [0.0] * 360; who = [""] * 360
    rows = []
    for n, (sh, mov) in sorted(objs.items()):
        if not mov: continue
        bb = sh.BoundBox
        ztop = bb.ZMax + DZ_TOP
        if ztop < 1902.55: 
            rows.append((n, ztop, None)); continue
        pts = [v.Point for v in sh.Vertexes]
        try:
            m = sh.tessellate(1.0)[0]; pts += m
        except Exception: pass
        rmax = 0.0
        for p in pts:
            r = math.hypot(p.x, p.y); a = int(math.degrees(math.atan2(p.y, p.x)) % 360) % 360
            rmax = max(rmax, r)
            if r > bins[a]: bins[a] = r; who[a] = n
        rows.append((n, ztop, rmax))
    for n, zt, rm in rows:
        if rm is not None: log(f"  {n}: top z at top_stop {zt:.2f}, bottom at capture_end {objs[n][0].BoundBox.ZMin + DZ_LO:.2f}, plan r max {rm:.2f}")
    log("  moving parts below 1902.55 at top_stop: " + ", ".join(f"{n} {zt:.1f}" for n, zt, rm in rows if rm is None and not n.startswith(("head_", "nut_", "te_race")))[:3000])
    log("--- plan keep-out per 10 deg sector (max r of moving parts that reach the band)")
    for a0 in range(0, 360, 10):
        i = max(range(a0, a0 + 10), key=lambda j: bins[j])
        log(f"  {a0:3d}-{a0+10:3d}: r {bins[i]:.2f} ({who[i]})")
    log(f"full-circle keep-out r max {max(bins):.2f} at {bins.index(max(bins))} deg ({who[bins.index(max(bins))]})")
    # fixed parts above 1902.55
    log("--- fixed parts with material above z 1902.55")
    for n, (sh, mov) in sorted(objs.items()):
        if mov: continue
        bb = sh.BoundBox
        if bb.ZMax > 1902.6:
            rr = max(math.hypot(v.Point.x, v.Point.y) for v in sh.Vertexes) if sh.Vertexes else 0
            rn = min(math.hypot(v.Point.x, v.Point.y) for v in sh.Vertexes) if sh.Vertexes else 0
            log(f"  {n}: z {bb.ZMin:.2f}..{bb.ZMax:.2f} vertex r {rn:.1f}..{rr:.1f}")
    # 3. concept
    ring, segs, pl = C.build()
    log("--- concept: ring valid %s solids %d volume %.0f cm3 (mass PLA 1.24 g/cm3 solid %.0f g)" % (ring.isValid(), len(ring.Solids), ring.Volume / 1000, ring.Volume / 1000 * 1.24))
    for k, s in segs.items():
        bb = s.BoundBox
        # bed fit: best plan rotation
        best = min(((C.rot(s, -a).BoundBox.XLength, C.rot(s, -a).BoundBox.YLength, a) for a in range(0, 180, 5)), key=lambda x: max(x[0], x[1]))
        log(f"  {k}: solids {len(s.Solids)} vol {s.Volume/1000:.0f} cm3 z {bb.ZMin:.2f}..{bb.ZMax:.2f} plan bbox best {best[0]:.1f} x {best[1]:.1f} x {bb.ZLength:.1f} at spin {best[2]}")
    Part.export([ring], OUT + "concept_ring.step")
    prism = C.plan_prism()
    gaps = []
    for n, (sh, mov) in objs.items():
        if not mov or n.startswith("te_race"): continue
        if sh.BoundBox.ZMax + DZ_TOP < C.Z0 - C.RIB_D - 1: continue
        dd = prism.distToShape(sh)[0]
        gaps.append((dd, n))
    gaps.sort()
    log("--- concept plan gap to moving parts (all poses: tall prism of the ring plan vs part)")
    for dd, n in gaps[:15]: log(f"  {n}: {dd:.2f}")
    log("--- concept gap to fixed parts (ring solid)")
    fx = []
    for n, (sh, mov) in objs.items():
        if mov or sh.BoundBox.ZMax < 1880: continue
        fx.append((ring.distToShape(sh)[0], n))
    fx.sort()
    for dd, n in fx[:15]: log(f"  {n}: {dd:.2f}")
    # jackscrew vertical path
    for az in C.TOWERS:
        js = C.rot(Part.makeCylinder(14.0, 900, App.Vector(205, 0, 1949.71)), az)
        log(f"  vertical D28 path over the screw at az {az}: gap to ring {ring.distToShape(js)[0]:.2f}")
    log("MEASURE_OK")
except Exception:
    log(traceback.format_exc()); log("MEASURE_FAIL")
L.close()
