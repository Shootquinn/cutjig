ORCHESTRATOR RULINGS 2026-12-21 (govern):
1. Number check approved list is `research/quinn/cr_scratch/step17/step17_approved_numbers.md`: the Step 15 support-sentence file plus `step17/step17_number_sources_addendum.md` (6 numbers from Orchestrator rulings 1 and 3 at 17.7, with their instrumentation-plan lines). The Step 15 list alone gives FAIL 6 (control: `step17/step17_orchestrator_copy_numbers_control.txt`); with the addendum FAIL 0. Run both and record both.
2. Spawn: background.

# Step 17.8 The Engineer: final writing-wave checks and the Step 17 TDD rerun
Spawn: foreground or background (A.3.4); every script runs under 30 s. Runs after 17.7. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Engineer, code implementation, execution, empirical verification, engineering reporting copy.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.6 (The Engineer) in full. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files obey it.

SESSION HISTORY (accumulator, The Engineer, summarized):
- Steps 0 to 12.7: builds, probes, release tables; reported test defects instead of editing tests. Weakness: a rerun overwrote earlier output; keep each run's report under its own name.
- Step 14.9 and Step 15 redo: citation watch, validator, tally, number check with controls, check_ste squawks. Correction (15.5): the "support box holds" relation-verb trick; lesson: ATTACH, IN or ON with the location.
- Steps 16.3, 17.2 and 17.5 (this cycle): Step 16 test run (`research/quinn/cr_scratch/step16/step16_engineer_test_run_report_draft_writer.md`), close checks runs 1 and 2 (`research/quinn/cr_scratch/step17/step17_engineer_close_checks_run1.md`, `..._run2.md`).

CONTEXT (gameplan Detail 15 to 20, TDD stage line 17; read in full unless marked):
1. `report_draft_editor.md` (after 17.7), `report_outline.md`.
2. `research/quinn/cr_scratch/step17/step17_editor_cold_fix_log.md`, `research/quinn/cr_scratch/step17/step17_engineer_close_checks_run2.md`, and when present `research/quinn/cr_scratch/step17/step17_writer_keep_review.md`, `research/quinn/cr_scratch/step17/step17_manager_squawk_ruling.md`.
3. `research/quinn/cr_scratch/step16/run_report_tests.py`, `research/quinn/cr_scratch/step16/step16_software_engineer_runner.md` (and `research/quinn/cr_scratch/step17/step17_software_engineer_test_defects.md` if present).
4. `research/quinn/cr_scratch/step16/step16_engineer_test_run_report_draft_writer.md` (Step 16 failure list, for the delta).
5. `report_test_plan.md`: Detector patterns, Controls, and the rows the runner reports.

STANDING RULINGS (Quinn), binding: Quinn's locked text is never edited; locked-span hits are listed apart. You run checks and report; you edit no prose and no test. No sentence is written to satisfy a test. Write only the files named in OUTPUT; every check runs with the explicit report path below; no `cr_scratch/` folder at the repo root. Do not commit.

TASK:
1. Close checks on the final text (record command, exit, counts):
   - `python -X utf8 scripts/check_plain_order.py report_draft_editor.md --step 17 --report research/quinn/cr_scratch/step17/step17_engineer_check_plain_order_report_draft_editor_run3.md`
   - `python -X utf8 scripts/check_ste.py report_draft_editor.md --step 17 --project ste_project.json --report research/quinn/cr_scratch/step17/step17_engineer_check_ste_report_draft_editor_run3.md`
   - `python -X utf8 scripts/lockspans.py report_draft_editor.md --step 17 --report research/quinn/cr_scratch/step17/step17_engineer_lockspans_report_draft_editor_run3.md`
   - `python -X utf8 scripts/lockspans.py --strip report_draft_editor.md research/quinn/cr_scratch/step17/draft_editor_stripped_run3.md`; `python -X utf8 scripts/check_outline_openers.py --identical research/quinn/cr_scratch/step17/outline_stripped_17.md research/quinn/cr_scratch/step17/draft_editor_stripped_run3.md > research/quinn/cr_scratch/step17/step17_engineer_check_outline_openers_report_draft_editor_run3.md`
   - `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_editor.md > research/quinn/cr_scratch/step17/step17_engineer_locked_compare_run3.txt`
   - `python -X utf8 research/quinn/cr_scratch/step15/check_copy_numbers.py report_draft_editor.md report_outline.md research/quinn/cr_scratch/step17/step17_approved_numbers.md --out research/quinn/cr_scratch/step17/step17_engineer_copy_numbers_run3.txt`
   - `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_editor.md > research/quinn/cr_scratch/step17/step17_engineer_citation_watch_run3.txt`
2. Step 17 TDD rerun, controls first: `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls > research/quinn/cr_scratch/step17/step17_engineer_runner_controls.txt` (exit 0, zero, known-bad and paraphrase controls recorded; on a failed control stop and report), then `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py report_draft_editor.md --plan report_test_plan.md --report research/quinn/cr_scratch/step17/step17_engineer_run_report_draft_editor.md`.
3. CS-01 table for the Designer (18.1): copy the runner's CS-01 value-location table into the record.

OUTPUT: `research/quinn/cr_scratch/step17/step17_engineer_final_checks.md`: run table; FLAG rows left outside locked text with their covering AGREE or squawk ruling (any other row listed as open with its owner); runner control results; runner results per row (PASS, FAIL, CANDIDATES, NOT RUN); delta table Step 16 (16.3) to Step 17 per failing row; CS-01 table; citation watch counts; every number tagged MEASURED.

DONE WHEN: locked compare exit 0; lockspans PASS 51; numbers FAIL 0; check_ste FLAG 0 outside locked text except squawk-covered rows; plain order COLON, SEMI, PUNCT, PERSON 0 outside locked text and every other row fixed or AGREE-kept; openers NOTSAME, MISSING, EXTRA, DIFFERS 0 and PQ-12 per its amendment; runner controls exit 0; every A-mode B-severity FAIL on markdown listed with an owner; record written.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
