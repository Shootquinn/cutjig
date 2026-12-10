"""Step 8.75 P-1c probe for tests/test_step8_assembly_fcstd.py. Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_assembly.py
Read-only: opens jig_assembly.FCStd, sets the pose cell (Poses.B1) in memory for each of the five poses, recomputes, reads every App::Link placement and world bbox;
never saves. Also reads the STEP file facts (exists, mtime, size, volume when STEP8_ASM_STEP_VOL != 0).
Env: STEP8_ASM_OUT (folder with jig_assembly.FCStd and .step, default output/step8), STEP8_ASSEMBLY_PROBE (output json, default results/probes/step8_assembly.json),
STEP8_ASM_STEP_VOL=0 skips the STEP volume import. Sentinel STEP8_ASSEMBLY_PROBE_OK."""
import json
import os
import pathlib
import time
import traceback

import FreeCAD as App  # noqa: E402
import Part  # noqa: E402

ROOT = pathlib.Path(os.getcwd())
OUT_DIR = pathlib.Path(os.environ.get("STEP8_ASM_OUT") or ROOT / "output" / "step8")
OUT = pathlib.Path(os.environ.get("STEP8_ASSEMBLY_PROBE") or ROOT / "results" / "probes" / "step8_assembly.json")
FCSTD, STEP = OUT_DIR / "jig_assembly.FCStd", OUT_DIR / "jig_assembly.step"
POSES = ("load", "start", "capture_end", "park", "top_stop")


def rows(pl):
    a = pl.Matrix.A
    return [[a[4 * i + j] for j in range(4)] for i in range(4)]


def main():
    t0 = time.time()
    data = {"sentinel": "STEP8_ASSEMBLY_PROBE_OK", "run_started_epoch": t0, "freecad_version": ".".join(App.Version()[:3]),
            "assembly": {"path": str(FCSTD), "exists": FCSTD.is_file()}, "step": {"path": str(STEP), "exists": STEP.is_file()}, "links": {}, "poses": {}}
    if STEP.is_file():
        data["step"].update(mtime=STEP.stat().st_mtime, bytes=STEP.stat().st_size)
    if FCSTD.is_file():
        data["assembly"]["mtime"] = FCSTD.stat().st_mtime
        doc = App.openDocument(str(FCSTD))
        data["assembly"]["comment"] = doc.Comment
        sh = doc.getObject("Poses")
        links = [o for o in doc.Objects if o.TypeId == "App::Link"]
        data["assembly"]["has_pose_sheet"] = sh is not None
        for o in links:
            lo = o.LinkedObject
            data["links"][o.Name] = {"type": o.TypeId, "linked_type": lo.TypeId if lo is not None else None, "linked_label": lo.Label if lo is not None else None,
                                     "linked_doc": lo.Document.FileName if lo is not None else None, "link_transform": bool(o.LinkTransform),
                                     "expression": [list(e) for e in o.ExpressionEngine], "placement": {}, "bbox": {}}
        if sh is not None:
            for i, n in enumerate(POSES):
                data["poses"][n] = {"index": i, "dz_cell": float(sh.get("B%d" % (4 + i))), "name_cell": sh.get("A%d" % (4 + i))}
            for i, n in enumerate(POSES):
                sh.set("B1", str(i))
                doc.recompute()
                data["poses"][n]["dz_moving_selected"] = float(sh.get("B2"))
                for o in links:
                    r = data["links"][o.Name]
                    r["placement"][n] = rows(o.Placement)
                    sh_o = Part.getShape(o)
                    bb = sh_o.optimalBoundingBox(False, False)      # tight box: the plain BoundBox of a BSpline (thread) face includes its control points (wingnut +4.2 mm)
                    r["bbox"][n] = [bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax]
                    if n == "start":
                        ob = sh_o.optimalBoundingBox(False, False)
                        r["bbox_opt_start"] = [ob.XMin, ob.YMin, ob.ZMin, ob.XMax, ob.YMax, ob.ZMax]
                        r["volume"] = sh_o.Volume
            sh.set("B1", "1")
        data["assembly"]["link_volume_sum_start"] = sum(r.get("volume", 0.0) for r in data["links"].values())
        App.closeDocument(doc.Name)
        if STEP.is_file() and os.environ.get("STEP8_ASM_STEP_VOL") != "0":
            import Import
            d2 = App.newDocument("stepvol")
            Import.insert(str(STEP), d2.Name)
            data["step"]["volume"] = sum(o.Shape.Volume for o in d2.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids)
            data["step"]["solids"] = sum(len(o.Shape.Solids) for o in d2.Objects if o.TypeId == "Part::Feature")
            App.closeDocument(d2.Name)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("STEP8_ASSEMBLY_PROBE_OK assembly %s, %d links, %d poses %.1f s" % ("found" if data["assembly"]["exists"] else "MISSING", len(data["links"]), len(data["poses"]), time.time() - t0), flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("STEP8_ASSEMBLY_PROBE_FAIL", flush=True)
