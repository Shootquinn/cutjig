"""Harness controls for 1.2 step 0 (gameplan Design Notes 25 H1, H5). Each builder returns a check result
{id, result, reason, n_issues}: result "pass" = clean, "fail" = fires (check_sketch.run_control takes it as is).

H1 controls run check_sketch.accept / stale_records / stale_diffs / write_record on temporary copies (a docs/ and a
wip/ directory under tempfile), never on the live records. The record template is fixtures/record_tree/s1_checks_r4.json
(1.5 step 0 R5: byte copy of docs/sketches/s1_checks_r4.json),
read only, with its accepted fields removed and its keys_read values set from the live params and overlay, so the
controls do not drift when the overlay changes. H5 controls read the live s1_spec.yaml through check_stack.
"""
import copy
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
SK = HERE.parent
if str(SK) not in sys.path:
    sys.path.insert(0, str(SK))
import check_sketch as cs  # noqa: E402
import check_stack  # noqa: E402
from sketch_loader import Params, load_spec  # noqa: E402

NOTE = "Design Notes 24"
# 1.5 step 0 R5 (ORCH-B class 2): the template records are byte copies of the accepted records in fixtures/record_tree/,
# never the live record set (the live-record guard fails a control that opens one without reads_live)
RECORD_TREE = HERE / "record_tree"
PNG = "s1_pose_load_r4.png"


def _partial_written(wip):
    """A partial results file in wip/: the per-run name (1.5 (c) P5f2, NEW 3) or the pre-P5f2 fixed name."""
    d = (wip / cs.CONTROLS_PARTIAL).parent
    stem = Path(cs.CONTROLS_PARTIAL).stem
    return d.is_dir() and any(d.glob(f"{stem}*.json"))


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


def _template(rev=4):
    rec = json.loads((RECORD_TREE / "s1_checks_r4.json").read_text(encoding="utf-8"))   # 1.5 step 0 R5: frozen byte copy
    for k in ("accepted_note", "accepted_at", "superseded_by"):
        rec.pop(k, None)
    rec["accepted"], rec["rev"] = False, rev
    P = Params()
    for k, v in rec["keys_read"].items():
        if P.has(k):
            v["value"] = P.get(k)
    # SW P0S FIX 2: --accept refuses a record without an RPT row; the template carries the row run_sketch writes
    rec["checks"] = [c for c in rec["checks"] if c.get("id") != "RPT"] + [
        {"id": "RPT", "result": "pass", "reason": "not declared, exempt (template)", "measured": 0, "threshold": 0, "n_issues": 0, "cause": None,
         "z_result": "template", "b_result": "template", "source": "template"}]
    return rec


def _write(d, rec):
    """The record, and (1.5 step 0 R4) a stand-in file for each name of the sketch's declared record set at its rev (the
    S1 mass report), so a template record is a complete revision for --accept."""
    p = Path(d) / cs.record_name(rec["sketch"], rec["rev"])
    p.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    for n in (cs.record_set(rec["sketch"]) if hasattr(cs, "record_set") else None) or []:
        (Path(d) / n.format(rev=rec["rev"])).write_text(json.dumps({"fixture": "record set stand-in"}), encoding="utf-8")
    return p


def _png(path, flip=False):
    import matplotlib.image as mpimg
    a = np.zeros((8, 8, 3))
    a[2:6, 2:6] = 1.0
    if flip:
        a[0, 0] = [1.0, 0.0, 0.0]
    mpimg.imsave(str(path), a)


def _dirs(tmp):
    docs, wip = Path(tmp) / "docs", Path(tmp) / "wip"
    docs.mkdir()
    wip.mkdir()
    return docs, wip


def _quiet(_m):
    pass


