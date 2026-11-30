# Step 1.5 (b) re-check: chains, S3 load table, S6 rules after the fix pass (The Systems Engineer, 2026-11-29)

## Corrections to the brief

1. **"Quinn's 933 N (eta 0.33, T 0.45) inside the stall-up band"** (fix pass correction 2 context, gameplan items 2 and 8; `s6_spec.yaml` reported item `s6_race_fault`; `s3_spec.yaml` reported item `wob_max`; S3 load-case header) is false at Tr14x3. The stall-up band at the 0.45 N m cap is 749.99 to 921.24 N. Quinn's 933.0 N sits **11.76 N above the band top** (DERIVED). Quinn's eta 0.33 corresponds to mu 0.147 on Tr14x3 (lambda 4.37 deg), below the low end of `jackscrew.thread_mu`, 0.15 (DERIVED). The stall-down band at 0.6 N m is 999.98 to 1228.32 N, so 933 lies below that band too. Design Note 37 A9 recorded 933 inside the band on Tr12x3 numbers. After 2E the record clause has to state "outside, above the stall-up band".
2. **W 71.45 kg holds across the S3 table** (DERIVED from the overlay keys at g 9.81). W 700.89 N, 233.63 N per screw. Capture lift 267.64; retract_bind 333.63; static_lateral 508.91 compression and -41.65 tension; F_stall per screw 409.44 / 333.33 at T 0.6 and 307.08 / 250.00 at T 0.45 (mu 0.15 / 0.20, eta 0.3258 / 0.2653); P_cr 3175.57 N (d3 10.5, E 200000, K 0.7, L_t 870). Every S3-2 margin reproduces: 13.59, 11.87, 9.52, 6.24, 10.34. Stall-down kept parts 1929.21 / 1700.87 N; iris mesh and race 1584.29 / 1355.95 N; uplift while bound 220.35 / 305.20 N. Lift torque per screw: static 0.342 / 0.421, capture 0.392 / 0.482 N m.
3. **Fix pass correction 8 is right, and my FIX 4 reasoning was wrong.** The stubs are horizontal, so the chain's vertical load is radial to them and a journal carries it. The face form stands on the grounds the Engineer gives: a line contact in section at a stated z and sense.
4. **The overlay as loaded carries the 30-6060 column values.** `proposed_params.yaml` defines `frame_upper.member_E`, `member_I` and `member_I_designer` twice: lines 315 to 317 hold the steel-tube edit, lines 320 to 322 the 30-6060 values. `yaml.safe_load` (sketch_loader l.79) keeps the last key, so the overlay reads **member_E 69000, member_I 300000** (MEASURED, script `D:\Unleashed Robotics\_scratch\cutjig\open15\p2rs\dupkeys.py`). The duplicates exist in the pre-pass backup (lines 299 to 304, MEASURED). The fix pass edited the shadowed copy. No other duplicate key exists in the overlay or in s1, s2, s3, s4 or s6 spec (MEASURED).
5. **The `jackscrew.efficiency` value 0.2925 is right for Tr14x3 at mu 0.175** (DERIVED). Its source text still quotes the Tr12x3 basis: lambda 5.19 deg; 0.364, 0.299 and 0.33.

## Verdict

**NOT SIGNED.** FIX 3 to 6 and 8 to 12 are CLOSED. FIX 1, 2 and 7 are OPEN, class repeat. Five new findings, N1 to N5. N2 and N3 sit under the S6-8 gate that Sean's column ruling rests on. N3 reopens the 0.23 mm figure that ruling quotes, and goes to the orchestrator.

## 1 Findings from 1.5 (b) sign-off

Continuity measured with `D:\Unleashed Robotics\_scratch\cutjig\open15\p2rs\cont.py`, which checks main path, routes and branches end by end on the live `s6_spec.yaml` (MEASURED). Record certifier pairs measured against the S1 to S4 spec neighbour lists: all 30 S1 to S4 record pairs the S6 chains name exist as K7 pairs (MEASURED).

