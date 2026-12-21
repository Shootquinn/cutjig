"""Step 14.9 outline validation: coverage matrix, external-citation check, detectors,
retired names, internal citations, controls. Adapted from step14/validate_outline.py.
Usage: python -X utf8 validate_outline.py report_test_plan.md report_outline.md
Exit 0 when every check and control passes, 1 otherwise.

Changes from Step 14 (Quinn rulings 2026-12-20):
- ids P\\d+.\\d+, PA.n, PB.n; headings '## n ', '## Appendix [AB] ', '## References'.
- comment format <!-- id: X | covers: ... | facts: F-nn, ... (| note) -->; facts list FACT
  test IDs, no source and no status.
- numbers: own-design numbers need no source. A paragraph that lists an external FACT row
  (plan source 'References: Author (year)') carries that APA citation in its sentence; every
  citation maps to a listed external row and to a References entry; every entry is cited.
- P-INTCITE detector on sentences, captions, headings and comments; P-OLDNAME detector on
  the whole outline reader text and comments.
- WD-A4: synonyms match plurals. r2: 'leadscrew' is the term (Orchestrator ruling), 'jackscrew' a synonym.
- KEPT: X-mode detector hits dispositioned with a reason (plan tests SR-05, CS-02).
r2 (Quinn's 16:51 master): sled-name control (sled base, drill mounting ring, stabilizer collar).

Step 15.2 (DOCX f9b7200 rebuild, every body paragraph in a LOCKED span):
- marker lines <!-- LOCKED Lk --> / <!-- /LOCKED Lk --> are not paragraphs; a paragraph's text is the
  span that closes on the line above its id comment (or the plain line above it, as before);
- marker check: unpaired open or close, nested open, close ID that differs, marker with no ID;
- detectors skip locked text (plan "Detector patterns": locked spans excluded); locked-span hits
  print as information; coverage, numbers and citations still read the locked text;
- coverage control re-pointed: delete P5.13 orphans F-11 (P5.14 cut); marker zero and known-bad controls.
"""
import re, sys

POST_DRAFT = {  # whole-document tests that run only on prose, DOCX or PDF
 "AU-02","AU-04","WD-A1","WD-A4","CA-03","CA-04","CS-01","CS-02","CS-06","PQ-01","PQ-02","PQ-03","PQ-04",
 "PQ-05","PQ-06","PQ-07","PQ-08","PQ-09","PQ-10","PQ-11","PQ-12","PQ-13","PQ-14","PQ-15","SR-01","SR-02",
 "SR-03","SR-04","SR-06","SR-07","SR-08","SR-09","SR-10","SR-11","FB-01","FB-02","FB-03","FB-04","FB-05",
 "FB-06","FB-07","FB-08","FB-09","FB-10","FB-11","FB-12","FB-14","CA-01","WD-C1","AN-04","CW-02","CW-03"}
POST_DRAFT |= {"STE-01", "STE-02", "STE-03", "STE-04"}
RUN_NOW = {"CA-01": "Step 15 run: this matrix", "WD-C1": "cold read at Writer phase A (14.9.3)",
           "PQ-15": "Step 14.9 run: topic sentences, no colon or semicolon outside citations",
           "CS-09": "Step 15 run: P-OLDNAME", "CS-10": "Step 15 run: P-INTCITE",
           "CW-01": "Step 14.9 run: citation_watch.py --controls",
           "PQ-13": "Step 15 run: lockspans.py exit 0 on the outline; marker check below"}
SEPARATE = {"P-ABBR", "P-CITE", "P-OLDNAME", "P-INTCITE"}
KEPT = {  # (paragraph, detector): reason
 ("P1.1", "P-TORQUE"): "SR-05: Quinn's thesis (R4) says the bevel ring transmits torque; no number, no wing nut figure",
 ("PB.1", "P-TORQUE"): "SR-05: holder reaction torque is the Appendix B measurand, no wing nut figure",
 ("PB.3", "P-TORQUE"): "SR-05: holder reaction torque is the Appendix B measurand, no wing nut figure",
 ("PB.7", "P-TORQUE"): "SR-05: core holder torque stop, Appendix B, no wing nut figure",
 ("P5.13", "P-TORQUE"): "SR-05: gearbox output torque on the inner barrel, no number, no wing nut figure",
}
MARK = re.compile(r"^\s*<!--\s*(/?)LOCKED\b\s*(\S*?)\s*-->\s*$")

