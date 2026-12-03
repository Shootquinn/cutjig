## Corrections to the brief

1. W at option A computes to 82.5082 kg (809.41 N) in checks_s3.loads, against the Designer's 82.5095 kg (809.42 N) (DERIVED, dry.log). Both round to the ruled 82.51 kg. N5 is 2037.72 N unrounded and 2037.73 N at the ruled rounding (3 x 409.44 + 809.41). The spec carries the loads() values.
2. S6-12 residual: the gate reads 229.13 N/um (DERIVED, from 24.95 and 33.13 at 22.5) against the Designer's 228.9 (step2_designer_rstiffness.md section 3, from unrounded k). The difference is rounding of hanger.stiffness_lateral 24.95.
3. Member c foot at 12 x M8: the S6-13 corner bound gives T_max 690.4 N; the signed-elastic distribution in dry.py gives 505.0 N (DERIVED). The gate uses the corner bound (the larger). The Designer's SF 2.62 sits between the two; NOTE to the Designer at the drawing pass.
4. Systems Engineer FIX 1 (a) asks for leaves foot_moment_dx / foot_moment_dy. S6-13 computes the pad position against the bolt-group centroid from the filed geometry (pad r, pad theta, bolt rows, slot x), so no new leaves are filed. A hand-set offset leaf would be a second source for a geometric value.
5. Loftsman LF2R-1 asks for a B with My 160 N m planted. My is computed, so it cannot be planted as a value; S6-13-B4 plants frame_upper.foot_bolt_slot_x 0 (Sum x^2 = 0, My unresisted), which fires the same message family.
6. Designer FIX 3 item 5 asks for an S1 part-list entry for the six struts. S1 has no part_list section; the six struts are drawn rows (hanger_*), and the not_drawn entry now names the stabilizer rollers only.
7. SE NOTE N3 at the new W: F_stall_up - W / 3 = 409.44 - 269.80 = 139.64 N per screw (DERIVED), the top-stop loop load above the static share.

## 1 FIX table

Values are DERIVED from the live overlay through checks_s3.loads and the S6 checks unless tagged. Logs: D:\Unleashed Robotics\_scratch\cutjig\open2\pf_r\logs\ (dry.log, redfirst_pre.log, redfirst_post.log). Pre-change tree: pf_r\pre\ (S6, S3, S2, S1 specs and checks as committed at 0175d0f) with pf_r\sk_pre\params.yaml.

