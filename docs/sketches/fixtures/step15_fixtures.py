"""Controls for 1.5 step 0 (research/sean/cr_scratch/step1.5_engineer_step0.md; Step 1.4 gate D3 A, D4, D5 A; P10f
carried items). Harness controls return a check result {id, result, reason, n_issues} ("pass" = clean, "fail" = fires).

R1   DRAW (shared drawing cache, P0S-a 6.1), SEL (selector --changed, P0S-a section 5); DEPS-Z7 is in
     deps_frozen_fixtures.py (DEPS fixtures carry the _frozen guard).
R2   K4 (n) to (p) on the drawn leader, their premise lint and the record exemption (K4NP_EXEMPT).
R3   TMP: the runner's per-run temporary root and the leak report.
R4   ACC: --accept record set.
R5   LIVE: the live-record guard over every control; FPR: the controls fingerprint (harness_sha256).
R6   M1C composition per round.
R7   S3 keys_read: certifier staleness reads restored.
R8   K1 helper premise: draw_gear_section geometric parameters.
Each B was run on the pre-change code (scratch copy of docs/sketches/ before the first edit of the pass) first; observed
results in the step 0 file, section 10.
"""
import argparse
import contextlib
import io
import json
import shutil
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
from sketch_loader import Params, load_yaml  # noqa: E402


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


def _b():
    return cs.builders_module() if hasattr(cs, "builders_module") else __import__("builders")


def _tmp(prefix="s15_"):
    """A temporary folder (under the control's temporary root when the runner set one; the runner removes it)."""
    return Path(tempfile.mkdtemp(prefix=prefix))


def _man():
    return load_yaml(cs.MANIFEST)["controls"]


def _in_process_controls(entries, jobs=1, **kw):
    """controls() on a temporary manifest of entries, cs.MANIFEST and cs.output_path pointed at a temporary folder,
    stdout captured; restored before return. (exit code, printed text, results JSON or None)."""
    t = _tmp("s15run_")
    mp = t / "manifest.yaml"
    mp.write_text(yaml.safe_dump({"controls": entries}, sort_keys=False), encoding="utf-8")

    def out_path(name, wip=True):
        q = t / "wip" / name
        q.parent.mkdir(parents=True, exist_ok=True)
        return q
    saved = (cs.MANIFEST, cs.output_path)
    buf = io.StringIO()
    try:
        cs.MANIFEST, cs.output_path = mp, out_path
        with contextlib.redirect_stdout(buf):
            rc = cs.controls(argparse.Namespace(manifest=None, only=None, fast=False, jobs=jobs, **kw))
    finally:
        cs.MANIFEST, cs.output_path = saved
    res = t / "wip" / cs.CONTROLS_RESULTS
    return rc, buf.getvalue(), (json.loads(res.read_text(encoding="utf-8")) if res.is_file() else None)


# ======================================================================== R3: temporary folders

def _tmp_leaker():
    """Planted for TMP-B: creates a temporary folder and returns without removing it."""
    tempfile.mkdtemp(prefix="leak_")
    return _res("TMP", False, "planted leaker returned", 0)


def tmp_b_leak_reported():
    """TMP B (R3): controls() on a one-row manifest whose fixture creates a temporary folder and returns without cleanup:
    the runner reports the control id with the entry it removed."""
    e = {"id": "TMP-PLANT", "check": "TMP", "control": "Z", "expected": "clean", "fixture": "step15_fixtures.py::_tmp_leaker"}
    rc, txt, _ = _in_process_controls([e])
    hit = [ln for ln in txt.splitlines() if ln.startswith("temp left by TMP-PLANT")]
    return _res("TMP", bool(hit), "; ".join(hit) or f"no temp report (exit {rc})", len(hit))


def tmp_z_run_root():
    """TMP Z (R3): controls() on a one-row manifest (K1-Z): the per-run temporary root it created is gone after the run,
    and no new entry is left in the temporary folder the run started in."""
    base = Path(tempfile.gettempdir())
    before = set(p.name for p in base.iterdir())
    e = dict(next(x for x in _man() if x["id"] == "K1-Z"))
    rc, txt, _ = _in_process_controls([e])
    after = set(p.name for p in base.iterdir())
    new = sorted(after - before - {n for n in after if n.startswith("s15run_")})
    for n in [n for n in after - before if n.startswith("s15run_")]:
        shutil.rmtree(base / n, ignore_errors=True)
    return _res("TMP", bool(new) or rc != 0, f"exit {rc}; new entries in the temporary folder: {new or 'none'}", len(new) + (rc != 0))


# ======================================================================== R4: --accept record set

def _s0():
    import step0_fixtures as s0
    return s0


def _accept_s1(with_report):
    s0 = _s0()
    t = _tmp("acc_")
    docs, wip = s0._dirs(t)
    rec = s0._template()
    p = wip / cs.record_name("s1", 4)
    p.write_text(json.dumps(rec, indent=1), encoding="utf-8")
    (wip / "s1_summary_r4.md").write_text("summary\n", encoding="utf-8")
    if with_report:
        (wip / "s1_mass_report_r4.json").write_text(json.dumps({"fixture": "mass report"}), encoding="utf-8")
    rc, msgs = cs.accept("s1", 4, s0.NOTE, docs, wip, out=s0._quiet)
    return rc, msgs, docs, wip


