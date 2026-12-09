"""Step 8.7 helper: reads output/step8/*.step in FreeCAD and writes release/templates/outlines.json.
Run: freecadcmd release/extract_outlines.py     (absolute paths below; no other input)
For the plate members (drill_ring, stabilizer_ring, descent_arm_a) the bottom planar face is read: outer wire = sawn outline, inner wires = holes and bores
(centre and diameter from the STEP, MEASURED). For every shop-made metal part the bounding box in its own frame is recorded (column frame s, t, z for the column
parts, world for the rings), MEASURED from the STEP."""
import json
import math

import FreeCAD as App
import Import

ROOT = "D:/Unleashed Robotics/cutjig/"
COL = {"a": 150.0, "b": 30.0, "c": 270.0}
PLATES = ["drill_ring", "stabilizer_ring", "descent_arm_a", "descent_arm_b"]
BBOX_PARTS = ["cleat_block", "descent_arm", "descent_post", "descent_pad", "loadcell_seat", "loadcell_carrier", "anchor_block", "top_guide", "roller_carrier", "jackscrew",
              "drill_ring", "stabilizer_ring", "column", "rail", "t_crossbar", "t_stem", "washer", "tower", "link_pipe"]
out = {"plates": {}, "bbox": {}}


def load(part):
    doc = App.newDocument("x_" + part)
    Import.insert(ROOT + "output/step8/%s.step" % part, doc.Name)
    res = {}
    for o in doc.Objects:
        if o.TypeId == "Part::Feature" and o.Shape.Solids:
            res[o.Label] = o.Shape.copy()
    App.closeDocument(doc.Name)
    return res


def rot_to_col(sh, x):
    s = sh.copy()
    s.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), -COL[x])
    return s


def bb(sh):
    b = sh.BoundBox
    return [round(v, 3) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)]


cache = {}
for part in sorted({p.rsplit("_", 1)[0] if p.rsplit("_", 1)[-1] in ("a", "b", "c") else p for p in PLATES} | set(BBOX_PARTS)):
    cache[part] = load(part)

for lab, sh in cache["drill_ring"].items():
    pass
for pl in PLATES:
    part = pl.rsplit("_", 1)[0] if pl.rsplit("_", 1)[-1] in ("a", "b", "c") else pl
    sh = cache[part][pl] if pl in cache[part] else list(cache[part].values())[0]
    col = pl[-1] if pl[-1] in COL and pl.startswith("descent_arm") else None
    if col:
        sh = rot_to_col(sh, col)
    low = None
    for f in sh.Faces:
        if f.Surface.__class__.__name__ != "Plane":
            continue
        n = f.normalAt(0, 0)
        if abs(abs(n.z) - 1.0) > 1e-6:
            continue
        z = f.CenterOfMass.z
        if low is None or z < low[0] - 1e-6 or (abs(z - low[0]) < 1e-6 and f.Area > low[1].Area):
            low = (z, f)
    z0, f = low
    outer = [[round(p.x, 3), round(p.y, 3)] for p in f.OuterWire.discretize(Deflection=0.15)]
    holes = []
    for w in f.Wires:
        if w.isSame(f.OuterWire):
            continue
        bbw = w.BoundBox
        hd = {"c": [round((bbw.XMin + bbw.XMax) / 2, 3), round((bbw.YMin + bbw.YMax) / 2, 3)], "d": round(max(bbw.XLength, bbw.YLength), 3)}
        if hd["d"] > 100:
            hd["poly"] = [[round(p.x, 3), round(p.y, 3)] for p in w.discretize(Deflection=0.15)]
        holes.append(hd)
    out["plates"][pl] = {"frame": "column %s (s, t)" % col if col else "world (x, y)", "z_face": round(z0, 3), "outer": outer, "holes": holes, "thickness": round(sh.BoundBox.ZLength if not col else 20.0, 3)}
for part in BBOX_PARTS:
    for lab, sh in cache[part].items():
        x = lab[-1] if lab[-1] in COL and part not in ("drill_ring", "stabilizer_ring", "t_crossbar", "t_stem", "washer") else None
        if lab.split("_")[-1] in COL and part in ("column", "rail", "tower", "link_pipe"):
            pass
        if x and part in ("cleat_block", "descent_arm", "descent_post", "descent_pad", "loadcell_seat", "loadcell_carrier", "anchor_block", "top_guide", "roller_carrier", "jackscrew", "column", "tower"):
            out["bbox"][lab] = {"frame": "column", "bbox": bb(rot_to_col(sh, x)), "volume_mm3": round(sh.Volume, 1)}
        else:
            out["bbox"][lab] = {"frame": "world", "bbox": bb(sh), "volume_mm3": round(sh.Volume, 1)}
with open(ROOT + "release/templates/outlines.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh)
print("OUTLINES_OK", len(out["plates"]), len(out["bbox"]))
