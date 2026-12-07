"""Step 8.3 test audit (gameplan Detail 4 table A4-1 to A4-4, carried into Step 8.3 by Detail 8).

Judges research/sean/cr_scratch/step83_change_list.md against the 12.4 key set.

A4-1  every key in Quinn's 12.3 and 12.4 overlays, every Detail 4 seed key and seed group, and every Sean-owned key
      (research/quinn/cr_scratch/step12.4_engineer_layout.md "## Sean-owned changes") has a key row (A4-1a); every
      Sean-owned key row names Sean as owner and carries the "Sean signs" column (A4-1b); every ADD, CHANGE or VOID key
      and every retired structure term: each tests/ and tests/probes/ file and function that names it has a test row
      (A4-1c).
A4-2  every RETIRE test row has a reason and a replacement, or "none" with a reason (A4-2); every VOID key row has a
      reason citing its ruling (A4-2v).
A4-3  every node ID collected before and absent after has a RETIRE row (inventories from pytest --collect-only -q, or
      the static AST inventory this script writes).
A4-4  every test red after and green before is in the list as REWRITE or EXPECTED-RED with a reason and a Hold naming
      the clearing step (Software Engineer FIX 8).

The required key set is derived from the source files, not from the list, so an empty list is red.

Usage (repo root, PYTHONDONTWRITEBYTECODE=1):
  python research/sean/cr_scratch/step83_audit.py --list LIST [--checks A4-1,A4-2]
  python research/sean/cr_scratch/step83_audit.py --fixtures
  python research/sean/cr_scratch/step83_audit.py --static-inventory OUT [--tests-root DIR]
  python research/sean/cr_scratch/step83_audit.py --list LIST --checks A4-3 --inv-before F --inv-after F
  python research/sean/cr_scratch/step83_audit.py --list LIST --checks A4-4 --res-before COLLECT,LOG --res-after COLLECT,LOG
Exit 0 when every selected check passes, 1 otherwise.
"""
import argparse
import ast
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
FIX = HERE / "fixtures" / "step83"

SOURCES = {
    "params": ROOT / "params.yaml",
    "prop": ROOT / "docs/sketches/proposed_params.yaml",
    "o123": ROOT / "research/quinn/sketch3d/proposed_overlay_12.3.yaml",
    "o124": ROOT / "research/quinn/sketch3d/proposed_overlay_12.4.yaml",
}
LAYOUT = ROOT / "research/quinn/cr_scratch/step12.4_engineer_layout.md"
TEST_DIRS = [ROOT / "tests", ROOT / "tests/probes"]

# Detail 4 seed keys, and the seed groups named in the Step 8.3 brief (every params key in the group gets a row).
SEED_KEYS = [
    "upper.park_z", "upper.park_stroke", "upper.park_lock", "upper.manual_raise", "upper.raise_fuse",
    "upper.load_clearance", "upper.metal_stop", "hoist.anchor_member", "column.spacing", "strap.rating",
    "strap.handle_radial", "stop.height_range", "stop.start_z", "stop.pad_xy", "stop.rated_load", "icd.stop_rating",
    "icd.coaxiality_chain", "icd.column_foot_moment", "icd.torque_reaction", "icd.tipover_statement",
    "icd.mass_target", "icd.footprint_x", "icd.footprint_y", "frame.members", "install.hook_height_min",
]
SEED_GROUPS = ["upper", "stop", "icd", "hoist", "column", "strap"]

# Retired structure terms: Detail 4 search terms plus the parts the 12.3 / 12.4 layout and Design Note 55 delete.
TERMS = {
    "column.spacing|column_spacing": r"column\.spacing|column_spacing",
    "hoist": r"hoist",
    "park (pin, lock, stroke)": r"park",
    "strap": r"strap",
    "1540": r"1540",
    "manual_raise": r"manual_raise",
    "raise_fuse": r"raise_fuse",
    "base plate": r"base_plate|base plate|plate_thickness",
    "spigot": r"spigot",
    "ring ear": r"ring_ear|\bear_",
    "gear guard": r"gear_guard",
    "column notch": r"column_notch|frame\.notch",
    "footprint 644 x 608": r"\b644\b|\b608\b",
    "column foot": r"column_foot|column foot",
    "carriage guide": r"carriage_guide|carriage guide",
    "metal stop": r"metal_stop|metal stop",
}

