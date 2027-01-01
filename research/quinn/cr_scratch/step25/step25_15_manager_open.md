# Step 25.15 open: check of the sun socket (25.14) and the cage output plate seat (25.15)

## Cause
Common cause. Steps 25.11 to 25.15 each changed geometry or print files with no agent (progress log rows 25.11 to 25.14, "Orchestrator (no agent)"). 25.14 skipped `check_wolfrom_16.py`. Process fix, for the Orchestrator to write into the Step 25 row and the Design Notes: every edit to a build macro or a print file, one line or more, goes to an Engineer spawn with a stated check before Quinn gets the file. The Orchestrator briefs and reports; the Orchestrator does not edit geometry.

## Scope
Check the two edits on the model built by the 2026-12-31 23:38 run. No geometry change by any agent. A defect is reported with its measured value; Quinn decides. Out of scope: stress, print settings, hardware, the superseded plates 2 and 3, Quinn's 3mf and gcode files.

## Specialists, order, model
| Order | Spawn | Prompt file | Model | Mode |
|---|---|---|---|---|
| 1 | The Engineer: measure, neighbour check, STEP read-back, section PNG, records | `step25_15_prompt_engineer_sun_seat_check.md` | opus | background (FreeCAD runs over 30 s, A.3.4) |
| 2 | The Designer: visual gate on the two section PNGs | `step25_15_prompt_designer_section_gate.md` | opus (image-capable; did not make the images) | background |

Spawn 1 starts after the 23:38 background shell returns and its three logs show a sentinel line. Spawn 2 starts after spawn 1 returns with both PNGs written.

## Done criteria (test list; each value from the built shapes)
| ID | Check | Pass |
|---|---|---|
| T1 | Sun socket across flats, `wg_sun` and `plates/plate1_input_stage.stl` | 16.20 +/- 0.01 |
| T2 | `wg_cage_output_plate` plate z range and thickness | 1730.39 to 1736.89, 6.50 |
| T3 | Counterbore D and depth; floor thickness; floor solid across the axis | D34.30, 6.00 deep, floor 0.50 with no hole at r 0 |
| T4 | Post tops; post length above plate top | z 1804.99 unchanged; 68.10 |
| T5 | Gaps: hub end to floor; hub OD to counterbore (radial); plate underside to flange plate top; plate top to rim B undersides | 0.20; 0.15; 0.30; 0.30 |
| T6 | Neighbour check, `wg_cage_output_plate` and `wg_sun` against their neighbours only | common volume 0 outside the declared fits; `check_wolfrom_16.log` SUMMARY PASS |
| T7 | Root `wolfrom_gearbox_16to1.step` read-back | 22 solids; plate and sun values of T1 to T3 on the read-back |
| T8 | `individual/cage_output_plate_posts.stl` and `.step` | one shell, one solid, height 74.60, floor face at z 0 |
| T9 | Quinn's words against the built part | every difference listed, or "none" |
| T10 | Section PNGs | Designer PASS; hub, counterbore, floor, flange plate and the T5 gaps readable |

## Deliverables
1. Root `wolfrom_gearbox_16to1.step`: the assembly STEP for Quinn, released to him after T1 to T9 pass.
2. Root `wolfrom_gearbox_16to1.FCStd` (the rebuilt model; one file).
3. `wolfrom_prints/sun_counterbore_section.png` and the root `wolfrom_gearbox_16to1_section.png` (rewritten).
4. `wolfrom_prints/individual/cage_output_plate_posts.stl` and `.step`; `wolfrom_prints/plates/plate1_input_stage.stl`.
5. Updated `step25_5b_engineer_build_record.md` and `wolfrom_prints/README.md`.
6. Working files in `research/quinn/cr_scratch/step25/`: `step25_15_engineer_check.md`, `step25_15_designer_gate.md`, scripts and logs.

## Routing
- Orchestrator: the process rule in Cause goes into the Step 25 row and a Design Notes bullet "Cage output plate seat (25.15)"; progress log row 25.15 with both spawns.
- Manager close: append 25.15 entries for The Engineer and The Designer to `research/quinn/accumulator.md`.
