"""Amendment 12.6.5 B control: run_fcstd_per_part.py on te_rod + te_cross_pin equals one probe_step8_fcstd.py run on a two-part cache,
key for key, with fcstd path, mtime, step_file, cache and run_started_epoch set aside. Prints WRAPPER_CONTROL_OK or WRAPPER_CONTROL_FAIL.
Run from the repo root with plain python (it launches freecadcmd)."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path.cwd()
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_fcstd_per_part as R  # noqa: E402

PARTS = ["te_rod", "te_cross_pin"]
SKIP = {"fcstd", "mtime", "step_file"}


def strip(x):
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if k not in SKIP}
    if isinstance(x, list):
        return [strip(v) for v in x]
    return x


def diff(a, b, path=""):
    if type(a) is not type(b):
        return [f"{path}: {a!r} vs {b!r}"]
    if isinstance(a, dict):
        out = [f"{path}.{k}: key only on one side" for k in set(a) ^ set(b)]
        for k in set(a) & set(b):
            out += diff(a[k], b[k], f"{path}.{k}")
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [f"{path}: len {len(a)} vs {len(b)}"]
        return [e for i, (x, y) in enumerate(zip(a, b)) for e in diff(x, y, f"{path}[{i}]")]
    return [] if a == b else [f"{path}: {a!r} vs {b!r}"]


def main():
    cache = (ROOT / "parts_cache" / "topend").resolve()
    step = pathlib.Path(os.environ.get("STEP8_FCSTD_STEP") or ROOT / "output" / "topend").resolve()
    with tempfile.TemporaryDirectory(prefix="wrapctl_") as td:
        tmp = pathlib.Path(td)
        two = tmp / "two"
        two.mkdir()
        for pid in PARTS:
            d = R.stage_part(cache, pid, tmp)
            for f in d.iterdir():
                os.replace(f, two / f.name)
        single = tmp / "single.json"
        ok, dt, log = R.run_part(R.freecadcmd(), two, step, single, 3600)
        print(f"single two-part run ok={ok} {dt:.1f} s", flush=True)
        if not ok:
            print(log[-1500:])
            print("WRAPPER_CONTROL_FAIL single run")
            return
        pp = tmp / "pp.json"
        env = dict(os.environ, STEP8_FCSTD_CACHE=str(cache), STEP8_FCSTD_STEP=str(step))
        r = subprocess.run([sys.executable, str(HERE / "run_fcstd_per_part.py"), "--parts", ",".join(PARTS), "--out", str(pp)],
                           cwd=str(ROOT), env=env, capture_output=True, text=True)
        print(r.stdout[-800:], flush=True)
        if not pp.is_file():
            print("WRAPPER_CONTROL_FAIL wrapper wrote nothing")
            return
        a = json.loads(single.read_text(encoding="utf-8"))
        b = json.loads(pp.read_text(encoding="utf-8"))
        errs = diff(strip(a["parts"]), strip(b["parts"]))
        errs += [] if a["sentinel"] == b["sentinel"] and a["freecad_version"] == b["freecad_version"] else ["sentinel/version"]
        for pid in PARTS:
            m = (cache / f"{pid}.FCStd").stat().st_mtime
            if b["parts"][pid].get("mtime") != m:
                errs.append(f"{pid}: wrapper mtime {b['parts'][pid].get('mtime')} vs source {m}")
        n = sum(len(p.get("instances", {})) for p in b["parts"].values())
        print(f"{len(b['parts'])} parts, {n} instances compared; {len(errs)} differences", flush=True)
        for e in errs[:20]:
            print("  " + e)
        print("WRAPPER_CONTROL_OK" if not errs else "WRAPPER_CONTROL_FAIL")


if __name__ == "__main__":
    main()