def markers(text):
    """problems with LOCKED marker lines; [] when every span is paired and well formed."""
    bad, open_id = [], None
    for n, l in enumerate(text.split("\n"), 1):
        if "LOCKED" not in l or not l.strip().startswith("<!--"):
            continue
        m = MARK.match(l)
        if not m or not re.fullmatch(r"L\d+", m.group(2) or ""):
            bad.append((n, "malformed marker")); continue
        close, sid = m.group(1) == "/", m.group(2)
        if not close:
            if open_id:
                bad.append((n, f"open {sid} inside {open_id}"))
            open_id = sid
        else:
            if not open_id:
                bad.append((n, f"close {sid} with no open span"))
            elif sid != open_id:
                bad.append((n, f"close {sid} differs from open {open_id}"))
            open_id = None
    if open_id:
        bad.append(("end", f"open {open_id} never closed"))
    return bad

def plan(path):
    t = open(path, encoding="utf-8").read()
    tests = {}
    for l in t.split("\n"):
        if not re.match(r"^\| (WD-[A-Z]\d|[A-Z]{1,4}-\d{2}) \|", l):
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == 11:
            tests[c[0]] = {"scope": c[1], "group": c[2], "src": c[8], "status": c[9]}
    pats = dict(re.findall(r"^(P-[A-Z]+) {2,}(\S.+)$", t, re.M))
    terms = []
    m = re.search(r"## Term list.*?\n\|---\|---\|\n(.*?)\n\n", t, re.S)
    for l in m.group(1).split("\n"):
        c = [x.strip() for x in l.split("|")]
        syn = re.sub(r"\([^)]*\)", "", c[2])
        terms.append((c[1], [s.strip() for s in syn.split(",") if s.strip()]))
    al = re.search(r"P-ABBR allowed list \(defined or exempt\): (.*?)\. ", t).group(1)
    allowed = {x.strip() for x in al.split(",")}
    return tests, pats, terms, allowed

def outline(text):
    paras, lines = [], text.split("\n")
    for i, l in enumerate(lines):
        m = re.match(r"<!-- id: (P\d+\.\d+|PA\.\d+|PB\.\d+) \| covers: ([^|]*)\| facts: ([^|]*?)\s*(\|.*)?-->", l.strip())
        if m:
            cov = [x.strip() for x in m.group(2).split(",") if x.strip()]
            facts = [x.strip() for x in m.group(3).split(",") if x.strip() and x.strip() != "none"]
            prev, locked = lines[i - 1].strip(), False
            c = MARK.match(prev)
            if c and c.group(1) == "/":
                j = i - 2
                while j >= 0 and not MARK.match(lines[j]):
                    j -= 1
                prev, locked = " ".join(x.strip() for x in lines[j + 1:i - 1] if x.strip()), True
            paras.append({"id": m.group(1), "sent": prev, "covers": cov, "facts": facts,
                          "comment": l.strip(), "locked": locked})
    return paras

def split_refs(text):
    i = text.find("\n## References")
    return (text, "") if i < 0 else (text[:i], text[i:])

def reader_lines(body):
    """headings, sentences, captions: every non-comment line before References."""
    nb = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    return [l.strip() for l in nb.split("\n") if l.strip()]

def comments(body):
    return re.findall(r"<!--.*?-->", body, flags=re.S)

def coverage(tests, paras):
    covered = {}
    for p in paras:
        for c in p["covers"]:
            covered.setdefault(c, []).append(p["id"])
    orphans_t = [k for k, v in tests.items() if k not in covered and not (v["scope"] == "WD" and (k in POST_DRAFT or k in RUN_NOW))]
    orphans_p = [p["id"] for p in paras if not p["covers"]]
    unknown = [c for c in covered if c not in tests]
    return covered, orphans_t, orphans_p, unknown

