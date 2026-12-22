import FreeCAD as App, Import, Part, os, time, math, json
LOG = os.environ['QLOG']; STEP = os.environ['QSTEP']; OUT = os.environ.get('QJSON')
f = open(LOG, 'w', buffering=1)
def w(s): f.write(s + '\n')
t0 = time.time()
doc = App.newDocument('q'); Import.insert(STEP, 'q')
w('IMPORT_DONE %.1f objs %d' % (time.time() - t0, len(doc.Objects)))

def chain(o):
    c = []; p = o
    while True:
        ins = [x for x in p.InList if x.TypeId == 'App::Part' and p in x.Group]
        if not ins: break
        p = ins[0]; c.append(p.Label)
    return '/'.join(reversed(c))
def gs(o):
    s = o.Shape.copy(); s.Placement = o.getGlobalPlacement(); return s

bodies = []
for o in doc.Objects:
    if o.TypeId == 'App::Part' or not hasattr(o, 'Shape') or o.Shape.isNull(): continue
    if o.Shape.Volume < 1e-3: continue
    pc = chain(o)
    bodies.append((pc, o))

# drill axis from te_rod
rod = [o for pc, o in bodies if o.Label.startswith('te_rod')]
rs = gs(rod[0]); rb = rs.BoundBox
cx, cy = rb.Center.x, rb.Center.y
w('ROD bbox %s' % rb)
cyls = [fc.Surface for fc in rs.Faces if isinstance(fc.Surface, Part.Cylinder)]
w('ROD cyl %s' % [(round(c.Radius, 3), tuple(round(a, 4) for a in c.Axis)) for c in cyls[:5]])
# axis direction from planar face normals of the rod sides
nrm = [fc.normalAt(0, 0) for fc in rs.Faces if isinstance(fc.Surface, Part.Plane)]
w('ROD plane normals %s' % [tuple(round(a, 4) for a in n) for n in nrm])

data = {}
for pc, o in bodies:
    if 'DRILL' not in pc.split('/') and not o.Label.startswith('te_'): continue
    s = gs(o); b = s.BoundBox
    rec = dict(chain=pc, label=o.Label, bbox=[b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax], vol=s.Volume,
               nsol=len(s.Solids), nface=len(s.Faces))
    # coaxial cylinders
    cl = []
    for fc in s.Faces:
        su = fc.Surface
        if isinstance(su, Part.Cylinder):
            ax = su.Axis
            if abs(abs(ax.z) - 1) < 1e-4:
                d = math.hypot(su.Center.x - cx, su.Center.y - cy)
                if d < 0.05:
                    fb = fc.BoundBox
                    cl.append((round(su.Radius, 3), round(fb.ZMin, 2), round(fb.ZMax, 2)))
    rec['coax'] = sorted(set(cl))
    # radial extents about the axis by vertex/tessellation
    try:
        pts = s.tessellate(0.1)[0]
        rr = [math.hypot(p.x - cx, p.y - cy) for p in pts]
        rec['rmin'] = min(rr); rec['rmax'] = max(rr)
    except Exception as e:
        rec['rerr'] = str(e)
    data[pc + '/' + o.Label] = rec
    w('BODY|%s|%s|x %.2f %.2f|y %.2f %.2f|z %.2f %.2f|vol %.1f|ns %d|r %.3f %.3f' % (
        pc, o.Label, b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax, s.Volume, len(s.Solids),
        rec.get('rmin', -1), rec.get('rmax', -1)))
    w('   COAX %s' % rec['coax'][:30])
w('AXIS cx %.4f cy %.4f' % (cx, cy))

# near-axis sweep under the collet holder
for pc, o in bodies:
    s = gs(o); b = s.BoundBox
    if b.ZMin < 350 and math.hypot(b.Center.x - cx, b.Center.y - cy) < 300:
        w('LOW|%s|%s|x %.2f %.2f|y %.2f %.2f|z %.2f %.2f' % (pc, o.Label, b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax))
if OUT: json.dump(dict(cx=cx, cy=cy, bodies=data), open(OUT, 'w'), indent=1)
w('SENTINEL_DONE %.1f' % (time.time() - t0))
f.close()
