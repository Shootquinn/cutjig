# Step 1.5 (b): overlay re-base, S6 spec, S1 to S4 spec edits (The Engineer, 2026-11-29)

## Corrections to the brief

1. **C2 against A9.** Design Note 37 C2 sets the lift motors to NEMA 17 about 0.6 N m holding; A9 says the S3 load table governs F_stall at 1029.54 N with Quinn's 933 N inside the band. Both hold only at T 0.45. At `liftmotor.holding_torque` 0.6 (entered, C2) the S3 table computes F_stall 457.57 / 376.29 N per screw, 1372.72 / 1128.86 N total at mu 0.15 / 0.20 (DERIVED). Quinn's 933 N falls below the band. S3-2 stall_up reads 1363.77 / 457.57 = 2.98 against SF 3 (DERIVED): red. Returned for a ruling (section 7, item 1).
2. **B3 with A8.** Hanger 17.71 kg and stabilizer 2.0 kg in W (B3) bring W to 69.81 kg (DERIVED). The A8 lateral case (W plus the 100 N couple, 275.28 N on the worst screw) then reads 1363.77 / 503.56 = 2.71 against SF 3 (DERIVED): red. At W 50.10 kg (no hanger) it reads 3.11. Returned for a ruling (section 7, item 2).
3. **B2 with G1 keys.** The Designer's key table (A2) moves `guide.radius` to 255, `guide.rod_od` to 30 and the bushings to LM30UU for the G1 rods. B2 rules rails on tied members, so those rod keys have no role; they stay at their S1 r10 values marked NO ROLE, and new `guide.rail_*` / `guide.carriage_*` keys carry the rails. No value on file sizes a rail or carriage: the HGR15 / HGH15CA class values are Engineer stand-ins for the Designer (section 7, item 4).
4. **K2 citation rule.** K2 refuses DECLARED without `[CP §n, mm:ss]` or `[DN23]`. Quinn's 12.1 values enter as ASSUMED with the source text "DECLARED by Quinn; overlay status ASSUMED under the K2 citation rule". A citation form for Quinn 12.1 needs a K2 change with its own Z and B (section 7, item 9).
5. **The Designer's W items.** The Designer's table lists `ring.mass` 4.2, `pinion.mass` 0.4, support box 1.2 each; W 49.90 (Loftsman, ruled basis) uses 2.97, 0.5, 1.084. The overlay carries the Loftsman values, since W 49.90 is the number every ruling quotes (DECLARED in Design Note 37 through the merged sheet). Designer sign-off item (section 7, item 10).
6. **Mixed addendum basis.** `gear.od` 337.15 is the equal-addendum OD; `pinion.outer_diameter` 65.99 is the Gleason OD (Loftsman 1.5 (a) 4.3). The overlay carries both as ruled (A2) with `pinion.addendum` 5.064. The drawn pinion toe (`place.r_in` = r_toe - m sin gamma) reads 137.83 against the handoff 137.72. The Designer picks one basis per set at the (b) sign-off.
7. **S3 deps.** `--stale` reports the S1 r10 and S3 r9 deps script SHA-256 changed (`s1_side_poses.py`, `s3_jackscrew_section.py`). Both files carry mtime 2026-11-29 16:48, before this pass (MEASURED); this pass did not edit any script. The spec and spec_read SHA differences are this pass.

## 1 Overlay changes

`docs/sketches/proposed_params.yaml`, re-based in one pass. Counts against the accepted overlay (MEASURED by a flatten compare): **142 leaves added, 38 values moved, 36 leaves marked NO ROLE, 2 re-sourced at the same value** (`drill.length`, `drill.bore_ceiling_above_tip`), 0 removed. Every z_F value enters drill-relative: `drill.cap_top_above_tip` = `drill.length + drill.cap_length` = 928.50 (DERIVED), and each z_F key carries `expr: drill.cap_top_above_tip + z_F`. K2 expr lint: 58 expr leaves agree within 0.05 (MEASURED). `jackscrew.efficiency` gained its expr (eta at mid mu, 0.3287 against 0.33, DERIVED). One DERIVED leaf without expr remains: `liftload.core_mass_capture` 10.4 (Quinn register, density 2648 implied against params `core.density` 2400: an expr would read 9.42; section 7, item 11).

**Moved (38).** Old to new, status after the value.

| Key | Old | New | Status |
|---|---|---|---|
| drill.mass | 8 | 35.16 (CF-PC 26.51 in drill.mass_cfpc) | ASSUMED (Quinn DECLARED) |
| drill.head_length | 106.369 | 70 | ASSUMED (C1) |
| drill.rpm | 60 | 30 | ASSUMED |
| ring.position_above_tip | 130 | 840.5 (expr cap_top - 88) | DERIVED |
| ring.clearance_bore | 200 (expr bearing.od) | 260 | ASSUMED |
| ring.mass | 6 | 2.97 | ASSUMED |
| ring.motor_mount_height (NO ROLE) | 23.5 | 15.4 (expr re-evaluated) | DERIVED |
| gear.tooth_count / pitch_diameter / pitch_angle / od | 60 / 250 / 71.565 / 252.64 | 96 / 336.0 / 80.538 / 337.151 | ASSUMED / DERIVED x3 |
| gear.toe_tip_above_pinion_axis (NO ROLE) | 28.23 | 19.616 (expr re-evaluated) | DERIVED |
| pinion.tooth_count / pitch_angle / pitch_diameter / outer_diameter | 20 / 18.435 / 83.33 / 91.24 | 16 / 9.462 / 56 / 65.99 | ASSUMED / DERIVED x3 |
| pinion.r_toe / r_heel / hub_length | 96.54 / 125 / 15 | 138.41 / 168.832 / 8.5 | DERIVED / DERIVED / ASSUMED |
| pinion.axis_above_ring_top | 52 | 44.0 (expr gear.apex_above_tip - ring.position_above_tip - ring.thickness) | DERIVED |
| pinion.motor_body / motor_r_in | 57 / 142 | 57.2 / 257.83 | ASSUMED |
| jackscrew.pitch_radius | 160 | 205 | ASSUMED |
| jackscrew.anchor_z | 265 | 975.5 | ASSUMED |
| jackscrew.top_guide_z / anchor_bearing_z / guide_bearing_z | 1165 / 280 / 1150 | 1875.5 / 990.5 / 1860.5 | DERIVED |
| jackscrew.thread_start_z / thread_end_z | 300 / 1120 | 1010.5 / 1830.5 | ASSUMED |
| frame_upper.member_length / member_length_rail | 1213 / 1225 | 1923.5 / 1935.5 | DERIVED |
| liftmotor.holding_torque | 0.45 | 0.6 | ASSUMED (C2) |
| liftsync.switch_r_in / switch_r_out / lever_r_tip | 190 / 210 / 182 | 235 / 255 / 227 | ASSUMED |
| guide.type / count / top_support | rods, 2, rod ties | rails on tied members, 3, top tie | ASSUMED (B2) |

**Added (142), by namespace** (MEASURED): drill 33 (cap, socket, dowels, barrels, sleeve, flange, pilot, bolts, rod, hex, mass_cfpc), pinion 21 (addendum, iris axis, NEMA 17, stub shafts, bushings, couplings, masses, material), gear 15 (module, apexes, tooth corners, iris bevel heights and radii, material), hanger 15, supportbox 12, stabilizer 11, race 10, guide 8 (rail and carriage class, carriage mass, lateral_allowance 0.79, e_align 0.2), frame_upper 7 (stop_pad_theta 168, top_tie_clear 10, top_tie_z 1991.245, member_I 3.0e5, member_I_designer 2.6e5, member_E 69000, stock_decision), ring 6 (r_base 230, lobe_r_out 262, lobe_half_width 40, ear_r_out 310, ear_half_width 15, ear_theta_offset 11.95 DERIVED), iris_flange 4. Derived hanger values: drop 752.0, strut horizontal 203.654, strut length 779.09, mass 17.71 kg, stiffness struts only 25.39 N/um (all DERIVED by expr); Loftsman geometry 13.0 (ASSUMED, reported).