def h1_z_accept():
    """Z: accept a passing record from wip/ (record, summary, PNG byte-equal to the docs copy): exit 0, flag and note in
    the docs record, PNG kept; --stale reads 1 record, 0 differences."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        (wip / "s1_summary_r4.md").write_text("summary\n", encoding="utf-8")
        _png(wip / PNG)
        _png(docs / PNG)
        rc, msgs = cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        issues = [] if rc == 0 else [f"accept exit {rc}: {' / '.join(msgs)}"]
        rec = json.loads((docs / "s1_checks_r4.json").read_text(encoding="utf-8")) if (docs / "s1_checks_r4.json").is_file() else {}
        if not (rec.get("accepted") is True and rec.get("accepted_note") == NOTE and rec.get("accepted_at")):
            issues.append(f"docs record flag {rec.get('accepted')!r}, note {rec.get('accepted_note')!r}")
        recs = cs.stale_records(docs, wip)
        diffs = cs.stale_diffs(Params(), recs)
        if len(recs) != 1 or diffs:
            issues.append(f"--stale {len(recs)} record(s), {len(diffs)} difference(s)")
        return _res("H1", bool(issues), "; ".join(issues) or f"accepted; flag, note set; --stale {len(recs)} record, 0 differences; {len(msgs)} message(s)", len(issues))


def h1_z_rerun():
    """Z: a re-run of an accepted revision (check_sketch.write_record, the run path) writes an unflagged record to wip/;
    the docs record keeps its flag and --stale still reads it."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        cs.write_record(_template(), wip)
        issues = []
        d = json.loads((docs / "s1_checks_r4.json").read_text(encoding="utf-8")) if (docs / "s1_checks_r4.json").is_file() else {}
        w = json.loads((wip / "s1_checks_r4.json").read_text(encoding="utf-8"))
        if d.get("accepted") is not True:
            issues.append("docs record lost its flag after the re-run")
        if w.get("accepted"):
            issues.append("re-run record in wip/ carries a flag")
        recs = cs.stale_records(docs, wip)
        if [p.parent.name for p, _ in recs] != ["docs"]:
            issues.append(f"--stale reads {[str(p) for p, _ in recs]}")
        return _res("H1", bool(issues), "; ".join(issues) or "docs record keeps accepted after a re-run to wip/; --stale reads it", len(issues))


def h1_b_failing_check():
    """B: a record with one failing check (S1-4) is refused; nothing is written to docs/."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        rec = _template()
        next(c for c in rec["checks"] if c["id"] == "S1-4")["result"] = "fail"
        _write(wip, rec)
        rc, msgs = cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        written = sorted(p.name for p in docs.iterdir())
        fired = rc != 0 and not written
        return _res("H1", fired, " / ".join(msgs) + (f"; docs/ holds {written}" if written else ""), 1 if fired else 0)


def h1_b_empty_note():
    """B: an empty note is refused."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        rc, msgs = cs.accept("s1", 4, "  ", docs, wip, out=_quiet)
        written = sorted(p.name for p in docs.iterdir())
        fired = rc != 0 and not written
        return _res("H1", fired, " / ".join(msgs), 1 if fired else 0)


def h1_b_stale_key():
    """B: --stale fires on a key change against a flagged record (jackscrew.anchor_z 265 -> 266 in a temporary overlay)."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        P0 = Params()
        ov = yaml.safe_load(P0.overlay_path.read_text(encoding="utf-8"))
        ov["jackscrew"]["anchor_z"]["value"] = ov["jackscrew"]["anchor_z"]["value"] + 1
        tmp_ov = Path(t) / "overlay.yaml"
        tmp_ov.write_text(yaml.safe_dump(ov, sort_keys=False), encoding="utf-8")
        diffs = cs.stale_diffs(Params(overlay_path=tmp_ov), cs.stale_records(docs, wip))
        return _res("H1", bool(diffs), " || ".join(diffs) or "no difference", len(diffs))


def h1_b_superseded():
    """B: accepting r5 supersedes r4. r4 (accepted) records a stale jackscrew.anchor_z, r5 a stale ring.thickness.
    --stale must fire on r5 only: 1 difference naming s1_checks_r5.json. Reading the superseded r4 gives 2."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        r4 = _template(4)
        r4.update({"accepted": True, "accepted_note": NOTE, "accepted_at": "2026-11-25T00:00:00"})
        r4["keys_read"]["jackscrew.anchor_z"]["value"] = 999
        _write(docs, r4)
        r5 = _template(5)
        r5["keys_read"]["ring.thickness"]["value"] = 999
        _write(wip, r5)
        rc, msgs = cs.accept("s1", 5, "Design Notes 13 S1-r5 (control)", docs, wip, out=_quiet)
        r4d = json.loads((docs / "s1_checks_r4.json").read_text(encoding="utf-8"))
        diffs = cs.stale_diffs(Params(), cs.stale_records(docs, wip))
        extra = [] if (rc == 0 and r4d.get("superseded_by") == 5 and r4d.get("accepted") is True) else \
            [f"accept r5 exit {rc}, r4 superseded_by {r4d.get('superseded_by')!r}, r4 accepted {r4d.get('accepted')!r}"]
        return _res("H1", bool(diffs or extra), " || ".join(extra + diffs) or "no difference", len(diffs) + len(extra))


