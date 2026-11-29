# Step 12.1a intake: CD Bearing races (three STEP) and the N42 flange (STEP, FCStd) and Flange.stl.
# Writes races_flange.json. Read-only on sources (BCTJ files copied to scratch first by the caller).
import os, sys, json, math, time
import FreeCAD as App
import Part, Import, Mesh

ROOT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig"
OUT = os.path.join(ROOT, r"research\quinn\cr_scratch\step12.1a_intake")
SCR = os.path.join(OUT, "bctj_copy")
t0 = time.time()
res = {}

def surf_summary(s):
    """Faces grouped by surface type with key parameters."""
    out = []
    for i, f in enumerate(s.Faces):
        su = f.Surface
        n = su.__class__.__name__
        d = dict(i=i, type=n, area=round(f.Area, 3))
        bb = f.BoundBox
        d["bbox"] = [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]
        if n == "Cylinder":
            d.update(r=round(su.Radius, 4), axis=[round(c, 4) for c in su.Axis], c=[round(c, 3) for c in su.Center])
        elif n == "Plane":
            d.update(normal=[round(c, 4) for c in su.Axis], pos=[round(c, 3) for c in su.Position])
        elif n == "Cone":
            d.update(semi_deg=round(math.degrees(su.SemiAngle), 4), axis=[round(c, 4) for c in su.Axis],
                     apex=[round(c, 3) for c in su.Apex], r_ref=round(su.Radius, 4), c=[round(c, 3) for c in su.Center])
        elif n == "Toroid":
            d.update(R=round(su.MajorRadius, 4), r=round(su.MinorRadius, 4), axis=[round(c, 4) for c in su.Axis],
                     c=[round(c, 3) for c in su.Center])
        elif n == "Sphere":
            d.update(r=round(su.Radius, 4), c=[round(c, 3) for c in su.Center])
        elif n == "SurfaceOfRevolution":
            d.update(axis=[round(c, 4) for c in su.Direction], loc=[round(c, 3) for c in su.Location])
        out.append(d)
    return out

def load_step(path):
    doc = App.newDocument("d%d" % len(App.listDocuments()))
    Import.insert(path, doc.Name)
    sols = []
    for o in doc.Objects:
        if o.TypeId == "Part::Feature" and not o.Shape.isNull():
            g = o.Shape.copy(); g.Placement = o.getGlobalPlacement()
            for s in g.Solids:
                sols.append((o.Label, s))
    return sols

def profile_in_xz(s, axis_z=True):
    """Half-plane section at theta = 0 (XZ plane, x >= 0) of a solid of revolution about Z."""
    bb = s.BoundBox
    L = 4 * max(bb.XLength, bb.YLength, bb.ZLength)
    pl = Part.makePlane(L, L, App.Vector(0, 0, bb.ZMin - L / 2), App.Vector(0, -1, 0))  # XZ plane, x from 0
    sec = s.section(pl)
    edges = []
    for e in sec.Edges:
        pts = e.discretize(Number=60)
        edges.append(dict(kind=e.Curve.__class__.__name__,
                          p0=[round(e.Vertexes[0].X, 4), round(e.Vertexes[0].Z, 4)],
                          p1=[round(e.Vertexes[-1].X, 4), round(e.Vertexes[-1].Z, 4)],
                          len=round(e.Length, 4),
                          circ=(dict(r=round(e.Curve.Radius, 4), cx=round(e.Curve.Center.x, 4), cz=round(e.Curve.Center.z, 4))
                                if e.Curve.__class__.__name__ == "Circle" else None),
                          pts=[[round(p.x, 4), round(p.z, 4)] for p in pts[::6]]))
    return edges

for fn in ("CD Bearing Inner Race (Fore).step", "CD Bearing Outer Race (Aft).step", "CD Bearing Outer Race.step"):
    sols = load_step(os.path.join(ROOT, fn))
    lst = []
    for lab, s in sols:
        bb = s.BoundBox
        d = dict(label=lab, vol=round(s.Volume, 2), nfaces=len(s.Faces),
                 bbox=[round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)],
                 com=[round(c, 3) for c in s.CenterOfMass], faces=surf_summary(s))
        lst.append(d)
    res[fn] = lst
    print(fn, len(sols), "solids", "%.1f s" % (time.time() - t0), flush=True)

# Flange: N42 step
sols = load_step(os.path.join(SCR, "N42_flange.step"))
res["N42_flange.step"] = [dict(label=l, vol=round(s.Volume, 2), area=round(s.Area, 2), nfaces=len(s.Faces),
                               bbox=[round(v, 3) for v in (s.BoundBox.XMin, s.BoundBox.YMin, s.BoundBox.ZMin, s.BoundBox.XMax, s.BoundBox.YMax, s.BoundBox.ZMax)],
                               com=[round(c, 3) for c in s.CenterOfMass], faces=surf_summary(s)) for l, s in sols]
if sols:
    sols[0][1].exportBrep(os.path.join(OUT, "n42_step.brep"))
print("N42 step", len(sols), flush=True)

# Flange: N42 FCStd (tip shapes of bodies / visible features)
fc = App.openDocument(os.path.join(SCR, "N42_flange.FCStd"))
fcl = []
for o in fc.Objects:
    if o.TypeId in ("PartDesign::Body", "Part::Feature", "Part::Cut", "Part::Fusion", "Part::MultiFuse", "Part::MultiCommon") or o.TypeId.startswith("PartDesign::"):
        try:
            sh = o.Shape
        except Exception:
            continue
        if sh.isNull() or not sh.Solids:
            continue
        bb = sh.BoundBox
        fcl.append(dict(name=o.Name, label=o.Label, type=o.TypeId, vol=round(sh.Volume, 2),
                        bbox=[round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)],
                        inlist=[q.Name for q in o.InList]))
res["N42_flange.FCStd"] = fcl
# spreadsheet / properties
sp = []
for o in fc.Objects:
    if o.TypeId == "Spreadsheet::Sheet":
        cells = {}
        for c in o.getUsedCells():
            try:
                cells[c] = str(o.get(c))
            except Exception:
                cells[c] = str(o.getContents(c))
        sp.append(dict(name=o.Name, label=o.Label, cells=cells))
res["N42_flange.FCStd_sheets"] = sp
print("N42 FCStd", len(fcl), "shapes", flush=True)

# Flange.stl
m = Mesh.Mesh(os.path.join(SCR, "Flange.stl"))
bb = m.BoundBox
res["Flange.stl"] = dict(facets=m.CountFacets, points=m.CountPoints, vol=round(m.Volume, 2), area=round(m.Area, 2),
                         solid=m.isSolid(), bbox=[round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)])
pts = m.Points
import statistics
res["Flange.stl"]["com_pts"] = [round(sum(p.x for p in pts) / len(pts), 3), round(sum(p.y for p in pts) / len(pts), 3), round(sum(p.z for p in pts) / len(pts), 3)]

with open(os.path.join(OUT, "races_flange.json"), "w") as f:
    json.dump(res, f, indent=1)
print("SENTINEL races_flange done %.1f s" % (time.time() - t0))
