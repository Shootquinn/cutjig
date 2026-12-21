# Step 19 Manager index: prompts, run order, routing

Date 2026-12-21. Findings and squawk rulings: `research/quinn/cr_scratch/step19/step19_manager_findings.md` (27 rows: FIX 19, ruling 4 rows 2, LOCKED 3, REJECT 3; squawks 4 concurred; `ste_project.json` 231 to 235; check_ste on `report_draft_editor.md` FLAG 0 outside locked text, `step19/step19_manager_check_ste_after_ruling.md`).

## 1. Items for the Orchestrator before 19.1b spawns

- P1. Findings rows D-F3 and SE-6 are REJECT: their fix texts restate Quinn's cut P5.19, P5.7 and P5.12 (`step15/step15_cut_ids_exclusion.md`). Ruling 4 still has 19.1b record the iris position; no report sentence uses it.
- P2. Ruling 3 N1 edit: `release/bom.md` line 81 and `release/cut_list.md` line 17 go to 732.41; `release/gen_release.py` lines 407 and 488 regenerate 736.91 from `params.yaml` line 898 (12.8 spigot ruling, Quinn 2026-12-15). The standing rule (Quinn 2026-12-16) is no release or model change to match the QMOD unless Quinn asks; his 2026-12-18 ruling names the report's length. The 19.1b prompt executes ruling 3 as written and leaves `params.yaml` and the generator alone; G6 puts the conflict on the Step 20 list. Strike the N1 edit from the 19.1b prompt (TASK 2, first bullet) if you reverse it.

## 2. Prompts and run order

All prompt files in `research/quinn/cr_scratch/step19/`.

| Order | Sub | Owner | Prompt | Spawn | Starts when |
|---|---|---|---|---|---|
| 1 | 19.1b | The Engineer | `step19_prompt_engineer_qmod_release.md` | background (FreeCAD import) | now |
| 2 | ruling | Orchestrator | rows in `step19/step19_ste_squawks.md`, if 19.1b wrote any; rule each (concur or approved alternative) and add concurred words to `ste_project.json`, or spawn the Manager for it | foreground | 19.1b done |
| 3 | 19.2 | The Editor | `step19_prompt_editor_revision.md` | foreground or background | 19.1b done and step 2 clear |
| 4 | 19.3a, 19.3b | The Engineer; The Fact-Checker (parallel) | `step19_prompt_engineer_close_checks.md`; `step19_prompt_fact_checker_changed.md` | foreground or background | 19.2 done |
| 4b | 19.3 fix | The Editor | `step19_prompt_editor_fix_round.md` with CONTEXT 1 = `step19_engineer_close_checks.md` and `step19_factcheck_changed.md`; then rerun 19.3a and 19.3b with `_fix` names | foreground or background | only if 19.3 lists an Editor row |
| 5 | 19.4 | The Engineer | `step19_prompt_engineer_build.md` | background (FreeCAD, DOCX, PDF) | 19.3 in pass state |
| 6 | 19.5, 19.6a, 19.6b | The Software Engineer; The Designer (image-capable model); The Fact-Checker (parallel) | `step19_prompt_software_engineer_final_run.md`; `step19_prompt_designer_echo_audit.md`; `step19_prompt_fact_checker_figures.md` | foreground or background | 19.4 done |
| 7 | 19.7a | Cold reader x 3 (fresh agents, parallel) | `step19_prompt_cold_reader_wd_c1.md`, spawn lines a, b, c from its table | foreground or background | 19.5 done (inputs written) |
| 8 | 19.7b | The Software Engineer | `step19_prompt_software_engineer_wd_c1_score.md` | foreground | three 19.7a outputs exist |
| 9 | 19.8 | The Editor; The Engineer rebuild | `step19_prompt_editor_fix_round.md`; respawn `step19_prompt_engineer_build.md` with `_r2` names | as in the prompt | only if 19.5 to 19.7b list a failure; one round, then the Orchestrator rules |
| 10 | Step 20 | The Manager | close brief (Orchestrator) | foreground | Step 19 outputs exist |

Merged against the Step 16 open: 19.1b is new (ruling 4 QMOD read plus ruling 3 release fixes and the three tables, so 19.3 checks see the tables before the build); 19.6 splits into 19.6a (Designer) and 19.6b (Fact-Checker re-check of Figures A1 and B1, which exist only after 19.4); 19.7 splits into the reads (19.7a) and the scoring (19.7b).

## 3. Routing (exact gameplan text)

