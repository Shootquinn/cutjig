## Corrections to the brief

Tags: MEASURED (read or run today), DERIVED (arithmetic on those), DECLARED (ruling or Design Note).

| # | Brief says | Reading | Tag |
|---|---|---|---|
| 1 | 3c: 3 x 402.61 + 63.67 x 9.81 = 1832.43 N | `w.moving_mass` is 63.668: the live-key recompute is 1832.41 N; 1832.43 uses the rounded 63.67. R-03 tolerance 0.05 N covers both. Stored 1852.90 is 20.5 N high either way | DERIVED |
| 2 | 3d: drill ring bbox 493.8 x 492.0 against OD 460, cause found in 8.75 | Arithmetic from `drill_ring.json` features gives the lobe envelope: lobes at 210 and 330 deg, 80 wide, to r 262 reach x = 262 cos 30 + 40 sin 30 = 246.9; y runs -230 (plate) to +262 (lobe at 90 deg). Both match the probe bbox. Not confirmed against the STEP; G-25 requires disc and lobe datums in the probe | DERIVED |
| 3 | 4: the 113 value pins | 113 is cluster CL-PIN (P11 to P18, P19, P20). Seven more pins of the same kind (P21, hand-written-file text) sit outside the cluster; they are listed in the same table (120 ids) | MEASURED |
| 4 | 4: A (8) follow the triage disposition | Triage rows T-039, T-047, T-050 read "keep; rename or retire per T-039" (EXPECTED-RED pending 8.4). The 8.4 build landed the T frame (952 x 644); the map retires the three ids and maps them to G-03, G-05, G-06. The reviewer confirms | DERIVED |
| 5 | 4: E (5) REWRITE as NEW rows | A1b maps to NEW row G-32; the C9a control to NEW row R-15; the C2 control to NEW row G-28; the rule-arithmetic test to NEW row G-27; T7 to the existing row R-11. Disposition rewrite on all five | DERIVED |
| 6 | Plan B F-row header: lint row F-20 | The row is F-19; F-20 and F-21 are rows added here | MEASURED |
| 7 | Plan A pins link placement 0.05 mm; plan B 0.01 mm | ASSEMBLY.md line 36: Classes C and P "0 +/- 0.01"; the 0.05 is the base to frame row only. C-11 pins 0.01 mm and 0.01 deg, ASSUMED for links | MEASURED |
| 8 | Plan A pins the 300 mm print envelope ASSUMED, plan B DECLARED | `params.yaml` `printed.envelope_max` status is ASSUMED; ruling 12 states the 300 mm. The pin follows the leaf and names ruling 12 | MEASURED |
| 9 | Plan A Y-02 counts 138 / 395 / 39 / 205 / 777 | params leaves today: 138 / 397 / 39 / 206 / 780 (DECLARED / ASSUMED / VERIFIED / DERIVED / total); `results/p2_counts.json` agrees on 138, 206, 780 | MEASURED |
| 10 | Inventory: 497 retire candidates | Map: retire 377, review 81 (63 pins with a covering row, 18 Step 6 mark ids), keep 796 (57 pins with no covering row), rewrite 6. 120 of the 497 are pending (pins), not retired | MEASURED |
| 11 | Inventory: keep ids are green evidence | 239 keep ids in the six Step 3 to 7 test files that are not synthetic controls read json dated 2026-11-24 (before Step 8), an L 32 and Step 3 receiver and nut build; the triage shows C2 failing on the same json at volume ratio 0.14 to 0.16. Green here does not describe the 8.x collets, wingnut or stand_receiver. Rows G-28 to G-31, C-13, S-12, R-15 carry the flag; 8.75.10 reruns them on 8.x probes | MEASURED |

The plan file carries the full Corrections section: 17 stale Echo Site Registry rows, plan A corrections A-1 to A-16, plan B corrections B-1 to B-15 and merge corrections M-1 to M-11.

## Row counts per section

| Section | Draft | Merged away | Added | Final |
|---|---|---|---|---|
| Y | 11 | 0 | 2 | 13 |
| G | 24 | 0 | 8 | 32 |
| C | 12 | 0 | 1 | 13 |
| S | 10 | 1 | 2 | 11 |
| R | 13 | 0 | 2 | 15 |
| P | 11 | 0 | 2 | 13 |
| K | 16 | 2 | 0 | 14 |
| T | 14 | 0 | 0 | 14 |
| O | 27 | 0 | 0 | 27 |
| F | 19 | 2 | 2 | 19 |
| total | 157 | 5 | 19 | 171 |

