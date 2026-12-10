SOURCE GATE FAILED (13 defects)

## Corrections to the brief

| # | Brief says | Reading | Tag |
|---|---|---|---|
| 1 | hood_23c is dropped | The sweep still carries 3 `hood_23c` pairs (kind `bridge`, least 10.0); they leave when `output/topend/topend_assembly.step` exists (absent today, F-23) | MEASURED |
| 2 | F-24: "recompute from the probe files they cite" | F-24 cites pytest runs, not probe files. Counts read from `_scratch/cutjig/m875_w8_plan_revise/run_g3.log` (61 failed, 233 passed: collet_family 20, exports 30, step6_parts 4, step7_assembly 1, step7_fix_controls 2, thread_clamp 4) and `run_g4.log` (test_assembly 17 failed, 137 passed). The consolidation report says 83 failed with test_assembly 20 | MEASURED |
| 3 | Plan counts 148 rows | `tests/plan_lint.py` reads 148 rows, 0 problems; my row parser reads 147 (C-06 does not split into six cells on a bare `|` count; the lint cell parser handles it) | MEASURED |
| 4 | Outline "58 lines (194 file lines)" ungraded | The 194 sits in `step8.75_engineer_outline_r2.md` line 47, not in the outline; the outline has 58 topic lines (10 R, 10 TM, 8 ST, 8 FC, 3 CN, 7 L/U, 10 T, 2 X) and 208 file lines (wc -l) | MEASURED |
| 5 | Pass runs: g1 to g4 | Reran today: `release/release_check.py` exit 0 (0 failures, 31 built parts, 50.7 %); `tests/test_release_check.py` 40 passed; `tests/test_step8_overlap.py` 65 passed; `tests/test_step8_parts.py -k "R16 or W9 or control_rating or (W5 and tower) or S5 or W3_envelope_within_layout"` 34 passed; `tests/test_assembly.py -k holder_nut` 2 passed; `tests/test_plan_lint.py` 13 passed, 1 skipped; `tests/plan_lint.py` 148 rows 0 problems. Parity test not run | MEASURED |

## Defect table (13)

