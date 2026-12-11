"""Amendment 12.6.5 B: run Sean's tests/probes/probe_step8_fcstd.py once per part, each in its own freecadcmd process, and merge the
per-part results into one JSON. One process per part caps the working set at one part (the single run reached 42 GB at part 30 of 35).
The probe is not edited: each job points STEP8_FCSTD_CACHE at a one-part temp dir holding that part's <pid>.json and a hard link
(or copy) of <pid>.FCStd, so the FCStd mtime the probe records is the source file's mtime.

Run from the repo root (plain python, it launches freecadcmd itself):
    python research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py [--parts te_rod,te_cross_pin] [--out PATH]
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", default="")
    ap.add_argument("--out", default=str(ROOT / "results" / "probes" / "topend_fcstd.json"))
    a = ap.parse_args()
    cache = pathlib.Path(os.environ.get("STEP8_FCSTD_CACHE") or ROOT / "parts_cache" / "topend").resolve()
    step_dir = pathlib.Path(os.environ.get("STEP8_FCSTD_STEP") or ROOT / "output" / "topend").resolve()
    guard = float(os.environ.get("RUNNER_GUARD_S", "3600"))
    pids = [x for x in a.parts.split(",") if x] or sorted(p.stem for p in cache.glob("*.json"))
    exe = freecadcmd()
    merged, failed, t0, version = {}, [], None, None
    with tempfile.TemporaryDirectory(prefix="fcstd_pp_") as td:
        tmp = pathlib.Path(td)
        for pid in pids:
            d = stage_part(cache, pid, tmp)
            out = tmp / f"{pid}.out.json"
            ok, dt, log = run_part(exe, d, step_dir, out, guard)
            print(f"RUNNER_PART {pid} {'ok' if ok else 'FAIL'} {dt:.1f} s", flush=True)
            if not ok:
                failed.append(pid)
                print(log[-1500:], flush=True)
                continue
            r = json.loads(out.read_text(encoding="utf-8"))
            t0 = r["run_started_epoch"] if t0 is None else t0
            version = r.get("freecad_version")
            ent = r["parts"][pid]
            ent["fcstd"] = str(cache / f"{pid}.FCStd")   # the source path, not the temp link
            merged[pid] = ent
    if failed:
        print(f"RUNNER_FAIL {len(failed)} part(s): {', '.join(failed)}", flush=True)
        sys.exit(1)
    data = {"sentinel": SENTINEL, "run_started_epoch": t0, "freecad_version": version, "cache": str(cache), "parts": merged,
            "runner": "research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py (amendment 12.6.5 B)"}
    outp = pathlib.Path(a.out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(json.dumps(data, indent=1), encoding="utf-8")
    n = sum(1 for p in merged.values() if p["exists"])
    print(f"{SENTINEL} {len(merged)} parts, {n} FCStd found (per-part runner)", flush=True)


if __name__ == "__main__":
    main()
