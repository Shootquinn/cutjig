# Step 20 Manager Close: Steps 16 to 20 cycle

Date 2026-12-21. Brief `step20/step20_prompt_manager_close.md` (Orchestrator addendum header). HEAD 57afc7c. Final files: `CoreCutterTestJig_Report.docx` sha256 bbaf8d4c..., `CoreCutterTestJig_Report.pdf` sha256 3f72a05d... (equal to the 19.8d r3 record; unchanged by the runs below). Reports in `research/quinn/cr_scratch/step20/`.

## Verdict: NOT READY

One blocking defect (D1). The report text, locked text, numbers and STE checks are clean. The final DOCX and PDF have not passed the DOCX/PDF test rows: the 19.5 run read the 19.4 build, and the two 19.8 rebuilds (r2, r3) ran openers and greps only. My rerun on the r3 build gives an A-mode FAIL on WD-A3. Both hits are test defects caused by the 19.8 Figure A1 ruling, and the report needs no change.

| # | Defect | Owner | Fix |
|---|---|---|---|
| D1 | `step19/run_docx_pdf_rows.py` on the r3 build (`step20_manager_run_docx_pdf.md`): exit 1, controls 64 PASS, 52 rows: 50 PASS, WD-A3 FAIL ("figure captions 3, pictures 4"), WD-A2 CANDIDATES ("Figure A1: embedded image differs from wiring_schematic.png"). Cause: the 19.8a and 19.8c rulings put Figure A1 as two images (a), (b) under one locked caption, built from `step19/figures/figureA1a_report_r2.png` and `figureA1b_report_r2.png`. The script counts one picture per caption, and its `FIG_FILES` still points Figure A1 at `output/electrical/wiring_schematic.png` and `build_wiring_schematic.py`. | The Software Engineer | Amend `run_docx_pdf_rows.py`: WD-A3 counts consecutive pictures directly above one caption as one figure; WD-A2 `FIG_FILES` Figure A1 to the two r2 PNGs and `figures/build_figureA1_report_r2.py`, with each picture compared to its file. Add a known-bad control (two pictures under one caption where one file differs; a caption with no picture still fires) and show it red before the change. Rerun on the r3 DOCX and PDF; record in `step19/step19_software_engineer_final_run_r3.md`; every A-mode row PASS. No report or build change. Then re-close (Manager, checks D1 only). |
| D2 | Clerical: gameplan Detail 15 to 20 line 20 quotes locked L50 as "Original Prusa XL". L50 reads "*Original Prusa XL+ single-tool*" (`report_draft_final.md` line 409; `report_outline.md` line 269). The gate list quotes L50 correctly. | Orchestrator | One-word gameplan fix: "Original Prusa XL+ single-tool". Not blocking. |

Common cause of D1 (system, not a one-off): a ruling after 19.5 changed what a test detector reads (figure count and figure files), and the rebuild briefs (19.8c r2, 19.8d r3) listed openers, greps and hashes but not the DOCX/PDF row script. A.4 step 6 already says that when an approved edit changes text a test checks word for word, the test's copy changes in the same change. That rule covers text only, so the figure change fell outside it. Process fix: (1) a rebuild brief after the final run reruns `run_docx_pdf_rows.py` on the new build; (2) a ruling that changes a figure's structure or source file routes the detector update to the Software Engineer in the same brief.

