import os, math, json
import FreeCAD as App, Part
ROOT = os.getcwd()
d = App.openDocument(os.path.join(ROOT, "parts_cache/topend/te_ring_out.FCStd"))
f = [o for o in d.Objects if o.TypeId == "PartDesign::Body"][0].Shape.copy(); App.closeDocument(d.Name)
s = Part.read(os.path.join(ROOT, "output/topend/te_ring_out.step"))
s = s.Solids[0] if s.Solids else s
out = {"total": s.Volume - f.Volume}
acc = 0.0
for t in (90, 210, 330):
    a = math.radians(t)
    c = App.Vector(108 * math.cos(a), 108 * math.sin(a), -80.3)
    bx = Part.makeBox(12, 12, 12, c - App.Vector(6, 6, 6))
    dv = s.common(bx).Volume - f.common(bx).Volume
    out[f"hole_{t}"] = dv; acc += dv
out["holes_sum"] = acc
out["rest"] = out["total"] - acc
print("B6_LOSS " + json.dumps(out), flush=True)
