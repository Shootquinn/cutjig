"""Amendment 12.6.5 B5-3b (orchestrator ruling 2026-12-10): FP-9 STEP parity for the gear parts without a boolean. For each instance of
each listed part, the STEP solid (Import.insert of output/topend/<pid>.step, labels = instance ids) is compared with the FCStd solid
(Part.getShape of the instance object), both with the Placement folded in (as probe_step8_fcstd.baked), by volume, area, centre of mass,
bbox (6 values), face count and edge count. The record goes into results/probes/topend_fcstd_parts/<pid>.json (a --no-step part file of
run_fcstd_per_part.py r2) as parts[pid].instances[iid].step = {found, method: "invariants", invariants: {name: [fcstd, step]}, com,
bbox_min}; run_fcstd_per_part.py --skip-done then merges it. The test (TE-B10, closed list STEP_INVARIANT_PARTS) applies 1e-6 relative.

Run under freecadcmd from the repo root:
    STEP_INV_PARTS=te_planet_in,te_planet_out freecadcmd research/quinn/cr_scratch/step12.6.5_probe/step_parity_invariants.py
    STEP_INV_CONTROL=1 freecadcmd ...   controls on te_planet_in: identical copy, copy shifted 0.1 in x, copy with one tooth tip cut
                                        -> results/probes/topend_step_inv_controls.json
Sentinel STEP_INV_OK (STEP_INV_CONTROL_OK in control mode)."""
import json
import os
import pathlib
import time
import traceback

import FreeCAD as App
import Import
import Part

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
STEP_DIR = ROOT / "output" / "topend"
DURABLE = ROOT / "results" / "probes" / "topend_fcstd_parts"
CTRL_OUT = ROOT / "results" / "probes" / "topend_step_inv_controls.json"


def baked(sh):
    c = sh.copy()
    m = c.Placement.toMatrix()
    c.Placement = App.Placement()
    c.transformShape(m)
    return c.Solids[0] if len(c.Solids) == 1 else c


def props(sh):
    bb = sh.BoundBox
    c = sh.CenterOfMass
    return {"volume": sh.Volume, "area": sh.Area, "com_x": c.x, "com_y": c.y, "com_z": c.z,
            "xmin": bb.XMin, "ymin": bb.YMin, "zmin": bb.ZMin, "xmax": bb.XMax, "ymax": bb.YMax, "zmax": bb.ZMax,
            "n_faces": len(sh.Faces), "n_edges": len(sh.Edges)}


def record(fc, st):
    a, b = props(fc), props(st)
    return {"found": True, "method": "invariants", "invariants": {k: [a[k], b[k]] for k in a},
            "com": [b["com_x"], b["com_y"], b["com_z"]], "bbox_min": [b["xmin"], b["ymin"], b["zmin"]]}


def step_shapes(pid):
    d = App.newDocument("inv_step_" + pid)
    try:
        Import.insert(str(STEP_DIR / f"{pid}.step"), d.Name)
        return {o.Label: baked(o.Shape) for o in d.Objects if o.TypeId == "Part::Feature" and not o.Shape.isNull() and o.Shape.Volume > 0}
    finally:
        App.closeDocument(d.Name)


def fcstd_shapes(pid, ids):
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    try:
        by = {}
        for o in doc.Objects:
            by.setdefault(o.Label, o)
        return {i: baked(Part.getShape(by[i])) for i in ids if i in by}
    finally:
        App.closeDocument(doc.Name)


def run_part(pid):
    t = time.time()
    meta = json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))
    ids = [i["id"] for i in meta.get("instances", [])]
    st, fc = step_shapes(pid), fcstd_shapes(pid, ids)
    keep = DURABLE / f"{pid}.json"
    r = json.loads(keep.read_text(encoding="utf-8"))
    ins = r["parts"][pid]["instances"]
    for iid in ids:
        if iid not in ins:
            continue
        ins[iid]["step"] = record(fc[iid], st[iid]) if iid in st and iid in fc else {"found": False, "method": "invariants"}
    r["parts"][pid]["step_file"] = str(STEP_DIR / f"{pid}.step")
    r["parts"][pid]["step_exists"] = (STEP_DIR / f"{pid}.step").is_file()
    r["parts"][pid]["step_parity"] = "invariants (amendment 12.6.5 B5-3b)"
    keep.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(f"STEP_INV_PART {pid} {len(ids)} instances, {sum(1 for i in ids if i in st)} in STEP, {time.time() - t:.1f} s", flush=True)


def control():
    pid = "te_planet_in"
    ids = [i["id"] for i in json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8"))["instances"]]
    sh = fcstd_shapes(pid, ids[:1])[ids[0]]
    shifted = sh.copy()
    shifted.translate(App.Vector(0.1, 0, 0))
    c = sh.CenterOfMass
    far = max(sh.Vertexes, key=lambda v: (v.Point.x - c.x) ** 2 + (v.Point.y - c.y) ** 2).Point
    bb = sh.BoundBox
    cutter = Part.makeBox(3.0, 3.0, bb.ZLength + 2.0, App.Vector(far.x - 1.5, far.y - 1.5, bb.ZMin - 1.0))
    tooth = sh.cut(cutter)
    tooth = tooth.Solids[0] if len(tooth.Solids) == 1 else tooth
    out = {"part": pid, "instance": ids[0], "identical": record(sh, sh.copy()), "shift_0_1": record(sh, shifted),
           "tooth_removed": record(sh, tooth), "sentinel": "STEP_INV_CONTROL_OK"}
    CTRL_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("STEP_INV_CONTROL_OK", flush=True)


def main():
    if os.environ.get("STEP_INV_CONTROL"):
        control()
        return
    t0 = time.time()
    parts = [x for x in os.environ.get("STEP_INV_PARTS", "").split(",") if x]
    for pid in parts:
        run_part(pid)
    print(f"STEP_INV_OK {len(parts)} parts {time.time() - t0:.1f} s", flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("STEP_INV_FAIL", flush=True)
