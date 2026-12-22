# Step 22.1 Engineer B: rebuild the concept B1 solids after Quinn's 2026-12-21 correction (sun nose rides the output spider cone,
# M6 tie backed off half a turn): te_sun_out_carrier keeps the nose and the M6 tapped bore. Checks it against te_spider_out,
# te_ptfe_sun_tie and te_carrier_out_top (overlap volume), then saves concept_b.FCStd (scratchpad) for section_b.FCMacro.
# The other neighbour pairs ran in build_b.py (same solids). Log save_b_log.txt, sentinel SAVE_B_OK.
import os, time, traceback
import FreeCAD as App, Part
V = App.Vector
HERE = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/concept_B/'
SRC = 'C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd'
OUTDOC = 'C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/concept_b.FCStd'
LOG = open(HERE + 'save_b_log.txt', 'w')
def log(s): LOG.write(s + '\n'); LOG.flush()
def cyl(r, z0, z1, x=0, y=0): return Part.makeCylinder(r, z1 - z0, V(x, y, z0))
def box(z0, z1, r=130): return Part.makeBox(2*r, 2*r, z1 - z0, V(-r, -r, z0))
t0 = time.time()
try:
    src = App.openDocument(SRC)
    S = {o.Label: o.Shape for o in src.Objects if hasattr(o, 'Shape') and not o.Shape.isNull()}
    sun = S['te_sun_shaft']
    sun_in = sun.common(box(1776.19, 1820))
    out_part = sun.common(box(1720.0, 1767.29))
    pinxy = []
    for k in 'abcde':
        bb = S['te_planet_pin_in_' + k].BoundBox
        pinxy.append(((bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2))
    plate = cyl(95.0, 1767.29, 1774.99).cut(cyl(66.5, 1767.29, 1770.89).cut(cyl(53.5, 1767.29, 1770.89)))
    for x, y in pinxy: plate = plate.cut(cyl(8.10, 1769.99, 1774.99, x, y))
    out_carrier = out_part.fuse(plate).removeSplitter()
    NEW = {'te_sun_in': sun_in, 'te_sun_out_carrier': out_carrier,
           'w_sun_plate': cyl(30.0, 1774.99, 1775.99).cut(cyl(10.0, 1774.99, 1775.99)),
           'w_plate_carrier': cyl(50.0, 1766.29, 1767.29).cut(cyl(31.0, 1766.29, 1767.29))}
    for i, (x, y) in enumerate(pinxy): NEW['pin45_' + 'abcde'[i]] = cyl(8.0, 1769.99, 1814.99, x, y)
    log('te_sun_out_carrier vol %.1f z %.2f..%.2f' % (out_carrier.Volume, out_carrier.BoundBox.ZMin, out_carrier.BoundBox.ZMax))
    for l in ('te_spider_out', 'te_ptfe_sun_tie', 'te_carrier_out_top'):
        s = S[l].common(box(1715, 1770))
        log('te_sun_out_carrier | %s overlap %.4f' % (l, out_carrier.common(s).Volume))
    doc = App.newDocument('cb')
    for o in src.Objects:
        if not hasattr(o, 'Shape') or o.Shape.isNull(): continue
        if o.Label == 'te_sun_shaft' or o.Label.startswith('te_retainer_in') or o.Label.startswith('te_planet_pin_in'): continue
        n = doc.addObject('Part::Feature', 'o'); n.Label = o.Label; n.Shape = o.Shape
    for k, v in NEW.items():
        n = doc.addObject('Part::Feature', 'n'); n.Label = 'NEW_' + k; n.Shape = v
    App.closeDocument(src.Name)
    doc.saveAs(OUTDOC)
    log('SAVE_B_OK %.1f s' % (time.time() - t0))
except Exception:
    log('ERROR\n' + traceback.format_exc())
finally:
    LOG.close(); os._exit(0)
