import os, traceback
R="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
out=open(R+"research/quinn/cr_scratch/foot_saddle/stl_probe.txt","w")
try:
    import Mesh
    for fn in ["Foot Saddle.stl","Foot Saddle AB.stl"]:
        m=Mesh.Mesh(R+fn); b=m.BoundBox
        comps=m.getSeparateComponents()
        out.write("%s facets %d pts %d vol %.0f area %.0f solid %s bbox %.2f %.2f %.2f | %.2f %.2f %.2f size %.2f %.2f %.2f comps %d\n"%(fn,m.CountFacets,m.CountPoints,m.Volume,m.Area,m.isSolid(),b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax,b.XLength,b.YLength,b.ZLength,len(comps)))
        for c in comps:
            cb=c.BoundBox
            out.write("  comp facets %d vol %.0f bbox %.1f %.1f %.1f | %.1f %.1f %.1f\n"%(c.CountFacets,c.Volume,cb.XMin,cb.YMin,cb.ZMin,cb.XMax,cb.YMax,cb.ZMax))
    out.write("STL_PROBE_OK\n")
except Exception:
    out.write(traceback.format_exc()+"STL_PROBE_FAIL\n")
out.close(); os._exit(0)