## 1. Done criteria (open section 6, TDD stage line 20)

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | Writer, Editor, final drafts, DOCX, PDF exist; compare_locked 51 of 51 and lockspans PASS 51 on each prose file | MET | `step20_manager_locked_compare_{report_draft_writer,report_draft_editor,final}.txt` (51/51, differ 0, exit 0); `step20_manager_lockspans_{report_draft_writer,report_draft_editor,final,outline}.md` (PASS, 51 spans) |
| 2 | Writing-wave close on `report_draft_editor.md`: plain order, openers, check_ste, lockspans; FLAG rows fixed; COLON, SEMI, PUNCT, PERSON 0 outside locked text | MET | `step17/step17_engineer_final_checks.md`: FLAG 0 outside locked text on both checkers; openers Prusa PUNCT only (PQ-12 amendment); lockspans 51 |
| 3 | Cold reader 17.6; every mark on non-locked text fixed | MET | `step17/step17_cold_reader_marks.md` (32 marks); `step17/step17_editor_cold_fix_log.md` (20 fixed, 12 locked, none a false fact) |
| 4 | Every squawk row in `step16/` to `step18/` ruled; concurred words in `ste_project.json` | MET | Step 16: no squawk file (none raised, 16.1). `step17/step17_ste_squawks.md` 3 CONCUR (17.4). `step18/step18_ste_squawks.md` rows 1, 2: ruling column blank; CONCUR recorded in `step19/step19_manager_findings.md` section 3 (clerical: the ruling sits in the findings file). Step 19 rows 1 to 3 ruled in `step19/step19_ste_squawks.md`. `ste_project.json` 238 entries |
| 5 | Step 16 and 17 TDD runs with zero, known-bad and paraphrase controls; 16.3 list consumed | MET | `step16/step16_engineer_run_report_draft_writer.md` (controls 80 PASS); `step17/step17_engineer_run_report_draft_editor.md` (controls 82 PASS); `step17/step17_editor_change_log.md` |
| 6 | Wave 2 outputs exist; every finding has an owner and disposition | MET | `step18/step18_designer.md`, `step18_factcheck_triage.md`, `step18_factcheck.md`, `step18_systems.md`; 27 rows in `step19/step19_manager_findings.md` (the open named `step19_revision_dispositions.md`; the 19.1 file name differs, content matches) |
| 7 | Final test plan run: A-mode green, X disposed, M with evidence; tally PASS | NOT MET (D1) | Markdown rows green (section 2). DOCX/PDF rows on the final build: WD-A3 FAIL, test defect. `step19/step19_software_engineer_final_run.md` read the 19.4 build |
| 8 | WD-C1 at least 6 of 7 with both controls | MET | `step19/step19_cold_read_wd_c1.md`: 7 of 7; zero 0 of 7; known-bad 4.5 of 7 (Q2, Q3 0). The 19.8 text changes (line 73 sockets, line 378 cut) touch no key answer |
| 9 | CS-01 echo audit | MET | `step19/step19_designer_echo_audit.md`: 28 values, 66 locations, 0 mismatches; D19-4 missing echo fixed at 19.8b (Table 1 732.4 mm). Runner CS-01 PASS on the final draft. Figure B1 Kerf label (D19-1) present (viewed `step19/figures/figureB1_iris_section.png`) |
| 10 | No cut restatement; numbers FAIL 0 each stage; no internal citation; external claims cite References | MET | Grep of non-locked text for the 17 cut ids' terms: support-sentence hits 0. Table 1 rows Planet washer, Gearbox washer (PTFE) are BOM counts under Quinn's locked Table 1 caption (19.8b ruling: a BOM row may name a part the body does not). Numbers: `step20_manager_copy_numbers.txt` 352 tokens FAIL 0; earlier stages in `step16/step16_writer_copy_numbers.txt`, `step17/step17_engineer_copy_numbers_run3.txt`. CS-10, P-INTCITE PASS; citation watch 8 citations, 0 flags |
| 11 | No HOLD, CARRY, CONTAIN, SUPPORT for a spatial relation outside locked text | MET | `step20_manager_relation_verbs.txt`: 7 hits; "support box" part name (lines 79, 87, 171, 175) and "Each collet holds cores" (line 137, clamp) |
| 12 | No `cr_scratch/` at the repo root | MET | `ls cr_scratch`: absent |
| TDD 20 | Test plan record, tally, every output named in Steps 13 to 19 exists | MET | `report_test_plan.md` 134 tests; tally PASS; existence check on the named outputs: all present except the conditional `step16_ste_squawks.md` and `step17_writer_keep_review.md` (not triggered) and the renamed 19.1 file (row 6) |

