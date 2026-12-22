# Step 22.6a Engineer: control for the D2 and D4 volume tolerance. One QMOD body and one production body, each written to STEP and
# read back twice with no other change. Shows how far the kernel volume number moves over a STEP round trip of the same geometry.
# Run: freecadcmd.exe integrate_volume_control.py   Log integrate_volume_control_log.txt
import FreeCAD as App, Part, os, tempfile
HERE = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/production/'
f = open(HERE + 'integrate_volume_control_log.txt', 'w')
tmp = tempfile.mkdtemp().replace('\\', '/')
for src, lab in (('C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd', 'SOLID010'), ('C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd', 'te_planet_in_018'),
                 ('C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd', 'te_carrier_out_top'), (HERE + 'gearbox_R_production.FCStd', 'te_sun_out'), (HERE + 'gearbox_R_production.FCStd', 'te_sun_in')):
    d = App.openDocument(src); s0 = [o for o in d.Objects if o.Label == lab][0].Shape.copy(); App.closeDocument(d.Name)
    s0.exportStep(tmp + '/a.step'); s1 = Part.read(tmp + '/a.step'); s1.exportStep(tmp + '/b.step'); s2 = Part.read(tmp + '/b.step')
    e = [sum(x.Length for x in s.Edges) for s in (s0, s1, s2)]
    f.write('CONTROL %s | volume %.6f, after trip 1 %.6f (%.2e relative), after trip 2 %.6f (%.2e relative to trip 1) | edge length sum %.6f, %.6f, %.6f | faces %d, %d, %d\n' % (
        lab, s0.Volume, s1.Volume, abs(s1.Volume - s0.Volume) / s0.Volume, s2.Volume, abs(s2.Volume - s1.Volume) / s1.Volume, e[0], e[1], e[2], len(s0.Faces), len(s1.Faces), len(s2.Faces)))
    f.flush()
f.write('SENTINEL integrate_volume_control DONE\n'); f.close(); os._exit(0)
