Corrections to the brief

Tags: MEASURED, DERIVED, DECLARED, ASSUMED.

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "Nothing else" in params.yaml beyond anchor_z, bar_length, capture_margin, lift_rail_z, rail_overrun | Seven more keys move because the anchor stack is built from them or from Quinn boxes: `jackscrew.length` 825.72 to 830.72 (top guide held at 1868.66; the brief's bar 841.72 needs it, capture_margin study C-A), `jackscrew.thread_start_z` 1077.94 to 1072.94, `loadcell.carrier_bolt_z` [1047.94, 1060.94] to [1042.94, 1055.94] (carrier to anchor block bolts must stay coaxial), `loadcell.foot_z` and `loadcell.web_z_top` -5 (text keys of the carrier), `jackscrew.anchor_bearing_z` 1057.94 to 1052.94 (expr), `guide.stroke` expr gains `- guide.capture_margin` (value 630.16 unchanged) | MEASURED (built bbox) |
| 2 | "Quinn's anchor top 1153.99 to 1148.99" follows from `jackscrew.anchor_z` | The anchor block, carrier and screw bottom are built from Quinn's solids (`lift_stack.dims`: `anchor_a` bbox, `bracket_anchor_c`, `loadcell_foot_c`, `screw_end_a`), not from `anchor_z`. Lowering the key moved only the motor. `build_parts/lift_stack.py` now computes `adz = anchor_z + D + anchor_allowance - Quinn anchor top` (-5.00) and applies it to those four Quinn-sourced z values; `pd_jackscrew.py` the same. Tests: W3 envelope rows for anchor_block, loadcell_carrier and jackscrew bottom read `layout_dz` (-guide.capture_margin) | MEASURED |
| 3 | Load-cell seat group moves with the stack (study C-A) | Not moved. `loadcell_seat` is in the parallel batch list, so the seat keys `loadcell.seat_leg_z`, `seat_shelf_z`, `clamp_bolt_z` (and `cell_z`) stay. Built seat bbox z 969.99 to 1059.99 unchanged. Physical consequence: the carrier foot is 5 lower than the cell it carries (cell is Quinn's fixed solid). Question 1 below | MEASURED |
| 4 | "frame_upper for column, rails and tower" | frame_upper also rebuilds the column. The column came out +62.144 mm3 each (true 30-6060 arcs from the 8.75.8c preflight fix, not S-4); not installed, `output/step8/column.step` and `parts_cache/step8/column.json` stay as before. The repo column STEP predates `common.py` arcs | MEASURED |
| 5 | Sweep pair count "336" | Sweep records 571 pairs (574 before this run). Five pairs left the recorded set (drill_ring and link_socket_90_top against anchor_block/anchor_cover, bbox now beyond the 100 mm record limit), two entered (head_linksocket_210_bot_0 and head_linksocket_330_bot_1 against anchor_cover). 336 is the added-static count at the earlier run | MEASURED |
| 6 | Release numeric cells: print_list.md and basement_hours.md | Also edited the bar cut length 836.72 to 841.72 in release/bom.md (2 cells), cut_list.md, drilling_templates.md, basement_hours.md l.44 and release/gen_release.py (5 strings): the shop would cut the bar 5 short. `report_assumptions.md` gained two rows and the counts line (P7 test: `guide.capture_margin`, `descent.pad_coplanar_tol`) | MEASURED |
| 7 | Plan total vs the D-1 agent | Plan total 297.6 h, D-1 agent 297.7 h: tower 41.8 to 41.7 h | MEASURED |
| 8 | Buckling "K and length from the keys in params and the Step 3 numbers" | K 0.7, E 210 GPa, d3 10.5 from plan row R-16 (no params key; d3 DIN 103 DECLARED, text not on disk, plan U-3; E, rho, K, 0.8 working ratio ASSUMED). Length is `jackscrew.length` 830.72; the bearing-to-bearing span is 800.72 (guide_bearing_z 1853.66 less anchor_bearing_z 1052.94), the record is the conservative one | DERIVED |

1 Pins first, red

Edits to tests/test_step8_parts.py (each tagged Step 8.75 S-4, DN 63 (o)): `rail_z_errors` and `test_R5_rail_ends_per_rail_...` (lift rails [589.5, 1789.5], stabilizer [584.5, 1784.5], read per instance; the rail row's shared bottom_z and top_z rules removed); `LIFT_END_GAP_MIN` 10.0 and `block_margin_errors(margin=)` used for the lift block in test_R2 (stabilizer margin stays 0); test_R3 capture = `core.length_capture` + `guide.capture_margin` (505); `test_S4_capture_margin_anchor_stack_and_bar_follow_the_ruling` (capture_margin 5 DECLARED, anchor_z 1037.94, bar 841.72, top guide 1868.66, stroke 630.16, park 953, stop.height_z 322.84, rail_overrun 249.5 equals lift rail top less column top); `tower_insert_count` split per rail; controls added to `test_control_block_margin_stroke_and_position_fire` (gap 5.00 fires at margin 10, capture 505 on the old anchor fires, anchor 5 lower passes, a lift rail at stabilizer height fires, a stabilizer rail raised fires). Ratings: `RATINGS_DUE` gains `jackscrew_bar_buckling` and `jackscrew_bar_critical_speed`, `test_R16_...` recomputes both, `test_control_bar_buckling_and_critical_speed_fire` (d3 6.0 fires, rapid 2400 rpm fires).

Red run (before params, code, rebuild): `9 failed, 4 passed, 265 deselected` (R2 x3, R3 x3, R5, S4, control_tower_insert_count) and `3 failed, 9 passed, 270 deselected` (W9 x2 new ratings, R16). Files: _scratch/cutjig/m875_w4_s4_apply/red_summary.txt, red_summary2.txt.

2 Params (each edited key tagged `[Step 8.75 S-4, Design Note 63 (o)]`)

| key | old | new |
|---|---|---|
| jackscrew.anchor_z | 1042.94 | 1037.94 |
| jackscrew.bar_length | 836.72 | 841.72 |
| jackscrew.length | 825.72 | 830.72 |
| jackscrew.thread_start_z | 1077.94 | 1072.94 |
| jackscrew.anchor_bearing_z (expr) | 1057.94 | 1052.94 |
| loadcell.carrier_bolt_z | [1047.94, 1060.94] | [1042.94, 1055.94] |
| loadcell.foot_z, web_z_top | [1012.94, 1022.94], 1065.94 | [1007.94, 1017.94], 1060.94 |
| guide.capture_margin (new, DECLARED) | - | 5 |
| guide.stroke (expr adds - guide.capture_margin) | 630.16 | 630.16 |
| guide.lift_rail_z (new, DERIVED) | - | [589.50, 1789.50] |
| guide.rail_z (stabilizer, text only) | [584.50, 1784.50] | same |
| tower.rail_overrun | 244.50 | 249.50 |
| guide.rail_length text | lift z_S 665.55 to 1865.55 | stabilizer 665.55 to 1865.55, lift 670.55 to 1870.55 |

Addendum: `descent.pad_coplanar_tol` 0.05 mm DECLARED, source "Sean 2026-12-09, DN 63 (p)"; `access.head_clear_radius`, `access.key_sector_deg`, `access.key_arm_length` source text appended "kept by Sean, value unchanged [Step 8.75, Design Note 63 (p)]", values 25, 60, 150 and status ASSUMED unchanged.

Code: `frame_upper.py` (lift rail z0 and hole list per rail), `tower.py` (insert holes per rail, chamfer start above the higher lift rail top), `lift_stack.py` (adz, correction 2).

3 Rebuild (STEP path, STEP8_OUT_DEV scratch, then copied)

`STEP8_PARTS=frame_upper,tower,lift_stack,step8_heads`, `STEP8_BUILD_OK 41.2 s`. Scratch copy of output/step8 and parts_cache/step8 taken first (_scratch/cutjig/m875_w4_s4_apply/before/). Installed only the parts that changed.

| part | change (MEASURED, parts_cache json) |
|---|---|
| anchor_block (block and cover x3) | bbox z -5.00 both ends; volume equal (block z_S 1118.99 to 1141.99, cover to 1148.99) |
| jackscrew x3 | bbox z min 1112.99 to 1107.99, top 1949.71 unchanged; volume +769.690 mm3 |
| liftmotor x3 | z -5.00 (1034.99 to 1106.99); volume equal |
| loadcell_carrier x3 | z -5.00 (1088.99 to 1141.99); volume equal |
| motor_keepout x3 | z -5.00 (987.99 to 1082.99) |
| rail: rail_lift x3 | z +5.00 (670.55 to 1870.55); rail_stab x3 unchanged (665.55 to 1865.55) |
| tower x3 | volume -6081.173 mm3 each (1,167,201.7 to 1,161,120.5): chamfer starts above the raised lift rail top; bbox unchanged (z 1603.55 to 1902.55, 299.0 tall); 8 M4 inserts per tower, lift row 5 up |

Must not have changed and did not: loadcell_seat, top_guide, descent_arm, descent_post, descent_pad, cleat_block, fastener_heads, fastener_heads_mov (JSON volume and bbox equal; STEP not installed). Changed with no S-4 cause: column (+62.144 mm3, arcs), not installed (correction 4). None of the parallel-batch parts (foot_saddle, t_joint, loadcell_box, cleat_block, descent_arm, descent_post, loadcell_seat, roller_carrier, link_pipe, link_socket, drill_ring, stabilizer_ring, top_bracket, bottom_bracket, stand_receiver, wingnut) was rebuilt or altered; loadcell_seat holds out of the change (correction 3).

4 Probe, sweep, ratings, tests

- `probe_step8_parts.py` rerun after the rebuilds: `PROBE_OK 266 instances 1375.7 s`; no STEP newer than `results/probes/step8_parts.json` (find -newer empty), so `test_W5_printed_within_build_volume[foot_saddle]` reads clean.
- Sweep: `COVERAGE_OK 18 static, 120 moving, 2160 added pairs`, `SWEEP_OK 571 pairs 1332.0 s`. 36 pairs under 10.0, all carrying the named exception (S-1 24: 12 at 6.0, 12 at 6.946; S-2 12: 3 at 7.5, 9 at 8.0); `open_under_g_min` = []. Least swept gap per added part: anchor_block 6.0 (S-1), jackscrew 7.5 (S-2), liftmotor 10.0 (bottom_bracket, dz 30), top_guide 11.0 (drill_ring), tower 14.866 (drill_ring); all equal the pre-run values. Pairs moved: anchor_cover_a vs stabilizer_ring 15.268 to 12.795 (top_stop), head_stabbracket_x_4 vs anchor_cover 43.09 to 39.89 (the largest drop), roller_carrier vs anchor_cover 42.93 to 40.40; anchor and carrier pairs to top_bracket and its heads gained +5. rail_lift vs top_bracket 13.00 at all five poses (probe min_dist, unchanged by the raise).
- Capture room and rail-end gap by arithmetic on the built bboxes (test_R2, test_R3, z_S):

| | before | after |
|---|---|---|
| anchor cover top | 1153.99 | 1148.99 |
| lift block centre (top_bracket block_zc) | 1694.69 | 1694.69 |
| capture room = (block_zc - 30.7) - (cover top + 10) | 500.00 | 505.00 |
| lift rail z_S | 665.55 to 1865.55 | 670.55 to 1870.55 |
| lift block end gap at top_stop (dz 135.16) | 5.00 | 10.00 |
| stroke room (rail top - cover top - 10 - 61.4) | 640.16 | 650.16 |
| stabilizer block end gap at capture_end | 6.14 | 6.14 |
| guide.stroke, bore feed, upper.park_z, stop.height_z | 630.16, 24.84, 953, 322.84 | same |
| jackscrew anchor_z / bar bottom z_S | 1042.94 / 1112.99 | 1037.94 / 1107.99 |

- `python build_parts/step8_ratings.py`: two entries added, no existing SF moved (the old file lacked nothing else to change).
- tests/test_step8_parts.py: `282 passed in 23.36s` (red: 12 rows above). tests/test_release_check.py `40 passed in 38.26s` after one literal string edit (`tower hours total 41.8` to `41.7`, test_broken_table_is_red[hours_each_times_qty]). tests/test_params_bom.py `209 passed, 4 failed` (P7 x3 and P10_height: two new DECLARED keys not in report_assumptions.md), then the 6 P7 and P10_height rows `6 passed` after the two rows and the counts line (DECLARED 140, DERIVED 207, total 783) went in. `python release/release_check.py`: `release_check: 0 failures in 0 of 7 families; 31 built parts read`.

5 Longer bar (DERIVED, record in results/step8_ratings.json)

Bar 841.72, free span `jackscrew.length` 830.72, Tr14x3 root d3 10.5 (I 596.7 mm4), E 210 GPa, rho 7850 (ASSUMED steel), fixed (anchor bearing pair) to pinned (guide bearing), K 0.7.

| record | load | capacity | SF | against |
|---|---|---|---|---|
| jackscrew_bar_buckling | 402.61 N (liftload.f_stall_up) | Pcr 3657.1 N | 9.08 | rating.sf_min 2.0 holds; jackscrew.buckling_sf 3 holds |
| jackscrew_bar_critical_speed | 450 rpm (liftmotor.rapid_rpm_max) | 0.8 x critical 2896.7 = 2317.3 rpm | 5.15 | rating.sf_min 2.0 holds; loaded capture lift at 150 rpm gives 15.4 |

Span 800.72 between bearing centres would give higher figures. The plan row R-16 quotes 2898 and 2318; the record reads 2896.7 and 2317.3 (first-mode constant 3.9266, plan text used a rounder constant). The rapid cap 450 rpm sits 6.4 times below critical. Plan row owed and named: R-16 (records written; row status moves from RED-expected to PASS).

6 Print plan

`freecadcmd build_parts/print_plan.py` `PRINT_GEOM_OK 37`; `python build_parts/print_plan.py`. Only the tower group moved: solid 3501.6 to 3483.4 cm3, extruded 796.8 to 795.1 cm3, hours 41.8 to 41.7 (13.93 to 13.90 each), mass 1.459 to 1.451 kg, print bbox 299.0 tall unchanged. Plan total 297.7 to 297.6 h (D-1 agent's number 297.7); one collet size 242.2 to 242.1 h; margin to the 300 h cap 2.4 h. Files refreshed: results/step8_print_geom.json, step8_print_time.json.
Release cells edited (old to new): print_list.md l.3 plan 297.7 to 297.6; tower row mass 1.459 to 1.451, hours each 13.93 to 13.90, total 41.8 to 41.7; l.21 total 297.7 to 297.6, margin 2.3 to 2.4, one size 242.2 to 242.1; l.25 297.7 to 297.6; order table tower 41.8 to 41.7, cumulative 108.1/136.4/158.4/177.1/202.6/220.0/233.0/242.2/297.7 to 108.0/136.3/158.3/177.0/202.5/219.9/232.9/242.1/297.6; l.41 297.7 / 242.2 to 297.6 / 242.1. basement_hours.md l.145 297.7 to 297.6, l.147 297.7 / 242.2 to 297.6 / 242.1, l.44 bar cut 836.72 to 841.72. bom.md (2 cells), cut_list.md, drilling_templates.md, gen_release.py (5 strings): 836.72 to 841.72. Not edited: bom.md l.38 tower "42.0 h planned" (stale since D-1, now 41.7) and l.20 holder "16.6 h planned" (17.4); release_check does not read them.

7 Jackscrew FCStd

`pd_jackscrew.py` first run without the flag logged `STEP8_PD_DIVERGED`: volume 123139 vs expected 123908, bbox Z extent 836.72 vs 841.72, minimum corner off 5 mm. Authorized rebuild, one run, jackscrew only (DN 63 (o)): `STEP8_PD_REBUILD=1`; log line `PREFLIGHT jackscrew/jackscrew_a: DIVERGED ['params changed since the FCStd was built (3 key(s): jackscrew.anchor_z 1042.94 -> 1037.94, jackscrew.bar_length 836.72 -> 841.72, loadcell.carrier_bolt_z ...)'` (b, c the same); `STEP8_PD_OK jackscrew 3 bodies jackscrew_a:123908.435 jackscrew_b:123908.435 jackscrew_c:123908.435 params b376b1dc4abb (28 keys) 29.4 KB 5.7 s`. `probe_step8_fcstd.py`: `STEP8_FCSTD_PROBE_OK 34 parts, 22 FCStd found`. Parity: `tests/test_step8_fcstd_parity.py -k jackscrew`: `29 passed`.

8 Hand-back items for the orchestrator

- Parallel batches that read `lift_stack.dims()` (loadcell_seat, descent_arm, descent_post, cleat_block, top_guide conversions) record `loadcell.carrier_bolt_z` in their params slice (and `jackscrew.anchor_z`, `anchor_allowance` through the new `adz`); the FCStds written at 23:13 to 23:14 hold the old values. Their preflight reports "params changed" at the next rebuild and their stored hash differs; rerun them or accept the logged divergence.
- `docs/blockout/blockout_check.py`, `docs/blockout/blockout_2026-12-07.md` and `docs/sketches/checks_s1.py` still carry the 1042.94 and 1153.99 figures (not touched).
- Stale text in `build_parts/tower.py` docstring ("skirt 18.5"), noted by the D-1 agent, still there.
- `parts_cache/step8/holder.20261209-180228.FCBak` and ignored FCBak files remain.
- research/quinn solids are read-only: Quinn's `anchor_a`, `bracket_anchor_c`, `loadcell_foot_c`, `screw_end_a` still carry the old z; the build applies -5 in code.

Message to Quinn (plain terms)

Your anchor top moves down 5 mm, 1153.99 to 1148.99 (anchor block, motor, coupling, carrier and screw bottom 5 lower), for 5 mm of capture margin (capture room 505.00). Nothing else of yours moves; the lift rails go up 5 on our side.

Questions for Sean

1. The load-cell seat, cell z and clamp strip stay put, so the carrier foot sits 5 below the cell it carries. Lower the seat group 5 as well (loadcell.seat_leg_z, seat_shelf_z, clamp_bolt_z, cell_z; column clamp holes and the seat clamp heads move; loadcell_seat is in a parallel batch)? Yes needs the batch to finish first.
2. Rail-end gap 10.00 assumes the lift block is held to 10 at every pose, not only top_stop; the suite pins 10.00 at all five poses (top_stop is the least). Intended?

Files changed

params.yaml; tests/test_step8_parts.py; tests/test_release_check.py (one string); build_parts/frame_upper.py, tower.py, lift_stack.py, step8_ratings.py, pd_jackscrew.py; output/step8/{anchor_block,jackscrew,liftmotor,loadcell_carrier,motor_keepout,rail,tower}.step; parts_cache/step8/ the same seven .json and jackscrew.FCStd; results/probes/step8_parts.json, step8_sweep.json, step8_fcstd.json; results/step8_ratings.json, step8_print_geom.json, step8_print_time.json; release/print_list.md, basement_hours.md, bom.md, cut_list.md, drilling_templates.md, gen_release.py; report_assumptions.md; this report. Working files: D:/Unleashed Robotics/_scratch/cutjig/m875_w4_s4_apply/ (before/ holds the pre-change copies).