def h1_b_png_pixels():
    """B: a wip/ PNG of the same name as an accepted docs/ PNG, one pixel different, blocks the accept; the record is
    not flagged and docs/ is unchanged."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        _png(wip / PNG, flip=True)
        _png(docs / PNG)
        rc, msgs = cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        flagged = json.loads((wip / "s1_checks_r4.json").read_text(encoding="utf-8")).get("accepted")
        written = sorted(p.name for p in docs.iterdir())
        fired = rc != 0 and not flagged and written == [PNG]
        return _res("H1", fired, " / ".join(msgs) + (f"; flagged {flagged}, docs/ {written}" if not fired else ""), 1 if fired else 0)


def _harness_wip(wip, mismatch=0):
    """wip/ controls results (3 rows, `mismatch` of them match "no") and a baseline record, as --controls and --baseline
    leave them."""
    rows = [{"id": f"K0-B{i}", "match": "no" if i < mismatch else "yes"} for i in range(3)]
    ctrl = wip / cs.CONTROLS_RESULTS
    ctrl.parent.mkdir(parents=True, exist_ok=True)
    data = {"controls": rows}
    if hasattr(cs, "harness_sha256"):   # 1.5 step 0 R5: a results file of the live harness (fingerprint equal)
        data = {"harness_sha256": cs.harness_sha256(), "controls": rows}
    ctrl.write_text(json.dumps(data, indent=1), encoding="utf-8")
    (wip / cs.BASELINE).write_text(json.dumps({"s1": {"run2": "fixture"}}, indent=1), encoding="utf-8")
    return ctrl, wip / cs.BASELINE


def h1_z_harness_copy():
    """Z (SW 1.2 (c) FIX 4): H1-Z1 plus a matched wip/ controls results file and baseline record: accept exit 0 and both
    land in docs/ byte-equal."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        (wip / "s1_summary_r4.md").write_text("summary\n", encoding="utf-8")
        _png(wip / PNG)
        _png(docs / PNG)
        srcs = _harness_wip(wip)
        rc, msgs = cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        issues = [] if rc == 0 else [f"accept exit {rc}: {' / '.join(msgs)}"]
        for p in srcs:
            dst = docs / p.relative_to(wip)
            if not dst.is_file() or cs._sha(dst) != cs._sha(p):
                issues.append(f"{p.relative_to(wip).as_posix()} not byte-equal in docs/")
        return _res("H1", bool(issues), "; ".join(issues) or "accepted; controls results and baseline copied up byte-equal", len(issues))


def h1_b_controls_mismatch():
    """B (SW 1.2 (c) FIX 4): the same with one wip/ control row match "no": accept refused, record not flagged, docs/
    unchanged."""
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, _template())
        _png(wip / PNG)
        _png(docs / PNG)
        _harness_wip(wip, mismatch=1)
        rc, msgs = cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        flagged = json.loads((wip / "s1_checks_r4.json").read_text(encoding="utf-8")).get("accepted")
        written = sorted(p.name for p in docs.iterdir())
        fired = rc != 0 and not flagged and written == [PNG]
        return _res("H1", fired, " / ".join(msgs) + (f"; flagged {flagged}, docs/ {written}" if not fired else ""), 1 if fired else 0)


