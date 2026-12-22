"""Step 22.0 intake: slice top-end bodies normal to the drill axis (global Z through 0,0),
report wire radii, tooth counts and hex A/F per slice; contact map among top-end bodies
(bbox-overlap pairs only); non-coaxial cylinders (pins, holes); extract top end STEP/FCStd."""
import FreeCAD as App, Import, Part, os, time, math, json
LOG = os.environ['QLOG']; STEP = os.environ['QSTEP']; XDIR = os.environ['QXDIR']
f = open(LOG, 'w', buffering=1)
def w(s): f.write(s + '\n')
t0 = time.time()
doc = App.newDocument('q'); Import.insert(STEP, 'q')
w('IMPORT_DONE %.1f' % (time.time() - t0))
def chain(o):
    c = []; p = o
    while True:
        ins = [x for x in p.InList if x.TypeId == 'App::Part' and p in x.Group]
        if not ins: break
        p = ins[0]; c.append(p.Label)
    return '/'.join(reversed(c))
def gs(o):
    s = o.Shape.copy(); s.Placement = o.getGlobalPlacement(); return s
B = {}
for o in doc.Objects:
    if o.TypeId == 'App::Part' or not hasattr(o, 'Shape') or o.Shape.isNull() or o.Shape.Volume < 1e-3: continue
    pc = chain(o).split('/')
    if 'DRILL' not in pc or 'IRIS WORKINGS' in pc or 'MOTOR BOX' in pc or o.Label.startswith('IRIS WORKINGS'): continue
    B[o.Label] = gs(o)
w('TOPEND bodies %d: %s' % (len(B), sorted(B)))

def wire_stats(wire, cx=0.0, cy=0.0):
    pts = wire.discretize(Distance=0.05)
    rs = [math.hypot(p.x - cx, p.y - cy) for p in pts]
    th = [math.atan2(p.y - cy, p.x - cx) for p in pts]
    rmin, rmax = min(rs), max(rs)
    mid = 0.5 * (rmin + rmax)
    cross = sum(1 for i in range(len(rs)) if (rs[i] - mid) * (rs[i - 1] - mid) < 0)
    return rmin, rmax, cross // 2, len(pts)

def slice_report(name, zs, cx=0.0, cy=0.0):
    s = B[name]
    for z in zs:
        try:
            ws = s.slice(App.Vector(0, 0, 1), z)
        except Exception as e:
            w('SL|%s|z %.2f|ERR %s' % (name, z, e)); continue
        out = []
        for wi in ws:
            c = wi.BoundBox.Center
            if math.hypot(c.x - cx, c.y - cy) > 1.0:
                out.append('off(%.1f,%.1f) d %.2f' % (c.x, c.y, max(wi.BoundBox.XLength, wi.BoundBox.YLength)))
                continue
            rmin, rmax, n, npt = wire_stats(wi, cx, cy)
            nv = len(wi.Vertexes)
            out.append('r %.3f..%.3f lobes %d nedge %d' % (rmin, rmax, n, len(wi.Edges)))
        w('SL|%s|z %.2f|%s' % (name, z, ' ; '.join(sorted(out))))

def frange(a, b, st):
    z = a; r = []
    while z <= b + 1e-9: r.append(round(z, 3)); z += st
    return r

# key bodies, targeted slices (fine slicing of helical bodies costs ~10 s per slice)
ZS = {'te_sun_shaft': [1729, 1746, 1758, 1768, 1785, 1790, 1798, 1802, 1810, 1816],
      'SOLID010': [1717, 1730, 1746, 1765, 1790, 1792],
      'te_rod': [1790, 1850, 1870],
      'te_spider_out': [1702, 1712, 1716.8, 1720, 1725, 1728.5, 1740, 1755, 1763],
      'te_spider_in': [1808, 1812, 1816],
      'te_backcap': [1620, 1660, 1696, 1700, 1710, 1716, 1720, 1760, 1800, 1825, 1831.9],
      'te_iris_flange': [1850, 1858, 1862], 'SOLID004': [1852, 1865], 'te_carrier_out_top': [1764],
      'te_sun_bushing_upper': [1810, 1817], 'INNER BARREL': [1700, 1716]}
for nm, zs in ZS.items():
    if nm not in B: w('MISSING %s' % nm); continue
    t1 = time.time(); slice_report(nm, zs); w('T %s %.1f' % (nm, time.time() - t1))
