# Step 14.9 Manager open: outline revamp from Quinn's DOCX

Date: 2026-12-20. Step owner: The Manager. Gameplan entry: Detail 14.9.

## Inputs

- Master: `report_outline_review.docx` (repo root), Quinn's edit of 2026-12-20. Backup, byte-identical: `research/quinn/cr_scratch/step14.9/report_outline_review_quinn_2026-12-20.docx`.
- Current outline `report_outline.md` (Step 14, 12 sections, 62 topic sentences, commit 9a2a1ba). Appendices A and B exist only in the DOCX; their outline with source notes is `research/quinn/cr_scratch/step14_appendix_ab_outline.md`.
- Test plan `report_test_plan.md` (149 tests), tally `scripts/tally_report_tests.py`, validator `research/quinn/cr_scratch/step14/validate_outline.py`.

## What Quinn changed in the DOCX

1. Thesis: Section 1 "Summary" (P1.1 to P1.8) replaced by "1. Thesis Statement", one paragraph in Quinn's words, then Figure 1.
2. Cut: Section 10 Analysis (P10.1 to P10.5, Table 1, Figure 2) and Section 12 Resolution (P12.1, P12.2).
3. Moved: the stand section (old 2) now sits after Drill Barrels.
4. Section 11 Fabrication and Bill of Materials merged under heading 10 (P10.1, P11.2, P11.3).
5. Appendix A Electronics (PA.1 to PA.9, Figure A1, Table A1) and Appendix B Energy Measurement (PB.1 to PB.10, Table B1, Figure B1) before References.

## Comments (word/comments.xml, with anchors)

| # | Author | Anchor | Text (condensed) |
|---|---|---|---|
| 0 | Quinn | heading "7. Propeller Speed Reduction Unit" | One section for top end, drill barrels and gearbox. Do not say it was a propeller speed reduction unit; describe the mechanical system. |
| 1 | Guest | P7.1 | Add "with a gear reduction ratio of 16 (in) to 1 (out)". |
| 2 | Guest | P7.1 | Ratio = (1 + Z_ring1/Z_sun1)(1 + Z_ring2/Z_sun2). |
| 3 | Quinn | heading "8. Iris Drive" | Also part of the new monolithic drill section. |
| 4 | Quinn | heading "2. Christmas Tree Stand, Collets and Wing Nut" | "Christmas tree stand" is internal language. The part is a core holder; one component of it is a collet holder (the former stand). No hedging with the Fact-Checker. |

## Rulings for this step

