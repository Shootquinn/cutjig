import os, math, json
import FreeCAD as App, Part, Import
ROOT = os.getcwd()
def body(part):
    d = App.openDocument(os.path.join(ROOT, "parts_cache/topend", part + ".FCStd"))
    b = [o for o in d.Objects if o.TypeId == "PartDesign::Body"][0]
    sh = b.Shape.copy(); App.closeDocument(d.Name); return sh
def step(part):
    s = Part.read(os.path.join(ROOT, "output/topend", part + ".step"))
    return s
out = {}
sun, spi = body("te_sun_shaft"), body("te_spider_in")
box = Part.makeBox(40, 40, 3, App.Vector(-20, -20, -21.0))
a, b = sun.common(box), spi.common(box)
out["sun_top_z"] = a.BoundBox.ZMax
out["sun_spider_in_least"] = a.distToShape(b)[0]
out["sun_spider_in_common"] = a.common(b).Volume
for part in ("te_ring_out", "te_ring_in", "te_sun_shaft"):
    f, s = body(part), step(part)
    out[part] = {"fcstd_vol": f.Volume, "step_vol": s.Volume, "d_vol": s.Volume - f.Volume, "fcstd_area": f.Area, "step_area": s.Area,
                 "faces": [len(f.Faces), len(s.Faces)]}
    if part != "te_sun_shaft":
        rmax = 0.0
        for fc in f.Faces:
            if type(fc.Surface).__name__ == "Plane" and abs(fc.normalAt(0, 0).z) < 1e-6:
                for v in fc.Vertexes:
                    if 105 < math.hypot(v.X, v.Y) < 110 - 1e-6:
                        pass
            if type(fc.Surface).__name__ == "Plane" and abs(abs(fc.normalAt(0, 0).z) - 1) < 1e-9:
                vs = [math.hypot(v.X, v.Y) for v in fc.Vertexes]
                if vs and max(vs) < 110.5 and min(vs) > 105.5 and fc.Area < 20:
                    rmax = max(rmax, max(vs))
        out[part]["roof_face_rmax"] = rmax
print("B6_MEASURE " + json.dumps(out), flush=True)
