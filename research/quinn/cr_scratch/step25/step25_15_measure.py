# Step 25.15 Engineer: T1 to T8 on the sun socket and the cage output plate seat. Log: step25_15_measure.log.
# Run: "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" step25_15_measure.py
import os, math, time, traceback
import FreeCAD as App, Part, Mesh
V = App.Vector
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
HERE = ROOT + 'research/quinn/cr_scratch/step25/'
LOG = open(HERE + 'step25_15_measure.log', 'w')
def log(s): LOG.write(s + '\n'); LOG.flush()
A_C = 60.0

def hex_af_wire(pts):
    """Across flats of a closed hex polyline: mean of the distances between opposite flat lines (segments over 1.0 long)."""
    cx = sum(p.x for p in pts) / len(pts); cy = sum(p.y for p in pts) / len(pts)
    d = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        L = math.hypot(q.x - p.x, q.y - p.y)
        if L < 1.0: continue
        d.append(abs((q.x - p.x) * (cy - p.y) - (q.y - p.y) * (cx - p.x)) / L)
    return cx, cy, d

def sun_af(sun, z):
    sec = sun.slice(V(0, 0, 1), z)
    inner = min(sec, key=lambda w: w.BoundBox.DiagonalLength)
    pts = [v.Point for v in inner.OrderedVertexes]
    cx, cy, d = hex_af_wire(pts)
    return cx, cy, d

def measure(tag, S):
    sun, cl = S['sun'], S['plate']
    for z in (1735.0, 1786.0):
        cx, cy, d = sun_af(sun, z)
        log('T1 %s wg_sun z %.2f: socket centre (%.4f, %.4f), %d flats, apothems %s, across flats %.4f (min %.4f, max %.4f)' % (
            tag, z, cx, cy, len(d), ['%.4f' % x for x in d], 2 * sum(d) / len(d), 2 * min(d), 2 * max(d)))
    b = cl.optimalBoundingBox(False, False)
    # plate: planar faces normal to z
    zs = sorted(set(round(f.Surface.Position.z, 3) for f in cl.Faces if f.Surface.__class__.__name__ == 'Plane' and abs(abs(f.Surface.Axis.z) - 1) < 1e-9))
    log('T2 %s plate optimal box z %.3f to %.3f; planar z faces at %s' % (tag, b.ZMin, b.ZMax, zs))
    zb = b.ZMin
    top = [f for f in cl.Faces if f.Surface.__class__.__name__ == 'Plane' and abs(f.Surface.Position.z - 1736.89) < 1e-3]
    log('T2 %s plate underside z %.3f, plate top face z 1736.890 present %s, thickness %.3f' % (tag, zb, bool(top), 1736.89 - zb))
    # counterbore
    cyls = [f for f in cl.Faces if f.Surface.__class__.__name__ == 'Cylinder' and abs(f.Surface.Center.x) < 1e-6 and abs(f.Surface.Center.y) < 1e-6]
    for f in cyls:
        log('T3 %s axial cylinder on the axis: D %.4f, z %.3f to %.3f (%.3f deep)' % (tag, 2 * f.Surface.Radius, f.BoundBox.ZMin, f.BoundBox.ZMax, f.BoundBox.ZMax - f.BoundBox.ZMin))
    sec = cl.slice(V(0, 0, 1), 1733.89)
    rin = min(w.BoundBox.XLength for w in sec if abs(w.BoundBox.Center.x) < 1e-3 and abs(w.BoundBox.Center.y) < 1e-3) / 2
    log('T3 %s section z 1733.89: hole on the axis D %.4f' % (tag, 2 * rin))
    ax = Part.LineSegment(V(0, 0, 1729.0), V(0, 0, 1740.0)).toShape()
    inside = ax.common(cl)
    segs = [(e.BoundBox.ZMin, e.BoundBox.ZMax) for e in inside.Edges]
    log('T3 %s axis line z 1729.0 to 1740.0 inside the plate: %s, length %.4f' % (tag, ['%.3f..%.3f' % s for s in segs], sum(s[1] - s[0] for s in segs)))
    log('T3 %s points on the axis inside: z 1730.40 %s, z 1730.64 %s, z 1730.88 %s, z 1730.90 %s' % (tag,
        cl.isInside(V(0, 0, 1730.40), 1e-6, False), cl.isInside(V(0, 0, 1730.64), 1e-6, False), cl.isInside(V(0, 0, 1730.88), 1e-6, False), cl.isInside(V(0, 0, 1730.90), 1e-6, False)))
    return b

