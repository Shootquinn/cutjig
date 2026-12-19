"""Step 14 outline validation: coverage matrix, number-to-fact check, detectors, controls.
Usage: python -X utf8 validate_outline.py report_test_plan.md report_outline.md
Exit 0 when every check and control passes, 1 otherwise."""
import re, sys

POST_DRAFT = {  # whole-document tests that run only on prose, DOCX or PDF
 "AU-02","AU-04","WD-A1","WD-A4","CA-03","CS-01","CS-02","CS-06","PQ-01","PQ-02","PQ-03","PQ-04","PQ-05",
 "PQ-06","PQ-07","PQ-08","PQ-09","PQ-10","PQ-11","PQ-12","PQ-13","PQ-14","PQ-15","SR-01","SR-02","SR-03",
 "SR-04","SR-06","SR-07","SR-08","SR-09","SR-10","SR-11","FB-01","FB-02","FB-03","FB-04","FB-05","FB-06",
 "FB-07","FB-08","FB-09","FB-10","FB-11","FB-12","FB-14","CA-01","WD-C1"}
STEP14_RUN = {"CA-01": "Step 14 run: this matrix", "WD-C1": "Step 14 run: cold read 8 of 8", "PQ-15": "Step 14 run: topic sentences PUNCT 0"}
DESIG = r"(Table|Figure) \d+|NEMA \d+|HGR15|HGH15CA|Tr10x8|30-6060|M6|CF-PC"
NUMWORDS = r"\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b"
ALLOWED = set("PLA CF-PC PETG PTFE PVC NEMA PSRU HGR15 HGH15CA Tr10x8 DOCX PDF ID OD M5 M6 CAD STEP ISO DIN XL".split())

def plan(path):
    t = open(path, encoding="utf-8").read()
    tests = {}
    for l in t.split("\n"):
        c = [x.strip() for x in l.split("|")]
        if len(c) >= 13 and re.match(r"^[A-Z]{1,3}(-[A-Z]?\d+|-[A-Z]\d)$", c[1]):
            tests[c[1]] = {"scope": c[2], "status": c[10]}
    pats = dict(re.findall(r"^(P-[A-Z]+) {2,}(\S.+)$", t, re.M))
    terms = []
    m = re.search(r"## Term list.*?\n\|---\|---\|\n(.*?)\n\n", t, re.S)
    for l in m.group(1).split("\n"):
        c = [x.strip() for x in l.split("|")]
        terms.append((c[1], [s.split(" (")[0].strip() for s in c[2].split(",")]))
    return tests, pats, terms

def outline(text):
    paras, lines = [], text.split("\n")
    for i, l in enumerate(lines):
        m = re.match(r"<!-- id: (P[\d.]+) \| covers: ([^|]*)\| facts: ([^|]*?)\s*(\|.*)?-->", l.strip())
        if m:
            sent = lines[i - 1].strip()
            cov = [x.strip() for x in m.group(2).split(",") if x.strip()]
            paras.append({"id": m.group(1), "sent": sent, "covers": cov, "facts": m.group(3).strip(), "line": i})
    return paras

def coverage(tests, paras):
    covered = {}
    for p in paras:
        for c in p["covers"]:
            covered.setdefault(c, []).append(p["id"])
    orphans_t = [k for k, v in tests.items() if k not in covered and not (v["scope"] == "WD" and k in POST_DRAFT)]
    orphans_p = [p["id"] for p in paras if not p["covers"]]
    unknown = [c for c in covered if c not in tests]
    return covered, orphans_t, orphans_p, unknown

def numbers(tests, paras):
    bad = []
    for p in paras:
        s = re.sub(r"\[[^\]]*\]", "", p["sent"])
        s2 = re.sub(DESIG, "", s)
        has = re.search(r"\d", s2) or re.search(NUMWORDS, s2, re.I)
        cited = re.findall(r"\b([A-Z]{1,3}-\d+)\s*\(([^)]*)\)", p["facts"])
        if has and not cited:
            bad.append((p["id"], "number with no fact test"))
        for tid, st in cited:
            if tid not in tests:
                bad.append((p["id"], f"{tid} not in plan"))
            elif tests[tid]["status"] != st:
                bad.append((p["id"], f"{tid} status '{st}' != plan '{tests[tid]['status']}'"))
    return bad

