"""Step 8.75 solid-overlap probe (Design Note 63 (r)). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_overlap.py
Read-only on output/step8/*.step and Quinn's jig3d_start.step. Writes results/probes/step8_overlap.json (sentinel OVERLAP_OK).

For every built instance and every Quinn solid whose bounding boxes meet at some pose (load, start, capture_end, park, top_stop), the common volume
(Shape.common) is measured with the Quinn solid shifted by its own pose offset relative to the built instance. A touching face reads 0; a solid overlap reads
its volume. distToShape reads 0 for both, so min_dist in step8_parts.json cannot tell a contact from an overlap; this probe can.
Quinn ids that a built part replaces (the parts probe SHADOW set) are skipped as the parts probe skips them. A Quinn solid whose shape changes with the pose
(not a rigid mover) is measured at the pose where it keeps its start shape and listed in `notes` for the rest.
Env STEP8_OVERLAP_OUT names another output file; STEP8_OVERLAP_STEPDIR another STEP folder (known-bad controls)."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import Import  # noqa: E402
import step8lib as L  # noqa: E402
sys.path.insert(0, str(ROOT / "tests" / "probes"))
from overlap_rules import NAMED, quinn_shift  # noqa: E402
import leg_copy as LEG  # noqa: E402  (DN 63 (z): legs a and c read leg b's Quinn solids rotated)

POSES = ("load", "start", "capture_end", "park", "top_stop")
OUT = pathlib.Path(os.environ["STEP8_OVERLAP_OUT"]) if os.environ.get("STEP8_OVERLAP_OUT") else ROOT / "results" / "probes" / "step8_overlap.json"
STEP_DIR = pathlib.Path(os.environ["STEP8_OVERLAP_STEPDIR"]) if os.environ.get("STEP8_OVERLAP_STEPDIR") else L.STEP_DIR
QSTEP = ROOT / "research" / "quinn" / "sketch3d" / "out" / "jig3d_start.step"
SHADOW = {"loadcell_box", "holder", "wingnut", "washer", "stabilizer_ring"} | {f"{b}_{x}" for b in ("top_bracket", "bottom_bracket", "roller_carrier") for x in "abc"}
RECORD_MIN = 0.01        # mm3; a common volume under this is a contact and is not written


def box_gap(a, b):
    d = [max(0.0, max(a[k], b[k]) - min(a[k + 3], b[k + 3])) for k in range(3)]
    return math.sqrt(sum(v * v for v in d))


def bb(sh):
    b = sh.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


def shifted(b, dz):
    return [b[0], b[1], b[2] + dz, b[3], b[4], b[5] + dz]


def main():
    t0 = time.time()
    p = L.params()
    quinn = {ps: LEG.apply_json(L.quinn(ps)) for ps in POSES}      # DN 63 (z) named exception
    dz_ring = {ps: quinn[ps]["ring"]["bbox"][2] - quinn["start"]["ring"]["bbox"][2] for ps in POSES}
    pdz = L.park_dz(p)
    built_dz = {ps: dz_ring[ps] + (pdz if ps in ("park", "top_stop") else 0.0) for ps in POSES}
    shapes, moves = {}, {}
    for fp in sorted(STEP_DIR.glob("*.step")):
        pid = fp.stem
        if pid == "jig_assembly":      # the assembly STEP replaces part shapes by label (collet alternates on the park row); it is not a part
            continue
        mp = L.META_DIR / f"{pid}.json"
        mv = bool(json.loads(mp.read_text(encoding="utf-8")).get("moves")) if mp.exists() else False
        doc = App.newDocument("ov_" + pid)
        Import.insert(str(fp), doc.Name)
        for o in doc.Objects:
            if o.TypeId == "Part::Feature" and o.Shape.Solids:
                shapes[o.Label] = o.Shape.copy()
                moves[o.Label] = mv
    qdoc = App.newDocument("ov_quinn")
    Import.insert(str(QSTEP), qdoc.Name)
    qshape = {o.Label.split("|")[0]: o.Shape.copy() for o in qdoc.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids}
    LEG.apply_shapes(qshape, App)                                      # DN 63 (z) named exception
    cs = L.G(p, "loadcell.cell_shift")
    for oid in list(qshape):                  # Quinn draws the cell and its foot unshifted; the build has them loadcell.cell_shift outboard (DN 63 (j))
        v = quinn_shift(oid, cs)
        if v:
            qshape[oid].translate(App.Vector(v[0], v[1], 0.0))
    shadow = set(shapes) & set(quinn["start"])
    qdz, notes = {}, []
    for oid, qs0 in quinn["start"].items():
        row = {}
        for ps in POSES:
            qs = quinn[ps].get(oid)
            if qs is None:
                continue
            b0, b1 = qs0["bbox"], qs["bbox"]
            same = all(abs(b0[k] - b1[k]) < 1e-3 for k in (0, 1, 3, 4)) and abs((b1[5] - b1[2]) - (b0[5] - b0[2])) < 1e-3
            row[ps] = (b1[2] - b0[2]) if same else None
        qdz[oid] = row
        if any(v is None for v in row.values()):
            notes.append(f"{oid}: shape changes with the pose, measured only at poses where it keeps its start shape")
    qb = {oid: bb(qshape[oid]) for oid in qshape}
    out, pairs_measured = [], 0
    for iid, sh in shapes.items():
        b = bb(sh)
        for oid, qs in qshape.items():
            if oid in shadow or oid == iid or oid not in qdz:
                continue
            for ps in POSES:
                dq = qdz[oid].get(ps)
                if dq is None:
                    continue
                db = built_dz if moves[iid] else {k: 0.0 for k in POSES}
                rel = dq - db[ps]
                if box_gap(shifted(b, 0.0), shifted(qb[oid], rel)) > 1e-6:
                    continue
                o2 = qs.copy()
                if rel:
                    o2.translate(App.Vector(0, 0, rel))
                pairs_measured += 1
                try:
                    v = sh.common(o2).Volume
                except Exception as ex:      # a failed boolean is recorded, never read as zero
                    out.append({"built": iid, "quinn": oid, "pose": ps, "overlap_mm3": None, "error": str(ex)[:120]})
                    continue
                if v > RECORD_MIN:
                    out.append({"built": iid, "quinn": oid, "pose": ps, "overlap_mm3": round(v, 3)})
    named = []
    for iid, oid in NAMED:
        for ps in POSES:
            if iid not in shapes or oid not in qshape:
                named.append({"built": iid, "quinn": oid, "pose": ps, "overlap_mm3": None, "gap_mm": None, "quinn_volume_mm3": None})
                continue
            rel = qdz[oid][ps] - (built_dz[ps] if moves[iid] else 0.0)
            o2 = qshape[oid].copy()
            if rel:
                o2.translate(App.Vector(0, 0, rel))
            named.append({"built": iid, "quinn": oid, "pose": ps, "overlap_mm3": round(shapes[iid].common(o2).Volume, 3), "gap_mm": round(shapes[iid].distToShape(o2)[0], 4),
                          "quinn_volume_mm3": round(qshape[oid].Volume, 3)})
    data = {"sentinel": "OVERLAP_OK", "run_started_epoch": t0, "poses": list(POSES), "built_instances": len(shapes), "quinn_solids": len(qshape),
            "pairs_measured": pairs_measured, "record_min_mm3": RECORD_MIN, "shadowed": sorted(shadow), "overlaps": out, "named": named, "notes": notes}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("OVERLAP_OK %d overlaps in %d measured pairs %.1f s" % (len(out), pairs_measured, time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("OVERLAP_FAIL", flush=True)