KEY_DISPS = {"ADD", "CHANGE", "VOID", "KEEP"}
TEST_DISPS = {"KEEP", "REWRITE", "RETIRE", "EXPECTED-RED"}
RULING = re.compile(r"Design Note|DN ?\d|Quinn|R2-\d|placeholders|design_12\.4|NO ROLE|Detail 12\.\d|step2_lift_decision")


# ------------------------------------------------------------------ sources
def flat(d, pre=""):
    out = {}
    for k, v in (d or {}).items():
        p = f"{pre}.{k}" if pre else str(k)
        if isinstance(v, dict) and "value" in v:
            out[p] = v
        elif isinstance(v, dict):
            out.update(flat(v, p))
    return out


def load_sources():
    return {n: flat(yaml.safe_load(p.read_text(encoding="utf-8"))) for n, p in SOURCES.items()}


def sean_owned():
    sec = LAYOUT.read_text(encoding="utf-8").split("## Sean-owned changes", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"^\| `([^`]+)` \|", sec, re.M)


def required_keys(src, sean):
    req = set(src["o123"]) | set(src["o124"]) | set(SEED_KEYS) | set(sean)
    req |= {k for k in src["params"] if k.split(".")[0] in SEED_GROUPS}
    return req


def all_known_keys(src):
    s = set()
    for d in src.values():
        s |= set(d)
    return s


# ------------------------------------------------------------------ change list
def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_list(path):
    """Key rows start '| K-', test rows '| T-'. Returns (keys, tests)."""
    keys, tests = [], []
    if path is None or not Path(path).exists():
        return keys, tests
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        if ln.startswith("| K-"):
            c = cells(ln)
            if len(c) < 9:
                c += [""] * (9 - len(c))
            keys.append({"id": c[0], "key": c[1].strip("`"), "disp": c[2].split()[0] if c[2] else "", "old": c[3],
                         "new": c[4], "status": c[5], "owner": c[6], "sign": c[7], "reason": c[8], "ncols": len(c)})
        elif ln.startswith("| T-"):
            c = cells(ln)
            if len(c) < 8:
                c += [""] * (8 - len(c))
            tests.append({"id": c[0], "file": c[1].strip("`"), "func": c[2].strip("`"), "disp": c[3].split()[0] if c[3] else "",
                          "names": c[4], "reason": c[5], "repl": c[6], "hold": c[7]})
    return keys, tests


def expand(keyrows, known):
    """Key rows may be exact keys or group wildcards 'grp.*' / 'grp.prefix*'."""
    out = {}
    for r in keyrows:
        k = r["key"]
        if k.endswith("*"):
            stem = k[:-1]
            for kk in known:
                if kk.startswith(stem):
                    out.setdefault(kk, r)
        else:
            out[k] = r
    return out


# ------------------------------------------------------------------ test grep
def func_spans(text):
    """[(start, end, name)] for top-level defs and class methods (Class::method)."""
    spans = []
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return spans
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            spans.append((n.lineno, n.end_lineno, n.name))
            for dec in n.decorator_list:
                spans.append((dec.lineno, dec.end_lineno, n.name))
        elif isinstance(n, ast.ClassDef):
            for m in n.body:
                if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    spans.append((m.lineno, m.end_lineno, f"{n.name}::{m.name}"))
    return spans


def test_files(dirs):
    out = []
    for d in dirs:
        out += sorted(p for p in Path(d).glob("*.py"))
    return out


def grep_hits(patterns, dirs, base):
    """patterns: {label: regex}. Returns {(relfile, func): set(labels)}."""
    comp = {lab: re.compile(rx, re.I) for lab, rx in patterns.items()}
    hits = {}
    for f in test_files(dirs):
        text = f.read_text(encoding="utf-8", errors="replace")
        spans = func_spans(text)
        rel = f.relative_to(base).as_posix()
        for i, ln in enumerate(text.splitlines(), 1):
            for lab, rx in comp.items():
                if rx.search(ln):
                    fn = "<module>"
                    for a, b, name in spans:
                        if a <= i <= b:
                            fn = name
                            break
                    hits.setdefault((rel, fn), set()).add(lab)
    return hits


def key_regex(k):
    return r"(?<![\w.])" + re.escape(k) + r"(?![\w])"


