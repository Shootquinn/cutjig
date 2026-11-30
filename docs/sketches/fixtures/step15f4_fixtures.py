"""Controls registered at the 1.5 (c) closing pass P5f3 (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes3.md):
Software Engineer P5f2 sign-off FIX 5 (class repeat: the B reason lint, RSN-Z, RSN-B1, RSN-B2), Topologist TP-P5f2-1
(one stand-in centreline per Axes: K5SI-B3) and TP-P5f2-2 (the body_of entry is the body: BODYAX-B4)."""
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_sketch as cs  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import load_yaml  # noqa: E402


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


# ---------------------------------------------------------------- FIX 5: B reasons carry no live absolute value

def _man():
    return load_yaml(cs.MANIFEST)["controls"]


def _plant_absolute(man):
    """GROOVE-B3 given back the P5f2 reason substring with the live gap it measured (3.130 mm, no reason_values tag)."""
    e = next(e for e in man if e["id"] == "GROOVE-B3")
    e["reason"] = list(e["reason"]) + ["v_insert|race C: distance 3.130 mm"]
    return man


def rsn_z():
    """RSN-Z (FIX 5): reason_lint on the live manifest: every decimal number in a B reason is tagged plant, threshold or
    frozen; no issue."""
    iss = cs.reason_lint(_man())
    return _res("RSN", bool(iss), sc._summ(iss) if iss else "every B reason number tagged (plant, threshold, frozen)", len(iss))


def rsn_b1():
    """RSN-B1 (FIX 5): the live manifest with GROOVE-B3's absolute gap planted back in its reason: one issue."""
    iss = cs.reason_lint(_plant_absolute(_man()))
    return _res("RSN", bool(iss), sc._summ(iss) if iss else "no reason_lint issue", len(iss))


def rsn_b2():
    """RSN-B2 (FIX 5, the refusal): check_sketch.py --controls --manifest <tmp> on K1-Z plus the planted GROOVE-B3 entry:
    the manifest is refused (exit 2) before any control runs, and no results file is written."""
    man = {e["id"]: e for e in _man()}
    rows = _plant_absolute([dict(man["K1-Z"]), dict(man["GROOVE-B3"])])
    with tempfile.TemporaryDirectory() as t:
        mp = Path(t) / "manifest.yaml"
        mp.write_text(yaml.safe_dump({"controls": rows}, sort_keys=False), encoding="utf-8")
        pr = subprocess.run([sys.executable, str(SK / "check_sketch.py"), "--controls", "--manifest", str(mp), "--jobs", "1"],
                            capture_output=True, text=True, timeout=600, cwd=str(SK))
        written = (Path(t) / "controls_results.json").is_file()
    out = [ln for ln in pr.stdout.splitlines() if ln.strip()]
    fired = pr.returncode == 2 and not written
    head = next((ln for ln in out if "manifest refused" in ln), out[-1] if out else "")
    return _res("RSN", fired, f"exit {pr.returncode}; {head}; results written {written}", 1 if fired else 0)


# ---------------------------------------------------------------- TP-P5f2-1: one stand-in centreline per Axes

def k5si_b3():
    """K5SI-B3 (Topologist TP-P5f2-1): a second two-point Line2D under hanger_90_150 in section_full, 60 mm off in u: K5
    names the count on both lines of the strut."""
    import s6_fixtures as f6
    import step15f3_fixtures as f3
    from matplotlib.lines import Line2D

    def m(fig, ax, *a):
        A = ax["section_full"] if isinstance(ax, dict) else next(
            x for x in sc.real_figure(fig).axes if getattr(x, "sketch_axes", None) == "section_full")
        ln = sc.tagged(A)["hanger_90_150"][0]
        sc.draw("hanger_90_150", Line2D([v + 60 for v in ln.get_xdata()], list(ln.get_ydata())), A)
    iss = f3._k5_full(f6.s6_ctx(mutate=m))
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "no strut issue", len(iss))


# ---------------------------------------------------------------- TP-P5f2-2: the body_of entry is the body

def bodyax_b4():
    """BODYAX-B4 (Topologist TP-P5f2-2): the home switch c body_of entry moved 300 down the column (z each - 300): K9
    names the entry fields that differ from the row's place / z_rule."""
    import step15f3_fixtures as f3

    def sm(sp):
        e = f3._body_entry(sp)
        e["z"] = [f"{z} - 300" for z in e["z"]]
    iss = f3._pick(f3._issues("K9", f3._s3().s3_ctx(spec_mut=sm)), *f3.HS)
    return _res("BODYAX", bool(iss), sc._summ(iss) if iss else "no K9 issue on home_switch_c", len(iss))
