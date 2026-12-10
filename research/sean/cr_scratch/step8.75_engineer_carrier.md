DONE

Step 8.75, DN 63 (r): load-cell carrier raised back onto the cell top, sweep blind spot found and closed.
Tags: MEASURED, DERIVED, DECLARED, ASSUMED.

1 What changed (old to new)

| item | old (S-4 state) | new | tag |
|---|---|---|---|
| carrier z_S bottom (foot bottom) | 1088.99 | 1093.99 (on the cell top, Quinn loadcell_x top 1093.99) | MEASURED |
| carrier wall top | 1141.99 | 1141.99 (flush with the anchor block top; unchanged) | MEASURED |
| carrier height | 53 | 48 (web trimmed 5 at the bottom, foot moved up 5) | MEASURED |
| carrier volume | 67,508.4 mm3 | 64,708.4 mm3 each (-2,800) | MEASURED |
| foot z_S | 1088.99 to 1098.99 | 1093.99 to 1103.99 (Quinn's foot box z) | MEASURED |
| `loadcell.foot_z` (params, z_A) | [1007.94, 1017.94] | [1012.94, 1022.94] | DERIVED |
| `loadcell.carrier_bolt_z` | [1042.94, 1055.94] | unchanged | |
| `loadcell.web_z_top` | 1060.94 | unchanged | |
| carrier M4 holes over the carrier bottom | 35 / 48 | 30 / 43 (release C1 to C4) | MEASURED |
| carrier stock (release rule) | S235 flat 60 x 60, envelope 82 x 59 x 53 | S235 flat 60 x 50, envelope 82 x 59 x 48 | DERIVED |

Joint to the anchor block (now 5 lower than the cell group): the pad (|t| 21 to 23) and the four M4 holes stay with the block, so the bolt z values do not move: holes at z_S 1123.99 and 1136.99 in both parts, carrier D4.5 axes coaxial with the block D3.3 taps (offset under 0.05, new test S5). Faces: pad to block flank 0.0 (face contact, 4 M4); carrier bottom to cell top 0.0 (contact, overlap 0 mm3); carrier top to cover bottom 0.0 (edge line, as before); carrier to lift motor 11.15 (was 6.28 in the S-4 state); carrier to bottom bracket 10.0 least swept gap (column a; 16.4 b, c); carrier to rail 24.8. Rerate: not needed. The bolt group, its pitch, the pad contact (z 1118.99 to 1141.99) and the lever from the top bolt row to the pad bottom edge (18.0) are the same numbers as before S-4; no carrier joint entry exists in results/step8_ratings.json and none was added. The one geometry change is 5 mm less web below the pad (25 instead of 30).

Choice: wall top flush with the block top (1141.99) instead of 1146.99. A web 5 mm higher would stand beside the cover with 2.0 mm to its flank; flush leaves the same 5.0 hole-to-top edge distance as before S-4.

2 Red then green

Overlap suite, new file tests/test_step8_overlap.py (65 rows: OV-1 per instance family, OV-2 six named carrier pairs, OV-3 stale probe, OV-4 sweep, 6 control rows). Red on the S-4 probe: `pytest tests/test_step8_overlap.py` gave 8 failed, 57 passed (OV-1 loadcell_carrier_X, OV-2 x6, OV-4); list in _scratch/cutjig/m875_w5_carrier/red_overlap.txt. Carrier rows in tests/test_step8_parts.py (`test_W3_envelope_within_layout[loadcell_carrier]` with layout_dz dropped, `test_S5_carrier_on_cell_top_and_bolted_to_the_block` x3): 4 failed, 26 passed (red_parts.txt). Green after the rebuild:
- tests/test_step8_overlap.py: 65 passed
- tests/test_step8_parts.py: 286 passed (282 before, +3 S5, +1 control)
- tests/test_params_bom.py: 213 passed
- tests/test_release_check.py: 40 passed; `release/release_check.py`: 0 failures, 31 built parts
- tests/test_step8_fcstd_parity.py with the rebuilt descent_pad: 29 passed (`-k descent_pad`, probe STEP8_FCSTD_PROBE=_scratch/.../fcstd_probe.json). The whole file reads 1941 failed, 557 passed because the other agent's conversions are not in yet (FP-1 on parts with no FCStd, among them loadcell_carrier); not touched.

3 Sweep blind spot (cause and fix)

Cause, three parts:
a) Pair list. The sweep paired a Quinn solid only when it rides the ring (hood, motors) or when a built part is a static member of the 8.75.6b list. Quinn's fixed solids (loadcell_x, loadcell_foot_x, clamps, anchors) were never a pair; a code comment excluded loadcell_x and loadcell_foot_x on the grounds that the cell moved 41 mm outboard. The carrier is static, so carrier against cell is static against static: no dz to sweep. Not in the 571.
b) Metric. distToShape reads 0.0 for a contact and for an overlap alike. The parts probe min_dist shows loadcell_carrier_a | loadcell_a = 0.0 and the suite does not read that row for Quinn solids.
c) Quinn's STEP still draws the cell and foot unshifted (|t| 32 to 62; the build has them at |t| 73 to 103, DN 63 (j)). Any overlap test against his raw solids reads a cell that is not where the build has it.
Fix:
- tests/probes/overlap_rules.py (new, pure python): tolerance 1 mm3, named pairs, family key, the Quinn layout placeholders a built part replaces (baseline 54 built families, 132 pairs, from the 2026-12-10 probe), `quinn_shift` (cell and foot moved `loadcell.cell_shift` outboard in t).
- tests/probes/probe_step8_overlap.py (new, freecadcmd, about 5 to 8 min): Shape.common volume of every built instance against every Quinn solid at five poses; writes results/probes/step8_overlap.json; the six named pairs are always written.
- tests/probes/probe_step8_sweep.py: `sweep()` reads the common volume at every exact sample at distance 0 (new `overlap_mm3` on all 571 pairs); new `overlap_pairs` section: every built part against every Quinn fixed solid (static parts at dz 0, moving parts swept over the stroke) and every Quinn rider against our fixed parts, 368 pairs measured; Quinn solids a built part replaces are skipped; any other pair of 1 mm3 or more writes sentinel SWEEP_OVERLAP and ends in SWEEP_FAIL. Known-bad control inside every run: a copy of the carrier moved 5 down against the cell must read 1 mm3 or more (read 5,058 mm3; the run stops otherwise), logged under `coverage.overlap_control`. Env STEP8_SWEEP_OVERLAP_ONLY=1 runs the overlap section alone (scratch output, sentinel SWEEP_PARTIAL).
- Red run of the new sweep on the S-4 build: OVERLAP_FAIL, 7 pairs (carrier x3 against cell and foot, plus bottom_bracket_a against the unshifted cell, 1,829 mm3 at dz -139; that last one disappeared once the cell sits at |t| 73 to 103). Green run on the new build: SWEEP_OK, 571 pairs, 368 overlap pairs, `open_overlap` [], `open_under_g_min` [], 36 named exceptions as before.