| FIX | Status | Control or measurement |
|---|---|---|
| 1 Continuity lint; iris_weight branch | **OPEN, class repeat** | The iris_weight branch is tagged and joins at drill_flange; main paths have no break (MEASURED). The lint rule as landed, and the Engineer's script (`p2f\work\continuity.py`), pass a route joined at one end only. Routes `screw_a` and `screw_b` in weight and stall_down start at `nut_housing_a` / `_b`, which is on no main path. There is no `ring|nut_housing_a` link, and the nut is lumped into `nut_housing_a|screw_a` (MEASURED). `route` also carries two meanings: alternatives (long_core / short_core, one per configuration) and parallels (screw sets, all present). Needed: a route joins the main path at both ends; the chains header states that every route closes and that the evaluator crosses the core routes with the screw routes. B: weight route screw_a as it stands. |
| 2 Base links split; a, b sets | **OPEN, class repeat** | Base links split in torque, weight and stall_down; members a, b on the plate; all record pair ids present (MEASURED). Residual: as FIX 1. Add `{pair: [ring, nut_housing_a], kind: one_body, route: screw_a, certifiers: ["S3 record ring\|nut_housing_c (SYM)"]}`, and split the lumped link into `nut_housing_a\|nut_a`, `nut_a\|screw_a` (SYM from c); same for b, in weight and stall_down. |
| 3 Torque base route split | CLOSED | long_core / short_core links present; both routes join drill_head and collet at both ends (MEASURED). |
| 4 Journals carrying axial load | CLOSED | Both links are `face`, with z expr and side: drill stub axis - 6 (z_F -38), iris stub axis + 6 (z_F 65.91) (DERIVED). The drawn-edge equality and u-overlap are read by K7 at (d). Reasoning as correction 3. |
| 5 Stabilizer branch; S6-4 exclude | CLOSED | Branch stabilizer_weight joins at ring with the six struts all_of; S6-4 `exclude` holds the three pairs, matched unordered (MEASURED). |
| 6 S6-6 certifier; stop against the tie | CLOSED | Certifier `S6 stack park+overtravel ...`. The stall_up chain closes from nut_housing_c to nut_housing_c (MEASURED). The tie plate sits at `top_tie_z` 1987.40 = support-box top at park + 5 + 10. The Engineer's dry run on S2 at park + 5 gives support box \| tie plate 10.00 (MEASURED by the Engineer). Frame top 2057.40 z_S. Condition at (c): the stack reader parses the `S6 stack` form with its own Z and B (fix pass section 2 row "S6-6"). |
| 7 Lateral force branch to ground; all_of | **OPEN, class repeat** | The force branch reaches base_frame and base_plate; all_of is on the struts; B hanger_90_30 is listed (MEASURED). S6-7's rule says "chain lateral closed". The chain does not return to its first member: the load enters at `core_750\|drill_head`, and no link carries base_plate to receiver to collet to core_750 (MEASURED). The moment branch ends at screw_c, ungrounded (MEASURED). Needed: the force branch continues `base_plate\|receiver`, `receiver\|collet`, `collet\|core_750` (radial grip; the short_core route as in torque), with the certifiers of the torque chain; the moment branch continues screw_c to frame_upper_c to base_frame (S3 record S3-3 segment, S2 record). |
| 8 S6-8 pose | CLOSED (pose) | `pose`: every pose capture_end to park, governing at park. Lateral term 0.2214 mm at the park ring height on member c (a 1806.34, L 1987.40, steel tube, fixed-guided), equal to the Designer's 0.221 (DERIVED, hand formula and FE, `p2rs\s68.py`). See N2 and N3. |
| 9 Iris chain closed through NEMA 23 | CLOSED | The iris chain closes at support_box_c through drill_bevel, pinion_c, drill_stub_c, drill_coupling_c and motor23_c (MEASURED). `s6_iris_torque` reports 10.62 / 18 = 0.590 against 0.556 N m (DERIVED). |
| 10 S6-10 rail tally | CLOSED | Radial ear flexures release x, y, rz redundancy; tilt ratio stated. Carriage tilt share 25.7 percent at Tr14x3 = 34.6 percent at Tr12x3 rescaled by root area x 1.526 (DERIVED, reproduced). B "rails rigid at all three carriages (flexure removed)" is listed. The radial flexures do not change the S6-8 sway: with tops tied, tangential-only carriages give 0.222 against 0.221 for full x, y carriages (DERIVED, `s68.py`). |
| 11 S3-1 case flags per screw | CLOSED | static_lateral carries s3_1 and s3_2, tension 41.65, compression 508.91 (DERIVED). `case_flag_lint` text and both B are in `s3_checks.S3-1`. Z and B land at (c). |
| 12 Acceptance order | CLOSED | S6 `status` line states the M2 order; my gameplan item 4 stands. |
| NOTE 1 Race ratio | Updated | 0.678 cube-root and 0.654 linear at 1584.29 N; `s6_race_fault` reproduces (DERIVED). |
| NOTE 2 Kept-parts force | Updated | 1929.21 / 1700.87 N at Tr14x3, T 0.6. No strength check yet. Step 2 row. |
| NOTE 3 Ring on the descent pad | Updated | 3 F_stall x 0.2075 = 254.88 / 207.50 N m at T 0.6 (mu 0.15 / 0.20), carried by carriages and rails (DERIVED). N7 Step 2 row. |
| NOTE 4 Lifting-sense faces | Unchanged | K7 class C, no sense test. |

