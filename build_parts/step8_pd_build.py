"""Step 8.75 run-all for the PartDesign conversion. Plain python (venv python), not freecadcmd: starts one freecadcmd process per part
(build_parts/pd_<part>.py) in parallel, waits, and judges each by its log sentinel STEP8_PD_OK plus a FCStd newer than the launch (A.15), never the exit code.
    python build_parts/step8_pd_build.py
Env: STEP8_PD_PARTS="washer,holder" limits the set (default: every pd_<part>.py in build_parts); STEP8_PD_LOG_DIR (default: system temp);
STEP8_PD_JOBS (parallel processes, default 6); STEP8_PD_DIR (output folder, step8pd.py); STEP8_PD_REBUILD=1 authorizes overwriting a diverged FCStd.
Prints STEP8_PD_BUILD_OK when every selected part has its sentinel and a fresh FCStd."""
import concurrent.futures as cf
import os
import pathlib
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

ROOT = common.ROOT
OUT = pathlib.Path(os.environ["STEP8_PD_DIR"]) if os.environ.get("STEP8_PD_DIR") else ROOT / "parts_cache" / "step8"


def parts():
    want = os.environ.get("STEP8_PD_PARTS")
    return [x.strip() for x in want.split(",") if x.strip()] if want else sorted(p.stem[3:] for p in HERE.glob("pd_*.py"))


def run_one(part, exe, logdir, t_launch):
    log = logdir / f"pd_{part}.log"
    t0 = time.time()
    with open(log, "w", encoding="utf-8", errors="replace") as f:
        subprocess.run([exe, str(HERE / f"pd_{part}.py")], cwd=str(ROOT), stdout=f, stderr=subprocess.STDOUT, timeout=1800)
    text = log.read_text(encoding="utf-8", errors="replace")
    fc = OUT / f"{part}.FCStd"
    fresh = fc.is_file() and fc.stat().st_mtime >= t_launch
    ok = ("STEP8_PD_OK " + part) in text and fresh
    kb = fc.stat().st_size / 1024 if fc.is_file() else 0.0
    return part, ok, time.time() - t0, kb, log, "STEP8_PD_DIVERGED" in text


def main():
    exe = str(common.freecadcmd_path())
    sel = parts()
    logdir = pathlib.Path(os.environ.get("STEP8_PD_LOG_DIR") or tempfile.gettempdir())
    logdir.mkdir(parents=True, exist_ok=True)
    t_launch = time.time()
    print(f"START step8_pd_build {len(sel)} parts, freecadcmd {exe}, logs {logdir}", flush=True)
    jobs = int(os.environ.get("STEP8_PD_JOBS") or 6)
    res = []
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = [ex.submit(run_one, p, exe, logdir, t_launch) for p in sel]
        for f in cf.as_completed(futs):
            r = f.result()
            res.append(r)
            print(f"{'OK  ' if r[1] else 'FAIL'} {r[0]:<14} {r[2]:6.1f} s {r[3]:8.1f} KB{'  DIVERGED (preflight stop)' if r[5] else ''}  {r[4]}", flush=True)
    bad = [r[0] for r in res if not r[1]]
    total = sum(r[3] for r in res)
    print(f"total {total:.1f} KB in {time.time() - t_launch:.1f} s wall", flush=True)
    print("STEP8_PD_BUILD_OK" if not bad else "STEP8_PD_BUILD_FAIL " + ",".join(bad), flush=True)


main()
