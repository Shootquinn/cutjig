# Step 25.15 Engineer, part 2: T6 pairs on z slabs (run 1 stopped at the output ring pair, distToShape on the full threaded ring over 5 min), T7, T8. Log: step25_15_measure2.log.
# Run: "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" step25_15_measure.py
import os, math, time, traceback
import FreeCAD as App, Part, Mesh
V = App.Vector
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
HERE = ROOT + 'research/quinn/cr_scratch/step25/'
LOG = open(HERE + 'step25_15_measure2.log', 'w')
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
    sun, cl = M['wg_sun'], M['wg_cage_output_plate']
    log('T6 part 2: pairs not done in step25_15_measure run 1; both bodies cut to the z slab given, common volume on the full bodies')
    PAIRS = [('wg_cage_output_plate', 'wg_ring_housing', 1729.0, 1738.0)]    # plate | output ring: check_wolfrom_16.log lines 50 and 93 (slab distToShape on the threaded ring over 5 min, stopped)
    PAIRS += [('wg_cage_output_plate', 'wg_planet_%s_%03d' % (h, a), 1735.0, 1745.0) for h in 'ab' for a in (0, 120, 240)]
    PAIRS += [('wg_sun', 'wg_planet_a_%03d' % a, 1770.0, 1776.0) for a in (0, 120, 240)]
    PAIRS += [('wg_sun', 'wg_planet_b_%03d' % a, 1736.0, 1745.0) for a in (0, 120, 240)]
    PAIRS += [('wg_sun', 'wg_ring_housing', 1740.0, 1744.0), ('wg_sun', 'wg_output_ring', 1755.0, 1758.0),
              ('wg_sun', 'wg_cage_top_plate', 1800.0, 1806.0), ('wg_sun', 'wg_output_flange', 1725.0, 1740.0)]
    for a, k, z0, z1 in PAIRS:
        t1 = time.time()
        A, B = M[a], M[k]
        v = 0.0
        if A.BoundBox.intersect(B.BoundBox):
            c = A.common(B); v = 0.0 if c.isNull() else c.Volume
        sl = Part.makeBox(300, 300, z1 - z0, V(-150, -150, z0))
        ac, bc = A.common(sl), B.common(sl)
        dd = ac.distToShape(bc)[0] if (ac.Volume > 0 and bc.Volume > 0) else float('nan')
        log('T6 %s | %s: common %.4f mm3, smallest gap in z %.1f to %.1f: %.4f (%.1f s)' % (a, k, v, z0, z1, dd, time.time() - t1))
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
