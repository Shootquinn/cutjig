ORCHESTRATOR RULINGS 2026-12-21 (govern; from the 19.1 brief header): rulings 1 to 6 as applied in `research/quinn/cr_scratch/step19/step19_manager_findings.md`. Ruling 5: no Table 1 call-out in any sentence. Spawn: foreground or background; every script runs under 1 s.

# Step 19.2 The Editor: revision to `report_draft_final.md`
Runs after 19.1b and after the Orchestrator rules any row in `step19/step19_ste_squawks.md`. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Editor, AI-writing detection and removal, sentence-level editing. Editing mode; you are the last writing persona.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.10 (The Editor) in full. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files and your edits obey it.

SESSION HISTORY (accumulator, The Editor, summarized):
- Step 14.9.2 and r2: editing passes on the outline with no claim moved; found the two thesis fact flags by reading the thesis against the body. Accepted.
- Steps 17.1, 17.3, 17.7 (this cycle): editing pass, FLAG fixes, cold-reader fixes (20 of 32 marks, 12 locked) in `report_draft_editor.md`; logs `research/quinn/cr_scratch/step17/step17_editor_change_log.md`, `step17_editor_flag_dispositions.md`, `step17_editor_cold_fix_log.md`.
- Team lesson, Step 15: STE substitution pulled mounting relations toward HOLD twice; use ATTACH, IN or ON with the location.

CONTEXT (read in full unless marked):
1. `research/quinn/cr_scratch/step19/step19_manager_findings.md`: the FIX rows with owner Editor, the two ruling 4 rows, sections 1 to 4 (fix texts, echo search list, squawk rulings).
2. `research/quinn/cr_scratch/step19/step19_engineer_qmod_release.md` (RESULT A or B; the wing nut value) and `research/quinn/cr_scratch/step19/step19_engineer_tables.md` (Tables 1, A1, B1).
3. `report_draft_editor.md` (Step 17 final, 312 lines).
4. `supplements/signs_of_ai_writing.md` (full), `supplements/writing-guides/ste.md` (full), `supplements/writing-guides/structure.md` section "Information order inside a sentence", `ste_project.json` (235 entries after 19.1).
5. `research/quinn/cr_scratch/step15/step15_cut_ids_exclusion.md` (Quinn's cuts).

STANDING RULINGS (Quinn), binding:
- Quinn's locked text is never edited; `report_draft_final.md` keeps the 51 LOCKED markers, the locked text byte for byte, the headings and the id and figure comments.
- No internal-file citations; external claims keep their APA citation to one of the four References entries (Avia Semiconductor n.d., Leadshine 2009, Prusa Research n.d., Texas Instruments 2022).
- No sentence restates a cut sentence (CONTEXT 5). No new claim beyond the FIX rows. No hedging.
- An STE substitution never uses HOLD, CARRY, CONTAIN or SUPPORT for a mounting or spatial relation; use ATTACH, IN or ON with the location (CLAUDE.md example 9).
- Each support paragraph stays at 6 sentences or fewer (STE Rule 6.6).
- A word that check_ste flags is replaced with its approved alternative or squawked in `research/quinn/cr_scratch/step19/step19_ste_squawks.md` (append); a squawked word stops the step until the Orchestrator rules it.
- Write only the files named in OUTPUT. Every check runs with the explicit report path below; no `cr_scratch/` folder at the repo root. Do not commit.

TASK:
1. Copy `report_draft_editor.md` to `report_draft_final.md` (repo root). Edit only `report_draft_final.md`.
2. Apply every Editor FIX row in the findings table with its fix text. Use the RESULT line of the 19.1b record for D-F5 (result A or result B text); under result A the D-F7 and SE-1 rows are met by the D-F5 sentence. Write the D-F2 wing nut value from the 19.1b record. You may change word order or a word in a fix text for plain order or STE; the claim, the numbers and the part names stay.
3. Place Tables 1, A1 and B1 from `step19_engineer_tables.md` on the lines after the Table 1, Table A1 and Table B1 comments (keep the comments). Cell text: STE fixes only; numbers and claims stay.
4. Echo search (A.4 step 6): search `report_draft_final.md` for every key phrase in findings section 2 "Echo search", in sections, captions, tables and appendices; fix every echo in the same pass; list each phrase with its hit lines.
5. Self-check (record command, exit, counts):
   - `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_final.md > research/quinn/cr_scratch/step19/step19_editor_locked_compare.txt` (exit 0, 51 of 51)
   - `python -X utf8 scripts/lockspans.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_editor_lockspans.md` (PASS 51)
   - `python -X utf8 research/quinn/cr_scratch/step15/check_copy_numbers.py report_draft_final.md report_outline.md research/quinn/cr_scratch/step19/step19_approved_numbers.md --out research/quinn/cr_scratch/step19/step19_editor_copy_numbers.txt` (FAIL 0)
   - `python -X utf8 scripts/check_plain_order.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_editor_check_plain_order.md` and `python -X utf8 scripts/check_ste.py report_draft_final.md --step 19 --project ste_project.json --report research/quinn/cr_scratch/step19/step19_editor_check_ste.md` (FLAG 0 outside locked text, or squawk rows)
   - `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_final.md > research/quinn/cr_scratch/step19/step19_editor_citation_watch.txt`

OUTPUT:
- `report_draft_final.md` (repo root).
- `research/quinn/cr_scratch/step19/step19_editor_revision_log.md`: one row per findings row you own (id, line, before, after); the RESULT used for D-F5; tables placed; echo search table; the list of every changed sentence and table (line, text) for 19.3; self-check run table; counts.

DONE WHEN: every Editor FIX row applied; tables placed; echo search done; locked compare exit 0 and lockspans PASS 51; numbers FAIL 0; plain order and check_ste FLAG 0 outside locked text except squawk rows; changed-sentence list written.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