t0 = time.time()
try:
    doc = App.openDocument(ROOT + 'wolfrom_gearbox_16to1.FCStd')
    M = {o.Label: o.Shape.copy() for o in doc.Objects if o.TypeId == 'Part::Feature'}
    App.closeDocument(doc.Name)
    log('MODEL %d bodies' % len(M))
    sun, cl, cu, fl, rb = M['wg_sun'], M['wg_cage_output_plate'], M['wg_cage_top_plate'], M['wg_output_flange'], M['wg_planet_b_000']
    b = measure('FCStd', {'sun': sun, 'plate': cl})

    # T1 plate 1 STL
    m = Mesh.Mesh(ROOT + 'wolfrom_prints/plates/plate1_input_stage.stl')
    bb = m.BoundBox
    log('T1 plate1 STL: %d facets, box x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f' % (m.CountFacets, bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, bb.ZMax))
    for z in (16.0, 50.0):
        cs = m.crossSections([((0, 0, z), (0, 0, 1))], 1e-6)[0]
        best = None
        for pl in cs:
            pts = [V(p.x, p.y, 0) for p in pl]
            if len(pts) < 6: continue
            xs = [p.x for p in pts]; ys = [p.y for p in pts]
            cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
            rmax = max(math.hypot(p.x - cx, p.y - cy) for p in pts)
            if 9.0 < rmax < 9.6: best = (cx, cy, pts, rmax)
        if best is None: log('T1 plate1 STL z %.1f: no hex found' % z); continue
        cx, cy, pts, rmax = best
        w = []
        for i in range(6000):
            t = math.radians(i * 0.01); u = [p.x * math.cos(t) + p.y * math.sin(t) for p in pts]; w.append((max(u) - min(u), i * 0.01))
        af = min(w)
        log('T1 plate1 STL z %.2f: hex centre (%.3f, %.3f), %d points, corner r %.4f, across flats %.4f at %.2f deg, corner to corner %.4f' % (
            z, cx, cy, len(pts), rmax, af[0], af[1], max(w)[0]))

    # T4 posts
    for a in (0.0, 120.0, 240.0):
        x, y = A_C * math.cos(math.radians(a)), A_C * math.sin(math.radians(a))
        post = cl.common(Part.makeCylinder(9.5, 80, V(x, y, 1737.0)))
        pb = post.optimalBoundingBox(False, False)
        topf = [f for f in post.Faces if f.Surface.__class__.__name__ == 'Plane' and abs(f.Surface.Position.z - pb.ZMax) < 1e-3]
        rec = cu.common(Part.makeCylinder(12, 10, V(x, y, 1800)))
        log('T4 post %03d: top z %.3f (planar face %s), length above the plate top %.3f; distance to the cage top plate %.4f' % (
            a, pb.ZMax, bool(topf), pb.ZMax - 1736.89, post.distToShape(cu)[0]))
    recf = [f for f in cu.Faces if f.Surface.__class__.__name__ == 'Plane' and abs(f.Surface.Axis.z) > 0.999 and 1803 < f.Surface.Position.z < 1806]
    log('T4 cage top plate recess floor z %s; recess cylinders D %s' % (sorted(set(round(f.Surface.Position.z, 3) for f in recf)),
        sorted(set(round(2 * f.Surface.Radius, 3) for f in cu.Faces if f.Surface.__class__.__name__ == 'Cylinder' and abs(f.Surface.Radius - 9.0) < 0.2))))
    log('T4 plate optimal box z max %.4f (BoundBox z max %.4f)' % (b.ZMax, cl.BoundBox.ZMax))

    # T5 gaps
    sb = sun.optimalBoundingBox(False, False)
    hub = sun.common(Part.makeBox(60, 60, 8, V(-30, -30, 1729)))
    hubr = max(f.Surface.Radius for f in hub.Faces if f.Surface.__class__.__name__ == 'Cylinder')
    floor = cl.common(Part.makeCylinder(17.15, 2, V(0, 0, 1729.0)))
    flb = fl.optimalBoundingBox(False, False)
    fltop = [round(f.Surface.Position.z, 3) for f in fl.Faces if f.Surface.__class__.__name__ == 'Plane' and abs(f.Surface.Axis.z) > 0.999 and f.BoundBox.XLength > 150]
    log('T5 flange planar z faces over 150 wide: %s' % sorted(set(fltop)))
    fltop = 1730.09 if 1730.09 in fltop else float('nan')
    rbz = rb.optimalBoundingBox(False, False).ZMin
    g = {'sun hub end to floor': sb.ZMin - floor.optimalBoundingBox(False, False).ZMax,
         'sun hub end to floor (distToShape, hub slab vs floor)': hub.distToShape(floor)[0],
         'plate underside to flange plate top': b.ZMin - fltop,
         'plate top to rim B underside': rbz - 1736.89}
    cb = [f for f in cl.Faces if f.Surface.__class__.__name__ == 'Cylinder' and abs(f.Surface.Center.x) < 1e-6 and abs(f.Surface.Center.y) < 1e-6]
    rcb = min(f.Surface.Radius for f in cb)
    g['hub OD to counterbore (radial)'] = rcb - hubr
    g['plate underside to flange (distToShape, plate slab vs flange)'] = cl.common(Part.makeBox(200, 200, 1.0, V(-100, -100, 1730.3))).distToShape(fl.common(Part.makeBox(200, 200, 3.0, V(-100, -100, 1728.5))))[0]
    ring = cl.common(Part.makeCylinder(20, 7, V(0, 0, 1730.9)))
    g['hub OD to counterbore (distToShape, hub vs plate near the axis)'] = hub.distToShape(ring)[0]
    log('T5 sun hub r %.4f, hub end z %.4f; counterbore r %.4f; flange plate top z %.4f; rim B 000 underside z %.4f' % (hubr, sb.ZMin, rcb, fltop, rbz))
    for k, v in g.items(): log('T5 gap %s: %.4f' % (k, v))
    L = 1736.89 - sb.ZMin; d, D = 2 * hubr, 2 * rcb
    small = math.degrees(math.atan((D - d) / L))
    R = math.hypot(L, d); phi = math.atan2(L, d)
    exact = math.degrees(phi - math.acos(D / R))
    log('T5 hub engagement in the counterbore z %.3f to 1736.890: %.3f; tilt at two-point contact (L sin t + d cos t = D): %.3f deg; small-angle (D - d)/L: %.3f deg' % (sb.ZMin, L, exact, small))

    # T6 neighbour gaps (common volumes cited from check_wolfrom_16.log where it has the pair)
    NB = {'wg_cage_output_plate': ['wg_sun', 'wg_output_flange', 'wg_output_ring', 'wg_planet_b_000', 'wg_planet_b_120', 'wg_planet_b_240',
                                   'wg_planet_a_000', 'wg_planet_a_120', 'wg_planet_a_240', 'wg_ring_housing', 'wg_cage_top_plate',
                                   'wg_screw_m6_cage_a', 'wg_screw_m6_cage_b', 'wg_screw_m6_cage_c'],
          'wg_sun': ['wg_output_flange', 'wg_planet_a_000', 'wg_planet_a_120', 'wg_planet_a_240', 'wg_planet_b_000', 'wg_planet_b_120',
                     'wg_planet_b_240', 'wg_ring_housing', 'wg_cage_top_plate', 'wg_output_ring']}
    for a, lst in NB.items():
        for k in lst:
            t1 = time.time()
            A, B = M[a], M[k]
            v = 0.0
            if A.BoundBox.intersect(B.BoundBox):
                c = A.common(B); v = 0.0 if c.isNull() else c.Volume
            dd = A.distToShape(B)[0]
            log('T6 %s | %s: common %.4f mm3, smallest gap %.4f (%.1f s)' % (a, k, v, dd, time.time() - t1))

    # T7 root STEP read back
    t1 = time.time()
    st = Part.read(ROOT + 'wolfrom_gearbox_16to1.step')
    sols = st.Solids
    log('T7 STEP read back %.1f s: %d solids' % (time.time() - t1, len(sols)))
    def match(ref):
        return min(sols, key=lambda s: abs(s.Volume - ref.Volume) + (s.BoundBox.Center - ref.BoundBox.Center).Length)
    ss, sp = match(sun), match(cl)
    log('T7 matched sun vol %.2f (model %.2f), plate vol %.2f (model %.2f)' % (ss.Volume, sun.Volume, sp.Volume, cl.Volume))
    measure('STEP', {'sun': ss, 'plate': sp})

    # T8 individual print files
    m = Mesh.Mesh(ROOT + 'wolfrom_prints/individual/cage_output_plate_posts.stl')
    bb = m.BoundBox
    cs = m.crossSections([((0, 0, 0.25), (0, 0, 1))], 1e-6)[0]
    rads = []
    for pl in cs:
        xs = [p.x for p in pl]; ys = [p.y for p in pl]
        rads.append((max(xs) - min(xs)) / 2)
    log('T8 STL: shells %d, box z %.4f..%.4f (height %.4f), x %.3f..%.3f, y %.3f..%.3f; section z 0.25 loops %d, half widths %s' % (
        m.countComponents(), bb.ZMin, bb.ZMax, bb.ZLength, bb.XMin, bb.XMax, bb.YMin, bb.YMax, len(cs), ['%.3f' % r for r in rads]))
    st = Part.read(ROOT + 'wolfrom_prints/individual/cage_output_plate_posts.step')
    ob = st.optimalBoundingBox(False, False)
    bot = [f for f in st.Faces if f.Surface.__class__.__name__ == 'Plane' and abs(f.Surface.Position.z - ob.ZMin) < 1e-4 and abs(abs(f.Surface.Axis.z) - 1) < 1e-9]
    cxy = V((ob.XMin + ob.XMax) / 2, (ob.YMin + ob.YMax) / 2, 0)
    log('T8 STEP: solids %d, shells %d, valid %s, box z %.4f..%.4f (height %.4f); faces at z min: %d, area %.1f (full D152 disk %.1f), holes in it %d; centre (%.3f, %.3f, 0.25) inside %s' % (
        len(st.Solids), len(st.Shells), st.isValid(), ob.ZMin, ob.ZMax, ob.ZLength, len(bot), sum(f.Area for f in bot), math.pi * 76 ** 2,
        sum(len(f.Wires) - 1 for f in bot), cxy.x, cxy.y, st.isInside(V(cxy.x, cxy.y, 0.25), 1e-6, False)))
    log('DONE %.1f s' % (time.time() - t0))
except Exception:
    log('ERROR\n' + traceback.format_exc())
finally:
    LOG.close(); os._exit(0)
