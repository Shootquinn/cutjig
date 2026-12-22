# Step 22.1 Engineer B: concept B1 solids and neighbour check.
# Run: freecadcmd build_b.py ; log build_b_log.txt, sentinel BUILD_B_OK. Writes concept_b.FCStd (scratchpad, outside repo).
import os, time, traceback, pathlib
import FreeCAD as App, Part
V = App.Vector
HERE = pathlib.Path('C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/concept_B')
SRC = 'C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd'
OUTDOC = 'C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/concept_b.FCStd'
LOG = open(HERE / 'build_b_log.txt', 'w')
def log(s): LOG.write(s + '\n'); LOG.flush()
def cyl(r, z0, z1, x=0, y=0): return Part.makeCylinder(r, z1 - z0, V(x, y, z0))
def box(z0, z1, r=130): return Part.makeBox(2*r, 2*r, z1 - z0, V(-r, -r, z0))
import math
t0 = time.time()
try:
    src = App.openDocument(SRC)
    S = {o.Label: o.Shape for o in src.Objects if hasattr(o, 'Shape') and not o.Shape.isNull()}
    # --- measurements
    p = S['te_planet_in_018']
    for z in (1775.3, 1775.7, 1776.1, 1776.3, 1777.0):
        sl = p.slice(V(0, 0, 1), z)
        log('planet_in_018 slice z %.2f wires %d' % (z, len(sl)))
    pc = p.common(box(1775.0, 1776.3))
    log('planet_in_018 below 1776.3: vol %.1f bb %s' % (pc.Volume, pc.BoundBox))
    c = S['te_carrier_out_top']
    for f in c.Faces:
        if f.Surface.__class__.__name__ == 'Cylinder' and f.Surface.Radius < 12:
            bb = f.BoundBox
            log('carrier cyl r %.2f at (%.1f,%.1f) z %.2f..%.2f' % (f.Surface.Radius, f.Surface.Center.x, f.Surface.Center.y, bb.ZMin, bb.ZMax))
    so = S['te_spider_out']
    for f in so.Faces:
        if f.Surface.__class__.__name__ == 'Cylinder' and f.Surface.Radius < 11 and f.BoundBox.ZMax > 1760:
            log('spider_out cyl r %.2f at (%.1f,%.1f) z %.2f..%.2f' % (f.Surface.Radius, f.Surface.Center.x, f.Surface.Center.y, f.BoundBox.ZMin, f.BoundBox.ZMax))
    # --- new parts
    sun = S['te_sun_shaft']
    sun_in = sun.common(box(1776.19, 1820))
    out_part = sun.common(box(1731.59, 1767.29)).fuse(cyl(3.2, 1731.59, 1767.29))   # M6 bore filled
    pinxy = []
    for k in 'abcde':
        bb = S['te_planet_pin_in_' + k].BoundBox
        pinxy.append(((bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2))
    log('pin centres %s' % [(round(a, 2), round(b, 2)) for a, b in pinxy])
    plate = cyl(95.0, 1767.29, 1774.99)
    plate = plate.cut(cyl(66.5, 1767.29, 1770.89).cut(cyl(53.5, 1767.29, 1770.89)))   # screw-head groove r 53.5..66.5, 3.6 deep
    for x, y in pinxy:
        plate = plate.cut(cyl(8.10, 1769.99, 1774.99, x, y))
    out_carrier = out_part.fuse(plate).removeSplitter()
    pins = [cyl(8.0, 1769.99, 1814.99, x, y) for x, y in pinxy]
    w1 = cyl(30.0, 1774.99, 1775.99).cut(cyl(10.0, 1774.99, 1775.99))
    w2 = cyl(50.0, 1766.29, 1767.29).cut(cyl(31.0, 1766.29, 1767.29))
    NEW = {'te_sun_in': sun_in, 'te_sun_out_carrier': out_carrier, 'w_sun_plate': w1, 'w_plate_carrier': w2}
    for i, pp in enumerate(pins): NEW['pin45_' + 'abcde'[i]] = pp
    for k, v in NEW.items(): log('NEW %s vol %.1f bb z %.2f..%.2f r %.2f' % (k, v.Volume, v.BoundBox.ZMin, v.BoundBox.ZMax, v.BoundBox.XMax))
    # --- neighbour check (clipped to z 1726..1810)
    clip = box(1726, 1810)
    neigh = [l for l in S if any(l.startswith(s) for s in ('te_planet_in_', 'te_planet_out_', 'te_thrust_washer', 'te_carrier_out_top', 'te_spider_out', 'SOLID010', 'te_rod', 'te_ptfe_washer_sun_upper', 'te_sun_bushing_upper'))]
    NB = {l: S[l].common(clip) for l in neigh}
    worst = []
    for k, v in NEW.items():
        for l, s in NB.items():
            if s.isNull() or s.Volume < 1e-6: continue
            if not v.BoundBox.intersect(s.BoundBox): continue
            ov = v.common(s).Volume
            d = v.distToShape(s)[0]
            if ov > 1e-3 or d < 0.3: log('PAIR %s | %s overlap %.4f dist %.3f' % (k, l, ov, d))
            worst.append((d, ov, k, l))
    for a in NEW:
        for b in NEW:
            if a < b and NEW[a].BoundBox.intersect(NEW[b].BoundBox):
                ov = NEW[a].common(NEW[b]).Volume
                if ov > 1e-3: log('PAIRNEW %s | %s overlap %.4f' % (a, b, ov))
    rim = SOLID = S['SOLID010'].common(box(1766, 1776))
    log('plate rim to ring housing dist %.3f' % cyl(95.0, 1767.29, 1774.99).distToShape(rim)[0])
    log('sun_out waist to carrier_out_top bore dist %.3f' % out_part.distToShape(S['te_carrier_out_top'])[0])
    log('out_carrier to spider_out dist %.3f' % out_carrier.distToShape(NB['te_spider_out'])[0])
    worst.sort(); log('closest 8: %s' % [(round(d, 3), round(o, 4), k, l) for d, o, k, l in worst[:8]])
    # --- save doc for the section render
    App.closeDocument(src.Name)
    doc = App.newDocument('cb')
    src = App.openDocument(SRC)
    drop = ('te_sun_shaft', 'te_ptfe_sun_tie') 
    for o in src.Objects:
        if not hasattr(o, 'Shape') or o.Shape.isNull(): continue
        if o.Label in drop or o.Label.startswith('te_retainer_in') or o.Label.startswith('te_planet_pin_in'): continue
        n = doc.addObject('Part::Feature', 'o'); n.Label = o.Label; n.Shape = o.Shape
    for k, v in NEW.items():
        n = doc.addObject('Part::Feature', 'n'); n.Label = 'NEW_' + k; n.Shape = v
    App.closeDocument(src.Name)
    doc.saveAs(OUTDOC)
    log('BUILD_B_OK %.1f s' % (time.time() - t0))
except Exception:
    log('ERROR\n' + traceback.format_exc())
finally:
    LOG.close()
    os._exit(0)