def acc_z_complete():
    """ACC Z (R4): S1 r4 with its declared record set (s1_mass_report_r4.json) in a temporary wip/: accepted, the report
    copied to docs/ byte-equal."""
    rc, msgs, docs, wip = _accept_s1(True)
    iss = [] if rc == 0 else [f"accept exit {rc}: {' / '.join(msgs)}"]
    q = docs / "s1_mass_report_r4.json"
    if rc == 0 and (not q.is_file() or cs._sha(q) != cs._sha(wip / "s1_mass_report_r4.json")):
        iss.append("mass report not copied byte-equal")
    return _res("ACC", bool(iss), "; ".join(iss) or "accepted; record set (mass report) copied byte-equal", len(iss))


def acc_b1_no_mass_report():
    """ACC B1 (R4, the ORCH-B case): S1 r4 without s1_mass_report_r4.json: refused, record not flagged."""
    rc, msgs, docs, wip = _accept_s1(False)
    flagged = json.loads((wip / "s1_checks_r4.json").read_text(encoding="utf-8")).get("accepted")
    fired = rc != 0 and not flagged
    return _res("ACC", fired, " / ".join(m for m in msgs if "refused" in m) or f"accept exit {rc}", 1 if fired else 0)


def acc_b2_no_declaration():
    """ACC B2 (R4): sketch s7 whose checks module declares no RECORD_SET, while an accepted s8 record's deps names a side
    file of s7 (s7_side_r1.json): --accept s7 r1 refused."""
    s0 = _s0()
    t = _tmp("acc_")
    docs, wip = s0._dirs(t)
    (docs / "checks_s7.py").write_text('"""s7 checks (planted, no RECORD_SET)."""\nCHECKS = []\n', encoding="utf-8")
    rec = s0._template()
    rec["sketch"], rec["rev"] = "s7", 1
    (wip / "s7_checks_r1.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    s8 = {"sketch": "s8", "rev": 1, "accepted": True, "checks": [],
          "deps": {"certifiers": [{"sketch": "s7", "path": "s7_checks_r1.json", "rev": 1, "sha256": "0" * 64,
                                   "files": [{"path": "s7_side_r1.json", "sha256": "0" * 64}]}]}}
    (docs / "s8_checks_r1.json").write_text(json.dumps(s8, indent=1), encoding="utf-8")
    rc, msgs = cs.accept("s7", 1, s0.NOTE, docs, wip, out=s0._quiet)
    fired = rc != 0
    return _res("ACC", fired, " / ".join(m for m in msgs if "refused" in m) or f"accept exit {rc}", 1 if fired else 0)


# ======================================================================== R5: live-record guard, fingerprint

def _live_opener():
    """Planted for LIVE-B: opens the live docs/sketches/s2_checks_r11.json and returns clean."""
    try:
        (SK / "s2_checks_r11.json").read_bytes()
    except OSError:
        pass
    return _res("LIVE", False, "planted opener returned", 0)


def live_b_unmarked():
    """LIVE B (R5): control_row on a planted entry (no reads_live) whose fixture opens a live record: the row does not
    match and names the file."""
    e = {"id": "LIVE-PLANT", "check": "LIVE", "control": "Z", "expected": "clean", "fixture": "step15_fixtures.py::_live_opener"}
    row = cs.control_row(e)
    fired = row["match"] == "no" and "s2_checks_r11.json" in row["observed"]
    return _res("LIVE", fired, row["observed"], 1 if fired else 0)


def live_z_marked():
    """LIVE Z (R5): the same planted entry carrying reads_live: <reason>: the row matches."""
    e = {"id": "LIVE-PLANT", "check": "LIVE", "control": "Z", "expected": "clean", "fixture": "step15_fixtures.py::_live_opener",
         "reads_live": "planted (LIVE-Z)"}
    row = cs.control_row(e)
    return _res("LIVE", row["match"] != "yes", f"match {row['match']}; {row['observed']}", int(row["match"] != "yes"))


def _fpr_accept(sha):
    s0 = _s0()
    t = _tmp("fpr_")
    docs, wip = s0._dirs(t)
    s0._write(wip, s0._template())
    (wip / "s1_summary_r4.md").write_text("summary\n", encoding="utf-8")
    ctrl = wip / cs.CONTROLS_RESULTS
    ctrl.parent.mkdir(parents=True, exist_ok=True)
    rows = [{"id": "K0-B0", "match": "yes"}, {"id": "K0-B1", "match": "no" if sha != "live" else "yes"}]
    ctrl.write_text(json.dumps({"harness_sha256": cs.harness_sha256() if sha == "live" else sha, "controls": rows}), encoding="utf-8")
    rc, msgs = cs.accept("s1", 4, s0.NOTE, docs, wip, out=s0._quiet)
    return rc, msgs, docs / cs.CONTROLS_RESULTS


def fpr_z_current():
    """FPR Z (R5): a wip/ controls results file whose harness_sha256 equals the live tree's: accepted, copied up."""
    rc, msgs, dst = _fpr_accept("live")
    iss = ([] if rc == 0 else [f"accept exit {rc}"]) + ([] if dst.is_file() else ["results file not copied"])
    return _res("FPR", bool(iss), "; ".join(iss) or "current results file copied", len(iss))


def fpr_b_changed_harness():
    """FPR B (R5): a results file stamped by another harness (harness_sha256 0...0) holding one mismatched row: --accept
    prints "controls record not current", copies nothing and does not read its rows."""
    rc, msgs, dst = _fpr_accept("0" * 64)
    hit = [m for m in msgs if "controls record not current" in m]
    fired = bool(hit) and not dst.is_file() and rc == 0
    return _res("FPR", fired, f"controls record not current; copied {dst.is_file()}; exit {rc}" if hit else f"no 'not current' message; exit {rc}; copied {dst.is_file()}", 1 if fired else 0)


# ======================================================================== R6: M1 composition per round

