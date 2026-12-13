import sys; sys.path.insert(0,"C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt")
import concept as C
o=open("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt/bb.txt","w")
ring,segs,pl=C.build()
for k,s in segs.items():
    az=float(k.split("_")[-1]); r=C.rot(s,-az); r.tessellate(0.1); b=r.optimalBoundingBox() if hasattr(r,'optimalBoundingBox') else r.BoundBox
    o.write("%s radial %.1f..%.1f tang %.1f..%.1f  => %.1f x %.1f, vol %.0f\n"%(k,b.XMin,b.XMax,b.YMin,b.YMax,b.XLength,b.YLength,s.Volume/1000))
o.write("BB_OK\n")
