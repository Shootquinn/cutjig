# Step 16.0 Manager open: Steps 16 to 20 cycle (writing wave, Wave 2, revision and build, close)

Date 2026-12-21. Brief `step16/step16_prompt_manager_open.md` (1cd943c). Quinn waived the inter-step gates from Step 16 through Step 20; this open covers Steps 16 to 19 and the Manager closes the cycle at Step 20.

## 1. Inputs

| Input | Value |
|---|---|
| HEAD | 5996a73290725dbcf1f56fb2344d0310938c4967 |
| `report_reporting_copy.md` sha256 | 989b853b3e61c2dee74cb5f0b573c5e661f5a255d0b63d0938cb14d41e96c344 |
| `report_outline.md` sha256 | d879bf5983417e431797e3a48f0b0ce603cee6b26653c90d72f200799242cd52 |
| `report_test_plan.md` sha256 | af3ad43ec5c736315fab6f0192c46564c2b84a6f6435319fea57957e4ac06bcc |
| `report_outline_validation.md` sha256 | 9d6c590c03fe14a03b3f75b83855ab2af85d8f14bb6676d9cdff278a898038a8 |
| `ste_project.json` sha256 | 8c7439279e138b1a0eea6ab10d073cce8f3086557931e76c5ba8f5be6073d30f (228 entries) |
| Change since the Step 15 re-close (7a2a66e) | `git diff --stat 7a2a66e HEAD` on the five files above: empty |
| Copy shape | 51 LOCKED spans (Quinn), 94 support sentences on 39 ids, 7 numbered sections, Appendices A and B, References (4 entries: Avia Semiconductor n.d., Leadshine 2009, Prusa Research n.d., Texas Instruments 2022) |

## 2. TDD precondition: PASS

Commands run 2026-12-21 at HEAD 5996a73. Reports in `research/quinn/cr_scratch/step16/`.

| # | Check | Command | Exit | Result | Report |
|---|---|---|---|---|---|
| 1 | Test plan exists, Software Engineer signed | `step15/step15_software_engineer_signoff.md` | n/a | SIGNED (15.2), 134 tests | n/a |
| 2 | Tally | `python -X utf8 research/quinn/cr_scratch/step15/tally_report_tests.py report_test_plan.md` | 0 | 134 tests, suite checks PASS (0 problems) | `step16_manager_tally_open.txt` |
| 3 | Tally controls | same, `--controls` | 0 | every control PASS | `step16_manager_tally_controls_open.txt` |
| 4 | Outline validated against the suite | `python -X utf8 research/quinn/cr_scratch/step15/validate_outline.py report_test_plan.md report_outline.md` | 0 | 134 tests, 41 paragraphs, orphan tests 0, orphan paragraphs 0, unknown ids 0, 19 controls PASS, RESULT PASS; byte-identical to `step15/step15_manager_validate_outline_close.txt` | `step16_manager_validate_outline_open.txt` |
| 5 | Locked spans, outline | `python -X utf8 scripts/lockspans.py report_outline.md --step 16 --report .../step16_manager_lockspans_outline_open.md` | 0 | PASS 51 | `step16_manager_lockspans_outline_open.md` |
| 6 | Locked spans, copy | same on `report_reporting_copy.md` | 0 | PASS 51 | `step16_manager_lockspans_copy_open.md` |
| 7 | Locked text identical, outline to copy | `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_reporting_copy.md` | 0 | 51 of 51 identical. Known-bad (one word changed in L2): exit 1, L2 DIFFERS. Zero (outline against itself): exit 0 | `step16_manager_locked_compare_open.txt` |
| 8 | check_ste on the copy | `python -X utf8 scripts/check_ste.py report_reporting_copy.md --step 16 --project ste_project.json --report .../step16_manager_check_ste_copy_open.md` | 0 | FLAG 0 outside locked text; locked-span flags 27; project words 228 | `step16_manager_check_ste_copy_open.md` |
| 9 | Plain order on the copy | `python -X utf8 scripts/check_plain_order.py report_reporting_copy.md --step 16 --report .../step16_manager_check_plain_order_copy_open.md` | 0 | FLAG 6 outside locked text (the 6 kept rows of Step 15); locked 6 | `step16_manager_check_plain_order_copy_open.md` |
| 10 | Openers on `--strip` copies | `lockspans.py --strip` of outline and copy to `step16/outline_stripped_16.md`, `step16/copy_stripped_16.md`; `check_outline_openers.py --identical` | 1 | 51 of 51 matched; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (Prusa URL colon in the References entry, standing ruling) | `step16_manager_openers_copy_open.md` |
| 11 | Citation watch on the copy | `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_reporting_copy.md` | 0 | flags 0 | `step16_manager_citation_watch_copy_open.txt` |
| 12 | Checker controls | `--controls` on check_plain_order, check_outline_openers, lockspans, check_ste, citation_watch | 0, 0, 0, 0, 0 | all controls pass | `step16_manager_{plain_order,openers,lockspans,check_ste,citation_watch}_controls_open.txt` |
| 13 | Stray output | `ls cr_scratch` at the repo root | n/a | absent | n/a |