def _compositions(draw=None, n=40):
    return {tuple(sorted(cs.m1_counts(cs.m1_composition(draw)).items())) for _ in range(n)}


def m1c_z3_compositions():
    """M1C Z3 (R6): 40 compositions from the round generator: at least 5 distinct (counts per kind and verdict; counts only
    in the reason)."""
    k = len(_compositions())
    return _res("M1C", k < 5, f"{'at least 5' if k >= 5 else k} distinct composition(s) in 40 runs (least 5)", int(k < 5))


def m1c_b6_fixed_composition():
    """M1C B6 (R6 B1): the generator pinned to one composition (side PASS, side FAIL, plan PASS, plan FAIL): 1 distinct in 40
    runs."""
    fixed = lambda rng: [("side", "PASS"), ("side", "FAIL"), ("plan", "PASS"), ("plan", "FAIL")]  # noqa: E731
    k = len(_compositions(fixed))
    return _res("M1C", k < 5, f"{k} distinct composition(s) in 40 runs (least 5)", int(k < 5))


def m1c_b7_key_counts():
    """M1C B7 (R6 B2): a key whose counts disagree with its roles (one plan counted as a side): the key lint refuses it."""
    figs = [{"token": f"t{i}", "role": r, "criterion": "c",
             "expected": {"side_correct": "PASS", "side_drill_tip_up": "FAIL", "plan_ccw": "PASS", "plan_mirrored": "FAIL"}[r]}
            for i, r in enumerate(["side_correct", "side_drill_tip_up", "plan_ccw", "plan_mirrored", "plan_ccw"])]
    key = {"n": 5, "counts": {"side": 3, "plan": 2, "PASS": 3, "FAIL": 2}, "figures": figs}
    iss = cs.m1_key_issues(key)
    return _res("M1C", bool(iss), sc._summ(iss) if iss else "key accepted", len(iss))


# ======================================================================== R7: S3 keys_read

PLANT_KEY = "witness.tick_width"   # read by S4 (S1 r10 records it), never by an S3 check


def _r7_records():
    t = _tmp("r7_")
    rec = json.loads((HERE / "deps_tree" / "s1_checks_r8.json").read_text(encoding="utf-8"))
    rec.pop("superseded_by", None)
    rec["accepted"] = True
    P = Params()
    rec["keys_read"][PLANT_KEY] = {"value": P.get(PLANT_KEY), "origin": "overlay", "status": "ASSUMED"}
    (t / "s1_checks_r8.json").write_text(json.dumps(rec), encoding="utf-8")
    return t


def r7_z_certifier_keys():
    """R7 Z: checks_s3._records on a records folder whose accepted S1 record lists witness.tick_width in keys_read: the
    staleness test leaves P.accessed without it (the key is no S3 input; it reaches S3 through deps.certifiers)."""
    import checks_s3
    t = _r7_records()
    c = sc.Ctx(P=Params())
    c.records_dir, c.wip_dir = t, t / "wip"
    checks_s3._records(c)
    leak = sorted(k for k in c.P.accessed if k == PLANT_KEY)
    return _res("R7", bool(leak), f"P.accessed after _records holds {leak or 'no certifier-only key'}", len(leak))


def r7_b_shared_params():
    """R7 B: the staleness test run on the shared Params without the restore (the pre-1.5 call): witness.tick_width
    enters P.accessed, so keys_read would carry it."""
    t = _r7_records()
    P = Params()
    cs.stale_diffs(P, cs.stale_records(t, t / "wip"))
    leak = sorted(k for k in P.accessed if k == PLANT_KEY)
    return _res("R7", bool(leak), f"P.accessed holds certifier-only key {leak[0]}" if leak else "no leak", len(leak))


# ======================================================================== R8: K1 helper premise

def _old_gear(ax, fid, r_in, r_out, z0, z1, rise=None, **kw):
    """draw_gear_section as it stood before 1.5 step 0 R8 (literal default face slope)."""
    from matplotlib.patches import Polygon
    kw.setdefault("fill", False)
    h = z1 - z0
    rise = h / 2 if rise is None else rise
    right = [(r_in, z0), (r_out, z0 + rise), (r_out, z1), (r_in, z1)]
    left = [(-x, z) for x, z in right]
    return [sc.draw(fid, Polygon(right, closed=True, **kw), ax), sc.draw(fid, Polygon(left, closed=True, **kw), ax)]


def k1_z3_helpers():
    """K1 Z3 (R8): the live S1 and S3 scripts (both call draw_gear_section) against the live helper: clean."""
    return sc.Ctx(script_paths=[SK / "s1_side_poses.py", SK / "s3_jackscrew_section.py"])


def k1_b4_gear_default():
    """K1 B4 (R8): the literal default re-planted: draw_gear_section with rise=None and rise = h / 2 inside the helper,
    K1 on the live S1 script (restored before return)."""
    old = sc.draw_gear_section
    sc.draw_gear_section = _old_gear
    try:
        r = sc.k1(sc.Ctx(script_paths=[SK / "s3_jackscrew_section.py"]))   # 1.5 (d) P6: S1 r11 calls no draw_gear_section (gear row retired); S3 r10 keeps the call
    finally:
        sc.draw_gear_section = old
    return {k: r[k] for k in ("id", "result", "reason", "n_issues")}


# ======================================================================== R1: drawing cache (P0S-a 6.1)