## 2. Reruns on the final files

| Check | Command (repo root) | Exit | Counts | Report |
|---|---|---|---|---|
| lockspans, final | `scripts/lockspans.py report_draft_final.md --step 20 --report ...` | 0 | PASS 51 | `step20_manager_lockspans_final.md` |
| lockspans, outline | same on `report_outline.md` | 0 | PASS 51 | `step20_manager_lockspans_outline.md` |
| locked compare | `step16/compare_locked.py report_outline.md report_draft_final.md` (stdout to file; no `--out` option) | 0 | 51/51, differ 0 | `step20_manager_locked_compare_final.txt` |
| numbers | `step15/check_copy_numbers.py report_draft_final.md report_outline.md step19/step19_approved_numbers.md --out ...` | 0 | 352 tokens, FAIL 0 | `step20_manager_copy_numbers.txt` |
| numbers control | same with `step17/step17_approved_numbers.md` | 1 | FAIL 4 (230.5, 1.3, 6000, 26: the 19.1b addendum tokens) | `step20_manager_copy_numbers_control.txt` |
| check_ste | `scripts/check_ste.py report_draft_final.md --step 20 --project ste_project.json --report ...` | 0 | FLAG 0; locked 27; project words 238 | `step20_manager_check_ste_final.md` |
| check_ste, Figure A1 labels | same on `step19/figures/figure_labels_r2.md` | 0 | FLAG 0 | `step20_manager_check_ste_figure_labels_r2.md` |
| check_plain_order | `scripts/check_plain_order.py report_draft_final.md --step 20 --report ...` | 0 | FLAG 0; locked 6 | `step20_manager_check_plain_order_final.md` |
| runner controls | `step16/run_report_tests.py --controls --plan report_test_plan.md` | 0 | 84 PASS, 0 FAIL, 1 NOT RUN | `step20_manager_runner_controls.txt` |
| runner | `step16/run_report_tests.py report_draft_final.md --plan report_test_plan.md --report ...` | 0 | 49 rows: 34 PASS, 0 FAIL, 2 CANDIDATES (SR-05 4, SR-06 1), 13 NOT RUN (DOCX/PDF) | `step20_manager_run_report_draft_final.md` |
| DOCX/PDF rows | `step19/run_docx_pdf_rows.py --report ...` | 1 | controls 64 PASS; 52 rows: 50 PASS, WD-A3 FAIL, WD-A2 CANDIDATES; files unchanged | `step20_manager_run_docx_pdf.md`, `_stdout.txt` |
| tally | `step15/tally_report_tests.py report_test_plan.md` (stdout to file) | 0 | 134 tests, suite checks PASS | `step20_manager_tally.txt` |
| tally controls | same, `--controls` | 0 | 7 controls PASS | `step20_manager_tally_controls.txt` |
| citation watch | `step14.9/citation_watch.py report_draft_final.md` (stdout to file) | 0 | controls 4 PASS; 8 citations, 0 flags | `step20_manager_citation_watch.txt` |