| Raiser | FIX | Dry run | Change | Control (ID; planted; reason substring; red shown) | Status |
|---|---|---|---|---|---|
| Designer | FIX 1 guard ends | guard vertices +20 / +100 from pinion.outer_diameter / 2 + guard.end_gap; K7 relief stands (Design Note 47 addendum (b)) | gear_guard_1/2/3 plan_poly in S1, S2, S3, S6: supportbox.half_width replaced by (pinion.outer_diameter / 2 + guard.end_gap); keys add pinion.outer_diameter, guard.end_gap, return_wall, end_angle; shape text: each end 10 outboard of the pinion, return wall, steel angle | K2 (expr agreement) and K7 in the selected run; no new B (geometry, existing K7 and K4 shape controls) | closed |
| Designer | FIX 2 biaxial gate | feet a/b 904.8 N (Mx 249.67, My 50.95 N m), c 690.4 N (Mx 129.06, My 185.36) against 1755 N | S6-13 bolt gate biaxial about the bolt-group centroid, corner bound (_bolt_points, _bolt_tmax) | S6-13-B4; slot_x 0; "foot a: bolt T_max", "above frame_upper.foot_nut_lip_elastic"; pre: pass at 479.2 N | closed |
| Designer | FIX 3 part lists | K4 not_drawn and figure_note checks (stub runs) | S2: pad not_drawn deleted; part_list pads, posts, arms (three), duplicate arm merged; foot_plate_a/b, foot_bolt_a/b, park pin, lug, block, guards 1/2/3, hood_23c entries; stand-in reason and figure_note restated. S1 not_drawn "stabilizer rollers" (Correction 6). S3 part_list gear_guard_2, coupling_sleeve_c, foot_plate_c. S6 part_list pads, posts and arms a, b, c; foot c | K4 not_drawn / figure_note families in --fast | closed |
| Designer | FIX 4 deferred values | text only | not_drawn owner fields for the park-pin plunger, knob, flag, switch and the guard lid, bays, switches in S1, S2, S6 restated: "values on file (Designer 2.R R1s FIX 4); rows at the drawing pass" | none (text) | closed |
| Systems Eng. | FIX 1 My term | as Designer FIX 2 | as Designer FIX 2; c added to feet (FIX 3) | S6-13-B4 (above) | closed |
| Systems Eng. | FIX 2 landing loops | chain lint: three closed loops, lint clean | landing_a/b/c rebuilt: pad, member, foot, base_plate, base_frame, far foot bolts, far member, screw, ring; own-screw and third-screw parallels; branch foot_moment_k closes_on base_frame; chain_closure closed adds landing_a/b/c | S6-13-B5; landing_a without nut_housing_c\|ring; "chain landing_a: continuity, closed chain does not return to its first member (ring)"; pre: landing chains filed open, lint clean, S6-13 pass | closed |
| Systems Eng. | FIX 3 member c foot | c 690.4 N corner bound, SF 2.54 against 1755 N (Correction 3) | 12 x M8 on the 220 x 130 plate (Design Note 47 addendum 3 (i)): rows foot_plate_c, foot_bolt_c in S2 and S6, foot_plate_c in S3; frame_upper_c z_min 22; S6-13 feet a, b, c | S6-13-Z covers c; S6-13-B4 | closed |
| Systems Eng. | FIX 4 park-pin senses | lint: park_pin_down, park_pin_up clean, both closed | park_pin split into park_pin_down (S3-3 segment certifiers) and park_pin_up (anchor_bearing, nut_screws); screw_b and screw_c parallels through feet and base; S6-14 sense_forbid | S6-14-B3; up chain on the counterbore face; "chain park_pin_up: sense"; S6-14-B4; down chain on the shoulder screws; "chain park_pin_down: sense"; S6-14-B5; no screw_c parallel; "parallel screw_c missing"; pre: one mixed chain, S6-14 pass | closed |
| Systems Eng. | FIX 5 engagement at park | pin band z 12 to 28 inside lug band 0 to 40; engaged tip s 254, engagement 20 (DERIVED) | certifiers "S6 stack park park_pin_lug\|park_pin" and "S6 stack park park_pin\|park_pin_block"; stack_pin_issue checks z band, engagement along jackscrew.angle[1], pin through the block | S6-14-B6; park_pin.lug_drop 10; "pin at park: pin z band"; pre: pass with lug_drop 10 (pre code reads neither key) | closed |
| Systems Eng. | FIX 6 switch window | trip s 284 = 272 + 12; withdrawn tip 286, 12 clear of the lug, 2 into the block; window 0 (DERIVED) | S6-14 reads lug_s_out + switch_withdrawn_clear (Design Note 47 addendum 2 (g)); a switch_engagement leaf, when present, is read as the trip | S6-14-B7; switch_engagement 15 planted; "the lift is enabled with the pin tip inside the lug band"; pre: pass at trip 15 | closed |
| Systems Eng. | N1 residual | 229.13 N/um at 24.95 (Correction 2) | S6-12 gates hanger.stiffness_lateral at stabilizer.stiffness_min and reports the residual, key hanger.residual_stiffness_min, owner Quinn | S6-12-B3; stiffness_joints 363 (pinned D12); "hanger.stiffness_lateral", "below stabilizer.stiffness_min"; pre: pass at 33.13 | closed |
| Systems Eng. | N2 end fittings | 5.546 kg (R1j) | s1_mass_report end fittings sourced to R1j; W chain in section 1.1 below | K2, S1 stub | closed |
| Systems Eng. | N3 stall_up loop | 139.64 N per screw (Correction 7) | S3 stall_up comment and S3-2 margin 7.76 restated | S3-2-B6 | closed |
| Systems Eng. | N4 park hold | none | none | none | to Sean (section 3) |
| Loftsman | LF2R-1 | as Designer FIX 2 | as Designer FIX 2 | S6-13-B4 (Correction 5) | closed |
| Loftsman | LF2R-2 lift-off | chevron r 82 to 110.3, 56 wide: 5.28 to hanger_330_30 at theta 30; pre rectangle: 0.16 at D48.3, 3.11 at D42.4 | S6 carriers a/b/c: chevron plan_poly (Design Note 47 addendum 3 (l)); carrier_screw_c head under the ring; 18 "plan 3.11" texts to "plan 5.28 at D48.3"; new check S6-15 (carriers against the strut axes less OD/2, g_min 5) | S6-15-Z (5.28); S6-15-B1; pre carrier rectangle; "lift-off:", "below g_min"; fires 0.16; pre: S6-15 absent from CHECKS | closed |
| Loftsman | LF2R-3 lug screws | holes (205, -52), (205, -70): r 211.49, 216.62; edges 18.51, 13.38; spacing 18.0 (Designer R1d 2) | park_pin_lug L-shaped plan_poly (6 vertices) in S1, S2, S6; keys lug_leg_t_out, lug_foot_s_out; shape text | K2, X1 | closed |
| Loftsman | LF2R-4 foot c | as SE FIX 3 | as SE FIX 3 | S6-13-Z, S6-13-B4 | closed |
| Loftsman | LF2R-5 texts | text only | park_pin.d source at N5 2037.73 N; descent.pad_coplanar_tol tilt 0.2488 mrad at altitude 200.97, 19.90 N m, about 20 percent | K2 | closed |
| SWE | FIX 1 KRS order | pre order B, Z, B: fail 2, pass, pass | _krs builds a fresh s3_ctx per call | KRS-B: post order Z, B, Z, B: pass, fail 2, pass, fail 2 | closed |
| SWE | FIX 2 call site | KRS-Z with record_keys_read dropping rpt_acc: fail 2 | check_sketch.reported_split and record_keys_read; run_sketch and the fixture call both | KRS-B by deletion at the call site: "keys_read lacks liftload.lift_speed_loaded" | closed |
| SWE | FIX 3 K4-B107 (A.4 ruled) | uplift literal planted 174.93 | K4-B107 retired (row in pf_r\retired\K4-B107.yaml); sketch_common.uplift_literal_issues holds each "= v at mu m" literal to n F_stall_up - W | K4-B108; uplift_at_cap; "stall_up uplift literal", "against loads() n F_stall_up - W"; no other B reason holds either substring; pre: rule (j) 0 issues | closed |
| SWE | FIX 4 S3-2 relation | relation removed, 0.45: pre least margin 6.06, pass | checks_s3 S3-2: any cap_key relation other than 'equal' is a spec error (D13 (ii)) | S3-2-B6; "stall_up cap: spec error, cap_key relation"; pre: pass | closed |
| SWE | FIX 5 S6-4/S6-5 | 20 mismatches read the S1 and S2 drawn rows | step2_engineer_rspec.md 8.5 item 1 restated: the 20 clear at the S6 redraw harness scope, after S1 and S2 redraw | none (record text) | closed |
| SWE | FIX 6 S6-14 evidence | pre S6-14-Z passes on the mixed-sense spec | step2_engineer_rspec.md 8.4 restated; S6-14 body controls B3 to B7 | S6-14-B3 to B7 (above) | closed |
| Designer | R1d values | as filed | applied in the rows above (foot c, lug, carriers, screw heads) | as above | applied |
| Designer | R1j option A | 24.95 N/um; W 82.5082 kg | S6-12 key hanger.stiffness_lateral; strut joint texts (M16 friction-grip) in S1 and S6; W chain | S6-12-B3, S6-12-Z | applied |

