# Step 14.9 close: outline revamp from Quinn's DOCX (Manager, 2026-12-20)

## Verdict

READY. Every done criterion in `step14.9_manager_open.md` is met; criterion 8 carries one PUNCT row kept by Orchestrator ruling, and criterion 9 passes at 7 of 8 with a process fault recorded below. Gate: Quinn's manual pass on `report_outline_review.docx`. Step 15 opens on his word. Not committed.

## Done criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | R1 structure: seven sections, Appendices A and B, References; ids and covers; DOCX order and cuts | MET | `report_outline.md` headings 1 Thesis Statement to 7 Fabrication and Bill of Materials, Appendix A, Appendix B, References. Validator: 66 paragraphs, 7 numbered sections, 2 appendices, orphans 0, unknown ids 0 |
| 2 | Zero PSRU, propeller speed, Christmas, xmas, "stand" as part name in outline, DOCX, PDF; test plan report-facing text renamed | MET | grep at close: 0 hits in `report_outline.md` and `review_docx_text.md`; one "stand" in P4.3 is a verb ("link pipes stand on"). PDF grep 0 (build record). P-OLDNAME 0. Test plan thesis, key, term list and P-ABBR list carry core holder, collet holder, clamp sleeve, compound planetary gearbox |
| 3 | Gearbox stated as compound planetary, 16 to 1, tooth counts give 16 | MET | P5.7 "a gear reduction ratio of 16 (in) to 1 (out)"; P5.9, P5.10 tooth counts. (1 + 100/60)(1 + 100/20) = (8/3)(6) = 16; mesh 60 + 2(20) = 100, 20 + 2(40) = 100 (Engineer disposition (f)) |
| 4 | Thesis content and order unchanged; edits listed before and after; fact errors flagged | MET | Engineer disposition (b), 7 edits; Editor log, 2 P1.1 edits; Writer log, 5 P1.1 edits and phase B mark 1. Two fact flags raised by the Editor and carried by the Writer; both in the DOCX disposition table (F1, F2) and below for Quinn |
| 5a | APA in-text citations to References; each with a test naming the same reference; citation watch section, script and results | MET | 4 References entries, 5 citations (Avia Semiconductor n.d.; Leadshine 2009 x2; Prusa Research n.d.; Texas Instruments 2022). F-45, F-49, F-54, F-55, F-56 name the same entries. `citation_watch.py` controls 4 of 4 PASS |
| 5 | R5: zero internal citations and internal `facts:` entries; zero internal sources in FACT rows; no DECLARED substitute; external rows keep source | MET | P-INTCITE 0 on outline and DOCX text; tally controls 7 of 7 PASS (file:line fires, QMOD fires, own-design DECLARED fires). F-58 and F-59 sources emptied (own design) after the Orchestrator removed Zhang (2022) and Zhou (2017) from PB.9 and PB.10 under the cores ruling |
| 6 | Test plan covers and codes match new ids; broken tests amended or retired with reason; appendix covered; tally PASS | MET | 172 tests (149, 10 retired "Quinn cut section N, 2026-12-20", 33 added). EA-01 to EA-06 and EB-01 to EB-07 cover the appendices. Tally rerun at close: Suite checks PASS (0 problems) |
| 7 | Adapted validator exits 0, every control PASS, planted internal citation fires | MET | Rerun at close: exit 0, RESULT PASS. P-INTCITE control fires on the planted citation; red run on the pre-14.9 outline exits 1 |
| 8 | Editor log; Writer log; AI-tell recount fixed; plain order FLAG fixed or kept; openers PUNCT 0, NOTSAME 0 | MET (one kept row) | Editor log 18 sentences; Writer log 27 (phase A) and 16 (phase B); recount 0 hits. `check_plain_order.py` FLAG 0 (3 PASSIVE in P1.1 fixed by the Writer). `check_outline_openers.py --identical` NOTSAME 0, DIFFERS 0, MISSING 0, EXTRA 0; PUNCT 1 on the Prusa Research URL "https:", kept by Orchestrator ruling (APA 7 requires the URL; References hold no topic sentences) |
| 9 | Cold reader marks fixed or answered; 7 of 8 against the key | MET | 20 marks: 16 fixed, 4 answered (3 thesis flag, 11 settled throat ruling, 13 Q-R8, Q7 no base material fact). Score 7 of 8 (build record). Key question 8 (iris throat) was never asked; see process note |
| 10 | DOCX and PDF rebuilt in Quinn's layout with disposition table; validator and tally PASS after build | MET | `report_outline_review.docx` (64 id paragraphs, 10 headings, 4 references, 7-row disposition table) and 5-page PDF; validator and tally PASS after the build; SHA-256 in the build record |
| 11 | Gameplan rows; Detail 15 to 20 item 18 carries R6 | MET | Steps row 14.9, Detail 14.9, Context Recipes rows 14.9.1 to 14.9.5 and 15, 18; item 18 carries the two-pass Fact-Checker. Closed rows written at this close |

