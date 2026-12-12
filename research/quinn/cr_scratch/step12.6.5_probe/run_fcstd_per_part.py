"""Amendment 12.6.5 B: run Sean's tests/probes/probe_step8_fcstd.py once per part, each in its own freecadcmd process, and merge the
per-part results into one JSON. One process per part caps the working set at one part (the single run reached 42 GB at part 30 of 35).
The probe is not edited: each job points STEP8_FCSTD_CACHE at a one-part temp dir holding that part's <pid>.json and a hard link
(or copy) of <pid>.FCStd, so the FCStd mtime the probe records is the source file's mtime.

Run from the repo root (plain python, it launches freecadcmd itself):
    python research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py [--parts a,b] [--out PATH] [--skip-done] [--no-step a,b]
Each part's probe output is copied to results/probes/topend_fcstd_parts/<pid>.json the moment its job ends (durable across a crash).
--skip-done reuses a durable part file newer than that part's FCStd and runs only the rest. --no-step runs the listed parts with an
empty STEP dir (FCStd fields only; the record carries "step_skipped": true). The merged json is written on every run; the sentinel only
when every part is ok, else "failed": [pids] and no sentinel. Amendment 12.6.5 B r2 (orchestrator ruling 2026-12-10).
Env: STEP8_FCSTD_CACHE (default parts_cache/topend), STEP8_FCSTD_STEP (default output/topend), RUNNER_GUARD_S (per-part timeout,
default 3600). Output default results/probes/topend_fcstd.json. Sentinel STEP8_FCSTD_PROBE_OK, written only when every part's job
printed its sentinel; run_started_epoch is the start of the first job. Control (stage B5): --parts te_rod,te_cross_pin equals one
probe run on a two-part cache, key for key (mtime and run_started_epoch aside)."""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path.cwd()
PROBE = ROOT / "tests" / "probes" / "probe_step8_fcstd.py"
SENTINEL = "STEP8_FCSTD_PROBE_OK"


def freecadcmd():
    sys.path.insert(0, str(ROOT / "build_parts"))
    import common
    return str(common.freecadcmd_path())


def stage_part(cache, pid, tmp):
    d = tmp / pid
    d.mkdir()
    shutil.copy2(cache / f"{pid}.json", d / f"{pid}.json")
    fc = cache / f"{pid}.FCStd"
    if fc.is_file():
        try:
            os.link(fc, d / fc.name)
        except OSError:
            shutil.copy2(fc, d / fc.name)
    return d


def run_part(exe, cache_dir, step_dir, out, guard):
    env = dict(os.environ, STEP8_FCSTD_CACHE=str(cache_dir), STEP8_FCSTD_STEP=str(step_dir), STEP8_FCSTD_OUT=str(out))
    t = time.time()
    try:
        r = subprocess.run([exe, str(PROBE)], cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=guard)
        log = r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        log = f"TIMEOUT {guard} s\n{e.stdout or ''}"
    ok = out.is_file() and SENTINEL in log and json.loads(out.read_text(encoding="utf-8")).get("sentinel") == SENTINEL
    return ok, time.time() - t, log


DURABLE = ROOT / "results" / "probes" / "topend_fcstd_parts"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", default="")
    ap.add_argument("--out", default=str(ROOT / "results" / "probes" / "topend_fcstd.json"))
    ap.add_argument("--skip-done", action="store_true")
    ap.add_argument("--no-step", default="")
    ap.add_argument("--durable", default=str(DURABLE))
    a = ap.parse_args()
    durable = pathlib.Path(a.durable)
    durable.mkdir(parents=True, exist_ok=True)
    no_step = {x for x in a.no_step.split(",") if x}
    cache = pathlib.Path(os.environ.get("STEP8_FCSTD_CACHE") or ROOT / "parts_cache" / "topend").resolve()
    step_dir = pathlib.Path(os.environ.get("STEP8_FCSTD_STEP") or ROOT / "output" / "topend").resolve()
    guard = float(os.environ.get("RUNNER_GUARD_S", "3600"))
    # part records only (*.build_log.json share the folder; same filter as te_assemble.records and tests/test_topend.py records())
    pids = [x for x in a.parts.split(",") if x] or sorted(p.stem for p in cache.glob("*.json") if "." not in p.stem)
    exe = freecadcmd()
    merged, failed, t0, version = {}, [], None, None
    with tempfile.TemporaryDirectory(prefix="fcstd_pp_") as td:
        tmp = pathlib.Path(td)
        empty = tmp / "_no_step"
        empty.mkdir()
        for pid in pids:
            keep = durable / f"{pid}.json"
            fc = cache / f"{pid}.FCStd"
            if a.skip_done and keep.is_file() and (not fc.is_file() or keep.stat().st_mtime > fc.stat().st_mtime):
                r = json.loads(keep.read_text(encoding="utf-8"))
                if r.get("sentinel") == SENTINEL and pid in r.get("parts", {}):
                    print(f"RUNNER_PART {pid} done (reused {keep.name})", flush=True)
                    t0 = r["run_started_epoch"] if t0 is None else min(t0, r["run_started_epoch"])
                    version = r.get("freecad_version")
                    ent = r["parts"][pid]
                    ent["fcstd"] = str(fc)
                    merged[pid] = ent
                    continue
            d = stage_part(cache, pid, tmp)
            out = tmp / f"{pid}.out.json"
            ok, dt, log = run_part(exe, d, empty if pid in no_step else step_dir, out, guard)
            print(f"RUNNER_PART {pid} {'ok' if ok else 'FAIL'} {dt:.1f} s{' (no STEP)' if pid in no_step else ''}", flush=True)
            if not ok:
                failed.append(pid)
                print(log[-1500:], flush=True)
                continue
            r = json.loads(out.read_text(encoding="utf-8"))
            if pid in no_step:
                r["parts"][pid]["step_skipped"] = True
            keep.write_text(json.dumps(r, indent=1), encoding="utf-8")
            t0 = r["run_started_epoch"] if t0 is None else min(t0, r["run_started_epoch"])
            version = r.get("freecad_version")
            ent = r["parts"][pid]
            ent["fcstd"] = str(cache / f"{pid}.FCStd")   # the source path, not the temp link
            merged[pid] = ent
    data = {"sentinel": None if failed else SENTINEL, "failed": failed, "run_started_epoch": t0, "freecad_version": version, "cache": str(cache), "parts": merged,
            "runner": "research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py (amendment 12.6.5 B)"}
    outp = pathlib.Path(a.out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(json.dumps(data, indent=1), encoding="utf-8")
    n = sum(1 for p in merged.values() if p["exists"])
    if failed:
        print(f"RUNNER_FAIL {len(failed)} part(s): {', '.join(failed)}; merged json written without sentinel ({len(merged)} parts)", flush=True)
        sys.exit(1)
    print(f"{SENTINEL} {len(merged)} parts, {n} FCStd found (per-part runner)", flush=True)


if __name__ == "__main__":
    main()
