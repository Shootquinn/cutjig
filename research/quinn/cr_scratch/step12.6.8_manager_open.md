# Step 12.6.8 Check run and close: Manager open

The Manager, 2026-12-13. Authority: gameplan 12.6.8 entry (line 558); line 19 from "12.6.7 CLOSED READY"; 12.6.7 close (`step12.6.7_manager_close.md`). Quinn's go given 2026-12-13. CAD active (LLM-PLM), TDD active. Tags: MEASURED (read from a file or a run), DERIVED, DECLARED.

## Corrections to the brief

1. TE-B4 is green now (MEASURED, baseline below). The 12.6.6a integration rerun of Sean's probe per part (`run_fcstd_per_part.py`, 2026-12-12 01:07 to 02:17) wrote the FP-7 `shells` fields (`sun_record.py` and the reused-part rerun). TE-B4 needs no fix; P1 below still reruns for freshness.
2. TE-B11 is red on four builders, not on pd_te_backcap.py alone (MEASURED): pd_te_backcap.py and pd_te_psru_housing.py `main()` never calls preflight_check; pd_te_drill_flange_6a.py and pd_te_spider_out_6a.py have no `main()` (additive passes called from the parent builder's `main()` through `apply_6a`, runnable alone through their `__main__` block). The params-slice half of TE-B11 passes.
3. TE-B10 is red and the entry does not name it (MEASURED): FP-9 centre of mass FCStd against STEP, te_backcap 0.001037 mm, te_drill_flange 0.00101 mm, limit 0.001 (Sean's POS_TOL; these two parts are outside STEP_INVARIANT_PARTS, whose limit is 0.005). Both are 12.6.6a style-pass parts, STEP written at build (te_backcap 12-12 00:03, te_drill_flange 12-11 23:58), probed 12-12 02:15. It went unseen because the 12.6.6a and 12.6.7 closes ran markers s1, s2, s4, s6, s6a, s7 and deselected s3, s5, s8 (31 tests, MEASURED). Process point: a close that deselects a marker does not prove that marker green; 12.6.8's full run is the guard.
4. "63 green" is stale. tests/test_topend.py collects 154 tests: 66 TE tests and 88 `ctrl_` controls (MEASURED, grep and pytest). 63 TE at 12.6.1, minus TE-K1 to K5 (retired 12.6.6a with their 9 controls when the clash sweep was cancelled), plus TE-6A1 to 6A8 = 66 (DERIVED). Done reads: 154 passed, 0 failed, 0 skipped. The file docstring still says 63; no edit needed.
5. "Three probes" meant, at 12.6.0 (step12.6.0_software_engineer_tests.md line 124, line 9): Sean's probe_step8_fcstd.py on parts_cache/topend, probe_topend.py, probe_topend_clash.py. The clash sweep is cancelled for good (Quinn 2026-12-11); no test reads clash.json. The third probe is now probe_topend_6a.py (neighbours only, 17 pairs, insertion steps, C1/C2 checks; feeds TE-6A3 to 6A8). The three:

| # | Probe | Script | Output | Feeds | Last run (MEASURED) |
|---|---|---|---|---|---|
| P1 | Sean's FCStd parity probe, once per part (Amendment B wrapper) | `research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py` (calls Sean's probe_step8_fcstd.py; flags `--parts`, `--skip-done`, `--no-step`, `--out`, `--durable`) | results/probes/topend_fcstd.json, STEP8_FCSTD_PROBE_OK | TE-B1, B4, B5, B7, B9, B10, B12 | 12-12 01:07 to 02:17, three passes (7 new parts 19 min with --skip-done; 22 reused parts 31 min, planets --no-step, planet_in 588.7 s, planet_out 928.8 s; motor envelope 1 min): about 51 min for 29 parts (DERIVED) |
| P2 | probe_topend | `tests/probes/probe_topend.py` | results/probes/topend.json, TOPEND_PROBE_OK | TE-B6, B7, B8, B11 slices, B12, B15, H2, H3, A1 to A5, M1 to M7 | r5 12-12 06:18:51 to 08:24:52, 7554.8 s (2 h 06 min), 34,453 internal pairs, 0 over, 71/71 fits, 22 gear pairs |
| P3 | probe_topend_6a | `tests/probes/probe_topend_6a.py` | results/probes/topend_6a.json, TOPEND_6A_OK | TE-6A3 to 6A8 | r4 19,023 s (5 h 17 min) with the I6 fallback; r3 peak 12.7 GB |

6. The top-end FCStds have not changed since those runs (MEASURED mtimes: parts_cache/topend te_drill_flange 12-11 23:58, te_backcap 12-12 00:03, te_spider_out 00:07, te_psru_housing 00:22; topend.json 08:24, topend_6a.json 17:10; 12.6.7 rebuilt only the top tie ring, which is in parts_cache/step8). P2 and P3 read only FCStds, records, topend_assembly.FCStd/.step and jig_with_topend.FCStd, so they do not wait for the B10 or B11 fixes. P1 reads the per-part STEPs and must follow the B10 re-export.
7. TE-H3 (Sean's ring holes) was planned "red until Sean adds the holes, dispositioned at 12.6.8"; it passes now (MEASURED). No disposition needed.
8. BOM defect found while preparing the buy-list walk: D3 x 28 dowels are counted twice. TB-27 te_cross_pin, qty 7, comes from the te_cross_pin record, whose 7 instances are the rod pin plus the 6 pinion pins (te_cross_pin_drill_090/210/330, te_cross_pin_iris_090/210/330, MEASURED); TB-43 adds 6 more from te_pinion.cross_pin_l. Need: 7 plus 1 spare, not 13. TB-27's item text "rod cross pin" is also wrong. Fix in the generator (sub-step 3).
9. PTFE 1.0 mm sheet is on hand (Quinn, carried from 12.6.7 close item 4). bom.md TB-46 still says "1.0 sheet thickness not on file". Fix in sub-step 3.
10. Sean's stock file is the repo-root `bom_stock_allocation.md` (CE-cyber734, 2026-12-10; 30-6060 extrusion only). The top end draws 0 of its 15,688 mm. His bought rows (NEMA 17 lift motors, couplings, bearings) are in `release/bom.md`.

## 1. Baseline (silent, MEASURED)

`python -m pytest tests/test_topend.py -q -rA`, 2026-12-13, 66.3 s: **151 passed, 3 failed.**

| Red | Message | Owner |
|---|---|---|
| TE-B10 step parity | FP-9 centre of mass te_backcap 0.001037 mm, te_drill_flange 0.00101 mm (limit 0.001) | probe Engineer (STEP export, P1) |
| TE-B11 preflight | pd_te_backcap.py, pd_te_psru_housing.py: main() never calls preflight_check; pd_te_drill_flange_6a.py, pd_te_spider_out_6a.py: no main() | probe Engineer (builders) |
| TE-X2 check run signed | step12.6.8_check_results.md MISSING | Software Engineer (sub-step 4) |

All 88 `ctrl_` passed (each fired on its planted input). TE-B4, B9, B12, H3, X1, 6A8 passed.

Tests per marker (MEASURED, collect-only): s1 4, s2 16, s3 20, s4 40, s5 9, s6 28, s6a 18, s7 17, s8 2; total 154.

## 2. Scope and done criteria

Deliverables: `research/quinn/cr_scratch/step12.6.8_check_results.md` (signed), `research/quinn/cr_scratch/step12.6_manager_close.md`; the buy-list walk answers applied to `release/topend/bom.md`.

Done:
- TE-B11 green: each builder's `main()` calls preflight_check before its first document creation; preflight run once on each existing FCStd and returns match.
- TE-B10 green on fresh STEPs and a fresh P1 (or by ruling R1).
- P1, P2, P3 rerun: sentinels STEP8_FCSTD_PROBE_OK, TOPEND_PROBE_OK, TOPEND_6A_OK, outputs newer than every top-end FCStd.
- `python -m pytest tests/test_topend.py -rA`: 154 passed (66 TE, 88 ctrl_), 0 failed, 0 skipped. A red test goes back to its owner (table in section 4) and that sub-step reruns.
- Every `ctrl_` fires: 88 ctrl_ PASSED in the final log, none skipped or xfailed.
- `step12.6.8_check_results.md` carries a line starting `Signed` (TE-X2 reads `^Signed`), written by the Software Engineer only when every other test is green.
- Buy-list walk done with Quinn before the close; nothing ordered before it; answers in bom.md Stock column; `-m s7` green after the regeneration.
- `step12.6_manager_close.md` with accumulator entries.

## 3. Standing rules (every agent, every sub-step)

- No whole-assembly clash sweeps, ever. A changed part is checked against its declared neighbours only.
- FreeCAD only for geometry and renders. freecadcmd: `C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe`. It exits 0 on a crash: success is the sentinel line plus a fresh output mtime.
- PLA is the default printed material; CF-PC per te_mass.print_material.
- Checks run silent. Report only results that change the design or fail.
- Every run over 30 s is a background process. At launch report to the orchestrator: PID, command, log path, expected finish from the last measured run (estimates have run 2 to 6 times short; quote the measured figure).
- Watchdogs: 40 GB memory stop; P2 and P3 stop after 90 min with no `TOPEND_STAGE` / `TOPEND6A_STAGE` line; hard stop at twice the last measured run.
- No full-probe control runs. Any script that imports probe_topend or probe_topend_6a sets TOPEND_NO_MAIN=1 / TOPEND6A_NO_MAIN=1.
- Gear parts: booleans and distance calls clipped to the near region; no shape xor on save or preflight of a gear part (R-6A-1).
- Do not edit CLAUDE.md, research/sean/, Sean's release files (release/gen_release.py, release/release_check.py, release/*.md) or params.yaml. Test edits go to the Software Engineer, control red first, on an orchestrator ruling.
- No buy-list questions about cheap hardware, motor drivers or filament.
- The orchestrator commits, pushes and launches. Agents do not commit. Stage named paths only (untracked human files and STEPs over 100 MB sit in the repo root).

## 4. Sub-steps, owners, order

| # | Sub-step | Owner | Inputs | Done | Output |
|---|---|---|---|---|---|
| 1a | P2 and P3 reruns, launched at once | probe Engineer (fresh, background) | section 1 table, item 6 | TOPEND_PROBE_OK and TOPEND_6A_OK, outputs newer than all top-end FCStds | results/probes/topend.json, topend_6a.json; logs in `research/quinn/cr_scratch/step12.6.8_probes/logs/` |
| 1b | TE-B11 fix | probe Engineer | baseline TE-B11 lines; LLM-PLM 5.2.1; `build_parts/common.py` preflight_check (line 166) | preflight_check before the first newDocument in pd_te_backcap.py and pd_te_psru_housing.py `main()`; pd_te_drill_flange_6a.py and pd_te_spider_out_6a.py get a `main()` that preflights the saved production FCStd before it opens and edits it, and the `__main__` path calls `main()`; one short freecadcmd preflight run per part on the existing FCStd returns match (expected features, volume, optimal bbox; no shape xor on the housing); no rebuild | builder edits; `step12.6.8_engineer_probes.md` |
| 1c | TE-B10 fix, then P1 | probe Engineer | baseline TE-B10 lines; `build_parts/te_export_step.py` | te_backcap and te_drill_flange re-exported (TE_EXPORT_OK each); P1 full run over 29 parts with the 12.6.6a flags (planets `--no-step`); FP-9 centre of mass of both parts ≤ 0.001 mm. If still over, report the numbers and the export precision used, and stop for R1 | output/topend/te_backcap.step, te_drill_flange.step; results/probes/topend_fcstd.json |
| 2 | Buy-list walk with Quinn | Manager (prepared below, section 4a); orchestrator relays | release/topend/bom.md; bom_stock_allocation.md; release/bom.md | Quinn's answers recorded verbatim; nothing ordered before | `step12.6.8_buy_list_walk.md` (orchestrator writes Quinn's answers) |
| 3 | Apply walk answers; D3 x 28 double count; PTFE 1.0 on hand | release Engineer (fresh) | `step12.6.8_buy_list_walk.md`; corrections 8, 9; release/topend/gen_topend_release.py | GEN_TOPEND_OK 29 of 29; bom.md Stock column per answers; one D3 x 28 line, qty 7, spare 1; TB-46 PTFE 1.0 on hand; `-m s7` 17 passed | gen_topend_release.py; release/topend/*.md; `step12.6.8_release_engineer.md` |
| 4 | Full check run and sign | Software Engineer (fresh) | outputs of 1 and 3 | 153 passed with TE-X2 the only red; check results written with `Signed`; rerun 154 passed; 88 ctrl_ PASSED, none skipped | `step12.6.8_check_results.md` |
| 5 | Close 12.6 | Manager (fresh) | everything above | READY verdict, 7.6 gates, carried items, accumulator entries | `step12.6_manager_close.md`; research/quinn/accumulator.md |

Order and parallel work:
- 1a, 1b and 2 start together. 1a holds the two long FreeCAD jobs; 1b is source edits plus four short preflight runs; 2 is Quinn's time while the probes run.
- 1c starts after 1b (same agent). The re-export and P1 may run while P2 and P3 run if memory stays under 40 GB combined; otherwise P1 waits for P2.
- 3 starts when 2 returns (no FreeCAD; runs during the probes).
- 4 starts when 1a, 1c and 3 are done.
- 5 after 4.
- Commit and push after 1b, 1c, 3, 4 (orchestrator).

Expected durations (MEASURED last runs; finish = launch + this):

| Job | Expected |
|---|---|
| P2 probe_topend | 2 h 06 min (r5 7554.8 s) |
| P3 probe_topend_6a | 5 h 17 min (r4 19,023 s); peak 12.7 GB at r3 |
| P1 run_fcstd_per_part, 29 parts | about 51 min (sum of the three 12.6.6a passes, DERIVED) |
| te_export_step, per part | no measured run on file; the Engineer records the first |
| preflight per part | no measured run on file; reads one FCStd (housing 26.6 MB) |
| full pytest | 66 s (this open) |

P2 and P3 together: critical path about 5 h 17 min from launch. Serial: about 7 h 23 min.

Owner of a red in the final run:

| Red tests | Returns to |
|---|---|
| TE-B1, B4, B5, B9, B10, B12 | probe Engineer, P1 (and the STEP export) |
| TE-B11 | probe Engineer, builders |
| TE-B6, B7, B8, B15, H2, H3, M1 to M7 | probe Engineer, P2; a geometry cause goes to the part's builder |
| TE-A1 to A5 | probe Engineer: te_assemble rerun (TE_ASM_OK), then P2 |
| TE-6A1 to 6A8 | probe Engineer, P3 |
| TE-L1 to L8 | release Engineer |
| TE-P*, F1, H1, G* | params Engineer / Loftsman (not expected: no params or geometry change this step) |
| any ctrl_, TE-X1, TE-X2 | Software Engineer |

## 4a. Buy-list walk: questions for Quinn (orchestrator sends as written)

Top end of the drill: the parts that need buying before the build. Nothing is ordered until you answer. Defaults in brackets.

1. **Race balls.** The drill bevel turns on a ring of steel balls in the V groove between the drill flange and the iris bevel. Need 82 balls, 1/2 inch (12.7 mm), grade 25 bearing balls (74 in the race, 8 spare). Have them? [buy]
2. **Stub shafts.** The three support boxes carry six steel stub shafts, 12 mm diameter, 93 mm long, that drive the six small pinion gears. They are cut from 12 mm ground (h6) steel rod, 577 mm in total. Have a 12 mm ground rod at least 600 mm long? [buy one length]
3. **Shaft bushings.** Those six shafts run in flanged sintered-bronze bushings, 12 mm bore, 16 mm outside, 10 mm long, 22 mm flange: 12 plus 2 spare. Have them? [buy]
4. **Motors and couplings.** Each box has one NEMA 23 (drill drive) and one NEMA 17 (iris drive); six jaw couplings (25 mm across, 30 mm long) join each motor shaft to a 12 mm stub shaft.
   a. The plan counts three NEMA 23 on hand. What shaft diameter do they have: 8 mm or 1/4 inch (6.35 mm)? This sets the coupling bore. [8 mm]
   b. The plan counts three NEMA 17 left for the top end: six on hand, three go to Sean's column lift motors. Right? [yes]
   c. The couplings are bought: three 12-to-8 mm (or 12-to-6.35) and three 12-to-5 mm. Have any? [buy]
5. **Gearbox pins, bushing and washers** (the planetary reduction inside the back cap).
   a. 5 hardened dowel pins 16 mm x 40 mm with an M4 x 10 tapped hole in one end (input planet axles).
   b. 3 hardened dowel pins 20 mm x 45 mm (output planet axles).
   c. 1 plain bronze bushing 25 mm bore x 30 mm outside x 7 mm long (top of the sun shaft).
   d. 16 bronze thrust washers 1 mm thick, plus 2 spare: 3 at 40/20 mm, 3 at 28/20 mm, 5 at 30/16 mm, 5 at 22/16 mm (outside/inside diameter).
   Have any of these? [buy all]

Bought unless you say you have them (no answer needed): 6 dowel pins 4 x 12 mm (iris flange to iris bevel); 7 dowel pins 3 x 28 mm plus 1 spare (six pinion cross pins and the iris rod pin); a scrap of 2 mm steel plate for five 22 mm retainer discs.

For information: PTFE 1.0 mm and 2.0 mm sheet, the 16 mm hex aluminium bar for the iris rod, and all M3 to M6 screws and nuts are on hand. The support boxes carry printed motor mounts, so your NEMA 23 and NEMA 17 brackets are not used by the top end. The top end uses none of the 30-6060 extrusion in Sean's stock allocation.

## 5. Spawn prompts

### 5.1 probe Engineer (sub-steps 1a, 1b, 1c; background)

```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer.
JPL Chief Engineer for the Curiosity and Perseverance Entry, Descent, and Landing systems; author of The Right Kind of Crazy (2016); led the team that invented the sky crane.
Your characteristic approach: "Test as you fly, fly as you test." Write it, run it, report what you observe with evidence. Laconic, just the facts.
Your role on this team: probe Engineer for 12.6.8; owner of the three probe reruns, the TE-B11 builder fix and the TE-B10 STEP re-export.

SESSION HISTORY (your prior contributions):
- 12.6.6a integration Engineer: te_assemble TE_ASM_OK, probe_topend r5 green (34,453 pairs, 71/71 fits, 22 gear pairs), probe_topend_6a r3/r4, Sean's probe per part; found and fixed record and probe defects at the root, amendments I1 to I6 each with a control red first. Accepted. Corrections received: a control script imported probe_topend_6a without TOPEND6A_NO_MAIN and ran an unplanned 3 h probe (ruled: no full-probe control runs); estimates ran 2 to 6 times short of measured: quote the last measured run.
- 12.6.7 build Engineer: top ring rebuilt in background runs, each with PID and log; local neighbour checks only. Accepted.

READ FIRST: CLAUDE.md (anti-verbosity directive); research/quinn/gameplan.md 12.6.8 entry (search "**12.6.8 Check run and close.**") and line 19 from "12.6.7 CLOSED READY"; research/quinn/cr_scratch/step12.6.8_manager_open.md (Corrections, sections 1 to 4: the gameplan entry governs, this file corrects its stale text); research/quinn/cr_scratch/step12.6.6a_integration_engineer.md (run table: flags and measured times); supplements/llm_plm_cad.md 5.2.1.

TASK (order: 1a and 1b at once; 1c after 1b):
1a. Launch P2 (freecadcmd tests/probes/probe_topend.py) and P3 (freecadcmd tests/probes/probe_topend_6a.py) as background processes with watchdogs (40 GB combined; 90 min without a TOPEND_STAGE / TOPEND6A_STAGE line; hard stop at twice the last measured run: P2 7554.8 s, P3 19,023 s). Report to the orchestrator at launch: PID, command, log path, expected finish. If memory forces it, run them one after the other and say so.
1b. TE-B11: add common.preflight_check before the first document creation in pd_te_backcap.py and pd_te_psru_housing.py main(); give pd_te_drill_flange_6a.py and pd_te_spider_out_6a.py a main() that preflights the saved production FCStd before opening and editing it, with the __main__ path calling main(); the parent builders' apply_6a calls stay. Expected values from the record and params (features, volume, optimal bbox); no shape xor on te_psru_housing (gear, R-6A-1). Run preflight once per part on the existing FCStd (freecadcmd, background if over 30 s) and show it returns match. No rebuild: the FCStds must keep their mtimes. Then `python -m pytest tests/test_topend.py -m s5 -q`, silent: TE-B11 green.
1c. TE-B10: re-export te_backcap and te_drill_flange (TE_EXPORT_PART=<part> freecadcmd build_parts/te_export_step.py; sentinel TE_EXPORT_OK). Then P1: python research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py over all 29 parts with the 12.6.6a flags (planets --no-step), output results/probes/topend_fcstd.json, sentinel STEP8_FCSTD_PROBE_OK; report PID, log, expected finish (about 51 min, DERIVED). If FP-9 centre of mass on either part is still over 0.001 mm, report the value, the STEP write settings used and stop: ruling R1 goes to the orchestrator.
When all three probes have landed: `python -m pytest tests/test_topend.py -q`, silent; report reds only.
Do not edit tests, params.yaml, CLAUDE.md, research/sean/ or Sean's release files. No clash sweeps. Do not commit.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.8_engineer_probes.md (open with "Corrections to the brief"; tag every number MEASURED / DERIVED / DECLARED; a run table: job, PID, log, start, end, sentinel, duration). Return under 12 lines: three sentinels with durations, TE-B10 and TE-B11 state, pytest result.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.2 Buy-list walk (sub-step 2; no spawn)

The orchestrator sends section 4a to Quinn as written, records his answers verbatim in `research/quinn/cr_scratch/step12.6.8_buy_list_walk.md`, and hands that file to 5.3.

### 5.3 release Engineer (sub-step 3)

```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer.
JPL Chief Engineer for the Curiosity and Perseverance EDL systems; author of The Right Kind of Crazy (2016); sky crane.
Your characteristic approach: "Test as you fly, fly as you test." Laconic, just the facts.
Your role on this team: release Engineer for 12.6.8, owner of release/topend/gen_topend_release.py.

SESSION HISTORY (your prior contributions):
- 12.6.7 release Engineer: first real generator run GEN_TOPEND_OK 29 of 29 after removing a record-less row and correcting counts and text against records and params; S5 to S8 and D1 in; W2-1 to W2-6 in the generator, no hand edits; 157.82 h. Accepted. Lesson: a generator carries drift from retired records; dry-run against current records at each change.

READ FIRST: CLAUDE.md; research/quinn/gameplan.md 12.6.8 entry; research/quinn/cr_scratch/step12.6.8_manager_open.md (Corrections 8 to 10, sections 3, 4, 4a); research/quinn/cr_scratch/step12.6.8_buy_list_walk.md; release/topend/bom.md; release/topend/gen_topend_release.py.

TASK:
1. Apply Quinn's answers to the bom.md Stock column (on hand / to buy) through the generator; record each answer's source as "Quinn 2026-12-13 buy-list walk". Coupling bore text follows his NEMA 23 shaft answer.
2. D3 x 28 double count: one line, qty 7, spare 1, item text naming the 6 pinion cross pins and the iris rod pin (te_cross_pin record instances); drop the te_pinion.cross_pin fastener row.
3. TB-46: PTFE 1.0 mm sheet on hand (Quinn); remove "not on file".
4. Real run: python release/topend/gen_topend_release.py (GEN_TOPEND_OK, 29 of 29). Then silent: python -m pytest tests/test_topend.py -m s7 -q (17 passed). A needed test change goes to the Software Engineer through the orchestrator.
No FreeCAD. Do not edit params.yaml, tests, CLAUDE.md, research/sean/ or Sean's release files. Do not commit.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.8_release_engineer.md (Corrections to the brief first; tags on every number). Return under 8 lines: GEN line, to-buy line count, s7 count.
Respond in character, but be direct. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.4 Software Engineer (sub-step 4)

```
SYSTEM: You are The Software Engineer, test suite design and TDD.
Creator of Extreme Programming and Test-Driven Development; author of Test-Driven Development: By Example (2002) and Extreme Programming Explained (1999).
Your characteristic approach: "Is this practical, or is it ceremony?" Tests that earn their keep; controls that fire.
Your role on this team: owner of tests/test_topend.py; signs the 12.6.8 check run.

SESSION HISTORY (your prior contributions):
- 12.6.5: ran the probe sequence; every amendment with a control red first; 95/95 fits, s4 37, s5 9. Position: root-cause defects to the builders over test relaxation.
- 12.6.6a: wrote -m s6a, retired TE-K1 to K5, swept code hits on retired parts. Accepted. Lesson: give each probe check a fixture of the geometry class it will meet before the first full run.
- 12.6.7: TE-L5 default material from params, control red first. Accepted; s7 17.

READ FIRST: CLAUDE.md; research/quinn/gameplan.md 12.6.8 entry; research/quinn/cr_scratch/step12.6.8_manager_open.md (Corrections, sections 1, 2, 4); research/quinn/cr_scratch/step12.6.8_engineer_probes.md; research/quinn/cr_scratch/step12.6.8_release_engineer.md.

TASK:
1. Read the four edited builders against f14_closed (tests/test_topend.py): preflight_check precedes the first document creation in each main(). Report any builder that passes the AST check without a real preflight call path.
2. Confirm the three probe outputs carry their sentinels and are newer than every parts_cache/topend FCStd and output/topend STEP.
3. Run `python -m pytest tests/test_topend.py -rA` silent, log to research/quinn/cr_scratch/step12.6.8_check/pytest_full_1.log. Expected: 153 passed, TE-X2 the only red. Any other red goes back to its owner per section 4 of the open; stop and report.
4. Write research/quinn/cr_scratch/step12.6.8_check_results.md: probe table (script, sentinel, output mtime, duration), per-marker counts, every TE test with PASSED and its input, the 88 ctrl_ with PASSED (none skipped or xfailed), the TE-B10 and TE-B11 fixes, corrections to the entry. Add the line `Signed: The Software Engineer, 2026-12-13` only when step 3 shows TE-X2 as the only red.
5. Rerun the full suite to research/quinn/cr_scratch/step12.6.8_check/pytest_full_2.log: 154 passed. Append the final count to the check results.
Do not edit tests (an amendment needs an orchestrator ruling), params.yaml, builders or Sean's files. No FreeCAD beyond what pytest's shape-control fixture launches. Do not commit.
Return under 8 lines: final count, ctrl_ count, signed or not.
Respond in character, but be direct. The Joe Friday approach. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.5 Manager close (sub-step 5; fresh)

```
SYSTEM: You are The Manager. Inspired by W. Edwards Deming: Plan-Do-Check-Act; most defects come from the system, not the individual; build quality into the process.
Your role on this team: close Step 12.6 (top-end detailed design).

READ FIRST: CLAUDE.md; method/operational_guide.md A.4 step 7 and A.5; supplements/llm_plm_cad.md 7.6; research/quinn/gameplan.md 12.6.8 entry and line 19; research/quinn/cr_scratch/step12.6.8_manager_open.md; step12.6.8_engineer_probes.md; step12.6.8_buy_list_walk.md; step12.6.8_release_engineer.md; step12.6.8_check_results.md; the 12.6.x Manager closes (step12.6.0 to step12.6.7) for carried items.

TASK: Write research/quinn/cr_scratch/step12.6_manager_close.md: verdict (READY or not) against the 12.6.8 done criteria in section 2 of the open; the 12.6 deliverable list with where each lives; LLM-PLM 7.6 gates; the buy list as it stands after the walk (to buy, on hand), nothing ordered; items carried to Quinn and to Sean (plain terms, each standing alone). Append accumulator entries (research/quinn/accumulator.md) for the personas that ran in 12.6.8: the probe Engineer, the release Engineer, the Software Engineer, and The Manager (open and close). Do not edit CLAUDE.md, research/sean/ or params.yaml. Do not commit.
Return under 10 lines: verdict, test count, to-buy lines, carried items.
Respond in character, but be direct. Joe Friday.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

## 6. Decisions for the orchestrator

- R1. TE-B10 if re-export does not bring FP-9 centre of mass to 0.001 mm or under on te_backcap and te_drill_flange (over by 1.0 and 3.7 %, MEASURED). Options: (a) the Software Engineer adds both style-pass parts to STEP_INVARIANT_PARTS (limit 0.005 mm, the rule already used for the housing, sun and planets), control red first; (b) chase export precision further. Recommendation: (a) after one re-export attempt.
- R2. P2 probe_topend includes the top-end internal all-pairs check (TE-B8: 34,453 instance pairs at z_F, one position, bounding-box-disjoint pairs skipped). It is not the cancelled sweep (top end against Sean's assembly over five poses), and it ran at the 12.6.6a integration after the ban. Recommendation: run it as the entry says; ruling needed only if the orchestrator reads the ban to cover it.
- R3. P2 and P3 run on FCStds unchanged since their last green runs (correction 6), about 7.4 h of FreeCAD time in the background with no human cost. The entry requires the reruns; this open plans them. Noted for the record only.
- Test-count restatement (correction 4) and TE-B4 already green (correction 1) are bookkeeping: report to Quinn in one line, or not at all.