### 1.1 W at 82.51 kg (Design Note 47 addendum 4 (n))

- s6_W: 76.08 + 0.201 + 5.296 + 0.865 + 0.07 = 82.51 kg (DERIVED; S6 reported text).
- checks_s3.loads: W_kg 82.5082, W 809.41 N, per screw 269.80, two-screw 404.70 (DERIVED). S3 W_kg and ring_side_kg add hanger.top_node_mass.
- Thread at mu 0.15 / 0.20: eta 0.32582 / 0.26525; F_stall 409.44 / 333.33 N (DERIVED).
- N5 = 3 x 409.44 + 809.41 = 2037.73 N (2037.72 unrounded); 1809.39 at mu 0.20 (DERIVED).
- Iris 1692.80 / 1464.47 N; per pinion 564.27 / 488.16 N; race 0.581 x 1692.80 / 997.7 = 0.986 (DERIVED).
- Uplift 3 F_up - W: 418.91 / 190.58 N; CF-PC 503.77 N (DERIVED).
- Load literals: static 269.80 / 404.70; capture_lift 303.81 / 455.71; retract_bind 369.80 / 554.70; static_lateral 545.09 / 817.63, tension 5.48 N (DERIVED).
- Torques: static 0.3954 / 0.4857; capture 0.4452 / 0.5469 (91.1 % of 0.6); retract 0.5419 / 0.6657 N m; retract mu limit 0.1735; band 0.542 to 0.6 N m (DERIVED; 0.6 ASSUMED).
- S3-2 margins against P_cr 3175.6 N: 11.77 / 10.45 / 8.59 / 5.83 / 7.76; least 5.83 (static_lateral) (DERIVED).
- S4 kept_axial text and S3 kept_parts at 2037.72 / 1809.39 N (DERIVED).