# ---------------------------------------------------------------- H5 (1 m start-above-core term, symbol c)

def _s1_stack(spec_mut=None):
    P = Params()
    spec = load_spec(SK / "s1_spec.yaml")
    if spec_mut:
        spec_mut(spec)
    return P, spec, check_stack.evaluate_spec(P, spec)


def h5_z_live():
    """Z: live S1. 1 m class reported as expressions in c (stop 392.50 + c, start 1042.50 + c, start_minus_core_top c);
    0.5 and 0.75 m starts 834.84, park 959.84 (1209.84 with 1 m), stroke 775 (1025), L_min 885 (1135) as numbers."""
    P, spec, stack = _s1_stack()
    rep = check_stack.reported(P, spec, stack)
    o = rep["q9_options"]["plus 1 m"]
    want = {"stop 1 m": (o["stops_z_A"].get("core.length_optional"), "392.50 + c for c >= 0"),
            "start 1 m": (o["starts_z_A"].get("core.length_optional"), "1042.50 + c for c >= 0"),
            "start_minus_core_top 1 m": (o["start_minus_core_top"].get("core.length_optional"), "c for c >= 0"),
            "start 0.75 m": (round(o["starts_z_A"]["core.length_install"], 2), 834.84),
            "park 1 m": (round(o["park_tip_z_A"], 2), 1209.84), "stroke 1 m": (round(o["lift_stroke"], 2), 1025.0),
            "L_min 1 m": (round(o["L"]["L_min"], 2), 1135.0),
            "park drawn": (round(stack["global_z_A"]["park_tip"], 2), 959.84),
            "stroke drawn": (round(stack["global_z_A"]["lift_stroke"], 2), 775.0)}
    bad = [f"{k} {got!r}, want {w!r}" for k, (got, w) in want.items() if got != w]
    return _res("H5", bool(bad), "; ".join(bad) or "1 m terms in c; 0.5/0.75 m and drawn values unchanged", len(bad))


def h5_b_drawn_depends_on_c():
    """B: the 1 m class made a drawn class (q9_length_keys + core.length_optional): the drawn start max reads
    1042.50 + c, which has no value, so check_stack refuses ("depends on symbol c")."""
    def mut(spec):
        spec["q9_length_keys"] = list(spec["q9_length_keys"]) + ["core.length_optional"]
    try:
        _s1_stack(mut)
    except ValueError as e:
        return _res("H5", True, str(e), 1)
    return _res("H5", False, "check_stack evaluated a drawn value that depends on c", 0)


# ---------------------------------------------------------------- 1.3 step 0 (research/sean/cr_scratch/step1.3_engineer_step0.md)
# R3 (O10, Step 1.2 gate D3): check RPT on spec field reported_items, and --accept through RPT. R1 (O9): the parallel
# controls runner on a temporary two-row manifest, run as its own process with --jobs 2.

RPT_SPEC = {"reported_items": [
    {"id": "L_min", "text": "screw length L_min per Q9 option", "source": "gameplan detail 1.3 Reported", "needs_drawing": False},
    {"id": "F_stall", "text": "stall thrust, three lift motors", "source": "gameplan detail 1.3 Reported", "needs_drawing": True}]}
RPT_VALUES = {"L_min": {"value": "885.00 / 885.00 / 1135.00", "basis": "S1 screw_length expression", "tag": "DERIVED"},
              "F_stall": {"value": 636.17, "basis": "3 x 2 pi T_hold eta / lead", "tag": "DERIVED"}}


def rpt_z():
    """RPT Z: fixture spec with two items, both supplied."""
    return cs.rpt_check(RPT_SPEC, RPT_VALUES, "s3_checks_r1.json", 1)


