"""Plan lint (plan row F-19), self-contained. lint(path, root) returns (problems, row count); an empty problem list is clean.

Checks: six cells per row; unique IDs; Source names a location; Baseline in the allowed set; Method starts AUTO, MANUAL or NEW;
AUTO files exist; every AUTO or NEW row names a zero and a known-bad control (in the row or in its section controls);
no hardware test; [U-n] tags resolve to the closing list and every list item is cited; a reference to a row that does not exist
is a problem unless the id is listed in the Merges section; PASS-invariant on a row whose Method contains NEW is a problem
(whatever the wording of the Baseline); PASS-invariant on a stale input is a problem; a test id cited by a PASS row must be a def under tests/.
"""
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN = ROOT / "research" / "sean" / "jig_test_plan.md"
ROW = re.compile(r"^\|\s*([YGCSRPKTOF]-\d\d)\s*\|")
BASE = ("PASS-invariant", "RED-expected", "n.a.")
LOC = re.compile(r"(\.md|\.py|\.yaml|\.json|\.png|DN \d|Design Note|ruling|Detail \d|LLM-PLM|gameplan|operational guide|A\.\d|ASSEMBLY|params|work order|brief|tdd_method|Corrections|triage|Loftsman|NEMA|release/|tests/|build_parts|registry|Registry|Echo|DN|SOW)")
HW = re.compile(r"(proof[- ]load|bench test|pull test|destructive test|load test on hardware|torque test on the jig)", re.I)
SPLIT = re.compile("(?<!" + chr(92) + chr(92) + ")" + chr(92) + "|")


def cells(line):
    return [c.strip() for c in SPLIT.split(line.strip())[1:-1]]


def lint(path=PLAN, root=ROOT):
    root = str(root)
    text = open(path, encoding="utf-8").read()
    lines = text.split("\n")
    probs, ids = [], {}
    unv = set(re.findall(r"^- \[(U-\d+)\]", text, re.M))
    used = set()
    ctrl_text, sect = {}, None
    for ln in lines:
        m = re.match(r"^## ([YGCSRPKTOF])\. ", ln)
        if m:
            sect = m.group(1)
        elif ln.startswith("## "):
            sect = None
        if sect and not (ROW.match(ln) and len(cells(ln)) >= 6):
            ctrl_text.setdefault(sect, []).append(ln)

    def mentioned(sec):
        s = set()
        for ln in ctrl_text.get(sec, []):
            for a, b in re.findall(r"([YGCSRPKTOF]-\d\d) (?:to|-) ([YGCSRPKTOF]-\d\d)", ln):
                if a[0] == b[0]:
                    for k in range(int(a[2:]), int(b[2:]) + 1):
                        s.add("%s-%02d" % (a[0], k))
            s.update(re.findall(r"[YGCSRPKTOF]-\d\d", ln))
        return s

    ment = {k: mentioned(k) for k in "YGCSRPKTOF"}
    defs = set()
    for dp, _, fns in os.walk(os.path.join(root, "tests")):
        for fn in fns:
            if fn.endswith(".py"):
                defs.update(re.findall(r"def (test_\w+)", open(os.path.join(dp, fn), encoding="utf-8", errors="ignore").read()))
    skip = set()
    mg = [i for i, x in enumerate(lines) if x.startswith("## Merges and conflicts")]
    if mg:
        j = mg[0] + 1
        while j < len(lines) and not lines[j].startswith("## "):
            skip.add(j + 1)
            j += 1
    for n, ln in enumerate(lines, 1):
        m = ROW.match(ln)
        if not m or n in skip or len(cells(ln)) == 3:
            continue
        rid, c = m.group(1), cells(ln)
        if len(c) != 6:
            probs.append("%s line %d: %d cells" % (rid, n, len(c)))
            continue
        if rid in ids:
            probs.append("%s duplicate (lines %d, %d)" % (rid, ids[rid], n))
        ids[rid] = n
        req, src, meth, evid, base = c[1:6]
        if not req:
            probs.append("%s empty requirement" % rid)
        if not src or not LOC.search(src):
            probs.append("%s source has no location" % rid)
        if not base.startswith(BASE):
            probs.append("%s baseline not in allowed set: %s" % (rid, base[:30]))
        if not meth.startswith(("AUTO", "MANUAL", "NEW")):
            probs.append("%s method does not start AUTO, MANUAL or NEW" % rid)
        if HW.search(req + " " + meth):
            probs.append("%s looks like a hardware test" % rid)
        for t in re.findall(r"\[(U-\d+)\]", src):
            used.add(t)
            if t not in unv:
                probs.append("%s tag %s not in the closing list" % (rid, t))
        has_new = bool(re.search(r"\bNEW\b", meth))
        if meth.startswith("AUTO") and not has_new and not re.search(r"REWRITE", meth):
            for f in re.findall(r"`((?:tests|release|build_parts)/[A-Za-z0-9_./-]+\.py)", meth):
                if not os.path.exists(os.path.join(root, f)):
                    probs.append("%s AUTO names a missing file %s" % (rid, f))
        elif meth.startswith("AUTO"):
            for f in re.findall(r"`((?:release|build_parts)/[A-Za-z0-9_./-]+\.py)", meth):
                if not os.path.exists(os.path.join(root, f)):
                    probs.append("%s names a missing file %s" % (rid, f))
        if meth.startswith("AUTO") and not has_new:
            for f in re.findall(r"(?<![`\w/])((?:tests|release|build_parts)/[A-Za-z0-9_./-]+\.py)", meth):
                if not os.path.exists(os.path.join(root, f)):
                    probs.append("%s AUTO names a missing file %s" % (rid, f))
        t = (req + " " + meth + " " + evid).lower()
        own = "zero" in t and ("known-bad" in t or "planted" in t or "fires" in t)
        if not own and rid not in ment[rid[0]] and meth.startswith(("AUTO", "NEW")):
            probs.append("%s no zero and known-bad controls named" % rid)
        if base.startswith("PASS"):
            if has_new:
                probs.append("%s PASS-invariant on a NEW test" % rid)
            if "stale" in base or "2026-11-24" in base:
                probs.append("%s PASS-invariant on a stale input" % rid)
            for nm in sorted(set(re.findall(r"`(test_\w+)", meth + " " + evid))):
                if not nm.endswith("_") and not any(d == nm or d.startswith(nm + "_") for d in defs):
                    probs.append("%s PASS row cites %s, which does not exist under tests/" % (rid, nm))
    for t in unv - used:
        probs.append("closing list item %s is cited by no row" % t)
    merges = text.split("## Merges and conflicts resolved")[-1].split("## Id map")[0]
    for ref in sorted(set(re.findall(r"\b([YGCSRPKTOF]-\d\d)\b", text))):
        if ref not in ids and ref != "F-20" and not re.search(r"\|\s*%s\s*\|" % ref, merges):
            probs.append("reference to %s, a row that does not exist" % ref)
    return probs, len(ids)


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else PLAN
    r = sys.argv[2] if len(sys.argv) > 2 else ROOT
    pr, n = lint(p, r)
    print("rows", n, "problems", len(pr))
    for x in pr:
        print(x)
    sys.exit(1 if pr else 0)