SR-05 has 4 hits against 3 at 19.3a: the Table B1 header row (line 386, "Core holder reaction torque", set by the 19.8b D19-5 ruling to match Quinn's caption). Same measurand as KEEP rows 18 to 20 and the 19.3a Table B1 KEEP ruling. Disposed, no action.

## 3. Orchestrator direct edits and rulings

| Item | Correct | Reason |
|---|---|---|
| Step 17 number addendum (`step17_number_sources_addendum.md`, `step17_approved_numbers.md`) | Yes | Items 1, 2 match `release/instrumentation_plan.md` line 113 (0.2 to 8 kg, 2.0 N to 78.5 N, 97 %, 81 N) and lines 133, 138 (R 67.5785, 70.7535 mm). Combined list = Step 15 list plus addendum; control FAIL 6 to 0 recorded |
| 19.1b concurrence: V-wheel, stepstick adapter | Yes | Part names (Rule 1.5), both used in Tables 1 and A1; no approved word names either. Ruled by the Orchestrator under the 19.1 index step 2 authorization |
| Reversal of 19.1 ruling 3 | Yes | Quinn's 2026-12-16 rule bars release changes to match the QMOD without his request; a regenerate would restore 736.91 from `params.yaml`. Drift moved to the gate list (items 4, 5) |
| Discards of locked-text rows, 16.1, 17.7, 19.7b | Yes | Each row is a style or second-read note on Quinn's text with no false fact (A.3.2). The locked rows that do touch a fact (L2/L14 gearbox, L37 load cell) are already gate items 1 and 6 |
| 16.3 header (designations TEST DEFECT; USB, I2C, UCS expansions; call-outs; CS-10; Leadshine rows; CA-01) | Yes | Designations are not abbreviations; expansions correct; Quinn's no-Table-1 call-out note kept; external claims went to the Step 18 Fact-Checker, which checked them |
| 17.1 header (Table A1 and Figure A1 call-outs in PA.1) | Yes | PA.1 covers EA-06, the Figure A1 id |
| 17.3 header (PA.7 3 A total) | Yes | `release/electrical.md` line 14: about 1 A each, three inside the 5 A RAMPS input |
| 17.7 header rulings 1 to 6 | Yes | Plan lines 107, 113, 133, 138 read as cited; L44 kerf sentence locked |
| 17.8 header (approved list, both runs) | Yes | Control recorded |
| 19.1 header rulings 1, 2, 4, 5, 6 | Yes | Locked items to the list; one QMOD read for SE-1, SE-6; Table 1 not called out; squawks ruled. Ruling 3 reversed (above) |
| 19.1b header (release task struck) | Yes | Same rule as the reversal |
| 19.4 header (elbow read; addendum item 15 citation; PQ-08 in parallel) | Yes | Elbow read measured 24 holes at 6.600 mm, sentence verified with no change. Item 15 cites a gameplan line number that drifts as the gameplan grows (1385, 1387, 1390); trace only, non-blocking per 19.6b ruling |
| 19.8b header and the line 73 direct edit | Yes | The Editor's "sockets ... have the lower pipe ends" hid the location (CLAUDE.md example 9). Line 73 now states the location: lower ends in three sockets on the sled base, top ends in three sockets under the drill mounting ring, two pipes per socket, four M5 screws per socket. QMOD read `step19_engineer_figures_r2.md` lines 42 to 47; M5 from `release/bom.md` 129 to 131 (D6.4 insert bores, the QMOD socket bodies carry the release names). Checks `step19_orchestrator_*_cs06.*`: locked 51/51, check_ste and plain order 0, numbers FAIL 0. Fact-Checker addendum 9 VERIFIED |
| 19.8b ruling: keep Table 1 "Iris drive shaft" row | Yes | A body sentence naming the rod would restate cut P5.15 ("a steel rod down inside the drill flange to the gearbox input sun"). WD-C1 PASS stands without it |
| 19.8c rulings (A1 split under one caption; lossless export) | Yes, with D1 | The figure ruling is sound (Quinn's one locked caption kept, text legible). It changed the detector input without routing the detector update: D1 |
| Squawk row 3 "b" concurrence (`ste_project.json` 238) | Yes | Sub-figure identifier (Rule 1.5). The Orchestrator's post-ruling check (`step19_orchestrator_check_ste_labels_r2.md`) ran on `figure_labels.md`, which has no "(b)". Rerun on `figure_labels_r2.md`: FLAG 0. Closed by the rerun; no action |
| 19.8d Figure 1 width ruling | Yes | Ruling asked for the largest width on page 1. The 5.35 in estimate failed in LibreOffice; the Engineer stepped 0.01 in and built at 5.22 in (5.23 in moves it to page 2). Final: 11 pages, Figure 1 and caption on page 1, Word COM confirms |
| Resumed-agent re-checks (Fact-Checker line 34, addendum 8; line 73, addendum 9) | Yes | Each re-check reads the MEASURED QMOD record (elbow read; socket read) and the BOM lines, not the agent's earlier finding. `step19_factcheck_changed.md` SIGNED, 27 of 27 sentences, 93 of 93 table rows, 2 of 2 at 19.8 |
| Gameplan routing R1 to R10 | Yes | Each text present: Detail line 15 (R8), 16 (R1), 17 (R2), 18 (R4), 19 (R7), 20 (R10); TDD lines 16, 17 (R3), 19 (R9); Echo Site Registry first line (R5); Context Recipes row 18 Designer (R6) |
| RT1 to RT3 | Yes | Detail line 18 (RT1); Context Recipes row 18 Fact-Checker (RT2), Systems Engineer (RT3) |
| G1 to G9 as amended | Yes | G1, G4, G6 (amended to the release-drift text), G7 in Detail line 20; G2 (release fixes removed) and G3 in line 19; G5 not written (19.1b RESULT B); G8 Context Recipes row 19; G9 Current step line (now superseded by Step 20). Defect D2 is in the G-series text of line 20 (Prusa quote) |

## 4. Gate list

`step20/step20_gate_list.md`, six items: (1) thesis gearbox location F1; (2) gearbox ratio 16 to 1 against 6; (3) Prusa References title; (4) inner barrel saw length 736.91 against 732.41 mm; (5) release text drift, sled base 6061 note and power-off descent, merged as one decision; (6) load-cell reaction path, no rotary mount in the QMOD. My checks add no further item.

## 5. G7 common cause (recorded per Detail line 20)

At 19.1, 3 of 27 Step 18 review rows (D-F3, SE-6, SE-8 corner text) proposed detail that Quinn had cut or that the QMOD had replaced. The Step 18 review prompts invited fix text without the cut-sentence exclusion list or the QMOD FRAME note. Rule: a review prompt that asks for fix text names `step15/step15_cut_ids_exclusion.md` and the QMOD note as limits on that text.

## 6. Accumulator

Entries appended for The Manager, The Writer, The Editor, The Engineer, The Software Engineer, The Designer, The Fact-Checker, The Systems Engineer and the cold reader section (`research/quinn/accumulator.md`).

## 7. Routing

| Item | To | Gameplan carries it |
|---|---|---|
| Gate items 1 to 6 | Quinn, Step 20 gate | Yes, Detail 15 to 20 line 20 (items 1 to 6; item 3 quote wrong, D2) |
| D1 detector fix and DOCX/PDF rerun on r3 | The Software Engineer, then Manager re-close | No. Orchestrator adds to Detail line 20: "D1 (Step 20 close): Software Engineer amends `step19/run_docx_pdf_rows.py` (WD-A3 pictures under one caption; WD-A2 Figure A1 files to `figures/figureA1a_report_r2.png`, `figureA1b_report_r2.png`, `build_figureA1_report_r2.py`), control red first, reruns on the r3 build, record `step19/step19_software_engineer_final_run_r3.md`; Manager re-close on D1 only." |
| Rebuild-brief rule (D1 common cause) | Orchestrator, future rebuild briefs | No. Add to Detail line 19: "A rebuild after the final run reruns `run_docx_pdf_rows.py`; a ruling that changes a figure's structure or file routes the detector update in the same brief." |
| D2 | Orchestrator | n/a (the fix is the gameplan edit) |

The Manager, 2026-12-21.

## Re-close (D1, D2), 2026-12-21

Brief `step20/step20_prompt_manager_reclose.md` (Orchestrator addendum: WD-A2 reader part). HEAD a62cf53. Script `step19/run_docx_pdf_rows.py` sha256 b54f996a...11bdb (equal to the D1 record "after"). DOCX bbaf8d4c..., PDF 3f72a05d... before and after both runs (r3, equal to the Step 20 close).

### Verdict: READY

D1 and D2 closed. No defect.

| Check | Command (repo root) | Exit | Result | Report |
|---|---|---|---|---|
| Control before the change | `python -X utf8 <scratchpad>/before_shim.py step19/run_docx_pdf_rows.py <97eef5e copy> step20/step20_manager_docx_pdf_rows_reclose.before.md`: current script and fixtures, `wd_a3`, `wd_a2` and `FIG_FILES` from 97eef5e (Step 19.5) | 1 | controls 65 PASS, 4 FAIL: WD-A3 `fig2_zero` ("figure captions 2, pictures 3"); WD-A2 `fig2_zero`, `fig2_badfile`, `fig2_stray` (each "embedded image differs from wiring_schematic.png"). Rows: WD-A3 1 hit, A-mode FAIL WD-A3 | `step20_manager_docx_pdf_rows_reclose.before.md`, `.before_stdout.txt` |
| Control and rows after the change | `python -X utf8 research/quinn/cr_scratch/step19/run_docx_pdf_rows.py --report research/quinn/cr_scratch/step20/step20_manager_docx_pdf_rows_reclose.md` | 0 | controls 69 PASS, 0 FAIL; 52 rows 52 PASS (A 50, X 2); A-mode FAIL none; files unchanged True | `step20_manager_docx_pdf_rows_reclose.md`, `_stdout.txt` |
| D2 | gameplan line 646 (Detail 15 to 20 line 20) | n/a | "locked L50: \"Original Prusa XL+ single-tool\"" present; rebuild-brief rule at the end of line 645 (Detail line 19); D1 text at the end of line 646 | `research/quinn/gameplan.md` |

The red-before counts equal the D1 record (65 PASS, 4 FAIL); the green-after counts equal it (69 PASS, 52 of 52). The four new controls fire red on the Step 19.5 detectors and pass on the amended ones. The WD-A3 known-bad `fig2_uncaptioned` passed before on the count mismatch and passes after on "picture with no caption".

WD-A2 figure table (after): Figure 1 `figure1_jig.png` 5ca5cb7b2667, Figure A1 (a) `figureA1a_report_r2.png` 2f13637ee198, Figure A1 (b) `figureA1b_report_r2.png` a45e12a4f5a4, Figure B1 `figureB1_iris_section.png` fce1542a53f0, each embedded equal, macro or script present.

### WD-A2 reader part (addendum ruling): covered

The embedded A1 images are the r2 PNGs (hashes above equal `step19_engineer_build_record_r2.md` Figures table and `figures/figureA1_log_r2.txt`, 99,646 and 143,998 bytes, sentinel FIGURE_A1_OK).

| WD-A2 reader item | Evidence |
|---|---|
| 19.5 FIX hits (paths, "Source", "Drawn in FreeCAD", "(ASSUMED)" in the raster) | 19.8a: no title block, file paths, script names or "(ASSUMED)"; notes header "Instructions:". 19.8c: AST grep of every string constant in `build_figureA1_report_r2.py`: "release/", "(ASSUMED)", "ASSUMED", "params.yaml", "Source", "Drawn", "FreeCAD", ".md" 0 in drawn text; "output/", ".py", "build_", "cr_scratch", "Users" only in the docstring and path variables. Grep of the r2 script here: the only hit is the `import FreeCAD` line |
| Labelled values match the design | 19.8a: no connection, value or part changed against `output/electrical/wiring_schematic.png` (Fact-Checker 19.6b row 1 VERIFIED on that sheet against `release/electrical.md` 27, 28). 19.8c: wiring, crop and scale unchanged; text changes are the split tags ("Figure A1 (a)", "(b)") and the sub-labels; labels check_ste FLAG 0 after the "b" squawk (`step20_manager_check_ste_figure_labels_r2.md`) |
| FreeCAD schematic, script named, caption matches | Build script `figures/build_figureA1_report_r2.py` (FreeCAD Draft, GUI saveImage); caption "Figure A1. Motor wiring schematic." below image (b) |

### Accumulator

Lines appended for The Manager and The Software Engineer.

The Manager, 2026-12-21.