Script times (MEASURED on the copy): check_ste 0.12 s, check_plain_order 0.11 s, citation_watch 0.06 s. No Step 16 or 17 task runs a script over 30 s.

Problems found at open (each routed in section 7):
- P1. The Controls section of `report_test_plan.md` says the Software Engineer writes the detector fixtures at Step 16 under `research/quinn/cr_scratch/step13_controls/`. The folder does not exist, and no script runs the detector patterns on a full draft (the Step 15 validator runs them on the outline only). The Step 16 TDD run needs a runner and fixtures first: sub-step 16.2.
- P2. PQ-12 (B) requires PUNCT 0. The openers check reads 1 PUNCT row on Quinn's locked Prusa References entry (URL colon), kept by standing ruling. PQ-12 fails at Step 19 on text that meets its intent. Principle 9: the suite owner fixes the test. Assigned to 16.2.
- P3. The Echo Site Registry rows are pre-retirement values (108.585 iris throat, thread, wing nut ASSUMED, collet slits). They are not the authority for this report. The Step 18 Designer recipe and the Step 19 line read "echo registry". CS-01 names its own value list. Routed (R5, R6).
- P4. The open brief's standing ruling lists three References entries; the copy has four (Avia Semiconductor n.d., HX711 data sheet, locked L48). Prompts written here carry four. Routed (R8).
- P5. Detail 15 to 20 line 18 names Step 18 outputs at the `cr_scratch/` root; Steps 14.9 to 17 use step folders. Routed (R4).

## 3. Writing-wave order

Writer first, Editor second (A.3.3 default): the editable text is the Engineer's raw STE reporting copy (94 support sentences); Quinn's composed text is locked and outside the wave.

## 4. Sub-steps, Steps 16 to 19

Prose file chain, one file per stage: `report_reporting_copy.md` (Step 15) to `report_draft_writer.md` (16.1) to `report_draft_editor.md` (17.1; 17.3 and 17.7 edit it in place after saving the pre-pass text in `step17/`) to `report_draft_final.md` (19.2) to `CoreCutterTestJig_Report.docx` and `.pdf` (19.4). Every prose file keeps the 51 LOCKED markers, the locked text byte for byte, the headings and the id and figure comments.

Step folders: `research/quinn/cr_scratch/step16/` to `step19/`. Paths below are relative to `research/quinn/cr_scratch/` unless they start at the repo root.