4 Rebuilds and regeneration

- `STEP8_PARTS=lift_stack` into a scratch dev folder (STEP8_OUT_DEV), then installed `output/step8/loadcell_carrier.step` and `parts_cache/step8/loadcell_carrier.json`; every other part STEP and record compared equal in the dev build (volumes and bboxes).
- PartDesign FCStd (STEP8_PD_REBUILD=1, DN 63 (r)): one slice differed, descent_pad (jackscrew.anchor_z, jackscrew.bar_length, loadcell.carrier_bolt_z, stale since the S-4 apply). Rebuilt with `STEP8_PD_PARTS=descent_pad python build_parts/step8_pd_build.py`: STEP8_PD_BUILD_OK, 7.1 s, log _scratch/cutjig/m875_w5_carrier/pd_descent_pad.log. The other 21 FCStd slices read equal (script _scratch/.../slicecheck.py). step8pd.py, probe_step8_fcstd.py, step8lib.export_part untouched.
- Print plan: no printed part changed; results/step8_print_time.json untouched (297.6 h).
- `probe_step8_parts.py`: PROBE_OK 266 instances; `probe_step8_overlap.py`: OVERLAP_OK, 2,872 pairs; `probe_step8_sweep.py`: SWEEP_OK as above (1,732 s).
- `release/extract_outlines.py` rerun (outlines.json was from 2026-12-09 14:07 and carried the pre-S-4 anchor, carrier, rail and tower numbers), then `release/gen_release.py`. Table diffs: loadcell_carrier stock 60 x 60 to 60 x 50 and envelope 53 to 48 (bom, cut_list, basement_hours), C1 to C4 z 35 / 48 to 30 / 43 (drilling_templates), holder 16.6 to 17.4 h and tower 42.0 to 41.7 h in bom.md (these two come from the print-time JSON already on disk, not from this change). gen_release.py strings: "297.1" to "297.6" (two places; the S-4 apply had hand-edited the tables and left the generator stale), carrier holes, rate row names 60 x 50. Line endings of the seven md files kept as they were (4 LF, 3 CRLF).

5 Files changed

New: tests/probes/overlap_rules.py, tests/probes/probe_step8_overlap.py, tests/test_step8_overlap.py, results/probes/step8_overlap.json.
Edited: tests/probes/probe_step8_sweep.py, tests/test_step8_parts.py (carrier W3 row, carrier_fit_errors, S5, control), build_parts/lift_stack.py (carrier web and foot, feature text), params.yaml (loadcell.foot_z), release/gen_release.py, release/bom.md, cut_list.md, basement_hours.md, drilling_templates.md, release/templates/outlines.json and the three template PNGs.
Rebuilt: output/step8/loadcell_carrier.step, parts_cache/step8/loadcell_carrier.json, parts_cache/step8/descent_pad.FCStd, results/probes/step8_parts.json, results/probes/step8_sweep.json.
Scratch: D:/Unleashed Robotics/_scratch/cutjig/m875_w5_carrier/ (logs, red/green evidence, release_before, dev build).

6 Questions for Sean

1. Quinn's loadcell_foot_x is the carrier foot's own layout box (the suite W3 row lists it as the carrier's layout with bracket_anchor_x). The carrier foot lies inside it by construction: 14,696 of 15,380 mm3 (the 684 missing are the two M6 holes), also before S-4. So the "7,690 mm3 into the foot" is the foot box 50 % filled, not a collision. The foot test therefore asks for 90 % to 100 % fill, which fails on a carrier 5 mm off. The cell test asks for 0 mm3. Confirm that reading.
2. Quinn's STEP still draws the cell and foot at |t| 32 to 62. The tests move them by `loadcell.cell_shift` in memory. The one line to Quinn (DN 63 (j)) stays open.
3. Wall top: flush with the block (1141.99, chosen) or 5 higher at 1146.99 (2.0 to the cover flank)? One line in lift_stack.py.
4. The whole tests/test_step8_fcstd_parity.py file is red until the other agent's conversions and a rerun of probe_step8_fcstd.py land; the default results/probes/step8_fcstd.json is older than the rebuilt descent_pad.FCStd (FP-8).
