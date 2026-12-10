"""te_fastener_heads instances against every instance in parts_cache/topend: common volume and least distance (bbox prefilter, 1e-6).
Run under freecadcmd from the repo root. Writes research/quinn/cr_scratch/step12.6.4_b2/heads_vs_cache.json."""
import json
import os
import pathlib

import FreeCAD as App
import Part

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
OUT = ROOT / "research" / "quinn" / "cr_scratch" / "step12.6.4_b2" / "heads_vs_cache.json"
shapes, owner = {}, {}
for jp in sorted(CACHE.glob("*.json")):
    rec = json.loads(jp.read_text(encoding="utf-8"))
    fc = CACHE / f"{jp.stem}.FCStd"
    if not fc.is_file():
        continue
    doc = App.openDocument(str(fc))
    objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup())}
    for ins in rec.get("instances", []):
        if ins["id"] in objs:
            s = Part.getShape(objs[ins["id"]]).copy()
            shapes[ins["id"]] = s.Solids[0] if len(s.Solids) == 1 else s
            owner[ins["id"]] = jp.stem
    App.closeDocument(doc.Name)
CHECK = (os.environ.get("B2_CHECK_PARTS") or "te_fastener_heads").split(",")
heads = [i for i in shapes if owner[i] in CHECK]
rows, over = [], []
for h in heads:
    A = shapes[h].BoundBox
    for o, s in shapes.items():
        if o == h or owner[o] in CHECK and o < h:
            continue
        Bb = s.BoundBox
        if (max(A.XMin, Bb.XMin) - min(A.XMax, Bb.XMax) > 1e-6 or max(A.YMin, Bb.YMin) - min(A.YMax, Bb.YMax) > 1e-6
                or max(A.ZMin, Bb.ZMin) - min(A.ZMax, Bb.ZMax) > 1e-6):
            continue
        v = shapes[h].common(s).Volume
        d = shapes[h].distToShape(s)[0]
        rows.append([h, o, round(v, 4), round(d, 4)])
        if v > 0.01:
            over.append([h, o, round(v, 4)])
res = {"parts": len(set(owner.values())), "instances": len(shapes), "heads": len(heads), "near_pairs": rows, "over_0.01": over}
OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(f"B2_HEADS_CHECK {len(heads)} heads vs {len(shapes)} instances, {len(rows)} bbox-near pairs, {len(over)} over 0.01 mm3", flush=True)
