"""R-B6-7 record-only pass: open each saved FCStd (never saved back), read each Body's optimalBoundingBox(True, False), rewrite only the instance
"bbox" and the part "bbox" in parts_cache/topend/<part>.json (other fields and order unchanged). Old and new boxes -> logs/bbox_records.json."""
import json, os, hashlib, time
import FreeCAD as App, Part
ROOT = os.getcwd()
CACHE = os.path.join(ROOT, "parts_cache", "topend")
PARTS = ["te_planet_out", "te_planet_in", "te_ring_out", "te_ring_in", "te_spider_out", "te_spider_in", "te_sun_shaft",
         "te_drill_flange", "te_iris_bevel", "te_pinion_drill", "te_pinion_iris"]
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
rep = {}
for part in PARTS:
    t0 = time.time()
    fc, js = os.path.join(CACHE, part + ".FCStd"), os.path.join(CACHE, part + ".json")
    h0, m0 = sha(fc), os.path.getmtime(fc)
    rec = json.load(open(js, encoding="utf-8"))
    doc = App.openDocument(fc)
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId == "PartDesign::Body"}
        old_part = rec["bbox"]
        rows = {}
        for ins in rec["instances"]:
            sh = Part.getShape(objs[ins["id"]]).copy()
            bb = sh.optimalBoundingBox(True, False)
            new = [round(v, 3) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]
            rows[ins["id"]] = {"old": ins["bbox"], "new": new}
            ins["bbox"] = new
    finally:
        App.closeDocument(doc.Name)
    insts = rec["instances"]
    rec["bbox"] = [round(min(i["bbox"][k] for i in insts), 3) for k in range(3)] + [round(max(i["bbox"][k] for i in insts), 3) for k in range(3, 6)]
    with open(js, "w", encoding="utf-8") as f:
        f.write(json.dumps(rec, indent=1))
    if sha(fc) != h0 or os.path.getmtime(fc) != m0:
        raise SystemExit(f"BBOX_RECORDS_FAIL {part}: FCStd changed")
    rep[part] = {"part_old": old_part, "part_new": rec["bbox"], "instances": rows, "fcstd_sha256": h0, "s": round(time.time() - t0, 1)}
    print(f"BBOX_PART {part} old {old_part} new {rec['bbox']} {time.time() - t0:.1f} s", flush=True)
open(os.path.join(ROOT, "research/quinn/cr_scratch/step12.6.4_c3/logs/bbox_records.json"), "w", encoding="utf-8").write(json.dumps(rep, indent=1))
print("BBOX_RECORDS_OK", len(rep), "parts", flush=True)
