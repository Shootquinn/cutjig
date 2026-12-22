# Step 22.1 Engineer C: probe of faces needed for concept C (carrier top holes, spider_in pin holes, bevel underside, planet faces).
import FreeCAD as App, Part, math, time
SRC='C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd'
OUT=open('C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/concept_C/probeC_log.txt','w')
def log(s): OUT.write(s+'\n'); OUT.flush()
t0=time.time()
d=App.openDocument(SRC)
B={o.Label:o for o in d.Objects if hasattr(o,'Shape') and not o.Shape.isNull()}
def cyls(lbl):
    s=B[lbl].Shape
    for f in s.Faces:
        su=f.Surface
        if isinstance(su,Part.Cylinder):
            c=su.Center; a=su.Axis; bb=f.BoundBox
            log('  %s CYL r %.3f ctr (%.2f,%.2f) r_ctr %.2f ang %.1f z %.2f..%.2f' % (lbl,su.Radius,c.x,c.y,math.hypot(c.x,c.y),math.degrees(math.atan2(c.y,c.x)),bb.ZMin,bb.ZMax))
        elif isinstance(su,Part.Plane):
            bb=f.BoundBox
            if abs(bb.ZMax-bb.ZMin)<1e-3: log('  %s PLANE z %.3f xy %.1f..%.1f' % (lbl,bb.ZMin,bb.XMin,bb.XMax))
        elif isinstance(su,Part.Cone):
            bb=f.BoundBox; log('  %s CONE z %.2f..%.2f r %.2f..%.2f'%(lbl,bb.ZMin,bb.ZMax,0,bb.XMax))
for l in ['te_carrier_out_top','te_spider_in','te_planet_pin_in_a','te_retainer_in_a']:
    log(l); cyls(l)
log('spider_out posts'); 
s=B['te_spider_out'].Shape
for f in s.Faces:
    su=f.Surface
    if isinstance(su,Part.Cylinder):
        c=su.Center; r=math.hypot(c.x,c.y)
        if r>40: bb=f.BoundBox; log('  CYL r %.2f r_ctr %.2f ang %.1f z %.2f..%.2f'%(su.Radius,r,math.degrees(math.atan2(c.y,c.x)),bb.ZMin,bb.ZMax))
# planet in: planar faces
log('planet_in_018 planes'); 
for f in B['te_planet_in_018'].Shape.Faces:
    if isinstance(f.Surface,Part.Plane):
        bb=f.BoundBox; log('  z %.3f..%.3f area %.1f'%(bb.ZMin,bb.ZMax,f.Area))
# drill bevel underside in annulus r 0..100 z 1815..1825
ann=Part.makeCylinder(100,10,App.Vector(0,0,1815))
c=B['SOLID007'].Shape.common(ann)
log('bevel in r<100 z1815-1825: vol %.1f zmin %.3f'%(c.Volume, c.BoundBox.ZMin if c.Volume>0 else -1))
for rr in (20,40,60,72,80,88,96):
    l=Part.makeLine(App.Vector(rr,0.5,1815),App.Vector(rr,0.5,1845))
    sec=B['SOLID007'].Shape.section(l)
    zs=sorted(v.Point.z for v in sec.Vertexes)
    log('  bevel hits at r %d: %s'%(rr,['%.2f'%z for z in zs]))
# housing between stages
log('SOLID010 planes')
for f in B['SOLID010'].Shape.Faces:
    if isinstance(f.Surface,Part.Plane):
        bb=f.BoundBox
        if abs(bb.ZMax-bb.ZMin)<1e-3: log('  z %.3f r %.1f..%.1f'%(bb.ZMin, min(abs(bb.XMin),abs(bb.XMax)), max(abs(bb.XMin),abs(bb.XMax))))
log('PROBE_OK %.1f s'%(time.time()-t0))
OUT.close()
import os; os._exit(0)
