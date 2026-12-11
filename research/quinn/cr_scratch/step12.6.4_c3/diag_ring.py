import os, sys, time, json
ROOT = os.getcwd(); sys.path.insert(0, os.path.join(ROOT, "build_parts"))
import FreeCAD as App, Part
import importlib.util
spec = importlib.util.spec_from_file_location("c3lib", os.path.join(ROOT, "build_parts", "pd_te_planet_out.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
t0 = time.time()
p = L.params(); m = L.members_of(L.geo(p), "te_ring_out")[0]; bl = m["blank"]; R, hp = bl["disc_r"], bl["ring_pin_holes"]
tools = [L.roof_tool(hp["d"], hp["r"][0], R + L.OVERRUN, hp["z"], t) for t in hp["theta_deg"]]
doc = App.openDocument(os.path.join(ROOT, "parts_cache/topend/te_ring_out.FCStd"))
b = [o for o in doc.Objects if o.TypeId == "PartDesign::Body"][0]
pre = L.pd._baked(b.Shape)
print("DIAG pre", pre.Volume, len(pre.Faces), round(time.time()-t0,1), flush=True)
cut = pre.cut(Part.makeCompound(tools))
print("DIAG occt cut", cut.Volume, "removed", pre.Volume - cut.Volume, "valid", cut.isValid(), len(cut.Solids), round(time.time()-t0,1), flush=True)
ins = 0.0
for t in tools:
    bb = App.BoundBox(t.BoundBox); bb.enlarge(1.0)
    bx = Part.makeBox(bb.XLength, bb.YLength, bb.ZLength, App.Vector(bb.XMin, bb.YMin, bb.ZMin))
    ins += pre.common(bx).Volume - cut.common(bx).Volume
print("DIAG inside removed", ins, "per hole expected", (4*2 - 3.141592653589793*2) * (110 - hp["r"][0]), round(time.time()-t0,1), flush=True)
cut2 = cut.copy(); print("DIAG recomputed volume of a copy", cut2.Volume, flush=True)
print("DIAG_OK", flush=True)
