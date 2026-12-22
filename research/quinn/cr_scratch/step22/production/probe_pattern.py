import FreeCAD as App, Part, math, collections, traceback
SRC='C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd'
OUT=open('C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/production/probe_pattern_log.txt','w')
def log(s): OUT.write(s+'\n'); OUT.flush()
try:
    d=App.openDocument(SRC)
    S={o.Label:o.Shape for o in d.Objects if hasattr(o,'Shape') and not o.Shape.isNull()}
    def faces(name):
        sh=S[name]; bb=sh.BoundBox
        log('== %s vol %.2f bb z %.3f..%.3f faces %d'%(name,sh.Volume,bb.ZMin,bb.ZMax,len(sh.Faces)))
        rows=collections.Counter(); zr={}
        for f in sh.Faces:
            s=f.Surface; t=type(s).__name__; b=f.BoundBox
            if t=='Cylinder':
                ax=s.Axis; c=s.Center
                if abs(abs(ax.z)-1)<1e-6:
                    if abs(s.Radius-2.467)<0.01 or abs(s.Radius-3.06)<0.01:
                        zr.setdefault((round(s.Radius,3),round(c.x,1),round(c.y,1)),[]).extend([b.ZMin,b.ZMax]); continue
                    rows[('CYL r%.3f at(%.2f,%.2f) rr%.2f z%.3f..%.3f'%(s.Radius,c.x,c.y,math.hypot(c.x,c.y),b.ZMin,b.ZMax))]+=1
                else: rows[('CYLx r%.3f ax(%.2f,%.2f,%.2f) c(%.2f,%.2f,%.2f) z%.3f..%.3f'%(s.Radius,ax.x,ax.y,ax.z,c.x,c.y,c.z,b.ZMin,b.ZMax))]+=1
            elif t=='Plane':
                if abs(abs(s.Axis.z)-1)<1e-6: rows[('PLANE z%.3f area%.1f'%(b.ZMin,f.Area))]+=1
            elif t=='Toroid':
                c=s.Center; rows[('TOR R%.3f r%.3f at(%.2f,%.2f) z%.3f..%.3f'%(s.MajorRadius,s.MinorRadius,c.x,c.y,b.ZMin,b.ZMax))]+=1
            elif t=='Cone':
                c=s.Apex; rows[('CONE semi%.2f apex(%.2f,%.2f,%.2f) z%.3f..%.3f rmaxbb%.3f'%(math.degrees(s.SemiAngle),c.x,c.y,c.z,b.ZMin,b.ZMax,max(b.XLength,b.YLength)/2))]+=1
            elif 'BSpline' not in t: rows[('%s z%.2f..%.2f'%(t,round(b.ZMin,1),round(b.ZMax,1)))]+=1
        for k in sorted(rows): log('  %s  x%d'%(k,rows[k]))
        for k in sorted(zr): log('  THRZ %s z %.3f..%.3f'%(k,min(zr[k]),max(zr[k])))
    for n in ['te_spider_out']+[k for k in sorted(S) if k.startswith('te_thrust_washer_out')]: faces(n)
    h=S['SOLID010']
    for z in (1762,1770,1773.5,1774.5,1775,1776,1780,1790,1793,1794):
        c=h.common(Part.makeBox(120,0.2,0.2,App.Vector(0,-0.1,z-0.1)))
        log('housing z%.1f xmin %s'%(z,('%.3f'%c.BoundBox.XMin) if c.Volume>0 else 'none'))
    log('SENTINEL_DONE')
except Exception: log(traceback.format_exc())
OUT.close()
import os; os._exit(0)
