## Corrections to the brief

Tags: MEASURED (read from the named file, record field or run), DERIVED (arithmetic, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p4y\calc.py`, log calc.log), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value).

1. The brief quotes the Step 2 open's checklist wording. Gameplan detail 2 l.465 carries the amended wording (my options-review gameplan item 3, applied): item 2 accepts "the batch item ID with the ASSUMED value used", item 3 accepts "a DERIVED value with its premise and the Loftsman hand-check reference", and a multi-item row is checked one item per line (MEASURED). The table below applies l.465.
2. The Design Note 46 addendum is not in the gameplan; Design Note 46 at l.1029 ends at "2.R opens at STOP S2-B" (MEASURED). The addendum text used is the brief's.
3. Tests outside the record touch the R2-16 keys: `tests/test_params_bom.py` P10 pins `icd.stop_rating` 1000, `icd.column_foot_moment` 100, `icd.coaxiality_chain` [0.32, 0.20, 0.283, 0.15] (sum 0.953), `upper.raise_fuse` 300, asserts "1000" in `upper.metal_stop` and the ASSEMBLY.md sentence "Hard stop means the metal descent stop owned by the upper assembly" (l.354 to 435, MEASURED). Detail 4a's seed list names the tests but omits `stop.rated_load`, `icd.stop_rating` and these value pins (gameplan l.498, MEASURED).

## 1 Runs

| Run | Result | Seconds |
|---|---|---|
| `step2_check.py --record research/sean/cr_scratch/step2_lift_decision.md` | X2-1 pass, X2-2 pass, X2-3 deferred ("S5 branch deferred to 1.6 close"), X2-4 pass, X2-5 pass, X2-6 pass; equal to the P3 run | 22.2 (MEASURED) |
| calc.py (retract-with-bind drive need, full-current stall-up, pad member moment) | section 3.1, FIX 2 | <1 |

No `check_sketch.py` run; nothing written under docs/sketches/. TMP `D:\Unleashed Robotics\_scratch\cutjig\tmp`: 1 entry before, 1 after (MEASURED). Log `D:\Unleashed Robotics\_scratch\cutjig\open2\p4y\step2_check_out.txt`.

## 2 Checklist (gameplan detail 2 l.465)

Items: (1) a consolidating row cites the accepted revision and the Design Notes 13 entry or Design Note of the pick; (2) every other row cites its source, a batch answer, or the batch item with the ASSUMED value; (3) the reason names a check ID, a DECLARED source, or a DERIVED value with premise and Loftsman hand-check reference; (4) a choice, or an owner and a due step. "n/a" = not a consolidating row. "P4L" = the DV hand check is the parallel Loftsman P4L pass; the item passes on its sign.

| Row | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| R2-1 | PASS: S3 r12, S6 r5; DN 31 M2, DN13 S3-r7, S3-r12, DN 43; top stop DN 37 A10 | PASS: D13 (i), DN 46 | PASS: X2-2, S6-6, S3 RPT lift_torque, S6 RPT s6_spin; DV-7 (P2L-R; new-W values P4L) | PASS: choice |
| R2-2 | PASS: S3 r12; DN 31, DN13 S3-r7, S3-r12, DN 43 | n/a | PASS: S3-2, S6-6 | PASS |
| R2-3 | PASS: S3 r12; DN 31, DN 37 2E, DN13, DN 43 | n/a | PASS: S3-2, RPT pcr_margin | PASS |
| R2-4 | PASS: S6 r5, S1 r14, S2 r14; DN 37 B2 and addenda, DN13 S6-r5, S1-r14, S2-r14, DN 43 | n/a | PASS: X2-3, S6-3, S6-7, S6-8, s6_coax_a (DECLARED Quinn R10) | PASS |
| R2-5 | n/a | PASS: D1, DN 46; B5-4, B4-2 | PASS: S6-4, S6-5, RPT s6_race_fault, s6_pinion_forces; DV-5 (P2L section 4; new-W P4L) | PASS: choice; owner Quinn, Step 3 |
| R2-6 | PASS: S3 r12; DN 37 2E, DN13 S3-r12, DN 43 | n/a | PASS: X2-1, S3-2; DV-9 (P4L) | PASS |
| R2-6a | n/a | PASS: D2, DN 46; B2-1 Sean's row | PASS: S3 RPT L_min | PASS: Sean, 2.R |
| R2-7 | n/a | PASS: DN 45 item 6 | PASS: X2-4 | PASS |
| R2-7a | n/a | PASS: D3, DN 46; B5-1 | PASS: RPT lift_torque, lift_pullout, s6_iris_torque; DV-7 | PASS: Sean, 2.R |
| R2-8 | n/a | PASS: D4, DN 46; B5-1 | PASS: RPT lift_pullout, lift_torque; DV-7, DV-13 (P4L) | PASS: choice; Sean, 2.R (curve) |
| R2-9 | n/a | PASS: DN 45 item 6; DN 31 | PASS: S3-2 (buckling only; FIX 2) | PASS |
| R2-10 | n/a | PASS: D5, DN 46; B5-2 | PASS: RPT wob_max, S6-5; DV-10 (P2Y-R; new-W P4L), DV-11 (P2L section 2) | PASS: Designer, Engineer, 2.R |
| R2-11 | n/a | PASS: D6, DN 46; B5-3 | **FAIL**: DV-12 hand check cited as "option sheet R2-11"; the Loftsman value is P2L l.29 (0.07379, agree) | PASS: Designer, 2.R |
| R2-12 | n/a | PASS: D7, DN 46; N10 | PASS: S1 RPT tip_force, S2 RPT tip_force_footprint; R1 DECLARED | PASS |
| R2-13 | n/a | PASS: D8, DN 46; B5-8 | PASS: S6-5, RPT kept_axial, seat_bearing; DV-4 (P4L) | PASS: Quinn, Step 3 |
| R2-14 | n/a | PASS: D9, DN 46; B5-6, B5-7 | **FAIL**: DV-2 hand check cited as "option sheet R2-14"; the Loftsman value is P2L section 7 l.142 (B 19.678 kg, 33.13, rest 70.1, agree) | PASS: Engineer, Designer, 2.R |
| R2-15a | n/a | PASS: D10 A; operator-task table | PASS: operator-task table (DECLARED) | PASS: Designer, 2.R |
| R2-15b | n/a | PASS: D10 A; DN13 S3-r7 | PASS | PASS: Designer, 2.R |
| R2-15c | n/a | PASS: D10 A; DN 27 O1-B | PASS: S2 RPT s2_5b_strike_list | PASS: Designer, 2.R |
| R2-15d | n/a | PASS: D10 A (option sheet D10 A text "core strap kept as the loading aid") | PASS: DECLARED D10 A | PASS: choice |
| R2-15e | n/a | PASS: D10 A | PASS: operator-task table | PASS: Designer, 2.R |
| R2-15f | n/a | PASS: D10 A; DN 37 A13 | PASS: S6 RPT s6_f6 | PASS: Designer, 2.R |
| R2-16a | n/a | PASS: D11 A on D5 B | PASS: DN 2 (DECLARED) | PASS: Engineer, 4a; 4c |
| R2-16b | n/a | PASS: D11 A on D6 C | PASS | PASS |
| R2-16c | n/a | PASS: D11 A on D10 A | PASS | PASS |
| R2-16d | n/a | PASS: D11 A; DN 37 A3 | PASS | PASS |
| R2-16e | n/a | PASS: D11 A | PASS | PASS |
| R2-16f | n/a | PASS: D11 A | PASS | PASS |
| R2-16g | n/a | PASS: D11 A; P2Y-R FIX A | PASS: DV-10; Loftsman P2L-R NOTE 1 | PASS |
| R2-16h | n/a | PASS: D11 A | PASS: s6_coax_a | PASS (value gap: FIX 5) |
| R2-16i | n/a | PASS | PASS: RPT wob_max | PASS: Sean, 4a (superseded by addendum (c), section 4) |
| R2-16j | n/a | PASS: D11 A | PASS: S6-3 | PASS |
| R2-16k | n/a | PASS: D11 A on D7 A | PASS: S1 RPT tip_force | PASS |
| R2-16l | n/a | PASS: D11 A on D5 B | PASS | PASS |
| R2-16m | n/a | PASS: D11 A | PASS: S6-3, S6-5 | PASS |
| R2-16n | n/a | PASS: D11 A; DN 2 | PASS | PASS |
| R2-16o | n/a | PASS: D11 A | PASS: S6-5, s6_members_stock | PASS (content: FIX 4) |
| R2-17a | n/a | PASS: D12 A; P2L section 8 | PASS: S6 RPT s6_clearances | PASS: Loftsman, 2.R |
| R2-17b | n/a | PASS: D12 A | PASS: DECLARED D12 A | PASS: Engineer, 2.R |
| R2-17c | n/a | PASS: D12 A | PASS | PASS: Engineer, 2.R |
| R2-17d | n/a | PASS: D12 A; DN13 S3-r7 | **FAIL**: DV-3 hand check cited as "option sheet R2-17d"; the Loftsman value is P2L l.36 (+3 x 0.09 kg, agree) | PASS: Engineer, 2.R |
| R2-17e | n/a | PASS: D12 A | PASS: DN 43 | PASS |
| R2-17f | n/a | PASS: D12 A | PASS | PASS: Designer, 2.R |
| R2-17g | n/a | PASS: D12 A | PASS | PASS |
| R2-17h | n/a | PASS: D12 A | PASS | PASS: Sean, Step 3 |
| R2-17i | n/a | PASS: D12 A; DN 44 D2 | PASS | PASS |
| R2-17j | n/a | PASS: D12 A; P2L FIX 3 | PASS | PASS |

FAILs: item 3 on R2-11, R2-14, R2-17d (hand-check reference, FIX 6). Items 1, 2, 4: none.

## 3 Review

### 3.1 Loops under the chosen options

| Loop | Members (S6 r5 chains) | Status under the picks |
|---|---|---|
| Weight, S6-4 | drill mesh, stub shafts, bushings, boxes, ring, nuts, screws, anchors, members a, b on the plate, c on the frame | closed; W 74.22 kg moves loads only |
| Torque, S6-3 | carriages, rails, columns, base, receiver, **collet|receiver "declared: collet foot key at theta 37, not drawn (S4 figure note); Step 2 bolt / key row"** (s6_spec.yaml l.2726, MEASURED), collet, core | **open at a link the spec assigns to Step 2; no record row (FIX 1)**. R2-16j's rewrite text routes drill torque through this link |
| Stall-down obstruction, S6-5 | as R2-16m; `drill_head|drill_tube` declared, no joint on file | open at B4-2, accepted as the one undesigned link by D1 |
| Descent end (D5 B) | ring, pad k, post, arm, cleat, member k, bracket_anchor_k, anchor k, screw k, nut k, ring (2.R, red-first) | closes by geometry once drawn; the member a and b foot carries the pad moment through a link the chains record as `face_record` only (FIX 4) |
| Park pin (D6 C) | none stated: R2-11 and section 3.1 name pin, latch on a frame member, flag, switch; no load case, no chain | **open (FIX 3)** |
| Stall-up, S6-6 | stop sleeve, guide, guide bracket, member c, anchor bracket, anchor, bearing, screw | closed at the 0.45 cap as written; addendum (a) raises the load (section 4) |
| Retract with bind (F_bind 300 N, R2-9) | screws in compression; the drive must deliver W + F_bind (S3 load case `retract_bind`) | **drive capacity not on record (FIX 2)** |
| Lateral, S6-7 / S6-8 | stabilizer, rollers, hanger, ring, carriages, rails, columns, box ring, base | closed; D9 B stiffens the hanger |

Retract with bind (DERIVED, calc.py; per-screw force (W g + 300) / 3, eta from S3 RPT f_stall at T 0.6, lead 3):

| W | Core aboard | Per screw | mu 0.15: percent of F_stall 409.44 | mu 0.20: percent of F_stall 333.33 |
|---|---|---|---|---|
| 71.33 kg (accepted) | no (S3 case as filed) | 333.23 N | 81.4 | 100.0 |
| 71.33 kg | 10.4 kg | 367.24 N | 89.7 | 110.2 |
| 74.22 kg (2.R) | no | 342.69 N | 83.7 | 102.8 |
| 74.22 kg | 10.4 kg | 376.69 N | 92.0 | 113.0 |

At mu 0.20 the full-current static stall force equals the filed case at the accepted W (S3 RPT screw_share retract_bind 333.23 against f_stall 333.33, MEASURED) and falls short at the 2.R W and with the captured core. Pull-out at lift speed sits below holding. The S3 case caps the buckling force at F_stall (s3_spec.yaml l.145), which is the same fact read from the screw side: the drive stalls before it frees a 300 N bind at mu 0.20.

### 3.2 Interfaces

1. **Collet to receiver (torque).** Declared key, not drawn, owner "Step 2 bolt / key row" (FIX 1).
2. **Member a, b foot.** R2-16o reads "steel-tube columns on moment-fixed welded foot plates into the base frame; members a and b on the base plate, member c on the base frame". The overlay agrees with both halves separately: `frame_upper.foot` puts a, b "on the plate top over the end members", `frame_upper.member_material` gives every member a "moment-fixed welded foot plate with 4 x M8 into the base frame" (proposed_params.yaml l.315, l.339, MEASURED). S6 records `frame_upper_a|base_plate` and `frame_upper_b|base_plate` as `face_record` in weight and stall-down; only `frame_upper_c|base_frame` is `fastened` with a moment branch (s6_spec.yaml l.2784 to 2876, MEASURED). Under D5 B pads a and b put about 82.3 N m each into these feet (DV-10 at 74.22 kg, 652.13 N x 126.2 mm, DERIVED). The joint that carries it (foot plate bolted through the 12 mm plate into the end members, or another form) is unnamed (FIX 4).
3. **Pad faces to the re-levelled ring.** Under B each screw drives to its own pad and stalls; the ring takes the height difference of the three pad faces as tilt, which the three HGH15CA carriages on their rails resist. No pad-face height tolerance is stated against the per-screw home switch repeatability (FIX 4).
4. **Park pin to frame.** Latch member, pin load case and the operator sequence (pin out, re-home, pin in) unnamed (FIX 3).
5. **Controller inputs.** Three home switches (R2-1), pin-in switch (R2-11), gear-guard interlock (R2-15a), and under the addendum a retract current limit beside full-current homing: one controller, no row lists its inputs and modes (NOTE 1).

### 3.3 Design Note 2 statuses against ASSEMBLY.md and the icd keys

Design Note 2's list (`upper.metal_stop`, `upper.park_lock`, strap keys, `icd.torque_reaction`, `icd.tipover_statement`, ASSEMBLY.md Load path) is complete in R2-16a to o, with the detail 2 additions (`stop.rated_load`, `icd.stop_rating`, ICD "stop rating", `icd.column_foot_moment`, `icd.coaxiality_chain`, U15). Coherent: a, b, c, d, e, f, j, l, m against S6-3, S6-5 and the overlay. Gaps:

1. **R2-16h** names the replacing function and gives no values for the two chain entries (0.283 column foot, 0.15 carriage guide). The ASSEMBLY.md ICD row "coaxiality 1.0 (chain 0.953)" (l.116) carries the sum, `spigot_hole_dia` reads entry [1], and test_P10_coaxiality_chain_sums_inside_budget asserts 0.953. The row must state kept or new values and list the ICD row (FIX 5).
2. **R2-16n** retires the Load-path bullet "Manual raise (U15)"; the ICD row list "U15 manual raise" (l.116) is not dispositioned (FIX 5).
3. **R2-16o** contradicts the S6 foot records for a and b (3.2 item 2).
4. **R2-16k** quotes the S1 r14 tip forces "of the accepted revision"; at 4c the accepted revision is the 2.R one (370 to 594 N, 225 to 247 N at 74.22 kg, DERIVED, record section 3.1) (NOTE 2).
5. **Test pins.** R2-16a, d, e, g, h, l each break a P10 assertion (Correction 3); detail 4a's seed omits `stop.rated_load`, `icd.stop_rating` and the value pins (gameplan items 1 to 3).
6. **Quinn column.** Section 4 puts all of R2-16 under N8, N9; rows R2-16c, g, j, k read "no". `strap.*`, `icd.column_foot_moment`, `icd.torque_reaction` and `icd.tipover_statement` sit in ICD_FROZEN and in Quinn's frozen concept table that test_P10_every_key_in_concept_icd_table_exists reads, so N9 applies to each (FIX 7).

### 3.4 Step (i) list

Checked against `keys_read` of s1_checks_r14 to s6_checks_r5 (MEASURED). Correct: `stop_pad_count` (S2, S6); `stop_pad_theta`, `stop_pad_r_in/out/width`, `descent_arm_*` (S1, S2, S3, S6); `hanger.strut_od` (S2, S3, S6), `hanger.mass` (S3, S6), `hanger.stiffness_struts` (S6); `jackscrew.nut_mass` (S3, S6); `upper.metal_stop` (S1, S2, S6); S4 through `spec_read` s3_spec.yaml; no spec reads `upper.park_lock`, `stop.rated_load`, `icd.stop_rating`, `icd.column_foot_moment`, `icd.coaxiality_chain`, `icd.torque_reaction`, `icd.tipover_statement`. Sketches opened S1, S2, S3, S4, S6: complete for the picks as written. Gaps:

1. The three items of FIX 1 that are drawn members (collet key, nut press pads, rear nut shoulder screw) are not in section 3.1; if Step 2 picks a form, S4 (key, pads) and S3 (shoulder screw) open.
2. The expected-change table omits S6-6 and the S3 receiver uplift; both move under the addendum (section 4), not under the picks as written.
3. D13 row "none": superseded by the addendum (section 4).

### 3.5 Quinn-dependent rows against batch 5

Batch 5 (`step1_quinn_batch5.md`, MEASURED) matches section 4 row for row: B5-1 to R2-7, R2-7a, R2-8; B5-2 to R2-10, R2-16a; B5-3 to R2-11; B5-4 and B4-2 to R2-5; B5-5 to R2-6; B5-6, B5-7 to R2-14, R2-4; B5-8 to R2-13; all at W 74.22 kg with the per-kg slopes. B2-3 to B2-6 disposed as Sean's rows. Under the addendum B5-1 ("with a 0.45 N m homing cap") and B5-5 ("stall up 10.34") are stale before sending (section 4).

### 3.6 Sean's rulings carried

D1 to D12 carried exactly, including "race 0.922 governs until Quinn states his basis", "rapid only with the ring unloaded until the 500 rpm pull-out is shown at 0.420 N m or more", "reopens Design Note 27", "replaces Design Note 45 (3) for N5", "nothing executed before Quinn's review". D13 (i) carried exactly as ruled at S2-A. The record's Correction 1 (D5 B moves no W) matches addendum (d).

## 4 What the Design Note 46 addendum changes in the record

| Addendum | Record location | Change |
|---|---|---|
| (a) D13 (ii), homing at full current | R2-1 choice, reason, options | "Homing approach to the top stop at the 0.45 N m cap, with no core aboard ... (D13 (i))" becomes homing at full current, Design Note 37 addendum 1A reopened for homing; stall_up at T 0.6 margin 7.76 against SF 3 on Tr14x3 (3175.6 / 409.44, DERIVED) |
| (a) | R2-11 reason | stall-up band at full current 999.98 to 1228.32 N (S3 RPT wob_max stall-down band, MEASURED) replaces 749.99 to 921.24 N as the load of a homing move into an engaged pin |
| (a) | R2-6 reason, DV-9, section 3.1 S3-2 row | stall up 10.34 becomes 7.76 |
| (a) | section 3.1 D13 row | `liftmotor.stall_torque_up` (S3, S6 keys_read) moves to holding or retires: S3 and S6 re-run (addendum); S3-2 `cap_key` rule "below liftmotor.holding_torque (0.45 < 0.6)" and its B control "key set to 0.6 (equal to holding)" invert (s3_spec.yaml l.175, MEASURED); S3 wob_max stall-up band and Quinn 933 N comparison (B4-4 premise); receiver uplift 3 F_stall - W at full current 500.26 N at mu 0.15, W 74.22 kg (DERIVED); S6-6 top-stop load |
| (a) | step2_check.py X2-1 | "stall up at the 0.45 N m homing cap" premise changes; X2-1 text and fixtures follow at 2.R |
| (a) | DV-8, record Items to Sean 1 | homing headroom retires; no mass budget binds pin, guards, camera on homing grounds |
| (a) | batch 5 B5-1, B5-5 | "with a 0.45 N m homing cap" and "stall up 10.34" restated before sending |
| (a) | record gameplan item 10 (Sync echo) | "homing at the 0.45 N m cap only with no core aboard, Design Note 46 D13 (i)" superseded |
| (b) | R2-5, R2-8, R2-13 | ruled values 0.938, 0.437 N m, 1956.38 N replace the "stale at 2.R" wording; DV-5, DV-13, DV-4 become the ruled values |
| (c) | R2-16i | choice "retract current limit", checked against F_bind 300 N; owner The Engineer (Step 4 list). At mu 0.20 full current gives 999.98 N total against W + F_bind 1028.06 N at 74.22 kg (FIX 2): the check has no band there |
| (d) | Correction 1, DV-1 | agree; no change |

## Verdict

**FIX, 7 items.** Checklist FAILs: item 3 on R2-11, R2-14, R2-17d. Loops open: torque at the collet key (no row), park pin (no load case or chain), retract with bind (drive capacity). Interfaces undesigned: member a, b foot under the pads, pad-face tolerance.

## FIX

1. **Rows the accepted specs assign to Step 2.** Basis 3.1, 3.4 item 1 (MEASURED): (a) s6_spec.yaml l.2726 torque chain `collet|receiver` "declared: collet foot key at theta 37, not drawn (S4 figure note); Step 2 bolt / key row", on the S6-3 route R2-16j writes into the ICD; (b) s4_spec.yaml l.151 "nut press pads", owner "Step 2 (not placed in params)"; (c) s3_spec.yaml l.278 "rear nut shoulder screw", owner "Step 2 (nut housing model, ring.nut_screw)"; (d) s4_spec.yaml l.153, 154 push rod and pucks, taller collet, owner "Step 2", ruled out by Design Note 34. Add R2-18a to d, each with a choice or an owner and a due step, (a) with its Opens entry (S4, S6). The P2Y inventory did not list them.
2. **R2-9 retract with bind: drive capacity.** Basis 3.1 table. Add to R2-9 the drive need of the retract-with-bind case: at mu 0.20 the full-current stall force equals the filed case at the accepted W (100.0 percent) and falls short at 74.22 kg (102.8 percent) and with the captured core (110.2 / 113.0 percent) (DERIVED). State whether the case carries the core, and what frees a 300 N bind at mu 0.20 (Sean's ruling: F_bind value, a 0.20 premise, or a recorded limit). The addendum (c) current-limit check depends on it. Dry run: calc.py log.
3. **R2-11 park pin: load case and chain.** Basis 3.1, 3.2 item 4. Name the latch member, the pin load case (hold redundancy at W; a failed interlock at the stall-up band, 999.98 to 1228.32 N under the addendum), the 2.R S6 chain (ring, pin, latch, member k, bracket_anchor_k, anchor k, screw k, nut k, ring), red-first, and the operator-task sequence pin out, re-home, pin in.
4. **R2-10 and R2-16o: pad-to-frame interfaces.** Basis 3.2 items 2, 3. (a) Name the member a and b foot joint that carries about 82.3 N m per member and the pad compression (DV-10); the 2.R landing chains record it with its kind and a moment branch as member c has; R2-16o's text follows the joint. (b) State the pad-face height tolerance against the home-switch re-level and the carriage tilt it imposes; owner The Designer, 2.R.
5. **R2-16h and R2-16n: ICD rows.** Basis 3.3 items 1, 2. R2-16h states the two chain entries' values (kept or new) and lists the ASSEMBLY.md ICD row "coaxiality 1.0 (chain 0.953)" and `receiver.spigot_hole_dia`; R2-16n disposes the ICD row "U15 manual raise".
6. **Hand-check references.** Basis section 2. DV-2, DV-3, DV-12 Hand check cells cite step2_loftsman_hand_values.md section 7 l.142, section 1 l.36, section 1 l.29.
7. **Quinn column of R2-16c, g, j, k.** Basis 3.3 item 6. "yes (N9)" to match section 4.

## NOTE

1. One controller carries three home switches, the pin-in switch, the gear-guard interlock and, under the addendum, two up-direction current modes (homing full, retract limited). A controller I/O and mode line in R2-1 at 2.R makes it one designed interface.
2. R2-16k's quoted tip forces are r14 values; at 4c they come from the 2.R S1 mass report.
3. 48.3 x 4 strut tube, the two added pads, posts, arms and cleats, and the pin hardware enter the S5 stock map at 1.6 (X2-3 S5 branch).

## Gameplan lines to change

1. Detail 4a, seed list "Keys" (l.498).
Old:
```
`stop.pad_xy` (column face 244), `icd.coaxiality_chain`
```
New:
```
`stop.pad_xy` (column face 244), `stop.rated_load`, `icd.stop_rating`, `icd.coaxiality_chain`
```

2. Detail 4a, seed list "tests/test_params_bom.py" (l.498), ICD_FROZEN pins.
Old:
```
`stop.height_range`, `icd.coaxiality_chain` by value)
```
New:
```
`stop.height_range`, `icd.coaxiality_chain`, `icd.stop_rating` 1000 and `icd.column_foot_moment` 100 by value)
```

3. Detail 4a, seed list "tests/test_params_bom.py" (l.498), stop-ownership test.
Old:
```
test_P10_stop_ownership_upper_assembly;
```
New:
```
test_P10_stop_ownership_upper_assembly (asserts "1000" in `upper.metal_stop` and the ASSEMBLY.md sentence "Hard stop means the metal descent stop owned by the upper assembly"; both REWRITE under Step 2 R2-16a, R2-16l);
```

4. Detail 2, carried-items row (l.461).
Old:
```
Design Note 43 drawing NOTEs: owner and step each.
```
New:
```
Design Note 43 drawing NOTEs; items the accepted specs assign to Step 2 (s6_spec.yaml torque chain collet|receiver "Step 2 bolt / key row"; s4_spec.yaml nut press pads, push rod and pucks, taller collet; s3_spec.yaml rear nut shoulder screw and nut housing model): owner and step each.
```