| Sub | Owner | Reads | Writes | Done when |
|---|---|---|---|---|
| 16.1 | The Writer | `report_reporting_copy.md`, `report_outline.md`, `ste_project.json`, structure.md, style.md, ste.md, style-reference.md (on demand), `step15/step15_cut_ids_exclusion.md` | `report_draft_writer.md` (repo root); `step16/step16_writer_log.md`; `step16/step16_ste_squawks.md` (only if a word must stay); check reports `step16/step16_writer_*` | compare_locked 51 of 51 identical; lockspans PASS 51; numbers FAIL 0; check_ste FLAG rows outside locked text fixed or squawked; plain-order COLON, SEMI, PUNCT, PERSON 0 outside locked text, other FLAG rows fixed or kept with a reason in the log; openers NOTSAME, MISSING, EXTRA, DIFFERS 0; citation watch recorded |
| 16.2 | The Software Engineer (beside 16.1) | `report_test_plan.md` (Detector patterns, Controls, Tests), `report_reporting_copy.md`, Step 15 validator and tally | `step16/run_report_tests.py`; fixtures `step13_controls/`; `report_test_plan.md` PQ-12 amendment; `step16/step16_software_engineer_runner.md`; baseline report `step16/step16_software_engineer_run_report_reporting_copy.md` | runner `--controls` exit 0 with every zero, known-bad and paraphrase control of the run rows recorded; baseline run on the copy recorded; tally and validator PASS after the PQ-12 amendment; signed |
| 16.3 | The Engineer | `report_draft_writer.md`, `step16/run_report_tests.py`, 16.2 record | `step16/step16_engineer_test_run_report_draft_writer.md` (failure list for the Editor) and the runner report `step16/step16_engineer_run_report_draft_writer.md` | controls exit 0 first; every FAIL row and X-mode candidate listed with test id, line, text, pattern; citation watch recorded |
| 17.1 | The Editor | `report_draft_writer.md`, 16.3 failure list, Writer log, signs_of_ai_writing.md, ste.md, ste_project.json, suite AI-tell criteria (PQ, SR rows) | `report_draft_editor.md` (repo root); `step17/step17_editor_change_log.md`; `step17/step17_ste_squawks.md` (if any) | every 16.3 FAIL row fixed in text or marked TEST DEFECT with reason; every X candidate disposed; compare_locked 0 differ; numbers FAIL 0 |
| 17.2 | The Engineer | `report_draft_editor.md`, `report_outline.md` | `step17/step17_engineer_check_plain_order_report_draft_editor.md`, `step17/step17_engineer_check_ste_report_draft_editor.md`, `step17/step17_engineer_check_outline_openers_report_draft_editor.md`, lockspans, compare, numbers, citation watch; record `step17/step17_engineer_close_checks_run1.md` | all reports written with exit codes; FLAG list for the Editor |
| 17.3 | The Editor | 17.2 record and reports | `report_draft_editor.md` in place (pre-pass copy `step17/report_draft_editor_pre_flagfix.md`); `step17/step17_editor_flag_dispositions.md` | every FLAG row fixed, squawked or proposed KEEP with a one-line reason; COLON, SEMI, PUNCT, PERSON fixed |
| 17.3b | The Writer (only if 17.3 proposes a KEEP) | `step17/step17_editor_flag_dispositions.md`, `report_draft_editor.md` | `step17/step17_writer_keep_review.md` | AGREE (one-line reason) or FIX per KEEP row; the Editor applies each FIX in 17.7 |
| 17.4 | The Manager (only if squawk rows exist) | `step16/step16_ste_squawks.md`, `step17/step17_ste_squawks.md`, `ste_project.json` | ruling column in each squawk file; `step17/step17_manager_squawk_ruling.md`; `ste_project.json` entries | every row ruled CONCUR or an approved alternative; concurred words in `ste_project.json` |
| 17.4b | The Software Engineer (only if 17.1 or 17.3 marks a TEST DEFECT) | 17.1 change log TEST DEFECT rows, `report_test_plan.md`, runner | runner or plan amendment with a control red first; `step17/step17_software_engineer_test_defects.md` | each row fixed in the test or returned to the Editor as a text defect with reason; tally and validator PASS |
| 17.5 | The Engineer | `report_draft_editor.md` after 17.3 and 17.4 | run 2 reports `step17/step17_engineer_*_run2.*`; `step17/cold_read_input_17.txt`; `step17/cold_read_line_map.md`; record `step17/step17_engineer_close_checks_run2.md` | check_ste FLAG 0 outside locked text except rows with a ruled alternative (listed for 17.7); plain order fixed or KEEP-agreed; openers NOTSAME, MISSING, EXTRA, DIFFERS 0; cold-read input written with tags and comments stripped |
| 17.6 | Cold reader (fresh agent) | `step17/cold_read_input_17.txt` and CLAUDE.md only | `step17/step17_cold_reader_marks.md` | every sentence read once; marks R, N, V with line and quote |
| 17.7 | The Editor | marks, line map, 17.4 alternatives, 17.3b FIX rows | `report_draft_editor.md` in place (pre-pass copy `step17/report_draft_editor_pre_coldfix.md`); `step17/step17_editor_cold_fix_log.md` | every mark on non-locked text fixed; locked-text marks listed (no edit; a false fact goes to the Step 20 list for Quinn); every alternative and FIX applied |
| 17.8 | The Engineer | final `report_draft_editor.md` | run 3 reports `step17/step17_engineer_*_run3.*`; Step 17 TDD rerun `step17/step17_engineer_run_report_draft_editor.md`; record `step17/step17_engineer_final_checks.md` | all 17.5 conditions on the final text; runner controls exit 0 (zero, known-bad, paraphrase) before output counts; A-mode B-severity rows on markdown PASS or each failure owned; 16.3 to 17.8 failure delta table |
| 18.1 | The Designer | diff `report_reporting_copy.md` to `report_draft_editor.md` (Engineer writes `step18/step18_diff_copy_to_editor.md` at 18.0), full `report_draft_editor.md`, CS-01 table from 17.8, `step17/step17_cold_reader_marks.md`, 14.9 r2 WD-C1 score (7.5 of 8) | `step18/step18_designer.md` | communication verdict per section; CS-01 echo table with the authority for each value (A.16); visual-element audit of the Figure 1 caption and Table 1 |
| 18.2 | The Fact-Checker (two passes; beside 18.1) | pass 1: reader text with locked spans stripped (A.3.2) plus References; pass 2: the (b) claims and the four cited external documents on disk (paths from a Glob in the 18.2 prompt) | `step18/step18_factcheck_triage.md`, `step18/step18_factcheck.md` | every sentence sorted (a) or (b); every (b) claim VERIFIED, corrected or UNVERIFIED with the source needed; numbers and citations only, no hedging; never the test plan |
| 18.3 | The Systems Engineer | `report_draft_editor.md`, ASSEMBLY.md, QMOD (`step_zips/CUT JIG - QMOD.step.zip`), `release/`, `ste_project.json` | `step18/step18_systems.md`; `step18/step18_systems_check_ste_report_draft_editor.md`; `step18/step18_ste_squawks.md` | interfaces, load paths and limits read against the design; every check_ste FLAG row squawked or a finding for the Editor |
| 19.1 | The Manager | 18.1 to 18.3 outputs, `step18/step18_ste_squawks.md` | `step19/step19_revision_dispositions.md`; `ste_project.json` | every finding has an owner file; every squawk ruled (A.4 step 6) |
| 19.2 | The Editor | `report_draft_editor.md`, 19.1 table | `report_draft_final.md` (repo root); `step19/step19_editor_revision_log.md` | every prose finding applied; each changed claim searched by key phrase across sections, captions, tables, appendices and every echo fixed in the same pass |
| 19.3 | The Engineer; The Fact-Checker | changed sentences in `report_draft_final.md` | `step19/step19_engineer_close_checks.md` (all 17.8 checks); `step19/step19_factcheck_changed.md` (one-sentence check per changed sentence) | every changed sentence passes check_plain_order and a one-sentence Fact-Checker check before the build |
| 19.4 | The Engineer (background, FreeCAD and build over 30 s) | `report_draft_final.md`, `claude-docx-bundle/` (docx_style.md house style), Figure 1 macro (FreeCAD, GUI saveImage) | `CoreCutterTestJig_Report.docx`, `CoreCutterTestJig_Report.pdf` (repo root); build source `step19/build_source.md` (strip, comments removed); `step19/step19_engineer_build_record.md` | DOCX built from the build source; PDF exported from the DOCX; Figure 1 a FreeCAD render; openers `--identical` on the DOCX text against the stripped outline |
| 19.5 | The Software Engineer | DOCX, PDF text, `report_test_plan.md`, runner, checker scripts | `step19/step19_software_engineer_final_run.md` | all 134 tests run: A rows green with controls recorded, X rows disposed, M rows with evidence; tally PASS |
| 19.6 | The Designer | DOCX and PDF text, 18.1 CS-01 table | `step19/step19_designer_echo_audit.md` | every CS-01 value matches its authority at every location (A.16) |
| 19.7 | Cold reader (fresh agent) for WD-C1; scored by the Software Engineer | PDF text only; the 7 questions copied verbatim from the WD-C1 key in `report_test_plan.md` | `step19/step19_cold_read_wd_c1.md` | score at least 6 of 7; zero control (unrelated document) 0 of 7; known-bad (report with the core holder, collet and wing nut text deleted) fails questions 2 and 3 |
| 19.8 | Owner per failure (Editor for prose, Engineer for build) | 19.5 to 19.7 failures | `report_draft_final.md`, rebuilt DOCX and PDF; `step19/step19_fix_record.md` | each failed test rerun green; changed sentences pass 19.3 checks |