def rpt_b1():
    """RPT B: F_stall declared, no value supplied (rev 1: cause content)."""
    return cs.rpt_check(RPT_SPEC, {"L_min": RPT_VALUES["L_min"]}, "s3_checks_r1.json", 1)


def rpt_b2():
    """RPT B: a record that is not one accepted before the rule, spec with no reported_items."""
    return cs.rpt_check({}, {}, "s3_checks_r1.json", 1)


def _rpt_record(rpt_row):
    rec = _template()
    rec["reported_items"] = RPT_SPEC["reported_items"]
    rec["checks"] = [c for c in rec["checks"] if c["id"] != "RPT"] + ([rpt_row] if rpt_row else [])
    return rec


def _accept_refused(rec):
    with tempfile.TemporaryDirectory() as t:
        docs, wip = _dirs(t)
        _write(wip, rec)
        rc, msgs = cs.accept("s1", 4, NOTE, docs, wip, out=_quiet)
        flagged = json.loads((wip / "s1_checks_r4.json").read_text(encoding="utf-8")).get("accepted")
        written = sorted(p.name for p in docs.iterdir())
        fired = rc != 0 and not flagged and not written
        return _res("H1", fired, " / ".join(msgs) + (f"; flagged {flagged}, docs/ {written}" if not fired else ""), 1 if fired else 0)


def h1_b_rpt_fail():
    """B (R3): a record declaring reported_items with RPT fail (one item without a value): accept refused, nothing written."""
    return _accept_refused(_rpt_record(rpt_b1()))


def h1_b_rpt_absent():
    """B (R3; re-planted for SW P0S FIX 2): a record with no RPT row and no reported_items: accept refused, nothing
    written. The P0 condition (refuse only when reported_items is declared) accepted this record."""
    rec = _template()
    rec.pop("reported_items", None)
    rec["checks"] = [c for c in rec["checks"] if c["id"] != "RPT"]
    return _accept_refused(rec)


def _runner(wrong):
    """Two rows of the live manifest (K1-Z, K2-Z) in a temporary manifest, the second with expected fires when wrong;
    check_sketch.py --controls --manifest <tmp> --jobs 2 as its own process."""
    import subprocess
    man = {e["id"]: e for e in yaml.safe_load((SK / "fixtures" / "manifest.yaml").read_text(encoding="utf-8"))["controls"]}
    rows = [dict(man["K1-Z"]), dict(man["K2-Z"])]
    if wrong:
        rows[1].update(expected="fires", reason=["planted wrong expectation"])
    with tempfile.TemporaryDirectory() as t:
        mp = Path(t) / "manifest.yaml"
        mp.write_text(yaml.safe_dump({"controls": rows}, sort_keys=False), encoding="utf-8")
        pr = subprocess.run([sys.executable, str(SK / "check_sketch.py"), "--controls", "--manifest", str(mp), "--jobs", "2"],
                            capture_output=True, text=True, timeout=600)
        res = Path(t) / "controls_results.json"
        data = json.loads(res.read_text(encoding="utf-8")) if res.is_file() else {}
    got = [(r["id"], r["match"]) for r in data.get("controls", [])]
    nos = [r for r in data.get("controls", []) if r["match"] != "yes"]
    lines = [ln for ln in pr.stdout.splitlines() if "match NO" in ln]
    return pr.returncode, got, nos, lines, data.get("summary", {}), (pr.stderr or "")[-300:]


def run_z():
    """R1 Z: the two-row manifest with correct expectations under --jobs 2: exit 0, both rows match yes, in manifest
    order, jobs 2 recorded."""
    rc, got, nos, lines, summ, err = _runner(False)
    issues = []
    if rc != 0:
        issues.append(f"exit {rc} {err}")
    if got != [("K1-Z", "yes"), ("K2-Z", "yes")]:
        issues.append(f"rows {got}")
    if summ.get("jobs") != 2:
        issues.append(f"jobs {summ.get('jobs')}")
    return _res("RUN", bool(issues), "; ".join(issues) or "--jobs 2: exit 0, K1-Z and K2-Z match yes in manifest order", len(issues))