# ------------------------------------------------------------------ checks
def a4_1(keys, tests, src, sean, dirs, base, terms=TERMS, required=None):
    fails = []
    known = all_known_keys(src) if src else set()
    req = required if required is not None else required_keys(src, sean)
    rows = expand(keys, known | req)
    for k in sorted(req - set(rows)):
        fails.append(f"A4-1a no key row: {k}")
    for r in keys:
        if r["disp"] not in KEY_DISPS:
            fails.append(f"A4-1a {r['id']} {r['key']}: disposition {r['disp']!r} not in {sorted(KEY_DISPS)}")
    for k in sean:
        r = rows.get(k)
        if r and (r["owner"].split()[0:1] != ["Sean"] or r["ncols"] < 9):
            fails.append(f"A4-1b {k}: owner {r['owner']!r} or no 'Sean signs' column")
    pats = {k: key_regex(k) for k, r in rows.items() if r["disp"] in ("ADD", "CHANGE", "VOID")}
    pats.update(terms)
    hits = grep_hits(pats, dirs, base)
    have = {(t["file"], t["func"]) for t in tests}
    for (f, fn), labs in sorted(hits.items()):
        if (f, fn) not in have:
            fails.append(f"A4-1c no test row: {f}::{fn} names {', '.join(sorted(labs))}")
    for t in tests:
        if t["disp"] not in TEST_DISPS:
            fails.append(f"A4-1c {t['id']} {t['file']}::{t['func']}: disposition {t['disp']!r}")
    return fails, hits


def _none_with_reason(s):
    return bool(re.match(r"none\b\s*[:(,;-]?\s*\S.{4,}", s.strip(), re.I))


def a4_2(keys, tests):
    fails = []
    for t in tests:
        if t["disp"] == "RETIRE":
            if len(t["reason"].strip()) < 5:
                fails.append(f"A4-2 {t['id']} {t['file']}::{t['func']}: RETIRE without a reason")
            r = t["repl"].strip()
            if not r or (r.lower().startswith("none") and not _none_with_reason(r)):
                fails.append(f"A4-2 {t['id']} {t['file']}::{t['func']}: RETIRE without a replacement or 'none' with reason")
    for k in keys:
        if k["disp"] == "VOID" and not RULING.search(k["reason"]):
            fails.append(f"A4-2v {k['id']} {k['key']}: VOID without a reason citing its ruling")
    return fails


def read_inventory(path):
    ids = []
    for ln in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        ln = ln.strip()
        if "::" in ln and not ln.startswith(("FAILED", "ERROR", "PASSED", "=")):
            ids.append(ln.split(" ")[0])
    return ids


def base_id(nid):
    """'tests/f.py::test_x[p]' -> ('tests/f.py', 'test_x')."""
    f, _, rest = nid.partition("::")
    return f, rest.split("[")[0]


def a4_3(tests, before, after):
    gone = sorted(set(before) - set(after))
    retired = {(t["file"], t["func"]) for t in tests if t["disp"] == "RETIRE"}
    return [f"A4-3 node gone without a RETIRE row: {n}" for n in gone if base_id(n) not in retired]


def read_results(collect, log):
    ids = read_inventory(collect)
    red = set()
    for ln in Path(log).read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"(FAILED|ERROR) (\S+)", ln.strip())
        if m:
            red.add(m.group(2))
    return {n: ("red" if n in red else "green") for n in ids} | {n: "red" for n in red}


def a4_4(tests, res_before, res_after):
    ok = {(t["file"], t["func"]) for t in tests
          if t["disp"] in ("REWRITE", "EXPECTED-RED") and len(t["reason"].strip()) >= 5 and t["hold"].strip()}
    fails = []
    for n, s in sorted(res_after.items()):
        if s == "red" and res_before.get(n) == "green" and base_id(n) not in ok:
            fails.append(f"A4-4 newly red, not REWRITE or EXPECTED-RED with a reason and a Hold: {n}")
    return fails


# ------------------------------------------------------------------ static inventory
def static_inventory(dirs, base):
    """Function-level node IDs (parametrize ids not expanded): the stand-in when pytest is not installed."""
    out = []
    for d in dirs:
        for f in sorted(Path(d).glob("test_*.py")):
            rel = f.relative_to(base).as_posix()
            tree = ast.parse(f.read_text(encoding="utf-8", errors="replace"))
            for n in tree.body:
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test"):
                    out.append(f"{rel}::{n.name}")
                elif isinstance(n, ast.ClassDef) and n.name.startswith("Test"):
                    for m in n.body:
                        if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and m.name.startswith("test"):
                            out.append(f"{rel}::{n.name}::{m.name}")
    return out


