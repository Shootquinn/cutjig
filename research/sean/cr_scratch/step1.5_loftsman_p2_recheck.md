# Step 1.5 (b) re-check: The Loftsman on research/sean/cr_scratch/step1.5_engineer_spec_fixes.md (2026-11-29)

Scope: the 12 FIXes of research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md on the live tree (docs/sketches/proposed_params.yaml, s1, s2, s3, s6 specs after the fix pass), plus the orchestrator's four numbers. Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p2rb\ (arith.py, ev.py, ov_dedup.yaml); plan pairs run with ..\p3b\plan_pairs.py on the live tree.

## Corrections to the brief

1. "S6-8 steel tube 0.227 / 0.232, both terms" (fix pass row Designer 4, s6 `S6-8.models.designer_steel_tube`): 0.227 / 0.232 is the **lateral term alone at the member top** (P L³ / 12 EI, L 1975.40 / 1987.40). The rule's own quantity at the park ring height reads lateral 0.217 / 0.221 + torque term 0.058 / 0.059 = **0.275 / 0.280 mm** against 0.30 (DERIVED). It passes, with 0.020 left, not 0.07.
2. The steel-tube values do not load. `frame_upper.member_E`, `member_I` and `member_I_designer` each appear twice in proposed_params.yaml (lines 315 to 317 and 320 to 322). PyYAML keeps the last copy, so `sketch_loader.Params` reads **member_E 69000, member_I 300000** (MEASURED). New finding N1.
3. "Six-DOF 26.3 at r 125" (s6 `s6_hanger_stiffness`, fix pass gameplan item 13): that number belongs to the retired bottom-node radius. On the drawn stand-in (drop 742, bottom nodes r 145) the six-DOF solve reads **26.28 N/µm**. Struts only reads 26.76 (DERIVED, arith.py). New finding N2.
4. My own (b) FIX 9 carriage shares (0.6 / 9.2 / 34.6 percent) do not reproduce from my scratch script (p3b\signoff_arith.py reads 0.2 / 2.5 / 12.0 on the free-top column model). They are withdrawn. The replacement values below use the end condition as drawn (tops tied by the plate) and the governing pose park (FIX 9).

## Orchestrator numbers

| Item | Fix pass | Loftsman | Verdict |
|---|---|---|---|
| W, term by term | 71.45 kg, 700.89 N, 233.63 per screw | drill 35.16 + ring 2.97 + 3 boxes 3.252 + 3 NEMA 23 3.0 + 3 NEMA 17 1.05 + 6 pinions 3.0 + 3 nuts 0.15 + 3 carriages 0.6 + 6 stubs 0.4962 + 12 bushings 0.12 + 6 couplings 0.30 = 50.098; + stabilizer 3.85 + hanger 17.498 = **71.446 kg, 700.89 N, 233.63 N** (DERIVED; the S3 `load_cases.W_kg` expression holds the same 13 terms on the same keys, MEASURED) | agrees. Note: the `stabilizer.mass` source lists ring 2.85 + carriers 0.38 + rollers 0.30 + lugs 0.30 = **3.83**, not 3.85. The ring alone checks: 6061, OD 330 / ID 200 x 20 less three pockets = 2.852 kg (DERIVED). The Designer states which value is right. At 3.83, W reads 71.43 and static reads 13.60. |
| S3-2 margins, Tr14x3 (d3 10.5, d2 12.5, K 0.7, L_t 870) | P_cr 3175.57; static 13.59, capture 11.87, retract 9.52, static_lateral 6.24, stall_up 10.34 | P_cr 3175.57 N; per screw 233.63 / 267.64 / 333.63 / 508.91 / 307.08 (T 0.45, mu 0.15, eta 0.32582); margins **13.59 / 11.87 / 9.52 / 6.24 / 10.34**; stall_up at 0.6 reads 7.76; lambda 4.37 deg against phi 8.83 deg (DERIVED) | agrees. Two-screw bound W / 2 + M / r = 763.37 N reads 4.16, also above SF 3 (DERIVED). The retract cap at mu 0.20 (333.33) sits 0.30 N under the uncapped 333.63, so the table is conservative by that amount. |
| Hanger | 17.50 kg, 26.76 N/µm | horizontal 205.366, L 769.90, A 482.55, mass **17.498**, struts only **26.76**; six-DOF 26.28 (DERIVED) | agrees; the six-DOF text is stale (N2) |
| Bevel toe | 137.72 | r_toe 138.408, k_toe 0.82386, toe tip 138.408 - 5.064 x 0.82386 x sin 9.4623 = **137.722**; heel tip 167.167; gear OD 336.637; gear corners 138.670 / 168.318 (DERIVED). The Designer's 137.58 is the unscaled form (DERIVED 137.576) | agrees. 28 place rows read `pinion.r_toe_tip` (S1 6, S2 9, S3 3 + 1 omit x-expression, S6 9), MEASURED by grep |