Target 190: met (171).

## Merges and conflicts resolved

| Surviving row | Merged from | Settled how |
|---|---|---|
| G-22 | S-08 | one requirement: every printed instance fits 300 per axis; S-08 cases `[top_bracket]`, `[bottom_bracket]` carried into G-22 |
| S-07 | K-05 | one requirement: 6 blocks used, 2 spare, none bought; params side and BOM side in one row |
| R-13 | K-16 | reason-not-printed on metal rows: one requirement, one BOM cell ("Why not printed") |
| C-11 | F-10 | ledger tolerance 0.01 mm and 0.01 deg against ASSEMBLY.md line 36 (A drafted 0.05, B 0.01) |
| Y-10 | F-13 | divergence demo: one test in `tests/test_process_repo.py` |

| Conflict | Settled against | Result |
|---|---|---|
| Pose offsets: registry park +125, top_stop +130; plan A built 130.16, 135.16 | `step8_parts.json` notes and `step8_sweep.json` `dz_range` (DN 63 (h)) | C-01 pins 130.16 and 135.16; registry rows listed stale |
| Columns R 290 (registry) against R 311 | `params.yaml` `frame_upper.radius` 311.0 | pin 311; Quinn's solids stay 290 (`QUINN_R`) |
| N5 1852.90 (registry, params) against the live keys | `liftload.f_stall_up` 402.61, `w.moving_mass` 63.668 | R-03 pins the recompute 1832.41 N; build defect 3c |
| DN 63 (f) foot SF 2.40 against ratings file | `results/step8_ratings.json` `column_foot` SF 2.049 (skins only) | R-06 pins 2.049; DN 63 (f) text stale |
| Collet L 96 (registry) against 112 | `collet.length` [112, 112] | pin 112 |
| Tie ring r 200 to 326 against 290 to 347 | `frame_upper.tie_plate_r_in`, `tie_plate_r_out` | pin 290 to 347 |
| Star frame (registry) against T frame | `frame.members` X 952, S 644 | pin T frame, star void |
| Jack screw bar 831.56 against 836.72 | `jackscrew.bar_length` | pin 836.72 |
| Print envelope tag ASSUMED (A) against DECLARED (B) | `printed.envelope_max` status ASSUMED | pin ASSUMED, ruling 12 named |
| Link placement tolerance 0.05 (A) against 0.01 (B) | ASSEMBLY.md line 36 | 0.01 mm, 0.01 deg, ASSUMED |

IDs: F-01 to F-09 and every other draft ID that survives keep their number (F-01 to F-08 are cited by the tests written at 8.75.1 and 8.75.4). F-10 and F-13 are merged away and listed under Merges in the plan; the lint accepts them as references. K-09 lost its record-and-STEP clause (G-01 holds it). G-04, G-22, C-05, C-11, S-03, S-07, R-01, R-03, R-06, R-09, R-13, Y-04, Y-09, Y-10, F-11, F-18, F-19 had text changed; baselines of F-01 to F-03 and F-05 now note the Wave 1 results.

Rows kept apart that read alike (different artifact under test): G-03 and K-01, K-02; S-06 and K-04; G-22 and P-03; C-01 and F-11.

## Retire pending review

Recommendation for every id below: RETIRE. Covering row `none` ids stay KEEP in the map until the fresh reviewer (8.75.7) and Sean rule. Per-id detail (key names) is in the map file; the table groups by test and covering row.

