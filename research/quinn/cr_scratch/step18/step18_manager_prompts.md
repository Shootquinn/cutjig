# Step 18.0 Manager: Step 18 spawn prompts, run order, routing

Date 2026-12-21. Brief `step18/step18_prompt_manager_prompts.md` (38e6625). Cycle open `step16/step16_manager_open.md` sections 4 and 7. Paths are relative to `research/quinn/cr_scratch/` unless they start at the repo root.

## 1. Prompts

| Sub | Persona | Prompt | Writes | Spawn |
|---|---|---|---|---|
| 18.0b | The Engineer | `step18/step18_prompt_engineer_diff.md` | `step18/step18_diff_copy_to_editor.md` (run record, diff table, Fact-Checker copy run); `step18/step18_factcheck_input.md`; scripts `step18/diff_copy_to_editor.py`, `step18/make_factcheck_input.py`; fixtures `step18/controls/` | foreground or background; scripts under 30 s |
| 18.1 | The Designer | `step18/step18_prompt_designer.md` | `step18/step18_designer.md` | foreground or background; text-only, visual gate NOT RUN (Figure 1 is rendered at 19.4) |
| 18.2 | The Fact-Checker | `step18/step18_prompt_fact_checker.md` | `step18/step18_factcheck_triage.md`, `step18/step18_factcheck.md`; source copies `step18/sources/` | foreground or background; needs web fetch for four named documents |
| 18.3 | The Systems Engineer | `step18/step18_prompt_systems_engineer.md` | `step18/step18_systems.md`, `step18/step18_systems_check_ste_report_draft_editor.md`, `step18/step18_ste_squawks.md` | foreground or background; check_ste under 1 s |

Every reviewer returns findings as rows `# | line | sentence | finding | source | proposed fix | owner`, line = line of `report_draft_editor.md`. Every prompt carries the Quinn rulings: locked text never edited, a locked-text row survives only with a false fact and its source; no thesis purpose or length rows; F1 already on the Step 20 list; HOLD/CARRY/CONTAIN/SUPPORT ban for spatial relations; a fix that adds a term carries its squawk row; bought parts interface only; cores out; no out-of-scope lists; four References entries.

## 2. Run order

1. 17.8 done: `step17/step17_engineer_final_checks.md` exists with locked compare and lockspans 51 of 51.
2. 18.0b Engineer (diff and Fact-Checker copy).
3. 18.1 Designer and 18.2 Fact-Checker in parallel, after 18.0b.
4. 18.3 Systems Engineer after both 18.1 and 18.2 (reads their rows to avoid duplicates).
5. 19.1 Manager: finding-owner table and squawk rulings from the four outputs and `step18/step18_ste_squawks.md`.

## 3. Problems found

- P1. The four cited documents are not on disk. Glob 2026-12-21: no HX711, DM556, INA228 or Prusa file in the repo, and no summary of any of them in `context/literature/`. The Step 21 Fact-Checker read session-scratchpad copies that were not committed (`step21_fact_checker_review.md` lines 6 to 8). The cycle open (section 4, 18.2) assumed "the four cited external documents on disk (paths from a Glob)". The 18.2 prompt authorizes four named fetches into `step18/sources/` and no other web page. The Orchestrator decides whether `step18/sources/` (vendor PDFs and one page copy) is committed. Routed RT1.
- P2. Context Recipes row 18, The Fact-Checker, still reads "triage pass: full report plaintext with its References section". Detail 15 to 20 line 18 (R4) and A.3.2 give her the copy with locked spans stripped. The 18.2 prompt follows line 18. Routed RT2.
- P3. Context Recipes row 18, The Systems Engineer, names "QMOD" and "step 12.x records" without paths; the QMOD is a 143 MB STEP in a zip. The 18.3 prompt names the files and does not extract the QMOD; a QMOD-only question is a row for the Orchestrator. Routed RT3.
- P4. The Fact-Checker copy is a new Engineer output that no gameplan line names. Routed RT1.

R4, R5 and R6 from the cycle open are present in the gameplan (Detail 15 to 20 line 18; Echo Site Registry first line; Context Recipes row 18, The Designer). R7 is present in line 19.

## 4. Routing

The Orchestrator adds each text below to the gameplan line named.

| # | Item | To | Gameplan line | Exact text |
|---|---|---|---|---|
| RT1 | Step 18 prompts, Fact-Checker copy, source fetch | Engineer, Fact-Checker, Designer, Systems Engineer | Detail 15 to 20, step line 18 (append) | "Prompts and index in `research/quinn/cr_scratch/step18/` (index `step18_manager_prompts.md`): 18.0b Engineer `step18_prompt_engineer_diff.md` writes the diff and the Fact-Checker copy `step18/step18_factcheck_input.md` (`step18/make_factcheck_input.py`, locked spans stripped except References L48 to L51, each line tagged with its `report_draft_editor.md` line); 18.1 Designer `step18_prompt_designer.md`; 18.2 Fact-Checker `step18_prompt_fact_checker.md`; 18.3 Systems Engineer `step18_prompt_systems_engineer.md`. The four cited documents are not on disk and have no `context/literature/` summary (Glob 2026-12-21); the 18.2 Fact-Checker fetches exactly these four into `research/quinn/cr_scratch/step18/sources/` (INA228 data sheet from ti.com, HX711 data sheet from the SparkFun mirror, Leadshine DM556 manual Version 1.0, the Prusa URL in L50) and reads no other web page." |
| RT2 | Fact-Checker recipe matches line 18 | Fact-Checker | Context Recipes row 18, The Fact-Checker: replace "triage pass: full report plaintext with its References section" | "triage pass: `step18/step18_factcheck_input.md` (reader text of `report_draft_editor.md` with locked spans stripped, plus the References section, Quinn's L48 to L51; Engineer, 18.0b)" |
| RT3 | Systems Engineer recipe with named files | Systems Engineer | Context Recipes row 18, The Systems Engineer: replace "report, ASSEMBLY.md, QMOD, release/, step 12.x records, ste_project.json" | "`report_draft_editor.md`, `step18/step18_diff_copy_to_editor.md`, `step18/step18_designer.md`, `step18/step18_factcheck.md`, ASSEMBLY.md, release/bom.md, release/topend/bom.md, release/assembly_order.md, release/topend/assembly_order.md, release/electrical.md, release/instrumentation_plan.md, `step12.8_planet_retention_diagram.md`, ste_project.json; the QMOD zip is not extracted (a QMOD-only question is a row for the Orchestrator)" |

RT1 to RT3 are checked at 18.0b (RT1) and at the 18.2 and 18.3 spawns (RT2, RT3).