def draw_b1_patched():
    """DRAW B1: s2_plan._style_visible patched with a fixture closure; the disk cache, asked for the S2 drawing, reports
    the bypass (patch guard, b1 iii). Restored before return."""
    import os
    b = _b()
    s2_plan = b.script_module("s2_plan")
    t = _tmp("draw_")
    old_env, old = os.environ.get("CUTJIG_DRAW_CACHE"), s2_plan._style_visible
    os.environ["CUTJIG_DRAW_CACHE"] = str(t)
    s2_plan._style_visible = lambda *a, **k: old(*a, **k)
    try:
        st = b.disk_status("script s2", [SK / "s2_spec.yaml", SK / "s2_plan.py"], mods=(s2_plan,))
    finally:
        s2_plan._style_visible = old
        if old_env is None:
            os.environ.pop("CUTJIG_DRAW_CACHE", None)
        else:
            os.environ["CUTJIG_DRAW_CACHE"] = old_env
    fired = st.startswith("bypass")
    return _res("DRAW", fired, st, 1 if fired else 0)


def draw_b2_source_key():
    """DRAW B2: a temporary copy of s2_plan.py with one comment byte changed gives a new disk key: with the live key's
    blob present, the copy reads "miss" (source SHA in the key, b1 ii)."""
    b = _b()
    t = _tmp("draw_")
    src = (SK / "s2_plan.py").read_text(encoding="utf-8")
    cp = t / "s2_plan.py"
    cp.write_text(src.replace("#", "# ", 1), encoding="utf-8")
    files = [SK / "s2_spec.yaml", SK / "s2_plan.py"]
    live = b.disk_key("script s2", files, [SK / "s2_plan.py"])
    (t / f"{live}.pkl").write_bytes(b"blob")
    k2 = b.disk_key("script s2", files, [cp])
    st = "hit" if (t / f"{k2}.pkl").is_file() else "miss"
    return _res("DRAW", st == "miss", f"copy with one comment byte changed: {st}", 1 if st == "miss" else 0)


def draw_z_rows_equal():
    """DRAW Z: two S4 controls on the s4 fixture drawing (S4-1-Z, K5-Z8) run at --jobs 2 with the disk cache off and on:
    rows equal on CONTROL_EQ_FIELDS (the cache serves the same drawing)."""
    import os
    import subprocess
    man = {e["id"]: e for e in _man()}
    es = [dict(man["S4-1-Z"]), dict(man["K5-Z8"])]

    def run(no_cache):   # a separate process: a pool worker may not start a pool of its own
        t = _tmp("drawz_")
        mp = t / "manifest.yaml"
        mp.write_text(yaml.safe_dump({"controls": es}, sort_keys=False), encoding="utf-8")
        cmd = [sys.executable, str(SK / "check_sketch.py"), "--controls", "--manifest", str(mp), "--jobs", "2"]
        if no_cache:
            cmd.append("--no-draw-cache")
        env = dict(os.environ, TMP=str(t), TEMP=str(t))
        p = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(SK))
        res = t / "controls_results.json"
        return p.returncode, (json.loads(res.read_text(encoding="utf-8")) if res.is_file() else None)
    rc0, r0 = run(True)
    rc1, r1 = run(False)
    if r0 is None or r1 is None:
        return _res("DRAW", True, f"run without results (exit {rc0}, {rc1})", 1)
    d = cs.row_diffs(r0["controls"], r1["controls"])
    return _res("DRAW", bool(d) or rc0 or rc1, f"exit {rc0} / {rc1}; {len(d)} differing field(s)" + (f": {d[:2]}" if d else ""), len(d) + bool(rc0 or rc1))


# ======================================================================== R1: selector --changed (P0S-a section 5)

def _sel_results(t, rows):
    p = t / "results.json"
    p.write_text(json.dumps({"controls": rows}), encoding="utf-8")
    return p


def _rel(p):
    return str(Path(p).resolve().relative_to(cs.PROJECT_ROOT.resolve())).replace("\\", "/")


def _base_rows(man, extra=None):
    """Synthetic full results: every control read check_sketch.py at its live SHA-256; extra {id: [paths]} adds reads."""
    ck = {"path": _rel(SK / "check_sketch.py"), "sha256": cs._sha(SK / "check_sketch.py")}
    rows = []
    for e in man:
        reads = [ck] + [{"path": _rel(q), "sha256": cs._sha(q)} for q in (extra or {}).get(e["id"], [])]
        rows.append({"id": e["id"], "reads": reads})
    return rows


def sel_z_unchanged():
    """SEL Z: no FILE, every recorded read at its live SHA-256: exactly the fast tier selected, each with cause fast."""
    man = _man()
    t = _tmp("sel_")
    sel = cs.select_changed(man, [], _sel_results(t, _base_rows(man)))
    fast = set(cs.fast_ids())
    got = {e["id"] for e, _ in sel}
    bad = sorted(got ^ fast)[:5] + [f"{e['id']} cause {c}" for e, c in sel if c != "fast"][:5]
    return _res("SEL", bool(bad), f"{len(got)} selected, fast tier {len(fast)}" + (f"; differ {bad}" if bad else ""), len(bad))


def sel_z2_file():
    """SEL Z2: FILE docs/sketches/s4_spec.yaml: the selection equals the fast tier plus the controls whose reads hold it."""
    man = _man()
    t = _tmp("sel_")
    s4 = [e["id"] for e in man if "s4" in e["fixture"]][:20]
    rows = _base_rows(man, {i: [SK / "s4_spec.yaml"] for i in s4})
    sel = cs.select_changed(man, [str(SK / "s4_spec.yaml")], _sel_results(t, rows))
    want = set(cs.fast_ids()) | set(s4)
    got = {e["id"] for e, _ in sel}
    bad = sorted(got ^ want)
    return _res("SEL", bool(bad), f"{len(got)} selected against {len(want)} (fast tier plus {len(s4)} readers)" + (f"; differ {bad[:5]}" if bad else ""), len(bad))