## 2 Runs

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp) held 2 entries before the first run and 2 after every run (MEASURED). The runner removed its own per-control temp entries (fast.log lists 7). No process was stopped.

Stubs (check_sketch.py sN --rev 0), exit 1 each, the stub cause for the checks that need a drawing (MEASURED; logs stub_s1, stub_s2, stub_s4, stub2_s3, stub2_s6):

| Sketch | K2 | X1 | SYM | New checks |
|---|---|---|---|---|
| S1 | pass, 309 keys_read | pass, 121 rows | - | - |
| S2 | pass, 254 | pass | - | - |
| S3 | pass, 621 spec keys; 523 overlay leaves; 79 expr leaves agree within 0.05 | pass | pass, 24 pairs | S3-2, S3-3 red, "not drawn" |
| S4 | pass, 289 | pass | - | - |
| S6 | pass, 1028 spec keys; 523 leaves; 79 expr agree | pass, 121 rows, 5 skipped | pass | S6-12, S6-13, S6-14, S6-15 red, "not drawn in Axes inset_plan" |

--stale (stale2.log, exit 1, MEASURED): 5 records, 23 key differences, 14 deps differences; X1 pass, 121 rows. Keys: frame_upper.foot, stop_pad_count, hanger.strut_od, hanger.mass, hanger.stiffness_struts, jackscrew.nut_mass, liftmotor.stall_torque_up, stabilizer.mass, carrier r_out, width, screw r, t, head d, head h. Deps: spec SHA-256 of s1, s2, s3, s4, s6. All clear at re-accept of the redrawn S1 r15, S2 r15, S3 r13, S4 r7, S6 r6 (the records are the accepted r14 / r12 / r6 / r5).

Selection (Design Note 44 D3): the families whose inputs changed plus every full-only family the changed specs reach through a script build, plus --fast.

| Run | Selection | Controls | Wall | Z clean | B fired | Mismatches | Log |
|---|---|---|---|---|---|---|---|
| selected 1 | K2, X1, K7, S2-6, S3-2, S3-3, S6-3 to S6-9, S6-VERD, S6-12 to S6-15, KRS, PGAP, SYM, STUB, STUBE, RPT, SIBL, FAST, K4-B37, K4-B108, SCRIPT, CUTC, KEYMARK, BLOCK, DETT, LPOSES, YLAB, LWITH, LAT, FREE | 277 | 963.7 s | 58/65 | 162/212 | 57; sibling_lint 3 | sel.log |
| selected 3 (after the fixes in 2.1) | selected 1 plus K4, K5, K8, S1-8, S2-7, HDEP, NODE, HDPX, SIDEXT, BUDGET, SUBNOTE | 692 | 1236.2 s | 133/148 | 433/544 | 126; sibling_lint 0 over 36849 pairs | sel3.log |
| selected 4 (after the S3 hatch fix) | K8, X1, SYM, STUB, SCRIPT, CUTC, S3-3 | 197 | 303.5 s | 24/31 | 110/159 | 56 (55 K8, CUTC-Z); sibling_lint 0 | sel4.log |
| --fast | fixtures/fast.yaml | 234 | 164.3 s | 111/113 | 115/117 | 4; smoke 4/4 | fast.log |