| Test group | Ids | Requirement pinned | Covering plan row | Recommendation | Map disposition | Keys |
|---|---|---|---|---|---|---|
| `P11_key_present` | 11 | Step 3 Designer keys exist (thread, receiver, holder) | G-02 | RETIRE | review | thread.lead_in_length, thread.land_width, receiver.register_bore_radius, receiver.register_depth, receiver.key_slot_width, receiver.key_slot_depth, receiver.key_offset_deg, receiver.spigot_od, holder.flange_thickness, holder.key_width, holder.key_height |
| `P12_key_present` | 10 | Step 3 nut, washer and load keys exist | G-02 | RETIRE | review | nut.washer_pocket_od, nut.washer_pocket_depth, nut.arrow_length, nut.arrow_depth, nut.tommy_hole_dia, nut.tommy_hole_count, nut.tommy_hole_depth, nut.release_dead_turn_deg, nut.washer_window_count, nut.washer_window_width |
| `P12_key_present` | 5 | Step 3 nut, washer and load keys exist | none | RETIRE | keep | nut.tommy_bar_length, nut.release_marker, washer.retention, loads.nut_torque_abuse, loads.hand_force_bar |
| `P13_key_present` | 9 | Step 3 wingnut, witness, steady-rest, access keys exist | G-02 | RETIRE | review | wingnut.wing_count, wingnut.wing_root_width, wingnut.wing_tip_width, wingnut.wing_thickness, wingnut.edge_radius, witness.zone_high, witness.scale_pitch, witness.wrong_collet_band_low, witness.wrong_collet_band_high |
| `P13_key_present` | 14 | Step 3 wingnut, witness, steady-rest, access keys exist | none | RETIRE | keep | wingnut.wing_height, wingnut.hand_clearance, wingnut.sweep_clear_radius, wingnut.turns_to_clamp, witness.step_per_family, rest.roller_dia, rest.arm_length, rest.swing_clear_radius, rest.close_handle_length, rest.hold_open_detent, rest.height_rule, access.key_sector_deg, access.key_arm_length, access.head_clear_radius |
| `P14_key_present` | 10 | collet relief, foot ring, core seat, rim notch, label, chamfer, lip, colour, tensile keys exist | G-02 | RETIRE | review | collet.relief_hole_dia, collet.foot_ring_width, collet.core_seat_height, collet.core_seat_width, collet.rim_notch_width, collet.rim_notch_depth, collet.label_height, collet.label_depth, collet.bore_lip_radius, collet.colour |
| `P14_key_present` | 6 | collet relief, foot ring, core seat, rim notch, label, chamfer, lip, colour, tensile keys exist | none | RETIRE | keep | collet.rim_notch_count, collet.label_text_format, collet.file_name_pattern, collet.chamfer_lead_in, collet.chamfer_floor, strength.tensile_design |
| `P15_key_present` | 18 | base, tray, caddy, gauge, bracket, bolt-down keys exist | none | RETIRE | keep | base.plate_thickness, base.spigot_hole_dia, base.slot_width, base.slot_length, tray.length, tray.width, tray.depth, tray.lip_z, tray.drain_dia, tray.floor_slope_deg, tray.drain_plug, gauge.register_plug_dia, gauge.length, bracket.face, bolt_down.method, bolt_down.count, bolt_down.floor_fastener, bolt_down.head_access |
| `P15_key_present` | 2 | base, tray, caddy, gauge, bracket, bolt-down keys exist | G-02 | RETIRE | review | caddy.socket_clear, caddy.socket_depth |
| `P16_key_present` | 7 | hardware T-nut and printed-bracket keys exist | none | RETIRE | keep | hardware.tnut_thread, hardware.tnut_type, hardware.adjust_interface, hardware.tnut_fit_30series, hardware.printed_bracket_file, hardware.printed_bracket_slot_width, hardware.printed_bracket_slot_pitch |
| `P17_key_present` | 4 | stop pad, collar and upper clearance keys exist | none | RETIRE | keep | stop.pad_width, stop.pad_length, stop.collar_top_z_min, upper.load_clearance |
| `P18_changed_value` | 9 | values changed at Step 4 hold their new figure | S-02 | RETIRE | review | stop.g_stop, core.min_exposed, stop.collar_top_z, stop.height_z, icd.stop_height, stop.height_range, stop.start_z, upper.park_z, upper.park_stroke |
| `P18_changed_value` | 1 | values changed at Step 4 hold their new figure | K-12 | RETIRE | review | hardware.bracket_sku |
| `P18_changed_value` | 4 | values changed at Step 4 hold their new figure | K-11 | RETIRE | review | hardware.tnut_sku, hardware.tnut_thread, hardware.tnuts_per_bracket, hardware.tnut_fit_30series |
| `P19_tensile_renamed` | 1 | one-time rename guard | none | RETIRE | keep | - |
| `P19_no_reference_to_old_tensile_name` | 1 | one-time rename guard | none | RETIRE | keep | - |
| `P20_merged_duplicates_absent` | 1 | one-time merge guard | none | RETIRE | keep | - |
| `P21_printed_bracket_measured` | 1 | printed-bracket measured text in a hand-written file | K-08 | RETIRE | review | - |
| `P21_handwritten_file_carries_measurement` | 6 | fixed text in hand-written files | K-08 | RETIRE | review | bom_purchased.md-PZRT 3030, bom_purchased.md-29.2, reference/vendor_sources.md-step3_engineer_hardware_confirm, ASSEMBLY.md-29.2, research/quinn/gameplan.md-PZRT 3030, report_assumptions.md-hardware.tnut_fit_30series |

