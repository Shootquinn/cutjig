"""Step 12.2 / 12.3 3D sketch assembly build (Detail 12.2 build rules 1 to 8; interfaces: step12.2_test_plan.md, step12.3_test_plan.md).

Usage (system Python): python build_sketch3d.py [--control NAME] [--poses p1,p2] [--stages solids,clash,export] [--mesh DIR]
Stages: s3d_plan.py (T3D-0 gate first; stops on any difference), s3d_fc.py under freecadcmd (solids, clash, export,
re-import), then step7 cross rows and manifest. Controls: keys_read, drop_row, shift_band (capture_end), move_part,
push_c (capture_end; targets read from the baseline out/clash_capture_end.json). Output: out/ or out/controls/<name>/.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s3d_plan as SP  # noqa: E402

FREECAD = Path(r"C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe")
OUT = HERE / "out"
CONTROL_POSE = "capture_end"
TOL_BASE = 0.05


def log(fh, msg):
    line = time.strftime("%Y-%m-%d %H:%M:%S ") + msg
    print(line, flush=True)
    fh.write(line + "\n")
    fh.flush()


def dump(d, name, obj):
    (d / name).write_text(json.dumps(obj, indent=1), encoding="utf-8")


def control_target(name):
    """Control targets. move_part: an F pair at capture_end with verdict ok and a closest-point gap; part a translated
    along b - a by (dist + 2) mm. push_c: a C pair ok at baseline with a over b in z (a z_min = b z_max); a pushed 0.5 down."""
    if name == "keys_read":
        rec = json.loads(SP.records()["s1"].read_text(encoding="utf-8"))["keys_read"]
        k = next(k for k, v in rec.items() if isinstance(v["value"], (int, float)) and not isinstance(v["value"], bool))
        return {"key": k}
    if name == "drop_row":
        return {"id": "collar"}
    if name == "shift_band":
        return {"id": "collar", "pose": CONTROL_POSE, "dz": 1.0}
    cl = json.loads((OUT / f"clash_{CONTROL_POSE}.json").read_text(encoding="utf-8"))
    so = {s["id"]: s for s in json.loads((OUT / f"solids_{CONTROL_POSE}.json").read_text(encoding="utf-8"))["solids"]}
    real = lambda i: so[i]["form"] not in ("assumed_envelope", "rotated_copy", "base_part")  # noqa: E731
    if name == "move_part":
        cand = [r for r in cl["rows"] if r["class"] == "F" and r["verdict"] == "ok" and not r["boolean_error"]
                and 1.0 < r["dist"] < 8.0 and all(real(i) for i in r["pair"])]

        def axis_gap(r):   # largest axis-aligned bbox separation of the pair
            ba, bb = so[r["pair"][0]]["bbox"], so[r["pair"][1]]["bbox"]
            return max(max(bb[k] - ba[k + 3], ba[k] - bb[k + 3]) for k in range(3))
        # 12.4: keep pairs whose gap is axis-aligned (bbox separation = distance), so the axis move closes it; a gap
        # across a rotated column (frame_upper_a / loadcell_a, 2.0 apart, bboxes overlapping) is not closed by +2 on an axis
        cand = [r for r in cand if abs(axis_gap(r) - r["dist"]) < 0.01]
        r = sorted(cand, key=lambda r: (r["dist"], r["pair"]))[0]
        a, b = r["pair"]
        ba, bb = so[a]["bbox"], so[b]["bbox"]
        ca = [(ba[k] + ba[k + 3]) / 2 for k in range(3)]
        cb = [(bb[k] + bb[k + 3]) / 2 for k in range(3)]
        # move along the axis of largest bbox separation, toward b, by the gap plus 2 mm
        k = max(range(3), key=lambda k: max(bb[k] - ba[k + 3], ba[k] - bb[k + 3]))
        sgn = 1.0 if cb[k] > ca[k] else -1.0
        t = [0.0, 0.0, 0.0]
        t[k] = sgn * (max(bb[k] - ba[k + 3], ba[k] - bb[k + 3], 0.0) + 2.0)
        return {"pair": [a, b], "pose": CONTROL_POSE, "translate": t, "baseline_dist": r["dist"]}
    if name == "push_c":
        for r in sorted(cl["rows"], key=lambda r: r["pair"]):
            if r["class"] != "C" or r["verdict"] != "ok" or r["boolean_error"] or not all(real(i) for i in r["pair"]):
                continue
            for a, b in (r["pair"], r["pair"][::-1]):
                if abs(so[a]["bbox"][2] - so[b]["bbox"][5]) < 1e-6:
                    return {"pair": [a, b], "pose": CONTROL_POSE, "translate": [0.0, 0.0, -0.5]}
        raise RuntimeError("no stacked C pair at capture_end")
    raise ValueError(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--control")
    ap.add_argument("--poses")
    ap.add_argument("--stages")
    ap.add_argument("--mesh")
    a = ap.parse_args()
    t0 = time.time()
    d = OUT / "controls" / a.control if a.control else OUT
    d.mkdir(parents=True, exist_ok=True)
    fh = open(d / "build.log", "a", encoding="utf-8")
    log(fh, f"BUILD START control={a.control} poses={a.poses} stages={a.stages}")
    target = control_target(a.control) if a.control else None
    if a.control:
        dump(d, "control.json", {"control": a.control, "target": target})
    P, raw = SP.load_inputs()
    gate = SP.input_gate(P, target["key"] if a.control == "keys_read" else None)
    dump(d, "input_gate.json", gate)
    if not gate["ok"]:
        bad = [f"{r['sketch']} {r['key']}: recorded {r['recorded']} evaluated {r['evaluated']}" for r in gate["rows"] if not r["ok"]]
        log(fh, "T3D-0 INPUT GATE FAILED, build stopped: " + "; ".join(bad))
        for f in d.glob("solids_*.json"):
            f.unlink()
        return 2
    log(fh, f"T3D-0 gate ok ({len(gate['rows'])} keys)")
    plan = SP.build_plan(a.control, target)
    plan_path = d / "plan.json" if not a.control else Path(os.environ.get("TEMP", str(d))) / f"s3d_plan_{a.control}.json"
    plan_path.write_text(json.dumps(plan), encoding="utf-8")   # controls: plan kept outside out/ (not read by the tests)
    dump(d, "not_modelled.json", {"rows": plan["not_modelled"]})
    log(fh, f"plan: {plan['unique_id_count']} ids, {len(plan['not_modelled'])} not modelled, "
            f"{len(plan['poses']['load']['solids'])} solids at load, {len(plan['cross'])} cross rows ({time.time() - t0:.1f}s)")
    poses = a.poses or ",".join(SP.POSES)
    stages = a.stages or "solids,clash,export"
    if a.control in ("drop_row", "shift_band"):   # T3D-1 and T3D-2 (moving-row shift from load) read every pose
        stages = "solids"
    if a.control in ("move_part", "push_c"):
        poses, stages = CONTROL_POSE, "solids,clash"
    fclog = d / "fc_stage.log"
    done = d / "fc_stage_done.json"
    if done.exists():
        done.unlink()
    env = dict(os.environ, S3D_PLAN=str(plan_path), S3D_OUT=str(d), S3D_POSES=poses, S3D_STAGES=stages, S3D_LOG=str(fclog))
    if a.mesh:
        Path(a.mesh).mkdir(parents=True, exist_ok=True)
        env["S3D_MESH"] = a.mesh
    t1 = time.time()
    pr = subprocess.run([str(FREECAD), str(HERE / "s3d_fc.py")], env=env, capture_output=True, text=True)
    log(fh, f"freecadcmd exit {pr.returncode} in {time.time() - t1:.1f}s")
    tail = fclog.read_text(encoding="utf-8").splitlines()[-3:] if fclog.exists() else []
    if not done.exists() or "FC STAGE COMPLETE" not in "\n".join(tail):
        log(fh, "FC STAGE DID NOT COMPLETE: " + " | ".join(tail) + " | stderr: " + pr.stderr[-2000:])
        return 3
    fcv = json.loads(done.read_text(encoding="utf-8"))["freecad_version"]
    # step7 cross rows: Step 7 model against its S1 r16 row, > 0.05 per field
    cross = list(plan["cross"])
    base_parts = {}
    for pose in poses.split(","):
        sj = json.loads((d / f"solids_{pose}.json").read_text(encoding="utf-8"))
        base_parts.update(sj["base_parts"])
        so = {s["id"]: s for s in sj["solids"]}
        for sd in plan["poses"][pose]["solids"]:
            if sd["form"] != "base_part" or sd["id"] not in so:
                continue
            ex, ey, ez = sd["base"]["s1_box"]
            b = so[sd["id"]]["bbox"]
            for name, got, want in (("step7_x_min", b[0], ex[0]), ("step7_x_max", b[3], ex[1]), ("step7_y_min", b[1], ey[0]),
                                    ("step7_y_max", b[4], ey[1]), ("step7_z_min", b[2], ez[0]), ("step7_z_max", b[5], ez[1])):
                if abs(got - want) > TOL_BASE:
                    cross.append({"id": sd["id"], "specs": ["s1", "step7"], "pose": pose, "field": name, "delta": got - want,
                                  "s1": want, "step7": got})
    dump(d, "cross_sketch.json", {"rows": cross})
    manifest = {"head_sha": plan["head_sha"], "inputs": plan["inputs"], "unique_id_count": plan["unique_id_count"],
                "poses": list(SP.POSES), "built_poses": poses.split(","), "stages": stages, "freecad_version": fcv,
                "base_parts": {k: {"file": v["file"], "transform": v["transform"], "object": v["object"]} for k, v in base_parts.items()},
                "control": a.control, "run_seconds": round(time.time() - t0, 1), "sentinel": SP.SENTINEL}
    for k in ("overlay_12_3", "design_12_3", "overlay_12_4", "design_12_4"):   # 12.3 (c), 12.4: the layers and design files the build read
        if plan.get(k):
            manifest[k] = plan[k]
    dump(d, "manifest.json", manifest)
    log(fh, SP.SENTINEL + f" ({time.time() - t0:.1f}s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