## Citation explosion watch

0 flags in every prose stage: 14.9.1 (7 citations in 7 paragraphs, before the Zhang and Zhou removal), 14.9.2 Editor, 14.9.3 Writer phases A and B, 14.9.4 outline and DOCX text (5 citations in 5 paragraphs, 1 per sentence). No root-cause entry.

## Orchestrator actions during the step

- After 14.9.1: removed the Zhang (2022) and Zhou (2017) citations from PB.9 and PB.10 (cores ruling); F-58 and F-59 sources emptied (own design). "Core hold" to "collet hold" in PB.7.
- After 14.9.3c: PB.7 ending "so the drill can turn the core in its collet" replaced by "so the logger stops all motors when the core holder torque reaches 9.0 N m" (Step 21 Systems Engineer trip).
- Prusa URL colon in References kept (criterion 8).

## Process note: cold-reader question set

The cold-reader prompt (`step14.9_prompt_cold_reader.md`) carried its own 8 questions, written apart from the WD-C1 key in `report_test_plan.md`. The Engineer scored the key from the reader's answers; key question 8 (iris throat, 101.5 mm) had no answer and scored a fail. System cause: two question sets for one test. Fix: the cold-reader prompt copies the 8 questions verbatim from the test plan's WD-C1 key. Not re-run (score meets the threshold). Routed to Step 19 (final cold read).

## Routed items

| Item | Owner | Written into |
|---|---|---|
| Cold-reader prompt takes the WD-C1 key questions verbatim | Step 19 final cold read | gameplan Detail 15 to 20, TDD line 19 |
| R6 two-pass Fact-Checker; 16 to 1 and tooth counts in pass (a); appendix data-sheet claims in pass (b) | Step 18 | gameplan Detail 15 to 20 item 18 (written at open) |
| No internal citations in reporting copy | Step 15 | gameplan Detail 15 to 20 item 15 (written at open) |

## Items for Quinn

1. Thesis, last sentence: "a compound planetary gearbox attached to the inner drill barrel." The gearbox sits in the back cap, which is screwed to the outer barrel (P5.8, P5.20); the output spider is the part joined to the inner barrel.
2. Thesis, first sentence: "built from 30-6060 aluminum extrusion and 3D-printed parts." The jig also uses aluminum plate (drill ring), 20 mm marine-grade plywood (stabilizer ring), aluminum barrel tube and PVC link pipe (P7.1, P7.2).

## r2 (rerun on Quinn's 16:51 master, Manager, 2026-12-20)

### Verdict

READY. Every done criterion in `step14.9_manager_open.md`, as amended by `step14.9_r2_delta.md`, is met on the 16:51 master. Criterion 8 carries the standing Prusa URL PUNCT row; criterion 10 follows r2 rule 4 (no Word comments and no disposition table in the DOCX). Gate: Quinn's manual pass on `report_outline_review.docx` (18:00). Step 15 opens on his word. Not committed.

