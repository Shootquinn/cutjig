"""B5 diagnostics, read-only on the part FCStds. Run under freecadcmd from the repo root.
A. te_spider_in | te_sun_shaft (unresolved at the 180 s guard): planar faces of both parts near z_F -19.20 (journal top / counterbore roof)
   and -27.20 / -26.20 (hub top / spider underside), radial bands of each face, and the axial gap where bands overlap. No boolean.
B. te_sun_shaft memory in probe_step8_fcstd.measure(): each step printed before it runs, so the last DIAG_STEP line names the step
   that was running when an external 40 GB kill lands."""
import math
import os
import pathlib
import time
import traceback

import FreeCAD as App
import Part

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"


def shape_of(pid, iid=None):
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    objs = [o for o in doc.Objects if o.Label == (iid or pid)]
    o = objs[0]
    sh = Part.getShape(o).copy()
    m = sh.Placement.toMatrix()
    sh.Placement = App.Placement()
    sh.transformShape(m)
    return doc, o, (sh.Solids[0] if len(sh.Solids) == 1 else sh)


def planar_bands(sh, zs, tol=0.05):
    out = []
    for f in sh.Faces:
        if type(f.Surface).__name__ != "Plane":
            continue
        n = f.normalAt(*f.Surface.parameter(f.CenterOfMass))
        if abs(abs(n.z) - 1.0) > 1e-9:
            continue
        z = f.CenterOfMass.z
        if not any(abs(z - q) <= tol for q in zs):
            continue
        rs = [math.hypot(v.Point.x, v.Point.y) for v in f.Vertexes] or [0.0]
        rr = [math.hypot(e.valueAt(e.FirstParameter).x, e.valueAt(e.FirstParameter).y) for e in f.Edges]
        out.append({"z": round(z, 4), "nz": 1 if n.z > 0 else -1, "r_min": round(min(rs + rr), 4), "r_max": round(max(rs + rr), 4),
                    "area": round(f.Area, 3)})
    return out


def part_a():
    zs = (-19.2, -26.2, -27.2)
    d1, _, sp = shape_of("te_spider_in")
    d2, _, su = shape_of("te_sun_shaft")
    a, b = planar_bands(sp, zs), planar_bands(su, zs)
    print("DIAG_A spider_in faces", a, flush=True)
    print("DIAG_A sun_shaft faces", b, flush=True)
    for fs in a:
        for fu in b:
            if fs["nz"] == -1 and fu["nz"] == 1 and min(fs["r_max"], fu["r_max"]) > max(fs["r_min"], fu["r_min"]):
                print(f"DIAG_A facing: spider down face z {fs['z']} r {fs['r_min']}..{fs['r_max']} over sun up face z {fu['z']} "
                      f"r {fu['r_min']}..{fu['r_max']}: axial gap {fs['z'] - fu['z']:.4f}", flush=True)
    t = time.time()
    v = sp.common(su).Volume if os.environ.get("DIAG_COMMON") else None
    print(f"DIAG_A bboxes spider {sp.BoundBox} sun {su.BoundBox}; common {v} ({time.time() - t:.1f} s)", flush=True)
    App.closeDocument(d1.Name)
    App.closeDocument(d2.Name)


def part_b():
    def step(name):
        print(f"DIAG_STEP {name} {time.time() - t0:.1f} s", flush=True)
    t0 = time.time()
    step("open")
    doc = App.openDocument(str(CACHE / "te_sun_shaft.FCStd"))
    o = [x for x in doc.Objects if x.Label == "te_sun_shaft"][0]
    b = o if o.TypeId == "PartDesign::Body" else getattr(o, "LinkedObject", None)
    if b is not None and b.TypeId == "PartDesign::Body":
        feats = [x for x in b.Group if x.isDerivedFrom("PartDesign::Feature")]
        print("DIAG_B features", [(x.Name, x.TypeId.split("::")[-1]) for x in feats], flush=True)
        for f in feats:
            if f.TypeId not in ("PartDesign::Pad", "PartDesign::Pocket", "PartDesign::Hole"):
                continue
            step(f"feature_rec boolean {f.Name} ({f.TypeId.split('::')[-1]})")
            base = f.BaseFeature.Shape if getattr(f, "BaseFeature", None) is not None and not f.BaseFeature.Shape.isNull() else None
            if base is not None:
                d = f.Shape.cut(base) if f.TypeId == "PartDesign::Pad" else base.cut(f.Shape)
                print(f"DIAG_B   {f.Name} changed volume {d.Volume:.3f}", flush=True)
        for x in b.Group:
            if x.TypeId == "Sketcher::SketchObject":
                step(f"sketch solve {x.Name}")
                x.solve()
    step("getShape")
    sh = Part.getShape(o)
    step("optimalBoundingBox(False, False)")
    sh.optimalBoundingBox(False, False)
    step("isValid")
    sh.isValid()
    step("baked")
    c = sh.copy()
    m = c.Placement.toMatrix()
    c.Placement = App.Placement()
    c.transformShape(m)
    c = c.Solids[0] if len(c.Solids) == 1 else c
    step("optimalBoundingBox(True, False)")
    c.optimalBoundingBox(True, False)
    step("CenterOfMass")
    _ = c.CenterOfMass
    step("done")
    print("DIAG_B_OK", flush=True)


try:
    if os.environ.get("DIAG_PART", "A") == "A":
        part_a()
        print("DIAG_A_OK", flush=True)
    else:
        part_b()
except BaseException:
    traceback.print_exc()
    print("DIAG_FAIL", flush=True)