Total 120 ids (113 in cluster CL-PIN, 7 P21 pins).

## Rows turned RED-expected for build defects 3a to 3g (hand to the Engineer)

| Defect | Row IDs | Build fix in 8.75 | Zero control | Known-bad control |
|---|---|---|---|---|
| 3a sweep coverage | C-05 | extend `tests/probes/probe_step8_sweep.py` so every required static part has a pair per moving part it can meet (anchor_block, liftmotor, top_guide, jackscrew, tower today absent); moving set adds drill_ring, stabilizer_ring, link_pipe, link_socket | 165 pairs present are found; after the fix the required set is covered | copy with one part dropped (each of five, and a bracket pair) fires naming the part |
| 3b capture-lift record | R-09 (read by R-01) | `step8_ratings.py` writes `capture_lift`: demand 0.355, capacity 0.42, margin 0.065, SF 1.18, `exception`, DN 62 (d) reference, grease rule; `rating_errors` reads the exception by name | record as written reads as the named exception | live JSON (no key), blank reference, mu 0.20 (0.436 above 0.42) |
| 3c N5 | R-03, R-14 | `stop.rated_load` and source text recomputed from the live keys (1832.41 N); `icd.column_foot_moment`, `descent.cleat_moment` and the N5 ratings rerun | old F_stall 409.44 reproduces 1852.92 | live 1852.90 (gap 20.5 N); cleat moment 266.7 against the recompute |
| 3d drill ring bbox | G-25 | probe records disc, lobe and bbox-purpose datums; text of `frame_upper.tie_plate_r_in` and datums agree; cause of 493.8 against 460 found | plain disc r 230 reads 460 x 460 | lobed ring read as OD 460 |
| 3e stale registry rows | Y-09 | orchestrator rewrites the 17 rows listed in the plan Corrections table; `tests/test_echo_sites.py` written at 8.75.10 | g_min, sf_min, datum A rows match | live registry (17 disagreeing rows) |
| 3f zero margins | S-11, P-12 (S-03 reads S-11) | each row states its minimum; ASSUMED 0.0 with an OPEN flag to Sean until ruled | margin 0.00 at minimum 0.0 | margin -0.1; margin 0.00 at minimum 1.0; z 300.1 |
| 3g D-1 collar | G-26 | `collar.od` 181.3176 (DERIVED, DN 63 (m)), holder rebuilt; `test_A1` rewritten on holder and wingnut datums (T-143) | collar r 90.659 passes | live holder r 76.2; collar r 82.0 |
| 3g D-2 collets | G-27 (and G-28 C6, P-06 rerun) | 7 collets regenerated to the params rule (c 10.50 to 4.15, lip 1.0), print plan rerun; `test_C11` stays and goes green | d100 c 6.65 with lip 1.0 | live c 2.5 on all 7 |

Other RED-expected rows added or kept at the merge: G-32 (test_A1b rewrite), G-28 volume reference (T-147), G-29 wingnut thread tests (T-152, T-155), R-15 control rewrite (T-150), G-04 volume check, S-07 params count, R-13 reason cell, C-11, Y-10 and the F, K, T, O rows drafted RED-expected.

## Open flags for Sean (recommended pick first)