def ref_authors(refs):
    out = []
    for l in refs.split("\n")[1:]:
        m = re.match(r"^([A-Z][A-Za-z-]+(?: [A-Z][A-Za-z-]+)*)[.,]", l.strip())
        if m:
            out.append(m.group(1))
    return out

def cite_keys(sent, pcite):
    keys = []
    for m in re.finditer(pcite, sent):
        for part in m.group(0)[1:-1].split(";"):
            a = part.split(",")[0].strip()
            keys.append(a.split(" et al.")[0].split(" & ")[0].strip())
    return keys

def numbers(tests, paras, pcite, refs_auth):
    """external-claim check; own-design numbers need no source."""
    bad, cited_all = [], set()
    for p in paras:
        keys = cite_keys(p["sent"], pcite)
        cited_all |= set(keys)
        ext = []
        for f in p["facts"]:
            if f not in tests:
                bad.append((p["id"], f"{f} not in plan")); continue
            if tests[f]["group"] != "FACT":
                bad.append((p["id"], f"{f} is not a FACT row")); continue
            s = tests[f]["src"]
            if s.startswith("References:"):
                a = re.match(r"References: ([A-Z][A-Za-z-]+(?: [A-Z][A-Za-z-]+)*)", s).group(1)
                ext.append(a)
                if a not in keys:
                    bad.append((p["id"], f"external claim {f} without its APA citation ({a})"))
        for k in keys:
            if k not in ext:
                bad.append((p["id"], f"citation {k} with no external FACT row in facts"))
            if k not in refs_auth:
                bad.append((p["id"], f"citation {k} with no References entry"))
        if re.search(r"\(\s*[A-Z][^()]*\d{4}\)", p["sent"]) and not keys:
            bad.append((p["id"], "malformed citation (P-CITE no match)"))
    for a in refs_auth:
        if a not in cited_all:
            bad.append(("References", f"entry {a} never cited"))
    return bad

def detect(pats, paras, terms, allowed):
    hits = []
    for p in paras:
        s = re.sub(pats["P-CITE"], "", p["sent"])
        for name, rx in pats.items():
            if name in SEPARATE:
                continue
            for m in re.finditer(rx, s, re.I):
                hits.append((p["id"], name, m.group(0)))
        for m in re.finditer(pats["P-ABBR"], s):
            if m.group(0) not in allowed and not re.match(r"^\d", m.group(0)):
                hits.append((p["id"], "P-ABBR", m.group(0)))
        for term, syns in terms:
            for sy in syns:
                n = len(re.findall(r"\b" + re.escape(sy) + r"s?\b", s, re.I))
                if n > 0:
                    hits.append((p["id"], "WD-A4 synonym", sy))
    lk = {p["id"] for p in paras if p.get("locked")}
    info = [h for h in hits if h[0] in lk]
    hits = [h for h in hits if h[0] not in lk]
    kept = [h for h in hits if (h[0], h[1]) in KEPT]
    detect.locked_info = info
    return [h for h in hits if (h[0], h[1]) not in KEPT], kept

def scan(rx, lines, flags=re.I):
    return [(l[:70], m.group(0)) for l in lines for m in re.finditer(rx, l, flags)]

