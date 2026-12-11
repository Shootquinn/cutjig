"""Step 8.75.18 assembly overlap probe (Loftsman F-4). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_assembly_overlap.py
Read-only on output/step8/jig_assembly.FCStd (never saved). Sets the pose sheet to `start` in memory, takes the placed shape of every App::Link
(Part.getShape), prefilters every pair by bounding box (gap above 0 is skipped), measures Shape.common volume of the rest and writes every pair at or above
RECORD_MIN. Control: each link that takes part in a pair of TOL or more is moved 1 mm in x in memory and its pairs are measured again (`control`).
Env: STEP8_ASM_OUT (folder with jig_assembly.FCStd, default output/step8), STEP8_ASM_OVERLAP_PROBE (output json, default results/probes/step8_assembly_overlap.json).
Sentinel ASM_OVERLAP_OK."""
import json
import math
import os
import pathlib
import sys
import time
import traceback

import FreeCAD as App  # noqa: E402
import Part  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "tests" / "probes"))
from overlap_rules import TOL  # noqa: E402

OUT_DIR = pathlib.Path(os.environ.get("STEP8_ASM_OUT") or ROOT / "output" / "step8")
OUT = pathlib.Path(os.environ.get("STEP8_ASM_OVERLAP_PROBE") or ROOT / "results" / "probes" / "step8_assembly_overlap.json")
FCSTD = OUT_DIR / "jig_assembly.FCStd"
RECORD_MIN = 0.01        # mm3; a common volume under this is a contact and is not written
MOVE_MM = 1.0


def bb(sh):
    try:
        b = sh.optimalBoundingBox(False, False)
    except Exception:       # a void shape (no geometry behind the link)
        return None
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


def gap(a, b):
    d = [max(0.0, max(a[k], b[k]) - min(a[k + 3], b[k + 3])) for k in range(3)]
    return math.sqrt(sum(v * v for v in d))


def plain(sh):
    """The shape without its element map (a BRep round trip): Shape.common on mapped PartDesign shapes is slow and logs a hasher mismatch per call."""
    out = Part.Shape()
    out.importBrepFromString(sh.exportBrepToString())
    return out


def common(a, b):
    try:
        return round(a.common(b).Volume, 3), None
    except Exception as ex:
        return None, str(ex)[:120]


def main():
    t0 = time.time()
    doc = App.openDocument(str(FCSTD))
    sh = doc.getObject("Poses")
    if sh is not None:
        sh.set("B1", "1")
        doc.recompute()
    links = sorted((o for o in doc.Objects if o.TypeId == "App::Link"), key=lambda o: o.Label)
    shapes = {o.Label: plain(Part.getShape(o)) for o in links}
    print("shapes %d %.1f s" % (len(shapes), time.time() - t0), flush=True)
    boxes = {k: bb(v) for k, v in shapes.items()}
    empty = sorted(k for k, v in boxes.items() if v is None)
    for k in empty:
        del shapes[k], boxes[k]
    names = sorted(shapes)
    pairs, box_hits = [], 0
    for i, a in enumerate(names):
        if i % 25 == 0:
            print("pair row %d of %d, %d bbox hits, %.1f s" % (i, len(names), box_hits, time.time() - t0), flush=True)
        for b in names[i + 1:]:
            if gap(boxes[a], boxes[b]) > 1e-6:
                continue
            box_hits += 1
            t1 = time.time()
            v, err = common(shapes[a], shapes[b])
            if time.time() - t1 > 3.0:
                print("slow pair %s | %s %.1f s -> %s" % (a, b, time.time() - t1, v), flush=True)
            if v is None:
                pairs.append({"a": a, "b": b, "overlap_mm3": None, "error": err})
            elif v > RECORD_MIN:
                pairs.append({"a": a, "b": b, "overlap_mm3": v})
    involved = sorted({n for p in pairs if p["overlap_mm3"] is not None and p["overlap_mm3"] >= TOL for n in (p["a"], p["b"])})
    control = []
    for n in involved:
        m = shapes[n].copy()
        m.translate(App.Vector(MOVE_MM, 0.0, 0.0))
        mb = bb(m)
        for o in names:
            if o == n or gap(mb, boxes[o]) > 1e-6:
                continue
            v, err = common(m, shapes[o])
            a, b = sorted((n, o))
            if v is None:
                control.append({"moved": n, "a": a, "b": b, "overlap_mm3": None, "error": err})
            elif v > RECORD_MIN:
                control.append({"moved": n, "a": a, "b": b, "overlap_mm3": v})
    data = {"sentinel": "ASM_OVERLAP_OK", "run_started_epoch": t0, "assembly": str(FCSTD), "assembly_mtime": FCSTD.stat().st_mtime, "pose": "start",
            "links": len(names) + len(empty), "empty_links": empty, "link_names": sorted(names + empty), "pairs_total": len(names) * (len(names) - 1) // 2, "pairs_bbox_hit": box_hits,
            "record_min_mm3": RECORD_MIN, "tol_mm3": TOL, "pairs": pairs, "control_move_mm": MOVE_MM, "control": control}
    App.closeDocument(doc.Name)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("ASM_OVERLAP_OK %d links, %d bbox pairs, %d recorded, %d at or above TOL, %.1f s" % (
        len(names), box_hits, len(pairs), sum(1 for p in pairs if p["overlap_mm3"] is None or p["overlap_mm3"] >= TOL), time.time() - t0), flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("ASM_OVERLAP_FAIL", flush=True)