# hex flats: planar faces with horizontal normal, distance from the axis
for nm in ('te_sun_shaft', 'te_iris_flange', 'te_rod', 'te_spider_in', 'te_spider_out'):
    fl = {}
    for fc in B[nm].Faces:
        if isinstance(fc.Surface, Part.Plane):
            n = fc.normalAt(0, 0)
            if abs(n.z) < 1e-4:
                c = fc.Surface.Position
                d = abs(c.x * n.x + c.y * n.y)
                fb = fc.BoundBox
                if d < 40:
                    key = (round(d, 3), round(math.degrees(math.atan2(n.y, n.x)) % 180, 1), round(fb.ZMin, 2), round(fb.ZMax, 2))
                    fl[key] = fl.get(key, 0) + 1
    for k_, n_ in sorted(fl.items()):
        w('FLAT|%s|d %.3f|ang %.1f|z %.2f %.2f|n %d' % (nm, k_[0], k_[1], k_[2], k_[3], n_))
# planets: about own axis
for nm in sorted(B):
    if nm.startswith('te_planet_in_') or nm.startswith('te_planet_out_'):
        c = B[nm].BoundBox.Center
        slice_report(nm, [B[nm].BoundBox.ZMin + 0.5, c.z, B[nm].BoundBox.ZMax - 0.5], c.x, c.y)
        break
for nm in ('te_planet_out_030',):
    c = B[nm].BoundBox.Center
    slice_report(nm, [B[nm].BoundBox.ZMin + 0.5, c.z, B[nm].BoundBox.ZMax - 0.5], c.x, c.y)
    w('PLANET_OUT_CENTER r %.3f' % math.hypot(c.x, c.y))
c = B['te_planet_in_090'].BoundBox.Center
w('PLANET_IN_CENTER r %.3f' % math.hypot(c.x, c.y))

# non-coaxial cylinders (pins, holes) on spiders, ring housing, back cap, sun
for nm in ('te_spider_out', 'te_spider_in', 'SOLID010', 'te_backcap', 'te_sun_shaft', 'te_carrier_out_top'):
    cl = {}
    for fc in B[nm].Faces:
        su = fc.Surface
        if isinstance(su, Part.Cylinder):
            d = math.hypot(su.Center.x, su.Center.y)
            ax = su.Axis
            vert = abs(abs(ax.z) - 1) < 1e-4
            if vert and d < 0.05: continue
            fb = fc.BoundBox
            if vert:
                key = ('V', round(su.Radius, 3), round(math.hypot(fb.Center.x, fb.Center.y), 2), round(fb.ZMin, 2), round(fb.ZMax, 2))
            else:
                key = ('H', round(su.Radius, 3), round(fb.ZMin, 2), round(fb.ZMax, 2), round(math.hypot(fb.Center.x, fb.Center.y), 1))
            cl[key] = cl.get(key, 0) + 1
    for k, n in sorted(cl.items(), key=lambda kv: str(kv[0])):
        w('NCYL|%s|%s|faces %d' % (nm, k, n))

# contact map: bbox-overlapping pairs within the top end
names = sorted(B)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        ba, bb = B[a].BoundBox, B[b].BoundBox
        if not ba.intersect(bb): continue
        G = lambda n: n.startswith('te_planet_in_') or n.startswith('te_planet_out_') or n in ('te_sun_shaft', 'SOLID010')
        if G(a) and G(b):
            w('PAIR|%s|%s|gear-gear skipped' % (a, b)); continue
        t1 = time.time()
        try:
            d = B[a].distToShape(B[b])[0]
        except Exception as e:
            w('PAIR|%s|%s|ERR %s' % (a, b, e)); continue
        if d < 0.6:
            w('PAIR|%s|%s|dist %.3f|t %.1f' % (a, b, d, time.time() - t1))

# extract
xd = App.newDocument('topend')
zcut = 1600.0
box = Part.makeBox(1000, 1000, 400, App.Vector(-500, -500, zcut))
for nm in names:
    s = B[nm]
    if s.BoundBox.ZMin < zcut:
        s = s.common(box)
    o = xd.addObject('Part::Feature', nm.replace(' ', '_')); o.Label = nm; o.Shape = s
xd.recompute()
Import.export(xd.Objects, os.path.join(XDIR, 'qmod_topend.step'))
xd.saveAs(os.path.join(XDIR, 'qmod_topend.FCStd'))
w('EXTRACT_DONE')
w('SENTINEL_DONE %.1f' % (time.time() - t0))
f.close()