| # | Item | To | Gameplan line | Exact text |
|---|---|---|---|---|
| G1 | Systems Engineer fact additions to the gearbox ratio entry (ruling 1) | Quinn, Step 20 list | Detail 15 to 20, step line 20: append after "...(Designer 18.1 F1)." | "Systems Engineer 18.3 facts for the same entry: the iris bevel drives the sun shaft through 6 D4 dowels, the iris flange, a D3 cross pin and a 16 A/F hex rod; both suns are one part (TB-18); the input spider (TB-15) has no fastener to the output stage, the inner barrel or the rod and carries the upper sun bushing (TB-22); only the output spider (TB-34) is joined to the inner barrel (`release/topend/bom.md` lines 22, 25, 26, 40, 41, 42, 59; `release/topend/assembly_order.md` lines 15, 25)." |
| G2 | Step 19 prompts and order | every Step 19 spawn | Detail 15 to 20, step line 19: append | "Step 19 prompts and order (19.1 Manager, `research/quinn/cr_scratch/step19/step19_manager_index.md`): 19.1b Engineer `step19_prompt_engineer_qmod_release.md` (background; QMOD read for SE-1, SE-6, wing nut; release fixes N1, N2, SE-9; Tables 1, A1, B1; number addendum); Orchestrator rules any `step19_ste_squawks.md` row; 19.2 Editor `step19_prompt_editor_revision.md` (`report_draft_final.md`); 19.3a Engineer `step19_prompt_engineer_close_checks.md` and 19.3b Fact-Checker `step19_prompt_fact_checker_changed.md` in parallel; 19.4 Engineer `step19_prompt_engineer_build.md` (background); 19.5 Software Engineer `step19_prompt_software_engineer_final_run.md`, 19.6a Designer `step19_prompt_designer_echo_audit.md` (image-capable) and 19.6b Fact-Checker `step19_prompt_fact_checker_figures.md` in parallel; 19.7a three fresh cold readers `step19_prompt_cold_reader_wd_c1.md`; 19.7b Software Engineer `step19_prompt_software_engineer_wd_c1_score.md`; 19.8 Editor `step19_prompt_editor_fix_round.md` and Engineer rebuild only on a failure, one round." |
| G3 | Stale echo-audit wording | Designer 19.6a | Detail 15 to 20, step line 19: replace "echo audit against the registry" | "echo audit against the 18.1 CS-01 table (A.16; the Echo Site Registry rows are pre-retirement, R5)" |
| G4 | No rotary mount in the QMOD (only on 19.1b RESULT B) | Quinn, Step 20 list | Detail 15 to 20, step line 20: append | "Step 20 gate list also carries the load-cell reaction path (Systems Engineer 18.3 SE-1, Designer F7): the QMOD read at 19.1b found no rotary mount under the collet holder; release records saddle the collet holder to the stem (`release/assembly_order.md` line 111); locked L37 and Appendix B describe a load cell on a 50 mm arm under the core holder; the report text stands as written (Orchestrator ruling 4)." |
| G5 | Release lacks the QMOD rotary mount (only on 19.1b RESULT A) | Quinn, Step 20 list | Detail 15 to 20, step line 20: append | "Step 20 gate list also carries the core holder rotary mount: the QMOD has it (19.1b record); `release/bom.md` and `release/print_list.md` list no rotary mount, 50 mm arm or load-cell attachment, and `release/assembly_order.md` line 111 saddles the collet holder to the stem. Release files follow the QMOD only on Quinn's request." |
| G6 | Inner-barrel saw length (findings P2) | Quinn, Step 20 list | Detail 15 to 20, step line 20: append | "Step 20 gate list also carries the inner-barrel saw length: `release/bom.md` and `release/cut_list.md` now give 732.41 mm (QMOD; Quinn 2026-12-18 ruling on the report length; Orchestrator ruling 3 at 19.1); `params.yaml` `te_barrel.in` and `release/gen_release.py` still give 736.91 mm from the 12.8 spigot ruling (Quinn 2026-12-15), and a release regenerate restores 736.91. One value to confirm before the tube is cut." |
| G7 | Review prompts and the cut list (findings section 5) | Manager, Step 20 close | Detail 15 to 20, step line 20: append | "Step 20 Manager close records the 19.1 common cause: Step 18 review prompts invited fix text without the cut-sentence exclusion list or the QMOD FRAME note; 3 of 27 rows (D-F3, SE-6, SE-8 corner text) proposed cut or superseded detail. A review prompt that asks for fix text names `step15/step15_cut_ids_exclusion.md` and the QMOD note as limits." |
| G8 | Step 19 recipes | Step 19 spawns | Context Recipes, rows "19 / The Engineer" and "19 / The Software Engineer": replace both with | "| 19 | All Step 19 personas | the prompt file named in Detail 15 to 20 line 19 (19.1 index `research/quinn/cr_scratch/step19/step19_manager_index.md`); each prompt names every input by path |" |
| G9 | Current step line | Orchestrator | Current step line: replace the 19.1 RUNNING text | "Step 19.1 Manager DONE (`step19/step19_manager_findings.md`, index `step19/step19_manager_index.md`): 27 rows (FIX 19, ruling 4 rows 2, LOCKED 3, REJECT 3); squawks top guide, shaft collar, rotary mount, switch concurred, `ste_project.json` 235. Next: 19.1b Engineer (background) from `step19/step19_prompt_engineer_qmod_release.md`; then the order in the index section 2. Resume after compaction: run the first sub-step in the index whose output file does not exist." |

Check at the first sub-step that reads each item: G2, G3, G8 at 19.1b and 19.6a; G1, G4 to G7 at Step 20.

SIGNED, The Manager, 2026-12-21.