All values MEASURED. Not reached: the S4 families (RHUB, S4-3, SUBH, ONEB, SUBP, WFRAC, S4-FULL). The S4 edit is the kept_axial text literal, read by rule (j) in K4 only. DET and SCORE change only with the placer code.

### 2.1 Fixes made from the selected runs

| Finding (selected 1) | Change | Control after |
|---|---|---|
| S6-7-Z, S6-7 B count +1, CUTC-Z: roller_carrier_c\|stabilizer_ring 1.70 apart, carrier_screw_c\|stabilizer_ring 4.0 apart in section_full (MEASURED). The chevron apex r 110.3 lies over the pocket (r to 112) at t 0; the carrier bears on the ring at \|t\| 18 to 28 | S6: the carrier c / ring neighbours judged in inset_plan (as carrier a); lateral link certifier "S6 roller_carrier_c\|stabilizer_ring (inset)"; carrier_screw_c\|stabilizer_ring class F, judged (head at t -23 under ring material off the section plane) | S6-7 family matches; CUTC-Z without the carrier pairs (selected 3) |
| sibling_lint: S6-12-B1 / B3 and S6-13-B3 / B4 match each other's firing (SW-2 class) | S6-12 failure names the stiffness expr inputs; S6-13 failure names the bolt count. Reasons: S6-12-B1 "hanger.strut_od 26.9", "hanger.strut_wall 2.6" (reason_values plant); S6-12-B3 "hanger.stiffness_joints 363"; S6-13-B3 "over 4 bolts", planted 2; S6-13-B4 "foot a: bolt T_max inf N over 8 bolts" | sibling_lint 0; reason_lint clean; the four fire on their own plant |
| S2-6-B1 reason "outside base_frame": the S2-6 seat of member c is foot_plate_c | reason "outside foot_plate_c" | match |
| S3-3-B1 reason names base_frame\|frame_upper_c | reason "chain c: foot_plate_c\|frame_upper_c not certified" | match |
| S3-3-B13 clean: its plant targets base_frame\|frame_upper_c, a link the chain no longer has | fixture s3_3_member_face re-planted on foot_plate_c\|frame_upper_c at the plate top, asserts the link exists; reason "chain c: foot_plate_c\|frame_upper_c not certified (S3 face: no bottom horizontal edge of foot_plate_c" | fires 1 of 1; the old plant reads clean on the new spec (selected 1, the red on the retired link) |
| S6-5-B5 clean: frame_upper_c\|base_frame is no longer a stall_down link | fixture s6_5_b5 re-planted: base_plate\|base_frame read F in the S1 and S2 records (the record-certified base link); reason "chain stall_down: base_frame\|base_plate not certified (S1 ... S2 ...)" | fires 1 of 1 |
| K8-Z14 (selected 3): frame_upper_c\|foot_plate_c separate cut bodies, same hatch, 0.00 apart | S3 foot_plate_c hatch_variant alt | K8-Z14 without the pair (selected 4) |

### 2.2 Mismatches open after selected 3 and 4

126 in selected 3 (MEASURED). Each was open at R1b selected 2 (141, r1b_sel2.log); none is new. 15 cleared: K7-Z15, K7-B33 and K7-B40 (guard ends, Designer FIX 1), and the S6-5 family of 12 (foot-plate chain rows).