def detect(pats, paras, terms):
    hits = []
    for p in paras:
        s = re.sub(r"\[[^\]]*\]", "", p["sent"])
        for name, rx in pats.items():
            if name in ("P-ABBR", "P-CITE"):
                continue
            for m in re.finditer(rx, s, re.I):
                hits.append((p["id"], name, m.group(0)))
        for m in re.finditer(pats["P-ABBR"], s):
            if m.group(0) not in ALLOWED and not re.match(r"^\d", m.group(0)):
                hits.append((p["id"], "P-ABBR", m.group(0)))
        for term, syns in terms:
            for sy in syns:
                if re.search(r"\b" + re.escape(sy) + r"\b", s, re.I):
                    hits.append((p["id"], "WD-A4 synonym", sy))
    return hits

def main():
    tests, pats, terms = plan(sys.argv[1])
    text = open(sys.argv[2], encoding="utf-8").read()
    paras = outline(text)
    ok = True
    cov, ot, op, unk = coverage(tests, paras)
    nb = numbers(tests, paras)
    dh = detect(pats, paras, terms)
    print(f"tests {len(tests)}, paragraphs {len(paras)}, sections {len(re.findall(r'^## \d+ ', text, re.M))}")
    print(f"orphan tests {ot}; orphan paragraphs {op}; unknown IDs {unk}")
    print(f"number-to-fact problems {nb}")
    print(f"detector hits {dh}")
    ok = not (ot or op or unk or nb or dh)
    # controls
    c = []
    c.append(("zero: full matrix no orphans", not ot and not op))
    drop = [p for p in paras if p["id"] != "P8.3"]
    _, ot2, _, _ = coverage(tests, drop)
    c.append(("known-bad: delete P8.3 orphans F-11", "F-11" in ot2))
    plant = paras + [{"id": "PX", "sent": "Plant.", "covers": [], "facts": "none"}]
    _, _, op3, _ = coverage(tests, plant)
    c.append(("known-bad: planted paragraph with no test is orphan", op3 == ["PX"]))
    nb4 = numbers(tests, [{"id": "PX", "sent": "The ring has 74 balls.", "covers": ["F-31"], "facts": "none"}])
    c.append(("known-bad: number with no fact test fires", bool(nb4)))
    nb5 = numbers(tests, [{"id": "PX", "sent": "The throat is 101.5 mm.", "covers": ["F-11"], "facts": "F-11 (UNVERIFIED)"}])
    c.append(("known-bad: status mismatch fires", bool(nb5)))
    dh6 = detect(pats, [{"id": "PX", "sent": "The wing nut clamps the collet rather than the holder, ensuring a robust grip on the chuck.", "covers": [], "facts": ""}], terms)
    c.append(("known-bad: planted tells fire (NEGPAR, PROC, PUFF, ING, synonym)", {h[1] for h in dh6} >= {"P-NEGPAR", "P-PROC", "P-PUFF", "P-ING", "WD-A4 synonym"}))
    dh7 = detect(pats, [{"id": "PX", "sent": "The input spider prints in one piece with its planet pins.", "covers": [], "facts": ""}], terms)
    c.append(("paraphrase: clean sentence reads zero", not dh7))
    dh8 = detect(pats, [{"id": "PX", "sent": "Three V-wheels bear on a V-ridge collar; CF-PC parts print on the Prusa XL.", "covers": [], "facts": ""}], terms)
    c.append(("zero: P-ABBR passes XL, V-wheel, V-ridge, CF-PC", not dh8))
    dh9 = detect(pats, [{"id": "PX", "sent": "The ICD sets the ring bore.", "covers": [], "facts": ""}], terms)
    c.append(("known-bad: P-ABBR fires on undefined ICD", [h[2] for h in dh9 if h[1] == "P-ABBR"] == ["ICD"]))
    for name, r in c:
        print(f"control {'PASS' if r else 'FAIL'}: {name}")
        ok = ok and r
    print("matrix:")
    for k in tests:
        print(f"{k}\t{tests[k]['scope']}\t{', '.join(cov.get(k, [])) or STEP14_RUN.get(k) or ('post-draft' if k in POST_DRAFT else 'ORPHAN')}")
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