def main():
    tests, pats, terms, allowed = plan(sys.argv[1])
    text = open(sys.argv[2], encoding="utf-8").read()
    body, refs = split_refs(text)
    paras = outline(text)
    refs_auth = ref_authors(refs)
    rl = reader_lines(body)
    cm = comments(body)
    cov, ot, op, unk = coverage(tests, paras)
    nb = numbers(tests, paras, pats["P-CITE"], refs_auth)
    dh, kept = detect(pats, paras, terms, allowed)
    linfo = detect.locked_info
    mk = markers(text)
    old = scan(pats["P-OLDNAME"], rl + cm)
    ic = scan(pats["P-INTCITE"], rl + cm)
    secs = len(re.findall(r"^## \d+ ", text, re.M))
    apps = len(re.findall(r"^## Appendix [AB] ", text, re.M))
    print(f"tests {len(tests)}, paragraphs {len(paras)}, numbered sections {secs}, appendices {apps}, "
          f"references {len(refs_auth)}, citations {sum(len(cite_keys(p['sent'], pats['P-CITE'])) for p in paras)}")
    print(f"orphan tests {ot}; orphan paragraphs {op}; unknown IDs {unk}")
    print(f"external-citation problems {nb}")
    print(f"detector hits {dh}")
    print(f"detector hits kept with disposition {[(h, KEPT[(h[0], h[1])]) for h in kept]}")
    print(f"locked paragraphs {sum(1 for p in paras if p.get('locked'))} of {len(paras)}; LOCKED marker problems {mk}")
    print(f"detector hits in locked text (Quinn's text, information only, {len(linfo)}): {linfo}")
    print(f"P-OLDNAME hits {old}")
    print(f"P-INTCITE hits {ic}")
    ok = not (ot or op or unk or nb or dh or old or ic or mk) and secs == 7 and apps == 2 and bool(refs)
    c = []
    c.append(("zero: full matrix no orphans", not ot and not op))
    drop = [p for p in paras if p["id"] != "P5.13"]
    _, ot2, _, _ = coverage(tests, drop)
    c.append(("known-bad: delete P5.13 (iris, throat remapped from cut P5.14) orphans F-11", "F-11" in ot2))
    mz = "<!-- LOCKED L1 -->\nQuinn's text.\n<!-- /LOCKED L1 -->\n<!-- id: PX | covers: F-01 | facts: none -->"
    c.append(("zero: paired LOCKED span reads 0 marker problems; its text is the paragraph text",
              markers(mz) == [] and outline(mz.replace("PX", "P9.1"))[0]["sent"] == "Quinn's text."))
    mb = ["<!-- LOCKED L1 -->\nText.\n<!-- id: P9.1 | covers: F-01 | facts: none -->",
          "<!-- LOCKED L1 -->\nText.\n<!-- /LOCKED L2 -->",
          "<!-- LOCKED -->\nText.\n<!-- /LOCKED -->",
          "Text.\n<!-- /LOCKED L3 -->"]
    c.append(("known-bad: unpaired open, close ID differs, marker with no ID, close with no open each fire",
              all(markers(x) for x in mb)))
    dl, _ = detect(pats, [{"id": "PY", "sent": "The wing nut clamps the chuck, ensuring a robust grip.", "covers": [], "facts": [], "locked": True}], terms, allowed)
    c.append(("locked text: planted tells in a locked paragraph are information only, 0 open hits",
              not dl and len(detect.locked_info) >= 3))
    plant = paras + [{"id": "PX", "sent": "Plant.", "covers": [], "facts": []}]
    _, _, op3, _ = coverage(tests, plant)
    c.append(("known-bad: planted paragraph with no test is orphan", op3 == ["PX"]))
    nb4 = numbers(tests, [{"id": "PX", "sent": "An HX711 amplifier reads the load cell at 80 samples/s.", "covers": ["F-54"], "facts": ["F-54"]}], pats["P-CITE"], refs_auth + [])
    c.append(("known-bad: external claim F-54 with its citation removed fires", any("without its APA citation" in b[1] for b in nb4)))
    nb5 = numbers(tests, [{"id": "PX", "sent": "The ring has 74 balls.", "covers": ["F-31"], "facts": ["F-31"]}], pats["P-CITE"], [])
    c.append(("zero: own-design number with no source reads 0", nb5 == []))
    nb6 = numbers(tests, [{"id": "PX", "sent": "The supply is 36 V (Smith, 2020).", "covers": ["F-50"], "facts": ["F-50"]}], pats["P-CITE"], ["Smith"] and [])
    c.append(("known-bad: citation with no References entry fires", any("no References entry" in b[1] for b in nb6)))
    dh6, _ = detect(pats, [{"id": "PX", "sent": "The wing nut clamps the collet rather than the holder, ensuring a robust grip on the chuck.", "covers": [], "facts": []}], terms, allowed)
    c.append(("known-bad: planted tells fire (NEGPAR, PROC, PUFF, ING, synonym)", {h[1] for h in dh6} >= {"P-NEGPAR", "P-PROC", "P-PUFF", "P-ING", "WD-A4 synonym"}))
    dh7, _ = detect(pats, [{"id": "PX", "sent": "The input spider prints in one piece with its planet pins.", "covers": [], "facts": []}], terms, allowed)
    c.append(("paraphrase: clean sentence reads zero", not dh7))
    dh8, _ = detect(pats, [{"id": "PX", "sent": "Three V-wheels bear on the V-ridge of the stabilizer collar; CF-PC parts print on the Prusa XL (Prusa Research, n.d.).", "covers": [], "facts": []}], terms, allowed)
    c.append(("zero: P-ABBR passes XL, V-wheel, V-ridge, CF-PC; citation stripped", not dh8))
    dh9, _ = detect(pats, [{"id": "PX", "sent": "The ICD sets the ring bore.", "covers": [], "facts": []}], terms, allowed)
    c.append(("known-bad: P-ABBR fires on undefined ICD", [h[2] for h in dh9 if h[1] == "P-ABBR"] == ["ICD"]))
    ic_bad = scan(pats["P-INTCITE"], ["The collet range is 90 to 105 mm (params.yaml:21).",
                                      "<!-- id: PX | covers: F-01 | facts: F-01 (release/bom.md) -->"])
    c.append(("known-bad: planted internal citations fire (sentence and comment)", len({h[0] for h in ic_bad}) == 2))
    ic_zero = scan(pats["P-INTCITE"], ["Seven collets cover 90 to 105 mm in 2.5 mm steps.",
                                       "<!-- id: PX | covers: F-01 | facts: F-01 -->"])
    c.append(("zero: clean sentence and comment read 0 internal citations", not ic_zero))
    old_bad = scan(pats["P-OLDNAME"], ["The PSRU turns the sun.", "The Christmas tree stand holds the collet.",
                                       "A propeller speed reduction unit.", "The xmas tree.", "Then the stand lifts out."])
    c.append(("known-bad: P-OLDNAME fires on all five planted lines", len({h[0] for h in old_bad}) == 5))
    old_zero = scan(pats["P-OLDNAME"], ["The compound planetary gearbox sits in the back cap; the collet holder sits in its saddle.",
                                        "Six PVC pipes stand on the sled base."])
    c.append(("zero and paraphrase: gearbox, collet holder, verb 'stand' read 0", not old_zero))
    ls1, _ = detect(pats, [{"id": "P1.1", "sent": "Three motors drive 1-meter-long leadscrews.", "covers": [], "facts": []}], terms, allowed)
    ls2, _ = detect(pats, [{"id": "P3.3", "sent": "Three jackscrews drive the sled.", "covers": [], "facts": []}], terms, allowed)
    ls3, _ = detect(pats, [{"id": "P3.3", "sent": "One 1 m leadscrew per column; the leadscrews lift the sled.", "covers": [], "facts": []}], terms, allowed)
    c.append(("leadscrew: P1.1 and P3.3 read 0; jackscrew in P3.3 fires", not ls1 and bool(ls2) and not ls3))
    sb, _ = detect(pats, [{"id": "PX", "sent": "The stabilizer ring carries the lead nuts, and the lower support collar steadies the drill ring.", "covers": [], "facts": []}], terms, allowed)
    sz, _ = detect(pats, [{"id": "PX", "sent": "The sled base carries the lead nuts and the stabilizer collar provision below the drill mounting ring.", "covers": [], "facts": []}], terms, allowed)
    c.append(("r2 sled names: stabilizer ring, lower support collar, drill ring fire; sled base, stabilizer collar, drill mounting ring read 0",
              {h[2] for h in sb if h[1] == "WD-A4 synonym"} >= {"stabilizer ring", "lower support collar", "drill ring"} and not sz))
    for name, r in c:
        print(f"control {'PASS' if r else 'FAIL'}: {name}")
        ok = ok and r
    print("matrix:")
    for k in tests:
        print(f"{k}\t{tests[k]['scope']}\t{', '.join(cov.get(k, [])) or RUN_NOW.get(k) or ('post-draft' if k in POST_DRAFT else 'ORPHAN')}")
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