def run_b():
    """R1 B: the same manifest with K2-Z expecting fires: under --jobs 2 the runner prints match NO for K2-Z and exits 1."""
    rc, got, nos, lines, summ, err = _runner(True)
    fired = rc == 1 and [r["id"] for r in nos] == ["K2-Z"] and len(lines) == 1 and "K2-Z" in lines[0] and summ.get("jobs") == 2
    reason = f"--jobs {summ.get('jobs')}: exit {rc}; mismatched {[r['id'] for r in nos]}; printed {lines}" + (f"; stderr {err}" if not fired else "")
    return _res("RUN", fired, reason, 1 if fired else 0)


# ---------------------------------------------------------------- 1.3 P0f (research/sean/cr_scratch/step1.3_engineer_step0_fixes.md)
# SW P0S FIX 1 (controls destination, empty --only), FIX 3 (RPT branches, Reported items table).

def run_z2():
    """FIX 1 Z: the full live manifest writes the controls record (fixtures/controls_results.json)."""
    kind, dst = cs.controls_dst(cs.MANIFEST, None)
    ok = kind == "record" and str(dst) == cs.CONTROLS_RESULTS
    return _res("RUN", not ok, f"full live manifest routes to {kind} {dst}", 0 if ok else 1)


def run_b2():
    """FIX 1 B: --only on the live manifest is never the record: the check fires "not a record" when it routes to the
    partial file. With the --only test deleted from the routing (M1) it routes to the record and reads clean."""
    kind, dst = cs.controls_dst(cs.MANIFEST, "K1-Z,K2-*")
    fired = kind == "partial" and str(dst) == cs.CONTROLS_PARTIAL
    return _res("RUN", fired, f"not a record: --only routes to {kind} {dst}", 1 if fired else 0)


def run_b3():
    """FIX 1 B: --only selecting no control (case typo K2-b4) exits 1 with "no control selected", nothing written."""
    import argparse
    import contextlib
    import io
    buf = io.StringIO()
    part = cs.output_path(cs.CONTROLS_PARTIAL).parent   # 1.5 (c) P5f2 (NEW 3): every partial file, per-run names included
    snap = lambda: {q.name: q.stat().st_mtime_ns for q in part.glob(Path(cs.CONTROLS_PARTIAL).stem + "*.json")}  # noqa: E731
    before = snap()
    with contextlib.redirect_stdout(buf):
        rc = cs.controls(argparse.Namespace(only="K2-b4", manifest=None, jobs=1))
    after = snap()
    out = buf.getvalue().strip().splitlines()
    fired = rc == 1 and any("no control selected" in ln for ln in out) and before == after
    return _res("RUN", fired, f"--only 'K2-b4': exit {rc}; {out[-1] if out else ''}; partial file {'unchanged' if before == after else 'written'}",
                1 if fired else 0)


def rpt_b3():
    """FIX 3 B: rev 0, F_stall (needs_drawing true) missing: cause absent, carried in the reason."""
    return cs.rpt_check(RPT_SPEC, {"L_min": RPT_VALUES["L_min"]}, "s3_checks_r0.json", 0)


def rpt_b4():
    """FIX 3 B: rev 0, L_min (needs_drawing false) missing: cause content."""
    return cs.rpt_check(RPT_SPEC, {"F_stall": RPT_VALUES["F_stall"]}, "s3_checks_r0.json", 0)


def rpt_b5():
    """FIX 3 B: F_stall present with value None: no value."""
    return cs.rpt_check(RPT_SPEC, {**RPT_VALUES, "F_stall": dict(RPT_VALUES["F_stall"], value=None)}, "s3_checks_r1.json", 1)


