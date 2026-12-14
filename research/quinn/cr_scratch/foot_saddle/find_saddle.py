import os, traceback
D="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/foot_saddle/"
out=open(D+"find_saddle.txt","w")
try:
    import Part
    for k in ("c","ab"):
        s=Part.Shape(); s.read(D+"saddle_%s.brep"%k)
        out.write("== %s\n"%k)
        for i,so in enumerate(s.Solids):
            b=so.BoundBox
            if b.ZMin<100 and b.ZMax<300 and b.ZMax>150 and so.Volume>100000:
                out.write("%d vol %.0f faces %d bbox %.2f %.2f %.2f | %.2f %.2f %.2f\n"%(i,so.Volume,len(so.Faces),b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax))
    out.write("FIND_OK\n")
except Exception:
    out.write(traceback.format_exc()+"FIND_FAIL\n")
out.close(); os._exit(0)
