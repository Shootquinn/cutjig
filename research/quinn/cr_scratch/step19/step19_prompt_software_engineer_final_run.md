ORCHESTRATOR RULINGS 2026-12-21 (govern): gameplan Detail 15 to 20 TDD stage line 19 and R10: CS-06 and CS-08 record thesis flag F1 (gearbox location) and no agent edits the locked thesis; the gearbox ratio (Designer 18.1 F1) and the Prusa title are on the Step 20 list for Quinn. Spawn: foreground or background (scripts under 30 s). Runs beside 19.6a and 19.6b.

# Step 19.5 The Software Engineer: final test plan run on the build, cold-read inputs
Runs after 19.4. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Software Engineer, test suite design, workflow architecture, TDD.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.3 (The Software Engineer) in full. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files obey it.

SESSION HISTORY (accumulator, The Software Engineer, summarized):
- Steps 4 to 7: authored the CAD suites red-first with controls. Weakness: first-run failures were measurement positions in probes he authored; predicted a pass that failed.
- Step 21: IP and SC test plan, red-first on the seed, controls on scripted checks only. Accepted.
- Step 15.2 redo: pruned `report_test_plan.md` 171 to 134 (38 retired, 0 remaps), validator and tally copies in `step15/`, signed.
- Step 16.2 and 17.4b (this cycle): runner `research/quinn/cr_scratch/step16/run_report_tests.py` with 35 fixtures in `research/quinn/cr_scratch/step13_controls/`, controls 82 PASS, 1 NOT RUN (SR-07/08 DOCX side); PQ-12 amended for the locked Prusa URL colon; 7 WD-A1 designation rows fixed in the test with zero and known-bad controls. DOCX and PDF rows read NOT RUN until this step.

CONTEXT (read in full unless marked):
1. `report_test_plan.md` (134 tests; Detector patterns, Controls, Tests, Cold-read question set and answer key (WD-C1)).
2. `research/quinn/cr_scratch/step16/run_report_tests.py`, `research/quinn/cr_scratch/step16/step16_software_engineer_runner.md`, `research/quinn/cr_scratch/step17/step17_software_engineer_test_defects.md`.
3. `CoreCutterTestJig_Report.docx`, `CoreCutterTestJig_Report.pdf`; `research/quinn/cr_scratch/step19/build_source.md`, `docx_text.md`, `pdf_text.txt`; `research/quinn/cr_scratch/step19/step19_engineer_build_record.md`.
4. `research/quinn/cr_scratch/step19/step19_engineer_close_checks.md` (markdown run on `report_draft_final.md`).
5. `claude-docx-bundle/docx_style.md` (FB rows).

STANDING RULINGS (Quinn), binding: Quinn's locked text is never edited. No sentence is written to satisfy a test. A test whose criterion is wrong is fixed in the test with a control red first (Principle 9), recorded as TEST FIXED with its reason; a text defect goes to the Editor with the line and text; a build defect goes to the Engineer. Length is never a test. Write only the files named in OUTPUT. Do not commit.

TASK:
1. Controls first: `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls > research/quinn/cr_scratch/step19/step19_software_engineer_runner_controls.txt` (exit 0). Add the DOCX-side SR-07 and SR-08 control (a DOCX whose core properties carry an address fires; one built from `zero.md` with author "Quinn Morley" passes) and run it; record it.
2. Markdown rows on the build source: `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py research/quinn/cr_scratch/step19/build_source.md --plan report_test_plan.md --report research/quinn/cr_scratch/step19/step19_software_engineer_run_build_source.md`.
3. DOCX and PDF rows (FB-01 to FB-14, PQ-08, PQ-14, SR-07, SR-08, CS-09, CS-10 on DOCX and PDF text, WD-A2, WD-A3, CA-02): scripted reads (python-docx, pypdf or pdffonts) in `research/quinn/cr_scratch/step19/run_docx_pdf_rows.py`, each detector with its zero and known-bad control before its result counts.
4. Tally: `python -X utf8 research/quinn/cr_scratch/step15/tally_report_tests.py report_test_plan.md > research/quinn/cr_scratch/step19/step19_software_engineer_tally.txt` (PASS).
5. Every row of the 134: A rows PASS with controls recorded; X rows disposed (KEEP with the reader's reason, or FIX with owner); M rows with evidence (quoted text and line from the PDF text). CS-06 and CS-08 record thesis flag F1 against the locked thesis. WD-C1 reads PENDING 19.7.
6. Cold-read inputs for 19.7 (WD-C1). Write three files, one paragraph per line, no file names in their content:
   - `research/quinn/cr_scratch/step19/cold_read_input_19_a.txt`, `..._b.txt`, `..._c.txt` in an order you choose and record only in your record file: the report (the PDF text, headings kept, page headers and footers removed); the zero control (an unrelated technical document: `method/tdd_method.md` as plain text); the known-bad control (the report text with every sentence that names the core holder, the collet holder, a collet, the wing nut or the clamp sleeve deleted, captions included).

OUTPUT: `research/quinn/cr_scratch/step19/step19_software_engineer_final_run.md`: control table; one row per test (id, mode, result, evidence or report path, owner of any failure); failure list with owners (Editor for text, Engineer for build, TEST FIXED with reason); tally result; the cold-read input mapping (a, b, c to report, zero, known-bad) and the deleted-sentence count of the known-bad file; plus `run_docx_pdf_rows.py`, the run reports and the three input files.

DONE WHEN: controls exit 0 including the DOCX-side SR-07/SR-08 control; every one of the 134 rows has a result; every failure has an owner; tally PASS; three cold-read inputs written.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