### Done criteria (r2)

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | R1 structure; DOCX order and cuts | MET | Headings 1 Thesis Statement to 7 Fabrication and Bill of Materials, Appendix A, Appendix B, References. Quinn's 16:51 cuts held: P3.2, P3.4, P4.4 to P4.6, P5.3, P5.5 of his numbering not restored. 58 paragraphs, section 5 renumbered P5.1 to P5.20 (`renumber_map_r2.json`); orphans 0, unknown ids 0 |
| 2 | Old names 0; test plan renamed | MET | Grep at close, outline and `review_docx_text.md`: PSRU, propeller, Christmas, xmas, jackscrew, stabilizer ring, params.yaml 0 each; "stand" as a word 0 in the DOCX text. Term list carries leadscrew, sled base, drill mounting ring, stabilizer collar, PVC pipe |
| 3 | Compound planetary, 16 to 1, tooth counts give 16 | MET | P5.6 ratio sentence; P5.7, P5.8 tooth counts; (1 + 100/60)(1 + 100/20) = 16, mesh 60 + 2(20) = 100, 20 + 2(40) = 100 (disposition (f)) |
| 4 | Thesis content and order unchanged; Quinn's text edits listed; fact errors flagged | MET | Thesis text identical to the pre-r2 outline (diff at close). Quinn's rewritten sections 2 to 4 (his 3 to 5): edits listed before and after in disposition (b), Editor log and Writer log phases A and B. Flags F1, F2, F3, F5, F6 carried, none rewritten |
| 5a | APA citations to References; tests name the same reference; watch results | MET | 4 References, 5 citations in 5 paragraphs, 1 per sentence. PB.7 citation moved to the 2.1 A step it supports (F-56). Watch 0 flags in r2 phase 1, Editor, Writer A and B, outline and DOCX text. No root-cause entry |
| 5 | R5: zero internal citations | MET | P-INTCITE 0 on outline and DOCX text; tally controls 7 of 7 PASS |
| 6 | Covers and codes match; broken tests amended or retired; tally PASS | MET | 171 tests: LM-03 retired (Quinn cut his P4.5, 16:51); FR-01 to FR-03, LM-01, LM-02, DL-01, DL-03, F-12 to F-14, F-17, F-19, F-24 to F-27, FAB-02 and cold-read keys 4 and 7 amended with reasons; DL-02 accepts the collar support statement by Orchestrator ruling. Tally rerun at close: Suite checks PASS (0 problems) |
| 7 | Validator exit 0, controls PASS, planted internal citation fires | MET | Rerun at close: exit 0, RESULT PASS, 16 controls PASS (control set adds "r2 sled names" and the leadscrew control) |
| 8 | Logs; recount; plain order; openers | MET (one kept row) | Editor log 10 sentence rows; Writer log 7 edits (phase A) and 13 marks (phase B, 11 fixed, 2 answered); recount 0 in every category. `check_plain_order.py` rerun at close: FLAG 0. Openers `--identical` rerun at close: 68 of 68, NOTSAME 0, PUNCT 1 (Prusa URL, standing ruling) |
| 9 | Cold reader marks fixed or answered; at least 7 of 8 | MET | Questions copied word for word from the WD-C1 key (r1 process fix applied; key question 8 asked and answered 101.5 mm). 13 marks: 11 fixed, 2 answered (mark 1 thesis, F6; mark 11 SR-05 ruling). Score 7.5 of 8; question 1 half because Section 1 states no purpose |
| 10 | DOCX and PDF rebuilt in Quinn's layout; validator and tally PASS after build | MET | `report_outline_review.docx` (headings 10, id paragraphs 56, captions 6, references 4; no comment parts) and 4-page PDF from the 16:51 layout. Hashes at close match the build record: outline cb2a005a1582f087, test plan 9e0b11a29273c611, DOCX 063b2afec4f56301, PDF ea4df915b54e44bb |
| 11 | Gameplan rows | MET | Progress Log row "14.9 r2 close" and Current step written at this close; Detail 15 to 20 item 18 (R6) unchanged from r1 |

### Orchestrator rulings in r2

1. "Leadscrew" replaces "jackscrew" in the outline, test plan, term list and validator; the P1.1 exception is gone.
2. DL-02 accepts Quinn's stabilizer collar support statement as his design statement; F3 stays open for him.
3. "1 m" carried into the P3.3 leadscrew sentence (closes F4, the thesis length with no body figure).
4. F6 (thesis states no purpose) logged; thesis left alone (R4).

### Process note: stale master

r1 ran on the 00:48 save because Quinn's 16:51 save sat unsynced on another computer. System cause: the open named the master by repo path with no save time on record, so nothing showed it was out of date. Fix: a Manager open that takes a Quinn DOCX records its `docProps/core.xml` modified time and last-modified-by in the Inputs list. One-off cost: one rerun wave; r1 outputs reused for sections 6 onward and the appendices.

### Citation explosion watch (r2)

0 flags in every r2 prose stage. No root-cause entry.

### Routed items (r2)

None new. r1 routes stand (Step 15 no internal citations; Step 18 two-pass Fact-Checker; Step 19 cold-reader key verbatim, applied here first).

### Items for Quinn (r2)

1. F1, thesis: "a compound planetary gearbox attached to the inner drill barrel." The gearbox sits in the back cap on the outer barrel; the output spider joins the inner barrel.
2. F2, thesis: "built from 30-6060 aluminum extrusion and 3D-printed parts." The jig also uses aluminum plate (drill mounting ring), 20 mm marine-grade plywood (sled base), aluminum barrel tube and PVC pipe.
3. F3, P4.3: "the stabilizer collar carries some" of the drill weight. The drill hangs by its flange bevel ring on the pinion shafts; the V-wheels on the stabilizer collar steady the barrel radially. The text keeps his statement.
4. F5, P2.1: "three 1.5 m columns", "three 1 m top bars". The design lengths are 1540 mm and 980 mm; the tests accept the rounding.
5. F6, thesis: no purpose for the jig is stated. The jig cuts cores to measure per-sample specific energy (Appendix B).
