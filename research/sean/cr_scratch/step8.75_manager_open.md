# Step 8.75 Manager Open (sean): process repair (ruling 20)

Date: 2026-12-09. Step-open pull: orchestrator (DECLARED; not run here). Sources: CLAUDE.md; method/operational_guide.md A.3 to A.5, A.10, A.12 (Manager, Software Engineer, Engineer, Loftsman, Topologist, Designer, Fact-Checker); method/tdd_method.md; supplements/llm_plm_cad.md sections 2 to 5, 7; research/sean/gameplan.md (note from Quinn, rulings 1 to 20, Detail 8.6, 8.7, 8.75, 8.8, Design Notes 62, 63, Steps table); research/quinn/gameplan.md lines 19, 415 to 425, 773 to 777, 1069, 1071 (added 2026-12-09); step2_manager_open.md (format). Git not run (brief). Scratch root `D:/Unleashed Robotics/_scratch/cutjig/open4/m875/`; prompts in `prompts/`; generator `gen/gen_prompts.py`.

Numbers are MEASURED (read from a file or a run at this open), DERIVED (arithmetic on those) or DECLARED (Quinn, Sean, the brief).

## 0. Corrections to the brief and the gameplan

| # | Statement | Reading | Tag |
|---|---|---|---|
| C-1 | Detail 8.75 P-1: "A winget install puts FreeCAD in neither [folder]" | FreeCAD 1.1.4 is at `D:/Program Files (x86)/bin/freecadcmd.exe` (NSIS layout: `Uninstall-FreeCAD.exe`, `install.log`, `bin/`, no `FreeCAD 1.x` folder). `%LOCALAPPDATA%/Programs` holds no FreeCAD; `%LOCALAPPDATA%/Microsoft/WinGet/Packages` has none; `which freecadcmd` fails. The miss is real (both `_FC_CANDIDATES` absent; `freecadcmd_path()` returns None), the winget cause is not supported. The finder must scan every drive's `Program Files*` including the flat layout | MEASURED |
| C-2 | P-1: "no preflight_check" | `grep preflight build_parts/*.py` returns 0 hits | MEASURED |
| C-3 | P-1: "Step 7 had assembly FCStds" | `output/jig_assembly.FCStd`, `output/jig_assembly.step`, `parts_cache/assembly/pose_*.FCStd` exist (collet-family pose files). No Step 8 assembly: no `output/step8/*.FCStd` | MEASURED |
| C-4 | P-2: "workorder.md" as the plan's source | `workorder.md` is one paragraph (the product statement). The 31-row work order is `research/sean/cr_scratch/step8.4_engineer_work_order.md` (sections 1, 6, 7). Plan rows cite both | MEASURED |
| C-5 | P-2: "468 ids" and "eleven pytest files" | 11 files hold 322 `def test_` (82 in test_step8_parts.py, 87 in test_params_bom.py); parametrization gives the collected counts (468 for the step8 file per gameplan). The inventory (8.75.2) reports the collected total | MEASURED (defs), DECLARED (468) |
| C-6 | Brief: triage lands at `step8.8_test_triage.md` | Absent at open (`ls research/sean/cr_scratch/step8.8*` empty). Prompts tell the inventory agent to read it if present and not to wait | MEASURED |
| C-7 | Roster: "The Software Engineer reviews the plan" | The Software Engineer also writes it (gameplan Steps row). A writer's review of his own plan is not a review. 8.75.7 uses a fresh Software Engineer spawn in review mode plus The Fact-Checker for the source gate (A.3.2: she verifies "the test plan when no document is"). Gameplan line change G-1 | DECLARED (process) |
| C-8 | Quinn's 12.5 reads `release/*` at 9f00b2c as inputs | P-4 rewrites `assembly_order.md` and may touch the tables. Tables' numbers are held; Quinn is told at the 8.75 close which files changed (G-5) | DECLARED |

## 1. Scope, done criteria, TDD precondition

