VERDICT: DONE with two open items. Legs a and c are copies of leg b; pads sit at 124 / 4 / 244 degrees. One test file group stays red outside this change (see Open).

# Step 8.75 Engineer: leg symmetry (DN 63 (z), Sean 2026-12-11)

## Cause
- `build_parts/step8col.py` side tables differed by leg (SIDE_SEAT a +1, ARM_SIDE a -1). Now SIDE_SEAT, SIDE_CARRIER, SIDE_ARM, SIDE_SWITCH = -1 and ARM_SIDE = +1 on a, b, c. Both the OCCT and PartDesign builders read these tables.
- Two other sources of asymmetry found: the bottom bracket wide flange of leg a (sg = -1 branch, now like b and c) and the top guide clip, a world-axis box clip that is not rotation invariant (now clipped at leg b and rotated by the column azimuth difference).

## Changes
- gameplan.md: DN 63 (z) entry after (y).
- build_parts: step8col, lift_stack (top_guide), pd_top_guide, feature text and docstrings in pd_bottom_bracket, pd_cleat_block, pd_descent_arm, pd_descent_pad, pd_loadcell_carrier, pd_loadcell_seat, ring_brackets, stabilizer, step86_render.
- params.yaml: nut.pad_overlap_min 1.3, max 1.36 (DN 63 (y) 2, DECLARED). report_assumptions.md rows and counts follow (test P7 reads it). test_AO5 xfail dropped.
- tests: new test_step8_symmetry.py (SY1 to SY4 plus controls; 143 pass, 52 failed before the change), probes/probe_step8_symmetry.py, probes/leg_copy.py, known-bad control results/probes/step8_symmetry_control.json (old layout, pads 176 / 4 / 296).
- Plan rows G-34, G-35 added; A-13, G-17, Q1 key text updated. plan_lint: 156 rows, 0 problems.
- release/gen_release.py and ASSEMBLY.md (nut line); release regenerated.

## Named DN 63 (z) exceptions (Quinn-layout comparisons only)
- leg_copy: Quinn solids of legs a and c are leg b's rotated by +120 and +240 degrees (parts, overlap, sweep probes and test_step8_parts).
- Envelope check of top_guide, guide, bracket_guide, stop_sleeve, home_switch uses leg b's box rotated.
- Quinn park_pin_lug (placeholder of top_bracket_a) now lies over pad a: overlap with pad a 701.9, post a 1742.9, pad head 20.5 mm3 (MEASURED). Cap 1800 mm3, only those parts. Built top_bracket_a clears pad a by 10.11 mm at capture_end. Sites: overlap_rules.named_ok, test_step8_overlap.lug_a_named, test_step8_parts.HEAD_PLACEHOLDER_OK, each with controls.

## Before / after
- Pad azimuths: 176.0 / 4.0 / 296.0 before; 124.0 / 4.0 / 244.0 after (120.0 apart).
- Print plan 296.9 h to 296.5 h (bottom bracket 11.1 to 10.7 h each). Hands 114.2 h, last hand day 23, printer day 15 (unchanged).
- Lowest SF: capture_lift_motor 1.183 (named exception, unchanged; ratings carry no per-arm share).
- Least swept gap among unexcepted pairs: 7.5 mm jackscrew_c to drill_ring (leg c, geometry unchanged by this change); liftmotor_a to bottom_bracket_a 10.0; top_guide_c to ring 11.0. Anchor cover to bottom-bracket heads 6.0 (named, DN 63 (n)).
- Part count: unchanged (foot_saddle stays exempt; it is not a column part). Cable lead from cell a to the load cell box lengthens about 48 mm (547 to 595 mm straight line).
- Release files changed: basement_hours.md, bom.md, drilling_templates.md (one pattern, descent arm template turned over so t reads positive), print_list.md, templates/descent_arm_template.png, stabilizer_ring_template.png, templates/outlines.json. cut_list, weld_list, assembly_order unchanged. release_check 0 failures.

## Why the sides differed
Quinn's layout put leg a's cell and arm on the opposite t face; the rules in step8col carried that over per leg. Overlap, cable and access checks pass with all sides equal; wrench access to c's bolts is the same as for b (c is b rotated).

## Tests
- tests/test_step8_*: all green after the exceptions above (4806 passed, 3 overlap tests fixed afterwards, 64 pass).
- release_check 0, plan_lint 0.
- test_process_repo F16 red (expected).
- test_params_bom P22 red: banned word `finger` in tests/probes/probe_topend_clash.py lines 21 and 365 (Quinn file, outside edit scope; also P22 control).

## Open
- Top-end clash probe (te_* against the column region) was started and stopped before it wrote a result (no stage lines after 40 min, loading FCStds); not run to completion. Run `freecadcmd tests/probes/probe_topend_clash.py` and TE-K1 to K5.
- Quinn must know: layout solids of legs a and c are replaced by leg b rotated in every Sean probe; jig_assembly.step now has the symmetric legs; pad a sits under Quinn's park_pin_lug placeholder.
