import Mesh, Part, time, math
m = Mesh.Mesh(r"C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/QMRD3 Bearing 88mm PRINT 8.stl")
comps = m.getSeparateComponents()
def shp(c):
    s = Part.Shape(); s.makeShapeFromMesh(c.Topology, 0.001); return s
t=time.time()
ring, sun = shp(comps[0]), shp(comps[1])
pl = [shp(c) for c in comps[2:]]
print("shapes %.1f s"%(time.time()-t))
def d(a,b,name):
    t=time.time(); r=a.distToShape(b); p,q=r[1][0]
    print("%s gap %.4f at (%.2f,%.2f,%.2f) r %.2f  [%.1f s]"%(name,r[0],p.x,p.y,p.z,math.hypot(p.x,p.y),time.time()-t))
for i,p in enumerate(pl):
    d(p,ring,"planet%d/ring"%i); d(p,sun,"planet%d/sun"%i)
d(pl[0],pl[1],"planet0/planet1")
# radii
import collections
for name,c in (("ring",comps[0]),("sun",comps[1])):
    rs=[math.hypot(pt.x,pt.y) for pt in c.Points]
    print(name,"r min %.3f max %.3f"%(min(rs),max(rs)))
c=comps[2]; b=c.BoundBox; cx=(b.XMin+b.XMax)/2; cy=(b.YMin+b.YMax)/2
rs=[math.hypot(pt.x-cx,pt.y-cy) for pt in c.Points]
print("planet centre r %.3f, tip r %.3f, min r %.3f"%(math.hypot(cx,cy),max(rs),min(rs)))
zs=sorted(set(round(pt.z,2) for pt in comps[2].Points)); print("planet z levels",zs[:12],len(zs))
print("DONE")