Findings that drive the sequence: five departures (Quinn's note), one system cause (a step-scoped contract each step, with no Manager bookend to catch it, and a finder that returned None so "not installed" was written without a folder list). Fixes go to the process: the finder raises with its search list; the plan is one document; bookends are a step duty; evidence lands in the repo. Special cause: C-1 only.

| Del. | Deliverable | Done when | TDD precondition (who writes it first) |
|---|---|---|---|
| P-1a | Finder fix and `preflight_check` in `build_parts/common.py` | F1 to F7 of `tests/test_freecad_finder.py` red at baseline, green after; finder returns the D: install with FREECADCMD unset and PATH stripped; a miss raises `FreeCADNotFound` listing folders | Engineer writes the test red first (8.75.1); SE review of the test at 8.75.7 |
| P-1b | One FCStd per part design in `parts_cache/step8/<part>.FCStd` (34 designs), PartDesign Body per instance, `preflight_check` before any rebuild; `step8lib` stays the helper | `tests/test_step8_fcstd_parity.py` green: volume and bbox within 0.1 % of `parts_cache/step8/<part>.json`, Body with feature tree, Part::Feature only for fastener_heads, fastener_heads_mov, motor_keepout | SE writes the parity test and controls red first (8.75.4). **Conversion acceptance waits for the P-2 plan (8.75.7 accepted)**; the builds do not |
| P-1c | `build_parts/step8_assemble.py` building `output/step8/jig_assembly.FCStd` (App::Link, placements checked against a ledger, poses load, start, capture_end, park, top_stop), STEP exported from it | Plan F rows green; Quinn can change one sketch dimension in one part and the next build's preflight reports the divergence and does not overwrite it (demonstrated on a copy) | Plan F rows (8.75.6) and a placement-audit test (LLM-PLM 7.5) first; Engineer builds after |
| P-1d | Cross-review of converted parts | Loftsman and Topologist sign: sketch planes, placement composition, mirrored instances (a/b/c), print-orientation frames; findings fixed | A.4 step 2 rule; after the pilot and again after all batches |
| P-2 | `research/sean/jig_test_plan.md`: one plan, sections Y G C S R P K T O F; every row traces to a primary source; every existing pytest and script id maps to a row or retires with a reason | SE-reviewed fresh, Fact-Checker source gate passed (A.10 item 2), NEW rows written and red on the current state, retire list in the file | Plan precedes everything that cites it |
| P-3 | Manager open (this file), close, accumulator entries for personas of 8.0 to 8.7 and 8.75 | `step8.75_manager_close.md` exists; each persona section of `accumulator.md` has a Cycle 8.x entry; header date moved | Manager close duty (A.5.2); digests by agents are inputs, the Manager checks them against the reports |
| P-4 | Shop release rewritten as a reader-facing deliverable: `release/assembly_order.md` (and the other tables where the plan rows find a gap) | Plan O and T rows green; comprehension rows green (banned-code test and cold-read test); `release_check.py` green; Designer and Fact-Checker Wave 2 findings fixed | **Both artifacts absent at open (MEASURED: no plan, no outline).** Order: plan O rows (8.75.6, 8.75.7) then the topic-sentence outline (8.75.13) then validation of the outline against the O rows by the SE (8.75.14), then the prose. No prose before 8.75.14 is signed |
| P-5 | Gate evidence in the repo | `results/step8_gate_evidence.json` and `step8.75_engineer_evidence.md`: every 8.6 and 8.7 gate claim has up to 5 summary lines, log path, sha256, repo artifact value, status | Zero control in the script (planted false claim reads NOT FOUND) |

Close conditions for the step (the Manager close checks each): P-1a to P-5 rows above; step close reports plan rows by ID; gameplan lines G-1 to G-6 applied by the orchestrator; no "FreeCAD is not installed" in any new report without a folder list.

## 2. Sequence

Owners are persona spawns, all on Sonnet (orchestrator Opus). Build agents that run FreeCAD more than 30 s run in the background (A.3.4). Waves: W1 spawns from this open; W1b after the named gate; W1c after the pilot is signed; W2 reviews.

| Sub-step | Owner | Inputs | Outputs | Runs with |
|---|---|---|---|---|
| **8.75.1** Finder fix and `preflight_check` (first; P-1a) | Engineer | `common.py` lines 20 to 36, LLM-PLM 5.2.1 | `common.py`, `tests/test_freecad_finder.py`, `step8.75_engineer_finder.md` | 8.75.2 to 8.75.5 (no shared files) |
| 8.75.2 Check inventory | Software Engineer | 11 pytest files, scripts, `step8.8_test_triage.md` if present | `step8.75_se_inventory.md` and `.json` | parallel with .1, .3, .4, .5 |
| 8.75.3a, 3b Plan drafts: A = Y G C S R; B = P K T O F | Software Engineer x2 | rulings, Details 8.6 to 8.75, work order, params, results, release | `step8.75_plan_a.md`, `step8.75_plan_b.md` | parallel with each other and .1, .2, .4, .5 |
| 8.75.4 Parity test, red first | Software Engineer | JSON records, LLM-PLM 2.4, 2.5, 7.1 | `tests/probes/probe_step8_fcstd.py`, `tests/test_step8_fcstd_parity.py`, `step8.75_se_parity_test.md` | parallel with .1, .2, .3, .5 |
| 8.75.5 Evidence into the repo (P-5) | Engineer | e867, e871 logs on D:, closes 8.6 and 8.7 | `results/step8_gate_evidence.json`, `step8.75_engineer_evidence.md` | parallel with the rest of W1 |
| **Gate W1** | orchestrator | the six W1 reports | accept or return each; .1 and .4 must be green-or-red as specified before .8 | |
| 8.75.6 Merge and map | Software Engineer | plan A, B, inventory, triage if present | `research/sean/jig_test_plan.md` with the id map and retire list | parallel with 8.75.8 |
| 8.75.7 Plan review | Software Engineer (fresh spawn, review mode), Fact-Checker (source gate, A.10 item 2) | `jig_test_plan.md`, primary sources | `step8.75_se_plan_review.md`, `step8.75_fact_checker_plan.md`; merge owner fixes | .7a and .7b parallel; **plan accepted here**; parallel with 8.75.8, .9 |
| 8.75.8 Pilot conversion, batch B0 | Engineer (background) | 8.75.1 green, parity test, `step8lib.py`, part modules | `build_parts/pd_<part>.py` x5, FCStds, `step8.75_engineer_pilot.md` fixing the Body-per-instance pattern, the helper in `step8lib`/`common`, a run-all script | parallel with .6, .7 |
| 8.75.9 Pilot cross-review | Loftsman, Topologist (parallel) | pilot FCStds, scripts, parity JSON | `step8.75_loftsman_pilot.md`, `step8.75_topologist_pilot.md`; pattern signed or fixed | after .8 |
| 8.75.10 NEW plan rows red first | Software Engineer | accepted plan, baseline | tests for every NEW row (comprehension banned-code test, release-structure checks, F rows not yet in .4); red log; plan Baseline column filled | after .7; parallel with .11 |
| 8.75.11 Conversion batches B1 to B7 (P-1b) | Engineer x7 (background, one FreeCAD process each) | signed pilot pattern | FCStds, `pd_<part>.py`, report per batch | after .9; B1 to B7 parallel; no shared files except `step8lib` read-only |
| 8.75.12 Assembly FCStd (P-1c) | Engineer (background) | all part FCStds, `assemble_lib.py` poses and ledger pattern, `results/probes/step8_sweep.json` | `build_parts/step8_assemble.py`, `output/step8/jig_assembly.FCStd`, STEP export, divergence demo on a copy | after .11 |
| 8.75.13 Release outline (P-4) | Engineer | plan O and T rows, `release/*.md`, `step8.7_engineer_release.md` | `step8.75_engineer_outline.md`: topic sentence per step group, per table | after .7; parallel with .10 to .12 |
| 8.75.14 Outline validation | Software Engineer | outline, O and T rows | `step8.75_se_outline_validation.md`: each O row passes or names the gap; sign or return | after .13 |
| 8.75.15 Release rewrite and writing wave | Engineer (copy, tables, `release_check.py`), Writer, then Editor (default order, A.3.3; the Editor may be dropped if time constrains) | signed outline, release | rewritten `release/*.md`, `release_check.py` | after .14 and .10 |
| 8.75.16 Conversion close | Engineer | .11, .12 outputs, plan F rows | parity and F rows green log; summary lines copied to the report | after .12 |
| **8.75.17 Wave 2** | **Loftsman + Topologist** on all converted parts and the assembly (cross-review, A.4 step 2): `step8.75_loftsman_convert.md`, `step8.75_topologist_convert.md`. **Designer + Fact-Checker** on the release: `step8.75_designer_release.md` (cold-read walk, poka-yoke, glossary), `step8.75_fact_checker_release.md` (every number and part name traced to params, STEP, bom_stock_allocation.md) | all above | four reports | two pairs in parallel; the Designer's visual gate on assembly renders needs an image-capable reviewer (A.3.1): Sean looks at the assembly pose renders at the gate, else "visual gate NOT RUN" |
| 8.75.18 Revision | Engineer, Software Engineer | Wave 2 reports | fixes; plan rows green; evidence lines refreshed (P-5) | |
| 8.75.19 Digests for the accumulator | Software Engineer or Engineer x2 (Sonnet, read-only) | `cr_scratch/step8.*`, `step_replan_manager_open.md` | `step8.75_digest_8.0_8.5.md`, `step8.75_digest_8.6_8.7.md`: per persona, accepted, modified, rejected, corrections, positions | any time after .5; parallel with the rest |
| 8.75.20 Manager close | Manager | all outputs, digests | `step8.75_manager_close.md`; accumulator entries 8.0 to 8.7 and 8.75 per persona; verdict | last |

Cross-review points: Loftsman + Topologist at 8.75.9 (pilot pattern, before it is copied 29 times) and 8.75.17 (all parts and assembly). Designer + Fact-Checker Wave 2 at 8.75.17 on the release. Plan: fresh SE + Fact-Checker at 8.75.7.

Conversion batches (34 designs from `output/step8/`; instance counts from the JSON records; one agent each; B1 to B7 run in parallel after the pilot):

| Batch | Parts (instances) | Source module |
|---|---|---|
| B0 pilot | washer (1), descent_pad (3), t_stem (1), t_crossbar (1), jackscrew (3) | washer.py, lift_stack.py, frame_t.py |
| B1 frame | column (3), rail (6), foot_saddle (3), t_joint (2), loadcell_box (1) | frame_upper.py, frame_t.py, stand.py |
| B2 lift machined | anchor_block (6), cleat_block (3), descent_arm (3), descent_post (3), loadcell_carrier (3), loadcell_seat (3) | lift_stack.py |
| B3 guide, motor, link | top_guide (3), liftmotor (3), roller_carrier (3), motor_keepout (3), link_pipe (6), link_socket (6) | lift_stack.py, stabilizer.py, link.py |
| B4 rings, brackets | drill_ring (1), stabilizer_ring (1), top_bracket (3), bottom_bracket (3) | ring.py, stabilizer.py, ring_brackets.py |
| B5 tower, tie, receiver | tower (3), tie_segment (9), stand_receiver (1) | tower.py, tie_ring.py, receiver.py |
| B6 core stand | holder (1), wingnut (1), collet (7) | holder.py, nut.py, collet_family.py |
| B7 proxies | fastener_heads (77), fastener_heads_mov (90) | step8_heads.py (Part::Feature compounds under LLM-PLM 2.5 case 1; no Body) |

Total 34 designs. Pilot parts exercise Pad, Pocket, Revolution, Hole, the 30-6060 profile sketch and a mirrored-instance part (foot_saddle goes to B1; the pilot's jackscrew and descent_pad cover repeated instances).

Pitfalls fed to the Engineer prompts at W1b: STEP bakes instance placement into the geometry (`export_part`), so Bodies carry absolute placement or the same transform, and parity reads the global Shape; face-index selectors break across topology changes (LLM-PLM 5.2.3); fillets before booleans; Part primitives are allowed only as tool shapes through `PartDesign::Boolean` (2.5 case 3), so each Body must show a feature tree.

## 3. Wave 1 prompts (written; `D:/Unleashed Robotics/_scratch/cutjig/open4/m875/prompts/`)

| File | Sub-step | Persona | Parallel |
|---|---|---|---|
| `w1_finder.txt` | 8.75.1 | Engineer | yes (touches `build_parts/common.py`, `tests/test_freecad_finder.py` only) |
| `w1_inventory.txt` | 8.75.2 | Software Engineer | yes (read-only) |
| `w1_plan_a.txt` | 8.75.3a | Software Engineer | yes (writes `step8.75_plan_a.md` only) |
| `w1_plan_b.txt` | 8.75.3b | Software Engineer | yes (writes `step8.75_plan_b.md` only) |
| `w1_parity.txt` | 8.75.4 | Software Engineer | yes (new files under `tests/`, `results/probes/`) |
| `w1_evidence.txt` | 8.75.5 | Engineer | yes (new `results/step8_gate_evidence.json`) |

All six run at once; `w1_finder` finishes first and is the first item accepted. Each prompt carries the roster anchors and the persona's accumulator section, the environment lines, "do not run git, do not commit", and a measurable done line. Engineer spawns with long runs go in background. Gate W1 releases 8.75.6 (needs inventory, plan A, plan B), 8.75.8 (needs .1 and .4), 8.75.19.

## 4. Context recipe rows (for the gameplan Context Recipes table) and gameplan line changes

Rows (Step | Agent | Files):

| Step | Agent | Files / Excerpts |
|---|---|---|
| 8.75.1 | The Engineer | build_parts/common.py lines 20 to 36, supplements/llm_plm_cad.md 5.2.1, method/tdd_method.md principle 9, step8.5_designer_exploratory_gate.md line 23 |
| 8.75.2, 8.75.3, 8.75.6 | The Software Engineer | this gameplan (rulings, Details 8.6 to 8.75, Echo Site Registry), method/tdd_method.md, operational guide A.10, step8.4_engineer_work_order.md, params.yaml, results/*.json, release/, tests/ (names and docstrings), step8.75_se_inventory.md, step8.8_test_triage.md |
| 8.75.4, 8.75.10 | The Software Engineer | jig_test_plan.md rows F, O, T; parts_cache/step8/*.json; tests/probes/probe_step8_parts.py, probe_lib.py; LLM-PLM 2.4, 2.5, 7.1 |
| 8.75.5 | The Engineer | closes 8.6 and 8.7 (step8.6.4_engineer_review_close.md, step8.6.6, step8.7_engineer_release.md), D: logs open4/e867, e871, results/*.json |
| 8.75.7 | The Software Engineer (fresh), The Fact-Checker | jig_test_plan.md, primary sources named in its Source column, tdd_method.md, operational guide A.10 |
| 8.75.8, 8.75.11, 8.75.12 | The Engineer | LLM-PLM 2.1 to 2.7, 5.2, 7.4, 7.5; parity test; step8lib.py and the part module; parts_cache/step8/<part>.json; assemble_lib.py; results/probes/step8_sweep.json |
| 8.75.9, 8.75.17 | The Loftsman, The Topologist | converted FCStds, `pd_*.py`, results/probes/step8_fcstd.json, output/step8/*.step, jig_assembly.FCStd, jig3d_start.step |
| 8.75.13 to 8.75.15 | The Engineer, The Software Engineer, The Writer, The Editor | jig_test_plan.md rows O and T, release/*.md, release_check.py, step8.7_engineer_release.md, supplements/writing-guides/*, signs_of_ai_writing.md (Editor) |
| 8.75.17 | The Designer, The Fact-Checker | rewritten release/, jig_test_plan.md, params.yaml, bom_stock_allocation.md, STEP/FCStd |
| 8.75.19, 8.75.20 | The Manager | this file, all step8.75_* reports, step8.* reports, research/sean/accumulator.md |

Gameplan lines to change (orchestrator applies; Old text as it stands):

1. Steps row 8.75, "Assigned To".
```
Old: The Manager (open, close, accumulator 8.0 to 8.7), The Software Engineer (test plan, review), The Engineer (FCStd conversion, assembly), The Loftsman and The Topologist (conversion cross-review), The Designer and The Fact-Checker (Wave 2 on the release), Sean (gate)
New: The Manager (open, close, accumulator 8.0 to 8.7), The Software Engineer (test plan, parity test, outline validation; a fresh spawn reviews the plan), The Fact-Checker (plan source gate, release Wave 2), The Engineer (finder, FCStd conversion, assembly, release copy), The Writer and The Editor (release writing wave), The Loftsman and The Topologist (pilot and conversion cross-review), The Designer (Wave 2 on the release), Sean (gate)
```
2. Detail 8.75 P-1 "Likely root cause" bullet, one sentence.
```
Old: A winget install puts FreeCAD in neither and does not add it to PATH.
New: Measured 2026-12-09: FreeCAD 1.1.4 is at D:/Program Files (x86)/bin/freecadcmd.exe (flat install layout, not on PATH); neither candidate matches it.
```
3. Detail 8.75 P-1 finder bullet.
```
Old: ...and the winget and Program Files install folders for any FreeCAD 1.x;
New: ...and the winget and Program Files install folders for any FreeCAD 1.x, on every drive, including the flat "Program Files*/bin" layout;
```
4. Document Structure and the first line of Detail 8.7.
```
Old: No prose document in Steps 8.6 to 8.8. The 8.7 shop release is tables plus a script check; the TDD stages for it are the red-first release check (8.7.1) and the tables (8.7.2).
New: No prose document in Steps 8.6 and 8.7. Step 8.75 (ruling 20) puts the shop release's assembly order under TDD: plan rows O and T in research/sean/jig_test_plan.md, a validated outline, then the prose; release_check.py stays as the scripted subset.
Old: Tables plus one script check; no prose and no TDD writing stages.
New: Tables plus one script check (8.7). The assembly order is rewritten under TDD in Step 8.75 P-4 (ruling 20).
```
5. Detail 8.75 Gate line.
```
Old: **Gate:** Sean, with a one-line note to Quinn's gameplan when 8.75 closes.
New: **Gate:** Sean, with a one-line note to Quinn's gameplan when 8.75 closes, naming the release files changed (Quinn's Step 12.5 reads release/ at 9f00b2c) and the FCStd paths.
```
6. Context Recipes table: add the rows in this section; Progress Log: one row `8.75 open | 2026-12-09 | Manager open step8.75_manager_open.md; W1 six spawns; C-1 finder cause is a non-PATH D: install, not winget.` Execution-order line needs no change.

Line numbers 1 to 6 are G-1 to G-6 in section 0.

## 5. Wave 2 (added 2026-12-09 after Wave 1, pushed at 90997cd)

Wave 1 reading (from the reports): finder and preflight_check 27 green; parity test 1398 red / 14 green with controls that default to a D: folder (P-5 defect); inventory 1260 ids, 497 retire candidates (113 value pins are a judgment call); plan A 70 rows, plan B 87 rows; triage 79 reds (A 8, B 1, C 57, D 8, E 5); Sean's DN 63 (m): D-1 holder collar.od 152.4 to 181.3176, D-2 collets to the params rule.

Decision: **8.75.8 (pilot) starts before 8.75.7 accepts the plan.** The parity test and the finder exist; conversion adds no requirement; the plan's F rows gate conversion *acceptance* (section 1, P-1b), not the builds. Risk: a plan row that changes the parity rule invalidates pilot output; accepted, since the 0.1 % rule is in the gameplan. Holder is in the pilot at its current collar so parity against the existing JSON holds. D-1 (collar.od 181.3176, holder rebuild, test_A1 rewrite) is 8.75.8b, after the pilot pattern is signed (8.75.9); D-2 (collet rule, 7 collets, print plan) is part of batch B6 as change-then-convert: regenerate by the params rule through the existing builder, refresh the JSON, then convert. B6 loses the holder (now in B0): B6 = wingnut (1), collet (7). Batch totals stay 34 designs: B0 = washer, descent_pad, t_stem, t_crossbar, jackscrew, holder.

Build defects (sweep omits anchor_block, liftmotor, top_guide, jackscrew, tower; no capture-lift rating record; N5 on the retired F_stall, 1852.90 against 1832.43; drill ring bbox 493.8 x 492.0 against OD 460; stale Echo rows; capture margin 0.00; tower bbox margin 0) are Engineer build work (8.75.6b), run beside the merge. Geometry or DECLARED-value changes from items 4 to 6 go to Sean as questions. Batches B4 (drill_ring) and B5 (tower) wait for 8.75.6b so their JSON records are final before conversion.

| File (prompts/) | Sub-step | Persona | Writes | Parallel |
|---|---|---|---|---|
| `w2_merge.txt` | 8.75.6 | Software Engineer | `research/sean/jig_test_plan.md`, `step8.75_se_idmap.json`, `step8.75_se_merge.md` | yes |
| `w2_parity_fix.txt` | 8.75.4b | Software Engineer | `tests/probes/make_step8_fcstd_controls.py`, `tests/test_step8_fcstd_parity.py` | yes |
| `w2_pilot.txt` | 8.75.8 | Engineer (background) | `build_parts/step8pd.py`, `pd_*.py`, `step8_pd_build.py`, 6 FCStds | yes |
| `w2_defects.txt` | 8.75.6b | Engineer (background) | sweep probe, `step8_ratings.py`, `params.yaml` (N5), results JSON | yes |
| `w2_digest_a.txt`, `w2_digest_b.txt` | 8.75.19 | Manager (digest mode) | `step8.75_digest_*.md` | yes |

File overlap check: pilot touches new files and `results/probes/step8_fcstd.json`; parity_fix keeps the probe CLI; defects forbids regeneration of the six pilot parts; merge and digests write only their own reports. Next prompts, at their turn: 8.75.7 reviews (after merge), 8.75.9 pilot cross-review (after pilot), 8.75.8b (D-1), B1 to B7, 8.75.10 NEW-rows red.

## 6. Wave 3 (added 2026-12-09 after Wave 2, pushed at 3538030)

Wave 2 reading: plan 171 rows, 1260 ids mapped (keep 796, retire 377, rewrite 6, review 81); merge finding: about 239 keep ids read the 2026-11-24 caches (L 32 collet, Step 3 receiver); T-039, T-047, T-050 mapped retire against the triage's keep; G-27 open on a 1.2 mm top wall at d100 under the D-2 rule. Pilot: six FCStds, parity green, one Body per instance, preflight demo captured; the 30-6060 section is a 412-edge undimensioned transcription. Defects: sweep now covers the five parts and shows 36 pairs under g_min 10; capture_lift_motor is a NAMED_EXCEPTION at SF 1.183; N5 1832.41 live with four descendants still 1852.90-based (test_P10 red); the drill ring bbox is the three lobes to r 262 and 265.04; 17 stale registry rows; tower 300.0; capture 500.00 with the lift block 5.00 under the rail top at top_stop. Five Sean questions are open (anchor gap S-1, jackscrew gaps S-2, capture margin S-3, tower height S-4, N5 re-roll S-5). Prompts do not depend on them; outputs touching one carry [PENDING S-n].

| File (prompts/) | Sub-step | Persona | Writes | Parallel |
|---|---|---|---|---|
| `w3_plan_review_se.txt` | 8.75.7a | Software Engineer (fresh, review mode) | `step8.75_se_plan_review.md` | yes |
| `w3_plan_factcheck.txt` | 8.75.7b | Fact-Checker (source gate) | `step8.75_fact_checker_plan.md`, `.json` | yes |
| `w3_pilot_loftsman.txt` | 8.75.9 | Loftsman | `step8.75_loftsman_pilot.md` | yes |
| `w3_pilot_topologist.txt` | 8.75.9 | Topologist | `step8.75_topologist_pilot.md` | yes |
| `w3_holder_d1.txt` | 8.75.8b | Engineer | `params.yaml` (collar.od), `tests/test_assembly.py` (test_A1), holder STEP, JSON, FCStd, print results, release numeric cells, `step8.75_engineer_holder_d1.md` | yes |
| `w3_outline.txt` | 8.75.13 | Engineer | `step8.75_engineer_outline.md` | yes |

Decisions:
- All six run at once. Files do not overlap: only `w3_holder_d1` edits repo files; the two cross-reviewers copy the six pilot FCStds into scratch first because the holder FCStd is rebuilt during their review (they review the current-collar holder and say so); the two plan reviewers and the outline write only their reports.
- D-1 runs beside the pilot cross-review. If the pattern comes back with fixes, `pd_holder.py` changes again (one script); the rebuild needs STEP8_PD_REBUILD=1 for the holder only, authorized by DN 63 (m) and logged in its report. `rerun_d1.sh` lets the print-plan refresh be repeated after S-4 or S-5.
- The outline starts now. It rests on plan rows O and T that the reviews may amend; the cost of a rework is one outline line. Pending Sean answers are tagged and carry no numbers. Validation (8.75.14) waits for the plan's acceptance (8.75.7) and then signs the outline.
- Plan acceptance (8.75.7) needs both 8.75.7a and 8.75.7b, then fixes by the merge owner. 8.75.10 (NEW rows red) and the conversion batches B1 to B3, B6 to B7 follow the pilot sign-off; B4 and B5 wait for S-1 to S-4 (ring and tower records).
- 8.75.7b counts as the A.10 item 2 gate; "SOURCE GATE PASSED" is a close condition for the plan.

## 7. Wave 4 (added 2026-12-09 after Wave 3)

Wave 3 reading: plan review ACCEPT WITH FIXES (21 FIX); source gate FAILED (35 defects); both pilot reviews PATTERN SIGNED WITH FIXES (5 each: preflight blind to reversed pads, rotated bodies, flipped notches, deleted holes, offset shifts; FP-9 xor, COM, bbox-min, ParamsSha256; 30-6060 section frozen with Block constraints; true R 2.0 arcs, +0.0044 % volume; batched solves; named cone_alpha; jackscrew axis token); outline 101 lines, OPEN-1 to OPEN-7. Sean's DN 63 (n), (o): named exceptions S-1 and S-2, tower skirt 17.5, N5 re-roll, capture margin 5 by lowering the anchor stack 5, lift rails up 5, OPEN-1 and OPEN-2 ruled; OPEN-3 to OPEN-7 go to the Designer and Writer.

Editing-rights rule: the D-1 agent (w3_holder_d1 plus its S-5, S-3, S-1/S-2 addendum and one print-plan rerun) is the sole editor of `params.yaml`, the sweep record and the print plan until it hands back; then the S-4 apply is. Every Wave 4 file set is disjoint from those and from each other.

| File (prompts/) | Sub-step | Persona | File set | Starts |
|---|---|---|---|---|
| `w4_plan_revise.txt` | 8.75.7c | Software Engineer | `jig_test_plan.md`, `step8.75_se_idmap.json`, `step8.75_se_plan_revision.md` | now |
| `w4_preflight_fix.txt` | 8.75.8c | Engineer | `common.py`, `step8pd.py`, parity probe and test, five pilot FCStds, `t_stem`/`t_crossbar` STEP and JSON (holder in phase 2) | now |
| `w4_assembly.txt` | 8.75.12 | Engineer | `step8_assemble.py`, assembly probe and test (partial run in scratch) | now |
| `w4_plan_recheck_se.txt`, `w4_plan_recheck_fc.txt` | 8.75.7d, 7e | Software Engineer (fresh), Fact-Checker | their own reports | after `w4_plan_revise`; parallel with each other |
| `w4_outline_validation.txt` | 8.75.14 | Software Engineer | its own report | after `w4_plan_revise`; parallel with the rechecks |
| `w4_b1a.txt` foot_saddle, t_joint, loadcell_box | 8.75.11 | Engineer | `pd_*` of its parts, own FCStds, own report | after `w4_preflight_fix` phase 1 |
| `w4_b2a.txt` cleat_block, descent_arm, descent_post, loadcell_seat | 8.75.11 | Engineer | same | same |
| `w4_b3a.txt` roller_carrier, link_pipe, link_socket | 8.75.11 | Engineer | same | same |
| `w4_b4.txt` drill_ring, stabilizer_ring, top_bracket, bottom_bracket | 8.75.11 | Engineer | same | same |
| `w4_b5a.txt` stand_receiver, wingnut | 8.75.11 | Engineer | same | same |
| `w4_s4_apply.txt` | 8.75.6c | Engineer | `params.yaml`, `test_step8_parts.py` pins, frame_upper/lift_stack/tower/ratings code, STEP and JSON of moved parts, sweep, print plan, jackscrew FCStd | after D-1 hands back AND `preflight_fix` phase 1 (true arcs in `common.py`) |

Batches stay disjoint: each writes only its own `pd_<part>.py`, its own `step8pd_ext_<tag>.py`, its own FCStds and report; probes go to a per-agent file (`STEP8_FCSTD_OUT`, read back by the parity test through `STEP8_FCSTD_PROBE`, added in 8.75.8c). The authoritative repo probe run is made once at the conversion close.

Batch map (34 designs; B0 is done):
- Now, under the fixed pattern: B1a (3 designs), B2a (4), B3a (3), B4 (4), B5a (2) = 16 designs.
- Wait for the S-4 apply (anchor stack, rails, tower, bar move): B1b column, rail; B2b anchor_block, loadcell_carrier; B3b top_guide, liftmotor, motor_keepout; B5b tower, tie_segment; B7 fastener_heads, fastener_heads_mov (proxies follow every moved part, so last). Prompts at their turn.
- Wait for D-2: B6 collet (7 instances): regenerate the 7 collets by the params rule through the existing builder (print plan again: after the S-4 apply hands back the print plan), refresh JSON, then convert. G-27 (six of seven sizes at a 1.2 top wall, knife-edge) needs Sean's minimum first; one line to Sean.
- Check: 6 (B0) + 16 + 12 (column, rail, anchor_block, loadcell_carrier, top_guide, liftmotor, motor_keepout, tower, tie_segment, fastener_heads, fastener_heads_mov, and collet is 1) = 6 + 16 + 11 + 1 = 34.

Assembly (8.75.12): the script and tests start now against the six pilot FCStds in a scratch partial run; the full run writes `output/step8/jig_assembly.FCStd` and the STEP at the conversion close (8.75.16), when all 34 designs have FCStds.

Release rewrite (8.75.15): NOT ready. It waits on (1) plan acceptance (8.75.7d and 7e), (2) outline validation SIGNED (8.75.14), (3) the S-4 apply's final numbers (capture 505.00, rail-end gap 10.00, tower 299.0, N5 1832.41, print plan total) so the tables are written once, (4) the Designer and Writer rulings on OPEN-3 to OPEN-7 (the load pose L2 at +125, the glossary terms trestles and tommy bar, mesh and hood, the cable route). Prompts for the Writer, Editor, Designer and Fact-Checker Wave 2 are written when 8.75.14 is signed. Quinn's Step 12.5 reads the 9f00b2c tables; send him the list of changed release files at the close.

Order of spawn: now `w4_plan_revise`, `w4_preflight_fix`, `w4_assembly`; then on the sentinels above the three rechecks and validation, the five batches, the S-4 apply.
