import FreeCAD as App
out=open("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt/poses.txt","w")
d=App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/output/topend/jig_with_topend.FCStd")
s=d.getObject("Poses")
for c in sorted(s.getUsedCells()):
    out.write("%s: %r | %r\n"%(c,s.getContents(c),s.get(c) if True else ""))
for n in ["drill_ring","te_support_box_90","te_motor_envelope_n17_90","top_guide_c","tower_c"]:
    o=d.getObject(n); out.write("%s pl=%s expr=%s linked=%s\n"%(n,o.Placement,o.ExpressionEngine,o.LinkedObject.Document.FileName if o.LinkedObject else None))
out.write("POSES_DONE\n")