def rpt_z2():
    """FIX 3 Z: spec without reported_items under the record name s1_checks_r7.json: pass, exempt."""
    r = cs.rpt_check({}, {}, "s1_checks_r7.json", 7)
    ok = r["result"] == "pass" and "exempt" in r["reason"]
    return _res("RPT", not ok, r["reason"], 0 if ok else 1)


def _summary_rows(values):
    """write_summary on a temporary record (template plus the two RPT_SPEC items and the given values); returns the rows
    of its Reported items table as {id: [cells]}."""
    rec = _template(rev=1)
    rec["reported_items"] = RPT_SPEC["reported_items"]
    rec["reported_drawn"] = {"rows": [], "items": values}
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "summary.md"
        cs.write_summary(rec, p)
        lines = p.read_text(encoding="utf-8").splitlines()
    if "## Reported items (spec reported_items; RPT)" not in lines:
        return None
    i = lines.index("## Reported items (spec reported_items; RPT)")
    rows = {}
    for ln in lines[i + 1:]:
        if ln.startswith("| ") and not ln.startswith("| ID") and not ln.startswith("|---"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            rows[cells[0]] = cells
        elif rows and not ln.startswith("|"):
            break
    return rows


def rpt_z3():
    """FIX 3 Z: summary table has one row per declared item, each with its value, basis and tag."""
    rows = _summary_rows(RPT_VALUES)
    issues = []
    if rows is None:
        issues.append("no Reported items table")
    else:
        for iid, v in RPT_VALUES.items():
            c = rows.get(iid)
            if not c or c[2] != str(v["value"]) or c[3] != v["basis"] or c[4] != v["tag"]:
                issues.append(f"row {iid}: {c}")
        if len(rows) != len(RPT_VALUES):
            issues.append(f"{len(rows)} rows")
    return _res("RPT", bool(issues), "; ".join(issues) or "Reported items table: L_min and F_stall rows with value, basis, tag", len(issues))


def rpt_b6():
    """FIX 3 B: F_stall without a value: its summary row reads ABSENT."""
    rows = _summary_rows({"L_min": RPT_VALUES["L_min"]})
    c = (rows or {}).get("F_stall")
    fired = bool(c) and c[2] == "ABSENT"
    return _res("RPT", fired, f"summary row F_stall reads {c[2] if c else 'no row'}", 1 if fired else 0)


# 1.3 P0f addendum: the controls_dst call site in controls() (Software Engineer P0S re-check NOTE 1, taken as a fix).

def run_b4():
    """B: an --only run on the live manifest writes the partial file and leaves the full-results path untouched. Runs
    controls() in process on a temporary one-row manifest (K1-Z) set as cs.MANIFEST, with cs.output_path pointed at a
    temporary directory; both are restored before return. Fires ("partial run") when only the partial file is written;
    if the call site passed None for --only, the record would be written and the control reads clean."""
    import argparse
    import contextlib
    import io
    man = {e["id"]: e for e in yaml.safe_load((SK / "fixtures" / "manifest.yaml").read_text(encoding="utf-8"))["controls"]}
    old_man, old_out = cs.MANIFEST, cs.output_path
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        mp = tmp / "manifest.yaml"
        mp.write_text(yaml.safe_dump({"controls": [dict(man["K1-Z"])]}, sort_keys=False), encoding="utf-8")

        def out_path(name, wip=True):
            p = tmp / "wip" / name
            p.parent.mkdir(parents=True, exist_ok=True)
            return p
        try:
            cs.MANIFEST, cs.output_path = mp, out_path
            with contextlib.redirect_stdout(io.StringIO()):
                rc = cs.controls(argparse.Namespace(only="K1-Z", manifest=None, jobs=1))
        finally:
            cs.MANIFEST, cs.output_path = old_man, old_out
        rec = (tmp / "wip" / cs.CONTROLS_RESULTS).is_file()
        part = _partial_written(tmp / "wip")
    fired = rc == 0 and part and not rec
    return _res("RUN", fired, f"partial run: exit {rc}; partial file written {part}; full-results path written {rec}", 1 if fired else 0)
