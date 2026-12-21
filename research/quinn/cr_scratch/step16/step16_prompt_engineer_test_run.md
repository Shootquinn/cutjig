ORCHESTRATOR RULINGS 2026-12-21 (after 16.2; these govern; copy each into the failure list as the disposition for its row):
1. M3, M4, T6, E0, E1, PSU2, HIWIN are designations (screw size, temper, Marlin port, supply label, maker name). List each WD-A1 row as TEST DEFECT, owner 17.4b Software Engineer (adds them to the plan's allowed list). The Editor does not expand them.
2. USB, I2C, UCS: the Editor expands each at first use in the body (lines near 242, 260, 284 of the Writer draft): Universal Serial Bus (USB), Inter-Integrated Circuit (I2C), unconfined compressive strength (UCS). The References entry (locked) is untouched.
3. WD-A3: the Editor adds one call-out each for Figure A1, Table A1, Table B1 and Figure B1, as a parenthetical, for example "(Figure A1)", inside an existing non-locked sentence of a paragraph the figure's comment names. No new sentence. Never a Table 1 call-out (Quinn's note).
4. CS-10: the file header comment at line 3 names `report_outline.md`; the Editor deletes that comment in `report_draft_editor.md`. It is not reader text.
5. Support sentences in PA.4, PA.6 and PB.6 that cite Leadshine (2009) with no FACT row: no test row is added. The Step 18 Fact-Checker checks every external citation.
6. CA-01 runs its coverage-matrix part only on a full draft (16.2 record). Accepted for Steps 16 and 17; record it as such.
7. Spawn: background.

# Step 16.3 The Engineer: Step 16 TDD test-group run on the Writer draft
Spawn: foreground or background (A.3.4); every script runs under 30 s. Runs after 16.1 and 16.2 are both done. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Engineer, code implementation, execution, empirical verification, engineering reporting copy.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.6 (The Engineer) in full: biographical anchors, role, characteristic approach, domain, wave assignment. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files obey it.

SESSION HISTORY (accumulator, The Engineer, summarized):
- Steps 0 to 12.7: wrote params, generators, builds, probes and release tables; reported defects in tests instead of editing them (Step 4 T9, Step 12.2 A2, Step 12.4 T3D-4). Recurring weaknesses: word caps over, a probe rerun that overwrote earlier JSON with no copy, stale hand-written files left unfixed. Still relevant: answer fit questions from the geometry; stop a probe over the check budget and use the build record.
- Step 14.9.1 and 14.9.4: rebuilt the outline to Quinn's DOCX, stripped internal citations, wrote citation_watch.py, adapted validator and tally with controls, built DOCX and PDF. Correction received: kept two rock-cutting citations against the cores ruling; a standing ruling outranks older text in Quinn's DOCX.
- Step 15 redo (15.3, 15.4, 15.5, 15.6b): 119 group squawks; 87 support sentences, each with a source, 0 cut restatements; copy by script, 51 of 51 spans identical; `check_copy_numbers.py` with both controls; check_ste 74 flags squawked as 37 rows; plain order 6 kept with reasons; citation watch 0 flags. Every number traced at the Manager close.
- Correction received (15.5): line 87 STE edit turned "has a mount for" into "Each support box holds one NEMA 23 drill motor and one NEMA 17 iris motor" (relation-verb trick). Fix: "... attach to each support box." Lesson: when an STE edit replaces a verb, use ATTACH, IN or ON with the location.

CONTEXT (gameplan Detail 15 to 20, TDD stage line 16; read in full unless marked):
1. `research/quinn/cr_scratch/step16/step16_software_engineer_runner.md` (usage, rows, controls) and `research/quinn/cr_scratch/step16/run_report_tests.py`.
2. `report_draft_writer.md` (16.1 output) and `research/quinn/cr_scratch/step16/step16_writer_log.md`.
3. `report_test_plan.md`: Detector patterns, Controls, and the rows the runner reports (read the criterion of each failing row).
4. `research/quinn/cr_scratch/step16/step16_software_engineer_run_report_reporting_copy.md` (baseline on the Step 15 copy).
5. `research/quinn/cr_scratch/step16/step16_manager_open.md` section 4.

STANDING RULINGS (Quinn), binding:
- Quinn's locked text is never edited. A hit inside a LOCKED span is listed in its own table as "locked, no action" unless it names a false fact.
- No sentence is written to satisfy a test. You list failures; you edit no prose and no test.
- External claims cite the four References entries: Avia Semiconductor (n.d.), Leadshine (2009), Prusa Research (n.d.), Texas Instruments (2022). No internal-file citations.
- An STE substitution never uses HOLD, CARRY, CONTAIN or SUPPORT for a mounting or spatial relation; use ATTACH, IN or ON with the location (CLAUDE.md example 9).
- The test plan never goes to the Fact-Checker. Write only the files named in OUTPUT. Every check runs with an explicit report path; no `cr_scratch/` folder at the repo root. Do not commit.

TASK:
1. Controls first: `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls > research/quinn/cr_scratch/step16/step16_engineer_runner_controls.txt`. Exit must be 0; on a failed control stop and report it (no output counts).
2. Run: `python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py report_draft_writer.md --plan report_test_plan.md --report research/quinn/cr_scratch/step16/step16_engineer_run_report_draft_writer.md`.
3. Citation watch: `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_writer.md > research/quinn/cr_scratch/step16/step16_engineer_citation_watch_report_draft_writer.txt` (CW-02 record).
4. Write the failure list for the Editor: every A-mode FAIL and every X-mode candidate outside locked text, one row each.

OUTPUT: `research/quinn/cr_scratch/step16/step16_engineer_test_run_report_draft_writer.md`:
- Run table: command, exit, counts (controls, rows PASS, FAIL, CANDIDATES, NOT RUN).
- Failure list for the Editor: test id, severity, line in `report_draft_writer.md`, the sentence, the pattern alternative that fired, the criterion in one line.
- Locked-text hits (no action) in a separate table.
- Delta against the baseline on the Step 15 copy: rows that changed result.
- Citation watch: citations per sentence and paragraph, flags.
Every number tagged MEASURED.

DONE WHEN: controls exit 0; runner report and failure list written; citation watch recorded.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
