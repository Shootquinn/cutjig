"""Step 12.6.5 stage B3, lane C2 queue: one freecadcmd job at a time, peak RSS (process tree) sampled every 1 s, sentinel gate after each job.
python research/quinn/cr_scratch/step12.6.5_c2_queue.py  (repo root)"""
import os, pathlib, subprocess, sys, time
import psutil
ROOT = pathlib.Path.cwd()
FC = r"C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe"
OUT = ROOT / "results" / "topend"
JOBS = [("pinion_drill", "build_parts/pd_te_pinion_drill.py", ["STEP8_PD_OK", "TE_C2_RECORD_OK", "additive production features"]),
        ("pinion_iris", "build_parts/pd_te_pinion_iris.py", ["STEP8_PD_OK", "TE_C2_RECORD_OK", "additive production features"]),
        ("drill_flange", "build_parts/pd_te_drill_flange.py", ["STEP8_PD_OK", "TE_C2_RECORD_OK", "additive production features"]),
        ("iris_bevel", "build_parts/pd_te_iris_bevel.py", ["nothing to build"]),
        ("check", "research/quinn/cr_scratch/step12.6.4_c2_check.py", ["C2_CHECK_OK", "production 12.6.5 ok True"])]
env = dict(os.environ)
env.pop("STEP8_PD_REBUILD", None)
summary = OUT / "c2_queue_12.6.5.log"
with summary.open("w", encoding="utf-8") as S:
    for name, script, want in JOBS:
        log = OUT / f"c2_b3_{name}.log"
        t0 = time.time()
        with log.open("w", encoding="utf-8") as L:
            pr = subprocess.Popen([FC, script], cwd=ROOT, stdout=L, stderr=subprocess.STDOUT, env=env)
            ps, peak = psutil.Process(pr.pid), 0
            while pr.poll() is None:
                try:
                    rss = sum(p.memory_info().rss for p in [ps] + ps.children(recursive=True))
                    peak = max(peak, rss)
                except psutil.Error:
                    pass
                time.sleep(1.0)
        txt = log.read_text(encoding="utf-8", errors="replace")
        miss = [w for w in want if w not in txt]
        bad = "STEP8_PD_FAIL" in txt or "Traceback" in txt
        line = f"{name}: {time.time() - t0:.1f} s, peak {peak / 2**30:.2f} GB, rc {pr.returncode}, missing {miss}, fail {bad}"
        print(line, flush=True); S.write(line + "\n"); S.flush()
        if miss or bad:
            S.write("C2_QUEUE_STOP\n"); print("C2_QUEUE_STOP", flush=True); sys.exit(1)
    S.write("C2_QUEUE_OK\n"); print("C2_QUEUE_OK", flush=True)
