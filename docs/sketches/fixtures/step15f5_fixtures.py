"""Controls registered at the 1.5 (c) pass P5f4 (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes4.md):
Software Engineer P5f3 sign-off NEW 1 (class SW-2, a B matches its own reason and planted count only): the sibling
discrimination lint, SIBL-Z, SIBL-B1, SIBL-B2. Observed firings are read from the last full controls record
(find_output: wip/ first, then the committed copy)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_sketch as cs  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import find_output, load_yaml  # noqa: E402


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


def _man():
    return load_yaml(cs.MANIFEST)["controls"]


def _rows():
    return json.loads(find_output(cs.CONTROLS_RESULTS).read_text(encoding="utf-8"))["controls"]


def _entry(man, cid):
    return next(e for e in man if e["id"] == cid)


def _run(man):
    iss, n = cs.sibling_lint(man, _rows())
    return iss, n


def sibl_z():
    """SIBL-Z (NEW 1): sibling_lint on the live manifest against the record's observed firings: no B passes on a
    sibling's firing; every same_firing admission meets its premise."""
    iss, n = _run(_man())
    return _res("SIBL", bool(iss), sc._summ(iss) if iss else f"no sibling cross-match over {n} tested pair(s)", len(iss))


def sibl_b1():
    """SIBL-B1 (NEW 1, planted collision): K6-B2's reason cut back to its P5f3 text ["core_500"]: it matches K6-B2b's
    firing (core 100 low) at the planted count."""
    man = _man()
    e = _entry(man, "K6-B2")
    e["reason"], e["reason_values"] = ["core_500"], {}
    iss, _ = _run(man)
    return _res("SIBL", bool(iss), sc._summ(iss) if iss else "no sibling cross-match", len(iss))


def sibl_b2():
    """SIBL-B2 (NEW 1, admission premise): K6-B2 declares same_firing K6-B2b, whose firing (off 100.00) does not
    contain K6-B2's (off 60.00): stale admission."""
    man = _man()
    _entry(man, "K6-B2")["same_firing"] = ["K6-B2b"]
    iss, _ = _run(man)
    return _res("SIBL", bool(iss), sc._summ(iss) if iss else "no sibling issue", len(iss))
