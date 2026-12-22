"""Step 22.0: extract the QMOD top end (DRILL group less IRIS WORKINGS and MOTOR BOX; barrels cut at z 1600) to STEP and FCStd; rod cross-hole position."""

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

r = B['te_rod']
for fc in r.Faces:
    if isinstance(fc.Surface, Part.Cylinder):
        w('ROD_HOLE r %.3f axis %s centre %s zr %.2f %.2f' % (fc.Surface.Radius, tuple(round(a,3) for a in fc.Surface.Axis), tuple(round(a,2) for a in fc.Surface.Center), fc.BoundBox.ZMin, fc.BoundBox.ZMax))
names = sorted(B)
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
