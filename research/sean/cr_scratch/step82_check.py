"""Step 8.2 scripted checks (research/sean/gameplan.md Steps row 8.2, Detail 8; step_replan_manager_open.md section 3).

  step82_check.py [--record PATH] [--gameplan PATH] [--apply-lines FREEZE_MD] [--json OUT]
      D82-1  every Step 2 record row (section 1, by ID) has one disposition row in section 6 "12.4 dispositions":
             KEPT; REPLACED (cites 12.3 or 12.4 and a Quinn key that resolves in proposed_overlay_12.3.yaml or
             proposed_overlay_12.4.yaml, or a research/quinn/ file with a quoted string found in it); MOVED (Owner and
             Step 8.1 to 8.8); RETIRED (a Design Note that exists in the gameplan). Any row that names an owner
             carries a Step 8.x due (no Step 3 or Step 4 due survives).
      D82-4  (fix pass, Systems Engineer review section 2) section 6 has an "Interfaces" table with one row per gap
             G-1 to G-7, each with an owner and a Step 8.1 to 8.8.
      D82-2  no row cites W 82.51 kg or a value the W restatement changed without the restated value beside it:
             for each section 1 and section 4 row, every accepted value of the restatement table
             (step8.2_engineer_w_restatement.md section 2, read at run time) it cites must have the restated value in the
             section 6 row of the same ID; inside section 6, a cell that cites an accepted value carries its restated value.
      D82-3  Q3-1 (gameplan Detail 3) with the Step 8 due; no row ID repeated: every Open Questions row is ANSWERED (date and
             `source: <path> "<text>"`, the path a file under the project root and the text found in it) or OWNED (Owner
             cell names someone and a Step 8.1 to 8.8 due).
      --apply-lines applies the numbered Old/New items of FREEZE_MD's "Gameplan lines to change" section to a copy of the
      gameplan in memory (each Old must occur exactly once) and runs D82-3 (and the D82-1 Design Note lookup) on it.
  step82_check.py --controls
      Z and B controls on in-memory copies (no file written). Exit 0 when every control matches.

Exit 0 when every check passes, else 1. Read-only on every input.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DEFAULT_RECORD = HERE / "step2_lift_decision.md"
DEFAULT_GAMEPLAN = ROOT / "research" / "sean" / "gameplan.md"
RESTATEMENT = HERE / "step8.2_engineer_w_restatement.md"
OVERLAYS = [ROOT / "research" / "quinn" / "sketch3d" / "proposed_overlay_12.3.yaml",
            ROOT / "research" / "quinn" / "sketch3d" / "proposed_overlay_12.4.yaml"]
SEC6_HEADER = ["ID", "12.4 effect", "Disposition", "Quinn key or Design Note", "Owner", "Step", "At W 63.67 kg"]
DISPOSITIONS = ("KEPT", "REPLACED", "MOVED", "RETIRED")
STEP8 = re.compile(r"\b(?:Step\s+)?8\.[1-8]\b")
NUM = r"-?\d+(?:\.\d+)?"


# ---------------------------------------------------------------- tables

def cells(line):
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") else s
    return [c.strip() for c in s.split("|")]


def is_sep(c):
    return bool(c) and all(re.fullmatch(r":?-{3,}:?", x or "") for x in c)


def sections(text):
    """{number: [lines]} for headings '#+ <n> <title>' (n an integer; '### 6.1' stays inside section 6)."""
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^#+\s*(\d+)\s+\S", line)
        if m:
            cur = m.group(1)
            out[cur] = [line]
            continue
        if cur is not None:
            out[cur].append(line)
    return out


def tables(lines):
    """[(header, [row cells])] for every markdown table in lines."""
    out, i = [], 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and is_sep(cells(lines[i + 1])):
            hdr, rows, j = cells(lines[i]), [], i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            out.append((hdr, rows))
            i = j
        else:
            i += 1
    return out


def section1_rows(rec_text):
    sec = sections(rec_text).get("1") or []
    for hdr, rows in tables(sec):
        if hdr and hdr[0] == "ID":
            return {r[0]: " | ".join(r) for r in rows if r and r[0].startswith("R2-")}
    return {}


def section4_rows(rec_text):
    """{R2 id: text} from section 4 rows (a row naming several IDs counts for each)."""
    sec = sections(rec_text).get("4") or []
    out = {}
    for hdr, rows in tables(sec):
        if hdr and hdr[0] == "Row":
            for r in rows:
                for rid in re.findall(r"R2-\d+[a-z]?", r[0]):
                    out[rid] = out.get(rid, "") + " | " + " | ".join(r)
    return out


def section6_rows(rec_text):
    """(rows {id: [cells]}, duplicates, issue)."""
    sec = sections(rec_text).get("6")
    if sec is None or "12.4 dispositions" not in sec[0]:
        return {}, [], "section '6 12.4 dispositions' absent"
    for hdr, rows in tables(sec):
        if hdr == SEC6_HEADER:
            out, dup = {}, []
            for r in rows:
                r = (r + [""] * len(SEC6_HEADER))[:len(SEC6_HEADER)]
                if r[0] in out:
                    dup.append(r[0])
                out[r[0]] = r
            return out, dup, None
    return {}, [], "section 6 has no table with header | " + " | ".join(SEC6_HEADER) + " |"


# ---------------------------------------------------------------- lookups

def overlay_keys():
    keys = set()
    for p in OVERLAYS:
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for g, sub in d.items():
            if isinstance(sub, dict):
                keys.update(f"{g}.{k}" for k in sub)
    return keys


def design_notes(gp_text):
    return {int(m.group(1)) for m in re.finditer(r"^\*\*(\d+)\.\s", gp_text, re.M)}


def source_ok(path, quoted, gp_text=None):
    """The file exists under ROOT and holds the quoted text. For the gameplan, the text checked is gp_text (the copy under
    test) with the Open Questions section removed, so a row cannot cite itself."""
    p = (ROOT / path).resolve()
    if not p.is_file():
        return False, f"source file {path} absent"
    body = p.read_text(encoding="utf-8", errors="replace")
    if gp_text is not None and p == DEFAULT_GAMEPLAN.resolve():
        body = re.sub(r"(?ms)^## Open Questions$.*?(?=^## )", "", gp_text)
    if quoted not in body:
        return False, f"source text \"{quoted}\" not in {path}"
    return True, ""


# ---------------------------------------------------------------- D82-1

def d82_1(rec_text, gp_text, okeys=None):
    okeys = overlay_keys() if okeys is None else okeys
    dns = design_notes(gp_text)
    s1 = section1_rows(rec_text)
    s6, dup, issue = section6_rows(rec_text)
    issues = []
    if not s1:
        return {"id": "D82-1", "result": "fail", "issues": ["section 1 decision table absent"], "counts": {}}
    if issue:
        issues.append(issue)
    for rid in s1:
        if rid not in s6:
            issues.append(f"{rid}: no disposition in section 6")
    for rid in dup:
        issues.append(f"{rid}: two disposition rows")
    for rid in s6:
        if rid not in s1:
            issues.append(f"{rid}: section 6 row with no section 1 row")
    counts = {d: 0 for d in DISPOSITIONS}
    for rid, r in s6.items():
        if rid not in s1:
            continue
        disp = r[2].split()[0].strip("*").upper() if r[2] else ""
        key, owner, step = r[3], r[4], r[5]
        if disp not in DISPOSITIONS:
            issues.append(f"{rid}: disposition '{r[2]}' not one of {', '.join(DISPOSITIONS)}")
            continue
        counts[disp] += 1
        if disp == "REPLACED":
            if not re.search(r"\b12\.[34]\b", key):
                issues.append(f"{rid}: REPLACED cites neither 12.3 nor 12.4")
            ks = re.findall(r"`([a-z_0-9]+\.[a-z_0-9]+)`", key)
            srcs = re.findall(r"`(research/quinn/[^`]+)`\s+\"([^\"]+)\"", key)
            good = [k for k in ks if k in okeys]
            bad = [k for k in ks if k not in okeys]
            src_bad = [f"{p} \"{q}\"" for p, q in srcs if not source_ok(p, q)[0]]
            for k in bad:
                issues.append(f"{rid}: Quinn key `{k}` not in proposed_overlay_12.3.yaml or proposed_overlay_12.4.yaml")
            for s in src_bad:
                issues.append(f"{rid}: Quinn source {s} does not resolve")
            if not good and len(srcs) == len(src_bad):
                issues.append(f"{rid}: REPLACED names no Quinn key or Quinn source that resolves")
        elif disp == "MOVED":
            if not owner:
                issues.append(f"{rid}: MOVED with no owner")
            if not STEP8.search(step):
                issues.append(f"{rid}: MOVED with no Step 8.1 to 8.8 (step '{step}')")
        elif disp == "RETIRED":
            n = [int(x) for x in re.findall(r"Design Note (\d+)", key)]
            if not n:
                issues.append(f"{rid}: RETIRED cites no Design Note")
            for x in n:
                if x not in dns:
                    issues.append(f"{rid}: RETIRED cites Design Note {x}, not in the gameplan")
        if owner and not STEP8.search(step):   # fix pass (SE FIX 4): every disposition, not KEPT only
            issues.append(f"{rid}: {disp} with owner '{owner[:50]}' and no Step 8.x due (step '{step}')")
        if re.search(r"\bStep\s+(?:3|4a|4b|4c|5|6|7)\b", step):
            issues.append(f"{rid}: due '{step}' names a superseded step")
    return {"id": "D82-1", "result": "fail" if issues else "pass", "issues": issues, "counts": counts,
            "rows": len(s1)}


# ---------------------------------------------------------------- D82-4

GAPS = [f"G-{i}" for i in range(1, 8)]


def d82_4(rec_text):
    sec = sections(rec_text).get("6") or []
    rows = None
    for hdr, rs in tables(sec):
        if hdr[:1] == ["Gap"] and "Owner" in hdr and "Step" in hdr:
            rows = {r[0]: dict(zip(hdr, r + [""] * len(hdr))) for r in rs}
    if rows is None:
        return {"id": "D82-4", "result": "fail", "issues": ["section 6 has no Interfaces table (| Gap | ... | Owner | Step |)"]}
    issues = []
    for g in GAPS:
        r = rows.get(g)
        if r is None:
            issues.append(f"{g}: no interface row")
            continue
        if not r["Owner"]:
            issues.append(f"{g}: no owner")
        if not STEP8.search(r["Step"]):
            issues.append(f"{g}: no Step 8.1 to 8.8 (step '{r['Step']}')")
    return {"id": "D82-4", "result": "fail" if issues else "pass", "issues": issues, "rows": len(rows)}


# ---------------------------------------------------------------- D82-2

def restated_pairs(rs_text):
    """[(old, new)] from the restatement table (section 2) plus W itself; identities and bare integers dropped."""
    sec = sections(rs_text).get("2") or []
    pairs = []
    for hdr, rows in tables(sec):
        if hdr and hdr[0] == "Quantity" and len(hdr) >= 3 and "82.51" in hdr[1]:
            for r in rows:
                old = re.findall(NUM, r[1].replace("**", ""))
                new = re.findall(NUM, r[2].replace("**", ""))
                if len(old) != len(new):
                    continue
                for o, n in zip(old, new):
                    if o != n and "." in o:
                        pairs.append((o, n))
    m_old = re.search(r"accepted W was (\d+\.\d+) kg", rs_text)
    m_new = re.search(r"\*\*W = (\d+\.\d+) kg", rs_text)
    if m_old and m_new:
        pairs.insert(0, (m_old.group(1), m_new.group(1)))
    # the ruled N5 of Design Note 47 addendum 4 (n) prints 2037.73 against the record's 2037.72
    for o, n in list(pairs):
        if o == "2037.72":
            pairs.append(("2037.73", n))
    seen, out = set(), []
    for p in pairs:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out


def _cites(text, old):
    """True when text cites old: the token itself, or a longer decimal that rounds to it (82.508 for 82.51)."""
    d = len(old.split(".")[1])
    for m in re.finditer(r"(?<![\d.])(\d+\.\d+)(?![\d])", text):
        t = m.group(1)
        if t == old:
            return True
        if len(t.split(".")[1]) > d and abs(round(float(t), d) - float(old)) < 1e-9:
            return True
    return False


def _has(text, new):
    return re.search(rf"(?<![\d.]){re.escape(new)}(?![\d])", text) is not None


def d82_2(rec_text, rs_text):
    pairs = restated_pairs(rs_text)
    s1, s4 = section1_rows(rec_text), section4_rows(rec_text)
    s6, _, issue = section6_rows(rec_text)
    issues, cited = [], 0
    if not pairs:
        return {"id": "D82-2", "result": "fail", "issues": ["no accepted/restated pairs read from the restatement"]}
    for rid in s1:
        text = s1[rid] + s4.get(rid, "")
        row6 = " | ".join(s6.get(rid, []))
        for o, n in pairs:
            if _cites(text, o):
                cited += 1
                if not _has(row6, n):
                    issues.append(f"{rid}: cites {o}; section 6 row {'absent' if not row6 else 'lacks the restated ' + n}")
    for rid, r in s6.items():
        for ci, c in enumerate(r):
            for o, n in pairs:
                if _cites(c, o) and not _has(c, n):
                    issues.append(f"{rid}: section 6 {SEC6_HEADER[ci]} cites {o} without {n} beside it")
    if issue and not s6:
        issues.insert(0, issue)
    return {"id": "D82-2", "result": "fail" if issues else "pass", "issues": issues, "pairs": len(pairs),
            "citations": cited}


# ---------------------------------------------------------------- D82-3 (Q3-1)

def oq_rows(gp_text):
    lines = gp_text.splitlines()
    try:
        i = next(k for k, l in enumerate(lines) if l.strip() == "## Open Questions")
    except StopIteration:
        return None
    j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
    for hdr, rows in tables(lines[i + 1:j]):
        if hdr[:2] == ["#", "Question"]:
            return rows
    return None


def d82_3(gp_text):
    rows = oq_rows(gp_text)
    if rows is None:
        return {"id": "D82-3", "result": "fail", "issues": ["Open Questions table absent"]}
    issues, counts = [], {"ANSWERED": 0, "OWNED": 0, "other": 0}
    seen = {}
    for r in rows:
        seen[r[0]] = seen.get(r[0], 0) + 1
    for rid, n in seen.items():
        if n > 1:
            issues.append(f"{rid}: row ID repeated {n} times")
    for r in rows:
        r = (r + ["", "", "", ""])[:4]
        rid, status, owner = r[0], r[2], r[3]
        head = status.split()[0].rstrip(":").upper() if status else ""
        if head == "ANSWERED":
            counts["ANSWERED"] += 1
            if not re.search(r"\b\d{4}-\d{2}-\d{2}\b", status):
                issues.append(f"{rid}: ANSWERED without a date")
            srcs = re.findall(r"source:\s*`?([^\s`\"]+)`?\s+\"([^\"]+)\"", status)
            if not srcs:
                issues.append(f"{rid}: ANSWERED without `source: <path> \"<text>\"`")
            for p, q in srcs:
                ok, why = source_ok(p, q, gp_text)
                if not ok:
                    issues.append(f"{rid}: ANSWERED {why}")
        elif head == "OWNED":
            counts["OWNED"] += 1
            name = re.split(r"[;,(]", owner)[0].strip()
            if not name or name.lower().startswith("step"):
                issues.append(f"{rid}: OWNED with no owner name")
            if not STEP8.search(owner):
                issues.append(f"{rid}: OWNED with no Step 8.1 to 8.8 due (owner cell '{owner[:60]}')")
        else:
            counts["other"] += 1
            issues.append(f"{rid}: status '{status[:50]}' is neither ANSWERED nor OWNED")
    return {"id": "D82-3", "result": "fail" if issues else "pass", "issues": issues, "counts": counts,
            "rows": len(rows)}


# ---------------------------------------------------------------- apply lines

def gameplan_items(freeze_text):
    """[(n, old, new)] from the 'Gameplan lines to change' section: numbered items, each with Old: and New: fences."""
    m = re.search(r"^#+\s*\d*\s*Gameplan lines to change\s*$", freeze_text, re.M)
    if not m:
        return []
    body = freeze_text[m.end():]
    items = []
    for it in re.finditer(r"^(\d+)\.\s.*?\nOld:\n```\n(.*?)\n```\nNew:\n```\n(.*?)\n```", body, re.M | re.S):
        items.append((int(it.group(1)), it.group(2), it.group(3)))
    return items


def apply_lines(gp_text, freeze_text):
    issues = []
    items = gameplan_items(freeze_text)
    if not items:
        issues.append("no Old/New items found")
    for n, old, new in items:
        c = gp_text.count(old)
        if c != 1:
            issues.append(f"item {n}: Old occurs {c} times")
            continue
        gp_text = gp_text.replace(old, new)
    return gp_text, issues, len(items)


# ---------------------------------------------------------------- run

def run(record, gameplan, apply=None):
    rec_text = Path(record).read_text(encoding="utf-8")
    gp_text = Path(gameplan).read_text(encoding="utf-8")
    rs_text = RESTATEMENT.read_text(encoding="utf-8")
    extra = {}
    if apply:
        gp_text, ai, n = apply_lines(gp_text, Path(apply).read_text(encoding="utf-8"))
        extra = {"apply_items": n, "apply_issues": ai}
    res = [d82_1(rec_text, gp_text), d82_2(rec_text, rs_text), d82_3(gp_text), d82_4(rec_text)]
    if apply:
        res.append({"id": "APPLY", "result": "fail" if extra["apply_issues"] else "pass",
                    "issues": extra["apply_issues"], "items": extra["apply_items"]})
    return res


def _mut_row6(rec_text, rid, fn):
    out = []
    for line in rec_text.splitlines():
        c = cells(line) if line.strip().startswith("|") else None
        if c and c[0] == rid and len(c) == len(SEC6_HEADER):
            c = fn(c)
            if c is None:
                continue
            line = "| " + " | ".join(c) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def _mut_gap(rec_text, gid, fn):
    out = []
    for line in rec_text.splitlines():
        c = cells(line) if line.strip().startswith("|") else None
        if c and c[0] == gid:
            c = fn(c)
            if c is None:
                continue
            line = "| " + " | ".join(c) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def _mut_oq(gp_text, rid, fn):
    out = []
    for line in gp_text.splitlines():
        c = cells(line) if line.strip().startswith("|") else None
        if c and c[0] == rid and len(c) == 4:
            line = "| " + " | ".join(fn(c)) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def _dup_oq(gp_text, rid):
    out = []
    for line in gp_text.splitlines():
        out.append(line)
        c = cells(line) if line.strip().startswith("|") else None
        if c and c[0] == rid and len(c) == 4:
            out.append(line)
    return "\n".join(out) + "\n"


def controls(record, gameplan, apply):
    rec = Path(record).read_text(encoding="utf-8")
    gp = Path(gameplan).read_text(encoding="utf-8")
    if apply:
        gp, _, _ = apply_lines(gp, Path(apply).read_text(encoding="utf-8"))
    rs = RESTATEMENT.read_text(encoding="utf-8")
    ok = overlay_keys()
    s6, _, _ = section6_rows(rec)
    first = {d: next((k for k, r in s6.items() if r[2].upper().startswith(d)), None) for d in DISPOSITIONS}
    cited = next((k for k in s6 if "1852.90" in " ".join(s6[k])), None)
    oq = oq_rows(gp) or []
    ans = next((r[0] for r in oq if r[2].upper().startswith("ANSWERED")), None)
    own = next((r[0] for r in oq if r[2].upper().startswith("OWNED")), None)
    C = [
        ("D82-1-Z", "Z", lambda: d82_1(rec, gp, ok), None),
        ("D82-1-B1 row dropped", "B", lambda: d82_1(_mut_row6(rec, first["KEPT"], lambda c: None), gp, ok),
         "no disposition"),
        ("D82-1-B2 MOVED without step", "B",
         lambda: d82_1(_mut_row6(rec, first["MOVED"], lambda c: c[:5] + ["Step 3"] + c[6:]), gp, ok), "MOVED with no Step"),
        ("D82-1-B3 REPLACED key planted", "B",
         lambda: d82_1(_mut_row6(rec, first["REPLACED"], lambda c: c[:3] + ["12.4 `ring.ear_planted`"] + c[4:]), gp, ok),
         "not in proposed_overlay"),
        ("D82-1-B4 RETIRED note planted", "B",
         lambda: d82_1(_mut_row6(rec, first["RETIRED"], lambda c: c[:3] + ["Design Note 99"] + c[4:]), gp, ok),
         "Design Note 99"),
        ("D82-1-B5 RETIRED owner without step", "B",
         lambda: d82_1(_mut_row6(rec, first["RETIRED"], lambda c: c[:4] + ["Sean (planted)", ""] + c[6:]), gp, ok),
         "RETIRED with owner"),
        ("D82-4-Z", "Z", lambda: d82_4(rec), None),
        ("D82-4-B1 gap row dropped", "B", lambda: d82_4(_mut_gap(rec, "G-5", lambda c: None)), "G-5: no interface row"),
        ("D82-4-B2 gap step blank", "B", lambda: d82_4(_mut_gap(rec, "G-7", lambda c: c[:-1] + [""])), "G-7: no Step"),
        ("D82-2-Z", "Z", lambda: d82_2(rec, rs), None),
        ("D82-2-B1 restated value removed", "B",
         lambda: d82_2(_mut_row6(rec, cited, lambda c: [x.replace("1852.90", "") for x in c]), rs), "1852.90"),
        ("D82-2-B2 old value alone in section 6", "B",
         lambda: d82_2(_mut_row6(rec, first["KEPT"], lambda c: c[:6] + ["W 82.51 kg"]), rs), "without 63.67"),
        ("D82-3-Z", "Z", lambda: d82_3(gp), None),
        ("D82-3-B1 blank owner", "B", lambda: d82_3(_mut_oq(gp, own, lambda c: c[:3] + [""])), "no owner name"),
        ("D82-3-B2 source text absent", "B",
         lambda: d82_3(_mut_oq(gp, ans, lambda c: c[:2] + [re.sub(r'"[^"]+"', '"no such section 9.9.9"', c[2], 1)] + c[3:])),
         "not in"),
        ("D82-3-B3 Step 3 due", "B", lambda: d82_3(_mut_oq(gp, own, lambda c: c[:3] + ["Sean, Step 3"])), "no Step 8"),
        ("D82-3-B4 repeated row ID", "B", lambda: d82_3(_dup_oq(gp, own)), "repeated"),
    ]
    rows, good = [], 0
    for cid, kind, fn, sub in C:
        r = fn()
        if kind == "Z":
            m = r["result"] == "pass"
        else:
            m = r["result"] == "fail" and any(sub in i for i in r["issues"])
        good += m
        rows.append({"id": cid, "kind": kind, "match": m, "result": r["result"], "issues": r["issues"][:3]})
        print(f"{'MATCH' if m else 'MISMATCH'} {cid}: {r['result']} {('; '.join(r['issues'][:2]))[:160]}")
    print(f"controls: {good}/{len(C)} match")
    return rows, good == len(C)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--record", default=str(DEFAULT_RECORD))
    ap.add_argument("--gameplan", default=str(DEFAULT_GAMEPLAN))
    ap.add_argument("--apply-lines")
    ap.add_argument("--controls", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    if a.controls:
        rows, ok = controls(a.record, a.gameplan, a.apply_lines)
        out, rc = {"controls": rows}, 0 if ok else 1
    else:
        res = run(a.record, a.gameplan, a.apply_lines)
        for r in res:
            extra = {k: v for k, v in r.items() if k in ("counts", "rows", "pairs", "citations", "items")}
            print(f"{r['id']} {r['result']}: {len(r['issues'])} issue(s) {extra}")
            for i in r["issues"]:
                print(f"  {i}")
        out, rc = {"results": res}, 0 if all(r["result"] == "pass" for r in res) else 1
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1), encoding="utf-8")
    return rc


if __name__ == "__main__":
    sys.exit(main())