**NO ROLE (36)**, values kept so the accepted S1 r10 to S4 r2 scripts, `check_stack.pose_vars` (reads `drill.top_block_length`) and fixtures load; read by no 1.5 spec; retire at Step 4: `drill.top_block_*` (3), `ring.od`, `ring.motor_mount_*` (3), `ring.gear_seat`, `ring.pinion_support`, `ring.bearing_seat`, `ring.guide_lug_*` (2), `bearing.*` (8, A3), `guide.angle`, `guide.radius`, `guide.rod_od`, `guide.length`, `guide.bushing_*` (6), `gear.bore`, `gear.mass`, `gear.hub`, `gear.hub_mass`, `gear.toe_tip_above_pinion_axis`, `gear.back_face_above_pinion_axis`. `loads.axial_design` (params) is read by no spec (A3); `checks_s3.loads` and `checks_s4.reported` still read it until the (c) code change (section 7, item 7).

## 2 s6_spec summary (rows, chains, reported items)

`docs/sketches/s6_spec.yaml`: **84 rows**, view section_yz (plane x = 0, viewer +X, u = +Y, A1), pose capture_end, three Axes: `section` (top-end close-up, z_F -150 to +100), `section_full` (whole drill), `inset_plan`. Row axes (MEASURED): 16 top only, 12 full only, 35 inset only, 21 in two or three Axes. Every row carries id, name, shape (the Designer's 1.5 (a) section 3 notes), kind, axis, place / plan_poly, z_rule, section class, label, neighbours (class, g_min, source), sense, chain, moves. Shared rows carry their X1 fields from one definition (the canonical rows, or s3_spec.yaml for the screw side).

Rows: drill_axis (stub row); drill_head, drill_tube, sleeve, inner_barrel (other developer), back_cap (sub-artists dowels, psru), drill_flange, drill_bevel, v_insert, race (balls), arc_insert, iris_bevel, iris_flange (pin), rod, flange_bolts; stabilizer_ring, roller_a to _c, six hanger struts (hanger_90_30, _90_150, _210_150, _210_270, _330_270, _330_30, kind strut with `ends` and a plan strip); ring, ring_lobe_a to _c, support_box_a to _c, pinion_a to _c, iris_pinion_a to _c, motor23_a to _c, motor17_a to _c, motor_shaft_c, pinion_axis_c; drill_stub_c, iris_stub_c, four bronze bushings, two jaw couplings; nut_housing_c, nut_c, screw_c, frame_upper_c, guide_c, bracket_guide_c; inset rows screw / nut_housing / frame_upper a, b, rail / carriage / ring_ear / tie_post a to c, top_tie_ab, _bc, _ca; callout_iris (A15, K9), callout_cutter_joint (A11), callout_hanger (B3, A12).

**Checks S6-1 to S6-11** (P1 and P1S merged, A6), each with rule, Z, B and source in `s6_checks`: S6-1 flange-to-cap joint; S6-2 both bevel sets (apex miss 0.00, tan 6.000, Loftsman hand values); S6-3 torque chain (rails as the anti-rotation member); S6-4 weight chain and excluded pairs; S6-5 stall-down chain on both base routes (long core by the S3 record, short core by the S4 record inside S6-5, A5; exclude drill mesh and rod); S6-6 stall-up at the designed top stop (proposal: nut-housing top against the top-guide block underside, overtravel 24.16 DERIVED from the drawn rows, A10); S6-7 lateral chain (force to the rails, moment to the screws, stabilizer branch through the six struts); S6-8 ring-guide displacement gate, both models carried (section 7, item 3); S6-9 iris chain to the spider-face interface, hex engagement 22.1, K9 callout; S6-10 constraint tally (rails over-cover x, y, rz: the release goes to the Designer); S6-11 senses.

**Chains (6):** torque 21 links, weight 19, stall_down 26 (two routes), stall_up 6, lateral 13 (force and moment branches), iris 10. Link kinds: face, face_record, thread, one_body, fastened, declared, plus mesh, rolling, journal, interface (new; Z and B at (c)). Certifier lint (`checks_s6.chain_spec_issues`) reads 0 issues (MEASURED).

**Reported items (16):** s6_ratio, s6_drill_torque, s6_iris_torque, s6_reaction_torque, s6_pinion_forces, s6_race_fault, s6_wear_drop, s6_hanger_stiffness (reported at r1, gated at the designed-hanger revision, A12), s6_guide_deflection, s6_frame_sway, s6_coax_a, s6_highest, s6_members_stock, s6_W, s6_f6, s6_clearances. `figure_note` and `not_drawn` (10 entries) name pinion sets a, b, the off-plane balls and bolts, PSRU internals, the iris (other developer), the rails and rollers off the plane, and the base parts (S6-5 reads S3 and S4).

**Skeleton:** `docs/sketches/checks_s6.py` (STUB_EXPECT guard K1, K2, K3, K5, X1, SYM; red K4, K6 to K9, S6-1 to S6-11, RPT; STUB_CAUSE; SOURCES; K_CHECKS K1 to K9; RECORD_SET = (): no S6 side file is read downstream; `_s3_loads` records s3_spec.yaml on ctx.specs_read when read, A7). `docs/sketches/stubs/s6_stub.py` draws the drill axis only.

## 3 S1 to S4 spec edits

Applied to `docs/sketches/s1_spec.yaml`, `s2_spec.yaml`, `s3_spec.yaml`, `s4_spec.yaml`; status lines name the 1.5 (b) edits and the sign-offs due. Comments outside edited rows kept; edited rows re-emitted (their inline comments dropped). S3's YAML anchors (&id001 / &id002) replaced by the equivalent `{use: s1_5b_base}` / `{use: fixed_g10}` entries.

| Spec | Rows deleted | Rows added | Rows edited |
|---|---|---|---|
| S1 (69 rows) | drill_top_block, bearing, gear, gear_hub, motor_mount_a/b, guide_lug_a/b, guide_bushing_a/b, guide_member(_b), guide_tie_a/b (14) | back_cap, drill_flange, drill_bevel, iris_bevel, stabilizer_ring, ring_lobe_a/b, support_box_a/b, iris_pinion_a/b, motor17_a/b, rail_a/b, carriage_a/b, ring_ear_a/b, tie_post_a/b, top_tie_ab, descent_arm (23) | ring (r_base section, lobes, ears), drill_head (70, senses), drill_tube (outer barrel), keepout (z_max drill_top), descent_stop / post (theta 168, arm), pinion_a/b, motor23_a/b, motor_shaft_a/b; rubric, descent_stop text, not_drawn, figure_note, fixed_g10 group |
| S2 (90 rows) | as S1 plus motor_mount_c (14) | the S1 set for a, b, c plus top_tie_bc, _ca (33) | ring, keepout, drill_tube, descent rows, pinions, motors, sightline_f6 (stabilizer ring governs F6), S2-3 / S2-4 gear row to drill_bevel, S2-5a fixed list (rails, descent_arm), part_list, reported text, not_drawn, figure_note |
| S3 (71 rows) | drill_top_block, bearing, gear, gear_hub, motor_mount_c; load_cut renamed load_stall_down | back_cap, drill_flange, drill_bevel, iris_bevel, stabilizer_ring, ring_lobe_c, support_box_c, iris_pinion_c, motor17_c (9) | ring section_u (housing reaches the rim; +u to r_base, lobe c), ring_ref (r_base), keepout, drill_head, drill_tube, pinion_c, motor23_c, motor_shaft_c, load_tension_c; load_cases, S3-1, S3-2 cases and expected, S3-3, chains, question, reported text, part_list, not_drawn, figure_note |
| S4 (20 rows) | none | none | reported item kept_axial text (stall-down fault; A3) |

S4: no row expression changes; drill_head and drill_tube_stub move by the head-length key (section 6), a drawn change: S4 r3 (A14).

## 4 S3 load table and chains

`load_cases` rewritten (A3, A4, A8, A9, B3, C2). W_kg term list (Loftsman 1.5 (a) 2.1 with three carriages for two bushings, plus stabilizer and hanger): 69.81 kg, 684.82 N (DERIVED); W without stabilizer and hanger 50.10 kg; ring side (W less drill.mass) 34.65 kg. F_stall at T 0.6: 457.57 / 376.29 N per screw (mu 0.15 / 0.20). Lateral couple 100 x 846.5 / (1.5 x 205) = 275.28 N on the worst screw (lever: tip to the carriage plane at the ring mid-plane; rigid ring, carriages take no moment).

| Case | Per screw (N) | Segment below the nut | Flag | P_cr / F (P_cr 1363.77 N) |
|---|---|---|---|---|
| static | 228.27 | compression | s3_2 | 5.97 |
| capture_lift | 262.28 | compression | s3_2 | 5.20 |
| retract_bind | 328.27 (cap 457.57) | compression | s3_2 | 4.15 |
| static_lateral (W and T only, A8 premise) | 503.56 | compression | s3_2 | **2.71, fails SF 3** |
| stall_up | 457.57 | compression | s3_2 | **2.98, fails SF 3** |
| stall_down | 457.57 / 376.29 | tension | s3_1 | S3-1 |

All DERIVED. Stall-down: kept parts 3 F_stall + W = 2057.54 / 1813.68 N; iris mesh and race 3 F_stall + ring side = 1712.62 / 1468.76 N, 570.87 / 489.59 N per iris pinion; scaled to Quinn's checks, race contact ratio 0.581 x (1777.35 / 997.7)^(1/3) = 0.704, iris inner bushing 0.385 x 570.87 / 311.0 = 0.707 (DERIVED, Loftsman 1.5 (a) 3 method; both below 1). Stall-up receiver uplift while bound 3 F_stall - W = 687.90 N steel PSRU, 772.76 N CF-PC, against the four M5 sized for 1029.5 N (Design Notes 32). Lift torque per screw at capture lift 0.344 / 0.418 N m against 0.6 holding; at the 25 mm/s rapid (500 rpm) a NEMA 17 pull-out of 40 to 60 percent of holding (Designer 1.5 (a) 5, ASSUMED) gives 0.24 to 0.36 N m: the motor curve check of C2 decides the rapid.

`s3_checks.S3-1`: case stall_down, arrow load_stall_down (+Z), case-flag lint (every case s3_2, or tension with s3_1; neither or both is a spec error). `S3-2.cases` adds static_lateral; `expected` states both reds. `S3-3`: form local_segment, certifier S3 only, no record read; loop text names S6-5 and S4 inside S6-5; the S3 spec names no S6 or S4 certifier (B1). Chains c, a, b run from drill_head|core_750 (declared load application) through the base route, member, anchor, screw, nut, housing to nut_housing|ring; the ring-to-head segment is S6's. Record-only contacts (base_plate|base_frame, members a, b, their arms and anchors) are declared and listed, read by S6-5; a, b screw-set links by SYM from c.

## 5 Runs

TMP and TEMP set to D:/Unleashed Robotics/_scratch/cutjig/tmp for every process. Logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p2\ (s6_r0_run.log, stale.log, controls_fast.log).

1. **K2 on the overlay** (k2 with an empty spec, then through the S6 stub): pass, 345 overlay leaves sourced, legal status, no shadow; 58 expr leaves agree within 0.05 (MEASURED). Spec keys of s1 to s4 and s6 all resolve (MEASURED).
2. **X1** on the edited specs (s1 to s4 and s6): pass, 90 shared rows compared on place, z_rule, plan_poly; section_true compared on 7 rows; skipped 3 (plan_poly or place present in some specs only, as before). SYM: pass, 22 row pairs in 5 specs (MEASURED). `check_stack.evaluate_spec` runs on all five specs (MEASURED).
3. **S6 stub through the loader** (`check_sketch.py s6 --rev 0`, wip/s6_checks_r0.json): guards K1, K2, K3, K5, X1, SYM pass; K4, K6 to K9, S6-1 to S6-11, RPT red as STUB_EXPECT states. Causes (MEASURED): K6, K7, S6-1 to S6-11 absent; K4, K9 content (rows not drawn, as S4 r0); K8 content (section convention 4 converse reads the Axes 1 crop as the whole band: a harness item, section 7, item 8); RPT content (key-only items have no reader before (c)). 8.0 s.
4. **--stale** (8.0 s): 4 records, 86 key differences, deps 10 differences (MEASURED). Every accepted record is stale, as expected:
   - S1 r10, 23 keys: drill.head_length, frame_upper.member_length, gear.od, gear.pitch_angle, gear.pitch_diameter, gear.toe_tip_above_pinion_axis, guide.top_support, jackscrew.anchor_z, jackscrew.pitch_radius, jackscrew.top_guide_z, pinion.axis_above_ring_top, pinion.hub_length, pinion.motor_body, pinion.motor_r_in, pinion.outer_diameter, pinion.pitch_angle, pinion.pitch_diameter, pinion.r_heel, pinion.r_toe, pinion.tooth_count, ring.clearance_bore, ring.motor_mount_height, ring.position_above_tip.
   - S2 r11, 24 keys: the S1 list less gear.pitch_angle, plus frame_upper.member_length_rail and gear.tooth_count.
   - S3 r9, 36 keys: the S2 list plus drill.mass, gear.pitch_angle, guide.count, jackscrew.anchor_bearing_z, guide_bearing_z, thread_start_z, thread_end_z, liftmotor.holding_torque, liftsync.lever_r_tip, switch_r_in, switch_r_out, ring.mass.
   - S4 r2, 3 keys: drill.head_length, jackscrew.top_guide_z, ring.position_above_tip.
   - deps: spec SHA of s1 to s4 (this pass); spec_read of S3 (s1, s2, s4) and S4 (s3); script SHA of S1 and S3 (before this pass, correction 7).
5. **--controls --fast** (selection: the fast tier, 100 controls, since the overlay re-base touches the inputs of nearly every drawn control; wall 44.9 s at 12 jobs): Z clean 46/48, B fired 41/48, smoke 3/4 (MEASURED). Mismatches: S1-5b-B1, S1-6-B1 (reason-label mismatch), S2-3-Z fires, S2-3-B1 (reason label), S2-5a-B1 (16 of 18 planted), S3-1-B2, S3-2-Z, S3-2-B2, S3-FULL (error: checks_s3.loads has no static_lateral, the S3 spec has no cut case), S3-3-B3 (clean: its planted links are gone with the local segment). Every mismatch traces to the re-based specs and overlay against unchanged checks code and fixtures; the (c) code changes and fixture re-base are listed in section 7, item 7. Nine "temp left" entries removed by the runner. No full `--controls` run (not a run of record).

## 6 Moved rows table

Accepted rows that move, per sketch, at pose capture_end (S4: carrier), z in z_S, plan values from the place footprint (DERIVED by `check_stack.evaluate_spec` on the accepted specs and overlay against the 1.5 (b) ones; script D:\Unleashed Robotics\_scratch\cutjig\open15\p2\moved_rows.py).

#### S1 (S1 r10)

| Row | Field | Old | New |
|---|---|---|---|
| drill_head | z_max | 351.21 | 314.84 |
| drill_tube | z_min | 351.21 | 314.84 |
| keepout | z_max | 1194.84 | 1044.84 |
| ring | z_min<br>z_max<br>depth | 374.84<br>386.84<br>-210.00 to 210.00 | 1085.34<br>1097.34<br>-230.00 to 230.00 |
| nut_housing_a, nut_housing_b, nut_a, nut_b | z_min<br>z_max<br>place r_in = r_out | 365.84<br>395.84<br>160.00 | 1076.34<br>1106.34<br>205.00 |
| pinion_a, pinion_b | z_min<br>z_max<br>place r_in<br>place r_out<br>place half_width | 393.22<br>484.46<br>95.22<br>140.00<br>45.62 | 1108.35<br>1174.33<br>137.83<br>177.33<br>32.99 |
| motor23_a, motor23_b | z_min<br>z_max<br>place r_in<br>place r_out<br>place half_width | 410.34<br>467.34<br>142.00<br>218.00<br>28.50 | 1112.74<br>1169.94<br>257.83<br>333.83<br>28.60 |
| screw_a, screw_b | z_min<br>z_max<br>place r | 325.00<br>1225.00<br>160.00 | 1035.50<br>1935.50<br>205.00 |
| anchor_a, anchor_b | z_min<br>z_max<br>place r_in<br>place r_out | 325.00<br>355.00<br>139.00<br>181.00 | 1035.50<br>1065.50<br>184.00<br>226.00 |
| guide_a, guide_b | z_min<br>z_max<br>place r | 1195.00<br>1225.00<br>160.00 | 1905.50<br>1935.50<br>205.00 |
| liftmotor_a, liftmotor_b | z_min<br>z_max<br>place r | 241.00<br>289.00<br>160.00 | 951.50<br>999.50<br>205.00 |
| frame_upper_a, frame_upper_b | z_max | 1285.00 | 1995.50 |
| descent_stop | z_min<br>z_max<br>place theta | 362.84<br>374.84<br>150.00 | 1073.34<br>1085.34<br>168.00 |
| descent_stop_post | z_min<br>z_max<br>place theta | 355.00<br>362.84<br>150.00 | 1065.50<br>1073.34<br>168.00 |
| bracket_anchor_a, bracket_anchor_b | z_min<br>z_max<br>place r_in | 325.00<br>355.00<br>181.00 | 1035.50<br>1065.50<br>226.00 |
| bracket_guide_a, bracket_guide_b | z_min<br>z_max<br>place r_in | 1195.00<br>1225.00<br>181.00 | 1905.50<br>1935.50<br>226.00 |
| motor_shaft_a, motor_shaft_b | z_min<br>z_max<br>place r_in<br>place r_out | 434.84<br>442.84<br>121.00<br>142.00 | 1137.34<br>1145.34<br>236.83<br>257.83 |
| pinion_axis_a, pinion_axis_b | z<br>place r_in<br>place r_out | 438.84<br>95.22<br>218.00 | 1141.34<br>137.83<br>333.83 |

Stack names (z_A): ring_bottom_low 314.84 to 1025.34; top_guide 1165.00 to 1875.50.

#### S2 (S2 r11)

| Row | Field | Old | New |
|---|---|---|---|
| frame_upper_a, _b, _c | z_max | 1285.00 | 1995.50 |
| screw_a, _b, _c; guide_a, _b, _c; liftmotor_a, _b, _c; nut / nut_housing a, b, c | as S1 | as S1 | as S1 |
| anchor_a, _b, _c; bracket_anchor / bracket_guide a, b, c | as S1 | as S1 | as S1 |
| descent_stop, descent_stop_post | as S1 | as S1 | as S1 |
| ring | z_min<br>z_max<br>depth | 374.84<br>386.84<br>-210.00 to 210.00 | 1085.34<br>1097.34<br>-230.00 to 230.00 |
| pinion_a, _b, _c; motor23_a, _b, _c; motor_shaft_a, _b, _c; pinion_axis_a, _b, _c | as S1 | as S1 | as S1 |
| drill_tube; drill_head; keepout | as S1 | as S1 | as S1 |

#### S3 (S3 r9)

| Row | Field | Old | New |
|---|---|---|---|
| drill_head; drill_tube; keepout | as S1 | as S1 | as S1 |
| ring | z_min<br>z_max<br>depth | 374.84<br>386.84<br>-210.00 to 210.00 | 1085.34<br>1097.34<br>-262.00 to 262.00 |
| nut_housing_c, nut_c, nut_housing_a, nut_housing_b | z_min<br>z_max<br>place r | 365.84<br>395.84<br>160.00 | 1076.34<br>1106.34<br>205.00 |
| nut_screws_c | z_min<br>z_max<br>place r | 379.84<br>400.39<br>160.00 | 1090.34<br>1110.89<br>205.00 |
| pinion_c; motor23_c; motor_shaft_c; pinion_axis_c | as S1 | as S1 | as S1 |
| screw_c, screw_a, screw_b; anchor_c, _a, _b; guide_c; bracket_anchor_c; bracket_guide_c; frame_upper_c, _a, _b; liftmotor_c, _a, _b | as S1 | as S1 | as S1 |
| screw_end_c | z_min<br>z_max<br>place r | 314.00<br>325.00<br>160.00 | 1024.50<br>1035.50<br>205.00 |
| anchor_bearing_c | z_min<br>z_max<br>place r | 332.00<br>348.00<br>160.00 | 1042.50<br>1058.50<br>205.00 |
| anchor_locknut_c | z_min<br>z_max<br>place r | 326.00<br>332.00<br>160.00 | 1036.50<br>1042.50<br>205.00 |
| guide_bearing_c | z_min<br>z_max<br>place r | 1206.00<br>1214.00<br>160.00 | 1916.50<br>1924.50<br>205.00 |
| liftmotor_pilot_c | z_min<br>z_max<br>place r | 289.00<br>291.00<br>160.00 | 999.50<br>1001.50<br>205.00 |
| liftmotor_shaft_c | z_min<br>z_max<br>place r | 289.00<br>313.00<br>160.00 | 999.50<br>1023.50<br>205.00 |
| coupling_c | z_min<br>z_max<br>place r | 303.00<br>323.00<br>160.00 | 1013.50<br>1033.50<br>205.00 |
| standoffs_c | z_min<br>z_max<br>depth | 289.00<br>325.00<br>-178.25 to -141.75 | 999.50<br>1035.50<br>-223.25 to -186.75 |
| home_switch_c, _a, _b | z_min<br>z_max<br>place r_in<br>place r_out | 1182.00<br>1195.00<br>190.00<br>210.00 | 1892.50<br>1905.50<br>235.00<br>255.00 |
| ring_ref | z_min<br>z_max<br>place half_width | 374.84<br>386.84<br>210.00 | 1085.34<br>1097.34<br>230.00 |
| nut_station_start | z | 1030.84 (r 160) | 1741.34 (r 205) |
| nut_station_park | z | 1155.84 (r 160) | 1866.34 (r 205) |
| span_lt | z_min<br>z_max<br>place r | 340.00<br>1210.00<br>110.00 | 1050.50<br>1920.50<br>155.00 |
| load_tension_c | z_min<br>z_max | 340.00<br>365.84 | 1050.50<br>1076.34 |
| load_comp_c | z_min<br>z_max | 395.84<br>425.84 | 1106.34<br>1136.34 |

#### S4 (S4 r2)

| Row | Field | Old | New |
|---|---|---|---|
| drill_head | z_max | 351.21 | 314.84 |
| drill_tube_stub | z_min | 351.21 | 314.84 |

## 7 Open items for the sign-offs

1. **S3-2 stall_up 2.98 < SF 3 at T 0.6 (C2 against A9).** For Sean: hold the stall thrust by the driver current cap at the old 0.45 N m equivalent (F_stall 1029.54, margin 3.97), or accept a stall margin below 3, or resize the screw. S3 r10 cannot go green on the overlay as ruled. (Systems Engineer re-runs the lift table, C2.)
2. **S3-2 static_lateral 2.71 < SF 3 (B3 mass with A8).** W 69.81 kg with the hanger. At W 50.10 it reads 3.11. Options for Sean: credit the rail carriages with the tilt moment (the couple then leaves the screws; rule (h) premise check in S6-7), lighten the hanger, or accept below 3 for the severing case.
3. **S6-8 guide gate, P2 dry run (B2), numbers now.** Designer model (three members fixed at the plate, tops tied together, no ground brace): 1.10 mm at L 1923.5, 1.31 mm at L 2039.25 with the tie posts (I 2.6e5, E 69000; DERIVED). Loftsman model: 0.112 mm three rails / 0.169 mm two rails (tied tops held against translation; I 3.0e5; DERIVED, Loftsman 1.5 (a) 5.1). Limit min(0.79, 0.5 - 0.2) = 0.30. The tie triangle has no brace to ground, so the Designer model governs: **fail** against 0.79 and 0.30. G5 rows for Sean (enter this batch only after the orchestrator relays the go): paired 30-6060 (I 1.3e6 class, ASSUMED) 0.22 / 0.26 mm; 6063 section at I 2.2e6 0.13 / 0.155 mm; steel 60 x 60 x 4 tube (I 4.71e5, E 200000, DERIVED) 0.21 / 0.25 mm (L 1923.5 / 2039.25; all DERIVED, rail and carriage compliance not counted). Frame-height overrun: top-tie top 2051.24 z_A = 2111.24 z_S, 111.24 over the 2000 soft target (DERIVED). Six member lengths about 2.04 to 2.05 m to buy under G5.
4. **Rail, carriage and ear geometry (B2 draw-ready rows) for the Designer.** Rail and carriage sizes are Engineer stand-ins (HGR15 / HGH15CA class). As placed, ring_ear_x at member azimuth + 11.95 deg (the angle that reaches the carriage face) crosses the rail band: about 4.3 mm overlap at r 269 (DERIVED, plan, approximate); ring_ear_b reaches 45.7 deg at r 230, 0.7 deg into the theta 45 sector edge (overhead at load, S2-5b strike list). The Designer sets the ear route and carriage offset at (b).
5. **Top stop against the top tie (A10, S6-6).** Proposed stop: nut-housing top against the top-guide block underside, overtravel 24.16 (DERIVED). The top-tie underside sits 10.00 above the highest moving part at park; the iris pinions and support boxes would meet the tie first. The tie underside must sit at least 1981.25 + 24.16 + 10 = 2015.41 z_A (DERIVED; frame top 2135.41 z_S), or the stop must engage within 0 mm. Designer and Sean.
6. **Descent pad at theta 168 (C3).** Pad (r 200 to 215, 60 wide) to nut housing a (r 205 at 150 deg, D50): plan gap 8.73 against the S1 G 10 declaration (DERIVED, nearest corner). The Engineer's descent_arm stand-in (strip from member a's inner face to the post) crosses bracket_anchor_a and anchor_a at the same z. Designer sets pad azimuth, width and arm route.
7. **Code changes at (c), each with Z and B (rule (h)):** checks_s3.loads (drop cut, add static_lateral, read load_cases.lateral, ring_side_kg), S3-1 case-flag lint, S3-3 local_segment form (no record reads), checks_s3 / checks_s4 reported wob_max, kept_axial, lift_torque without loads.axial_design; checks_s2 reads gear, gear_hub, guide_member and ring.od (S2-3, tight spots, F6); s1_mass_report item list (Designer 2.4); scripts for S1 r11, S2 r12, S3 r10, S4 r3; the fixture re-base behind the ten fast-tier mismatches (section 5, run 5); fixtures/deps_tree/s3_spec.yaml (Systems Engineer 1.5 (a) 4); the record spec_read glob (A7: S3's next record would list s6_spec.yaml).
8. **Harness items for the Software Engineer (S6 three-Axes figure):** per-inset rectangle (two insets land on INSET_RECT today); FIGSIZE for a three-Axes section_yz figure; a crop-aware section convention 4 converse (K8 reads Axes 1 as the whole band); the four new link kinds, `exclude`, `ends` on strut rows, sub-artists ticks, pitch, balls, pin, dowels, psru; predicate value face_rises inward (iris bevel).
9. **K2 citation for Quinn 12.1** (correction 4): a `[Q12.1 ...]` citation form admitted for DECLARED needs a K2 change with its Z and B; until then the values stay ASSUMED with the source naming Quinn's declaration.
10. **Designer (b) sign-off items:** part list and shape notes as carried; addendum basis per set (correction 6); W item values (correction 5); pinion hub against the inner bushing flange is a thrust face (declared C; the Designer's G 10 seed at 2.5 item 3 contradicts it); hanger node detail; stabilizer ring and roller brackets; S6 crop extents.
11. **liftload.core_mass_capture** 10.4 (DERIVED, no expr): params `core.density` 2400 gives 9.42 kg for the 0.5 m core; the register's 10.4 implies 2648. Loftsman or Quinn to reconcile.
12. **Batch items to Quinn (A11, C1), drawn declared:** the cutter-to-outer-barrel joint and its owner (declared link in every S6 chain, callout_cutter_joint); the iris / cutter envelope (head drawn 70 long, ASSUMED); whether the outer barrel bottoms in the cap socket (stall-down face at the socket floor or bond shear).

## 8 Gameplan lines to change

1. Detail 1.5, heading, line 359.
Old:
```
**Detail 1.5. S6, side, ring-gear and pinion close-up (drawn before S5, Design Notes 5).**
```
New:
```
**Detail 1.5. S6, section C-C through the drill axis, drive top end and stabilizer (drawn before S5, Design Notes 5).**
```

2. Detail 1.5, Script line, line 365.
Old:
```
Script: `docs/sketches/s6_ring_gear.py`. PNG: `s6_ring_gear_r1.png` (location per the Design Notes 25 output rule).
```
New:
```
Script: `docs/sketches/s6_ring_gear.py` (stub `docs/sketches/stubs/s6_stub.py`, checks `docs/sketches/checks_s6.py`, RECORD_SET empty). Spec `docs/sketches/s6_spec.yaml` (1.5 (b), 84 rows, research/sean/cr_scratch/step1.5_engineer_spec.md): section_yz, plane x = 0, viewer +X, u = +Y (Design Note 37 A1), pose capture_end, three Axes: section (top-end close-up, z_F -150 to +100), section_full (whole drill with the stabilizer ring and the hexapod stand-in), inset_plan (end view). PNG: `s6_ring_gear_r1.png` (location per the Design Notes 25 output rule).
```

3. Detail 1.5, check row S6-1, line 369.
Old:
```
| S6-1 | Gear bore fit: gear bore minus `drill.tube_od` inside the spec fit band | Fixture from the spec | Bore = tube OD - 1 mm | fit band ASSUMED |
```
New:
```
| S6-1 | Flange-to-cap joint: flange underside on the cap aft face (C, face tip + `drill.cap_top_above_tip`, sense down, overlap in u above 0.05); pilot lip on the cap OD within the H7 band; two flange bolts in plane at u ±`drill.flange_bolt_pcd` / 2, heads on the flange top, thread in the cap aft wall | Fixture from the spec | Flange 1 above the cap face; pilot bore = cap OD - 1; one in-plane bolt removed | Quinn 12.1 handoff H8 (gear-bore fit void); Designer and Systems Engineer 1.5 (a) |
```

4. Detail 1.5, check row S6-2, line 370.
Old:
```
| S6-2 | Bevel geometry from the drawn trapezoid edges: gear and pinion pitch lines meet within 0.5 mm of the drill axis at the spec apex height; for a 90 deg shaft angle, tan(gear pitch angle) = gear teeth / pinion teeth within 0.5 percent | Fixture from the spec | Gear and pinion pitch angles swapped | overlay `gear.*`, `pinion.*` ASSUMED |
```
New:
```
| S6-2 | Bevel geometry, both sets, from the drawn pitch lines: gear and pinion pitch lines meet within 0.5 mm of the drill axis at `gear.apex_above_tip` (drill set) and `gear.iris_apex_above_tip` (iris set); tan(gear pitch angle) = 96 / 16 within 0.5 percent; drill bevel teeth down, iris bevel teeth up (hand values: miss 0.00, tan 6.000, Loftsman 1.5 (a) 4.2) | Fixture from the spec | Pitch angles swapped (tan 0.1667); iris bevel drawn teeth down | Quinn 12.1 H1, H2, H3; overlay `gear.*`, `pinion.*` |
```

5. Detail 1.5, check row S6-3, line 371.
Old:
```
| S6-3 | Torque loop closed: spec chain cutter, drill tube, gear, pinion, NEMA 23 mount, ring, guide and anti-rotation member, frame, base frame, base plate, receiver, collet, core, cutter; each consecutive pair is class C in the spec and touching in the figures (K7 C; base members from S1 and S4) | Fixture from the spec | Anti-rotation member removed | Design Notes 11; SE-5; `icd.torque_reaction` contradicted (REWRITE, detail 4a) |
```
New:
```
| S6-3 | Torque chain (spec chains.torque, 21 links): cutter, outer barrel, cap (bond, dowels), flange bolts, flange and drill bevel, drill mesh, drill pinion, stub shaft, jaw coupling, NEMA 23, support box, ring lobe, ring, ring ear, rail carriage, rail, member, base, receiver, collet, core; every link closed in its certifier (S6 figure, S1 / S2 / S3 / S4 record, or declared and listed) with its kind | Fixture from the spec | Rail carriages removed; flange bolts removed (the pilot carries no torque) | Design Notes 11; SE-5; Design Note 37 B2; `icd.torque_reaction` contradicted (REWRITE, detail 4a) |
```

6. Detail 1.5, check row S6-4, line 372.
Old:
```
| S6-4 | Weight chain closed: drill, gear, pinions (and support ring if drawn), ring, nuts, screws, anchors, frame; same method | Fixture from the spec | Support ring drawn 1 mm clear of the pinion shafts | [DN23] |
```
New:
```
| S6-4 | Weight chain (chains.weight, 19 links): drill, cap, flange, drill bevel, drill mesh (pinion below the bevel), stub shaft, bronze bushings, support box feet on the lobe top (face, sense down), ring, nut housing, nut, screw, anchor, member, base; excluded pairs (jaw coupling shaft, rod, drill bevel to ring) on no closed path | Fixture from the spec | Support box 1 clear of the lobe top; drill pinion drawn above the drill bevel; coupling replaced by a rigid joint | Quinn 12.1 R9 (A); [DN23] |
```

7. Detail 1.5, check row S6-5, line 373 (replaced by S6-5 to S6-11).
Old:
```
| S6-5 | Cut up-thrust chain closed off the pinion teeth: cutter, drill tube, tube collar or gear hub, drill-to-ring bearing, ring; each pair class C (K7 C); the pinion mesh is not in the chain | Fixture from the spec | Bearing removed, so the only path from tube to ring runs through the pinion teeth | SE-1; N4 |
```
New:
```
| S6-5 | Stall-down chain (chains.stall_down, 26 links), both base routes: long core by the S3 record (S3-3 local segment), short core (core on carrier on core seat) by the S4 record inside S6-5 (Design Note 37 A5); ring to support box fastened (tension), iris mesh (pinion above, sense down), race in compression, flange on the cap aft face, barrel, head, obstruction, base, member, screws (tension), nuts; drill mesh and rod excluded | Fixture from the spec | Race removed; iris pinion drawn below the iris bevel; rod bottomed in the sun-shaft socket; short-core route without an S4 certifier | Quinn 12.1 H5, H6, H12; Design Note 37 A5, B1 |
| S6-6 | Stall-up chain at the designed top stop (A10): nut-housing top against the top-guide block underside at park + overtravel (24.16, DERIVED from the drawn rows); at stop contact every other moving body clears fixed parts by g_min 10 | Fixture from the spec | Stop faces removed (first contact on the top tie); overtravel above the tie clearance | Quinn 12.1 H12; Design Note 37 A10 |
| S6-7 | Lateral chain (chains.lateral): rollers (three, rolling, 90 deg apart in every adjacent pair), stabilizer ring, six struts, ring; force branch to the rails and members, moment branch to the screws (S3 case static_lateral); W and T only (A8) | Fixture from the spec | One roller removed; one strut 1 short of its bottom pin; hanger removed | Quinn 12.1 R12; Design Note 37 A8, B3 |
| S6-8 | Ring-guide displacement gate: deflection at the nut under 100 N at the worst cut pose, rails on tied members, at most min(0.79, `ring.nut_float` - `guide.e_align`); both models reported (Loftsman tied tops 0.112 / 0.169; Designer tied columns 1.10, governing); P2 dry run, on a fail the G5 columns enter the batch after Sean's go | Fixture with G5 columns | The overlay as it stands (1.10 against 0.30) | 12.1b finding 7; Design Notes 31; Design Note 37 B2; rule (h) |
| S6-9 | Iris chain (chains.iris) to the spider-face interface (other developer); reaction closes in the support box; drawn hex engagement at least `drill.hex_engagement` 22.1; K9 callout present | Fixture from the spec | Rod 66.11 (engagement 15); callout removed; cross pin removed | Quinn 12.1 H10, R14, R15; Notes from Quinn item 7 |
| S6-10 | Constraint tally (spec s6_checks.S6-10.constraints): ring (nuts z, rx, ry; rails x, y, rz with the redundancy named), drill (meshes, rollers, driven rz), iris bevel, stabilizer ring | Spec tally | Nuts rigid (float 0), no release named | Design Notes 11, 31; Systems Engineer 1.5 (a) 3, 5 |
| S6-11 | Senses: drill pinions below the drill bevel, iris pinions above the iris bevel, race between the bevels, NEMA 23 below NEMA 17 on each plate, stabilizer below the cap and above the head, hanger nodes top on the ring underside and bottom on the stabilizer top | Fixture from the spec | NEMA 17 and NEMA 23 swapped; iris pinion below its bevel | Quinn 12.1 H3, H4 |
```

8. Detail 1.5, Reported line, line 375.
Old:
```
Reported: gear ratio 6 (both sets); drill torque limit at the core (driver current cap, handoff H11) against `loads.torque_design` 10 N m (R15); reaction torque on the anti-rotation member; vertical and separating force per pinion in the static case and the stall fault; stall-fault force through the iris mesh and race; stabilizer stiffness against 22.5 N/µm and guide deflection under 100 N against 0.79; highest point at load and park against the soft 2000 z_S; frame member lengths against the on-hand stock; W.
```
New:
```
Reported (spec reported_items, 16 ids): gear ratio 6 (both sets); drill torque limit at the core (driver current cap, H11) against `loads.torque_design` 10 N m (R15); iris torques (info); reaction torque per rail carriage; vertical, tangential and separating force per drill pinion (static 114.97 N vertical at 35.16 kg) and per iris pinion in the stall-down fault; race and iris-mesh force 3 F_stall + ring-side weight against Quinn's checks, with Quinn's 933 N recorded against the S3 F_stall band (A9); wear drop 0.139 per 0.1 mm; hanger stiffness struts only 25.4 and Loftsman 13.0 N/µm against 22.5 (reported at r1, gated at the designed-hanger revision, A12); guide deflection, both models, and frame sway; coaxiality basis (a); highest point 2041.25 z_S and the top-tie frame top; member and tie-post lengths against the on-hand stock (C4); W itemised with lift torque against 0.6 N m; F6 eye limits with the stabilizer ring (T2-a camera, A13); least clearances.
```

9. Detail 1.5, note after the Reported line, line 376.
Old:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5 (handoff: S6-1 void, the flange bolt joint replaces it; S6-3 adds the cap and flange bolts; S6-4 as written under (A); S6-5 struck as an up-thrust check and replaced by the stall-fault chain). The iris drive is defined to the output spider (rod to the PSRU sun, ratio 6, handoff H10); the iris itself is another developer's (Notes from Quinn item 7), and K9 requires that callout.
```
New:
```
Check rows S6-1 to S6-11 are the P1 / P1S set merged at 1.5 (b) (Design Note 37 A6), each with rule, Z, B and source in s6_spec.yaml s6_checks; one chain evaluator serves S6-3 to S6-7 and S6-9, with the link kinds mesh, rolling, journal and interface and the exclude list, each with its own Z and B at (c). The iris drive is defined to the output spider (rod to the PSRU sun, ratio 6, handoff H10); the iris and the spider-to-inner-barrel joint are another developer's (Notes from Quinn item 7), and K9 requires that callout (row callout_iris). Open at 1.5 (b) (research/sean/cr_scratch/step1.5_engineer_spec.md section 7): S3-2 stall_up 2.98 and static_lateral 2.71 against SF 3 on the ruled overlay; S6-8 fails on the Designer model (G5 to Sean); the top stop overtravel exceeds the top-tie clearance.
```

10. Detail 1.3, Load cases, Static line, line 315.
Old:
```
- Static: W down, W = ring + drill + gear + three NEMA 23 + nuts + drill-to-ring bearing + three pinions + gear hub + two guide bushings with housings + the drill top-end block (drill.top_block_mass, moving; Loftsman 1.3 (e) LF1.3-2, Designer 1.3 (h) r2 pick 7) (overlay masses, ASSUMED until Q2, DN23-d and batch 2 B2-6 are answered; 24.25 kg at the 1.3 (a) values, Designer 1.3 (a) Correction 1; 26.25 kg with the block from S3 r3: WOB max 1287.05 N, S3-2 least margin 3.97 unchanged).
```
New:
```
- Static: W down, W = drill (35.16 kg steel PSRU) + lobed ring + three support boxes + three NEMA 23 + three NEMA 17 + six pinions + nuts + three rail carriages + six stub shafts + twelve bronze bushings + six jaw couplings + stabilizer ring + hexapod hanger (17.71 kg, Design Note 37 B3) (S3 r10 load_cases.W_kg; 69.81 kg, 50.10 kg without stabilizer and hanger; overlay masses ASSUMED; Loftsman 1.5 (a) 2.1 term list).
```

11. Detail 1.3, Load cases, Stall thrust line, line 318.
Old:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T_hold eta / lead (NEMA 17 holding torque, `jackscrew.lead` and `jackscrew.efficiency` stated, all ASSUMED). It applies in both directions and is independent of the cut (a crash at the end of travel).
```
New:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T_hold eta / lead, eta from the thread friction at both ends of `jackscrew.thread_mu` (the S3 table governs, Design Note 37 A9). Stall down (ring driven onto an obstruction under the tip): screw below the nut in tension (S3-1), kept parts 3 F_stall + W, iris mesh and race 3 F_stall + ring-side weight. Stall up (homing into the top stop): compression (S3-2). At T_hold 0.6 N m (C2): 1372.72 / 1128.86 N total at mu 0.15 / 0.20, and Quinn's 933 N (eta 0.33, T 0.45) lies below the band (1.5 (b) correction 1).
- Lateral: 100 N at the tip with W and T only (severing, Design Note 37 A8, load-case premise); the tilt couple 100 x 846.5 / (1.5 x 205) = 275.28 N adds to the worst screw (case static_lateral, S3-2).
```

12. Detail 1.3, paragraph after the load cases, line 319.
Old:
```
Every lifting case (static, capture lift, retract, stall up at the top of travel) puts the screw below the nut in compression; S3-2 covers them. With the overlay T8x8 the cut case cannot be driven: the largest WOB at holding torque is F_stall + W = 874 N (Designer 1.3 (a) Correction 6).
```
New:
```
Every lifting case (static, capture lift, retract, static lateral, stall up) puts the screw below the nut in compression (flag s3_2, S3-2); the stall-down fault puts it in tension (flag s3_1, S3-1); a case with neither flag fails the S3-1 case-flag lint (Design Note 37 A4). On the 1.5 (b) overlay S3-2 reads static 5.97, capture 5.20, retract 4.15, static_lateral 2.71, stall_up 2.98 against SF 3 (DERIVED; two reds returned for a ruling).
```

13. Detail 1.3, check row S3-1, line 323.
Old:
```
| S3-1 | Sign: the screw segment from nut to anchor is in tension in the cut case at every nut position from the S1 poses | Spec as drawn (bottom anchor) | Anchor moved to the top guide (screw hung from the top); cut arrow drawn -Z (1.3 P4: reads the drawn bearing line anchor_bearing_c:line, held by K5 M1 to M5, and the cut arrow by K8 points) | [DN23] |
```
New:
```
| S3-1 | Sign: the screw segment from nut to anchor is in tension in the stall-down fault at every nut position from the S1 poses (re-based from the retired cut case, Design Note 37 A4), plus the case-flag lint: every load case carries s3_2 (compression) or tension with s3_1 | Spec as drawn (bottom anchor) | Anchor moved to the top guide; stall-down arrow drawn -Z; a load case with neither flag (reads the drawn bearing line anchor_bearing_c:line and the arrow load_stall_down by K8 points) | [DN23]; Design Note 37 A4 |
```

14. Detail 1.3, check row S3-3, line 325.
Old:
```
| S3-3 | Axial loop closed in the cut case: spec `chain` cutter, core, collet core stop, collet, receiver (collet foot on the receiver floor; the holder carries no cut-case axial load in the drawing, Topologist 1.3 (e) TP1.3-10; every link carries a kind: face with its sense, face_record, thread, one_body, fastened, declared; S3-3-B12, B13 sense, B15 kind, B16 face kind with no face z, B17 face link with no S3 certifier, B14 a regression guard of the face-edge branch (Topologist 1.3 P7r R2-1); ring\|bearing and bearing\|drill_tube declared (S6-5 draws the axial seat), K7 certifiers dropped (R2-5); RPT kept_axial names collet with its core seat, receiver, base plate, the holder out of the path (Designer 1.3 (h) r2, Loftsman LF1.3-10)), base plate, anchor frame member, anchor, screw (tension), nut, ring, drill-to-ring bearing, drill tube, cutter (frame members stand on the plate top; the base frame supports the plate; Loftsman R1, 1.1); every consecutive pair class C, as an axial face contact that carries the cut-case load in its direction (named face per S3 certifier: receiver shoulder underside on the plate top 12, certified by S3 alone in chains a, b, c, the S1 slab C struck (Design Notes 32); anchor locknut top 272, cover underside 288, nut counterbore shoulder; the chain lists the locknut; Loftsman 1.3 (b) re-sign FIX 8) in the section, in the K7 entries of a certifier named per pair in the spec `chains` by sketch and pair id and resolved at run time to the latest accepted S1 and S2 records (a stale record certifies nothing; S3 is accepted after S1 r8 and S2 r9), this figure, or declared (cutter\|core as the load-application pair, row load_cut; bearing and tube for S6-5). Chain per screw: screw c runs base plate, base frame, member c (Design Notes 27); screws a, b run base plate, member a or b; the a, b screw-set pairs are certified from screw c under the symmetry premise lint (anchor, anchor locknut, screw, nut, nut-housing rows equal in z_rule and place with the angle index swapped, keys not compared; the c links between the counterparts, p(x_c) to p(y_c) - 1 along chain c, must pass; P4; Loftsman 1.3 (b) R1, 1.3 (c) P5L F4, NOTE 1); a pair an S3 certifier names is judged by the section K7 in every chain it occurs in and a failing section test opens it there whatever a record certifies (premise: S3-certified rows drawn as their true cut, section_u, section, an axis-Z round row symmetric about x = 0, or a footprint centred on and symmetric about x = 0, linted); a named face needs an overlap in u above 0.05 (Loftsman 1.3 (c) P5L FIX 1 to 3; 1.3 P5f), K7 C | Fixture from the specs | Anchor frame member drawn 1 mm clear of the base plate (loop open; 1.3 P4: member c 1 mm clear of its rail foot, an S3 certifier that reads the pair open vetoes the link); a chain pair absent from every record; a stale record (1.3 P4: a link passes on any certifier: S1 or S2 latest accepted unsuperseded record, not stale, K7 entry in a C state; S3 section K7 in a C state with the named face; declared listed; a, b links by symmetry from c under SYM); 1.3 P5f B per branch: named face off its z (S3-3-B4), SYM failing (B5), a c link between the counterparts open (B6), a record pair in a non-C state (B7) or at another pose only (B8), the receiver shoulder seat 1 above the plate top opening receiver\|base_plate in chains a, b, c with chains a and b certified by S1 only (B9, redefined at P6 for Design Notes 32), a row of an S3-certified pair off the plane (B10), a face meeting only at a corner (B11) | SE-2; ASSEMBLY.md Load path (old loop, superseded in the cut case, Design Notes 16) |
```
New:
```
| S3-3 | Screw segment of the stall-down loop, local segment (Design Note 37 B1): spec `chains` c, a, b from cutter\|core (declared load application, row load_stall_down) through core, core seat, collet foot on the receiver floor, receiver shoulder on the plate top, base frame and member c (members a, b on the plate, record-only contacts declared and listed for S6-5), anchor bracket, anchor, anchor bearing, locknut, screw (tension), nut, counterbore shoulder, nut housing, ring; every link certified by this figure's K7 (section Axes, capture_end) with its kind (face with its named face and sense, thread, one_body, fastened) or declared and listed; no record certifier is read, so S3 carries no certifier edge to S1, S2, S4 or S6; a, b links by symmetry from c under SYM; the true-cut premise and the u-overlap rule kept (Loftsman 1.3 (c) P5L FIX 1 to 3); the ring-to-drill segment and the whole loop on both base routes are S6-5's | Fixture from the spec | Member c 1 mm clear of its rail foot (S3 veto); named face off its z; SYM failing; a c link between the counterparts open; a face meeting only at a corner; a link with an S1 / S2 / S4 / S6 certifier (spec error under B1) | SE-2; Design Note 37 B1; Systems Engineer 1.5 (a) section 2 |
```

15. Echo Site Registry, ring row, line 889.
Old:
```
| Ring **130 mm** above the tip; anchors 265 z_A (325 z_S), top guides 1165 z_A (1225 z_S) | overlay `ring.position_above_tip`, `jackscrew.anchor_z`, `jackscrew.top_guide_z` | ASSUMED (Designer, Sean S-1) |
```
New:
```
| Ring **840.5 mm** above the tip (z_F -88, `drill.cap_top_above_tip` 928.50 - 88); anchors 975.5 z_A (1035.5 z_S), top guides 1875.5 z_A (1935.5 z_S); screws at r 205 | overlay `ring.position_above_tip` (expr), `jackscrew.anchor_z`, `jackscrew.top_guide_z`, `jackscrew.pitch_radius` | DERIVED / ASSUMED (Quinn 12.1 configuration (A); Design Note 37 A2) |
```

16. Echo Site Registry, anchor block row, line 890, fragment.
Old:
```
bearing lines **280** and **1150** z_A, span L_t **870**; lift motor face **229** z_A
```
New:
```
bearing lines **990.5** and **1860.5** z_A, span L_t **870**; lift motor face **939.5** z_A
```

17. Echo Site Registry, highest point row, line 893.
Old:
```
| Highest point **1969.84 mm** z_S at load and park (+30.16 under 2000); 2219.84 with the 1 m class | S1 r4 reported | DERIVED |
```
New:
```
| Highest point **2041.25 mm** z_S at load and park (iris pinion OD top, +41.25 over 2000, accepted by Quinn R9); top-tie frame top **2111.24** z_S (Design Note 37 B2) | S6 spec s6_highest; S1 r11 reported | DERIVED |
```

18. Echo Site Registry, moving mass row, line 895.
Old:
```
| Moving mass **W 26.25 kg** (257.51 N; per screw 85.84) with the drill top-end block (24.25 kg without it, Designer 1.3 (a)) | overlay ring, drill, drill.top_block_mass, gear, pinion, bearing, jackscrew nut, guide bushing masses | ASSUMED; S3 r7 load table and loads() (Loftsman LF1.3-2, Designer r2 pick 7) |
```
New:
```
| Moving mass **W 69.81 kg** (684.82 N; per screw 228.27) with the 17.71 kg hexapod hanger and the 2.0 kg stabilizer ring (50.10 kg without them; drill 35.16 kg steel PSRU) | S3 r10 load_cases.W_kg (overlay drill, ring, supportbox, pinion, motors, nuts, carriages, stub shafts, bushings, couplings, stabilizer, hanger) | ASSUMED / DERIVED; Design Note 37 A2, B3; Loftsman 1.5 (a) 2.1 |
```

19. Echo Site Registry, WOB row, line 896.
Old:
```
| Largest WOB at holding torque **F_stall + W**: 874 N at T8x8 (superseded); **1104.16 to 1287.05 N** at Tr12x3 (mu 0.20 to 0.15, W 26.25 kg); F_stall 846.64 to 1029.54 N total | overlay liftmotor.holding_torque, jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r7 reported wob_max, f_stall; kept-part force for N5 (B2-7) |
```
New:
```
| Stall-down force at holding torque **3 F_stall + W**: **1813.68 to 2057.54 N** at Tr12x3, T 0.6 N m (mu 0.20 to 0.15, W 69.81 kg); F_stall 1128.86 to 1372.72 N total (846.64 to 1029.54 at T 0.45; Quinn's 933 N at eta 0.33, T 0.45); iris mesh and race 1468.76 to 1712.62 N | overlay liftmotor.holding_torque (Design Note 37 C2), jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r10 reported wob_max, f_stall, kept_axial; open: C2 against A9 (1.5 (b) correction 1) |
```

20. Echo Site Registry, bracket arms row, line 913.
Old:
```
| Bracket arms **r 181 to 244** (63 long) at frame_upper.radius 274; one descent-stop pad r 200 to 215 at jackscrew.angle[1] | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `jackscrew.*` | ASSUMED (S1 r5, S2); accepted in S1 r7 and S2 r5, Design Notes 13) |
```
New:
```
| Bracket arms **r 226 to 244** (18 long) at frame_upper.radius 274, screws at r 205; one descent-stop pad r 200 to 215 at theta 168 (`frame_upper.stop_pad_theta`, Design Note 37 C3) on a short arm from member a | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `jackscrew.*` | ASSUMED (Designer 1.5 (a)); S1 r11, S2 r12 |
```

21. Echo Site Registry, member tops row, line 914, fragment.
Old:
```
| Member tops **1225 z_A** (members a, b: 12 + frame_upper.member_length 1213; member c: 0 + frame_upper.member_length_rail 1225) = jackscrew.top_guide_z 1165 + profile.height 60
```
New:
```
| Member tops **1935.5 z_A** (members a, b: 12 + frame_upper.member_length 1923.5; member c: 0 + frame_upper.member_length_rail 1935.5) = jackscrew.top_guide_z 1875.5 + profile.height 60; tie posts to the top-tie top 2051.24 z_A (Design Note 37 B2, C4)
```

22. Echo Site Registry, guide bushing row, line 915.
Old:
```
| Guide bushing **LM20UU 32 x 42** in an OD 40 housing hanging 30 below the ring | overlay `guide.bushing_*`, `ring.guide_lug_half_width` | ASSUMED (Designer 1.2 (a)) |
```
New:
```
| Ring guide **profile rails on the three members, carriages on ring ears** (rail and carriage class HGR15 / HGH15CA, Engineer stand-in; the Designer picks at 1.5 (b)); LM20UU rods retired | overlay `guide.rail_*`, `guide.carriage_*`, `ring.ear_*` | ASSUMED (Design Note 37 B2) |
```

23. Echo Site Registry, guide rod top tie row, line 916.
Old:
```
| Guide rod top tie **30-6060, z_A 1165 to 1225** on the top-guide arm, rod top 1212 in the tie, end at the member's near corner (125.69 x 60) | overlay `guide.top_support`, `jackscrew.top_guide_z`, `profile.*`, `frame_upper.radius` | ASSUMED (Designer 1.2 (b) sign-off FIX 1; Step 2 decides) |
```
New:
```
| Top tie **30-6060 chords between the member posts, underside 1991.25 z_A** (10 above the highest moving part at park; frame top 2111.24 z_S); rails on tied members, the tie not braced to ground (S6-8 Designer model governs) | overlay `frame_upper.top_tie_z` (expr), `frame_upper.top_tie_clear`, `guide.top_support` | DERIVED / ASSUMED (Design Note 37 B2; Designer 1.5 (a) 5) |
```
