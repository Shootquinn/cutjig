# Step 25.15 Engineer: the one C3 gap of check_wolfrom_16.py line 163 (sun hub in the cage output plate counterbore), from the built shapes. Log: step25_15_gap_line.log.
import os, sys
sys.argv = ['x']
HERE = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step25/'
import FreeCAD as App, Part
V = App.Vector
src = open(HERE + 'check_wolfrom_16.py').read()
fn = src[src.index('def axial_r'):src.index('def pose')]
exec(fn)
LOG = open(HERE + 'step25_15_gap_line.log', 'w')
try:
    doc = App.openDocument('C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/wolfrom_gearbox_16to1.FCStd')
    S = {o.Label: o.Shape.copy() for o in doc.Objects if o.TypeId == 'Part::Feature'}
    App.closeDocument(doc.Name)
    cgo, sun = S['wg_cage_output_plate'], S['wg_sun']
    a, b = axial_r(cgo, 17.6), axial_r(sun, 17.6, 1729.0, 1737.0)
    LOG.write('gap sun hub in cage output plate hole (radial): %.3f (counterbore r %.4f, hub r %.4f)\n' % (a - b, a, b))
except Exception as e:
    LOG.write('ERROR %r\n' % e)
LOG.close(); os._exit(0)