def sel_b1_sha_changed():
    """SEL B1: a temporary project tree with one byte of s2_spec.yaml changed: K4-B19 (recorded reading it) selected, cause
    sha changed."""
    man = [e for e in _man() if e["id"] == "K4-B19"]
    t = _tmp("sel_")
    root = t / "root"
    (root / "docs" / "sketches").mkdir(parents=True)
    shutil.copyfile(SK / "check_sketch.py", root / "docs" / "sketches" / "check_sketch.py")
    txt = (SK / "s2_spec.yaml").read_text(encoding="utf-8")
    (root / "docs" / "sketches" / "s2_spec.yaml").write_text(txt + " ", encoding="utf-8")
    rows = _base_rows(man, {"K4-B19": [SK / "s2_spec.yaml"]})
    sel = cs.select_changed(man, [], _sel_results(t, rows), fast=[], root=root)
    hit = [f"{e['id']}: {c}" for e, c in sel if e["id"] == "K4-B19" and c.startswith("sha changed")]
    return _res("SEL", bool(hit), "; ".join(hit) or f"selected {[(e['id'], c) for e, c in sel]}", len(hit))


def sel_b2_unrecorded():
    """SEL B2: results with K4-B19's reads removed: K4-B19 selected, cause unrecorded."""
    man = [e for e in _man() if e["id"] == "K4-B19"]
    t = _tmp("sel_")
    sel = cs.select_changed(man, [], _sel_results(t, [{"id": "K4-B19"}]), fast=[])
    hit = [f"{e['id']}: {c}" for e, c in sel if c == "unrecorded"]
    return _res("SEL", bool(hit), "; ".join(hit) or "not selected", len(hit))


def sel_b3_import_reads():
    """SEL B3: control_row on K1-Z records the import-time read of deps_exempt.json (check_sketch loads DEPS_EXEMPT at
    import); with deps_exempt.json changed in a temporary tree, K1-Z is selected through that read."""
    e = next(x for x in _man() if x["id"] == "K1-Z")
    row = cs.control_row(dict(e))
    want = _rel(SK / "deps_exempt.json")
    rec = [r for r in row.get("reads") or [] if r["path"] == want]
    t = _tmp("sel_")
    root = t / "root"
    (root / "docs" / "sketches").mkdir(parents=True)
    for r in row.get("reads") or []:
        q = root / r["path"]
        q.parent.mkdir(parents=True, exist_ok=True)
        if (cs.PROJECT_ROOT / r["path"]).is_file():
            shutil.copyfile(cs.PROJECT_ROOT / r["path"], q)
    (root / want).write_text((SK / "deps_exempt.json").read_text(encoding="utf-8") + "\n", encoding="utf-8")
    sel = cs.select_changed([e], [], _sel_results(t, [{"id": "K1-Z", "reads": row.get("reads")}]), fast=[], root=root)
    hit = [c for _, c in sel if want in c]
    return _res("SEL", bool(rec and hit), f"recorded {want}: {bool(rec)}; selected: {hit or [c for _, c in sel] or 'none'}", 1 if rec and hit else 0)


def sel_b4_no_record():
    """SEL B4: --changed with no readable full results file: exit 1, "no record of reads"."""
    t = _tmp("sel_")
    mp = t / "manifest.yaml"   # a one-row manifest (K1-Z) set as the live one, so a runner without the selector runs one row
    mp.write_text(yaml.safe_dump({"controls": [dict(next(x for x in _man() if x["id"] == "K1-Z"))]}, sort_keys=False), encoding="utf-8")

    def out_path(name, wip=True):
        q = t / "wip" / name
        q.parent.mkdir(parents=True, exist_ok=True)
        return q
    saved = (cs.find_output, cs.MANIFEST, cs.output_path)
    buf = io.StringIO()
    try:
        cs.find_output, cs.MANIFEST, cs.output_path = (lambda name: t / "absent.json"), mp, out_path
        with contextlib.redirect_stdout(buf):
            rc = cs.controls(argparse.Namespace(manifest=None, only=None, fast=False, jobs=1, changed=[]))
    finally:
        cs.find_output, cs.MANIFEST, cs.output_path = saved
    txt = buf.getvalue().strip()
    fired = rc == 1 and "no record of reads" in txt
    return _res("SEL", fired, f"exit {rc}: {txt[:160]}", 1 if fired else 0)


# ======================================================================== R2: K4 (n) to (p) on the drawn leader

def _axes_ctxs(c):
    if sc.needs_split(c):
        return [(x[0]["id"], x[1]) if isinstance(x, tuple) else (getattr(x, "axes_id", "main"), x) for x in sc.axes_contexts(c)]
    return [("main", c)]


def _np_issues(c, axes="main", record=None):
    out = []
    for aid, cc in _axes_ctxs(c):
        if axes is not None and aid != axes:
            continue
        cc.leader_drawn = True
        if record:
            cc.record_name = record
        iss, rec, fir = sc.k4_np(cc)
        out += iss
    return out


def _live_draw(s, remedy=False):
    b = _b()
    if not remedy:   # 1.5 (d) P6: the disk value is the remedy (0); the plants read the drawing of record form (default shrink, no reroute)
        old = sc.LEADER_SHRINK_PT
        sc.LEADER_SHRINK_PT = None
        try:
            return b._script_ctx(s, spec_mut=lambda sp: None)
        finally:
            sc.LEADER_SHRINK_PT = old
    old = sc.LEADER_SHRINK_PT
    sc.LEADER_SHRINK_PT = 0
    try:
        return b._script_ctx(s, spec_mut=lambda sp: None)   # a fresh build: the remedy applies to this drawing only
    finally:
        sc.LEADER_SHRINK_PT = old


