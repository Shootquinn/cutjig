# Step 12.1a intake, stage 1: load the PSRU STEP, dump every Part::Feature with its
# GLOBAL placement applied, and write each solid to BREP for fast stage-2 analysis.
# Independent of step12.1_orch_count_teeth.py.
import os, sys, json, time
import FreeCAD as App
import Part, Import

ROOT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig"
SRC = os.path.join(ROOT, "Double Planetary - Helical Gear Remix.step")
OUT = os.path.join(ROOT, r"research\quinn\cr_scratch\step12.1a_intake")
BREP = os.path.join(OUT, "psru_brep")
os.makedirs(BREP, exist_ok=True)

t0 = time.time()
doc = App.newDocument("psru")
Import.insert(SRC, doc.Name)
print("loaded in %.1f s, %d objects" % (time.time() - t0, len(doc.Objects)), flush=True)

def path_of(o):
    chain = []
    p = o
    seen = set()
    while True:
        parents = [q for q in p.InList if q.TypeId in ("App::Part", "App::DocumentObjectGroup", "App::Link")]
        if not parents or parents[0].Name in seen:
            break
        p = parents[0]
        seen.add(p.Name)
        chain.append(p.Label)
    return "/".join(reversed(chain))

rows = []
k = 0
for o in doc.Objects:
    if o.TypeId != "Part::Feature":
        continue
    sh = o.Shape
    if sh.isNull() or not sh.Solids:
        continue
    gp = o.getGlobalPlacement()
    # Part::Feature.Shape carries the object's own Placement; replace it with the global one
    g = sh.copy()
    g.Placement = gp
    for i, s in enumerate(g.Solids):
        fn = "s%03d.brep" % k
        s.exportBrep(os.path.join(BREP, fn))
        bb = s.BoundBox
        cyl = []
        for f in s.Faces:
            su = f.Surface
            if su.__class__.__name__ == "Cylinder":
                cyl.append([round(su.Radius, 4), [round(c, 4) for c in su.Axis], [round(c, 3) for c in su.Center], round(f.Area, 2)])
        rows.append(dict(k=k, file=fn, name=o.Name, label=o.Label, path=path_of(o), solid=i,
                         vol=round(s.Volume, 2), nfaces=len(s.Faces),
                         bbox=[round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)],
                         com=[round(c, 3) for c in s.CenterOfMass],
                         gplace=[[round(c, 4) for c in gp.Base], [round(c, 5) for c in gp.Rotation.Q]],
                         cyl=cyl))
        k += 1

with open(os.path.join(OUT, "psru_dump.json"), "w") as f:
    json.dump(rows, f, indent=1)
print("solids:", k)
print("SENTINEL psru_dump done %.1f s" % (time.time() - t0))
