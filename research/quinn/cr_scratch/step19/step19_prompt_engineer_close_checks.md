ORCHESTRATOR RULINGS 2026-12-21 (govern): number check approved list is `research/quinn/cr_scratch/step19/step19_approved_numbers.md` (Step 17 list plus the 19.1b addendum); run the Step 17 list alone as the control and record both. Spawn: foreground or background; every script runs under 30 s. Runs beside 19.3b (Fact-Checker).

# Step 19.3a The Engineer: close checks on `report_draft_final.md`
Runs after 19.2. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Engineer, code implementation, execution, empirical verification, engineering reporting copy.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.6 (The Engineer) in full. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files obey it.

SESSION HISTORY (accumulator, The Engineer, summarized):
- Steps 0 to 12.7: builds, probes, release tables; reported test defects instead of editing tests. Weakness: a rerun overwrote earlier output; keep each run's report under its own name.
- Step 14.9 and Step 15 redo: citation watch, validator, tally, number check with controls, check_ste squawks.
- Steps 16.3, 17.2, 17.5, 17.8 (this cycle): test runs and close checks; 17.8 record `research/quinn/cr_scratch/step17/step17_engineer_final_checks.md` (runner 34 PASS, 2 CANDIDATES, 13 NOT RUN; CS-01 23 locations 0 mismatches). 19.1b (this step): QMOD read, release fixes, tables.

CONTEXT (read in full unless marked):
1. `report_draft_final.md`, `report_outline.md`.
2. `research/quinn/cr_scratch/step19/step19_editor_revision_log.md` (changed-sentence list) and `research/quinn/cr_scratch/step19/step19_manager_findings.md` section 2.
3. `research/quinn/cr_scratch/step17/step17_engineer_final_checks.md` (the Step 17 run, for the delta).
4. `research/quinn/cr_scratch/step16/run_report_tests.py`, `research/quinn/cr_scratch/step16/step16_software_engineer_runner.md`, `research/quinn/cr_scratch/step17/step17_software_engineer_test_defects.md`.
5. `report_test_plan.md`: Detector patterns, Controls.

STANDING RULINGS (Quinn), binding: Quinn's locked text is never edited; locked-span hits are listed apart. You run checks and report; you edit no prose and no test. Write only the files named in OUTPUT; every check runs with the explicit report path below; no `cr_scratch/` folder at the repo root. Do not commit.

TASK:
1. Close checks (record command, exit, counts):
   - `python -X utf8 scripts/check_plain_order.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_engineer_check_plain_order_report_draft_final.md`
   - `python -X utf8 scripts/check_ste.py report_draft_final.md --step 19 --project ste_project.json --report research/quinn/cr_scratch/step19/step19_engineer_check_ste_report_draft_final.md`
   - `python -X utf8 scripts/lockspans.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_engineer_lockspans_report_draft_final.md`
   - `python -X utf8 scripts/lockspans.py --strip report_draft_final.md research/quinn/cr_scratch/step19/draft_final_stripped.md`; `python -X utf8 scripts/check_outline_openers.py --identical research/quinn/cr_scratch/step17/outline_stripped_17.md research/quinn/cr_scratch/step19/draft_final_stripped.md > research/quinn/cr_scratch/step19/step19_engineer_check_outline_openers_report_draft_final.md`
   - `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_final.md > research/quinn/cr_scratch/step19/step19_engineer_locked_compare.txt`
   - `python -X utf8 research/quinn/cr_scratch/step15/check_copy_numbers.py report_draft_final.md report_outline.md research/quinn/cr_scratch/step19/step19_approved_numbers.md --out research/quinn/cr_scratch/step19/step19_engineer_copy_numbers.txt`; control: the same with `research/quinn/cr_scratch/step17/step17_approved_numbers.md` and `--out research/quinn/cr_scratch/step19/step19_engineer_copy_numbers_control.txt` (FAIL equals the addendum's new tokens)
   - `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_final.md > research/quinn/cr_scratch/step19/step19_engineer_citation_watch.txt`
2. Markdown TDD run, controls first: `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls > research/quinn/cr_scratch/step19/step19_engineer_runner_controls.txt` (exit 0; on a failed control stop and report), then `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py report_draft_final.md --plan report_test_plan.md --report research/quinn/cr_scratch/step19/step19_engineer_run_report_draft_final.md`.
3. Relation verbs: grep the changed sentences (CONTEXT 2) for hold, carry, contain, support, house, take; list each hit as load path, clamp, or spatial relation (a spatial relation is a FLAG for the Editor).

OUTPUT: `research/quinn/cr_scratch/step19/step19_engineer_close_checks.md`: run table; FLAG rows outside locked text, each with its owner (Editor) or covering squawk ruling; runner control results; runner results per row (PASS, FAIL, CANDIDATES, NOT RUN) and the delta from 17.8; CS-01 table; relation-verb list; every number tagged MEASURED.

DONE WHEN: every command above run and recorded; every FLAG and FAIL row listed with an owner. Pass state for the build: locked compare exit 0; lockspans PASS 51; numbers FAIL 0; check_ste and plain order FLAG 0 outside locked text except squawk-covered rows; openers NOTSAME, MISSING, EXTRA, DIFFERS 0 and PQ-12 per its amendment; runner controls exit 0; no A-mode B-severity FAIL on markdown.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