def _np_select(iss, clause, row=None, pose=None):
    # 1.5 P0F: the clause tag ends at ")" or "," ("(K4 o)" is not "(K4 o2, ...")
    return [m for m in iss if (f"(K4 {clause})" in m or f"(K4 {clause}," in m) and (row is None or f"/{row}: " in m) and (pose is None or m.startswith(f"{pose}/"))]


def _np_b(s, clause, row, pose=None, axes=None):
    iss = _np_issues(_live_draw(s), axes)
    sel = _np_select(iss, clause, row, pose)
    return _res("K4", bool(sel), sc._summ(sel) if sel else f"no K4 {clause} firing on {row}", len(sel))


def k4np_b_n1_s4():
    """K4 (n1) B: S4 figure 1 (carrier). 1.5 (d) P6e re-plant: the S4 r2 "collet d 100" leader that crossed u = 0 is gone
    (the collet label is in detail D at r3); planted: the "carrier 160" text moved to the -u label column (u -150) in the
    main section, its leader from the +u carrier ink across u = 0."""
    c = _live_draw("s4")
    ax = next(a for a in sc.real_figure(c.figs[NP_S4_FIG1]).axes if getattr(a, "sketch_axes", None) == "section")
    t = next(x for x in ax.texts if x.get_gid() == "label:carrier")
    assert t.xy[0] > 0
    t.xyann = (-150.0, float(t.xyann[1]))
    sel = _np_select(_np_issues(c, "section"), "n1", "carrier", NP_S4_FIG1)
    return _res("K4", bool(sel), sc._summ(sel) if sel else "no K4 n1 firing on carrier", len(sel))


NP_S4_N2_VERTEX = (67.29, 100.0)   # receiver bore-top corner (u > 0) in detail D, right of the collet anchor (57.83, 102.0)


def plant_n2_s4(d_paper):
    """1.5 (d) P6e: S4 figure 1, detail D: the "collet d 100" text moved along z in its right label column so the drawn
    leader passes d_paper mm on paper (the K4 n2 unit, NP_VERTEX_MM) from the receiver vertex NP_S4_N2_VERTEX. Returns the
    K4 (n2) firings on collet."""
    import numpy as np
    c = _live_draw("s4")
    rf = sc.real_figure(c.figs[NP_S4_FIG1])
    ax = next(a for a in rf.axes if getattr(a, "sketch_axes", None) == "detail_d")
    r = rf.canvas.get_renderer()
    t = next(x for x in ax.texts if x.get_gid() == "label:collet")
    v = np.array(NP_S4_N2_VERTEX)
    inv = ax.transData.inverted()
    ax.apply_aspect()
    (p0, p1) = ax.transData.transform([(0, 0), (1, 0)])
    d = d_paper * rf.dpi / 25.4 / float(np.hypot(*(p1 - p0)))   # data mm

    def dist(y):
        t.xyann = (float(t.xyann[0]), y)
        p = inv.transform(sc.drawn_leader(t, r))
        a_, b_ = p[-1], p[0]   # anchor end to text end
        w = b_ - a_
        return float((w[0] * (v[1] - a_[1]) - w[1] * (v[0] - a_[0])) / np.hypot(*w))   # > 0: the vertex left of a->b
    lo, hi = float(t.xyann[1]) - 40.0, float(t.xyann[1])   # the leader below the vertex at lo, above at hi
    for _ in range(60):
        m = (lo + hi) / 2
        if dist(m) > -d:   # the vertex nearer than d below the line, or above it: raise the text
            lo = m
        else:
            hi = m
    dist((lo + hi) / 2)
    sel = _np_select(_np_issues(c, "detail_d"), "n2", "collet", NP_S4_FIG1)
    return _res("K4", bool(sel), sc._summ(sel) if sel else "no K4 n2 firing on collet", len(sel))


def k4np_b_n2_s4():
    """K4 (n2) B: S4 figure 1. 1.5 (d) P6e re-plant: the S4 r2 core stop leader near the spigot corner is gone (core_seat
    is labelled in detail D at r3); planted: the collet leader in detail D passing 0.25 mm on paper from the receiver
    vertex (67.29, 100.00)."""
    return plant_n2_s4(0.25)


def k4np_b_n3_s4():
    """K4 (n3) B: S4 r2 figure 1: the "spigot OD 160" leader runs inside the base plate along its faces."""
    return _np_b("s4", "n3", "receiver_spigot", pose=NP_S4_FIG1, axes="section")


def k4np_b_n3_s3():
    """K4 (n3) B: S3 r9: the "S3-2 span" (span_lt) leader runs inside the top-end block along its top face."""
    return _np_b("s3", "n3", NP_S3_SPAN_ROW, axes="section")


def k4np_b_o_s3():
    """K4 (o) B, section view: S3 r9 with motor23_c raised above the leaders (zorder 200, the plant): the "compression per
    screw" (load_comp_c) leader runs under it. (The drawing of record draws the leaders above motor23_c and pinion_c: the
    gate's F1 loss of the leader over their grey fills is a contrast loss, not an occlusion; dry run, step 0 file.)"""
    c = _live_draw("s3")
    ax = sc.real_figure(next(iter(c.figs.values()))).axes[0]
    for a in sc.tagged(ax).get("motor23_c", []):
        a.set_zorder(200)
    sel = _np_select(_np_issues(c, "section"), "o", NP_S3_COMP_ROW)
    return _res("K4", bool(sel), sc._summ(sel) if sel else "no K4 o firing on load_comp_c", len(sel))