R1. Section order and numbers: 1 Thesis Statement; 2 Frame; 3 Linear Motion System; 4 Sled; 5 Drill (top end, compound planetary gearbox, iris drive, drill barrels, in the DOCX order, as one section); 6 Core Holder (collet holder, collets, wing nut, saddle halves); 7 Fabrication and Bill of Materials; Appendix A Electronics; Appendix B Energy Measurement; References. Paragraph ids follow the new numbers (P5.1 ...; PA.1 and PB.1 stay).
R2. The name PSRU and "propeller speed reduction unit" leave the report, the outline, the DOCX and the test plan's report-facing text. The mechanism is a compound planetary gearbox: two helical planetary stages in the back cap. Input stage: 60-tooth sun, five 20-tooth planets, 100-tooth ring. Output stage: 20-tooth sun, three 40-tooth planets, 100-tooth ring. Ratio (1 + 100/60)(1 + 100/20) = (8/3)(6) = 16. The gearbox paragraph states "a gear reduction ratio of 16 (in) to 1 (out)" in plain words. Tooth counts checked against params.yaml lines 910 to 916 at open: 60, 20, 100; 20, 40, 100. The Engineer re-runs the arithmetic.
R3. "Christmas tree stand", "xmas tree" and "stand" as the part name leave the report. The assembly is the core holder; its component that seats the collet (the former stand, BOM `stand_receiver`) is the collet holder. The part the wing nut drives down the collet cone (BOM `holder`) needs a name distinct from both; the Engineer sets it from the QMOD part name and records it in the WD-A4 term list. No hedge, caveat or "formerly" note anywhere.
R4. Quinn's thesis is his text. The team fixes grammar and clarity only, and keeps his content and order. Known defects: "hold an actuate" (typo for "hold and actuate"); "is comprised of" (use "comprises" or "consists of"); "A collet holder and family of collets was developed" (subject-verb agreement); "which represents the drill flange" (P-COPULA fires; the bevel ring is part of the drill flange); "Three NEMA 23 pinions" (the motors turn the pinions). Fact errors in the thesis are flagged in the disposition table and the change log, never rewritten silently. The test plan's thesis statement becomes Quinn's thesis; TH tests check against his claims. The thesis says "leadscrews"; the WD-A4 term list allows "leadscrew" once, at first use in the thesis, and the body keeps "jackscrew".
R5. Quinn ruling 2026-12-20, no internal citations. Our own design claims carry no source. Strip every internal citation (params.yaml, release/*.md, gameplan lines, QMOD, step files, file:line) from `report_outline.md`, the DOCX and every later report text, and the `facts:` entries that point at internal files; keep the numbers. Remove the internal-file sources from the FACT rows of `report_test_plan.md`. These claims are not tagged DECLARED or anything else as a workaround: a test on our own design claim checks the text against the design (consistency) and names no source. Claims that cite an appendix or an external document (data sheets, manuals, papers, the vendor listing) keep their external source. The validator and tally checks that require a file:line source for numbers stop requiring one for our own claims; the adapted copies go in `research/quinn/cr_scratch/step14.9/`. The Editor and Writer add no citations back.
R5a. Quinn ruling 2026-12-20, references. The report carries a References section in APA 7. Every external fact claim cites an entry there. Each external fact claim keeps a test that names its source, the same reference the report cites; the test plan is our check list only, and reviewers never get it. APA citation density: when a sentence's clauses all rest on one source, the sentence cites it once.
R5b. Citation explosion watch (Quinn 2026-12-20). The Engineer adds a dedicated test-plan section in 14.9.1 with a script that counts citations per sentence and per paragraph and flags any sentence citing the same source more than once and any paragraph whose citations repeat one source on consecutive sentences. Each step that writes prose runs it and records the result in its step record. When it fires, the Manager records a root-cause entry (which persona, which brief line, which check drove it) for a possible CR-Agents process update. It is a watch: no brief carries an instruction beyond the APA density rule.
R6. Fact-Checker scope at Step 18 (gameplan Detail 15 to 20, item 18): two passes. A triage pass splits the report text into (a) our own design claims, which leave her copy entirely, and (b) claims that cite an appendix or an external document. The full check runs on (b) only, from the report text and its References section; she never gets the test plan. The report is a concise technical interim report on the test jig, so (b) is short.
R7. Standing rulings: the QMOD is the design authority; BOM counts come from release/bom.md. Cores are not our business; the core appears only in the per-sample specific-energy measurement, and samples come with lab UCS. No hedging and no lists of what is out of scope. Clipped engineer register. No screen grabs; figures are FreeCAD schematics. Drill ring aluminum; stabilizer ring 20 mm marine-grade plywood; lift motors 100:1 geared NEMA 17s. No Fact-Checker in this step (Quinn's call).
R8. Cut sections stay cut. The Writer does not restore a summary, analysis or resolution section. A test whose requirement the new text meets is re-pointed; a test whose section Quinn cut and whose requirement nothing now meets is retired with the reason "Quinn cut section N, 2026-12-20". No test is weakened to make text pass.
R9. House heading style (FB-07) is title case at level 2. The Editor does not flag title-case headings.

## Wave order and its reason

Variant order: Engineer, Editor, Writer. The input is a composed, mixed-maturity document: one paragraph in Quinn's words beside 50-odd team topic sentences, several of them redundant after the merge (P6.1, P7.1, P8.1, P8.4 and P9.1 each open a drive story). The Editor subtracts first (tells, trick sentences, negative parallelism, procedural words, redundancy) so the Writer composes on clean copy. A.3.3 safeguard: the light AI-tell recount runs after the Writer, then `check_plain_order.py` and `check_outline_openers.py` with every FLAG fixed (COLON, SEMI, PUNCT, PERSON always), then a cold reader (fresh agent) whose marks the Writer fixes.

## Sub-steps and spawn order

| Sub-step | Persona | Prompt | Outputs |
|---|---|---|---|
| 14.9.1 | The Engineer, phase 1 | `step14.9_prompt_engineer.md` | `report_outline.md`, `report_test_plan.md`, `report_outline_validation.md`, `step14.9/validate_outline.py`, `step14.9/validate_outline_out.txt`, `step14.9/tally_report_tests.py` (if adapted), `step14.9/step14.9_engineer_comment_disposition.md` |
| 14.9.2 | The Editor | `step14.9_prompt_editor.md` | `report_outline.md` in place; `step14.9/step14.9_editor_change_log.md` |
| 14.9.3a | The Writer, phase A | `step14.9_prompt_writer.md` | `report_outline.md` in place; `step14.9/step14.9_writer_log.md`, `step14.9_writer_ai_tell_recount.md`, `step14.9_check_plain_order_report_outline.md`, `step14.9_check_outline_openers.md`, `step14.9/cold_read_input.txt` |
| 14.9.3b | Cold reader (fresh agent) | `step14.9_prompt_cold_reader.md` | `step14.9/step14.9_cold_reader_marks.md` |
| 14.9.3c | The Writer, phase B (resume by SendMessage, or respawn with the same prompt and "phase B") | `step14.9_prompt_writer.md` | marks fixed in `report_outline.md`; checks rerun; log appended |
| 14.9.4 | The Engineer, phase 2 | `step14.9_prompt_engineer.md` | `report_outline_review.docx`, `report_outline_review.pdf`, `step14.9/step14.9_engineer_build_record.md` |
| 14.9.5 | The Manager | close prompt written by the orchestrator | `step14.9/step14.9_manager_close.md`, accumulator entries |

All sub-steps run in sequence. Each spawn is foreground-safe except 14.9.4 (soffice build), which runs in the background.

## Done criteria

1. `report_outline.md` follows R1: seven numbered sections, Appendices A and B, References; every paragraph carries an id and a covers list; the DOCX order and Quinn's cuts hold.
2. Zero case-insensitive hits for `PSRU`, `propeller speed`, `Christmas`, `xmas` and the part name "stand" in the reader text of `report_outline.md`, the DOCX and the PDF. The test plan's report-facing text (thesis, answer key, term list, P-ABBR allowed list, test criteria) carries the new names.
3. The drill section states the gearbox as a compound planetary gearbox with a 16 to 1 reduction, and the stage tooth counts give 16 by the formula of comment 2.
4. Quinn's thesis: content and order unchanged; each grammar or clarity edit listed with its before and after; any fact error flagged.
5a. External fact claims carry APA in-text citations to a References section; each has a test naming the same reference. The Citation explosion watch section and script exist; its results from 14.9.1 and 14.9.4 are in the step records, and any firing has a Manager root-cause entry at close.
5. R5 holds: zero internal citations and zero internal-file `facts:` entries in the outline and DOCX; zero internal-file sources in the FACT rows; no DECLARED or substitute tag on own-design rows; external-source rows keep their source.
6. Test plan: covers and section codes match the new ids; every test broken by the change amended or retired with its reason; appendix paragraphs covered by tests; tally PASS.
7. Adapted validator (`step14.9/validate_outline.py`) exits 0 with every control PASS, including a control that a planted internal citation fires.
8. Editor change log; Writer log; AI-tell recount with every reintroduced tell fixed; `check_plain_order.py` report with every FLAG fixed or kept with the Editor's written agreement and a one-line reason (COLON, SEMI, PUNCT, PERSON: zero); `check_outline_openers.py` PUNCT 0, and NOTSAME 0 between the DOCX text and the outline.
9. Cold reader marks each fixed or answered in the Writer log; the cold reader's 8 WD-C1 answers score at least 7 of 8 against the answer key.
10. `report_outline_review.docx` and `.pdf` rebuilt from the final outline in Quinn's layout, with a short comment disposition table at the end; validator and tally PASS after the build.
11. Gameplan: Steps row 14.9, Detail 14.9, Context Recipes rows, Progress Log rows; Detail 15 to 20 item 18 carries R6.

## Routing

- To Step 18 (gameplan Detail 15 to 20, item 18): R6 two-pass Fact-Checker. The 16 to 1 ratio and the tooth counts are our own design claims and go to pass (a); the appendix claims that cite a data sheet or manual go to pass (b).
- To Step 15 (Detail 15 to 20, item 15): reporting copy carries no internal citations (R5).
- Nothing for Quinn to decide.