| # | Location | Grade | Text now | Source reads | Exact fix |
|---|---|---|---|---|---|
| 1 | Plan R-04 (Requirement) | DIFFERS | "at T 0.6 409.412 against 409.44, 7.4e-5" | 2 pi x 0.6 x 0.3258 / 0.003 = 409.4124; (409.44 - 409.4124) / 409.44 = 6.75e-5 | replace "7.4e-5" with "6.8e-5" (5.3e-5 for T 0.59 is right: 5.26e-5) |
| 2 | Plan O-17 Source | WRONG LOCATION | "DN 61 (c) (D16 lamp in the cell box, loadcell.lamp_hole_d)" | `gameplan.md` DN 61 (c) reads "Load-cell cable entry: 3 cell leads + 1 supply, one M20 gland"; it names no lamp. The D16 lamp is `params.yaml` line 804 `loadcell.lamp_hole_d` (16, ASSUMED) and `release/bom.md` line 58 | replace "DN 61 (c)" with "`params.yaml` `loadcell.lamp_hole_d` (line 804); `release/bom.md` line 58" |
| 3 | Plan Corrections row 8 (line 26) | WRONG LOCATION | "`ring.lobe_r_out`, `ring.lobe_half_width` 40 ... MEASURED" | Neither key is a leaf of `params.yaml` (`ring` has no lobe key). They sit in `docs/sketches/proposed_params.yaml` lines 88 and 89 (262 and 40, status ASSUMED). Bbox 493.8 x 492.0 is MEASURED (`drill_ring.json`: x +-246.8987, y -230.0 to 262.0); 265.04 = hypot(262, 40) is DERIVED | name the file: "`ring.lobe_r_out` 262 and `ring.lobe_half_width` 40 (`docs/sketches/proposed_params.yaml` lines 88 to 89, ASSUMED); bbox 493.8 x 492.0 (`parts_cache/step8/drill_ring.json`, MEASURED); 265.04 DERIVED"; tag "MEASURED, ASSUMED, DERIVED" |
| 4 | Plan Corrections W-5 | DIFFERS | "the probes, STEPs and release tables read 2026-12-10 04:31:11 ... every probe JSON `run_started_epoch` reads 02:35:09" | 18 of 35 `output/step8/*.step` read 04:31:11 (the rest 2026-12-08 22:02:17 to 2026-12-10 02:04:07, `foot_saddle.step` and `t_joint.step` 2026-12-09 18:34:40, `t_crossbar.step` and `t_stem.step` 21:21:08). Release tables: `bom.md`, `print_list.md`, `basement_hours.md` 04:31:11; `assembly_order.md`, `cut_list.md`, `drilling_templates.md`, `weld_list.md` 02:57:29. `run_started_epoch`: step8_parts, sweep, overlap, fcstd 02:35:09; step8_assembly 03:22:59; step8_fcstd_controls 05:18:51 | replace the sentence with "the step8 probe JSONs, `bom.md`, `print_list.md` and `basement_hours.md` read 2026-12-10 04:31:11, the other four release tables 02:57:29, the STEPs 2026-12-08 22:02:17 to 2026-12-10 04:31:11; `run_started_epoch` of step8_parts, sweep, overlap and fcstd reads 02:35:09, step8_assembly 03:22:59" |
| 5 | Plan R-16 Source | WRONG LOCATION | "DN 62 (d) (rapid cap 450 rpm; capture 150 rpm)" | DN 62 (d) states "unloaded rapid capped at 450 rpm"; no 150 rpm. "150 rpm" is `gameplan.md` line 133 and `step8_ratings.json` `capture_lift_motor.basis` | "DN 62 (d) (rapid cap 450 rpm); `gameplan.md` line 133 (capture 150 rpm)" |
| 6 | Outline TM5 bracket | WRONG LOCATION | "[`loadcell.lamp_hole_d`; DN 61 (c)]" | DN 61 (c) is the cable entry. Lamp: `loadcell.lamp_hole_d` 16 (`params.yaml` line 804) and DN 55 (7) "enable lamp" | "[`loadcell.lamp_hole_d` params line 804; DN 55 (7)]" |
| 7 | Outline Corrections row 6 | DIFFERS | "grep isolator, lockout, supply, driver: 0 hits" | `release/bom.md` line 58 (cell box Note) holds "1 supply": 1 hit for "supply". isolator, lockout, driver: 0 hits | "grep isolator, lockout, driver: 0 hits; 'supply' 1 hit (line 58, the supply lead in the cell box note, not a 24 V supply row)" |
| 8 | Outline Corrections row 11 | DIFFERS | "no release step uses it" (+125) | `release/assembly_order.md` line 41 (L2) reads "Ring at park (+125)" | "`assembly_order.md` line 41 (L2) still prints '(+125)'; the writing wave replaces it with the parking position" |
| 9 | Outline section 10, OPEN-6 | DIFFERS | "no release step uses it" (+125) | same, line 41 | same wording as #8 |
| 10 | Outline R3 bracket | NO SUCH SOURCE | "(hacksaw, drill press, hand drill, jigsaw, mill, lathe, taps, a heat-set insert iron, hex keys and wrenches) [`bom.md`; DN 63 (q)]" | `bom.md` lists no tool. `basement_hours.md` Rates names hacksaw, jigsaw, drill press, hand tap, mill, lathe, heat-set insert (an operation, no iron). DN 62 (a): "drill press and hand tools, a mill or lathe". "hand drill", "heat-set insert iron", "hex keys", "wrenches" appear in no file | bracket "[`basement_hours.md` Rates; DN 62 (a); DN 63 (q)]"; list "hacksaw, drill press, jigsaw, mill, lathe, hand taps and hand tools" |
| 11 | Outline FC1 | MISQUOTED | "the counts to lay out are the bill of materials fastener rows less their spares [`bom.md` Fasteners; plan O-10]" | Plan O-10 now reads "equals the `bom.md` Fasteners Qty (spares are bought on top)"; Qty excludes spares (M6 x 22 Qty 44 = 36 + 8, Spares 5; roll-in 108 = 36 + 42 + 8 + 16 + 6, buy 10 packs). FC2 to FC8 use Qty | "the counts to lay out equal the bill of materials fastener Qty column; spares are bought on top" |
| 12 | Outline section 9, row O-10 "How" | MISQUOTED | "agreeing with the bill of materials less spares" | same as #11 | "equal to the bill of materials Qty; spares are bought on top" |
| 13 | Outline TM10 bracket | WRONG LOCATION | "far flank ... bottom end of a rail is its factory end at the column foot [`drilling_templates.md` Members]" | Members rows hold "bottom end face" and "inboard face" of the column. "far flank" is `bom.md` line 95 and `assembly_order.md` line 26; "factory bottom end down" is `assembly_order.md` line 25 (step 11) | "[`assembly_order.md` step 11 and step 17; `bom.md` line 95; `drilling_templates.md` Members]" |