## 2 Rule signatures

| Rule | Status | Reason |
|---|---|---|
| Chain continuity lint (FIX 1) | **NOT SIGNED** | Join test at one route end only; routes screw_a, screw_b pass while unconnected to ring (FIX 1 row). |
| S3-1 per-screw case-flag lint (FIX 11) | SIGNED | Z: static_lateral with both flags. B: s3_2 only while couple > W/3; a case with neither. |
| S6-6 stack certifier and tie-plate premise (FIX 6) | SIGNED | Condition: the `S6 stack` reader has its own Z and B at (c). |
| S6-7 all_of struts (FIX 7) | SIGNED | B hanger_90_30 1 short is outside the listed path. The chain closure is under FIX 7, OPEN. |
| S6-10 release named (FIX 10) | SIGNED | B flexure removed. |
| S3-2 stall_up reads `liftmotor.stall_torque_up` (option 1A) | **NOT SIGNED** | N4: under 2E the planted B "key absent, reads holding" gives 7.76 and passes SF 3, so a margin test cannot fire it. |

## 3 New findings (introduced by the fix pass)

**N1. Quinn's 933 N recorded inside a band it lies outside.** Correction 1. Text fix in `s3_spec.yaml` (load-case header and `wob_max`), `s6_spec.yaml` (`s6_race_fault`) and gameplan items 2 and 8 of the fix pass (superseded below). Reported value: 933.0 against 921.24, +1.3 percent (DERIVED). No gate reads it.

**N2. S6-8's governing model reads the 30-6060 values.** Correction 4. Under the overlay as loaded, the steel-tube S6-8 Z evaluates at EI 2.07e10 against the intended 9.41e10: lateral term 1.007 mm against 0.30 (DERIVED). FIX: delete `proposed_params.yaml` lines 320 to 322 (second `member_E`, `member_I_designer`, `member_I`) and keep the 30-6060 values only in `member_E_6060` / `member_I_6060`. Add a duplicate-key lint to the loader (Software Engineer, (c)). Z: the six YAML files after the delete. B: the overlay as it stands, three duplicates. Reason "duplicate key". Dry run: `p2rs\dupkeys.py` reads 3 duplicates now (MEASURED) and 0 after the delete.

**N3. S6-8 rests on an unenforced guided-top premise.** The governing value 0.227 / 0.232 mm uses fixed-guided columns: base fixed, top translation tied and top rotation fixed. The S6-8 premise lists the moment-fixed base only. The 10 mm 6061 tie plate is a weak rotational restraint at each column top. Two arcs in out-of-plane bending give 4 E I / l = 2 x 4 x 69000 x 9167 / 474.6 = 1.07e7 N mm/rad, against a column 4 E I / L of 1.90e8 (DERIVED, plate section ASSUMED). FE of three tied columns at the park ring height, member c, 100 N (DERIVED, `p2rs\s68.py`):

| Top rotational restraint per column | Lateral term at park |
|---|---|
| fixed (the S6-8 model) | 0.222 mm |
| 1.6e7 N mm/rad (1.5 x the plate estimate) | 0.580 mm |
| free (tops tied, rotation free) | 0.700 mm |
| needed for 0.300 (lateral term alone) | about 2.4e8 N mm/rad |

Every value above the fixed case fails 0.30. My FIX 8 carried the same fixed-guided premise. The steel-tube column ruling quotes 0.23 mm (Design Note 37 addendum, columns). FIX: S6-8 adds the premise "column top rotation fixed by the tie", with the tie's rotational stiffness per column top as a gated value, and a B "tie as a pin (free top rotation), 0.700". Under rule (h) the Designer states the top-end detail that carries it and its stiffness, with a dry run. To the orchestrator: the column decision rests on this value.