- S-11 capture margin: pick minimum 0.0 (the built room is 500.00; any positive minimum moves the anchor or the bracket). Rows S-03, S-11.
- P-12 tower margin: pick minimum 0.0 (z 300.0 fills the bed; a positive minimum shortens or splits the tower). Rows P-12, G-22.
- G-27 collet rule: pick the params rule as ruled in DN 63 (m); if C6 (minimum wall at the cone top) fails after regeneration (the triage measured 1.2 mm at d100 at the rule value), the rule returns to Sean.
- G-32 `access.*` keys (ASSUMED): pick keep the hand-tool access requirement and confirm the three values.
- G-31 marks (scale, tick, release arrow, witness line): whether the shipping holder, wingnut and stand_receiver carry them is not read; 18 ids sit at review.
- T-032 strap (triage T-157): the test retires; Sean confirms no strap is built (none in `release/bom.md`).
- C-05 reach 100 mm for the required static set is ASSUMED (least gap 10); the reviewer may tighten it.
- `printed.envelope_max` status: ASSUMED in params, declared by ruling 12; a Design Note can move it to DECLARED (Y-01 tag check).

The sketch or section PNG for each question is not produced at the merge; the orchestrator attaches the view path when it poses them.

## Id map

`research/sean/cr_scratch/step8.75_se_idmap.json`: 1260 ids in inventory order; keep 796, retire 377, rewrite 6, review 81; 233 ids carry plan_row null (retired with no replacing row, plus 57 pins with no covering row).

Plan rows that no inventory id maps to directly (NEW tests written red first at 8.75.10, or rows carried by an id mapped to a sibling row): C-01, C-04, C-05, C-06, C-08, C-10, C-11, C-12, F-01, F-02, F-03, F-04, F-06, F-07, F-09, F-11, F-14, F-15, F-16, F-17, F-18, F-19, G-01, G-17, G-18, G-19, G-25, K-03, K-10, K-13, K-14, K-15, O-02, O-03, O-04, O-05, O-06, O-07, O-08, O-09, O-10, O-11, O-12, O-13, O-15, O-16, O-17, O-18, O-19, O-20, O-21, O-22, O-23, O-24, O-25, O-26, O-27, P-02, P-04, P-07, P-08, P-09, P-11, P-12, R-02, R-03, R-04, R-05, R-08, R-09, R-10, R-12, R-14, S-03, S-05, S-07, S-09, S-11, T-04, T-06, T-07, T-10, T-11, T-12, T-13, T-14, Y-03, Y-04, Y-05, Y-06, Y-09, Y-10.

Retire classes: triage C 57 nodes retired with the triage reason (T-145 to T-155); triage A 8 (T-157 five retire with replacements; T-039, T-047, T-050 retire as above); D 8 (G-26 rewrite 1, G-27 keep 7); E 5 rewrite; B 1 keep (rerun `probe_common_guard.py`, T-142). Sketch-era frozen checks, block-out rows and step scripts (DN 57, 58) retire with the inventory reasons.

## Lint and reconcile

- Plan lint (F-19 function, `D:/Unleashed Robotics/_scratch/cutjig/m875_w2_merge/plan_lint.py`) on `research/sean/jig_test_plan.md`: 171 rows, 0 problems. Known-bad control (copy with a duplicate ID and a row with no Source): fires (3 problems). The lint checks six cells, unique ID, source location, allowed baseline, AUTO file existence, zero and known-bad controls named per row or in the section controls, no hardware test words, UNVERIFIED tags resolve and every closing-list item is cited.
- Reconcile (`.../m875_w2_merge/reconcile.py`): 1260 inventory ids, 1260 map entries, 0 errors. Zero control (clean map): passes. Known-bad controls: one id deleted, a retired id with no reason, a plan_row G-99, a duplicated id: each fires.
- Log: `D:/Unleashed Robotics/_scratch/cutjig/m875_w2_merge/reconcile_run.log`.

## Sources read at the merge

Read and removed from the UNVERIFIED list: operational guide A.10 items 2 and 7; `step8.6.1_engineer_close.md` lines 23 to 24 (DN 63 (f) figures); `step8.6.5_designer_gate.md` rows T-F1, T-F2 (lines 65 to 66); gameplan lines for DN 46, 47, 58, 60, 62 (d), 63 (a) to (m); the Echo Site Registry; `accumulator.md` headings; `parts_cache/step8/motor_keepout.json` and `drill_ring.json`; ASSEMBLY.md lines 36 to 64; `step8.75_engineer_finder.md`, `step8.75_se_parity_test.md`; `params.yaml` leaves named in the plan. Still marked: U-1 to U-8 in the plan (test bodies of the Step 3 to 7 files, ASSEMBLY.md remainder, standards, vendor sheets, template PNGs, Quinn solids, two Quinn cr_scratch files).

Blocked: nothing.