def k4np_b_p_s1():
    """K4 (p) B: S1 r10 load: the "tube OD" leader ends 0.68 mm off the tube (the 2 pt shrink) and 0.21 mm from the
    keep-out line (two issues)."""
    return _np_b("s1", "p", "drill_tube", pose="load")


def _mirror_routes(c, axes):
    """Routes moved for a Z (the S4 gate fix: each leader from the u > 0 instance of its part): a label whose anchor lies at
    u < 0 and whose text stands at u > 0 is re-anchored at its mirror point when that point is on its own ink."""
    for aid, cc in _axes_ctxs(c):
        if aid != axes:
            continue
        for fig in cc.figs.values():
            ax = fig.axes[0]
            for t in ax.texts:
                g = t.get_gid() or ""
                if not g.startswith("label:") or getattr(t, "xyann", None) is None:
                    continue
                x, z = float(t.xy[0]), float(t.xy[1])
                tx = float(t.xyann[0])
                if x * tx >= 0:
                    continue
                ink = sc.ink_pieces(ax, g[6:])
                if sc.ink_distance((-x, z), ink) <= sc.TOL_Z:
                    t.xy = (-x, z)   # the anchor moved to the mirror instance on the text's side
                    continue
                pts = []   # an asymmetric sub-artist (slit ticks): the nearest own-ink point on the text's side
                for poly, closed in ink:
                    ring = list(poly) + ([poly[0]] if closed else [])
                    for i in range(len(ring) - 1):
                        for s_ in (0.0, 0.25, 0.5, 0.75, 1.0):
                            q = (ring[i][0] + (ring[i + 1][0] - ring[i][0]) * s_, ring[i][1] + (ring[i + 1][1] - ring[i][1]) * s_)
                            if q[0] * tx > 0:
                                pts.append(q)
                if pts:
                    t.xy = min(pts, key=lambda q: (q[0] + x) ** 2 + (q[1] - z) ** 2)
    return c


def k4np_z_n1():
    """K4 (n1) Z: S4 drawn by the live script with the remedy (shrinkA = shrinkB = 0) and the u > 0 routes (_mirror_routes):
    no leader crosses u = 0 in either figure."""
    c = _mirror_routes(_live_draw("s4", remedy=True), "section")
    iss = _np_select(_np_issues(c, "section"), "n1")
    return _res("K4", bool(iss), sc._summ(iss) if iss else "remedied live S4, u > 0 routes: no K4 n1 firing", len(iss))


NP_S4_N2_TRUE = ("core_seat", "washer")   # 1.5 P0F: the two carrier leaders that touch a corner at 1.0 mm (P0D crops)


def k4np_z_n2():
    """K4 (n2) Z: S4 figure 1 (carrier) drawn with the remedy, the two leaders the P0D crops read as touching a corner
    (core stop 0.56 mm, washer 0.73 mm: true firings at 1.0 mm, P0D FIX N2-1) removed: no other leader within 1.0 mm of
    another row's drawn vertex."""
    c = _live_draw("s4", remedy=True)
    for aid, cc in _axes_ctxs(c):
        for pose, fig in cc.figs.items():
            if pose != NP_S4_FIG1:
                continue
            for t in list(fig.axes[0].texts):
                if (t.get_gid() or "") in tuple("label:" + r for r in NP_S4_N2_TRUE):
                    t.remove()
    iss = _np_select(_np_issues(c, "section"), "n2", pose=NP_S4_FIG1)
    return _res("K4", bool(iss), sc._summ(iss) if iss else "remedied live S4 carrier: no K4 n2 firing", len(iss))


def k4np_z_o():
    """K4 (o) Z: S4 drawn with the remedy, both figures: no leader under a fill that renders above it."""
    iss = _np_select(_np_issues(_live_draw("s4", remedy=True), "section"), "o")
    return _res("K4", bool(iss), sc._summ(iss) if iss else "remedied live S4: no K4 o firing", len(iss))


def k4np_z_inset():
    """K4 (n3), (p) Z: the S3 inset plan Axes drawn with the remedy: no leader inside another part along its edges, every
    leader end on its part and clear of other rows' lines (p fires 3 times there with the 2 pt shrink)."""
    all_ = _np_issues(_live_draw("s3", remedy=True), "inset_plan")
    iss = _np_select(all_, "n3") + _np_select(all_, "p")
    return _res("K4", bool(iss), sc._summ(iss) if iss else "remedied live S3 inset_plan: no K4 n3 or p firing", len(iss))


# Rows and poses read from the dry run (step 0 file, section 3)
NP_S4_FIG1 = "carrier"
NP_S3_SPAN_ROW = "span_lt"
NP_S3_COMP_ROW = "load_comp_c"


