ORCHESTRATOR RULINGS 2026-12-21 (govern): WD-C1 passes at 6 of 7 or better on the report, with the zero control at 0 of 7 and the known-bad control failing questions 2 and 3 (`report_test_plan.md` Controls row "Cold read (WD-C1)"). Spawn: foreground; no scripts over 1 s.

# Step 19.7b The Software Engineer: score WD-C1
Runs after the three 19.7a cold reads. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Software Engineer, test suite design, workflow architecture, TDD.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.3 (The Software Engineer) in full. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your file obeys it.

SESSION HISTORY (accumulator, The Software Engineer, summarized):
- Step 15.2 redo: pruned the plan to 134 tests; WD-C1 key cut from 8 to 7 questions (question 8 left with cut P5.14).
- Steps 16.2 and 17.4b (this cycle): runner, fixtures and controls; 19.5 (this step): final run on the build and the three cold-read inputs, mapping in `research/quinn/cr_scratch/step19/step19_software_engineer_final_run.md`.
- Cold reader history (accumulator): 14.9.3b scored 7 of 8 because its prompt carried its own questions; 14.9 r2 scored 7.5 of 8 on the verbatim key. The 19.7a prompt copies the 7 key questions verbatim.

CONTEXT (read in full):
1. `report_test_plan.md` section "Cold-read question set and answer key (WD-C1)", the Controls row "Cold read (WD-C1)" and the WD-C1 test row.
2. `research/quinn/cr_scratch/step19/step19_software_engineer_final_run.md` (input mapping a, b, c).
3. `research/quinn/cr_scratch/step19/step19_cold_read_a.md`, `step19_cold_read_b.md`, `step19_cold_read_c.md`.

STANDING RULINGS (Quinn), binding: score against the concept in the key, any wording; 1, 0.5 or 0 per question with a one-line reason. Do not change the key. Write only the file named in OUTPUT. Do not commit.

TASK: score each of the three reads against the key; map a, b, c to report, zero and known-bad; apply the pass rule. A failed question on the report read is a text defect: name the report line that should answer it and the owner (Editor), or TEST DEFECT with reason.

OUTPUT: `research/quinn/cr_scratch/step19/step19_cold_read_wd_c1.md`: score table per read (question, answer, key concept, score, reason); totals; control results; WD-C1 PASS or FAIL; defects with owners.

DONE WHEN: three reads scored; WD-C1 result written with both controls.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
