import FreeCAD as App, sys
out=open("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt/dump.txt","w")
for fn in ["output/topend/jig_with_topend.FCStd","output/step8/jig_assembly.FCStd"]:
    d=App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"+fn)
    out.write("=== %s\n"%fn)
    for o in d.Objects:
        bb=""
        try:
            s=o.Shape
            if not s.isNull():
                b=s.BoundBox; bb="%.1f %.1f %.1f | %.1f %.1f %.1f"%(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)
        except Exception as e: bb="noshape"
        par=",".join(p.Name for p in o.InList)[:60]
        out.write("%s|%s|%s|%s|in:%s\n"%(o.Name,o.Label,o.TypeId,bb,par))
    App.closeDocument(d.Name)
out.write("DUMP_DONE\n"); out.close()