Step 20: the Manager closes (accumulator entries for every persona that ran in Steps 16 to 19; verifies every output named above and in Steps 13 to 19 exists; gate to Quinn).

Each prose sub-step runs the citation watch on its output and records the result (CW-02); a firing gets a root-cause entry from the Manager.

## 5. Spawn prompt files (Steps 16 and 17)

| Sub | File | Spawn |
|---|---|---|
| 16.1 | `step16/step16_prompt_writer_compose.md` | foreground or background; scripts under 1 s |
| 16.2 | `step16/step16_prompt_software_engineer_runner.md` | background (beside 16.1) |
| 16.3 | `step16/step16_prompt_engineer_test_run.md` | foreground or background; scripts under 30 s |
| 17.1 | `step17/step17_prompt_editor_edit.md` | foreground or background |
| 17.2 | `step17/step17_prompt_engineer_checks_run1.md` | foreground or background |
| 17.3 | `step17/step17_prompt_editor_flag_fix.md` | foreground or background |
| 17.3b | `step17/step17_prompt_writer_keep_review.md` | conditional; foreground |
| 17.4 | `step17/step17_prompt_manager_squawk_ruling.md` | conditional; foreground |
| 17.4b | `step17/step17_prompt_software_engineer_test_defects.md` | conditional; foreground or background |
| 17.5 | `step17/step17_prompt_engineer_checks_run2.md` | foreground or background |
| 17.6 | `step17/step17_prompt_cold_reader_marks.md` | fresh agent, no history |
| 17.7 | `step17/step17_prompt_editor_cold_fix.md` | foreground or background |
| 17.8 | `step17/step17_prompt_engineer_final_checks.md` | foreground or background |

