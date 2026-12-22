# Step 22.1 Engineer A: face read of te_carrier_out_top, te_spider_in pin holes, te_planet_in hub. Log probe_a_log.txt, sentinel PROBE_A_DONE.
import FreeCAD as App, os
OUT='C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/concept_A/probe_a_log.txt'
L=open(OUT,'w')
d=App.openDocument('C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd')
for o in d.Objects:
    if o.Label not in ('te_carrier_out_top','te_spider_in','te_planet_in_090','te_planet_pin_in_a'): continue
    s=o.Shape; L.write('== %s\n'%o.Label)
    for f in s.Faces:
        t=f.Surface.__class__.__name__; bb=f.BoundBox
        if t in ('Cylinder','Cone','Plane'):
            c=f.CenterOfMass
            r=getattr(f.Surface,'Radius',None)
            L.write('%s r=%s c=(%.2f,%.2f) z %.2f..%.2f\n'%(t, None if r is None else round(r,3), c.x,c.y,bb.ZMin,bb.ZMax))
L.write('PROBE_A_DONE\n'); L.close(); os._exit(0)