| Mismatch | Clears at | Reason |
|---|---|---|
| S6-4 (8 controls: Z, B1 to B6, Bf) | redraw, then re-accept with the frozen-record re-point (step2_engineer_rspec.md 8.5 item 1, SWE FIX 5) | foot_plate_k\|base_plate absent from the frozen s1_checks_r10 / s2_checks_r11 that s6_fixtures.RECORDS reads |
| S6-VERD family (S6-VERD, B, B2, VERDF-B, RSP, HULL, RHN, RST, RCV1, RCV3, PATT, RPK, RTK, RRB; 23) | S6 redraw (verdict table re-base) | the S6 script draws the R1 rows as stand-ins; one new verdict line, swept capture_end..park ring\|park_pin overlap 46.58 mm2: the pin row is drawn engaged in every pose (moves false); the drawing pass draws it at park only (latched-out enable, Design Note 47 addendum 2 (g)) |
| K5-Z2, K5-Z5, 12 K5 B; K7-Z10 and 9 K7 B (back_cap\|hanger, gear_guard_2\|ring 5.48) | S1 and S2 redraw | S1 draws the hexapod as rectangles; band segment 2 drawn on the old outline |
| 55 K8 (gear_guard_1 in the S3 section band); CUTC-Z (S3 gear_guard_1 untestable, not drawn) | S3 redraw | guard 1 is a beyond row the S3 script does not draw yet |
| K4-Z8, K4-B26, B28 to B31, B36, B64 | S3 redraw | anchor_c label unplaceable past coupling_sleeve_c |
| BUDGET-B1, B3, B4, B5; LWITH-Z, LWITH-B; LPOSES-Z | S1, S2 redraw | labels on the old drawings |
| --fast: S6-4-Z, S6-4-B1, S6-VERD, S6-VERD-B | as above | same causes |

### 2.3 SHA-256 outside the edit set

Edit set: docs/sketches/ (outside wip/), step2_engineer_rspec.md, step2_engineer_rfixes.md. Method: sha256sum of every file under the project root, .git, __pycache__ and docs/sketches/wip excluded (pf_r\sha_before.txt, sha_after.txt; r1\scripts\shacmp.py).

- Before 2569 files, after 2570 (MEASURED). Added: step2_engineer_rfixes.md. Removed: none.
- Changed 18: 16 under docs/sketches (check_sketch.py, checks_s3.py, checks_s6.py, sketch_common.py, s1_mass_report.py, proposed_params.yaml, s1/s2/s3/s4/s6 specs, fixtures fast.yaml, manifest.yaml, s3_fixtures.py, s6_fixtures.py, step2r_fixtures.py), step2_engineer_rspec.md, and research/sean/gameplan.md.
- gameplan.md is outside the edit set. This spawn wrote nothing to it; the change is the orchestrator's save point during the spawn (Design Note 47 addendum 4, Progress Log rows of 2026-12-03). The orchestrator confirms against its own write.
- No other file outside the edit set changed. step2_check.py, the Step 2 record files, research/quinn/ and accumulator.md are unchanged.

### 2.4 step2_check.py (read-only run, logs\step2_check.log, 30.3 s, exit 1, MEASURED)

X2-1, X2-2, X2-4, X2-6 pass; X2-3 deferred (S5 branch, 1.6 close). X2-5 fails: the accepted S1 r14 to S6 r5 records read stale deps and keys against the live specs (the same differences as --stale). It clears at re-accept of the 2.R revisions.

## 3 Items returned or sent to Sean

Returned to a raiser: none.

To Sean (through the orchestrator), no value applied:
1. SE NOTE N4, park hold with power off: W shared between the pin and the self-locking lead is statically indeterminate; park_pin_down at N5 2037.73 N bounds the pin. The open hold path (pin, block, member a, ground) is a candidate open chain if Sean wants the hold case carried.
2. A full --controls run needs Sean's OK at a stop (Design Note 44 D3); this pass ran the selection in section 2.
3. Quinn batch 6 (Design Note 47 addendum 4 (o)): residual 229.13 N/um on Quinn's side as S6-12 reports it (Correction 2).

NOTEs to the Designer for the drawing pass: member c bolt bound (Correction 3); the bolt heads and nuts of the M16 strut joints on the clevis cheeks (R1j section 3).

## 4 Gameplan lines to change

none
