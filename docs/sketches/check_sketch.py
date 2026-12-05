"""Run the sketch checks (contributor gameplan (sean) detail 1.0, line 124).

  check_sketch.py sN [--rev k]     K1 to K9 plus checks_sN.py, X1 and RPT on the sketch (rev 0: stubs/sN_stub.py);
                                   writes wip/sN_checks_r<k>.json and wip/sN_summary_r<k>.md (with a Reported items table
                                   when the spec declares reported_items).
  check_sketch.py --accept sN --rev k --note "<Design Notes ref>"
                                   flags the revision accepted (accepted, accepted_note, accepted_at), copies its wip/
                                   outputs up to docs/sketches/ with SHA-256 equality, marks earlier accepted records of
                                   the sketch superseded_by k. Refused (exit 1) when the record is absent, a check is not
                                   pass (RPT included; a record without an RPT row), the note is empty, or a PNG of the same name in docs/sketches/ differs in pixels.
                                   1.5 step 0 R4: refused when a file of the sketch's declared record set (checks_sN.py
                                   RECORD_SET; S1: s1_mass_report_r<k>.json) is absent at rev k, or when the sketch declares
                                   none and a downstream deps entry names a side file of it. R5: the wip/ controls results
                                   are read and copied only when their harness_sha256 equals the live tree's; otherwise
                                   "controls record not current" and nothing copied.
  check_sketch.py --stale          recorded key values of the latest accepted, unsuperseded record per sketch (docs/sketches/)
                                   against live params and overlay; then the deps branch (1.4 step 0 R2): each such record's
                                   spec, script and spec_read SHA-256 and its certifier records (latest accepted, recorded
                                   file name, recorded SHA-256, and each certifier file's SHA-256); a record without deps
                                   reads the deps its deps_exempt.json entry carries, and fails without one (1.4 P0f). Exit
                                   1 on any difference (--include-unaccepted also checks the unaccepted records in wip/ by key).
  check_sketch.py --controls [--jobs N] [--only ids] [--fast]
                                   every entry of fixtures/manifest.yaml against its expected result, in N spawn worker
                                   processes (default min(cpu_count - 2, 12); rows in manifest order, per-control results
                                   equal to --jobs 1; submitted longest first by the last run's seconds); writes
                                   wip/fixtures/controls_results.json (each row with its seconds). --only (comma-separated
                                   id globs or check ids) or --fast (the fast tier, fixtures/fast.yaml) runs a subset to
                                   wip/fixtures/controls_results_partial_<UTC stamp>_<pid>_<token>.json (one name per run,
                                   1.5 (c) P5f2 NEW 3), "PARTIAL, not a record": never read by
                                   control_tally() or --accept. --manifest runs another manifest and writes its results
                                   beside it (runner controls).
                                   1.5 step 0: one temporary root per run (TMP of every worker; each control's tempfile
                                   root a folder under it, entries left there reported "temp left by <id>" and removed; R3);
                                   a disk drawing cache under it, one build per key per run, prebuild tasks first on a
                                   record run, a patched module bypasses it (R1 b1; --no-draw-cache turns it off); rows
                                   carry reads (file, SHA-256, import-time reads included), build_seconds and temp_left;
                                   submission ordered by seconds minus build_seconds (b3); a control that opens a file of the
                                   live record set fails unless its entry carries reads_live: <reason> (R5); the results
                                   carry harness_sha256 (R5).
  check_sketch.py --controls --changed [FILE ...]
                                   the selector (P0S-a section 5): controls whose recorded reads hold a FILE given, or (no
                                   FILE) whose recorded reads changed, plus unrecorded controls and the fast tier; PARTIAL;
                                   exit 1 without a readable full results file, 2 for a FILE outside the project root.
  check_sketch.py --m1-controls --out <dir> --key <path>
                                   the M1 reviewer control figures as m1c_<token>.png (fresh tokens) into an empty <dir>:
                                   1.5 step 0 R6, n from {4, 5, 6}, each figure's kind and verdict drawn independently
                                   (redrawn without a side, a plan, a pass and a fail); the key {n, counts, figures: token,
                                   role, criterion, expected verdict} to <path>; refused when <dir>
                                   is not empty or <path> lies inside the project root or inside <dir>, tested by file
                                   identity and by the spelling-free path (1.4 step 0 R3; P0f, SW P0S FIX 5); figures
                                   written in a shuffled order.
  check_sketch.py --baseline sN    assembles wip/baseline_red.json: run 1 from controls_results.json (wip/ first), run 2
                                   for sN from sN_checks_r0.json (wip/ first, else docs/sketches/); prior records kept.
Output rule (sketch_loader docstring, Design Notes 26 decision 1): every output goes to wip/; only --accept writes to
docs/sketches/. Options --params and --overlay point the loader at other files; --docs-dir and --wip-dir point --accept
and --stale at other directories (temporary copies for the H1 controls).
Exit 0 when every result matches its expectation (controls), or every check passes (sN), else 1.
"""
import os
import sys

# 1.5 step 0 R5 / selector (P0S-a section 5): every file open of this process is logged from here on (audit "open"
# events), so a worker's import-time reads (module sources, module-level loads such as DEPS_EXEMPT) are recorded before
# its first control. Entries are raw path arguments; control_row resolves and filters them.
_OPEN_LOG = []
_OPEN_STATE = {"marks": None}
_IMPORT_LOADS = []   # opens of live-record names made while a module was being imported (module-level loads)
_LIVE_NAME = None    # set below once re is imported: the LIVE_RECORD_RE match on a basename


def _during_import():
    f = sys._getframe(2)
    while f is not None:
        if f.f_code.co_filename.startswith("<frozen importlib"):
            return True
        f = f.f_back
    return False


def _open_audit(event, args):
    if getattr(sys, "_cutjig_hashing", 0):   # the runner hashing recorded reads (any copy of this module) is no read
        return
    if event == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
        a = args[0]
        if _LIVE_NAME is not None:
            try:
                nm = os.path.basename(os.fsdecode(a))
            except (TypeError, ValueError):
                nm = ""
            if _LIVE_NAME(nm) and _during_import():
                _IMPORT_LOADS.append(a)
                return
        _OPEN_LOG.append(a)


sys.addaudithook(_open_audit)

import argparse  # noqa: E402
import datetime  # noqa: E402
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import traceback  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import WIP, Params, find_output, load_spec, load_yaml, output_path  # noqa: E402

K_ALL = ["K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8", "K9"]
K_BY_SKETCH = {"s5": ["K1", "K2", "K3", "K4", "K9"]}
# Per-sketch tables (H3). A sketch's checks_sN.py may define STUB_EXPECT, STUB_CAUSE and SOURCES (each for that sketch
# only); they take precedence over the entries here, so S2 to S6 add theirs at step (c) without editing baseline().
_ABS_K = ("absent", "red (absent, fail-closed; content evidence run 1)")
_ABS_S = ("absent", "red (absent, fail-closed; content evidence run 1, S1-x B fixtures 1.1 (c))")
K_SOURCES = {
    "K1": "gameplan l.134; LLM-PLM 8.4.2; design freedom rule (P23)", "K2": "gameplan l.135; Design Notes 6",
    "K3": "gameplan l.136; LLM-PLM 8.4.2", "K4": "gameplan l.137; LLM-PLM 8.4.2",
    "K5": "gameplan l.138; LLM-PLM 8.4.1", "K6": "gameplan l.139 as replaced by Design Notes 17 (frame ruling)",
    "K7": "gameplan l.140; LLM-PLM 7.4; g_min seeds l.144-149 ASSUMED", "K8": "gameplan l.141; ASSEMBLY.md Coordinate frame",
    "K9": "gameplan l.142",
    "X1": "Loftsman 1.2 (b) section 2 and re-check ruling 5 (shared-row premise of the S1/S2 footprint identity)",
    "RPT": "1.3 open O10; Step 1.2 gate D3; gameplan detail 1.3 Reported (spec reported_items)",
    "SYM": "Loftsman 1.3 (b) R1 and (b) sign-off (screw-set symmetry premise of S3-3); 1.3 P4",
    "ALLOC": "STOP S5-0 item 4 (Design Note 53 (4)); gameplan detail 1.6 Record interface; allocation hook 1.6 (c)",
}
SKETCH_TABLES = {
    "s1": {
        "STUB_EXPECT": {"guard": ["K1", "K2", "K3", "K5", "X1"],
                        "red": ["K4", "K6", "K7", "K8", "K9", "S1-1", "S1-2", "S1-3", "S1-4", "S1-5a", "S1-5b", "S1-6", "S1-7", "S1-8"]},
        "STUB_CAUSE": {"K6": _ABS_K, "K7": _ABS_K, "K8": _ABS_K,
                       **{k: _ABS_S for k in ("S1-1", "S1-2", "S1-3", "S1-4", "S1-5a", "S1-5b", "S1-6", "S1-7", "S1-8")}},
        "SOURCES": {
            "S1-1": "travel DECLARED [CP §15], [DN23]; advance DERIVED", "S1-2": "[DN23] (U13 re-derive, option R, Design Notes 22); park ASSUMED",
            "S1-7": "G2 (Design Notes 21); advance DERIVED; collet.core_stop_z ASSUMED",
            "S1-3": "core.length_install DECLARED; clearance ASSUMED", "S1-4": "overlay jackscrew.* ASSUMED",
            "S1-5a": "stop.g_stop reuse ASSUMED; bore ceiling ASSUMED (Q2e, Design Notes 19)",
            "S1-5b": "10 mm ASSUMED; wingnut.sweep_clear_radius DERIVED", "S1-6": "overlay jackscrew.angle, spacing DECLARED [DN23]",
            "S1-8": "Design Note 46 addendum 2 (h); Design Note 47 addendum (d); descent.pad_coplanar_tol 0.05 ASSUMED (Designer 2.R R0)",
        },
    },
}


def k_checks(s):
    """K checks run on sketch s: checks_sN.py's K_CHECKS when it defines one (S3 on), else K_BY_SKETCH, else K1 to K9."""
    p = HERE / f"checks_{s}.py"
    if p.is_file():
        mod = load_module(p, f"checks_{s}")
        if hasattr(mod, "K_CHECKS"):
            return list(mod.K_CHECKS)
    return K_BY_SKETCH.get(s, K_ALL)


# ---------------------------------------------------------------- RPT reported items (1.3 step 0 R3, O10, Step 1.2 gate D3)

# Records accepted before the RPT rule: their specs declare no reported_items; RPT reads exempt by record name (as K4's
# figure-note exemption reads by sketch id). A record of any other name whose spec declares no reported_items fails.
RPT_EXEMPT = {"s1_checks_r7.json": "S1 r7 accepted 2026-11-25 (Design Notes 13)",
              "s2_checks_r5.json": "S2 r5 accepted 2026-11-25 (Design Notes 13)"}
RPT_FIELDS = ("id", "text", "source", "needs_drawing")


def rpt_check(spec, items, rec_name, rev):
    """RPT: every id in the spec's reported_items has a value in items ({id: {value, basis, tag}}, from checks_sN.py
    reported(ctx)["items"]). A declared id with no value (absent or None) fails; on rev 0 the cause is "absent" when every
    missing item has needs_drawing: true, else "content". A spec with no reported_items fails unless the record name is
    in RPT_EXEMPT. Malformed entries (missing field, duplicate id) are spec errors."""
    decl = spec.get("reported_items")
    if not decl:
        if rec_name in RPT_EXEMPT:
            return {"id": "RPT", "result": "pass", "reason": f"not declared, exempt (accepted before RPT): {rec_name}, {RPT_EXEMPT[rec_name]}",
                    "measured": 0, "threshold": 0, "n_issues": 0, "cause": None, "exempt": True}
        return {"id": "RPT", "result": "fail", "reason": f"spec declares no reported_items ({rec_name} is not a record accepted before RPT)",
                "measured": 1, "threshold": 0, "n_issues": 1, "cause": "content"}
    items = items or {}
    issues, missing, seen = [], [], set()
    for it in decl:
        miss = [f for f in RPT_FIELDS if not isinstance(it, dict) or f not in it]
        iid = it.get("id") if isinstance(it, dict) else None
        if miss:
            issues.append(f"reported_items {iid!r}: spec error, missing {miss}")
            continue
        if iid in seen:
            issues.append(f"reported_items {iid}: spec error, duplicate id")
            continue
        seen.add(iid)
        v = items.get(iid)
        if not isinstance(v, dict) or v.get("value") is None:
            missing.append(it)
            issues.append(f"reported item {iid} ({it['text']}): no value" + (" (needs drawing)" if it["needs_drawing"] else ""))
    absent = rev == 0 and missing and len(missing) == len(issues) and all(m["needs_drawing"] for m in missing)
    ok = not issues
    cause = None if ok else ("absent" if absent else "content")
    return {"id": "RPT", "result": "pass" if ok else "fail",   # the reason states the cause field (SW P0S FIX 3)
            "reason": f"{len(decl)} reported item(s) declared, every one has a value" if ok else sc._summ(issues) + f"; cause {cause}",
            "measured": len(issues), "threshold": 0, "n_issues": len(issues), "cause": cause}


def sketch_table(s, name):
    """STUB_EXPECT, STUB_CAUSE or SOURCES for sketch s: checks_sN.py's attribute when it defines one, else SKETCH_TABLES."""
    p = HERE / f"checks_{s}.py"
    if p.is_file():
        mod = load_module(p, f"checks_{s}")
        if hasattr(mod, name):
            return getattr(mod, name)
    return SKETCH_TABLES.get(s, {}).get(name, {})


def source_of(s, cid):
    return K_SOURCES.get(cid) or sketch_table(s, "SOURCES").get(cid, "")


# ---------------------------------------------------------------- X1 shared-row lint (1.2 (c), Loftsman 1.2 (b))

X1_FIELDS = ("place", "z_rule", "plan_poly")
X1_EXEMPT_FIELD = "place"   # 1.3 P4 (Loftsman (b) sign-off): x1_exempt skips this field only


def x1_exemptions(specs):
    """Rows carrying x1_exempt in any spec: [(spec name, row id, reason)] (--accept refuses while any remains)."""
    out = []
    for name, spec in specs.items():
        for row in spec.get("features", []):
            ex = row.get("x1_exempt")
            if ex:
                out.append((name, row["id"], ex.get("reason") if isinstance(ex, dict) else str(ex)))
    return out


def specs_in(d):
    return {p.stem.replace("_spec", ""): load_spec(p) for p in sorted(Path(d).glob("s*_spec.yaml"))}


# ---------------------------------------------------------------- SYM screw-set symmetry lint (1.3 P4, Loftsman (b) sign-off)