Stall rows reproduce (DERIVED): stall_down 3 F_stall + W 1929.21 / 1700.87, iris mesh and race 1584.29 / 1355.95 (528.10 / 451.98 per iris pinion), race ratio 0.678, bushing 0.654, uplift 220.35 steel / 305.20 CF-PC, stall_up band 921.24 / 749.99 with Quinn's 933 N above the T 0.45 band top by 11.76 N. The fix pass's "Quinn's 933 N inside it" (gameplan item 8) is wrong at Tr14x3: the T 0.45 band is 749.99 to 921.24. Quinn's 933 N falls inside the Tr12x3 band (846.64 to 1029.54), not the Tr14x3 band. Capture-lift torque 0.392 / 0.482 N m and static 0.342 / 0.421 N m (DERIVED) also agree.

## 1 Findings

| FIX | Status | Control or measurement |
|---|---|---|
| 1 Hanger drop to the drawn nodes | **CLOSED** | `hanger.drop` expr = 840.5 - 88.5 - 10 = 742.0 (MEASURED in the overlay; it composes with the Designer's r 145, correction 1 of the fix pass). The cascade agrees (table above). |
| 2 One addendum basis (a) to (f) | **CLOSED** | (a), (b) exprs on file, evaluating to 336.637 / 138.670 / 168.318. (c) 137.72 on 28 rows. (d) `r_heel` relabelled, `r_heel_tip` 167.17. (e) `vertices` on pinion_c and iris_pinion_c; the offsets 27.18 = 28 k + a_p k cos gamma and 32.995 = 28 + a_p cos gamma (DERIVED). (f) pinion_c \| drill_flange N with the reason (s6 l.1302). The renderer reader lands at (c). |
| 3 S6-2 reads geometry that can be wrong | **OPEN, class repeat** | `S6-2.apex_estimates` text landed and estimate (i), the tip line through the corner keys, is independent: apex z_F -31.967 on the keys as filed (toe z_F -10.50), miss 0.033 (DERIVED). The data the rule reads did not land. (ii) The drill_bevel / iris_bevel `pitch` blocks still take the heel z as `gear.apex_above_tip + R / 6` and the apex from `gear.apex_above_tip` (s6 l.413 to 416, 514 to 517), so (ii) returns the key it is checked against. (iii) pinion_c and iris_pinion_c list `pitch` in `sub_artists` (l.1316, 1344) with no `pitch` block. Needed: the gear pitch heel z from the drawn corner (`gear.heel_tip_above_tip + gear.addendum * sind(gear.pitch_angle)`, z_F -4.00), and a pinion `pitch` block from the pinion keys as FIX 3 (iii) states. |
| 4 Rail, carriage, ear | **CLOSED** | (a) Through Designer FIX 2: at the stop (park + 5) the carriage top is 1902.04 z_S against the rail top 1907.04, 5.00 (MEASURED, ev.py on S2). (b) All three ears at capture_end and park: ear \| carriage 0.00, ear \| rail 13.00, ear \| column 28.00 (MEASURED, plan_pairs.py on S2). (c) carriage \| column 4.30 on all three (MEASURED). The double-class half of (c) was not a defect: sketch_loader.py l.121 to 127 drops a group entry whose id the row declares explicitly, so the explicit rail N and column G 4.3 win over `s1_5b_base` / `fixed_g10`. |
| 5 Barrel socket end | **CLOSED** | Row `barrel_socket_end` (s6 l.253): drill_top to tip + 810, aluminium, face on back_cap at the floor. torque, weight and stall_down are routed through it (l.2260 to 2266, 2323 to 2324). drill_tube \| back_cap is G 0 at the mouth. back_cap piece 5 reads `drill.cap_plate_bore` 141 and drill_tube is aluminium (MEASURED). |
| 6 Race grooves | **OPEN, class repeat** | The V matches: apex (151, z_F 4.50), flanks to 12.00, ball-to-flank distance 6.3498 against R 6.35 (DERIVED). The arc does not: `section_arc.centre` is the ball centre z_F 13.48 (s6 l.483), so the R 6.40 crown sits at 19.88 and the ball top at 19.83. The race \| arc_insert C (rolling) reads distance 0.0500000000004, which is **over** TOL_C 0.05 in float, and the iris bevel rests on nothing (DERIVED). FIX 6 value: centre z = `tip + race.ball_centre_above_tip + race.ball_d / 2 - race.arc_r` (z_F 13.43), crown on the ball top. Drawing waits on the harness item at (c), as filed. |
| 7 Stabilizer against rollers and struts | **OPEN, class repeat** (strut part) | Roller part closed by the Designer's pockets: radial 3.80. In plan the least gap is **3.03**, at the pocket side / bore corner (r 98.37, t 18), not 3.80. roller \| stabilizer_ring G 3 passes there by 0.03 (DERIVED). The strut part is open: strut axis to the carrier box (r 82 to 122, ±20, tip + 98.5 to 108.5) is 22.61 at the carrier's outer top edge, a clearance of **1.41 mm** to the D42.4 tube against G 5 (DERIVED, arith.py; the fix pass says about 1.8). Returned to the Designer by the fix pass. |
| 8 S6-8 model values | **OPEN, class repeat** | The governing entry is labelled "both terms" but carries the member-top lateral term (correction 1). Rule quantity at park: 0.275 (L 1975.40) / 0.280 (L 1987.40) mm. The 30-6060 entry carries my worst-cut values; acceptable as reported. The gate can only read 0.28 once N1 is fixed. Until then the loader computes the steel case on E 69000, I 3.0e5: 1.007 lateral, **1.274** both terms (DERIVED). |
| 9 S6-10 carriages rx, ry; A8 premise | **OPEN, class repeat** (numbers are mine) | The entry and the `couple_per_screw` premise comment landed in form. Its shares are my withdrawn numbers, scaled (correction 4). Replacement, Tr14x3, rigid ears, screw segment nut to anchor (seg = nut z - 15 - 990.5), three columns: capture_end free-top / tied-top 0.7 / 1.3 percent (steel), 0.1 / 0.3 (30-6060); **park 10.4 / 55.7 percent (steel)**, 2.5 / 21.7 (30-6060) (DERIVED). The tied-top column (rotation stiffness L EI / (a (L - a))) is the drawn condition, so at park the carriages can take about half the tilt. The "(weak)" tags and "small share" do not hold at park. The S3-2 force is conservative either way, because the carriage share only unloads the worst screw. The text should read: "screw force taken without the carriage share (conservative for S3-2); carriage share up to 56 percent at park with rigid ears, set in fact by the ear-flexure out-of-plane stiffness (Designer FIX 5, not stated)". The Designer states the flexure stiffness or the carriage moment load is reported at the rigid-ear bound (0.557 x 84.65 = 47.2 N m over three carriages, DERIVED). |
| 10 `core_mass_capture` status | **CLOSED** | ASSUMED, source names 2400 (9.42 kg) and 2648 (10.4 kg) (MEASURED, overlay l.296). |
| 11 Stale coordinates in text | **OPEN, class repeat** | Remaining (MEASURED, grep): "place r_in 137.83" in S1 pinion_a / pinion_b shapes (l.619, 638); "toe r 137.83" in S3 l.878 and S6 l.1293 (now 137.72); S3 sense source "u 95.22 to 140" (l.892); S3 neighbour sources "housing top at park 1110.84 to block bottom 1135: 24.16" (l.795) and "head top 1115.39 ... 1135: 19.61" (l.864); "faces touch at r 181" in 13 neighbour sources (S1 4, S2 6, S3 3; arms now r 226 to 244); S6 iris_pinion_c \| iris_flange source "11.58" (l.1330; 137.72 - 126 = 11.72). Text only, no dry run. |
| 12 Descent pad and arm | **OPEN, class repeat** (arm) | Pad width 40 at theta 168: pad \| nut housing a 18.66 (MEASURED), closed. The arm row is unchanged. descent_arm overlaps bracket_anchor_a by 657.87 mm², anchor_a by 771.12 mm² and screw_a by **55.54 mm²** (38.25 at Tr12x3) at both poses (MEASURED, plan_pairs.py on S2). Returned to the Designer by the fix pass. |

My (b) notes: Note 1 (drill exit through the tie) is closed by the tie plate opening r 200 > bevel heel r 168.32. Note 2 (overtravel against the tie) is closed by overtravel 5 and the tie plate 10.00 at the stop (fix pass, Designer FIX 2 and 3). Note 3 (two-screw rule) is closed: `load_cases.lateral.couple_two_screw` is stated in s3.

## 2 Signatures (rules I raised)

| Rule | Signature |
|---|---|
| One addendum basis per bevel set, Gleason (FIX 2) | **SIGNED** |
| Ear placement member-local on the carriage face (FIX 4 (b)) | **SIGNED** |
| barrel_socket_end and the stall-down face at the socket floor (FIX 5) | **SIGNED** |
| S6-2 three apex estimates (FIX 3) | **NOT SIGNED**: (ii) is circular through `gear.apex_above_tip` and (iii) has no pinion `pitch` block; only (i) can go red |
| S6-8 model values as the rule's own quantity (FIX 8) | **NOT SIGNED**: the governing value is mislabelled (0.227 / 0.232 lateral at the top against 0.275 / 0.280 rule quantity), and the loader reads 30-6060 E and I (N1) |
| S6-10 carriage entry as the A8 premise (FIX 9) | **NOT SIGNED**: the share values are wrong (mine) and the premise wording fails at park; replacement in section 1 |

## 3 New findings (introduced by the fix pass)

**N1. Duplicate overlay keys defeat the steel-tube columns.** proposed_params.yaml `frame_upper` holds `member_E`, `member_I_designer` and `member_I` twice. The first copy (l.315 to 317) was edited to steel 200000 / 470699. The second copy (l.320 to 322, 69000 / 260000 / 300000) is last and wins: `Params` reads member_E 69000 and member_I 300000 (MEASURED). The duplicate triple was already in the pre-pass backup (p2f\backup l.299 to 304), and was harmless while both copies matched. K2 does not see it, because the loader flattens after PyYAML has dropped the first copy. Readers hit: S6-8 at (c) and RPT `s6_guide_deflection`, `s6_frame_sway`. FIX: delete l.320 to 322. Dry run (done, ov_dedup.yaml in scratch): Params reads 200000 / 470699 / 260000, `member_I_6060` 300000, `member_E_6060` 69000, 382 overlay leaves (unchanged), none shadowed, evaluate_spec runs on s1, s2, s3, s6. K2 not run on the copy. A duplicate-key lint at load (a mapping constructor that rejects repeated keys) is a harness item for the Software Engineer at (c), with its Z (overlay as fixed) and B (the second triple restored) under rule (h).

**N2. Six-DOF hanger stiffness cites the retired radius.** s6 `s6_hanger_stiffness` text, `hanger.stiffness_loftsman` source and fix pass gameplan item 13 give "26.32 / 26.3 at r 125". At the drawn r 145 and drop 742 the solve reads **26.28 N/µm** (DERIVED, arith.py; x and y equal). Replace the text with "six-DOF 26.28 on the drawn geometry". No dry run (text).

**N3. Stall_up statement at Tr14x3.** Fix pass gameplan item 8 and the Registry WOB row (item 2) say Quinn's 933 N is inside the T 0.45 band. At Tr14x3 the band is 749.99 to 921.24 N, so 933 N sits 11.76 N above it (DERIVED). Quinn's eta 0.33 lies above the Tr14x3 mu band (0.26525 to 0.32582). Text only.

## Gameplan lines to change

1. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 12 New; apply after it.
Old:
```
tops tied by the plate: 0.227 / 0.232 mm against 0.30
```
New:
```
tops tied by the plate: at the park ring height lateral 0.217 / 0.221 plus torque term 0.058 / 0.059 = 0.275 / 0.280 mm against 0.30 (member-top lateral 0.227 / 0.232; Loftsman 1.5 (b) re-check FIX 8; the steel E and I load only after the duplicate frame_upper keys are removed, re-check N1)
```

2. Detail 1.5, Reported line, hanger fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 13 New; apply after it.
Old:
```
six-DOF 26.3 at r 125
```
New:
```
six-DOF 26.28 on the drawn geometry
```

3. Detail 1.3, Load cases, Stall thrust line. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 8 New; apply after it.
Old:
```
compression (S3-2), 749.99 to 921.24 N total; Quinn's 933 N inside it.
```
New:
```
compression (S3-2), 749.99 to 921.24 N total; Quinn's 933 N (eta 0.33) sits 11.76 N above the Tr14x3 band (inside the Tr12x3 band 846.64 to 1029.54).
```

4. Echo Site Registry, WOB row. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes.md item 2 New; apply after it.
Old:
```
stall-up at the 0.45 N m homing cap 749.99 to 921.24 N total, Quinn's 933 N (eta 0.33, T 0.45) inside it;
```
New:
```
stall-up at the 0.45 N m homing cap 749.99 to 921.24 N total, Quinn's 933 N (eta 0.33, T 0.45) 11.76 N above it;
```
