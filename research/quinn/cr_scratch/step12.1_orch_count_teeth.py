import sys, math, json
import FreeCAD as App, Part, Import
import numpy as np

src = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\Double Planetary - Helical Gear Remix.step"
out = r"C:\Users\QUINNM~1\AppData\Local\Temp\claude\0736143758e3b973\436469ac-3fb0-46eb-b748-41179a009446\scratchpad\teeth.json"

doc = App.newDocument("g")
Import.insert(src, doc.Name)
doc.recompute()

def label_path(o):
    names = [o.Label]
    for p in o.InList:
        names.append(p.Label)
    return " < ".join(names)

def teeth_of_wire(w, c, ax, u, v):
    pts = []
    for e in w.Edges:
        n = max(50, int(e.Length / 0.05))
        pts += e.discretize(n)
    P = np.array([[p.x, p.y, p.z] for p in pts]) - c
    x = P @ u; y = P @ v
    r = np.hypot(x, y); th = np.arctan2(y, x)
    o = np.argsort(th); r = r[o]; th = th[o]
    # resample on uniform angle grid
    g = np.linspace(-math.pi, math.pi, 7200, endpoint=False)
    rg = np.interp(g, th, r, period=2 * math.pi)
    mid = 0.5 * (rg.max() + rg.min())
    s = rg > mid
    ups = int(np.sum(s & ~np.roll(s, 1)))
    return ups, float(rg.min()), float(rg.max())

res = []
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull():
        continue
    if o.TypeId not in ("Part::Feature",):
        continue
    sh = o.Shape
    for i, so in enumerate(sh.Solids):
        M = so.MatrixOfInertia
        I = np.array([[M.A11, M.A12, M.A13], [M.A21, M.A22, M.A23], [M.A31, M.A32, M.A33]])
        w_, V = np.linalg.eigh(I)
        # axis = eigenvector whose eigenvalue is most distinct (disk: largest)
        d = [abs(w_[0] - w_[1]) + abs(w_[0] - w_[2]), abs(w_[1] - w_[0]) + abs(w_[1] - w_[2]), abs(w_[2] - w_[0]) + abs(w_[2] - w_[1])]
        k = int(np.argmax(d))
        ax = V[:, k]; ax = ax / np.linalg.norm(ax)
        u = V[:, (k + 1) % 3]; v = np.cross(ax, u)
        cm = so.CenterOfMass; c = np.array([cm.x, cm.y, cm.z])
        # extent along axis
        vs = np.array([[p.Point.x, p.Point.y, p.Point.z] for p in so.Vertexes]) - c
        h = vs @ ax
        entry = {"label": label_path(o), "solid": i, "vol": so.Volume,
                 "axis": [round(a, 4) for a in ax], "center": [round(a, 2) for a in c],
                 "axial_len": float(h.max() - h.min()), "wires": []}
        try:
            wires = so.slice(App.Vector(*ax), float(np.dot(ax, c)))
        except Exception as ex:
            wires = []; entry["err"] = str(ex)
        for wi in wires:
            try:
                t, rmin, rmax = teeth_of_wire(wi, c, ax, u, v)
                entry["wires"].append({"teeth_est": t, "r_min": round(rmin, 3), "r_max": round(rmax, 3)})
            except Exception as ex:
                entry["wires"].append({"err": str(ex)})
        res.append(entry)

json.dump(res, open(out, "w"), indent=1)
print("DONE", len(res))
