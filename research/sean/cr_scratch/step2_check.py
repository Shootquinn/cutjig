"""Step 2 scripted cross-check X2-1 to X2-6 (contributor gameplan (sean) detail 2; Design Note 45 item 2: X2-6 adopted).

  step2_check.py [--record PATH] [--sketches DIR] [--json OUT]
      the record (default research/sean/cr_scratch/step2_lift_decision.md) against the accepted sketch files in DIR
      (default docs/sketches). Exit 0 when every check is pass or deferred (X2-3 S5 branch before S5 is accepted), else 1.
  step2_check.py --controls [--only ID,ID] [--sketches DIR] [--json OUT]
      every Z and B control: fixtures built at run time from copies of the accepted files in one per-run temp root under
      TMP (removed at exit); fixture records from research/sean/cr_scratch/step2_fixtures/. A Z matches on its expected
      result; a B matches on result fail, its reason substring and its planted count of issues of its kind. Exit 0 when
      every control matches.

Read-only on DIR. Values come from the accepted files (keys_read, specs, checks, reported_drawn); no check holds a value
literal of an accepted file. The record format is fixed for Step 2 (sections "1 Decision table", "2 Cited values").
Branch markers "# BRANCH <id>" name each firing branch; each B control names the branch it plants.
X2-6 Field: a JSON path or RPT item id; an RPT text item takes "<item>:<anchor>" and its printed numbers match, in
order, the numbers that follow the first occurrence of the anchor in the item text.
The X2-5 controls run on the Z record re-based to the latest accepted revisions in DIR; X2-6-Z stays pinned.

Frozen set (Step 8.2, Design Note 55 (2)): when a sketch has no accepted, unsuperseded record, its latest accepted record
whose superseded_by starts with FROZEN_MARK stands in as history (X2-1, X2-2, X2-4, X2-6 read it). X2-3 retires on a
frozen S6 (R2-4 replaced by the 12.4 layout; S5 r2 closed unaccepted). X2-5 runs its frozen branch: every cited revision
carries the freeze mark and --stale checks 0 records with exit 0. Result "retired" counts as pass for the exit code.
"""
import argparse
import atexit
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DEFAULT_RECORD = HERE / "step2_lift_decision.md"
DEFAULT_SKETCHES = ROOT / "docs" / "sketches"
FIXTURES = HERE / "step2_fixtures"
CHECK_SKETCH = DEFAULT_SKETCHES / "check_sketch.py"   # --stale runs from here with --docs-dir <DIR> (it finds params.yaml)

DECISION_HEADER = ["ID", "Item", "Options", "Choice", "Reason", "Sketch revision", "Check ID or source", "Owner", "Due",
                   "Quinn"]
CITED_HEADER = ["Quantity", "Value", "Record", "Field"]
CHECK_IDS = ["X2-1", "X2-2", "X2-3", "X2-4", "X2-5", "X2-6"]
S5_DEFERRED = "S5 branch deferred to 1.6 close"
FROZEN_MARK = "Quinn 12.4 layout"   # superseded_by of the Step 8.2 freeze (Design Note 55 (2))


def is_frozen(rec):
    return bool(rec) and rec.get("accepted") is True and str(rec.get("superseded_by") or "").startswith(FROZEN_MARK)
NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")


# ---------------------------------------------------------------- record

def _cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _is_sep(cells):
    return all(re.fullmatch(r":?-{3,}:?", c or "") for c in cells)


class Record:
    """The Step 2 record parsed: decision rows by ID, cited-values lines, header verdicts."""

    def __init__(self, path):
        self.path = Path(path)
        self.exists = self.path.is_file()
        self.sections = {}
        self.rows, self.cited = {}, []
        self.table_issue = self.cited_issue = None
        if not self.exists:
            return
        cur = None
        for line in self.path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#+\s*(\d+)\s+(.*?)\s*$", line)
            if m:
                cur = m.group(1)
                self.sections[cur] = {"title": m.group(2), "lines": []}
                continue
            if cur is not None:
                self.sections[cur]["lines"].append(line)
        self.rows, self.table_issue = self._table("1", "Decision table", DECISION_HEADER, key="ID")
        cited, self.cited_issue = self._table("2", "Cited values", CITED_HEADER)
        self.cited = cited

    def _table(self, num, title, header, key=None):
        sec = self.sections.get(num)
        if sec is None or not sec["title"].startswith(title):
            return ({} if key else []), f"section '{num} {title}' absent"
        tlines = [l for l in sec["lines"] if l.strip().startswith("|")]
        if not tlines:
            return ({} if key else []), f"section '{num} {title}' has no table"
        if _cells(tlines[0]) != header:
            return ({} if key else []), f"section '{num} {title}' table header differs from | {' | '.join(header)} |"
        out = {} if key else []
        for l in tlines[1:]:
            c = _cells(l)
            if _is_sep(c):
                continue
            c = (c + [""] * len(header))[:len(header)]
            row = dict(zip(header, c))
            if key:
                out[row[key]] = row
            else:
                out.append(row)
        return out, None


# ---------------------------------------------------------------- sketches (read-only)

