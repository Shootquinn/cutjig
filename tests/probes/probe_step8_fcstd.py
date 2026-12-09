"""Step 8.75 P-1 probe for tests/test_step8_fcstd_parity.py. Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_fcstd.py
Read-only on every FCStd (openDocument, closeDocument, never save). For each parts_cache/step8/<part>.json records whether
parts_cache/step8/<part>.FCStd exists and, per JSON instance id, the object whose Label equals the id: TypeId, linked TypeId (App::Link),
Body feature count (PartDesign::Feature objects in the Body Group), feature type names, Tip, volume, isValid, solid count and
optimalBoundingBox of the object's global shape. Writes results/probes/step8_fcstd.json with sentinel STEP8_FCSTD_PROBE_OK.
Env: STEP8_FCSTD_CACHE (dir holding <part>.json and <part>.FCStd, default parts_cache/step8), STEP8_FCSTD_OUT (output json,
default results/probes/step8_fcstd.json). The controls run the probe with both set."""
import json
import os
import pathlib
import sys
import time
import traceback

import FreeCAD as App  # noqa: E402
import Part  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
CACHE = pathlib.Path(os.environ.get("STEP8_FCSTD_CACHE") or ROOT / "parts_cache" / "step8")
OUT = pathlib.Path(os.environ.get("STEP8_FCSTD_OUT") or ROOT / "results" / "probes" / "step8_fcstd.json")


def body_of(o):
    if o.TypeId == "PartDesign::Body":
        return o
    if o.TypeId == "App::Link" and o.LinkedObject is not None and o.LinkedObject.TypeId == "PartDesign::Body":
        return o.LinkedObject
    return None


def measure(o):
    rec = {"type": o.TypeId}
    if o.TypeId == "App::Link":
        lo = o.LinkedObject
        rec["linked_type"] = lo.TypeId if lo is not None else None
        rec["linked_label"] = lo.Label if lo is not None else None
    b = body_of(o)
    if b is not None:
        feats = [x for x in b.Group if x.isDerivedFrom("PartDesign::Feature")]
        rec["n_features"] = len(feats)
        rec["feature_types"] = [x.TypeId for x in feats]
        rec["tip"] = b.Tip.Name if b.Tip is not None else None
    try:
        sh = Part.getShape(o)
    except Exception:
        sh = getattr(o, "Shape", None)
    if sh is None or sh.isNull():
        rec.update({"shape": False, "volume": None, "valid": False, "solids": 0, "bbox": None})
        return rec
    try:
        bb = sh.optimalBoundingBox(False, False)
    except Exception:
        bb = sh.BoundBox
    rec.update({"shape": True, "volume": sh.Volume, "valid": bool(sh.isValid()), "solids": len(sh.Solids),
                "bbox": [bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax]})
    return rec


def main():
    t0 = time.time()
    parts = {}
    for jp in sorted(CACHE.glob("*.json")):
        pid = jp.stem
        meta = json.loads(jp.read_text(encoding="utf-8"))
        ids = [i["id"] for i in meta.get("instances", [])]
        fp = CACHE / f"{pid}.FCStd"
        ent = {"fcstd": str(fp), "exists": fp.is_file(), "instances": {}}
        if ent["exists"]:
            ent["mtime"] = fp.stat().st_mtime
            doc = App.openDocument(str(fp))
            by = {}
            for o in doc.Objects:
                by.setdefault(o.Label, o)
            for iid in ids:
                o = by.get(iid)
                ent["instances"][iid] = {"found": False} if o is None else dict(measure(o), found=True)
            App.closeDocument(doc.Name)
        parts[pid] = ent
    data = {"sentinel": "STEP8_FCSTD_PROBE_OK", "run_started_epoch": t0, "freecad_version": ".".join(App.Version()[:3]),
            "cache": str(CACHE), "parts": parts}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    n = sum(1 for p in parts.values() if p["exists"])
    print("STEP8_FCSTD_PROBE_OK %d parts, %d FCStd found %.1f s" % (len(parts), n, time.time() - t0), flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("STEP8_FCSTD_PROBE_FAIL", flush=True)