def _plan(case):
    """A planted plan figure (view plan_xy, equal aspect): plate (square 0..200, filled), boss (circle r 20 at 100, 100)
    labelled with a leader from (260, 190) to the boss rim at 45 deg, end gap 0 (the remedy). case plants one defect."""
    import math
    from matplotlib.patches import Circle, Rectangle
    fig, ax = sc.setup_figure("plan_xy", "planted plan figure")
    ax.set_xlim(-20, 320)
    ax.set_ylim(-20, 320)
    sc.draw("plate", Rectangle((0, 0), 200, 200, fill=True, facecolor="0.9", edgecolor="k", zorder=1), ax)
    sc.draw("boss", Circle((100, 100), 20, fill=False, edgecolor="k", zorder=2), ax)
    sc.draw("block", Rectangle((40, 150), 30, 30, fill=False, edgecolor="k", zorder=2), ax)
    anc = (100 + 20 * math.cos(math.radians(45)), 100 + 20 * math.sin(math.radians(45)))
    txt = (260.0, 230.0)
    shrink = {"shrinkA": 0, "shrinkB": 0}
    if case == "p":
        shrink = {}
    if case == "n2":   # a corner of another row 0.5 mm-paper short of the leader: a small square whose corner touches it
        dx, dy = txt[0] - anc[0], txt[1] - anc[1]
        L = math.hypot(dx, dy)
        m = (anc[0] + dx * 0.5 - dy / L * 0.3, anc[1] + dy * 0.5 + dx / L * 0.3)   # 0.3 data mm off the line
        sc.draw("tab", Rectangle((m[0] - 8, m[1]), 8, 8, fill=False, edgecolor="k", zorder=2), ax)   # corner m, square away
    if case == "n3":   # the text moved so the leader runs along the plate inside it, parallel to its top edge, 4 data mm
        anc = (100.0, 196.0)   # below it (1.5 P0F: inside the 8.0 mm band of P0D FIX N3-1; was 80 data mm, y 120)
        txt = (260.0, 196.0 + 1e-6)
        sc.draw("boss", Rectangle((90, 186), 20, 10, fill=False, edgecolor="k", zorder=2), ax)
    if case == "o":
        sc.draw("cover", Rectangle((150, 140), 40, 40, fill=True, facecolor="0.5", edgecolor="k", zorder=200), ax)
    if case == "n1":   # the same figure; n1 judges section views only
        txt = (-15.0, 130.0)
    a = ax.annotate("boss 40", xy=anc, xytext=txt, fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER, annotation_clip=False,
                    ha="center", va="center",   # the leader leaves the text centre: it lies on the xytext-to-xy line
                    arrowprops={"arrowstyle": "-", "linewidth": 0.5, **shrink})
    a.set_gid("label:boss")
    fig.canvas.draw()
    c = sc.Ctx(P=None, spec={"view": "plan_xy", "features": []}, figs={"plan": fig}, view="plan_xy",
               script_paths=[HERE / "step15_fixtures.py"])
    c.leader_drawn = True
    return c


def _plan_np(case, clause):
    c = _plan(case)
    iss = sc.k4_np(c)[0]
    sel = _np_select(iss, clause) if clause else iss
    return _res("K4", bool(sel), sc._summ(sel) if sel else f"no K4 {clause or '(n) to (p)'} firing", len(sel))


def k4np_z_plan():
    """K4 (n) to (p) Z: the planted clean plan figure (leader oblique at 45 deg to the boss rim, end gap 0): no firing."""
    return _plan_np("clean", None)


def k4np_z_plan_n1():
    """K4 (n1) Z, plan view: a leader crossing x = 0 in a plan figure is not judged (n1 reads section views)."""
    return _plan_np("n1", "n1")


def k4np_b_n2_plan():
    """K4 (n2) B, plan view: a corner of row tab 0.3 data mm off the leader."""
    return _plan_np("n2", "n2")


def k4np_b_n3_plan():
    """K4 (n3) B, plan view: the leader runs horizontally inside the plate, parallel to its top edge."""
    return _plan_np("n3", "n3")


def k4np_b_o_plan():
    """K4 (o) B, plan view: a filled square of row cover at zorder 200 over the leader."""
    return _plan_np("o", "o")


def k4np_b_p_plan():
    """K4 (p) B, plan view: the leader drawn with matplotlib's default 2 pt shrink: its end 0.7 mm off the boss."""
    return _plan_np("p", "p")


def _np_z(s, clause, axes="main"):
    iss = _np_select(_np_issues(_live_draw(s, remedy=True), axes), clause)
    return _res("K4", bool(iss), sc._summ(iss) if iss else f"remedied live {s}: no K4 {clause} firing", len(iss))


def k4np_premise_z():
    """K4 premise Z (rule h): the live S4 drawing: every leader is an annotation K4 reads."""
    c = _live_draw("s4")
    iss = []
    for _, cc in _axes_ctxs(c):
        iss += sc.leader_premise_issues(cc)
    return _res("K4", bool(iss), sc._summ(iss) if iss else "every label leader an annotation", len(iss))


def k4np_premise_b():
    """K4 premise B (rule h): the live S4 drawing plus a leader drawn as a bare Line2D (gid label:core_stop_bare)."""
    from matplotlib.lines import Line2D
    c = _live_draw("s4")
    fig = sc.real_figure(next(iter(c.figs.values())))
    ax = fig.axes[0]
    ln = Line2D([0, 50], [100, 150])
    ln.set_gid("label:core_stop_bare")
    ax.add_line(ln)
    iss = []
    for _, cc in _axes_ctxs(c):
        iss += sc.leader_premise_issues(cc)
    return _res("K4", bool(iss), sc._summ(iss) if iss else "no premise issue", len(iss))


def k4np_exempt_z():
    """K4 exemption Z: the live S4 drawing judged as s4_checks_r2.json: (n) to (p) exempt by record name, no issue."""
    c = _live_draw("s4")
    iss = _np_issues(c, axes=None, record="s4_checks_r2.json")
    return _res("K4", bool(iss), sc._summ(iss) if iss else "s4_checks_r2.json: exempt, accepted before K4 (n) to (p)", len(iss))


def k4np_exempt_b():
    """K4 exemption B: the same drawing judged as s4_checks_r3.json (a later revision of an exempt sketch): not covered."""
    c = _live_draw("s4")
    iss = _np_issues(c, axes=None, record="s4_checks_r3.json")
    return _res("K4", bool(iss), f"s4_checks_r3.json not exempt: {len(iss)} K4 (n) to (p) issue(s) judged" if iss else "exempt", 1 if iss else 0)