class Sketches:
    def __init__(self, d):
        self.d = Path(d)
        self._recs = None
        self._specs = {}

    def records(self):
        if self._recs is None:
            self._recs = {}
            for p in sorted(self.d.glob("s*_checks_r*.json")):
                try:
                    self._recs[p.name] = json.loads(p.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    self._recs[p.name] = None
        return self._recs

    def latest_accepted(self, sketch):
        """(name, record): the latest accepted, unsuperseded record of a sketch (check_sketch.stale_records rule); with
        none, the latest record frozen at Step 8.2 (is_frozen), as history."""
        live = self._latest(sketch, lambda rec: rec.get("accepted") and rec.get("superseded_by") is None)
        return live if live[0] else self._latest(sketch, is_frozen)

    def frozen(self, sketch):
        name, rec = self.latest_accepted(sketch)
        return is_frozen(rec)

    def _latest(self, sketch, keep):
        best = None
        for name, rec in self.records().items():
            if not rec or not keep(rec):
                continue
            if rec.get("sketch", name.split("_")[0]) != sketch:
                continue
            rev = int(Path(name).stem.rsplit("_r", 1)[1])
            if best is None or rev > best[0]:
                best = (rev, name, rec)
        return (best[1], best[2]) if best else (None, None)

    def spec(self, name):
        if name not in self._specs:
            p = self.d / name
            self._specs[name] = yaml.safe_load(p.read_text(encoding="utf-8")) if p.is_file() else None
        return self._specs[name]

    def spec_of(self, sketch):
        name, rec = self.latest_accepted(sketch)
        return self.spec(rec.get("spec") or f"{sketch}_spec.yaml") if rec else None


def _check(rec, cid):
    for c in (rec or {}).get("checks", []):
        if c.get("id") == cid:
            return c
    return None


def _g(v):
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


def _norm(s):
    return re.sub(r"\s+", " ", str(s)).strip().lower()


# ---------------------------------------------------------------- results

def _result(cid, issues, cause=None, extra=None, deferred=None):
    if cause:
        res, reason = "fail", cause
    elif issues:
        res, reason = "fail", "; ".join(i["text"] for i in issues)
    elif deferred:
        res, reason = "deferred", deferred
    else:
        res, reason = "pass", "clean"
    out = {"id": cid, "result": res, "reason": reason, "n_issues": len(issues), "cause": cause,
           "issues": issues, "kinds": dict(Counter(i["kind"] for i in issues))}
    if extra:
        out.update(extra)
    return out


def _issue(kind, text):
    return {"kind": kind, "text": text}


def _row_gate(cid, record, row_id, need_choice=True):
    """(row, cause): the record row a check needs, or the cause it is red by."""
    if not record.exists:
        return None, f"record missing: {record.path}"
    if record.table_issue:
        return None, f"row absent: {record.table_issue}"
    row = record.rows.get(row_id)
    if row is None:
        return None, f"row absent: {row_id}"
    if need_choice and not row["Choice"]:
        return None, f"choice empty: {row_id} (owner {row['Owner'] or '-'}, due {row['Due'] or '-'})"
    return row, None


# ---------------------------------------------------------------- X2-1 screw size

def x2_1(record, sk, ctx):
    row, cause = _row_gate("X2-1", record, "R2-6")
    if cause:
        return _result("X2-1", [], cause)
    name3, rec3 = sk.latest_accepted("s3")
    if rec3 is None:
        return _result("X2-1", [], "no accepted S3 record")
    kr = rec3.get("keys_read", {})
    try:
        desig = f"Tr{_g(kr['jackscrew.nominal']['value'])}x{_g(kr['jackscrew.lead']['value'])}"
    except KeyError as e:
        return _result("X2-1", [], f"{name3} keys_read lacks {e}")
    spec = sk.spec(rec3.get("spec") or "s3_spec.yaml") or {}
    issues = []
    screws = [r for r in spec.get("features", []) if re.fullmatch(r"screw_[a-z]", str(r.get("id", "")))]
    for r in screws:
        if desig not in str(r.get("name", "")):   # BRANCH X2-1a
            issues.append(_issue("spec_screw", f"{rec3.get('spec')} row {r['id']} name '{r.get('name')}' does not name {desig} (overlay jackscrew.nominal, lead)"))
    if not screws:
        issues.append(_issue("spec_screw", f"{rec3.get('spec')} has no screw_* row"))
    toks = [re.sub(r"\s+", "", t) for t in re.findall(r"\bTr\s*\d+(?:\.\d+)?\s*x\s*\d+(?:\.\d+)?", row["Choice"], re.I)]
    wrong = [t for t in toks if t.lower() != desig.lower()]
    for t in wrong:
        if True:   # BRANCH X2-1b
            issues.append(_issue("record_screw", f"R2-6 names {t}; accepted S3 ({name3}) draws {desig}"))
    if not toks:
        issues.append(_issue("record_screw", f"R2-6 choice names no Tr screw; accepted S3 ({name3}) draws {desig}"))
    s32 = _check(rec3, "S3-2")
    if s32 is None or s32.get("result") != "pass":   # BRANCH X2-1c
        issues.append(_issue("s3_2_result", f"{name3} S3-2 result {None if s32 is None else s32.get('result')!r}, not pass"))
    c = (spec.get("s3_checks") or {}).get("S3-2") or {}
    mounting, kkey, sfkey, cases = c.get("mounting"), (c.get("column") or {}).get("K"), c.get("sf"), c.get("cases") or []
    try:
        K, sf = kr[kkey]["value"], kr[sfkey]["value"]
        text = rec3["reported_drawn"]["items"]["pcr_margin"]["value"]
    except (KeyError, TypeError) as e:
        issues.append(_issue("margin_missing", f"{name3} lacks the S3-2 margin inputs ({e})"))
        return _result("X2-1", issues, extra={"designation": desig})
    seg = next((s for s in text.split(" | ") if s.startswith(f"{mounting} (K {_g(K)},")), None)
    margins = {}
    if seg is None:
        issues.append(_issue("margin_missing", f"{name3} RPT pcr_margin has no '{mounting} (K {_g(K)}' segment (drawn mounting)"))
    else:
        per = seg.split("; two-screw")[0]
        for case in cases:
            m = re.search(rf"\b{re.escape(case)} (-?\d+(?:\.\d+)?)", per)
            if m is None:
                if True:   # BRANCH X2-1e
                    issues.append(_issue("margin_missing", f"{name3} pcr_margin {mounting}: case {case} absent"))
                continue
            margins[case] = float(m.group(1))
            if margins[case] < sf:   # BRANCH X2-1d
                issues.append(_issue("margin_below_sf", f"{name3} pcr_margin {mounting} (K {_g(K)}) {case} {m.group(1)} below SF {_g(sf)}"))
    return _result("X2-1", issues, extra={"designation": desig, "mounting": mounting, "K": K, "sf": sf, "margins": margins})


# ---------------------------------------------------------------- X2-2 sync method

def x2_2(record, sk, ctx):
    row, cause = _row_gate("X2-2", record, "R2-1")
    if cause:
        return _result("X2-2", [], cause)
    name3, rec3 = sk.latest_accepted("s3")
    if rec3 is None:
        return _result("X2-2", [], "no accepted S3 record")
    spec = sk.spec(rec3.get("spec") or "s3_spec.yaml") or {}
    call = next((r for r in spec.get("features", []) if r.get("id") == "sync_callout"), None)
    if call is None or not call.get("keys"):
        return _result("X2-2", [_issue("spec", f"{rec3.get('spec')} has no sync_callout row with keys")])
    key = (call.get("label") or {}).get("key") or call["keys"][0]
    method = (rec3.get("keys_read", {}).get(key) or {}).get("value")
    if method is None:
        return _result("X2-2", [_issue("spec", f"{name3} keys_read lacks {key}")])
    issues = []
    if _norm(method) not in _norm(row["Choice"]):   # BRANCH X2-2a
        issues.append(_issue("method_mismatch", f"R2-1 choice does not carry {key} '{method}' (accepted S3 sync_callout, {name3})"))
    return _result("X2-2", issues, extra={"method": method})


# ---------------------------------------------------------------- X2-3 ring guidance members

def x2_3(record, sk, ctx):
    row, cause = _row_gate("X2-3", record, "R2-4")
    if cause:
        return _result("X2-3", [], cause)
    members = list(dict.fromkeys(re.findall(r"\b(?:rail|carriage|ring_ear)_[a-z]\b", row["Choice"])))
    if not members:
        return _result("X2-3", [], "R2-4 choice names no rail_*, carriage_* or ring_ear_* member")
    name6, rec6 = sk.latest_accepted("s6")
    if rec6 is None:
        return _result("X2-3", [], "no accepted S6 record")
    if is_frozen(rec6):   # BRANCH X2-3f
        out = _result("X2-3", [], extra={"members": members, "s6_record": name6})
        out.update({"result": "retired", "reason": f"{name6} frozen ({rec6.get('superseded_by')}): R2-4 replaced by the "
                    "12.4 rails (step2_lift_decision.md section 6); S5 r2 closed unaccepted, no S5 branch"})
        return out
    spec = sk.spec(rec6.get("spec") or "s6_spec.yaml") or {}
    ids = {str(r.get("id")) for r in spec.get("features", [])}
    s63 = _check(rec6, "S6-3")
    linked = set()
    for l in (s63 or {}).get("listed") or []:
        parts = str(l).split()
        if len(parts) >= 2:
            linked.update(parts[1].split("|"))
    issues = []
    for m in members:
        if m not in ids:   # BRANCH X2-3a
            issues.append(_issue("absent_s6_spec", f"R2-4 member {m} is not a row id of {rec6.get('spec')}"))
        if m not in linked:   # BRANCH X2-3c
            issues.append(_issue("absent_s6_3_links", f"R2-4 member {m} is not in the S6-3 listed links of {name6}"))
    if s63 is None or s63.get("result") != "pass":   # BRANCH X2-3b
        issues.append(_issue("s6_3_result", f"{name6} S6-3 result {None if s63 is None else s63.get('result')!r}, not pass"))
    name5, rec5 = sk.latest_accepted("s5")
    branches = {"s6": "fail" if issues else "pass"}
    deferred = None
    if rec5 is None:
        branches["s5"] = "deferred"
        deferred = S5_DEFERRED
    else:
        alloc = rec5.get("allocation")
        if not isinstance(alloc, list):   # BRANCH X2-3e
            issues.append(_issue("s5_format", f"{name5} carries no allocation list (Step 2 interface ASSUMED: allocation [{{member, stock}}])"))
        if isinstance(alloc, list):
            have = {str(a.get("member")) for a in alloc if isinstance(a, dict)}
            for m in members:
                if m not in have:   # BRANCH X2-3d
                    issues.append(_issue("absent_s5", f"R2-4 member {m} is not allocated in {name5}"))
        branches["s5"] = "fail" if any(i["kind"] in ("absent_s5", "s5_format") for i in issues) else "pass"
    return _result("X2-3", issues, deferred=deferred, extra={"members": members, "branches": branches,
                                                              "s5_record": name5})


# ---------------------------------------------------------------- X2-4 motors against stock

def x2_4(record, sk, ctx):
    row, cause = _row_gate("X2-4", record, "R2-7")
    if cause:
        return _result("X2-4", [], cause)
    roles = {}
    for s in ("s3", "s6"):
        spec = sk.spec_of(s)
        if spec is None:
            return _result("X2-4", [], f"no accepted {s.upper()} spec")
        for r in spec.get("features", []):
            m = re.match(r"^NEMA\s*(\d+)\b", str(r.get("name", "")))
            if m and re.fullmatch(r"[a-z0-9]+_[a-z]", str(r.get("id", ""))):
                roles[r["id"]] = m.group(1)
    required = Counter(roles.values())
    if not required:
        return _result("X2-4", [], "no NEMA motor rows in the accepted S3 and S6 specs")
    text = row["Choice"]
    plan = re.search(r"shortfall\s*:\s*\S", text + " " + row["Reason"], re.I)
    issues, on_hand = [], {}
    for cls in sorted(set(re.findall(r"NEMA\s*(\d+)\s*[x×]\s*\d+", text))):
        if cls not in required:   # BRANCH X2-4c
            issues.append(_issue("role_lost", f"R2-7 names NEMA {cls}; the accepted S3 and S6 specs carry no row named 'NEMA {cls} ...' (role rows lost or renamed)"))
    for cls, req in sorted(required.items()):
        m = re.search(rf"NEMA\s*{cls}\s*[x×]\s*(\d+)", text)
        if m is None:
            if True:   # BRANCH X2-4a
                issues.append(_issue("count_missing", f"R2-7 states no NEMA {cls} on-hand count (required {req}: {', '.join(sorted(k for k, v in roles.items() if v == cls))})"))
            continue
        on_hand[cls] = int(m.group(1))
        if on_hand[cls] < req and not plan:   # BRANCH X2-4b
            issues.append(_issue("shortfall_no_plan", f"NEMA {cls} on hand {on_hand[cls]} < required {req} and R2-7 states no 'shortfall:' plan"))
    return _result("X2-4", issues, extra={"required": dict(required), "on_hand": on_hand,
                                           "roles": dict(sorted(roles.items()))})


# ---------------------------------------------------------------- X2-5 cited revisions current

def _citations(record):
    cites = {}
    for r in record.rows.values():
        for s, k in re.findall(r"\bS(\d+)\s*r(\d+)\b", r["Sketch revision"]):
            cites.setdefault((f"s{s}", int(k)), f"{r['ID']} Sketch revision")
    for c in record.cited:
        m = re.match(r"^(s\d+)_.*_r(\d+)\.json$", c["Record"].strip())
        if m:
            cites.setdefault((m.group(1), int(m.group(2))), f"Cited values {c['Record']}")
    return cites


def run_stale(sketches_dir, ctx):
    key = str(Path(sketches_dir).resolve())
    cache = ctx.setdefault("stale_cache", {})
    if key in cache:
        return cache[key]
    t0 = time.time()
    p = subprocess.run([sys.executable, str(CHECK_SKETCH), "--stale", "--docs-dir", key], capture_output=True,
                       text=True, cwd=str(ROOT), env=os.environ.copy())
    out = {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr[-2000:], "seconds": round(time.time() - t0, 1)}
    cache[key] = out
    ctx.setdefault("stale_runs", []).append({"dir": key, "returncode": p.returncode, "seconds": out["seconds"]})
    return out


def x2_5(record, sk, ctx):
    if not record.exists:
        return _result("X2-5", [], f"record missing: {record.path}")
    if record.table_issue:
        return _result("X2-5", [], f"row absent: {record.table_issue}")
    cites = _citations(record)
    issues = []
    if any(sk.frozen(s) for s in ("s1", "s2", "s3", "s4", "s6")):
        return x2_5_frozen(record, sk, ctx, cites)
    chain_ids = [("s3", "S3-3")] + [("s6", f"S6-{i}") for i in range(3, 8)]
    for s, cid in chain_ids:
        name, rec = sk.latest_accepted(s)
        c = _check(rec, cid)
        if c is None or c.get("result") != "pass":   # BRANCH X2-5d
            issues.append(_issue("chain_check", f"{name or s.upper() + ' (none accepted)'} {cid} result {None if c is None else c.get('result')!r}, not pass"))
    if not cites:
        return _result("X2-5", issues, "row absent: no Sketch revision or Cited values record cited")
    st = run_stale(sk.d, ctx)
    lines = st["stdout"].splitlines()
    for (s, k), where in sorted(cites.items()):
        name = f"{s}_checks_r{k}.json"
        rec = sk.records().get(name)
        tag = f"{s.upper()} r{k} ({where})"
        if rec is None:
            if True:   # BRANCH X2-5e
                issues.append(_issue("record_absent", f"{tag}: {name} absent or unreadable in {sk.d.name}/"))
            continue
        if not rec.get("accepted"):   # BRANCH X2-5f
            issues.append(_issue("not_accepted", f"{tag}: {name} accepted {rec.get('accepted')!r}"))
            continue
        if rec.get("superseded_by") is not None:   # BRANCH X2-5b
            issues.append(_issue("superseded", f"{tag}: {name} superseded_by {rec.get('superseded_by')!r}"))
            continue
        for l in lines:
            if l.startswith("STALE deps "):
                if l[len("STALE deps "):].startswith(name + ":"):
                    issues.append(_issue("stale_deps", f"{tag}: {l}"))
            elif l.startswith("STALE "):
                if re.match(rf"^STALE [^:]*/{re.escape(name)}: ", l):   # BRANCH X2-5a
                    issues.append(_issue("stale_key", f"{tag}: {l[len('STALE '):]}"))
    x1 = [l for l in lines if l.startswith("X1 ")]
    if x1 and not x1[0].startswith("X1 pass"):
        issues.append(_issue("x1", f"--stale {x1[0]}"))
    if st["returncode"] != 0 and not issues:
        issues.append(_issue("stale_run", f"--stale exit {st['returncode']} with no difference parsed: {st['stderr'][-300:]}"))
    return _result("X2-5", issues, extra={"cited": [f"{s.upper()} r{k}" for s, k in sorted(cites)],
                                           "stale_returncode": st["returncode"], "stale_seconds": st["seconds"]})


def x2_5_frozen(record, sk, ctx, cites):
    """Frozen branch: every cited revision is the frozen record of its sketch; --stale checks 0 records, exit 0."""
    issues = []
    for (s, k), where in sorted(cites.items()):
        name = next((n for n in (f"{s}_checks_r{k}.json",) if n in sk.records()), None)
        rec = sk.records().get(name) if name else None
        tag = f"{s.upper()} r{k} ({where})"
        if rec is None:
            issues.append(_issue("record_absent", f"{tag}: {s}_checks_r{k}.json absent in {sk.d.name}/"))
        elif not is_frozen(rec):   # BRANCH X2-5g
            issues.append(_issue("not_frozen", f"{tag}: {name} superseded_by {rec.get('superseded_by')!r}, not the Step 8.2 freeze"))
    for s in ("s1", "s2", "s3", "s4", "s6"):
        if not sk.frozen(s):   # BRANCH X2-5h
            issues.append(_issue("live_record", f"{s.upper()}: latest accepted record {sk.latest_accepted(s)[0]} is live in a frozen set"))
    st = run_stale(sk.d, ctx)
    m = re.search(r"--stale: (\d+) record\(s\) checked, (\d+) difference", st["stdout"])
    if st["returncode"] != 0 or m is None or m.group(1) != "0":   # BRANCH X2-5i
        issues.append(_issue("stale_run", f"--stale exit {st['returncode']}, {m.group(0) if m else 'no summary line'}"))
    return _result("X2-5", issues, extra={"frozen": True, "cited": [f"{s.upper()} r{k}" for s, k in sorted(cites)],
                                           "stale_returncode": st["returncode"], "stale_seconds": st["seconds"]})


# ---------------------------------------------------------------- X2-6 cited values

def _resolve(obj, path):
    """Value at a dotted path; a dict key may itself hold dots (longest match first); list[ID] selects by id;
    '*' maps over a dict's values or a list. Raises KeyError when the path does not resolve."""
    toks = path.split(".")

    def walk(o, i):
        if i == len(toks):
            return o
        t = toks[i]
        if t == "*":
            vals = ([v for k, v in o.items() if k != "superseded_by"] if isinstance(o, dict)
                    else o if isinstance(o, list) else None)   # the Step 8.2 freeze field is not a pose
            if vals is None:
                raise KeyError(path)
            return [walk(v, i + 1) for v in vals]
        m = re.fullmatch(r"(.*)\[([^\]]+)\]", t)
        if m:
            base = o.get(m.group(1)) if isinstance(o, dict) else None
            if not isinstance(base, list):
                raise KeyError(path)
            sel = m.group(2)
            for el in base:
                if isinstance(el, dict) and str(el.get("id")) == sel:
                    return walk(el, i + 1)
            if sel.isdigit() and int(sel) < len(base):
                return walk(base[int(sel)], i + 1)
            raise KeyError(path)
        if isinstance(o, dict):
            for j in range(len(toks), i, -1):
                k = ".".join(toks[i:j])
                if k in o:
                    return walk(o[k], j)
        if isinstance(o, list) and t.isdigit() and int(t) < len(o):
            return walk(o[int(t)], i + 1)
        raise KeyError(path)

    return walk(obj, 0)


def _field_value(rec, field):
    try:
        return _resolve(rec, field)
    except KeyError:
        items = ((rec.get("reported_drawn") or {}).get("items") or {}) if isinstance(rec, dict) else {}
        if field in items:
            return items[field].get("value")
        raise


def _tol(s):
    d = len(s.split(".")[1]) if "." in s else 0
    return 0.5 * 10 ** (-d) + 1e-9


def _flat_nums(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return [float(v)]
    if isinstance(v, list):
        out = []
        for x in v:
            n = _flat_nums(x)
            if n is None:
                return None
            out += n
        return out
    return None


def x2_6(record, sk, ctx):
    if not record.exists:
        return _result("X2-6", [], f"record missing: {record.path}")
    if record.cited_issue:
        return _result("X2-6", [], f"row absent: {record.cited_issue}")
    if not record.cited:
        return _result("X2-6", [], "row absent: Cited values table has no line")
    issues, n_nums = [], 0
    for c in record.cited:
        tag = f"'{c['Quantity']}' {c['Value']} ({c['Record']} {c['Field']})"
        p = sk.d / c["Record"].strip()
        if not c["Record"].strip() or not p.is_file():
            if True:   # BRANCH X2-6c
                issues.append(_issue("record_absent", f"{tag}: record absent in {sk.d.name}/"))
            continue
        rec = json.loads(p.read_text(encoding="utf-8"))
        vals, anchored, bad, why = [], False, None, "does not resolve"
        for f in [x.strip() for x in c["Field"].split(",") if x.strip()]:
            path, anchor = (f.split(":", 1) + [""])[:2]
            anchor = anchor.strip()
            try:
                v = _field_value(rec, path.strip())
            except KeyError:
                bad = f
                break
            nums = _flat_nums(v)
            if nums is None:
                # text item: the numbers that follow the first occurrence of the anchor, in order
                if not anchor:   # BRANCH X2-6d
                    bad, why = f, "is a text item; a text item needs :<anchor>"
                    break
                pos = str(v).find(anchor)
                if pos < 0:
                    bad, why = f, f"anchor '{anchor}' not in the item text"
                    break
                vals += [float(x) for x in NUM_RE.findall(str(v)[pos + len(anchor):])]
                anchored = True
            elif isinstance(v, list):
                vals += [min(nums), max(nums)] if nums else []
            else:
                vals += nums
        if bad is not None or not c["Field"].strip():   # BRANCH X2-6b
            issues.append(_issue("field_absent", f"{tag}: field {bad or '(empty)'} {why}"))
            continue
        printed = NUM_RE.findall(c["Value"])
        n_nums += len(printed)
        if anchored:
            vals = vals[:len(printed)]
        if len(printed) != len(vals):
            miss = printed or ["(none)"]
        else:
            miss = [s for s, x in zip(printed, vals) if abs(float(s) - x) > _tol(s)]
        if miss:   # BRANCH X2-6a
            got = ", ".join(_g(round(x, 4)) for x in vals) if vals else "no number"
            issues.append(_issue("value_mismatch", f"{tag}: printed {', '.join(miss)} against {got} (half a unit of the last printed digit)"))
    return _result("X2-6", issues, extra={"lines": len(record.cited), "numbers": n_nums})


CHECKS = {"X2-1": x2_1, "X2-2": x2_2, "X2-3": x2_3, "X2-4": x2_4, "X2-5": x2_5, "X2-6": x2_6}


def run_checks(record_path, sketches_dir, ctx, only=None):
    rec, sk = Record(record_path), Sketches(sketches_dir)
    return [CHECKS[c](rec, sk, ctx) for c in (only or CHECK_IDS)]


# ---------------------------------------------------------------- controls

_TEMP = {"root": None}


def temp_root():
    if _TEMP["root"] is None:
        _TEMP["root"] = Path(tempfile.mkdtemp(prefix="step2chk_", dir=tempfile.gettempdir()))
        atexit.register(lambda: shutil.rmtree(_TEMP["root"], ignore_errors=True))
    return _TEMP["root"]


def copy_sketches(src, tag):
    """Copy of the top-level files of the sketches directory (no PNG, no subfolders) for one control."""
    dst = temp_root() / f"sk_{tag}"
    dst.mkdir()
    for p in Path(src).iterdir():
        if p.is_file() and p.suffix.lower() != ".png":
            shutil.copy2(p, dst / p.name)
    return dst


def set_cell(text, row_id, col, new):
    """The fixture record text with one decision-table cell replaced."""
    out = []
    for line in text.splitlines():
        c = _cells(line) if line.strip().startswith("|") else None
        if c and len(c) == len(DECISION_HEADER) and c[0] == row_id:
            c[DECISION_HEADER.index(col)] = new
            line = "| " + " | ".join(c) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def get_cell(text, row_id, col):
    for line in text.splitlines():
        c = _cells(line) if line.strip().startswith("|") else None
        if c and len(c) == len(DECISION_HEADER) and c[0] == row_id:
            return c[DECISION_HEADER.index(col)]
    raise KeyError(row_id)


def set_cited(text, quantity, col, new):
    out = []
    for line in text.splitlines():
        c = _cells(line) if line.strip().startswith("|") else None
        if c and len(c) == len(CITED_HEADER) and c[0] == quantity:
            c[CITED_HEADER.index(col)] = new
            line = "| " + " | ".join(c) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def _jmut(d, name, fn):
    p = d / name
    rec = json.loads(p.read_text(encoding="utf-8"))
    fn(rec)
    p.write_text(json.dumps(rec, indent=1), encoding="utf-8")


def _latest_name(d, s):
    return Sketches(d).latest_accepted(s)[0]


def _drop_check(d, s, cid):
    """The check entry cid removed from the latest accepted record copy of sketch s (a renumbering or rewrite that
    drops the id, as at the S6-3 rewrite)."""
    name = _latest_name(d, s)
    def fn(rec):
        n = len(rec["checks"])
        rec["checks"] = [c for c in rec["checks"] if c.get("id") != cid]
        assert len(rec["checks"]) == n - 1, (name, cid)
    _jmut(d, name, fn)


def _pcr_sub(d, seg_fn):
    """Apply seg_fn(segment, sf) to the drawn-mounting segment of RPT pcr_margin (item value and rows) of the
    accepted S3 record copy."""
    name = _latest_name(d, "s3")
    c = Sketches(d).spec_of("s3")["s3_checks"]["S3-2"]
    def fn(rec):
        kr = rec["keys_read"]
        sf, K = kr[c["sf"]]["value"], kr[c["column"]["K"]]["value"]
        head = f"{c['mounting']} (K {_g(K)},"
        def sub(text):
            segs = text.split(" | ")
            for i, s in enumerate(segs):
                if s.startswith(head):
                    s2 = seg_fn(s, sf)
                    assert s2 != s
                    segs[i] = s2
            return " | ".join(segs)
        it = rec["reported_drawn"]["items"]["pcr_margin"]
        it["value"] = sub(it["value"])
        for r in rec["reported_drawn"]["rows"]:
            if r[0] == "pcr_margin":
                r[1] = sub(r[1])
    _jmut(d, name, fn)


def b_x21_margin(d):
    """Floating-segment stall_up margin of the accepted S3 record set below SF (SF read from keys_read)."""
    _pcr_sub(d, lambda s, sf: re.sub(r"\bstall_up -?\d+(?:\.\d+)?", f"stall_up {0.9 * sf:.2f}", s, count=1))


def b_x21_case_absent(d):
    """Case stall_up removed from the per-screw part of the drawn-mounting segment (a case dropped from the print)."""
    _pcr_sub(d, lambda s, sf: re.sub(r",?\s*\bstall_up -?\d+(?:\.\d+)?", "", s, count=1))


def b_x24_role_lost(d, cls):
    """Every row named 'NEMA <cls> ...' in the S3 and S6 spec copies renamed so the class prefix is lost."""
    for s in ("s3", "s6"):
        p = d / Sketches(d).latest_accepted(s)[1]["spec"]
        t = p.read_text(encoding="utf-8")
        t2 = re.sub(rf"(\bname: )NEMA {cls}\b", rf"\1Drill motor NEMA {cls}", t)
        assert t2 != t, s
        p.write_text(t2, encoding="utf-8")


def rev_map(d):
    """{sketch: latest accepted, unsuperseded revision} in DIR (check_sketch.stale_records rule)."""
    sk = Sketches(d)
    out = {}
    for s in sorted({n.split("_")[0] for n in sk.records()}):
        name = sk.latest_accepted(s)[0]
        if name:
            out[s] = int(Path(name).stem.rsplit("_r", 1)[1])
    return out


def rebase(text, rev):
    """The Z record text with each S<N> r<k> in Sketch revision cells and each s<N>_..._r<k>.json in Cited values
    Record cells set to the latest accepted revision of sketch N in DIR (P2S FIX 4)."""
    out = []
    for line in text.splitlines():
        c = _cells(line) if line.strip().startswith("|") else None
        if c and len(c) == len(DECISION_HEADER) and not _is_sep(c) and c[0] != "ID":
            i = DECISION_HEADER.index("Sketch revision")
            c[i] = re.sub(r"\bS(\d+)\s*r(\d+)\b", lambda m: f"S{m.group(1)} r{rev.get('s' + m.group(1), m.group(2))}", c[i])
            line = "| " + " | ".join(c) + " |"
        elif c and len(c) == len(CITED_HEADER) and not _is_sep(c) and c[0] != "Quantity":
            i = CITED_HEADER.index("Record")
            c[i] = re.sub(r"^(s(\d+)_.*_r)(\d+)(\.json)$", lambda m: f"{m.group(1)}{rev.get('s' + m.group(2), m.group(3))}{m.group(4)}", c[i])
            line = "| " + " | ".join(c) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def b_x21_spec(d):
    """One screw_* row of the S3 spec copy renamed to another thread (the spec no longer draws the overlay screw)."""
    p = d / Sketches(d).latest_accepted("s3")[1]["spec"]
    t = p.read_text(encoding="utf-8")
    t2 = re.sub(r"(- id: screw_a\n  name: )Tr\S+", r"\1Tr99x9", t, count=1)
    assert t2 != t
    p.write_text(t2, encoding="utf-8")


def b_x23_spec(d, member):
    p = d / Sketches(d).latest_accepted("s6")[1]["spec"]
    t = p.read_text(encoding="utf-8")
    t2 = re.sub(rf"(\n\s*- id: ){member}\n", rf"\1{member}_removed\n", t, count=1)
    assert t2 != t
    p.write_text(t2, encoding="utf-8")


def b_x23_links(d, member):
    name = _latest_name(d, "s6")
    def fn(rec):
        for c in rec["checks"]:
            if c["id"] == "S6-3":
                c["listed"] = [l for l in c["listed"] if member not in str(l).split()[1].split("|")]
    _jmut(d, name, fn)


def write_s5(d, members):
    """An accepted S5 record fixture; members None writes it with no allocation list."""
    rec = {"sketch": "s5", "rev": 1, "accepted": True, "superseded_by": None, "checks": []}
    if members is not None:
        rec["allocation"] = [{"member": m, "stock": "fixture"} for m in members]
    (d / "s5_checks_r1.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")


def b_x25_key(d):
    """The accepted S1 record copy with keys_read stop.collar_top_z moved off the live value."""
    name = _latest_name(d, "s1")
    def fn(rec):
        rec["keys_read"]["stop.collar_top_z"]["value"] = rec["keys_read"]["stop.collar_top_z"]["value"] + 1.0
    _jmut(d, name, fn)


def controls_table(rev=None):
    """(id, check, kind, branch, record_fn(text) -> text | None, sketch_fn(dir, record_text) | None, shared copy,
    expect). expect: Z {'result': r, 'substr': s?}; B {'kind': k, 'count': n, 'substr': s}. rev: rev_map of the
    sketches directory; the X2-5 controls run on the Z text re-based to it (run_controls) and take their source
    revisions from it."""
    rev = rev if rev is not None else rev_map(DEFAULT_SKETCHES)
    S1, S3 = f"S1 r{rev.get('s1')}", f"S3 r{rev.get('s3')}"
    R4 = lambda t: re.findall(r"\b(?:rail|carriage|ring_ear)_[a-z]\b", get_cell(t, "R2-4", "Choice"))
    def swap_choice(row, fn):
        return lambda t: set_cell(t, row, "Choice", fn(get_cell(t, row, "Choice")))
    def cite_first(old_new):
        def f(t):
            for rid in [f"R2-{i}" for i in range(1, 18)]:
                cell = get_cell(t, rid, "Sketch revision")
                if old_new[0] in cell:
                    return set_cell(t, rid, "Sketch revision", cell.replace(old_new[0], old_new[1], 1))
            raise KeyError(old_new[0])
        return f
    return [
        ("X2-1-Z", "X2-1", "Z", None, None, None, False, {"result": "pass"}),
        ("X2-1-B1", "X2-1", "B", "X2-1b", swap_choice("R2-6", lambda c: re.sub(r"Tr\d+x\d+", "Tr12x3", c)), None, False,
         {"kind": "record_screw", "count": 1, "substr": "R2-6 names Tr12x3"}),
        ("X2-1-B2", "X2-1", "B", "X2-1d", None, lambda d, t: b_x21_margin(d), False,
         {"kind": "margin_below_sf", "count": 1, "substr": "stall_up"}),
        ("X2-1-B3", "X2-1", "B", "X2-1c", None, lambda d, t: _drop_check(d, "s3", "S3-2"), False,
         {"kind": "s3_2_result", "count": 1, "substr": "S3-2 result None"}),
        ("X2-1-B4", "X2-1", "B", "X2-1a", None, lambda d, t: b_x21_spec(d), False,
         {"kind": "spec_screw", "count": 1, "substr": "row screw_a name"}),
        ("X2-1-B5", "X2-1", "B", "X2-1e", None, lambda d, t: b_x21_case_absent(d), False,
         {"kind": "margin_missing", "count": 1, "substr": "case stall_up absent"}),
        ("X2-2-Z", "X2-2", "Z", None, None, None, False, {"result": "pass"}),
        ("X2-2-B1", "X2-2", "B", "X2-2a", swap_choice("R2-1", lambda c: "belt link between the three screws, one motor"),
         None, False, {"kind": "method_mismatch", "count": 1, "substr": "R2-1 choice does not carry liftsync.method"}),
        ("X2-3-Z1", "X2-3", "Z", None, None, None, False, {"result": "deferred", "substr": S5_DEFERRED}),
        ("X2-3-Z2", "X2-3", "Z", None, None, lambda d, t: write_s5(d, R4(t)), False, {"result": "pass"}),
        ("X2-3-B1", "X2-3", "B", "X2-3a", None, lambda d, t: b_x23_spec(d, R4(t)[0]), False,
         {"kind": "absent_s6_spec", "count": 1, "substr": "is not a row id of s6_spec.yaml"}),
        ("X2-3-B2", "X2-3", "B", "X2-3d", None, lambda d, t: write_s5(d, R4(t)[:-1]), False,
         {"kind": "absent_s5", "count": 1, "substr": "is not allocated in s5_checks_r1.json"}),
        ("X2-3-B3", "X2-3", "B", "X2-3c", None, lambda d, t: b_x23_links(d, R4(t)[0]), False,
         {"kind": "absent_s6_3_links", "count": 1, "substr": "is not in the S6-3 listed links"}),
        ("X2-3-B4", "X2-3", "B", "X2-3b", None, lambda d, t: _drop_check(d, "s6", "S6-3"), False,
         {"kind": "s6_3_result", "count": 1, "substr": "S6-3 result None"}),
        ("X2-3-B5", "X2-3", "B", "X2-3e", None, lambda d, t: write_s5(d, None), False,
         {"kind": "s5_format", "count": 1, "substr": "carries no allocation list"}),
        ("X2-4-Z1", "X2-4", "Z", None, None, None, False, {"result": "pass"}),
        ("X2-4-Z2", "X2-4", "Z", None, swap_choice("R2-7", lambda c: re.sub(r"(NEMA\s*17\s*x\s*)\d+", r"\g<1>5", c)
                                                     + "; shortfall: one NEMA 17 bought before Step 6"), None, False,
         {"result": "pass"}),
        ("X2-4-B1", "X2-4", "B", "X2-4b", swap_choice("R2-7", lambda c: re.sub(r"(NEMA\s*17\s*x\s*)\d+", r"\g<1>5", c)),
         None, False, {"kind": "shortfall_no_plan", "count": 1, "substr": "NEMA 17 on hand 5 < required"}),
        ("X2-4-B2", "X2-4", "B", "X2-4a", swap_choice("R2-7", lambda c: re.sub(r",?\s*NEMA\s*23\s*x\s*\d+\+?", "", c)),
         None, False, {"kind": "count_missing", "count": 1, "substr": "R2-7 states no NEMA 23 on-hand count"}),
        ("X2-4-B3", "X2-4", "B", "X2-4c", None, lambda d, t: b_x24_role_lost(d, "23"), False,
         {"kind": "role_lost", "count": 1, "substr": "NEMA 23"}),
        ("X2-5-Z", "X2-5", "Z", None, None, None, True, {"result": "pass"}),
        ("X2-5-B1", "X2-5", "B", "X2-5a", None, lambda d, t: b_x25_key(d), False,
         {"kind": "stale_key", "count": 1, "substr": "stop.collar_top_z recorded"}),
        ("X2-5-B2", "X2-5", "B", "X2-5b", cite_first((S1, "S1 r10")), None, True,
         {"kind": "superseded", "count": 1, "substr": "s1_checks_r10.json superseded_by"}),
        ("X2-5-B3", "X2-5", "B", "X2-5d", None, lambda d, t: _drop_check(d, "s6", "S6-5"), False,
         {"kind": "chain_check", "count": 1, "substr": "S6-5 result None"}),
        ("X2-5-B4", "X2-5", "B", "X2-5d", None, lambda d, t: _drop_check(d, "s3", "S3-3"), False,
         {"kind": "chain_check", "count": 1, "substr": "S3-3 result None"}),
        ("X2-5-B5", "X2-5", "B", "X2-5e", cite_first((S3, "S3 r99")), None, True,
         {"kind": "record_absent", "count": 1, "substr": "s3_checks_r99.json absent"}),
        ("X2-5-B6", "X2-5", "B", "X2-5f", cite_first((S1, "S1 r0")), None, True,
         {"kind": "not_accepted", "count": 1, "substr": "s1_checks_r0.json accepted False"}),
        ("X2-6-Z", "X2-6", "Z", None, None, None, False, {"result": "pass"}),
        ("X2-6-B1", "X2-6", "B", "X2-6a", lambda t: set_cited(t, "Tip force at the COM, park to capture_end", "Value",
                                                             "258 to 531 N"), None, False,
         {"kind": "value_mismatch", "count": 1, "substr": "printed 258, 531 against"}),
        ("X2-6-B2", "X2-6", "B", "X2-6b", lambda t: set_cited(t, "Lift stroke", "Field", "reported.no_such_field"),
         None, False, {"kind": "field_absent", "count": 1, "substr": "field reported.no_such_field does not resolve"}),
        ("X2-6-B3", "X2-6", "B", "X2-6c", lambda t: set_cited(t, "Lift stroke", "Record", "s1_checks_r99.json"),
         None, False, {"kind": "record_absent", "count": 1, "substr": "record absent"}),
        ("X2-6-B4", "X2-6", "B", "X2-6a", lambda t: set_cited(t, "P_cr, floating", "Value", "1556.0 N"), None, False,
         {"kind": "value_mismatch", "count": 1, "substr": "printed 1556.0 against 3175.6"}),
        ("X2-6-B5", "X2-6", "B", "X2-6d", lambda t: set_cited(t, "P_cr, floating", "Field", "pcr_margin"), None, False,
         {"kind": "field_absent", "count": 1, "substr": "a text item needs :<anchor>"}),
    ]


def match(ctl, res):
    exp, kind = ctl[7], ctl[2]
    if kind == "Z":
        ok = res["result"] == exp["result"] and (exp.get("substr") is None or exp["substr"] in res["reason"])
        return ok, f"result {res['result']} (expected {exp['result']})"
    n = res["kinds"].get(exp["kind"], 0)
    ok = res["result"] == "fail" and n == exp["count"] and any(exp["substr"] in i["text"] for i in res["issues"]
                                                              if i["kind"] == exp["kind"])
    return ok, f"result {res['result']}, {exp['kind']} {n} (expected {exp['count']}), substring {'found' if ok or exp['substr'] in res['reason'] else 'absent'}"


def run_controls(sketches_dir, only=None):
    ctx = {}
    base_text = (FIXTURES / "z_record.md").read_text(encoding="utf-8")
    rev = rev_map(sketches_dir)
    rebased = rebase(base_text, rev)
    shared = None
    rows = []
    for ctl in controls_table(rev):
        cid, check, kind, branch, rfn, sfn, use_shared, exp = ctl
        if only and cid not in only and check not in only:
            continue
        t0 = time.time()
        base = rebased if check == "X2-5" else base_text   # X2-6-Z stays pinned to the cited files
        text = rfn(base) if rfn else base
        if sfn:
            d = copy_sketches(sketches_dir, cid)
            sfn(d, text)
        elif use_shared:
            shared = shared or copy_sketches(sketches_dir, "shared")
            d = shared
        else:
            d = Path(sketches_dir)
        rp = temp_root() / f"rec_{cid}.md"
        rp.write_text(text, encoding="utf-8")
        res = run_checks(rp, d, ctx, only=[check])[0]
        ok, note = match(ctl, res)
        rows.append({"id": cid, "check": check, "kind": kind, "branch": branch, "expect": exp, "match": ok,
                     "note": note, "result": res["result"], "n_issues": res["n_issues"], "kinds": res["kinds"],
                     "reason": res["reason"], "sketches": "live" if d == Path(sketches_dir) else "copy",
                     "seconds": round(time.time() - t0, 2)})
        print(f"{'MATCH' if ok else 'MISMATCH'} {cid} [{kind}{' ' + branch if branch else ''}] {note}: {res['reason'][:200]}")
    z = [r for r in rows if r["kind"] == "Z"]
    b = [r for r in rows if r["kind"] == "B"]
    tally = {"Z": f"{sum(r['match'] for r in z)}/{len(z)} clean", "B": f"{sum(r['match'] for r in b)}/{len(b)} fired",
             "mismatches": [r["id"] for r in rows if not r["match"]]}
    print(f"controls: Z {tally['Z']}, B {tally['B']}")
    return {"controls": rows, "tally": tally, "stale_runs": ctx.get("stale_runs", []), "rev_map": rev}


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--record", default=str(DEFAULT_RECORD))
    ap.add_argument("--sketches", default=str(DEFAULT_SKETCHES))
    ap.add_argument("--controls", action="store_true")
    ap.add_argument("--only", help="controls: comma-separated control or check ids")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    t0 = time.time()
    try:
        if a.controls:
            out = run_controls(a.sketches, only=set(a.only.split(",")) if a.only else None)
            rc = 0 if not out["tally"]["mismatches"] else 1
        else:
            ctx = {}
            res = run_checks(a.record, a.sketches, ctx)
            for r in res:
                print(f"{r['id']} {r['result']}: {r['reason']}")
            out = {"record": a.record, "results": res, "stale_runs": ctx.get("stale_runs", [])}
            rc = 0 if all(r["result"] in ("pass", "deferred", "retired") for r in res) else 1
        out.update({"mode": "controls" if a.controls else "live", "sketches": a.sketches,
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"), "seconds": round(time.time() - t0, 1),
                    "temp_root": str(_TEMP["root"]) if _TEMP["root"] else None})
        print(f"seconds {out['seconds']}")
        if a.json:
            Path(a.json).write_text(json.dumps(out, indent=1), encoding="utf-8")
        return rc
    finally:
        if _TEMP["root"] is not None:
            shutil.rmtree(_TEMP["root"], ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