**N4. The 1A premise check has no B under 2E.** `s3_checks.S3-2.stall.torque_note` says "Z cap key present and below holding, B key absent reads holding". At Tr14x3, holding gives stall_up 7.76 (DERIVED), which passes SF 3. FIX: S3-2 asserts `liftmotor.stall_torque_up` present and below `liftmotor.holding_torque` as its own condition, reason "stall_up cap". B (a): key absent. B (b): key set to 0.6. Both fire on the condition, independent of margin. Under 2E the cap no longer carries S3-2. It sets the stall-up band, the stop-face load (921.24 N) and the receiver uplift.

**N5. Tr12x3 text that S3 r10 will print.** The `s3_spec.yaml` label at l.1199 reads "Tr12x3 screw L". The label at l.1890 reads "power-off hold: self-locking Tr12x3 lead". The overlay `hold.device` value (l.281) also reads "self-locking Tr12x3 lead" (MEASURED). The S3 header (l.3) and design_notes (l.68) cite Tr12x3. The load-case header still reads "B3 (hanger 17.7 kg in W)" and "26.25 kg with the top-end block". The `tension_segment` reported item reads "in the cut case", which A3 retired. It becomes "in the stall-down fault". Text fix before the S3 r10 draw. `jackscrew.efficiency` source: correction 5. The `lead`, `starts`, `thread_*_z` and nut-key sources keep their Tr12x3 history. The nut keys wait on the Designer's Tr14x3 values (fix pass section 5 item 2).

## 4 Loaded lift speed: key and RPT form (for the Engineer's residual pass)

Sean: "Slow rapid, curve later". The keys and item below follow that ruling.

Overlay, section `liftload`:
```
lift_speed_loaded: {value: 7.5, unit: "mm/s", source: "loaded lift (core on board) speed, Design Note 37 addendum after P2f (Sean, 2026-11-29): slow rapid, curve later; fixed by a motor-curve read before Step 2", status: ASSUMED}
lift_rpm_loaded: {value: 150, expr: "liftload.lift_speed_loaded * 60 / jackscrew.lead", unit: "rpm", source: "screw speed at the loaded lift speed on Tr14x3", status: DERIVED}
```
The pull-out key `liftmotor.pullout_torque_loaded` enters only with the curve read (value at `lift_rpm_loaded`, source the motor curve). No placeholder value is entered. `liftload.rapid_speed` 25 stays the empty-ring traverse key; `n_crit` reads it.

S3 reported item (RPT, no threshold, never asserted):
```
- {id: lift_pullout, text: "loaded lift at liftload.lift_speed_loaded (liftload.lift_rpm_loaded rpm): torque per screw, capture lift, at each end of thread_mu, at W; required pull-out = the larger, as N m and as percent of liftmotor.holding_torque; liftmotor.pullout_torque_loaded and margin (pull-out / required) when the curve is read, else 'curve not read (Step 2 row)'; empty-ring rapid at liftload.rapid_speed: static torque per screw and percent of holding", source: "load_cases (W_kg, capture_lift), jackscrew.lead, mean_diameter, thread_mu, thread_half_angle; liftload.lift_speed_loaded, rapid_speed; liftmotor.holding_torque, pullout_torque_loaded", needs_drawing: false}
```
Values at the fix-pass overlay (DERIVED): required pull-out at 150 rpm, **0.482 N m, 80.3 percent of holding** (capture lift, mu 0.20); 0.392 N m at mu 0.15. Empty-ring rapid at 25 mm/s (500 rpm): static 0.342 / 0.421 N m, **57 / 70 percent of holding**. At mu 0.20 that is above the 40 to 60 percent pull-out band on file (Designer 1.5 (a) 5, ASSUMED). The curve read before Step 2 must therefore cover both 150 and 500 rpm. The `s6_W` text drops its rapid sentence and points to `lift_pullout`.

## Gameplan lines to change

1. Echo Site Registry, WOB row, line 901. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 2.
Old:
```
| Largest WOB at holding torque **F_stall + W**: 874 N at T8x8 (superseded); **1104.16 to 1287.05 N** at Tr12x3 (mu 0.20 to 0.15, W 26.25 kg); F_stall 846.64 to 1029.54 N total | overlay liftmotor.holding_torque, jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r7 reported wob_max, f_stall; kept-part force for N5 (B2-7) |
```
New:
```
| Stall-down force at holding torque **3 F_stall + W**: **1700.87 to 1929.21 N** at Tr14x3, T 0.6 N m (mu 0.20 to 0.15, W 71.45 kg); F_stall 999.98 to 1228.32 N total; stall-up at the 0.45 N m homing cap 749.99 to 921.24 N total; Quinn's 933 N (eta 0.33, T 0.45) lies 11.76 N above the stall-up band (eta 0.33 is mu 0.147 on Tr14x3); iris mesh and race 1355.95 to 1584.29 N | overlay liftmotor.holding_torque, liftmotor.stall_torque_up (Design Note 37 addendum 1A), jackscrew.* (2E Tr14x3), jackscrew.thread_mu | DERIVED; S3 r10 reported wob_max, f_stall, kept_axial; Systems Engineer 1.5 (b) re-check N1 |
```

