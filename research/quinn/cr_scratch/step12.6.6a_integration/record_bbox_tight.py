"""12.6.6a integration: rewrite the record bbox (top level and per instance) of the 12.6.6a parts with the tight box (R-B6-7,
optimalBoundingBox(True, False)), as te_6a_common.merge_record / te_b2_common.write_record now write it. The FCStd is read only.
Run under freecadcmd from the repo root. Sentinel RECORD_BBOX_OK."""
import json
import os

import FreeCAD as App
import Part

PARTS = ("te_backcap", "te_drill_flange", "te_spider_out", "te_psru_housing")
for pid in PARTS:
    rp = os.path.join(os.getcwd(), "parts_cache", "topend", f"{pid}.json")
    rec = json.load(open(rp, encoding="utf-8"))
    d = App.openDocument(os.path.join(os.getcwd(), "parts_cache", "topend", f"{pid}.FCStd"))
    for ins in rec["instances"]:
        b = [o for o in d.Objects if o.TypeId == "PartDesign::Body" and o.Label == ins["id"]][0]
        bb = Part.getShape(b).optimalBoundingBox(True, False)
        old = ins["bbox"]
        ins["bbox"] = [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]
        print("RECORD_BBOX", ins["id"], old, "->", ins["bbox"], flush=True)
    if len(rec["instances"]) == 1 and "bbox" in rec:
        rec["bbox"] = rec["instances"][0]["bbox"]
    App.closeDocument(d.Name)
    open(rp, "w", encoding="utf-8").write(json.dumps(rec, indent=1))
print("RECORD_BBOX_OK", flush=True)
os._exit(0)