Order: 16.1 and 16.2 in parallel; 16.3 after both; then 17.1, 17.2, 17.3, (17.3b), (17.4), (17.4b), 17.5, 17.6, 17.7, 17.8. A loop cap: if 17.8 finds a FLAG row or failure introduced by 17.7, one Editor fix pass and one Engineer rerun; a third finding of the same class goes to the Orchestrator for a ruling.

## 6. Done criteria for the cycle (checked at the Step 20 close)

1. `report_draft_writer.md`, `report_draft_editor.md`, `report_draft_final.md`, `CoreCutterTestJig_Report.docx` and `.pdf` exist; each prose file passes compare_locked 51 of 51 against `report_outline.md` and lockspans PASS 51.
2. Writing-wave close per A.3.3 on `report_draft_editor.md`: plain order, openers `--identical` on `--strip` copies, check_ste `--project ste_project.json`, lockspans; every FLAG row fixed, squawked and ruled, or kept with the other writing persona's written agreement; COLON, SEMI, PUNCT, PERSON 0 outside locked text.
3. Cold reader (17.6) run on reader text; every mark on non-locked text fixed.
4. Every squawk row in `step16/`, `step17/`, `step18/` ruled; concurred words in `ste_project.json`.
5. Step 16 and Step 17 TDD runs recorded with zero, known-bad and paraphrase controls; the 16.3 failure list consumed by the Editor.
6. Wave 2 outputs exist; every finding has an owner file and a disposition (19.1).
7. Final test plan run: every A-mode test green, X rows disposed, M rows with evidence; tally PASS.
8. WD-C1 final cold read at least 6 of 7 on the 7 verbatim key questions, with both controls.
9. CS-01 echo audit: every value matches its authority (A.16).
10. No support sentence restates a cut sentence (`step15/step15_cut_ids_exclusion.md`); numbers check FAIL 0 on every prose stage; no internal-file citation; external claims cite one of the four References entries.
11. No sentence uses HOLD, CARRY, CONTAIN or SUPPORT for a mounting or spatial relation outside Quinn's locked text.
12. No `cr_scratch/` folder at the repo root; stray output moved into its step folder.