# ------------------------------------------------------------------ fixtures (Z must pass, B must fail)
def run_fixtures():
    res = []
    fx = FIX
    k1, t1 = parse_list(fx / "a4_1_list_z.md")
    req = {"column.spacing", "upper.park_z"}
    terms = {"hoist": r"hoist"}
    z, _ = a4_1(k1, t1, {}, [], [fx / "tests_z"], fx / "tests_z", terms, req)
    b, _ = a4_1(k1, t1, {}, [], [fx / "tests_b"], fx / "tests_b", terms, req)
    res.append(("A4-1", z, b))
    k2, t2 = parse_list(fx / "a4_2_list_z.md")
    k2b, t2b = parse_list(fx / "a4_2_list_b.md")
    res.append(("A4-2", a4_2(k2, t2), a4_2(k2b, t2b)))
    inv_z = static_inventory([fx / "tests_z"], fx / "tests_z")
    inv_b = static_inventory([fx / "tests_b3"], fx / "tests_b3")
    res.append(("A4-3", a4_3(t1, inv_z, inv_z), a4_3(t1, inv_z, inv_b)))
    rb = read_results(fx / "a4_4_collect.txt", fx / "a4_4_log_before.txt")
    rz = read_results(fx / "a4_4_collect.txt", fx / "a4_4_log_after_z.txt")
    rbb = read_results(fx / "a4_4_collect.txt", fx / "a4_4_log_after_b.txt")
    res.append(("A4-4", a4_4(t1, rb, rz), a4_4(t1, rb, rbb)))
    _, t4h = parse_list(fx / "a4_4_list_b_nohold.md")
    res.append(("A4-4h", a4_4(t1, rb, rz), a4_4(t4h, rb, rz)))
    k2v, t2v = parse_list(fx / "a4_2v_list_b.md")
    res.append(("A4-2v", a4_2(k2, t2), a4_2(k2v, t2v)))
    bad = 0
    for cid, zf, bf in res:
        zok, bok = not zf, bool(bf)
        bad += (not zok) + (not bok)
        print(f"{cid}  Z {'PASS' if zok else 'FAIL'} ({len(zf)} findings)  B {'FIRES' if bok else 'SILENT'} ({len(bf)} findings)")
        for m in (zf + bf)[:4]:
            print("     ", m)
    print("FIXTURES", "OK" if not bad else f"BAD {bad}")
    return 0 if not bad else 1


# ------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--list")
    ap.add_argument("--checks", default="A4-1,A4-2")
    ap.add_argument("--fixtures", action="store_true")
    ap.add_argument("--static-inventory")
    ap.add_argument("--inv-before")
    ap.add_argument("--inv-after")
    ap.add_argument("--res-before")
    ap.add_argument("--res-after")
    ap.add_argument("--hits-json", help="write A4-1c grep hits here")
    a = ap.parse_args(argv)
    if a.fixtures:
        return run_fixtures()
    if a.static_inventory:
        inv = static_inventory(TEST_DIRS[:1], ROOT)
        Path(a.static_inventory).write_text("\n".join(inv) + "\n", encoding="utf-8")
        print(f"static inventory: {len(inv)} test functions -> {a.static_inventory}")
        return 0
    keys, tests = parse_list(a.list)
    checks = [c.strip() for c in a.checks.split(",")]
    total = 0
    for c in checks:
        if c == "A4-1":
            src = load_sources()
            fails, hits = a4_1(keys, tests, src, sean_owned(), TEST_DIRS, ROOT)
            if a.hits_json:
                Path(a.hits_json).write_text(json.dumps({f"{f}::{fn}": sorted(l) for (f, fn), l in sorted(hits.items())}, indent=1), encoding="utf-8")
        elif c == "A4-2":
            fails = a4_2(keys, tests)
        elif c == "A4-3":
            fails = a4_3(tests, read_inventory(a.inv_before), read_inventory(a.inv_after))
        elif c == "A4-4":
            cb, lb = a.res_before.split(","); ca, la = a.res_after.split(",")
            fails = a4_4(tests, read_results(cb, lb), read_results(ca, la))
        else:
            print(f"unknown check {c}")
            return 2
        sub = {}
        for m in fails:
            sub[m.split(" ")[0]] = sub.get(m.split(" ")[0], 0) + 1
        print(f"{c}: {'PASS' if not fails else 'FAIL'} {len(fails)} findings {sub if sub else ''}")
        for m in fails[:400]:
            print("   ", m)
        total += len(fails)
    print(f"key rows {len(keys)}, test rows {len(tests)}; findings {total}")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
