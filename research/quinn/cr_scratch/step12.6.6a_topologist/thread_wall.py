import FreeCAD as App, math, json
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
d = App.openDocument(ROOT + "parts_cache/topend/te_psru_housing.FCStd")
H = [o for o in d.Objects if o.TypeId == "PartDesign::Body"][0].Shape.copy()
App.closeDocument(d.Name)
bore = [f for f in H.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - 97.0) < 1e-6][0]
res = {}
# thread faces: those whose vertices lie near z -64.9 +- 3.5 and r 97.5..110.1, excluding z-cylinders
thr = []
for i, f in enumerate(H.Faces):
    vs = f.Vertexes
    if not vs: continue
    if all(abs(v.Z + 64.9) < 3.6 for v in vs) and all(97.0 < math.hypot(v.X, v.Y) < 110.5 for v in vs) and type(f.Surface).__name__ != "Plane" or i in (21, 23):
        if all(abs(v.Z + 64.9) < 3.6 for v in vs):
            thr.append(i)
mind = min(H.Faces[i].distToShape(bore)[0] for i in thr if H.Faces[i].BoundBox.XLength < 20)
pts_r = []
for i in thr:
    f = H.Faces[i]
    for e in f.Edges:
        for p in e.discretize(Distance=0.05):
            pts_r.append(math.hypot(p.x, p.y))
res = dict(n_thread_faces=len(thr), min_dist_to_r97_bore=round(mind, 4), min_edge_r=round(min(pts_r), 4))
print("THREAD_WALL", json.dumps(res), flush=True)
open(ROOT + "research/quinn/cr_scratch/step12.6.6a_topologist/thread_wall.json", "w").write(json.dumps(res))