## 7. Routing

The Orchestrator adds each text below to the gameplan line named. Each sub-step's prompt already carries its item; the gameplan line carries it for compaction and for Steps 18 and 19, whose prompts are not written yet.

| # | Item | To | Gameplan line | Exact text to add |
|---|---|---|---|---|
| R1 | Step 16 sub-steps and prompts | Writer, Software Engineer, Engineer | Detail 15 to 20, step line 16 (append) | "Open: `research/quinn/cr_scratch/step16/step16_manager_open.md` (Steps 16 to 20 cycle). Sub-steps: 16.1 Writer, prompt `step16/step16_prompt_writer_compose.md`, output `report_draft_writer.md`; 16.2 Software Engineer beside 16.1, prompt `step16/step16_prompt_software_engineer_runner.md`, runner `step16/run_report_tests.py`, fixtures `research/quinn/cr_scratch/step13_controls/`, PQ-12 amendment; 16.3 Engineer, prompt `step16/step16_prompt_engineer_test_run.md`, failure list `step16/step16_engineer_test_run_report_draft_writer.md` for the Editor." |
| R2 | Step 17 sub-steps and prompts | Editor, Engineer, Writer, Manager, Software Engineer, cold reader | Detail 15 to 20, step line 17 (append) | "Sub-steps (prompts in `research/quinn/cr_scratch/step17/`): 17.1 Editor `step17_prompt_editor_edit.md`; 17.2 Engineer checks run 1 `step17_prompt_engineer_checks_run1.md`; 17.3 Editor FLAG fixes `step17_prompt_editor_flag_fix.md`; 17.3b Writer KEEP review `step17_prompt_writer_keep_review.md` (only if a KEEP is proposed); 17.4 Manager squawk ruling `step17_prompt_manager_squawk_ruling.md` (only if squawk rows exist); 17.4b Software Engineer test defects `step17_prompt_software_engineer_test_defects.md` (only if a TEST DEFECT row exists); 17.5 Engineer checks run 2 and cold-read input `step17_prompt_engineer_checks_run2.md`; 17.6 cold reader `step17_prompt_cold_reader_marks.md`; 17.7 Editor fixes marks `step17_prompt_editor_cold_fix.md`; 17.8 Engineer final checks and Step 17 TDD rerun `step17_prompt_engineer_final_checks.md`. 17.3 and 17.7 edit `report_draft_editor.md` in place after saving the pre-pass file in `step17/`." |
| R3 | Runner for the TDD stage runs | Engineer (16.3, 17.8), Software Engineer (19.5) | Detail 15 to 20, TDD stage lines 16 and 17 (append to each) | "Runner: `research/quinn/cr_scratch/step16/run_report_tests.py` (Software Engineer, 16.2), controls first (`--controls`); DOCX and PDF rows read NOT RUN until the Step 19 build." |
| R4 | Step 18 inputs and output folder | Designer, Fact-Checker, Systems Engineer | Detail 15 to 20, step line 18: replace "Outputs: `research/quinn/cr_scratch/step18_designer.md`, `step18_factcheck.md`, `step18_systems.md`." | "Input: `report_draft_editor.md`. The Fact-Checker's copy is reader text with locked spans stripped (A.3.2) plus the References section (four entries: Avia Semiconductor n.d., Leadshine 2009, Prusa Research n.d., Texas Instruments 2022). Outputs in `research/quinn/cr_scratch/step18/`: `step18_designer.md`, `step18_factcheck_triage.md`, `step18_factcheck.md`, `step18_systems.md`, `step18_ste_squawks.md`. The Engineer writes `step18/step18_diff_copy_to_editor.md` (diff `report_reporting_copy.md` to `report_draft_editor.md`) before 18.1. Fact-Checker and Designer may run in parallel; the Systems Engineer after both." |
| R5 | Echo Site Registry is pre-retirement | Designer (18.1, 19.6) | Echo Site Registry, first line under the heading (insert) | "Report echo sites (Steps 16 to 19): the rows below are pre-retirement values and are not the authority for the report. The report's echo list is the CS-01 value list in `report_test_plan.md` (collet range, stroke, barrel sizes, gearbox tooth counts and the 16 to 1 reduction, 50 mm arm), with the authority for each value recorded by the Designer at 18.1 per A.16 (Quinn's locked text, then the QMOD and release files)." |
| R6 | Designer recipe | Designer | Context Recipes row 18, The Designer: replace "diff since Step 17, full report, echo registry, cold-read results" | "`step18/step18_diff_copy_to_editor.md`, full `report_draft_editor.md`, CS-01 table from `step17/step17_engineer_final_checks.md`, `step17/step17_cold_reader_marks.md`, 14.9 r2 WD-C1 score (7.5 of 8); not the Echo Site Registry rows (pre-retirement)" |
| R7 | Step 19 prose file, checks and figure | Manager, Editor, Engineer, Fact-Checker, Software Engineer, cold reader | Detail 15 to 20, step line 19 (append) | "Sub-steps per `step16/step16_manager_open.md` section 4 (19.1 to 19.8). 19.1 Manager: finding-owner table and squawk rulings before revision (A.4 step 6). 19.2 Editor writes `report_draft_final.md`. Every sentence changed after the writing wave passes `check_plain_order.py` and a one-sentence Fact-Checker check before the build (19.3). The build source is `lockspans.py --strip` of `report_draft_final.md` with HTML comments removed; Figure 1 is a FreeCAD render (GUI macro saveImage); the build Engineer is spawned in the background. WD-C1 runs with its zero and known-bad controls." |
| R8 | References count in briefs | Orchestrator, every later prompt | Detail 15 to 20, step line 15 (append) | "References in the copy: four entries (Avia Semiconductor n.d., Leadshine 2009, Prusa Research n.d., Texas Instruments 2022); briefs name all four." |
| R9 | PQ-12 versus the standing Prusa URL ruling | Software Engineer (16.2) | Detail 15 to 20, TDD stage line 19 (append) | "PQ-12 is amended at 16.2 so the standing Prusa References URL colon (Quinn's locked L50) does not fail it; the amendment carries a control." |
| R10 | Thesis flag F1 (14.9): Quinn's locked thesis says the gearbox is "attached to the inner drill barrel"; body line 91 places it in the back cap | Software Engineer (19.5, CS-06 and CS-08), Manager (Step 20) | Detail 15 to 20, step line 20 (append) | "Step 20 gate list carries thesis flag F1 (gearbox location, Step 14.9) if Quinn has not ruled it; CS-06 and CS-08 at 19.5 record it against F1 and no agent edits the locked thesis." |

R1 to R10 are checked at the first sub-step that reads them (16.1 for R1, 16.2 for R3 and R9, 17.1 for R2, 18.0 for R4 to R6, 19.1 for R7, 20 for R10).