2. Detail 1.3, Load cases, Stall thrust line, line 318. Supersedes research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 8.
Old:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T_hold eta / lead (NEMA 17 holding torque, `jackscrew.lead` and `jackscrew.efficiency` stated, all ASSUMED). It applies in both directions and is independent of the cut (a crash at the end of travel).
```
New:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T eta / lead, eta from the thread friction at both ends of `jackscrew.thread_mu`; the S3 table governs at the torque each case runs at (Design Note 37 A9 with the addendum). Stall down (ring driven onto an obstruction under the tip, full current T 0.6 N m): screw below the nut in tension (S3-1), kept parts 3 F_stall + W, iris mesh and race 3 F_stall + ring-side weight; 999.98 to 1228.32 N total at Tr14x3. Stall up (homing into the top stop at the 0.45 N m cap, `liftmotor.stall_torque_up`, 1A; S3-2 asserts the cap key present and below holding): compression (S3-2), 749.99 to 921.24 N total; Quinn's 933 N lies 11.76 N above it (Systems Engineer 1.5 (b) re-check N1, N4).
- Lateral: 100 N at the tip with W and T only (severing, Design Note 37 A8, load-case premise); the tilt couple 100 x 846.5 / (1.5 x 205) = 275.28 N adds to the worst screw and lifts the opposite one (W / 3 - couple = -41.65 N) (case static_lateral, S3-2 and the S3-1 flag lint).
- Loaded lift: `liftload.lift_speed_loaded` 7.5 mm/s (150 rpm on Tr14x3, ASSUMED; Design Note 37 addendum after P2f), reported against the motor pull-out (S3 RPT lift_pullout: required 0.482 N m, 80.3 percent of holding, at mu 0.20); the empty-ring rapid `liftload.rapid_speed` 25 mm/s needs 0.421 N m (70 percent) at mu 0.20; motor curve at both speeds before Step 2.
```

3. Echo Site Registry, axial design load row, line 899, fragment.
Old:
```
the lift-stall fault (S3 load table governs: F_stall total 1029.54 N at mu 0.15, 846.64 N at mu 0.20, DERIVED; Quinn's 933 N is 3 x 311 at eta 0.33 ASSUMED, inside that band; kept parts and the metal stop see 3 F_stall + W, 1519.04 / 1336.14 N at W 49.90 kg (drill 35.16 kg, hanger excluded); the iris mesh and race see 3 F_stall + ring-side weight, 1174.12 / 991.22 N
```
New:
```
the lift-stall fault (S3 load table governs at Tr14x3, W 71.45 kg: stall-down at T 0.6 N m F_stall total 1228.32 N at mu 0.15, 999.98 N at mu 0.20; stall-up at the 0.45 N m homing cap 921.24 / 749.99 N, DERIVED; Quinn's 933 N is 3 x 311 at eta 0.33 ASSUMED, 11.76 N above the stall-up band and below the stall-down band (Systems Engineer 1.5 (b) re-check N1); kept parts see 3 F_stall + W, 1929.21 / 1700.87 N; the iris mesh and race see 3 F_stall + ring-side weight (36.29 kg), 1584.29 / 1355.95 N
```

4. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 12 New; apply after it.
Old:
```
(Designer 1.5 (b) sign-off FIX 4; premise: moment-fixed column base, B column base pinned)
```
New:
```
(Designer 1.5 (b) sign-off FIX 4; premises: moment-fixed column base, and column top rotation fixed by the tie, with the tie's rotational stiffness per column top gated against about 2.4e8 N mm/rad (lateral term 0.30 at park); B column base pinned; B tie as a pin, free top rotation, 0.700 mm; the 10 mm tie plate estimate 1.07e7 N mm/rad gives 0.58 to 0.70 mm, open to Sean (Systems Engineer 1.5 (b) re-check N3); overlay duplicate keys member_E / member_I removed (re-check N2))
```
