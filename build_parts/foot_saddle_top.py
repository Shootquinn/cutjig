"""Quinn's foot saddle C, inverted, at the three column tops (Quinn 2026-12-13: test-fitted; replaces the 6 frame_bracket instances).
Source: root `Foot Saddle.step` (Quinn's whole-jig export), the C saddle at column c (plate on the stem top z_S 81.05, socket up), shape unchanged.
Placement (Quinn's method 2026-12-13): saddle C as placed at the foot, flipped 180 deg about its radial (s) axis with XY kept, translated straight up
until the plate face seats on the top member (plate face 81.05 -> 1621.05, column top / top-bar bottom; socket hangs down over the column top);
then 90 deg about the column axis so the plate runs along its top bar with the holes on the bar slot lines s 296 / 326 (the foot plate runs
along the stem the same way); patterned 3x about the jig axis at 120 deg (columns c 270, a 150, b 30). One notch per saddle in the inboard socket wall:
the envelope of the upper HGR15 rail (full height, through the plate) and of the upper HGH15CA block and carriage bracket at top_stop, each + 1 mm,
through the wall to the column face and down through the socket rim (the foot socket ends 10 under the lower rail; the upper rail runs to the column top).
Adds foot_saddle_top_a / _b / _c to parts_cache/step8/foot_saddle.FCStd and .json (the 3 feet stay), re-exports output/step8/foot_saddle.step.
Run after build_parts/foot_saddle_quinn.py (which rewrites the record with the feet only): freecadcmd build_parts/foot_saddle_top.py. Sentinel FOOT_SADDLE_TOP_OK."""
import json
import math
import traceback

ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
SRC = ROOT + "Foot Saddle.step"
PC = ROOT + "parts_cache/step8/"
R_COL = 311.0
COL_DEG = {"a": 150.0, "b": 30.0, "c": 270.0}
Z_BAR_TOP = 81.05
Z_COL_TOP = 1621.05
TOP_STOP_DZ = 374.85                                                                    # params jig2.poses (moving group at top_stop)


