import os
R="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
out=open(R+"research/quinn/cr_scratch/foot_saddle/mirror_check.txt","w")
import FreeCAD as App
d=App.openDocument(R+"parts_cache/step8/foot_saddle.FCStd")
a=d.getObject("foot_saddle_a").Shape; b=d.getObject("foot_saddle_b").Shape
ca,cb=a.Solids[0].CenterOfMass,b.Solids[0].CenterOfMass
va=sorted((round(-v.X,3),round(v.Y,3),round(v.Z,3)) for v in a.Vertexes); vb=sorted((round(v.X,3),round(v.Y,3),round(v.Z,3)) for v in b.Vertexes)
mx=max(max(abs(p-q) for p,q in zip(u,w)) for u,w in zip(va,vb)) if len(va)==len(vb) else -1
out.write("CoM a %s b %s ; vertices %d/%d max mirrored vertex deviation %.6f\nMIRROR_DONE\n"%(ca,cb,len(va),len(vb),mx))
out.close(); os._exit(0)
