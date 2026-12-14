import os, traceback, math
D="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/foot_saddle/"
out=open(D+"c_diff.txt","w")
def L(s): out.write(s+"\n"); out.flush()
try:
    import Part, FreeCAD as App
    s1=Part.Shape(); s1.read(D+"saddle_c.brep"); s2=Part.Shape(); s2.read(D+"saddle_ab.brep")
    c1=s1.Solids[200]; c2=s2.Solids[199]; a=s2.Solids[197]
    for n,so in (("c_v1 (Foot Saddle.step)",c1),("c_v2 (AB.step)",c2),("a (AB.step)",a)):
        b=so.optimalBoundingBox(False,False)
        L("%s vol %.0f faces %d bbox %.2f %.2f %.2f | %.2f %.2f %.2f"%(n,so.Volume,len(so.Faces),b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax))
    for n,x in (("v2-v1",c2.cut(c1)),("v1-v2",c1.cut(c2))):
        L("%s vol %.1f"%(n,x.Volume))
        for so in x.Solids:
            if so.Volume>1:
                b=so.BoundBox; L("   piece %.1f bbox %.1f %.1f %.1f | %.1f %.1f %.1f"%(so.Volume,b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax))
    # cylinders (holes) through the plate of each
    for n,so in (("c_v2",c2),("a",a)):
        cyl={}
        for f in so.Faces:
            if isinstance(f.Surface,Part.Cylinder) and abs(abs(f.Surface.Axis.z)-1)<1e-6:
                r=round(f.Surface.Radius,2); c=f.Surface.Center
                if f.BoundBox.ZMax<110:
                    cyl.setdefault(r,set()).add((round(c.x,1),round(c.y,1)))
        for r in sorted(cyl):
            if r<8: L("%s vertical cyl r %.2f n %d at %s"%(n,r,len(cyl[r]),sorted(cyl[r])))
        # plate top: horizontal planar faces z levels
        zs=sorted(set(round(f.Surface.Position.z,2) for f in so.Faces if isinstance(f.Surface,Part.Plane) and abs(abs(f.Surface.Axis.z)-1)<1e-6))
        L("%s horizontal plane z levels %s"%(n,zs))
    L("CDIFF_OK")
except Exception:
    L(traceback.format_exc()+"CDIFF_FAIL")
out.close(); os._exit(0)