def main():
    import FreeCAD as App
    import Part
    import Import
    s = Part.Shape()
    s.read(SRC)
    th = math.radians(COL_DEG["c"])
    cx, cy = R_COL * math.cos(th), R_COL * math.sin(th)
    hits = [so for so in s.Solids if abs(so.BoundBox.ZMin - Z_BAR_TOP) < 0.1 and so.BoundBox.ZMax < 300 and 5e5 < so.Volume < 1e6
            and len(so.Faces) > 100 and math.hypot(so.CenterOfMass.x - cx, so.CenterOfMass.y - cy) < 60]
    assert len(hits) == 1, len(hits)
    loc = hits[0].copy()
    loc.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), -COL_DEG["c"])               # column-c frame
    zm = (Z_BAR_TOP + Z_COL_TOP) / 2.0
    loc.rotate(App.Vector(R_COL, 0, zm), App.Vector(1, 0, 0), 180.0)                    # inverted: plate face to the column top, socket down
    loc.rotate(App.Vector(R_COL, 0, 0), App.Vector(0, 0, 1), 90.0)                      # second rotation: plate along the top bar (t), holes on the bar slot lines s 296 / 326
    b = loc.BoundBox
    assert abs(b.ZMax - Z_COL_TOP) < 1e-6, b
    wc = loc.copy()
    wc.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), COL_DEG["c"])                 # world, column c
    # Notch (lane 16): the foot socket ends 10 under the lower rail; at the top the upper HGR15 runs to the column top and the upper HGH15CA block and
    # carriage bracket rise into the socket at top_stop. Cut the common envelope of each + 1 mm, through the full wall to the column face, down through the socket rim.
    notch = []
    env = {}
    for part, iid, dz in (("rail", "rail_up_c", 0.0), ("cage_block", "cage_block_up_c", TOP_STOP_DZ), ("cage_bracket", "cage_bracket_up_c", TOP_STOP_DZ)):
        d = App.openDocument(PC + part + ".FCStd")
        sh = [Part.getShape(o).copy() for o in d.Objects if o.Label == iid][0]
        App.closeDocument(d.Name)
        sh.translate(App.Vector(0, 0, dz))
        cm = wc.common(sh)
        if cm.Volume <= 1e-6:
            continue
        cb = cm.BoundBox
        x0, x1 = cb.XMin - 1.0, cb.XMax + 1.0
        y0 = min(cb.YMin - 1.0, -R_COL + 30.0 - 0.3)                                    # column c inboard face y -281: through the wall to the 0.3 clearance
        y1 = cb.YMax + 1.0
        z0 = b.ZMin - 1.0
        z1 = Z_COL_TOP + 1.0 if part == "rail" else cb.ZMax + 1.0
        env[iid] = [round(v, 2) for v in (x0, y0, z0, x1, y1, z1)] + [round(cm.Volume, 1)]
        notch.append(Part.makeBox(x1 - x0, y1 - y0, z1 - z0, App.Vector(x0, y0, z0)))
    if notch:
        wc = wc.cut(notch[0].multiFuse(notch[1:]) if len(notch) > 1 else notch[0]).removeSplitter()
        assert len(wc.Solids) == 1 and wc.isValid()
    print("NOTCH", json.dumps(env), flush=True)
    doc = App.openDocument(PC + "foot_saddle.FCStd")
    for x in "abc":
        old = doc.getObject("foot_saddle_top_" + x)
        if old:
            doc.removeObject(old.Name)
    grp = [o for o in doc.Objects if o.TypeId == "App::DocumentObjectGroup"]
    for x in "abc":
        o = doc.addObject("Part::Feature", "foot_saddle_top_" + x)
        o.Label = "foot_saddle_top_" + x
        w = wc.copy()
        w.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), COL_DEG[x] - COL_DEG["c"])   # pattern 3x at 120 deg about the jig axis
        o.Shape = w
        if grp:
            grp[0].addObject(o)
    doc.recompute()
    doc.save()
    rec = json.load(open(PC + "foot_saddle.json", encoding="utf-8"))
    rec["instances"] = [i for i in rec["instances"] if not i["id"].startswith("foot_saddle_top_")]
    objs = []
    for x in "abc":
        o = doc.getObject("foot_saddle_top_" + x)
        w = o.Shape
        bb = w.optimalBoundingBox(False, False)
        rec["instances"].append({"id": o.Label, "valid": w.isValid(), "solids": len(w.Solids), "faces": len(w.Faces), "volume_mm3": round(w.Volume, 3),
                                 "bbox": [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]})
        rec.setdefault("print_placement", {})[o.Label] = [[[0, 0, 1], 0.0]]
    objs = [o for o in doc.Objects if o.TypeId == "Part::Feature" and o.Label.startswith("foot_saddle_")]
    Import.export(objs, ROOT + "output/step8/foot_saddle.step")
    App.closeDocument(doc.Name)
    rec["make"] = ("printed PLA (Quinn's design), 6 saddles: feet A, B = A mirrored, C on the base bars; 3 x C inverted at the column tops under the top bars "
                   "(replace the frame brackets, Quinn 2026-12-13 test fit); printed upright, socket up, on the plate (Quinn's 3mf)")
    feats = [f for f in rec.get("features", []) if "column tops" not in f]
    feats.append("top C (root Foot Saddle.step, unchanged): flipped 180 deg about its radial axis, XY as at the foot, raised so the plate face seats on the top bar "
                 "bottom z_S 1621.05 (plate 1607.05..1621.05, socket 84.6 outside down over the column top to 1491.05); patterned 3x at 120 deg; build_parts/foot_saddle_top.py")
    rec["features"] = feats
    rec["top_source"] = "root Foot Saddle.step (Quinn), C saddle at column c, shape unchanged; placement in build_parts/foot_saddle_top.py"
    open(PC + "foot_saddle.json", "w", encoding="utf-8").write(json.dumps(rec, indent=1))
    print("FOOT_SADDLE_TOP_OK", [i["bbox"] for i in rec["instances"] if i["id"].startswith("foot_saddle_top_")], flush=True)


try:
    main()
except Exception:
    traceback.print_exc()
    print("FOOT_SADDLE_TOP_FAIL", flush=True)
