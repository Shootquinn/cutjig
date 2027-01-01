# Step 25.15 Engineer: placement of the three individual STEP files (read back) against their STL files. Log: step25_15_step_place.log.
import os, FreeCAD as App, Part, Mesh
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
LOG = open(ROOT + 'research/quinn/cr_scratch/step25/step25_15_step_place.log', 'w')
try:
    for n in ('cage_output_plate_posts', 'output_flange', 'cage_top_plate'):
        s = Part.read(ROOT + 'wolfrom_prints/individual/' + n + '.step'); b = s.optimalBoundingBox(False, False)
        m = Mesh.Mesh(ROOT + 'wolfrom_prints/individual/' + n + '.stl').BoundBox
        LOG.write('%s STEP box x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f | STL box x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f\n' % (n, b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax, m.XMin, m.XMax, m.YMin, m.YMax, m.ZMin, m.ZMax))
    s = Part.read('C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/head_cop.step'); b = s.optimalBoundingBox(False, False)
    LOG.write('cage_output_plate_posts STEP at commit bb3ab53: box z %.3f..%.3f, x %.3f..%.3f\n' % (b.ZMin, b.ZMax, b.XMin, b.XMax))
except Exception as e:
    LOG.write('ERROR %r\n' % e)
LOG.close(); os._exit(0)