SYM_FAMILIES = ("anchor", "anchor_locknut", "screw", "nut", "nut_housing")
SYM_FIELDS = ("z_rule", "place")   # P5f (Loftsman F4 ruling): keys not compared
SYM_INDEX = {"a": 1, "b": 0, "c": 2}   # jackscrew.angle index per screw letter (S1, S2, S3 specs)
_ANGLE_IX = re.compile(r"(jackscrew\.angle)\[\s*\d+\s*\]")


def _sym_norm(v):
    """A field with every jackscrew.angle[<n>] written jackscrew.angle[i] (the angle index swapped) and whitespace
    normalised."""
    v = _x1_norm(v)
    if isinstance(v, str):
        return _ANGLE_IX.sub(r"\1[i]", v)
    if isinstance(v, dict):
        return {k: _sym_norm(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_sym_norm(x) for x in v]
    return v


_DOTTED = re.compile(r"(?<![A-Za-z0-9_.])([a-z_][a-z0-9_]*\.[a-z0-9_.]+)")


def sym_keys_premise(spec, keys_read):
    """SYM-P (P5f, Loftsman F4 ruling): premise of comparing SYM rows on z_rule and place only. Every dotted key that
    the place or z_rule of a SYM-family row references is in the record's keys_read (spec_keys plus every key
    check_stack read), so a key change reaches the record whatever a row's keys list says."""
    keys = set(keys_read)
    miss = []
    for row in spec.get("features", []):
        if not any(row["id"].startswith(f + "_") and row["id"][len(f) + 1:] in SYM_INDEX for f in SYM_FAMILIES):
            continue
        txt = json.dumps([row.get("place"), row.get("z_rule")])
        for k in sorted(set(_DOTTED.findall(txt))):
            k = k.rstrip(".")
            if k not in keys:
                miss.append(f"{row['id']}: {k}")
    return {"id": "SYM-P", "result": "pass" if not miss else "fail",
            "reason": ("keys_read lacks keys read by SYM rows: " + sc._summ(miss)) if miss else "keys_read covers every key read by place and z_rule of the SYM rows",
            "measured": len(miss), "threshold": 0, "n_issues": len(miss), "cause": None if not miss else "content"}


def sym_lint(specs=None):
    """Premise of S3-3's certification of the a, b screw-set pairs from screw c (Loftsman 1.3 (b) R1 and (b) sign-off):
    in every spec, the anchor, anchor_locknut, screw, nut and nut_housing rows of a and b equal the c row (or, where the
    spec has no c row, each other) in z_rule and place once the angle index is swapped (keys not compared: Loftsman
    1.3 (c) P5L F4 ruling; their premise is SYM-P, keys_read covers every key place and z_rule read); each row's theta
    names its own angle index (a 1, b 0, c 2); no row of those families carries x1_exempt."""
    if specs is None:
        specs = specs_in(HERE)
    issues, n = [], 0
    for name, spec in sorted(specs.items()):
        rows = {r["id"]: r for r in spec.get("features", [])}
        for fam in SYM_FAMILIES:
            have = {l: rows[f"{fam}_{l}"] for l in "abc" if f"{fam}_{l}" in rows}
            for l, r in have.items():
                if r.get("x1_exempt"):
                    issues.append(f"{name} {fam}_{l}: x1_exempt on a symmetry row (exemptions certify nothing)")
                th = str((r.get("place") or {}).get("theta", ""))
                m = re.search(r"jackscrew\.angle\[\s*(\d+)\s*\]", th)
                if r.get("place") and (not m or int(m.group(1)) != SYM_INDEX[l]):
                    issues.append(f"{name} {fam}_{l}: place theta {th!r}, needs jackscrew.angle[{SYM_INDEX[l]}]")
            if len(have) < 2:
                continue
            ref_l = "c" if "c" in have else sorted(have)[0]
            for l, r in sorted(have.items()):
                if l == ref_l:
                    continue
                n += 1
                for fld in SYM_FIELDS:
                    a, b = _sym_norm(have[ref_l].get(fld)), _sym_norm(r.get(fld))
                    if fld == "keys":
                        a, b = sorted(a or []), sorted(b or [])
                    if json.dumps(a, sort_keys=True) != json.dumps(b, sort_keys=True):
                        d = ""
                        if fld == "keys":
                            d = f" (only {fam}_{ref_l}: {sorted(set(a) - set(b))}; only {fam}_{l}: {sorted(set(b) - set(a))})"
                        issues.append(f"{name} {fam}_{l} {fld} differs from {fam}_{ref_l}{d}")
    msg = f"{n} row pair(s) compared on {', '.join(SYM_FIELDS)} in {len(specs)} spec(s)"
    return {"id": "SYM", "result": "pass" if not issues else "fail", "reason": (sc._summ(issues) + "; " + msg) if issues else msg,
            "measured": len(issues), "threshold": 0, "n_issues": len(issues), "cause": None if not issues else "content", "issues": issues}


def _x1_norm(v):
    if isinstance(v, str):
        return " ".join(v.split())
    if isinstance(v, dict):
        return {str(k): _x1_norm(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_x1_norm(x) for x in v]
    return v


def x1_lint(specs=None):
    """Premise of the S1/S2 footprint identity (Loftsman 1.2 (b) section 2): for every row id present in two or more
    specs, the place, z_rule and plan_poly expressions are equal after whitespace normalisation, so one check_stack
    evaluation gives one footprint and one z band in every sketch. A field present in one spec only is skipped and
    listed; a row carrying x1_exempt: {reason} in any spec skips the place field only and is listed (1.3 P4, Loftsman (b)
    sign-off: z_rule and plan_poly are compared on an exempt row; --accept refuses while any exemption remains). specs:
    {name: spec} (default: every s*_spec.yaml beside this file)."""
    if specs is None:
        specs = {p.stem.replace("_spec", ""): load_spec(p) for p in sorted(HERE.glob("s*_spec.yaml"))}
    by_id = {}
    for name, spec in specs.items():
        for row in spec.get("features", []):
            by_id.setdefault(row["id"], []).append((name, row))
    issues, skipped, exempt, n = [], [], [], 0
    st_n, st_one = 0, []
    for fid, occ in sorted(by_id.items()):
        if len(occ) < 2:
            continue
        n += 1
        ex = next((r.get("x1_exempt") for _, r in occ if r.get("x1_exempt")), None)
        if ex:
            exempt.append(f"{fid} place ({ex.get('reason') if isinstance(ex, dict) else ex})")
        for fld in X1_FIELDS:
            if ex and fld == X1_EXEMPT_FIELD:
                continue
            have = [(nm, r[fld]) for nm, r in occ if r.get(fld) is not None]
            if not have:
                continue
            if len(have) < len(occ):
                skipped.append(f"{fid} {fld} (only in {', '.join(nm for nm, _ in have)})")
                continue
            ref_nm, ref = have[0][0], json.dumps(_x1_norm(have[0][1]), sort_keys=True)
            for nm, v in have[1:]:
                if json.dumps(_x1_norm(v), sort_keys=True) != ref:
                    sub = ""
                    if isinstance(have[0][1], dict) and isinstance(v, dict):
                        keys = sorted(k for k in set(have[0][1]) | set(v) if _x1_norm(have[0][1].get(k)) != _x1_norm(v.get(k)))
                        sub = "." + ",".join(keys)
                    issues.append(f"{fid} {fld}{sub}: {ref_nm} and {nm} differ")
        # 1.4 P4 (Loftsman P3b O2 (i); Sean STOP S4-A "X1 compares section"): section_true equal on every shared row that
        # carries it in two or more specs (revolve half-profile only; plane_cuts and sub-artists are per spec, O2 (iii)).
        st = [(nm, r["section_true"]) for nm, r in occ if r.get("section_true") is not None]
        # 1.4 P6 (Loftsman P3b O2 (ii)): presence. A shared row carrying section_true in one spec carries it in every spec
        # that draws the row in a side or section view (spec view in sc.SIDE_VIEWS, row in that figure's main Axes).
        # Premise of comparing the true section by equality (O2 (i)): equality over the specs that carry it says nothing
        # about a spec that draws the row from another section field.
        if st:
            have_st = [nm for nm, _ in st]
            for nm, r in occ:
                sp_ = specs[nm]
                if r.get("section_true") is None and sp_.get("view") in sc.SIDE_VIEWS and sc.main_axes_id(sp_.get("view")) in sc.row_axes(r, sc.main_axes_id(sp_.get("view"))):
                    issues.append(f"{fid} section_true: in {', '.join(have_st)}, absent in {nm}, which draws the row in {sp_.get('view')} (presence rule O2 (ii))")
        if len(st) >= 2:
            st_n += 1
            ref_nm, ref = st[0]
            for nm, v in st[1:]:
                if json.dumps(_x1_norm(v), sort_keys=True) != json.dumps(_x1_norm(ref), sort_keys=True):
                    keys = (sorted(k for k in set(ref) | set(v) if _x1_norm(ref.get(k)) != _x1_norm(v.get(k)))
                            if isinstance(ref, dict) and isinstance(v, dict) else [])
                    issues.append(f"{fid} section_true{'.' + ','.join(keys) if keys else ''}: {ref_nm} and {nm} differ")
        elif len(st) == 1:
            st_one.append(f"{fid} ({st[0][0]})")
    msg = f"{n} shared row(s) compared on {', '.join(X1_FIELDS)}; skipped {len(skipped)}: {', '.join(skipped) or 'none'}" + \
          (f"; exempt: {', '.join(exempt)}" if exempt else "") + \
          f"; section_true compared on {st_n} row(s); in one spec only (presence rule O2 (ii) holds where no other spec draws the row in a side or section view): {', '.join(st_one) or 'none'}"
    return {"id": "X1", "result": "pass" if not issues else "fail", "reason": (sc._summ(issues) + "; " + msg) if issues else msg,
            "measured": len(issues), "threshold": 0, "n_issues": len(issues), "cause": None if not issues else "content",
            "compared": n, "skipped": skipped}


TIMESTAMP = lambda: datetime.datetime.now().isoformat(timespec="seconds")  # noqa: E731
SKETCH_CHECK = re.compile(r"^S(\d+)-")   # S<n>-x routes to checks_s<n>.py (1.3 step 0 R4, O13)
_MODS = {}


def load_module(path, name=None):
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"missing file: {path}")
    key = str(path)
    if key not in _MODS:
        spec = importlib.util.spec_from_file_location(name or path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _MODS[key] = mod
    return _MODS[key]


def safe(fn, cid, *a):
    try:
        return fn(*a)
    except FileNotFoundError as e:
        return {"id": cid, "result": "error", "reason": f"missing file: {e}", "measured": None, "threshold": None}
    except Exception as e:  # noqa: BLE001
        return {"id": cid, "result": "error", "reason": f"{type(e).__name__}: {e}", "measured": None, "threshold": None,
                "trace": traceback.format_exc(limit=3)}


# ---------------------------------------------------------------- controls

def builders_module():
    """fixtures/builders.py as one module object per process (1.5 step 0 R1, P0S-a 6.1 (i)): registered as
    sys.modules["builders"] and ["fixture_builders"], so the fixture modules that `import builders` and run_control share
    one module, one _DRAW_CACHE."""
    key = str(HERE / "fixtures" / "builders.py")
    if key not in _MODS:
        fx = str(HERE / "fixtures")
        if fx not in sys.path:
            sys.path.insert(0, fx)
        if "builders" in sys.modules:
            _MODS[key] = sys.modules["builders"]
        else:
            spec = importlib.util.spec_from_file_location("builders", key)
            mod = importlib.util.module_from_spec(spec)
            sys.modules["builders"] = mod
            spec.loader.exec_module(mod)
            _MODS[key] = mod
        sys.modules.setdefault("fixture_builders", _MODS[key])
    return _MODS[key]


SCRIPT_MODULES = ("s1_side_poses", "s2_plan", "s3_jackscrew_section", "s4_base_section")


def run_control(entry):
    """One control, with the worker's import state restored after it (1.5 (c) P5f2, Software Engineer NEW 1): sys.path
    and the sys.modules entries of the four sketch scripts are snapshot before the control and put back after, so a
    control that runs a frozen or temporary tree (DEPS-Z4: fixtures/deps_tree/s2_plan.py inserts its folder at
    sys.path[0]) cannot bind a later control's script import to that copy. The snapshot is taken after builders_module(),
    whose first call puts fixtures/ on sys.path for the fixture modules' sibling imports."""
    builders_module()
    saved_path = list(sys.path)
    saved_mods = {n: sys.modules.get(n) for n in SCRIPT_MODULES}
    try:
        return _run_control(entry)
    finally:
        sys.path[:] = saved_path
        for n, m in saved_mods.items():
            if m is None:
                sys.modules.pop(n, None)
            else:
                sys.modules[n] = m


POC_OFF = False   # P9i-swe 3 (plant-only counting): True drops the base subtraction (POC-B)
POC_SEP = " § "
_POC_BASE = {}


def _poc_issues(res):
    if res.get("result") == "pass":
        return []
    return [i for part in str(res.get("reason", "")).split(" || ") for i in part.split(POC_SEP) if i]


def plant_only(res, bres):
    """P9i-swe 3: a B on a live drawing counts its plant only. Issues of the base drawing (the same builder, no plant;
    manifest field `base`) are removed from the control's issues by text (multiset); the reason and n_issues are the
    remainder's. The premise (the base is the plant's drawing less the plant) is the row's: a plant that re-lays the
    whole drawing keeps an absolute count (no base field)."""
    left = list(_poc_issues(bres))
    out = []
    for i in _poc_issues(res):
        if i in left:
            left.remove(i)
        else:
            out.append(i)
    r = dict(res)
    r["result"] = "fail" if out else "pass"
    r["reason"] = sc._summ(out) if out else f"plant-only: no issue beyond the base ({len(_poc_issues(bres))} base issue(s))"
    r["n_issues"] = len(out)
    r["base_issues"] = len(_poc_issues(bres))
    return r


def _run_control(entry):
    base = entry.get("base")
    if not base or POC_OFF:
        return _run_control1(entry)
    old = sc._summ
    sc._summ = lambda issues, n=6: POC_SEP.join(issues)
    try:
        res = _run_control1(entry)
        if base not in _POC_BASE:
            _POC_BASE[base] = _run_control1({**entry, "fixture": base, "base": None})
        bres = _POC_BASE[base]
    finally:
        sc._summ = old
    return plant_only(res, bres)


def _run_control1(entry):
    file, fn = entry["fixture"].split("::")
    bmod = builders_module()   # first, so a fixture module's `import builders` finds the registered module
    mod = bmod if file == "builders.py" else load_module(HERE / "fixtures" / file, Path(file).stem)
    built = getattr(mod, fn)()
    if isinstance(built, dict) and "result" in built:   # harness controls (H1, H5): the fixture returns a check result
        return {"states": [], "failing": 0, "measured": None, "threshold": None, **built}
    if entry["check"] == "ALL":
        ctx, extra = built
        res = [safe(sc.CHECKS[k], k, ctx) for k in K_ALL] + extra(ctx)
        return {"id": "ALL", "result": "error" if any(r["result"] == "error" for r in res) else "pass",
                "reason": " || ".join(f"{r['id']} {r['result']}" + (f" ({r.get('cause')})" if r["result"] == "fail" else "") for r in res),
                "measured": None, "threshold": None, "per_check": res}
    ctxs = built if isinstance(built, list) else [built]
    for c in ctxs:
        if entry.get("anchors"):
            c.anchors = entry["anchors"]
    m = SKETCH_CHECK.match(entry["check"])
    if m:   # sketch checks S<n>-x (1.1 (b), 1.2 (c); 1.3 step 0 R4): checks_s<n>.py, judged as K checks
        s = f"s{m.group(1)}"
        smod = load_module(HERE / f"checks_{s}.py", f"checks_{s}")
        fn = dict(smod.CHECKS)[entry["check"]]
        res = [smod._run(entry["check"], fn, c) for c in ctxs]
    else:
        res = [sc.CHECKS[entry["check"]](c) for c in ctxs]
    out = {"id": entry["check"], "result": "fail" if any(r["result"] != "pass" for r in res) else "pass",
           "reason": " || ".join(r["reason"] for r in res), "measured": [r["measured"] for r in res],
           "threshold": res[0]["threshold"], "states": [s for r in res for s in r.get("states", [])],
           "failing": sum(r.get("failing", 0) for r in res), "n_issues": sum(r.get("n_issues", 0) for r in res)}
    return out


def compare(entry, res):
    """Z: clean (and, for a state expectation, every tested pair in that state). B: fires, the reason carries every
    planted substring, and the issue count equals the planted count (default 1), so a B that fires for an extra or a
    different reason is a mismatch (SW-2). smoke: every check returns pass or fail, none error, none fail-closed on
    an absent part (SW-8)."""
    exp = entry["expected"]
    if res["result"] == "error":
        return False, "error"
    if exp == "runs":
        bad = [r["id"] for r in res["per_check"] if r["result"] == "error" or r.get("cause") == "absent"]
        return not bad, "runs" if not bad else f"error or absent in {bad}"
    observed = "clean" if res["result"] == "pass" else "fires"
    if exp == "clean":
        return observed == "clean", observed
    if exp == "fires":
        want_n = entry.get("planted", 1)
        missing = [s for s in entry.get("reason", []) if s not in res["reason"]]
        ok = observed == "fires" and not missing and res.get("n_issues") == want_n
        note = f" ({res.get('n_issues')} issue(s), planted {want_n})"
        if missing:
            note += f"; reason lacks {missing}"
        return ok, observed + note
    states = res.get("states", [])
    ok = observed == "clean" and bool(states) and all(s == exp for s in states)
    return ok, f"{observed}, states {states}"


CONTROLS_RESULTS = "fixtures/controls_results.json"   # path under wip/ (written) and under docs/sketches/ (committed copy)
CONTROLS_PARTIAL = "fixtures/controls_results_partial.json"   # --only runs (1.3 step 0, O9): never a record
FAST_LIST = HERE / "fixtures" / "fast.yaml"
MANIFEST = HERE / "fixtures" / "manifest.yaml"
# Per-control equality between --jobs 1 and --jobs N (1.3 step 0 R1 b) covers these row fields; "seconds" (wall time of
# the control in its worker) is excluded, as is the file timestamp.
CONTROL_EQ_FIELDS = ("id", "expected", "observed", "reason", "match")
# 1.5 step 0 R1 item 4 (P0S-a Corrections 3): temporary names normalised before row equality (H1-B5 temporary docs/ path,
# K1-B3 temporary script name); "reads", "seconds", "build_seconds", "temp_left" are outside CONTROL_EQ_FIELDS.
_EQ_TMP = re.compile(r"[A-Za-z]:[\\/][^,;'\"()\n]*[\\/]tmp[a-z0-9_]{8}(?=[\\/])")
_EQ_PID = re.compile(r"(s4_savefig_dpi)_\d+(\.py)")


def eq_norm(v):
    """A row field as compared for per-control equality between runs (temporary names normalised)."""
    return _EQ_PID.sub(r"\1\2", _EQ_TMP.sub("<TMP>", v)) if isinstance(v, str) else v


def row_diffs(a_rows, b_rows):
    """[(id, field, a, b)] over CONTROL_EQ_FIELDS (normalised by eq_norm) for two lists of control rows; an id present in
    one list only is a diff on field "id"."""
    ra, rb = {r["id"]: r for r in a_rows}, {r["id"]: r for r in b_rows}
    out = [(i, "id", i in ra, i in rb) for i in sorted(set(ra) ^ set(rb))]
    for i in [r["id"] for r in a_rows if r["id"] in rb]:
        for f in CONTROL_EQ_FIELDS:
            x, y = eq_norm(ra[i].get(f)), eq_norm(rb[i].get(f))
            if x != y:
                out.append((i, f, x, y))
    return out


def default_jobs():
    import os
    return max(1, min((os.cpu_count() or 1) - 2, 12))


PROJECT_ROOT = HERE.parent.parent   # docs/sketches/ -> project root (reads recorded relative to it)
RUN_TMP_ENV = "CUTJIG_RUN_TMP"       # 1.5 step 0 R3: the per-run temporary root (created and removed by controls())
DRAW_CACHE_ENV = "CUTJIG_DRAW_CACHE"  # 1.5 step 0 R1 b1 (ii): the disk drawing cache, under the run root
# 1.5 step 0 R5 (ORCH-B class 2): the live record set, top level of docs/sketches/ (the DEPS guard's set, step14_fixtures).
LIVE_RECORD_RE = re.compile(r"^(s\d+_checks_r\d+\.json|s\d+_mass_report_r\d+\.json|s\d+_summary_r\d+\.md|s\d+_visual_gate_r\d+\.md|"
                            r"s\d+_.*_r\d+\.png|deps_exempt\.json)$")
_LIVE_NAME = LIVE_RECORD_RE.match
_SHA_CACHE = {}


def _sha_cached(p):
    st = os.stat(p)
    k = (str(p), st.st_mtime_ns, st.st_size)
    if k not in _SHA_CACHE:
        sys._cutjig_hashing = getattr(sys, "_cutjig_hashing", 0) + 1
        try:
            _SHA_CACHE[k] = _sha(p)
        finally:
            sys._cutjig_hashing -= 1
    return _SHA_CACHE[k]


def _resolve_reads(raw, tmp_roots=()):
    """Raw open arguments -> sorted unique paths under the project root, wip/, __pycache__ and the temporary roots
    excluded."""
    out = set()
    root = str(PROJECT_ROOT).lower()
    tmps = [os.path.normcase(os.path.abspath(str(t))) for t in tmp_roots if t]
    for a in raw:
        try:
            p = os.path.normcase(os.path.abspath(os.fsdecode(a)))
        except (TypeError, ValueError):
            continue
        if not p.lower().startswith(root + os.sep) or "__pycache__" in p:
            continue
        if any(p.startswith(t + os.sep) or p == t for t in tmps):
            continue
        out.add(p)
    rel = []
    for p in sorted(out):
        q = Path(p)
        r = str(q.relative_to(PROJECT_ROOT) if q.is_absolute() else q).replace("\\", "/")
        if r.startswith("docs/sketches/wip/"):
            continue
        rel.append((r, q))
    return rel


def live_record_reads(paths):
    """Names of the live record set among resolved paths (top level of docs/sketches/, LIVE_RECORD_RE)."""
    return sorted({q.name for _, q in paths if q.parent == HERE and LIVE_RECORD_RE.match(q.name)})


def _ctl_tmp_name(cid):
    return re.sub(r"[^A-Za-z0-9_.-]", "_", cid) + f"_{os.getpid()}"


def control_row(e):
    """One manifest entry run and compared; the row as written to the results file, plus the printed line.
    1.5 step 0: the control runs with tempfile rooted at its own folder under the run root (R3; entries left there are
    counted in temp_left and removed); its file opens are recorded (reads: path relative to the project root and SHA-256,
    the worker's import-time reads included, selector P0S-a section 5); a control that opens a file of the live record set
    fails unless its manifest entry carries reads_live: <reason> (R5); build_seconds is the time inside drawing builds
    (b3)."""
    import tempfile
    import time
    t0 = time.perf_counter()
    if _OPEN_STATE["marks"] is None:   # import-time reads of this process: every open before its first control
        _OPEN_STATE["marks"] = list(_OPEN_LOG)
    del _OPEN_LOG[:]
    run_root = os.environ.get(RUN_TMP_ENV)
    ctl = None
    saved_tmp = (tempfile.tempdir, os.environ.get("TMP"), os.environ.get("TEMP"))
    if run_root and Path(run_root).is_dir():
        ctl = Path(run_root) / _ctl_tmp_name(e["id"])
        ctl.mkdir(exist_ok=True)
        tempfile.tempdir = str(ctl)
        os.environ["TMP"] = os.environ["TEMP"] = str(ctl)
    b0 = _build_seconds()
    try:
        res = safe(run_control, e["check"], e)
    finally:
        tempfile.tempdir = saved_tmp[0]
        for k, v in zip(("TMP", "TEMP"), saved_tmp[1:]):
            if v is not None:
                os.environ[k] = v
    build = round(_build_seconds() - b0, 3)
    raw = list(_OPEN_LOG)
    del _OPEN_LOG[:]
    tmp_roots = [run_root, str(ctl) if ctl else None]
    reads = _resolve_reads(raw, tmp_roots)
    # import-time reads, plus the source of every project module loaded in this process (a module another control
    # imported first is read by this one too): selection fails safe (selects more)
    srcs = [getattr(m, "__file__", None) for m in list(sys.modules.values())]
    imp = _resolve_reads(list(_OPEN_STATE["marks"]) + list(_IMPORT_LOADS) + [s for s in srcs if isinstance(s, str)] +
                         [k for k in list(_MODS)], tmp_roots)
    ok, observed = compare(e, res)
    live = live_record_reads(reads)
    if live and not e.get("reads_live"):
        ok = False
        observed = f"read the live record set without reads_live: {', '.join(live)}; " + observed
    row = {"id": e["id"], "check": e["check"], "control": e["control"], "expected": e["expected"],
           "observed": observed, "reason": res["reason"], "match": "yes" if ok else "no", "gameplan_line": e.get("gameplan_line"),
           "finding": e.get("finding")}
    if "per_check" in res:
        row["reported"] = [{k: r.get(k) for k in ("id", "result", "cause", "measured", "reason")} for r in res["per_check"]]
    if live:
        row["live_reads"] = live
    left = 0
    if ctl is not None:
        try:
            left = len(list(ctl.iterdir()))
        except OSError:
            left = 0
        shutil.rmtree(ctl, ignore_errors=True)
    row["temp_left"] = left
    seen, rr = set(), []
    for r, q in reads + imp:
        if r in seen:
            continue
        seen.add(r)
        try:
            rr.append({"path": r, "sha256": _sha_cached(q)})
        except OSError:
            rr.append({"path": r, "sha256": None})
    row["reads"] = sorted(rr, key=lambda x: x["path"])
    row["build_seconds"] = build
    row["seconds"] = round(time.perf_counter() - t0, 3)
    return row


def _build_seconds():
    m = sys.modules.get("builders")
    return float(getattr(m, "BUILD_SECONDS", [0.0])[0]) if m is not None else 0.0


def _control_task(item):   # worker entry (spawn start method: module-level, picklable)
    i, e = item
    if e.get("_prebuild"):   # b1 (iv): a drawing-cache prebuild task, no row
        return i, prebuild_task(e["_prebuild"])
    return i, control_row(e)


def _worker_init(run_root):
    """Pool initializer (R3): the run root is the worker's TMP, TEMP and tempfile root; the disk drawing cache sits under
    it (b1 ii)."""
    import tempfile
    if not run_root:
        return
    os.environ[RUN_TMP_ENV] = run_root
    os.environ["TMP"] = os.environ["TEMP"] = run_root
    os.environ[DRAW_CACHE_ENV] = str(Path(run_root) / "draw_cache")
    tempfile.tempdir = run_root


def prebuild_task(name):
    """b1 (iv): fill the disk drawing cache for key name (builders.prebuild); returns {prebuild, ok, seconds, reason}."""
    import tempfile
    import time
    t0 = time.perf_counter()
    if _OPEN_STATE["marks"] is None:
        _OPEN_STATE["marks"] = list(_OPEN_LOG)
    run_root = os.environ.get(RUN_TMP_ENV)
    ctl = Path(run_root) / _ctl_tmp_name("prebuild_" + name) if run_root else None
    saved = tempfile.tempdir
    try:
        if ctl:
            ctl.mkdir(exist_ok=True)
            tempfile.tempdir = str(ctl)
        builders_module().prebuild(name)
        ok, why = True, ""
    except Exception as x:  # noqa: BLE001
        ok, why = False, f"{type(x).__name__}: {x}"
        try:
            builders_module().prebuild_failed(name)
        except Exception:  # noqa: BLE001
            pass
    finally:
        tempfile.tempdir = saved
        if ctl:
            shutil.rmtree(ctl, ignore_errors=True)
    del _OPEN_LOG[:]
    return {"prebuild": name, "ok": ok, "reason": why, "seconds": round(time.perf_counter() - t0, 3)}


def select_controls(man, only):
    """--only: comma-separated tokens; an entry is kept when its id matches a token as an fnmatch glob or its check id
    equals a token."""
    import fnmatch
    toks = [t.strip() for t in str(only).split(",") if t.strip()]
    return [e for e in man if any(fnmatch.fnmatchcase(e["id"], t) or e["check"] == t for t in toks)]


def prior_seconds():
    """{control id: warm seconds} from the last full controls results (wip/ first, then the committed copy): seconds minus
    build_seconds (1.5 step 0 R1 b3; a row without build_seconds counts 0 build); {} when absent or unreadable. Used only
    to order pool submission (1.4 step 0 R1 e)."""
    p = find_output(CONTROLS_RESULTS)
    try:
        return {r["id"]: max(0.0, float(r.get("seconds") or 0) - float(r.get("build_seconds") or 0))
                for r in json.loads(p.read_text(encoding="utf-8"))["controls"]}
    except Exception:  # noqa: BLE001
        return {}


# b1 (iv): drawing-cache keys built ahead of the controls (builders.prebuild names), one task each, submitted first
PREBUILD_KEYS = ("s6 script", "script s2", "s2 fixture", "script s3", "s3 fixture", "script s4", "s4 fixture", "script s1")


def submit_order(man, secs):
    """Indices of man in pool submission order: longest prior time first, controls with no prior time ahead of all
    (1.4 step 0 R1 e, longest-processing-time first; rows are still returned in manifest order)."""
    return sorted(range(len(man)), key=lambda i: (-(secs.get(man[i]["id"], float("inf"))), i))


def run_controls_rows(man, jobs, prebuild=False):
    """Rows in manifest order. jobs 1: in this process; jobs > 1: a spawn pool, one entry per task (each worker keeps
    its own module cache, so a control never sees another's state except through its own worker's caches). Tasks are
    submitted longest first by the last run's seconds (submit_order); the order of the returned rows is the manifest's."""
    if jobs <= 1 or len(man) <= 1:
        return [control_row(e) for e in man]
    import multiprocessing as mp
    out = [None] * len(man)
    order = submit_order(man, prior_seconds())
    run_root = os.environ.get(RUN_TMP_ENV) or ""
    tasks = [(i, man[i]) for i in order]
    if prebuild:   # b1 (iv): one prebuild task per drawing-cache key, ahead of every control
        tasks = [(-1 - k, {"_prebuild": n}) for k, n in enumerate(PREBUILD_KEYS)] + tasks
    pre = []
    with mp.get_context("spawn").Pool(min(jobs, len(tasks)), initializer=_worker_init, initargs=(run_root,)) as pool:
        for i, row in pool.imap_unordered(_control_task, tasks, chunksize=1):
            if i < 0:
                pre.append(row)
            else:
                out[i] = row
    PREBUILD_LOG[:] = pre
    return out


PREBUILD_LOG = []


def controls_dst(man_path, only, fast=False, changed=None):
    """Where a --controls run writes (SW P0S FIX 1), pure: ("record", CONTROLS_RESULTS) only for the full live manifest;
    ("partial", CONTROLS_PARTIAL) for --only or --fast (1.4 step 0 R1 c) on the live manifest; ("other", <manifest
    dir>/controls_results.json) for any other manifest. Record and partial paths are relative to wip/
    (sketch_loader.output_path)."""
    live = Path(man_path).resolve() == MANIFEST.resolve()
    if live and not only and not fast and changed is None:
        return "record", CONTROLS_RESULTS
    if live:
        return "partial", CONTROLS_PARTIAL
    return "other", Path(man_path).parent / "controls_results.json"


def run_id():
    """A run-unique id (1.5 (c) P5f2, Software Engineer NEW 3): UTC timestamp, pid and a random token, so two runs in the
    same second (or the same process) never share a partial results file."""
    import secrets
    return f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}_{os.getpid()}_{secrets.token_hex(3)}"


def partial_path(rid):
    """The partial results path of run rid, relative to wip/ (beside CONTROLS_PARTIAL, the name pattern's stem)."""
    stem = Path(CONTROLS_PARTIAL)
    return str(stem.with_name(f"{stem.stem}_{rid}{stem.suffix}")).replace("\\", "/")


RECORD_LOCK_SUFFIX = ".lock"


def _pid_alive(pid):
    """True when process pid exists (Windows: OpenProcess; else os.kill 0). Unknown is taken as alive."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return True
    if os.name == "nt":
        import ctypes
        h = ctypes.windll.kernel32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ok = ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
        ctypes.windll.kernel32.CloseHandle(h)
        return not ok or code.value == 259   # STILL_ACTIVE
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def acquire_record_lock(rec_path):
    """O_EXCL lock beside the record path for the run's duration (1.5 (c) P5f2, Software Engineer NEW 3). Returns
    (lock path, None) when taken, (None, refusal text) when another live process holds it. A lock left by a process
    that no longer exists is taken over (named in the text of the next print)."""
    lock = Path(str(rec_path) + RECORD_LOCK_SUFFIX)
    lock.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(2):
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try:
                holder = lock.read_text(encoding="utf-8").strip()
            except OSError:
                holder = "?"
            if holder.isdigit() and not _pid_alive(holder):
                try:
                    lock.unlink()
                except OSError:
                    pass
                continue
            return None, f"refused: the controls record {rec_path} is locked by pid {holder} ({lock})"
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(str(os.getpid()))
        return lock, None
    return None, f"refused: the controls record lock {lock} could not be taken"


def release_record_lock(lock):
    if lock is not None:
        try:
            Path(lock).unlink()
        except OSError:
            pass


def fast_ids(path=None):
    """The fast tier (1.4 step 0 R1 c): control ids listed in fixtures/fast.yaml (key fast), in manifest order when
    selected. Raises ValueError on a listed id the manifest does not hold."""
    data = load_yaml(path or FAST_LIST)
    return list(data.get("fast") or [])


def select_fast(man, ids):
    known = {e["id"] for e in man}
    unknown = [i for i in ids if i not in known]
    if unknown:
        raise ValueError(f"fast.yaml lists ids not in the manifest: {unknown}")
    keep = set(ids)
    return [e for e in man if e["id"] in keep]


HARNESS_GLOBS = ("fixtures/manifest.yaml", "fixtures/fast.yaml", "fixtures/*.py", "check_sketch.py", "sketch_common.py",
                 "sketch_loader.py", "check_stack.py", "checks_s*.py")


def harness_files(base=None):
    """1.5 step 0 R5: the files the controls fingerprint covers, {path relative to docs/sketches/: sha256}."""
    base = Path(base or HERE)
    out = {}
    for g in HARNESS_GLOBS:
        for p in sorted(base.glob(g)):
            if p.is_file():
                out[str(p.relative_to(base)).replace("\\", "/")] = _sha(p)
    return out


def harness_sha256(base=None):
    """SHA-256 over the sorted (path, sha256) pairs of harness_files: the harness a controls results file was run on."""
    h = hashlib.sha256()
    for k, v in sorted(harness_files(base).items()):
        h.update(f"{k}\0{v}\n".encode())
    return h.hexdigest()


def select_changed(man, files, results_path, fast=None, root=None):
    """Selector (P0S-a section 5, --changed): [(entry, cause)] from the last full results' per-row reads. A control is
    selected when (a) a FILE given is among its reads, (b) with no FILE, a recorded read's current SHA-256 differs or the
    file is absent, (c) it is absent from the results or was recorded without reads, (d) it is in the fast tier. Raises
    LookupError when the results file is absent or unreadable (fail closed) and ValueError for a FILE outside the project
    root."""
    root = Path(root or PROJECT_ROOT)
    try:
        data = json.loads(Path(results_path).read_text(encoding="utf-8"))
        rows = {r["id"]: r for r in data["controls"]}
    except Exception as x:  # noqa: BLE001
        raise LookupError(f"no record of reads ({type(x).__name__}); run the full set or select by family")
    want = set()
    for f in files or []:
        p = Path(f)
        p = (p if p.is_absolute() else Path.cwd() / p).resolve()
        if not _inside_by_identity(p, root):
            raise ValueError(f"{f}: outside the project root {root}")
        want.add(str(p.relative_to(root.resolve())).replace("\\", "/"))
    fs = set(fast_ids() if fast is None else fast)
    shas = {}

    def cur(path):
        if path not in shas:
            q = root / path
            shas[path] = _sha(q) if q.is_file() else None
        return shas[path]
    out = []
    for e in man:
        r = rows.get(e["id"])
        cause = None
        if r is None or r.get("reads") is None:
            cause = "unrecorded"
        elif files:
            hit = sorted(want & {x["path"] for x in r["reads"]})
            if hit:
                cause = f"file {hit[0]}"
        else:
            ch = [x["path"] for x in r["reads"] if cur(x["path"]) != x.get("sha256")]
            if ch:
                cause = f"sha changed {ch[0]}" + (f" (+{len(ch) - 1})" if len(ch) > 1 else "")
        if cause is None and e["id"] in fs:
            cause = "fast"
        if cause:
            out.append((e, cause))
    return out


# 1.5 (c) P5f3 (Software Engineer P5f2 sign-off FIX 5, class repeat): a decimal number in a B reason substring. The
# harness prints measured lengths, areas, angles and ratios in fixed-point (:.Nf) or exponent form; finding ids
# (TP1.1-9, 1.4r2) are not numbers here (a letter or digit-dot before or after the token excludes it).
_REASON_NUM = re.compile(r"(?<![\w.])[-+]?\d+\.\d+(?:e[-+]?\d+)?(?![\w.])")
REASON_VALUE_TAGS = ("plant", "threshold", "frozen")


def reason_lint(man):
    """Premise of every B reason (1.5 (c) P5f3; Software Engineer P5f2 FIX 5: "B reason texts, key names and deltas
    only"): a B reason substring carries no live absolute measurement, a value read off the live spec, params or drawing
    that any dimension edit moves (and so turns the control red with nothing planted). Every decimal number in a B
    reason substring is declared in the entry's reason_values {"<token>": tag}, tag one of
    plant (the planted offset or value written by the fixture itself),
    threshold (a check constant or gated limit the reason compares against),
    frozen (geometry or a record the fixture builds or reads frozen, no live spec or params value).
    An undeclared number, a tag outside those three, or a declared token found in no reason substring is an issue.
    Returns the issue list (empty: clean)."""
    out = []
    for e in man or []:
        rv = e.get("reason_values") or {}
        if not isinstance(rv, dict):
            out.append(f"{e.get('id')}: reason_values is not a mapping")
            continue
        rv = {str(k): v for k, v in rv.items()}
        seen = set()
        for s in e.get("reason") or []:
            for m in _REASON_NUM.finditer(str(s)):
                tok = m.group(0)
                seen.add(tok)
                if e.get("control") == "B" and tok not in rv:
                    out.append(f"{e.get('id')}: B reason {str(s)!r} carries {tok} with no reason_values tag (a live absolute "
                               f"measurement; write the key name, the plant offset or the comparison against the threshold)")
        for tok, tag in rv.items():
            if tag not in REASON_VALUE_TAGS:
                out.append(f"{e.get('id')}: reason_values {tok}: tag {tag!r} not one of {', '.join(REASON_VALUE_TAGS)}")
            if tok not in seen:
                out.append(f"{e.get('id')}: reason_values {tok} is in no reason substring (stale tag)")
    return out


_OBS_N = re.compile(r"fires \((\d+) issue")


def _observed_n(row):
    m = _OBS_N.match(str(row.get("observed") or ""))
    return int(m.group(1)) if m else None


FAST_WALL_MAX = 180.0   # s, --controls --fast at 12 jobs (1.5 (d) P6c, P6j-swe 1.5; 180 until the S6 build is <= 60 s alone, P6k-swe 1.4; a reported value, no control)
FAST_CS_MAX = 1660.0    # control-seconds (Design Note 51 (D4), "Re-base to 1660 (Rec.)": Step 2 close median 1508.1 plus 10 percent; wall 180 s kept; was 1400)
FAST_CONTROL_BAR = 60.0   # s: over budget, every control over this is listed (the full_only bar, P6j-swe 1.3)


def sibling_lint(man, rows, partial=False, untested=None):
    """Sibling discrimination of every B (1.5 (c) P5f4; Software Engineer P5f3 sign-off NEW 1, class SW-2: a B matches its
    own reason and planted count only). For each B entry and each other B entry of the same `check` whose observed firing
    is in rows (a controls results list), the entry's compare() test is applied to the sibling's firing: every reason
    substring in the sibling's observed reason and the sibling's issue count equal to the entry's planted count. A pass is
    a cross-match: the entry would pass on its sibling's plant. Issue "<id>: reason and planted count match sibling
    <sib>'s observed firing (SW-2 ...)".
    Admission `same_firing: [<sib>, ...]`, premise: the entry's own observed reason is contained in the sibling's observed
    reason and the two issue counts are equal, so no reason substring can tell the two plants apart (two construction
    paths to one firing). A declared sibling whose firing does not meet the premise, that is not a B of the same check, or
    that has no observed row (with the entry's own row present) is an issue (stale admission).
    Returns (issues, n_tested): n_tested counts the (entry, sibling) pairs tested."""
    obs = {r.get("id"): r for r in rows or [] if r.get("control") == "B"}
    bs = [e for e in man or [] if e.get("control") == "B"]
    by_id = {e["id"]: e for e in bs}
    out, n = [], 0
    for e in bs:
        ps = [str(s) for s in e.get("reason") or []]
        want = e.get("planted", 1)
        same = [str(s) for s in e.get("same_firing") or []]
        own = obs.get(e["id"])
        for sid in same:
            f = by_id.get(sid)
            if f is None or f.get("check") != e.get("check") or sid == e["id"]:
                out.append(f"{e['id']}: same_firing {sid} is not a sibling B of check {e.get('check')} (stale admission)")
                continue
            so = obs.get(sid)
            if own is None or so is None:
                if own is not None and partial:   # 1.5 (d) P6c (P6j-swe 5.1): a sibling not selected in a partial run
                    if untested is not None:
                        untested.append((e["id"], sid))
                elif own is not None:
                    out.append(f"{e['id']}: same_firing {sid} has no observed firing (stale admission)")
                continue
            if not (str(own.get("reason")) in str(so.get("reason")) and _observed_n(own) == _observed_n(so)):
                out.append(f"{e['id']}: same_firing {sid}: own firing not contained in the sibling's firing at an equal issue "
                           f"count (same_firing premise: no reason substring can tell the plants apart; stale admission)")
        for f in bs:
            if f is e or f.get("check") != e.get("check") or f["id"] in same or f["id"] not in obs:
                continue
            n += 1
            t = obs[f["id"]].get("reason")
            if ps and isinstance(t, str) and all(p in t for p in ps) and _observed_n(obs[f["id"]]) == want:
                out.append(f"{e['id']}: reason and planted count match sibling {f['id']}'s observed firing (SW-2: a B matches "
                           f"its own plant only; name the plant value or declare same_firing)")
    return out, n


def controls(args):
    import tempfile
    import time
    t0 = time.perf_counter()
    man_path = Path(args.manifest) if getattr(args, "manifest", None) else MANIFEST
    man = load_yaml(man_path)["controls"]
    rl = reason_lint(man)
    if rl:   # 1.5 (c) P5f3 (FIX 5): the manifest is refused before any control runs
        print(f"manifest refused: {len(rl)} B reason issue(s) (reason_lint)")
        for t in rl:
            print(f"  {t}")
        return 2
    only = getattr(args, "only", None)
    fast = bool(getattr(args, "fast", False))
    changed = getattr(args, "changed", None)
    if changed is not None:   # 1.5 step 0 R1 item 6: the selector, PARTIAL, not a record
        try:
            sel = select_changed(man, changed, find_output(CONTROLS_RESULTS))
        except LookupError as x:
            print(f"--changed: {x}")
            return 1
        except ValueError as x:
            print(f"--changed: {x}")
            return 2
        for e, cause in sel:
            print(f"selected {e['id']:10s} {cause}")
        print(f"--changed: {len(sel)} control(s) selected")
        man = [e for e, _ in sel]
        if not man:
            print("no control selected by --changed")
            return 1
    if fast:   # 1.4 step 0 R1 c: the fast tier, PARTIAL, not a record
        try:
            man = select_fast(man, fast_ids())
        except (ValueError, OSError) as e:
            print(f"--fast: {e}")
            return 1
    if only:
        man = select_controls(man, only)
        if not man:   # SW P0S FIX 1: an --only that selects nothing is an error, never a green run
            print(f"no control selected by --only {only!r}")
            return 1
    jobs = getattr(args, "jobs", None)
    if jobs is None:
        jobs = default_jobs()
    elif jobs < 1:   # SW P0S NOTE 1
        print(f"--jobs {jobs}: needs at least 1")
        return 2
    kind, dst = controls_dst(man_path, only, fast, changed)   # 1.4 step 0 R3: control figures moved to --m1-controls (blinded)
    lock = None
    if kind == "record":   # 1.5 (c) P5f2 (NEW 3): one record run at a time
        lock, refusal = acquire_record_lock(output_path(dst))
        if refusal:
            print(refusal)
            return 1
    elif kind == "partial":   # 1.5 (c) P5f2 (NEW 3): a partial file per run
        dst = partial_path(run_id())
    try:
        return _controls_run(man, man_path, kind, dst, only, fast, changed, args, t0)
    finally:
        release_record_lock(lock)


def _controls_run(man, man_path, kind, dst, only, fast, changed, args, t0):
    import tempfile
    import time
    jobs = getattr(args, "jobs", None)
    jobs = default_jobs() if jobs is None else jobs
    # 1.5 step 0 R3: one temporary root per run, created here and removed at the end (workers included); each control's
    # tempfile root is a folder under it (control_row); entries left there are reported with the control id
    saved_env = {k: os.environ.get(k) for k in (RUN_TMP_ENV, DRAW_CACHE_ENV)}
    run_root = tempfile.mkdtemp(prefix="cutjig_run_")
    no_cache = bool(getattr(args, "no_draw_cache", False))
    os.environ[RUN_TMP_ENV] = run_root
    if no_cache:
        os.environ.pop(DRAW_CACHE_ENV, None)
    else:
        os.environ[DRAW_CACHE_ENV] = str(Path(run_root) / "draw_cache")
    try:
        rows = run_controls_rows(man, jobs, prebuild=((kind == "record" or fast) and not no_cache))   # P6k-swe 1: --fast too
    finally:
        shutil.rmtree(run_root, ignore_errors=True)
        for k, v in saved_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    if [r["id"] for r in rows] != [e["id"] for e in man]:   # SW P0S NOTE 1: rows back in manifest order, fail closed
        print("runner error: result rows not in manifest order")
        return 1
    for r in rows:
        print(f"{r['id']:9s} {r['control']} expected {r['expected']:16s} observed {r['observed'][:40]:40s} match {'yes' if r['match'] == 'yes' else 'NO'}")
    leaks = {r["id"]: r["temp_left"] for r in rows if r.get("temp_left")}
    for cid, n in leaks.items():
        print(f"temp left by {cid}: {n} entr{'y' if n == 1 else 'ies'} (removed by the runner)")
    live = {r["id"]: r["live_reads"] for r in rows if r.get("live_reads")}
    z = [r for r in rows if r["control"] == "Z"]
    b = [r for r in rows if r["control"] == "B"]
    sm = [r for r in rows if r["control"] == "smoke"]
    summary = {"z_clean": sum(r["match"] == "yes" for r in z), "z_total": len(z),
               "b_fired": sum(r["match"] == "yes" for r in b), "b_total": len(b),
               "smoke_ok": sum(r["match"] == "yes" for r in sm), "smoke_total": len(sm)}
    wall = round(time.perf_counter() - t0, 1)
    summary.update(jobs=jobs, wall_seconds=wall, control_seconds=round(sum(r["seconds"] for r in rows), 1),
                   temp_left=leaks, live_reads=live, prebuild=list(PREBUILD_LOG) if jobs > 1 else [])
    # 1.5 (d) P6c (P6j-swe 5.1): sibling_lint as a run post-pass on the rows of this run (full manifest for the siblings)
    unt = []
    try:
        full_man = load_yaml(man_path)["controls"]
    except OSError:
        full_man = man
    sl, sl_n = sibling_lint(full_man, rows, partial=kind != "record", untested=unt)
    summary["sibling_lint"] = {"issues": sl, "pairs": sl_n, "untested": [list(u) for u in unt]}
    over = []
    if fast and (wall > FAST_WALL_MAX or summary["control_seconds"] > FAST_CS_MAX):   # 1.5 (d) P6c (P6j-swe 1.5): budget
        over = sorted(((r["id"], r["seconds"]) for r in rows if r["seconds"] > FAST_CONTROL_BAR), key=lambda x: -x[1])
        summary["fast_budget"] = {"wall_max": FAST_WALL_MAX, "control_seconds_max": FAST_CS_MAX, "over_bar": over}
    hbase = None
    out = {"run": 1, "timestamp": TIMESTAMP(), "harness_sha256": harness_sha256(hbase), "harness_files": harness_files(hbase),
           "summary": summary, "controls": rows}
    if kind == "partial":
        out["partial"] = {"only": only, "fast": fast, "changed": changed,
                          "note": "PARTIAL, not a record (never read by control_tally or --accept)"}
    elif kind == "other":
        out["manifest"] = str(man_path)
    dst = output_path(dst) if kind in ("record", "partial") else dst
    part = Path(str(dst) + f".{os.getpid()}.tmp")   # 1.5 (c) P5f2 (NEW 3): written whole, then moved into place
    part.write_text(json.dumps(out, indent=1), encoding="utf-8")
    os.replace(part, dst)
    print(f"Z clean {summary['z_clean']}/{summary['z_total']}, B fired {summary['b_fired']}/{summary['b_total']}, "
          f"smoke {summary['smoke_ok']}/{summary['smoke_total']}; jobs {jobs}; wall {wall} s; control-seconds {summary['control_seconds']}")
    print(f"sibling_lint: {len(sl)} issue(s) over {sl_n} pair(s)" + (f"; {len(unt)} same_firing pair(s) untested (sibling not in this run)" if unt else ""))
    for t in sl:
        print(f"  {t}")
    if fast and "fast_budget" in summary:
        print(f"fast tier over budget (wall <= {FAST_WALL_MAX:g} s, control-seconds <= {FAST_CS_MAX:g} at 12 jobs): controls over {FAST_CONTROL_BAR:g} s: "
              + (", ".join(f"{i} {t:.1f} s" for i, t in over) or "none"))
    if only or fast or changed is not None:
        sel = " and ".join(x for x in ((f"--only {only!r}" if only else ""), ("--fast (fixtures/fast.yaml)" if fast else ""),
                                       ("--changed" if changed is not None else "")) if x)
        print(f"PARTIAL, not a record: {len(rows)} control(s) selected by {sel}; written to {dst}")
    return 0 if all(r["match"] == "yes" for r in rows) and not sl else 1


# ---------------------------------------------------------------- M1 reviewer controls, blinded (1.4 step 0 R3; gate G2)

def m1_controls(out_dir, key_path, token=None, root=None, draw=None):
    """Draws the four reviewer control figures (fixtures/builders.control_figures) into out_dir as m1c_<token>.png, a
    fresh token per figure (secrets.token_hex(3)), and writes the key [{token, role, criterion, expected}] as JSON to
    key_path. Refused, with nothing written, when out_dir exists and is not empty, key_path lies inside the project root
    (the directory holding params.yaml) or key_path lies inside out_dir. Returns (exit code, messages, tokens)."""
    import secrets
    token = token or (lambda: secrets.token_hex(3))
    out_dir, key_path = Path(out_dir).resolve(), Path(key_path).resolve()
    root = Path(root).resolve() if root else find_root_dir()
    msgs = []

    def inside(p, d):
        return _inside_by_identity(p, d)
    if out_dir.exists() and (not out_dir.is_dir() or any(out_dir.iterdir())):
        msgs.append(f"refused: out folder {out_dir} is not empty")
    if inside(key_path, root):
        msgs.append(f"refused: key path {key_path} lies inside the project root {root}")
    if inside(key_path, out_dir):
        msgs.append(f"refused: key path {key_path} lies inside the out folder {out_dir}")
    if msgs:
        return 1, msgs, []
    mod = builders_module()
    figs = mod.control_figures()
    roles = m1_composition(draw)
    out_dir.mkdir(parents=True, exist_ok=True)
    key, tokens, gaps_all = [], [], []
    for role in roles:   # roles in a random order (SW P0S NOTE 2: write order carries no role)
        fig, crit, verdict = figs[role]
        t = token()
        while t in tokens:
            t = token()
        tokens.append(t)
        gap_iss = m1_save(fig, out_dir / f"m1c_{t}.png", t)
        key.append({"token": t, "role": role, "criterion": crit, "expected": verdict})
        gaps_all += gap_iss or []
    dup = m1_distinct_issues([out_dir / f"m1c_{t}.png" for t in tokens]) + gaps_all   # P9i-swe 1.10: M1PX-K refuses the round as M1PX does
    if dup:
        for t in tokens:
            (out_dir / f"m1c_{t}.png").unlink()
        return 1, [f"refused: {d}" for d in dup], []
    counts = m1_counts([k["role"] for k in key])
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.write_text(json.dumps({"n": len(key), "counts": counts, "figures": sorted(key, key=lambda k: k["token"])}, indent=1),
                        encoding="utf-8")
    msgs.append(f"wrote {len(tokens)} control figure(s) to {out_dir}; key to {key_path}")
    return 0, msgs, tokens


M1_PERTURB = True    # 1.5 (h) r2 (Software Engineer note, M1 s15r1 Correction 1): each control instance drawn with distinct pixels (M1PX-B: False)
M1_SHIFT = 0.03      # fraction of each Axes' x and y range by which an instance's view is shifted (seeded by its token)


M1PX_K = True   # P9i-swe 1.10: the shift-gap lint (M1PX-K-B by deletion: False)


def m1_ink_gaps(ax):
    """(x-, x+, y-, y+) gap between the tagged ink of an Axes (labels, leaders and notes excluded) and its view limits,
    as fractions of the x and y ranges; None when the Axes holds no tagged ink."""
    import numpy as np
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    P = []
    for a in sc.artists(ax):
        g = a.get_gid() or ""
        if not g or g.startswith(("label:", "leader:", "note:")) or not a.get_visible():
            continue
        for q in sc.artist_polys(a):
            if len(q):
                P.append(np.asarray(q, dtype=float).reshape(-1, 2))
    if not P:
        return None
    P = np.vstack(P)
    P = P[np.isfinite(P).all(axis=1)]
    if not len(P):
        return None
    rx, ry = abs(x1 - x0), abs(y1 - y0)
    return ((P[:, 0].min() - min(x0, x1)) / rx, (max(x0, x1) - P[:, 0].max()) / rx,
            (P[:, 1].min() - min(y0, y1)) / ry, (max(y0, y1) - P[:, 1].max()) / ry)


def m1_gap_issues(fig, shifts, name=""):
    """M1PX-K (P9i-swe 1.10, premise of M1PX: the shift keeps the parts): per Axes, the tagged ink keeps a gap to the view
    limit on the side the view moves toward at least the applied shift (fractions of the range). shifts: [(fx, fy)]."""
    out = []
    for i, (a, (fx, fy)) in enumerate(zip(fig.axes, shifts)):
        g = m1_ink_gaps(a)
        if g is None:
            continue
        need = [(g[0], -fx, "x-"), (g[1], fx, "x+"), (g[2], -fy, "y-"), (g[3], fy, "y+")]
        for gap, sh, side in need:
            if sh > 0 and gap < sh - 1e-9:
                out.append(f"control figure {name} Axes {i}: tagged ink {gap:.4f} of the range from the {side} limit against the applied shift {sh:.4f} (M1PX-K)")
    return out


def m1_save(fig, path, token):
    """Saves one control instance. With M1_PERTURB, every Axes' view limits are shifted by a seeded random fraction
    (up to M1_SHIFT of the range, seed = the token) for this save and restored after it: the same role drawn twice in a
    round gives two images with distinct pixels and the same content (orientation, handedness, parts). Returns the
    M1PX-K issues of the shift (an empty list when the shift keeps every part in view)."""
    import random
    saved = [(a, a.get_xlim(), a.get_ylim()) for a in fig.axes]
    issues = []
    try:
        if M1_PERTURB:
            rng = random.Random(int(hashlib.sha256(str(token).encode()).hexdigest(), 16))
            shifts = []
            for a, (x0, x1), (y0, y1) in saved:
                dx, dy = rng.uniform(-M1_SHIFT, M1_SHIFT) * (x1 - x0), rng.uniform(-M1_SHIFT, M1_SHIFT) * (y1 - y0)
                if abs(dx) < 1e-3 * abs(x1 - x0):
                    dx = 1e-3 * (x1 - x0)
                shifts.append((dx / (x1 - x0), dy / (y1 - y0)))
            if M1PX_K:
                issues = m1_gap_issues(fig, shifts, Path(path).name)
            for (a, (x0, x1), (y0, y1)), (fx, fy) in zip(saved, shifts):
                a.set_xlim(x0 + fx * (x1 - x0), x1 + fx * (x1 - x0))
                a.set_ylim(y0 + fy * (y1 - y0), y1 + fy * (y1 - y0))
        fig.savefig(path)
    finally:
        for a, xl, yl in saved:
            a.set_xlim(*xl)
            a.set_ylim(*yl)
    return issues


def m1_distinct_issues(paths):
    """M1PX lint: the control figures of one round are pairwise distinct files (MD5 of the bytes)."""
    seen, out = {}, []
    for p in paths:
        h = hashlib.md5(Path(p).read_bytes()).hexdigest()
        if h in seen:
            out.append(f"control figures {Path(seen[h]).name} and {Path(p).name} are byte-identical (MD5 {h})")
        else:
            seen[h] = p
    return out


# 1.5 step 0 R6 (Step 1.4 gate D4): the role of each (kind, verdict); a composition draws n from M1_N, then kind and verdict
# per figure independently, redrawn until it holds a side, a plan, a pass and a fail.
M1_ROLE = {("side", "PASS"): "side_correct", ("side", "FAIL"): "side_drill_tip_up",
           ("plan", "PASS"): "plan_ccw", ("plan", "FAIL"): "plan_mirrored"}
M1_N = (4, 5, 6)


def m1_composition(draw=None):
    """[role] of one round's control figures (R6): n from M1_N by secrets.SystemRandom, each figure's kind (side, plan)
    and verdict (PASS, FAIL) drawn independently; a composition without a side, a plan, a pass or a fail is redrawn.
    draw(rng) -> [(kind, verdict)] replaces the drawing (B1 fixed-composition plant)."""
    import secrets
    rng = secrets.SystemRandom()
    while True:
        if draw is not None:
            kv = list(draw(rng))
        else:
            n = rng.choice(M1_N)
            kv = [(rng.choice(("side", "plan")), rng.choice(("PASS", "FAIL"))) for _ in range(n)]
        ks, vs = {k for k, _ in kv}, {v for _, v in kv}
        if ks == {"side", "plan"} and vs == {"PASS", "FAIL"}:
            return [M1_ROLE[x] for x in kv]
        if draw is not None and not kv:
            raise ValueError("m1_composition: empty composition")


def m1_counts(roles):
    """{"side": n, "plan": n, "PASS": n, "FAIL": n} of a list of roles."""
    inv = {r: kv for kv, r in M1_ROLE.items()}
    out = {"side": 0, "plan": 0, "PASS": 0, "FAIL": 0}
    for r in roles:
        k, v = inv[r]
        out[k] += 1
        out[v] += 1
    return out


def m1_key_issues(key):
    """Key lint (R6 B2): n equals the figure count, n in M1_N, tokens distinct, each figure's role and expected verdict
    agree with M1_ROLE, and the recorded counts equal the counts of the roles."""
    out = []
    figs = key.get("figures") if isinstance(key, dict) else None
    if not isinstance(figs, list):
        return ["key: no figures list"]
    if key.get("n") != len(figs):
        out.append(f"key: n {key.get('n')!r} against {len(figs)} figure(s)")
    if len(figs) not in M1_N:
        out.append(f"key: {len(figs)} figure(s), not in {list(M1_N)}")
    if len({f.get('token') for f in figs}) != len(figs):
        out.append("key: tokens not distinct")
    inv = {r: kv for kv, r in M1_ROLE.items()}
    for f in figs:
        if f.get("role") not in inv:
            out.append(f"key: token {f.get('token')}: unknown role")
        elif inv[f["role"]][1] != f.get("expected"):
            out.append(f"key: token {f.get('token')}: expected verdict disagrees with its role")
    if not out and m1_counts([f["role"] for f in figs]) != key.get("counts"):
        out.append(f"key: counts {key.get('counts')} disagree with the roles {m1_counts([f['role'] for f in figs])}")
    return out


def _norm_path(p):
    """Spelling-free form of a path for containment: the extended-length prefix (question-mark and UNC forms) removed, absolute,
    normalised, case-folded (SW P0S FIX 5)."""
    import os
    t = str(p)
    for pre, rep in (("\\\\?\\UNC\\", "\\\\"), ("\\\\?\\", ""), ("//?/UNC/", "//"), ("//?/", "")):
        if t.startswith(pre):
            t = rep + t[len(pre):]
            break
    return os.path.normcase(os.path.abspath(t))


def _inside_by_identity(p, d):
    """p is d or lies under d (SW P0S FIX 5): by file identity, os.path.samefile of each existing ancestor of p (p
    included) against d, so an extended-length or share spelling of the same folder is caught; and by the spelling-free
    path when d does not exist yet."""
    import os
    p, d = Path(p), Path(d)
    if _norm_path(p) == _norm_path(d) or _norm_path(p).startswith(_norm_path(d).rstrip("\\/") + os.sep):
        return True
    if not os.path.exists(str(d)):
        return False
    for anc in [p] + list(p.parents):
        try:
            if os.path.exists(str(anc)) and os.path.samefile(str(anc), str(d)):
                return True
        except OSError:
            continue
    return False


def find_root_dir():
    from sketch_loader import find_root
    return find_root()


def m1_controls_cmd(args):
    if not args.out or not args.key:
        print("--m1-controls needs --out <dir> and --key <path>")
        return 2
    rc, msgs, _ = m1_controls(args.out, args.key)
    for m in msgs:
        print(m)
    return rc


def control_tally():
    p = find_output(CONTROLS_RESULTS)   # wip/ first, then the committed copy
    if not p.is_file():
        return {}
    data = json.loads(p.read_text(encoding="utf-8"))
    tally = {}
    for r in data["controls"]:
        if r["control"] not in ("Z", "B"):
            continue
        t = tally.setdefault(r["check"], {"Z": [0, 0], "B": [0, 0]})
        t[r["control"]][1] += 1
        t[r["control"]][0] += r["match"] == "yes"
    return {k: {"Z": f"clean {v['Z'][0]}/{v['Z'][1]}", "B": f"fired {v['B'][0]}/{v['B'][1]}", "run": data["timestamp"]} for k, v in tally.items()}


# ---------------------------------------------------------------- sketch run

def reported_split(ctx, smod, P):
    """2.R R1s (Software Engineer FIX 2): run the sketch's reported() with the keys the checks read kept apart; returns
    (reported dict or None, rpt_acc: the keys reported() read beyond the checks'). P.accessed is restored to the checks'
    reads. One call site for run_sketch and the KRS controls."""
    acc = dict(P.accessed)   # keys read by the checks; the keys the reported values read are kept apart (rpt_acc)
    rd = safe(smod.reported, "reported", ctx) if hasattr(smod, "reported") else None
    rpt_acc = {k: v for k, v in P.accessed.items() if k not in acc}   # 2.R R1 (R2-17i): keys_read takes them (KEYS_READ_RPT)
    P.accessed.clear()
    P.accessed.update(acc)
    return rd, rpt_acc


ALLOC_B = False   # ALLOC-B1 (1.6 (c)): True deletes the hook call (the record is written without "allocation")


def record_allocation(rec, smod, ctx):
    """1.6 (c) allocation hook (STOP S5-0 item 4, Design Note 53 (4)): when the checks module defines allocation(ctx), the
    record carries its list as the top-level field "allocation" (S5: checks_s5.allocation, one dict per spec allocation
    entry {member, class, stock, ...}, keyed by spec row id; step2_check.py x2_3 reads member and stock). A checks module
    without allocation() leaves the record unchanged. Returns rec."""
    if hasattr(smod, "allocation") and not ALLOC_B:
        rec["allocation"] = smod.allocation(ctx)
    return rec


def attach_allocation(rec, hook):
    """1.6 (c) FIX 3: copy the hook's allocation list into the record as written (top-level field "allocation"); the one
    copy site for run_sketch and the ALLOC controls. Returns rec."""
    if "allocation" in hook:
        rec["allocation"] = hook["allocation"]
    return rec


def alloc_check(spec, rec):
    """ALLOC (1.6 (c)): the record of a sketch whose spec declares an allocation block carries "allocation", a list whose
    entries each carry member and stock, every spec allocation member present (the X2-3 interface). Judged on the record
    as written (run_sketch). Members twice or outside the spec are S5-2's (the hook maps the spec list 1:1)."""
    name = record_name(rec.get("sketch"), rec.get("rev"))
    want = [str(a.get("member")) for a in spec.get("allocation") or []]
    alloc = rec.get("allocation")
    issues = []
    if not isinstance(alloc, list):
        issues.append(f"{name} carries no allocation list (spec allocation block, {len(want)} entries)")
    else:
        have = []
        for i, a in enumerate(alloc):
            if not isinstance(a, dict) or not a.get("member") or not a.get("stock"):
                issues.append(f"{name} allocation entry {i} lacks member or stock")
                continue
            have.append(str(a["member"]))
        for m in want:
            if m not in have:
                issues.append(f"spec allocation member {m} absent from the {name} allocation")
    return sc.result("ALLOC", not issues, sc._summ(issues) if issues else f"{name} carries allocation, {len(want)} entries, one per spec allocation member",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def record_keys_read(spec, P, rpt_acc):
    """2.R R1s (Software Engineer FIX 2): the record's keys_read, checks' reads plus the reported() reads (R2-17i, Design
    Note 46 D12 A)."""
    return sc.keys_read_of(spec, P, set(P.accessed), set(rpt_acc))


def run_sketch(args):
    s, rev = args.sketch, args.rev
    P = Params(args.params, args.overlay)
    spec_path = HERE / f"{s}_spec.yaml"
    spec = load_spec(spec_path)
    stack = check_stack.evaluate_spec(P, spec)
    script = HERE / "stubs" / f"{s}_stub.py" if rev == 0 else HERE / spec["script"]
    mod = load_module(script, f"{s}_script")
    figs = mod.build(P, spec, stack)
    ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[script],
                 overlay_path=P.overlay_path, check_stack_path=HERE / "check_stack.py")
    ctx.record_name = record_name(s, rev)   # 1.5 step 0 R2: K4 (n) to (p) judged on every run; exempt by record name
    results = [safe(sc.CHECKS[k], k, ctx) for k in k_checks(s)]
    for r in results:   # Loftsman 1.2 (e) LF1.2-1: the K7 record carries every test by pose and pair
        if r["id"] == "K7" and r["result"] != "error":
            lint = sc.k7_record_issues(r)
            if lint:
                r.update(result="fail", reason=sc._summ(lint) + " || " + r["reason"], n_issues=(r.get("n_issues") or 0) + len(lint), cause="content")
    smod_path = HERE / f"checks_{s}.py"
    smod = load_module(smod_path, f"checks_{s}")
    ctx.records_dir, ctx.wip_dir = _dirs(args)   # 1.3 P4: S3-3 reads the latest accepted records there (--docs-dir)
    if hasattr(smod, "resolve_certifiers") and not getattr(sc, "_CERT_B", False):   # 1.5 (d) P6b (P6i-swe 3.1): certifiers before any check body; CERT-B deletes the call
        smod.resolve_certifiers(ctx)
    results += smod.run(ctx)
    results.append(safe(x1_lint, "X1"))
    if spec.get("chains"):   # 1.3 P4: SYM, the premise of the a, b chain pairs certified from screw c (S3-3)
        results.append(safe(sym_lint, "SYM"))
    rd, rpt_acc = reported_split(ctx, smod, P)
    items = rd.get("items") if isinstance(rd, dict) else None
    results.append(safe(rpt_check, "RPT", spec, items, record_name(s, rev), rev))
    hook = {"sketch": s, "rev": rev}   # 1.6 (c): allocation hook; ALLOC on a spec with an allocation block (S5 only)
    if hasattr(smod, "allocation") or spec.get("allocation") is not None:
        try:
            record_allocation(hook, smod, ctx)
        except Exception as e:  # noqa: BLE001
            results.append({"id": "ALLOC", "result": "error", "reason": f"{type(e).__name__}: {e}", "measured": None, "threshold": None})
    tally = control_tally()
    for r in results:
        r["z_result"] = tally.get(r["id"], {}).get("Z", "not run at 1.0 (Z fixture from the signed spec, 1.1)")
        r["b_result"] = tally.get(r["id"], {}).get("B", "not run at 1.0 (B fixture from the signed spec, 1.1)")
        r["source"] = source_of(s, r["id"])
    keys_read = record_keys_read(spec, P, rpt_acc)
    rec = {"sketch": s, "rev": rev, "timestamp": TIMESTAMP(), "spec": spec_path.name, "spec_status": spec.get("status"),
           "script": str(script.relative_to(HERE)), "accepted": False, "frame": "z_S = z_A + jig.datum_a_above_floor",
           "files_sha256": P.hashes(), "keys_read": keys_read, "reported": check_stack.reported(P, spec, stack), "checks": results}
    attach_allocation(rec, hook)   # 1.6 (c) allocation hook: top-level field, S5 records only
    if (hasattr(smod, "allocation") or spec.get("allocation") is not None) and not any(r["id"] == "ALLOC" for r in results):
        ar = safe(alloc_check, "ALLOC", spec, rec)   # 1.6 (c) FIX 3: judged on the record as written
        ar.update(z_result=tally.get("ALLOC", {}).get("Z", ""), b_result=tally.get("ALLOC", {}).get("B", ""), source=source_of(s, "ALLOC"))
        results.append(ar)
        rec["checks"] = results
    if rd is not None:   # per-sketch drawn reported values (no threshold, never asserted)
        rec["reported_drawn"] = rd
    if spec.get("reported_items"):   # RPT (1.3 step 0): the declared list travels with the record; --accept reads it
        rec["reported_items"] = spec["reported_items"]
    if spec.get("chains"):   # P5f: SYM-P, premise of SYM's field set (S3 runs; S1 and S2 records unchanged)
        sp = sym_keys_premise(spec, keys_read)
        sp.update(z_result=tally.get("SYM-P", {}).get("Z", ""), b_result=tally.get("SYM-P", {}).get("B", ""), source=K_SOURCES["SYM"])
        results.append(sp)
        rec["checks"] = results
    # 1.4 step 0 R2 (G5); P0f: the specs sym_lint reads (Loftsman P0L FIX 2) and the certifier side files (FIX 3)
    specs_read = sorted(HERE.glob("s*_spec.yaml")) if spec.get("chains") else []
    specs_read += list(getattr(ctx, "specs_read", None) or [])   # P5f (SW FIX 5): specs a check read at run time (S4 RPT: s3_spec.yaml)
    rec["deps"] = record_deps(spec_path, script, getattr(ctx, "certifiers", None) or {}, specs_read,
                              getattr(ctx, "certifier_files", None) or {})
    write_record(rec, args.wip_dir)
    exp = sketch_table(s, "STUB_EXPECT") if rev == 0 else {}
    for r in results:
        tag = " guard" if r["id"] in exp.get("guard", []) else ""
        print(f"{r['id']:6s} {r['result']:5s}{tag}  {r['reason'][:150]}")
    return 0 if all(r["result"] == "pass" for r in results) else 1


def record_name(s, rev):
    return f"{s}_checks_r{rev}.json"


def write_record(rec, wip_dir=None):
    """A sketch run's record and summary, to wip/ (output rule). A re-run of an accepted revision writes here too, so the
    accepted record in docs/sketches/ keeps its flag (H1 e)."""
    d = Path(wip_dir) if wip_dir else output_path(record_name(rec["sketch"], rec["rev"])).parent
    d.mkdir(parents=True, exist_ok=True)
    (d / record_name(rec["sketch"], rec["rev"])).write_text(json.dumps(rec, indent=1, default=str), encoding="utf-8")
    write_summary(rec, d / f"{rec['sketch']}_summary_r{rec['rev']}.md")
    return d / record_name(rec["sketch"], rec["rev"])


def _f2(v):
    return f"{v:.2f}" if isinstance(v, (int, float)) else str(v)


def write_summary(rec, path):
    lines = [f"# {rec['sketch'].upper()} checks, revision r{rec['rev']}", "",
             f"{rec['timestamp']}. Spec {rec['spec']} ({rec['spec_status']}); script {rec['script']}. Frame {rec['frame']}.", "",
             "| Check | Result | Measured | Threshold | Z | B | Reason |", "|---|---|---|---|---|---|---|"]
    for r in rec["checks"]:
        reason = str(r["reason"]).replace("|", "/")[:160]
        lines.append(f"| {r['id']} | {r['result']} | {r['measured']} | {r['threshold']} | {r['z_result']} | {r['b_result']} | {reason} |")
    rep = rec["reported"]
    lines += ["", "| Check | Cause of red |", "|---|---|"] + [f"| {r['id']} | {r.get('cause')} |" for r in rec["checks"] if r["result"] != "pass"]
    lines += ["", "Reported (no threshold):",
              f"- Park tip {rep['park_tip_z_A']:.2f} z_A (entry plane {rep['entry_plane']}); highest class start {rep['start_tip_max_z_A']:.2f} z_A; "
              f"lift stroke {rep['lift_stroke_mm']:.2f} mm; S1-3 load plane {rep['load_plane']}"]
    for name, o in (rep.get("q9_options") or {}).items():
        lines.append(f"- Q9 {name}: park {o['park_tip_z_A']:.2f} z_A, stroke {o['lift_stroke']:.2f} mm, L " +
                     ", ".join(f"{k} {_f2(v)}" for k, v in o["L"].items()))
        for lab, e in (o.get("symbol_terms") or {}).items():
            lines.append(f"  - {name}, {lab}: {e}")
    lines += [
              f"- Collar top recomputed {rep['collar_top_recomputed_z_A']:.2f} z_A against params stop.collar_top_z {rep['collar_top_params_z_A']}",
              "- Park tip z_A by plane and core length: " + "; ".join(
                  f"{t}: " + ", ".join(f"{k.split('.')[-1]} {_f2(v)}" for k, v in d.items()) for t, d in rep["park_tip_by_plane_z_A"].items()),
              f"- Start tip minus capture-core top ({rep['capture_core_length_key']}) on the core stop: {rep['start_tip_minus_core_top_mm']:.2f} mm "
              f"(end tip + drill_advance_500core = {rep['end_tip_plus_advance_z_A']:.2f} z_A; core top {rep['core_top_on_core_stop_z_A']:.2f} z_A)"]
    for pid, v in rep["poses"].items():
        if v["highest_z_S"] is not None:
            lines.append(f"- {pid}: highest point {v['highest_z_S']:.2f} z_S, margin to the 2000 mm soft target {v['margin_to_soft_target']:.2f} mm (spec values, not drawn)")
    rd = rec.get("reported_drawn")
    if isinstance(rd, dict) and rd.get("rows"):
        lines += ["", f"## Reported values, drawn ({rec['script']} r{rec['rev']}; no threshold, never asserted)", "",
                  "| Quantity | Value | Basis |", "|---|---|---|"] + [f"| {q} | {v} | {b} |" for q, v, b in rd["rows"]]
    rpt = next((c for c in rec["checks"] if c["id"] == "RPT"), None)   # 1.3 step 0 R3: one row per declared item
    if rec.get("reported_items"):
        vals = (rd.get("items") if isinstance(rd, dict) else None) or {}
        lines += ["", "## Reported items (spec reported_items; RPT)", "", "| ID | Item | Value | Basis | Tag |", "|---|---|---|---|---|"]
        for it in rec["reported_items"]:
            v = vals.get(it.get("id")) if isinstance(vals.get(it.get("id")), dict) else {}
            cell = lambda x: "ABSENT" if x is None else str(x).replace("|", "/")  # noqa: E731
            lines.append(f"| {it.get('id')} | {cell(it.get('text'))} | {cell(v.get('value'))} | {cell(v.get('basis'))} | {cell(v.get('tag'))} |")
    elif rpt is not None:
        lines += ["", f"Reported items: {rpt['reason']}"]
    lines += ["", f"Files: " + ", ".join(f"{k} {v[:12]}" for k, v in rec["files_sha256"].items())]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- stale

def _dirs(args):
    docs = Path(args.docs_dir) if getattr(args, "docs_dir", None) else HERE
    wip = Path(args.wip_dir) if getattr(args, "wip_dir", None) else WIP
    return docs, wip


def _rev_of(p):
    return int(Path(p).stem.rsplit("_r", 1)[1])


def stale_records(docs, wip, include_unaccepted=False):
    """Records --stale checks: per sketch, the latest accepted record in docs/ without superseded_by (H1 d); with
    include_unaccepted, also every unaccepted record in wip/."""
    latest = {}
    for p in sorted(Path(docs).glob("s*_checks_r*.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        if not rec.get("accepted") or rec.get("superseded_by") is not None:
            continue
        s = rec.get("sketch", p.name.split("_")[0])
        if s not in latest or _rev_of(p) > _rev_of(latest[s][0]):
            latest[s] = (p, rec)
    out = list(latest.values())
    if include_unaccepted and Path(wip).is_dir():
        for p in sorted(Path(wip).glob("s*_checks_r*.json")):
            rec = json.loads(p.read_text(encoding="utf-8"))
            if not rec.get("accepted"):
                out.append((p, rec))
    return out


def stale_diffs(P, records):
    diffs = []
    for p, rec in records:
        for k, v in rec.get("keys_read", {}).items():
            live = P.get(k) if P.has(k) else "<missing>"
            if live != v["value"]:
                diffs.append(f"{Path(p).parent.name}/{Path(p).name}: {k} recorded {v['value']!r}, live {live!r}")
    return diffs


# ---------------------------------------------------------------- deps (1.4 step 0 R2; Step 1.3 gate G5 and its class)

# Records accepted before the deps rule (no deps field). Each entry of deps_exempt.json carries the deps that record would
# hold (the deps block of its re-record in wip/ by the same code and inputs: Loftsman P0L FIX 1, orchestrator ruling at
# P0f), and --stale reads them as the record's own: an exemption by name alone is refused (a difference). Any other
# accepted, unsuperseded record without deps fails, a later revision of an exempt sketch included (S1 r9, S2 r10,
# S3 r8 carry their own deps). s3_checks_r7.json stays the accepted S3 record until S3 r8 (orchestrator ruling at P0f).
DEPS_EXEMPT_FILE = HERE / "deps_exempt.json"


def load_deps_exempt(path=None):
    p = Path(path or DEPS_EXEMPT_FILE)
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


DEPS_EXEMPT = load_deps_exempt()


def _rel_here(p):
    p = Path(p).resolve()
    try:
        return str(p.relative_to(HERE)).replace("\\", "/")
    except ValueError:
        return p.name


def record_deps(spec_path, script, certifiers, specs_read=None, certifier_files=None):
    """deps of a sketch record: the spec and the script it ran ({path relative to docs/sketches/, sha256}); every other spec
    a check read at run time (spec_read; for a record with chains, the specs sym_lint reads: Loftsman P0L FIX 2); every
    accepted record a check resolved at run time (certifiers {sketch id: record path}: S3-3 through checks_s3._records,
    and the S2 tip-force report through checks_s2.accepted_s1_mass_report), each {sketch, path (record file name), rev,
    sha256, files} as read at run time, files being the side files read through that record ({path, sha256}; the S1
    mass report: Loftsman P0L FIX 3)."""
    out = {"spec": {"path": _rel_here(spec_path), "sha256": _sha(spec_path)},
           "script": {"path": _rel_here(script), "sha256": _sha(script)}, "spec_read": [], "certifiers": []}
    own = Path(spec_path).resolve()
    for q in sorted({Path(x).resolve() for x in (specs_read or [])}):
        if q != own:
            out["spec_read"].append({"path": _rel_here(q), "sha256": _sha(q)})
    for s, p in sorted(certifiers.items()):
        files = [{"path": Path(f).name, "sha256": _sha(f)} for f in sorted((certifier_files or {}).get(s) or [])]
        out["certifiers"].append({"sketch": s, "path": Path(p).name, "rev": _rev_of(p), "sha256": _sha(p), "files": files})
    return out


def stale_deps(docs, wip, records=None):
    """The --stale deps branch: (notes, differences). For each latest accepted, unsuperseded record in docs (or the
    records given): a record without deps reads the deps of its DEPS_EXEMPT entry (a note), fails when it has no entry
    or the entry carries no deps; the spec, script and spec_read SHA-256 are recomputed from the files at their recorded
    paths under docs; each certifier must be the latest accepted, unsuperseded record of its sketch in docs, at the
    recorded file name, with the recorded SHA-256, and each of its files at its recorded SHA-256."""
    docs = Path(docs)
    latest = {rec.get("sketch", Path(p).name.split("_")[0]): Path(p) for p, rec in stale_records(docs, wip)}
    recs = stale_records(docs, wip) if records is None else records
    notes, diffs = [], []
    for p, rec in recs:
        nm = Path(p).name
        deps = rec.get("deps")
        if deps is None:
            ex = DEPS_EXEMPT.get(nm)
            if ex is None:
                diffs.append(f"{nm}: deps not recorded (exempt: {', '.join(sorted(DEPS_EXEMPT)) or 'none'})")
                continue
            if not isinstance(ex, dict) or not isinstance(ex.get("deps"), dict):
                diffs.append(f"{nm}: deps not recorded and its exemption carries no deps (an exemption by name alone is refused; Loftsman P0L FIX 1)")
                continue
            notes.append(f"{nm}: deps not recorded, exempt with the deps of its re-record: {ex.get('note')}")
            deps = ex["deps"]
        for kind in ("spec", "script"):
            d = deps.get(kind) or {}
            f = docs / str(d.get("path") or "")
            if not d.get("path") or not f.is_file():
                diffs.append(f"{nm}: deps {kind} {d.get('path')!r} absent under {docs.name}/")
            elif _sha(f) != d.get("sha256"):
                diffs.append(f"{nm}: deps {kind} {d['path']} sha256 recorded {str(d.get('sha256'))[:12]}, live {_sha(f)[:12]}")
        for d in deps.get("spec_read") or []:
            f = docs / str(d.get("path") or "")
            if not f.is_file():
                diffs.append(f"{nm}: deps spec_read {d.get('path')!r} absent under {docs.name}/")
            elif _sha(f) != d.get("sha256"):
                diffs.append(f"{nm}: deps spec_read {d['path']} sha256 recorded {str(d.get('sha256'))[:12]}, live {_sha(f)[:12]}")
        for c in deps.get("certifiers") or []:
            cur = latest.get(c.get("sketch"))
            if cur is None:
                diffs.append(f"{nm}: deps certifier {c.get('sketch')} {c.get('path')}: no accepted, unsuperseded record of {c.get('sketch')}")
                continue
            if cur.name != c.get("path"):
                diffs.append(f"{nm}: deps certifier {c.get('sketch')} recorded {c.get('path')}, latest accepted is {cur.name} (certifier superseded)")
                continue
            if _sha(cur) != c.get("sha256"):
                diffs.append(f"{nm}: deps certifier {c.get('path')} sha256 recorded {str(c.get('sha256'))[:12]}, live {_sha(cur)[:12]}")
            for fd in c.get("files") or []:
                f = docs / str(fd.get("path") or "")
                if not f.is_file():
                    diffs.append(f"{nm}: deps certifier {c.get('sketch')} file {fd.get('path')!r} absent under {docs.name}/")
                elif _sha(f) != fd.get("sha256"):
                    diffs.append(f"{nm}: deps certifier {c.get('sketch')} file {fd['path']} sha256 recorded {str(fd.get('sha256'))[:12]}, live {_sha(f)[:12]}")
    return notes, diffs


def stale(args):
    P = Params(args.params, args.overlay)
    docs, wip = _dirs(args)
    recs = stale_records(docs, wip, args.include_unaccepted)
    diffs = stale_diffs(P, recs)
    for p, _ in recs:
        print(f"checked {p.parent.name}/{p.name}")
    for d in diffs:
        print("STALE", d)
    print(f"--stale: {len(recs)} record(s) checked, {len(diffs)} difference(s)")
    notes, ddiffs = stale_deps(docs, wip)   # 1.4 step 0 R2: deps branch on the accepted, unsuperseded records
    for n in notes:
        print("deps", n)
    for d in ddiffs:
        print("STALE deps", d)
    print(f"--stale deps: {len(stale_records(docs, wip))} record(s), {len(notes)} exempt, {len(ddiffs)} difference(s)")
    x1 = x1_lint()   # 1.2 (c): the shared-row premise runs with every --stale
    print(f"X1 {x1['result']}: {x1['reason']}")
    return 1 if diffs or ddiffs or x1["result"] != "pass" else 0


# ---------------------------------------------------------------- accept (H1)

def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _png_pixels_equal(a, b):
    import matplotlib.image as mpimg
    import numpy as np
    A, B = mpimg.imread(str(a)), mpimg.imread(str(b))
    return A.shape == B.shape and bool(np.array_equal(A, B))


def _json_field_diffs(a, b, prefix=""):
    """Leaf paths whose values differ between two JSON values (sorted)."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                out.append(f"{prefix}{k} ({'added' if k not in a else 'removed'})")
            else:
                out += _json_field_diffs(a[k], b[k], f"{prefix}{k}.")
        return out
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in _json_field_diffs(x, y, f"{prefix}{i}.")]
    return [] if a == b else [prefix.rstrip(".")]


def record_set(s, docs=None):
    """1.5 step 0 R4: the record set sketch s declares (checks_sN.py RECORD_SET, patterns with {rev}): the side files of a
    revision that a downstream check or a deps entry reads. Read from docs/checks_sN.py when docs holds one (temporary
    trees), else beside this file. None when the module or the declaration is absent."""
    for d in ([Path(docs)] if docs else []) + [HERE]:
        p = d / f"checks_{s}.py"
        if p.is_file():
            mod = load_module(p, f"checks_{s}" if d == HERE else f"checks_{s}_{abs(hash(str(d)))}")
            v = getattr(mod, "RECORD_SET", None)
            return None if v is None else list(v)
    return None


def downstream_side_files(s, docs, wip):
    """[(record, side file)] for every deps entry (certifier files of sketch s) in the records under docs and wip and in
    DEPS_EXEMPT: the side files of s that a downstream record reads."""
    out = []
    recs = []
    for d in (Path(docs), Path(wip)):
        for p in sorted(d.glob("s*_checks_r*.json")):
            try:
                recs.append((p.name, json.loads(p.read_text(encoding="utf-8")).get("deps")))
            except (OSError, ValueError):
                continue
    recs += [(n, (e or {}).get("deps")) for n, e in sorted(DEPS_EXEMPT.items()) if isinstance(e, dict)]
    for name, deps in recs:
        for c in (deps or {}).get("certifiers") or []:
            if c.get("sketch") == s:
                out += [(name, f.get("path")) for f in c.get("files") or []]
    return sorted(set(out))


def record_set_issues(s, k, base, docs, wip):
    """--accept precondition (R4): every file of the declared record set at rev k present in base (wip/, or docs/ for an
    in-place accept); a downstream deps entry naming a side file of the sketch that matches no declared pattern (at any
    rev) is refused, with or without a declaration (1.5 P0F, SE FIX 4: the ORCH-B class)."""
    decl = record_set(s, docs)
    ds = downstream_side_files(s, docs, wip)
    if decl is None:
        return [f"{s} declares no record set (checks_{s}.py RECORD_SET) and {r} deps names its side file {f}" for r, f in ds]
    pats = [re.compile("^" + re.escape(n).replace(re.escape("{rev}"), r"\d+") + "$") for n in decl]
    out = [f"record set of {s} r{k}: {n.format(rev=k)} absent in {Path(base).name}/" for n in decl
           if not (Path(base) / n.format(rev=k)).is_file()]
    out += [f"{r} deps names side file {f} of {s}, outside its declared record set {decl}" for r, f in ds
            if not any(p.match(Path(str(f)).name) for p in pats)]
    return out


def controls_current(path, root=None):
    """1.5 step 0 R5: (current, message) for a controls results file: current when (1) its harness_sha256 equals the live
    tree's (harness_sha256()) and (2) every read a row recorded (path relative to the project root, SHA-256) is present at
    that SHA-256 under root (default PROJECT_ROOT) (1.5 P0F, SE FIX 5: specs, params, overlay, scripts and the frozen
    trees are read, not fingerprinted). Reads of live-record-set files by rows that carry live_reads (reads_live
    controls) are not compared: an accept sets superseded_by on the old record."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as x:
        return False, f"controls record not current ({Path(path).name} unreadable: {type(x).__name__})"
    got = data.get("harness_sha256")
    live = harness_sha256()
    if got != live:
        return False, f"controls record not current ({Path(path).name} harness_sha256 {str(got)[:12]}, live tree {live[:12]})"
    root = Path(root or PROJECT_ROOT)
    shas, changed = {}, []
    for r in data.get("controls", []):
        for x in r.get("reads") or []:
            p = x.get("path")
            if not p or (r.get("live_reads") and LIVE_RECORD_RE.match(Path(p).name)):
                continue
            if p not in shas:
                q = root / p
                shas[p] = _sha(q) if q.is_file() else None
            if shas[p] != x.get("sha256"):
                changed.append((r.get("id"), p))
    if changed:
        files = sorted(set(p for _, p in changed))
        return False, (f"controls record not current ({Path(path).name}: {len(files)} read file(s) changed or absent since the run, "
                       f"{files[0]}{' (+' + str(len(files) - 1) + ')' if len(files) > 1 else ''}; first row {changed[0][0]})")
    return True, f"controls record current (harness_sha256 {live[:12]}; recorded reads unchanged)"


def revision_outputs(d, s, k, docs=None):
    """Outputs of revision k of sketch s in directory d: checks JSON, summary, PNGs, mass report, visual-gate file, and the
    declared record set (R4)."""
    d = Path(d)
    names = [record_name(s, k), f"{s}_summary_r{k}.md", f"{s}_mass_report_r{k}.json", f"{s}_visual_gate_r{k}.md"]
    names += [n.format(rev=k) for n in (record_set(s, docs) or []) if n.format(rev=k) not in names]
    out = [d / n for n in names if (d / n).is_file()]
    out += sorted(p for p in d.glob(f"{s}_*_r{k}.png"))
    return out


def harness_outputs(wip):
    """Verification records in wip/ that --accept copies up with the revision (R4-c): the --controls results and the
    --baseline record. Copied only when the wip/ controls run matched every control. No control figure or key is
    copied (1.4 step 0 R3: --m1-controls writes outside the project)."""
    wip = Path(wip)
    ctrl = wip / CONTROLS_RESULTS
    if not ctrl.is_file():
        return []
    if not controls_current(ctrl)[0]:   # 1.5 step 0 R5: a results file from another harness is never copied
        return []
    data = json.loads(ctrl.read_text(encoding="utf-8"))
    if any(r.get("match") != "yes" for r in data.get("controls", [])):
        return []
    out = [ctrl]
    if (wip / BASELINE).is_file():
        out.append(wip / BASELINE)
    return out


def _rel_to(p, base):
    return str(Path(p).relative_to(base)).replace("\\", "/")


def accept(s, k, note, docs, wip, out=print):
    """H1. Returns (exit code, message lines). Writes nothing when refused before the copy."""
    docs, wip = Path(docs), Path(wip)
    msgs = []

    def say(m):
        msgs.append(m)
        out(m)
    if not s or k is None:
        say("refused: --accept needs a sketch id and --rev")
        return 1, msgs
    if not str(note or "").strip():
        say("refused: empty note (--note \"<Design Notes ref>\")")
        return 1, msgs
    src = wip / record_name(s, k) if (wip / record_name(s, k)).is_file() else docs / record_name(s, k)
    if not src.is_file():
        say(f"refused: record {record_name(s, k)} absent in {wip} and {docs}")
        return 1, msgs
    rec = json.loads(src.read_text(encoding="utf-8"))
    bad = [f"{c['id']} {c['result']}" for c in rec.get("checks", []) if c.get("result") != "pass"]
    if not rec.get("checks"):
        bad.append("no checks in record")
    if not any(c.get("id") == "RPT" for c in rec.get("checks", [])):
        bad.append("RPT absent")   # 1.3 step 0 R3; SW P0S FIX 2: every record carries an RPT row
    if bad:
        say(f"refused: {src.name} has checks not pass: {', '.join(bad)}")
        return 1, msgs
    rsi = record_set_issues(s, k, src.parent, docs, wip)   # 1.5 step 0 R4: the declared record set is complete
    if rsi:
        for m in rsi:
            say(f"refused: {m}")
        return 1, msgs
    exs = x1_exemptions(specs_in(docs))   # 1.3 P4 (Loftsman (b) sign-off): no record is accepted while an exemption remains
    if exs:
        say(f"refused: x1_exempt remains on {len(exs)} row(s): " + ", ".join(f"{nm} {fid}" for nm, fid, _ in exs))
        return 1, msgs
    ups = revision_outputs(wip, s, k, docs) if src.parent == wip else []
    blocks, plan = [], []
    for p in ups:
        dst = docs / p.name
        if not dst.exists():
            plan.append((p, dst, "new"))
        elif p.suffix == ".png":
            if _sha(p) == _sha(dst):
                plan.append((p, dst, "byte-equal, kept"))
            elif _png_pixels_equal(p, dst):
                plan.append((p, dst, "pixel-equal, kept"))
            else:
                blocks.append(f"{p.name} differs in pixels from {dst} (drawn geometry moved: new revision)")
        else:
            plan.append((p, dst, "replace"))
    if blocks:
        for b in blocks:
            say(f"refused: {b}")
        return 1, msgs
    ctrl = wip / CONTROLS_RESULTS   # SW 1.2 (c) FIX 4: a revision is not accepted on a red harness
    cur_ok, cur_msg = controls_current(ctrl) if ctrl.is_file() else (False, "")
    if ctrl.is_file() and not cur_ok:   # 1.5 step 0 R5: read only a results file of the live harness; never copied
        say(cur_msg + "; copies nothing")
    if ctrl.is_file() and cur_ok:
        rows = json.loads(ctrl.read_text(encoding="utf-8")).get("controls", [])
        nbad = sum(1 for r in rows if r.get("match") != "yes")
        if nbad:
            say(f"refused: wip/ controls results: {nbad} mismatched ({CONTROLS_RESULTS}; re-run --controls)")
            return 1, msgs
    stamp = TIMESTAMP()
    rec.update({"accepted": True, "accepted_note": note.strip(), "accepted_at": stamp})
    src.write_text(json.dumps(rec, indent=1, default=str), encoding="utf-8")
    if not ups:
        say(f"flag set in {src} (no wip/ outputs; record accepted in place)")
    for p, dst, how in plan:
        if how == "replace":
            if p.suffix == ".json":
                fd = _json_field_diffs(json.loads(dst.read_text(encoding="utf-8")), json.loads(p.read_text(encoding="utf-8")))
                say(f"replace {dst.name}: {len(fd)} differing field(s): " + "; ".join(fd))
            else:
                ol, nl = dst.read_text(encoding="utf-8").splitlines(), p.read_text(encoding="utf-8").splitlines()
                dl = [i + 1 for i in range(max(len(ol), len(nl)))
                      if (ol[i] if i < len(ol) else None) != (nl[i] if i < len(nl) else None)]
                say(f"replace {dst.name}: {len(dl)} differing line(s): {dl[:40]}")
        if how in ("new", "replace"):
            shutil.copyfile(p, dst)
            eq = _sha(p) == _sha(dst)
            say(f"copied {p.name} -> {dst}: SHA-256 {'equal' if eq else 'DIFFERENT'} {_sha(dst)[:16]}")
            if not eq:
                say("refused after copy: SHA-256 mismatch")
                return 1, msgs
        else:
            say(f"kept {dst.name} ({how})")
    for p in harness_outputs(wip):   # R4-c: committed control records change only here (or at the Manager close)
        dst = docs / p.relative_to(wip)
        if dst.exists() and _sha(p) == _sha(dst):
            say(f"kept {_rel_to(dst, docs)} (byte-equal)")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, dst)
        eq = _sha(p) == _sha(dst)
        say(f"copied {_rel_to(p, wip)} -> {_rel_to(dst, docs)}: SHA-256 {'equal' if eq else 'DIFFERENT'} {_sha(dst)[:16]}")
        if not eq:
            say("refused after copy: SHA-256 mismatch")
            return 1, msgs
    for p in sorted(docs.glob(f"{s}_checks_r*.json")):
        if _rev_of(p) >= k:
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        if r.get("accepted") and r.get("superseded_by") is None:
            r["superseded_by"] = k
            p.write_text(json.dumps(r, indent=1, default=str), encoding="utf-8")
            say(f"{p.name}: superseded_by {k} (flag kept)")
    say(f"accepted {s} r{k}: note {note.strip()!r}, at {stamp}")
    return 0, msgs


def accept_cmd(args):
    docs, wip = _dirs(args)
    rc, _ = accept(args.accept, args.rev if args.rev_given else None, args.note, docs, wip)
    return rc


# ---------------------------------------------------------------- baseline

BASELINE = "baseline_red.json"


def _rel(p):
    try:
        return str(Path(p).relative_to(HERE)).replace("\\", "/")
    except ValueError:
        return str(p)


def baseline(args):
    s = args.baseline
    ctrl_path = find_output(CONTROLS_RESULTS)
    ctrl = json.loads(ctrl_path.read_text(encoding="utf-8"))
    r0_path = find_output(record_name(s, 0))
    if not r0_path.is_file():
        print(f"--baseline {s}: {record_name(s, 0)} absent in wip/ and docs/sketches/")
        return 1
    r0 = json.loads(r0_path.read_text(encoding="utf-8"))
    rows = [{"id": r["id"], "run": 1, "control": r["control"], "expected": r["expected"], "observed": r["observed"],
             "reason": r["reason"], "match": r["match"]} for r in ctrl["controls"]]
    exp, causes = sketch_table(s, "STUB_EXPECT"), sketch_table(s, "STUB_CAUSE")
    run2 = []
    for r in r0["checks"]:
        if r["id"] in exp.get("guard", []):
            e, ok = "green (guard)", r["result"] == "pass"
        elif r["id"] in exp.get("red", []):
            want_cause = causes.get(r["id"], ("content", "red (content)"))
            e = want_cause[1]
            ok = r["result"] == "fail" and r.get("cause") == want_cause[0] and "missing file" not in r["reason"]
        else:
            e, ok = "unlisted", False
        obs = "green" if r["result"] == "pass" else ("red" if r["result"] == "fail" else "error")
        run2.append({"id": r["id"], "run": 2, "sketch": s, "expected": e,
                     "observed": obs + (f" ({r.get('cause')})" if obs == "red" else ""), "reason": r["reason"],
                     "match": "yes" if ok else "no"})
    prior_path = find_output(BASELINE)
    prior = json.loads(prior_path.read_text(encoding="utf-8")) if prior_path.is_file() else {}
    # run 2 per sketch (H3): other sketches' run 2 carry over from the prior record; a pre-H3 record holds S1 run 2 only.
    if "run2_by_sketch" in prior:
        prev = prior["run2_by_sketch"]
    else:
        prev = {"s1": prior["run2"]} if prior.get("run2") else {}
    by_sketch = {k: v for k, v in prev.items() if k != s}
    rows_prev = [r for r in prior.get("checks", []) if r.get("run") == 2 and r.get("sketch") not in (None, s)]
    by_sketch[s] = {"source": _rel(r0_path), "at": r0["timestamp"], "spec_status": r0["spec_status"],
                    "matched": sum(r["match"] == "yes" for r in run2), "total": len(run2)}
    out = {"timestamp": TIMESTAMP(), "run1": {"source": _rel(ctrl_path), "at": ctrl["timestamp"], **ctrl["summary"]},
           "run2": by_sketch[s], "run2_by_sketch": by_sketch, "checks": rows + rows_prev + run2}
    if prior:   # keep earlier records under a dated key (1.1 (c) task 4)
        hist = prior.pop("prior", {})
        hist[f"{prior.get('timestamp', 'undated')} (spec {prior.get('run2', {}).get('spec_status')})"] = prior
        out["prior"] = hist
    dst = output_path(BASELINE)
    dst.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"wrote {_rel(dst)} (prior from {_rel(prior_path)})")
    print(json.dumps({k: out[k] for k in ("run1", "run2")}, indent=1))
    return 0 if all(r["match"] == "yes" for r in rows + run2) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="sketch checks")
    ap.add_argument("sketch", nargs="?")
    ap.add_argument("--rev", type=int)
    ap.add_argument("--stale", action="store_true")
    ap.add_argument("--include-unaccepted", action="store_true")
    ap.add_argument("--controls", action="store_true")
    ap.add_argument("--jobs", type=int, help="--controls worker processes (default min(cpu_count - 2, 12))")
    ap.add_argument("--only", help="--controls subset: comma-separated id globs or check ids; PARTIAL, not a record")
    ap.add_argument("--manifest", help="--controls on another manifest (runner controls); results beside it")
    ap.add_argument("--fast", action="store_true", help="--controls fast tier (fixtures/fast.yaml); PARTIAL, not a record")
    ap.add_argument("--changed", nargs="*", metavar="FILE", help="--controls selector (reads of the last full results); PARTIAL, not a record")
    ap.add_argument("--no-draw-cache", action="store_true", help="--controls without the disk drawing cache (DRAW-Z comparison)")
    ap.add_argument("--m1-controls", action="store_true", help="draw the four M1 reviewer control figures, blinded")
    ap.add_argument("--out", help="--m1-controls: empty output folder for the figures")
    ap.add_argument("--key", help="--m1-controls: key JSON path, outside the project root and the out folder")
    ap.add_argument("--baseline", metavar="sN")
    ap.add_argument("--accept", metavar="sN")
    ap.add_argument("--note")
    ap.add_argument("--params")
    ap.add_argument("--overlay")
    ap.add_argument("--docs-dir")
    ap.add_argument("--wip-dir")
    a = ap.parse_args(argv)
    a.rev_given = a.rev is not None
    if a.rev is None:
        a.rev = 0
    if a.accept:
        return accept_cmd(a)
    if a.m1_controls:
        return m1_controls_cmd(a)
    if a.controls:
        return controls(a)
    if a.stale:
        return stale(a)
    if a.baseline:
        return baseline(a)
    if a.sketch:
        return run_sketch(a)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