## Job 1: the 18 defects re-graded against the committed repo

| Item | Grade | Reading |
|---|---|---|
| 1 C-03 | VERIFIED | `step8_sweep.json`: 12 pairs at 6.00 at dz -90, -70 (x8), -50, -40, -40 (range -90 to -40); 3 pairs at 7.50 at -500, -500, -320; 36 exceptions, each `gap_mm` equals `min`; 571 - 36 = 535 pairs at least 10.0; kinds bracket 144 + bridge 21 = 165 older pairs, least 10.0 |
| 2 R-01 | VERIFIED | `jackscrew_bar_buckling.sf` 9.084; 18 keys; RATINGS_DUE 10 ids, 7 outside |
| 3 R-16 | VERIFIED (number); see #5 | Pcr 3657.1 N, SF 9.084; critical 2896.7 rpm, capacity 2317.3, SF 5.15; d3 6.0 gives 390.0 N; 2 x 402.61 = 805.2 |
| 4 Y-01 | VERIFIED | `te_` 304, jig 785, total 1089; DERIVED 209 |
| 5 K-12 | VERIFIED | `bom.md` lines 48 to 64: 17 rows; no status column |
| 6 P-11 | VERIFIED | `params.yaml` mtime 2026-12-10 16:30:59; step8 probes 04:31:11; step8_parts `run_started_epoch` 02:35:09 |
| 7 W-5 | still defective | mtime fixed; the two further sentences differ (#4) |
| 8 Pinned line 781 (tower margin) | VERIFIED | row deleted; the pin reads tower print z 299.0 only; P-12 and DN 63 (t) (2) agree |
| 9 Pinned line 806 | VERIFIED | overlap tolerance DECLARED (DN 63 (t)) |
| 10 W-10 | VERIFIED | DECLARED, Sean 2026-12-10 |
| 11 line 240 | VERIFIED | now line 239: "C-09 tolerance 1.0 mm3 (`overlap_rules.TOL`, DECLARED, DN 63 (t))"; `TOL` 1.0 |
| 12 Pinned line 791 | VERIFIED | "interference 1.0 mm3 (DN 63 (t)); LLM-PLM 7.4 gives 0.01" |
| 13 P intro | VERIFIED | 297.0 h, json 2026-12-10; groups sum to 297.0 |
| 14 C-15 | VERIFIED | 14695.761 / 15380 = 95.551 %; plan reads 95.55 % |
| 15 C-10 | VERIFIED | 3348 records at 0.0 of 76559 (instance x Quinn id x pose) |
| 16 G-04 | VERIFIED | column_a 1408848.768, t_stem 589857.274 |
| First-pass P-11 | VERIFIED | row 6 |
| First-pass Pinned tower margin | VERIFIED | row 8 |

Residual search of the plan: "9.083", "290" as te_ count, "16 rows" (bom), "08:46", "3 378", "95.5 %", "1 408 786", "589 831", "margin 1.0": 0 stale hits. The line "297.7 h after D-1, 297.6 h after the S-4 apply" (V-11) is history and matches the outline's validation record.

## Job 2: rows and lines `step8.75_se_plan_fix.md` and `step8.75_engineer_outline_r3.md` list

Plan, VERIFIED unless named in the defect table:

- R-08: DN 63 (f) quote "with the N5 axial credit" verbatim; `column_foot.basis` "N5 x 30 mm = 55.0 N m" (1832.41 x 0.03 = 54.97); `test_control_rating_basis_must_state_the_credit` exists and passed; NEW test id absent, RED-expected stands.
- R-01 lists: RATINGS_DUE 10 ids named correctly; the 7 outside have no test; control capacity 250 on load 100 passes, 199 fires.
- F-19: fourth check at `tests/plan_lint.py` line 117 ("PASS row cites ..., which does not exist under tests/"); `test_F19_control_dangling_test_id_on_pass_row_fires` exists; 13 passed, 1 skipped. "(26 problems)" for the reviewed file: UNVERIFIED (the stored copy `step8.75_se_plan_orig.md` is absent and its test skips).
- G-26: collar r 90.6588, hole r 82.4988, overlap 8.16 (90.6588 - 82.4988), 164.9976 + 16.32 = 181.3176, underside 302.8891 less plate top 302.1391 = 0.75, area 4438.964; r 90.0 gives overlap 7.50 and fires (`holder_nut_catch_errors`, `collar_r < hole_r + need - 0.01`); `holder.json` (2026-12-09 18:02) bbox +-90.659; "173.0 to 181.3" is before and after (`step8.75_engineer_holder_d1.md`: 172.998, 181.318); 2 tests pass.
- P-06 and W-1 (H3): `_over_cap_text()` and `_tower_total_text()` read the json (`tests/test_release_check.py` lines 56 to 67); 297.0 - 41.7 + 50.0 = 305.3; 297.0 x 20 / 15 = 396; `total_machine_h_one_collet_size` 242.1 = 297.0 - 6/7 x 64.1; groups sum 297.0; 40 passed.
- G-22: top_bracket 75.7 x 119.397 x 63.0, bottom_bracket_a 230.7 x 97.15 x 135.0, tower 299.0 on a, b, c, largest extent of any instance 299.0; "margin rule P-12" gone.
- B-3: `step8.75_engineer_defects.md` line 243 names the 1.0 allowance ASSUMED; `release_check.py` lines 19 to 20 `PRINT_MAX` and `HOURS_CAP` 300.0 literals.
- H4 set (P intro, Pinned 781, 791, 806, W-10, C-09, C-14, B-3): DN 63 (t) items (1) to (5) match each edit.
- C-09: "0 pairs at TOL or more": max `overlap_mm3` over 571 pairs 0.0; relief +0.848 in DN 63 (t) (3).
- O-16 and controls: DN 55 (7) "park pin, block, flag and switch dropped" and DN 55 (8) "Gear guard deleted" verbatim; no "park block", "floor anchor" in release files; "wood" hits only "plywood" and "wood screws".
- O-10: `bom.md` Qty column excludes spares (see #11, #12).
- F-23: `output/topend/` holds `renders/` only; Quinn's note line 9 quote verbatim; `test_P0_jig_scope_drops_only_te_sections` and TE-P1, TE-P2 exist; `tests/test_process_repo.py` absent (NEW).
- O-08 Source, K-17 Source, family map, Appendix A heading: outline lines CN3, ST4, TM7, T2, TM4, FC8, X1 exist; C4 checks template PNG files (`release_check.py` lines 376 to 381); DN 63 (p) quote and B-7, B-8 exist.
- Appendix B Q3: `bom.md` line 48 Owned "6 owned (4 kit + 2 ordered 2026-12-08)", line 49 qty 6, spares 2, "8 owned".
- C-03 controls: zero 535 pairs; known-bad test exists.
- K-03: `cut_list.md` lines 9 to 11 and `bom.md` lines 14, 32, 34 read 1540, 952, 644 whole; "cut to" hits are `bom.md` lines 21 and 52 (jackscrew).
- R-03: 3 x 402.61 + 63.668 x 9.81 = 1832.4131; 63.67 gives 1832.4327; old 3 x 409.44 + 624.60 = 1852.92; 20.49 N high, 1.12 %. R-04 apart from #1: 402.589, 5.26e-5, 409.412.
- S-07: `guide.lift_block_count` 1, `guide.stab_block_count` 1, x 3 = 6; `bom.md` line 49 qty 6, spares 2, "8 owned"; ruling 6 quote verbatim (gameplan line 55).
- S-12: `test_G1_nut_stop_travel_with_relief_is_10_01_and_without_relief_about_4` docstring reads 46.0 to 40.0, 10.01, about 4.0; named tests exist in `test_assembly.py`, `test_thread_clamp.py`, `test_collet_family.py`, `test_step7_assembly.py`; `tests/probes/probe_step8_stand_poses.py` absent, as the row says.
- Pinned values: anchor_z 1037.94, length 830.72, bar_length 841.72, thread_start_z 1072.94, anchor_bearing_z 1052.94, rail_z [584.5, 1784.5], lift_rail_z [589.5, 1789.5], rail_overrun 249.5, height_total 299.0, skirt [17.5, 14.0], capture_margin 5, top_wall_floor 2.0, pad_coplanar_tol 0.05, foot_z [1012.94, 1022.94], carrier_bolt_z [1042.94, 1055.94], collar.od 181.3176, f_stall_up 402.61, rated_load 1832.41: all equal live params.

Outline, `step8.75_engineer_outline_r3.md` items:

- O1 CN2: 102 = 36 + 42 + 8 + 16; 6 + 96 (`bom.md` lines 108, 109): VERIFIED.
- O2 ST4, CN3, TM7, R10, L0, T3, FC4, Q3 row: DN 63 (p), (q) wording matches; `bom.md` lines 48, 49: VERIFIED.
- O3 FC5 shim: `bom.md` has no shim row (0 hits); `descent.shim_set` [0.1, 0.2, 0.5] params line 663, source text "steel shim thicknesses": VERIFIED.
- O4 FC2: 36 + 42 + 8 + 16 = 102, `bom.md` line 108: VERIFIED.
- O5 FC8: 630.16 = `guide.stroke` (params line 726) = `upper.park_stroke` (line 37): VERIFIED.
- O6, O7, O9, NOTE O-4: text matches DN 63 (q); VERIFIED.
- O8 L2, TM8: params lines 32 (500.0), 36 (953.0), 37 (630.16), 42 (24.84), 723 (5): VERIFIED; L2 and TM8 read as written (see #8, #9 for the +125 sentence).
- NOTE O-1 T3: VERIFIED. NOTE O-2 FC6: 9 bearings and grease, `bom.md` lines 59, 63: VERIFIED. NOTE O-3 R2: `release/topend/` holds `_dryrun` and `gen_topend_release.py`, no `drilling_templates.md`: VERIFIED.
- Corrections 1 to 5, 13 to 18: row 1 O 12, T 11, K 13 (plan parse); 297.6 at `print_list.md` lines 3 and 25; 299.0 at line 18; 841.72 at params line 755, `cut_list.md` line 29, `basement_hours.md` line 44; 110.4, day 25, day 15 at `basement_hours.md` lines 145 to 147, 185; 58 and 208 lines: VERIFIED. Row 12 six jaw couplings: Quinn's note (`gameplan.md` lines 4, 23) VERIFIED; 3 lift-motor couplings `bom.md` line 60 VERIFIED. Row 6 and row 11: defects #7, #8.

## Job 3: left-over rows and outline numbers

| Item | Grade | Recomputed |
|---|---|---|
| Plan C-14 | VERIFIED | `overlap_rules.PLACEHOLDER` 54 keys, 133 pairs, `TOL` 1.0; `step8_overlap.json` 266 built, 200 Quinn, 2872 pairs measured, 1225 overlap records (all at least 1.0 mm3, all placeholders), 22 shadowed, 270 distinct built and Quinn pairs among the records; `step8_sweep.json` `overlap_pairs_measured` 368, `open_overlap` empty; 65 overlap tests pass; carrier report section 3 and DN 63 (j) (cell_shift 41: 32 + 41 = 73, 62 + 41 = 103) match |
| Plan F-22 | VERIFIED | 34 FCStd in `parts_cache/step8`; probe `step8_fcstd.json` 34 parts, 266 instances: 99 Body, 167 Part::Feature, the Part::Feature instances all in `fastener_heads` and `fastener_heads_mov`; `motor_keepout` is a Body; FP-1 to FP-12 listed in the test header; 2501 passed in `run_g2.log`; every named control exists. Parity test not run |
| Plan F-23 | VERIFIED | see Job 2 |
| Plan F-24 | VERIFIED | per-file counts 20, 30, 4, 1, 2, 4 = 61 (`run_g3.log`), 17 (`run_g4.log`), 78 total; consolidation 83 recorded; all 16 test files named exist |
| Outline FC2 to FC7 | VERIFIED | every count equals `bom.md` lines 94 to 131 (FC2 102, 16, 42, 44, 86, 4; FC3 96, 6, 6, 6, 24, 6, 12, 120, 12, 6; FC4 24, 12, 18, 9, 3, 22 N m, 12, 12, 12, 18, 12, 24; FC5 6, 6, 12, 12, 12, 3, 6, 6, 12, 12; FC6 12, 12, 24, 3, 3, 9, 12, 6; FC7 4); except FC1 (#11) |
| Outline TM8 | VERIFIED | 130.16 = 630.16 - 500; 505.00 = 500 + 5; sweep `dz_range` [-500, 135.16] |
| Outline ST4 170.99, 262, 265.04 | VERIFIED | `descent_post_c` and `descent_pad_c` bbox y max -170.99; `drill_ring` y max 262.0; hypot(262, 40) = 265.036 (the 40 is ASSUMED, #3) |
| Outline T10 | VERIFIED | `bom.md` lines 21, 52, 86: Tr14x3 RH, 1000 mm; line 52 still reads "buy with machined ends if offered" |
| Outline correction row 10 | VERIFIED | `top_guide.stop_face_z` text "= 11.0"; gameplan line 137 "10.00" |
| Outline 58 vs 200 lines | VERIFIED | 58 lines; 208 file lines now |
| Outline R5 to R7, T1 to T9, coverage rows | VERIFIED | 110.4, 297.0, 3.0, 37 in 10, 50.7 %, 31 built parts, 42 plywood rows (`drilling_templates.md` P1 to P42), K-15 7.427 kg (5941.7 cm3 x 1.25), K-11 108 and 10 packs, T5 6216 mm, all plan row ids exist |
| Outline TM1, TM2, TM3 | VERIFIED | `bom.md` rows 18, 30 (12 mm and 20 mm 6061-T6 plate); `assembly_order.md` step 14 parts; validation Corrections 8 |

## UNVERIFIED (no source on disk; not counted as defects)

- Outline R7 and section 11: `basement_hours.md` Phases lists seven assembly codes A0 to A6; the outline names eight stages. The writer's mapping (A5 to Arms and load cells plus Lift stack; A6 to Core stand plus Cables and dry run) is not stated in any file.
- F-19 "26 problems" (stored copy absent).
- Standards and vendor sheets: ISO 4762, 4032, 7089, 7093-1, 7379, 10511, 273, 10642; DIN 7984, 975, 103, 51502, 6319; ASME B18.6.1; ASTM D1785; EN 60423; NEMA ICS 16; HIWIN, Dold, Schaeffler, StepperOnline, PZRT, 8020 sheets; d3 10.5 from DIN 103 (R-16).

## Zero control

`tests/test_plan_lint.py::test_F19_control_dangling_test_id_on_pass_row_fires` fires on a planted `test_ZZ_dangling_id`. Grader checks: R-04 recompute reads 6.75e-5 against the plan's 7.4e-5 (fires); R-04 5.26e-5 against 5.3e-5 (clean); O-17 DN 61 (c) text read from `gameplan.md` line 301 (no "lamp").
