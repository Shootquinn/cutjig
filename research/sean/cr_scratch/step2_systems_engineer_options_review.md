## Corrections to the brief

Tags: MEASURED (read from the named file or record field), DERIVED (arithmetic on MEASURED values, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p2y\calc.py`), DECLARED (Sean, Quinn, or a file's own tag), ASSUMED (working value).

1. Gameplan line numbers moved. The P1O Progress Log row (l.753) was inserted after the option sheet was written; every sheet line reference at or above l.752 now reads one higher (Q8 is l.1086, N5 l.1099, N7 l.1101) (MEASURED). References in this file are as read today.
2. Design Notes 46 and 47 are not in the gameplan (the last Design Note is 45) (MEASURED).
3. The S6-3 to S6-9 "listed links" in s6_checks_r5.json are a partial print of each chain; the full pair lists are the `chains:` block of `docs/sketches/s6_spec.yaml` (l.2785 on). Findings below on chain content read that block (MEASURED).
4. Temp: `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 2 entries before and after the one Python run (MEASURED). No `check_sketch.py` run.

## Verdict

**FIX, 8 items.** The inventory is complete apart from five items (section 1). Four loops close by designed members under every option (weight S6-4, torque S6-3, stall-up S6-6, lateral S6-7). Three do not: the descent-end landing under the recommended option, the stall-down fault through the cutter-to-barrel joint (no joint on file), and the homing lift at the 0.45 N m cap with a captured core aboard.

## 1 Inventory

The 78-item map checks against every "Step 2" line of the gameplan, the detail 2 rows, the operator-task table, Design Notes 2, 11, 16, 31, 37, 45 and Open Questions N2, N5, N7, Q8, DN23-a. Gameplan lines the sheet does not list (43, 170, 203, 594 to 595, 613 to 615, 629, 775, 842, 901, 903, 915, 928, 936, 940, 942, 947, 949, 952, 962, 968, 978) are history rows or duplicates of mapped items (MEASURED). Missing:

| # | Item | Where it is assigned or arises | Belongs to |
|---|---|---|---|
| M1 | `icd.stop_rating` 1000 N ("equals stop.rated_load") and `stop.rated_load` 1000 N ("equals loads.axial_design"), ASSEMBLY.md l.116 ICD row "stop rating 1000 N" | params l.180, l.424; the source key `loads.axial_design` is retired (Design Note 37 A3) | R2-10, R2-16 |
| M2 | Cutter-to-outer-barrel joint (`drill_head|drill_tube` "declared: no joint on file (A11)") and the barrel-socket face ("barrel end on the socket floor if it bottoms; else bond shear (Quinn asked)") | s6_spec.yaml chains torque, weight, stall_down, lateral; batch 4 B4-2 open | R2-5, section 4 |
| M3 | Batch 2 B2-3 (bind force), B2-4 (buckling SF), B2-5 (rapid), B2-6 (masses, including a drill-to-ring bearing that configuration (A) removed): no disposition in batch 5 or section 4 | step1_quinn_batch2.md; batch 5 header "Batches 2, 3 and 4 are still open" | R2-9, R2-6, R2-8, R2-17 |
| M4 | `icd.column_foot_moment` 100 N m ("column foot on the frame slot lines") and `icd.coaxiality_chain` entries 0.283 (column foot) and 0.15 (carriage guide): both name members R2-4 replaced; basis (a) "0.0498 against 0.047" uses the chain margin 0.047 | params l.414 to 449; detail 4a seed list | R2-4, R2-16 |
| M5 | Critical-path R-row departures: R14 (1000 N axial, retired by A3) and R16 (frame from on-hand 30-6060; columns are bought steel tube, Design Note 37 C4). Critical path section 14: "Any R-row a sketch cannot meet goes to the human" | context/2026-11-24_cutjig_critical_path.md section 14 | R2-4 reason (R16); R2-16 (R14) |

## 2 Architecture

### 2.1 Loops under each option

| Loop | Chain (S6 r5) | Closing members | Options that change it | Status |
|---|---|---|---|---|
| Weight | S6-4, 44 links, pass | drill mesh, stub shafts, bushings, boxes, ring, nuts, screws, anchor bearings, anchors, brackets, members, plate | R2-14 C, D (hanger rows in the chain); R2-11 C (pin at park: a fourth vertical support in parallel with three self-locked nuts, no chain) | closed; R2-11 C needs a park route |
| Torque | S6-3, 27 links, pass | carriages, rails, columns, base, collet, core; 12.17 N per carriage | none | closed |
| Stall-down, obstruction | S6-5, 42 links, pass | kept parts, members, anchors, screws in tension, nuts, ring, boxes, iris pinions, iris mesh, race, flange, back cap, barrel, **drill_head|drill_tube declared, no joint on file** | none | **open at the joint (FIX 3)** |
| Stall-down, descent end | none: `descent_arm`, `descent_stop_post`, `descent_stop` carry `chain: []` (s6_spec.yaml l.2519, 2536, 2551) | A: pad, post, arm, cleat, member a; B: three of them; C: no member; D: force only | every R2-10 option | **open (FIX 1)** |
| Stall-up | S6-6, 10 links, pass | stop sleeve, guide, guide bracket, member, anchor bracket, anchor, bearing, screw (A10) | R2-11 C (pin engaged during homing) | closed; homing capacity open (FIX 2) |
| Lateral | S6-7, 29 links, pass; S6-8 0.263 against 0.30 | stabilizer, rollers, hanger, ring, carriages, rails, columns, box ring, base | R2-14 C, D (hanger rows) | closed |

### 2.2 The single pad

1. Moment 1928.02 x 0.2075 = 400.06 N m about the axis at T 0.6, mu 0.15 (DERIVED, verified). The sheet's nut table (screw a +1578.79, b -669.15, c +318.69 N) reproduces (DERIVED). Its premise is the ring in equilibrium on four vertical supports (three nuts, one pad) with the nut sum fixed at 3 F_stall. Four supports, three equations: the split is indeterminate by one, and the sum is fixed only if every driver delivers exactly F_stall at the instant all three stop.
2. That state is not reached by a driven landing. A driven nut pushes down at most F_stall; screw b's -669.15 N is a pull up, against its own drive. Under drive the ring tilts about the pad and nut a until the 0.05 axial play and the shoulder screws bind, then the screws bend (sheet R2-10, last bullet). The nut table holds only if all three drivers stop at contact.
3. Under the recommendation A + D with "firmware ends every capture by step count above contact", the pad is loaded only in an over-run, which is a driven landing: the one case the sheet says no member is designed for. Without the soft limit, every capture is a driven landing (sheet Correction 5). Neither form of A closes the loop unless something stops the drivers at contact (pad switch or per-driver stall detection). B closes it by geometry: each screw drives its side to its own pad, the stall reacts near its own member, centroid on the axis.
4. The pad force enters member a off its axis. Pad mid-point (r 207.5, theta 176) to member a centre (r 274, theta 150): 126.2 mm; 243.3 N m at 1928.02 N, 204.6 N m at the D cap (DERIVED). The sheet lists "Columns: none directly". Member a, its weld and its 4 x M8 foot plate carry this moment; no record carries it; the only foot-moment value on file is `icd.column_foot_moment` 100 N m for the retired slot-line column (ASSUMED).
5. Option C failure path. With no pad, an over-run past capture_end meets the collet nut collar after g_stop 25 (`stop.g_stop`; ASSEMBLY.md feature row "nut collar top | cutter lowest point ... the metal stop bears, not the nut"); the core top is 192.34 below the bore ceiling at capture_end (800 - 607.66, DERIVED). The first contact is the collet nut, against the DECLARED half of `upper.metal_stop`, "the nut is never a stop". The sheet names the failure path "the cutter on the core (S6-5 path)".

### 2.3 Cross-row premises

1. **Hold against homing.** Homing lifts the ring at the 0.45 N m cap (1A). Need per screw (DERIVED from S3 r12 `lift_torque`, torque proportional to load): empty ring 0.342 / 0.420 N m (76 / 93 percent of the cap, mu 0.15 / 0.20); with a captured core 0.392 / 0.481 N m (87 / 107 percent). Pull-out at homing speed sits below holding. R2-1 re-homes "every return to park", and the return after capture carries the core (operator row "Remove the 500 mm captured core from the raised drill", park). The 1A premise was S3-2 stall_up 2.98 at T 0.6 on Tr12x3; on Tr14x3 at T 0.6 stall_up is 3175.6 / 409.44 = 7.76 against SF 3 (DERIVED). The cap's reason moved with 2E; its cost did not.
2. **Pin against homing.** R2-11 C: a homing move with the pin engaged drives the ring into the pin at the stall-up band 749.99 to 921.24 N (S3 r12, MEASURED). The pin-in switch must inhibit up and down motion. The sheet states the interlock for descent only.
3. **Descent stop against S6-5 and N5.** The obstruction load on the kept parts (1699.68 to 1928.02 N, S3 r12 `kept_axial`) is the same under every R2-10 option; the pad protects the kept parts only within 25 of capture_end. A, B and D add no N5 load; C adds a second route onto the collet nut (2.2 item 5).
4. **Descent cap against R2-8.** D caps the descent at 0.45 N m. Descent with W and the core needs 0.130 / 0.215 N m (sheet R2-8, DERIVED there). The curve read for R2-8 must include descent pull-out at the capped current; on the Designer's ASSUMED 40 to 60 percent at 500 rpm, 0.45 gives 0.18 to 0.27 N m, which brackets 0.215.
5. **Hanger, W and the shared numbers.** W is an input of R2-5, R2-7, R2-8, R2-10, R2-13 and batch 5 B5-2, B5-4, B5-8. The sheet's recommendations move W: D9 B +2.62 kg, D12 A +0.27 kg, D6 C pin, D10 A camera and guards. At +2.89 kg alone (DERIVED): W 74.22 kg; 3 F_stall + W 1956.37 N; race 1611.50 N (ring-side 39.06 kg), ratio 0.682 (P1) / 0.938 (P2); pad moment 405.95 N m; static homing need 0.437 N m (97 percent of the cap), with core 0.498 (111 percent). Every value batch 5 sends is at W 71.32 kg.
6. **Guards against the operator rows.** No guard form exists, so no conflict can be checked. The forms the Designer proposes at 2.R must meet four premises from the operator table: removable for "Install or remove the drill" (boxes slide in radially, carriers set straight down past the struts at 3.11 plan clearance); clear of the roller-setting sightline "rollers through the hanger struts"; outside the strut sweep (struts to lift motors 14.30, S6 r5 `s6_clearances`); mass in W_kg if ring-mounted. A hoist eye on the box ring adds a vertical case (35.16 kg drill plus hoist) to a member sized for the 100 N lateral restraint.

### 2.4 Design Note 2 statuses (R2-16) against ASSEMBLY.md and the icd keys

| Proposed row | Finding |
|---|---|
| `upper.metal_stop` REWRITE to 1928.02 N | `stop.rated_load` and `icd.stop_rating` stay at 1000 N from the retired `loads.axial_design`; ASSEMBLY.md l.116 "stop rating 1000 N" unlisted (M1). Under C, `stop.g_stop` and `icd.stop_height` lose the member that enforces them (A2b) |
| `upper.park_lock` RETIRE under A, B, D | `park_lock` carries "visible locked flag". Under A and B no replacing function for visibility exists; the row must record visibility as dropped by Sean's ruling, or name D's lamp |
| ASSEMBLY.md l.109 rewrite | (a) The obstruction path stops at "ring": it omits the configuration (A) drive side S6-5 asserts (ring, support boxes, iris pinions, iris mesh, race, drill flange, back cap, barrel, drill head). (b) "base plate, base frame, columns" contradicts S6-5: members a and b stand on the base plate (`frame_upper_a|base_plate` face_record), member c on the base frame. (c) The descent-end path ends at "base frame"; the loop closes back to the ring through member a, bracket_anchor_a, anchor a, screw a, nut a (and b, c) |
| ASSEMBLY.md l.111 Manual raise RETIRE, "replaced by the powered lift" | U15 carried a jam-force limit (`upper.raise_fuse` 300 N, "jam force on the core at most 150 N"). The powered lift does not replace it: a bound cutter on retract meets the drive's full stall-up force. The replacing limit (a retract current limit, or F_bind 300 N, R2-9) is unnamed |
| ASSEMBLY.md l.112 Column feet REWRITE | Its icd key `icd.column_foot_moment` 100 N m is unlisted (M4); the pad puts 243.3 N m into member a (2.2 item 4) |
| `icd.torque_reaction` REWRITE | Consistent with S6-3 (chain c route) |
| `icd.tipover_statement` REWRITE | Consistent with s1_mass_report_r14 (364 to 582 N at COM, 221 to 243 N at the frame top, MEASURED) |
| `strap.*` KEEP pending R2-15 | Consistent |

## 3 Consolidated rows

R2-1 to R2-4 and R2-6 state their picks and evidence and offer nothing. Four options re-decide a ruled pick without labelling it a reopen:

| Option | Pick it changes | Source |
|---|---|---|
| R2-11 B (brake) | hold device = self-locking lead, M2 pick | Design Note 31 "Adopt all four" |
| R2-7 (b) (brake NEMA 17) | same | same; duplicate of R2-11 B |
| R2-8 D4 B (25 mm/s rapid with W on board) | "Slow rapid, curve later" | Design Note 37 addendum after P2f |
| R2-10 D and R2-5 (b) (descent current cap) | "lift drivers at full current for travel and the rapid" | Design Note 37 addendum 1A |

R2-10 B is labelled ("reopens Design Note 27"). STOP S2-A is a Step 2 stop, so Sean can reopen any of these; the record needs each labelled.

## 4 Quinn dependency

Consistent with batch 5: R2-5 / B5-4, R2-6 / B5-5, R2-7 / B5-1, R2-11 / B5-3, R2-12 / N10, R2-13 / B5-8, R2-14 / B5-6, R2-16 / N8, N9. Inconsistent or missing:

1. Section 4 lists R2-4 and R2-8 under "No Quinn dependency"; B5-7 feeds R2-4 and B5-1 feeds R2-8 (batch "Feeds" column, MEASURED).
2. R2-9 "No option open" while B2-3 (bind force) is open with Quinn; R2-6 depends on B2-4 (SF), R2-8 on B2-5 (rapid); B2-6 asks the mass of a drill-to-ring bearing configuration (A) removed (M3).
3. R2-5 omits B4-2 (cutter-to-barrel joint), the one undesigned link in the stall-down loop (M2).
4. B5-2 presents the screw a / b forces as determinate. Its premise (all drivers stopped at contact; under continued drive the ring tilts with no designed member) is not in the question.
5. B5-2 ASSUMED value is (a) at 1928.02 N; the sheet recommends A + D (1620.94 N). Under STOP S2-0 item 3 A the ASSUMED value follows Sean's pick at S2-A.
6. B5-1 tells Quinn the lift NEMA 17 are "about 0.6 N m"; the class on hand is unconfirmed (sheet Correction 9, B2-2 reads 0.45 N m).

## 5 Detail 2 checklist on this record format

| Item | Checkable row by row? |
|---|---|
| 1. Consolidating rows cite the accepted revision and the Design Note | Yes, given the record's "sketch revision" and "check ID or source" columns (detail 2 output) |
| 2. Every other row cites its source or batch 1 answer | No as written: Quinn rows proceed on ASSUMED values (STOP S2-0 item 3 A) with batch 5 unsent; the source is a batch item ID plus the ASSUMED value. Needs that wording |
| 3. Every reason names a check ID or a DECLARED source | No as written: R2-5 ratings, R2-10 rating and moment, R2-12 restoring moments are DERIVED with no check; the pad landing loop has no chain. Needs "or a DERIVED value with its premise and the Loftsman hand-check reference" |
| 4. Every row has a choice, or an owner and a due step | Yes for single-item rows. R2-15 (6 items), R2-16 (9), R2-17 (8) pass with one item owned; split them one item per line (R2-15a ...) so items 1 to 4 and X2-6 apply per item |

## FIX

1. **R2-10, descent end: state the closure condition of each option.** Basis 2.2 items 1 to 5. (a) A and A + D close only if the drivers stop at contact; the sheet offers the means (pad contact switch or per-driver stall detection, which makes the stopped premise true) or states that the over-run is unclosed. (b) Mark the nut table as the stopped-driver case. (c) Add member a, its weld and foot plate to the moment path (243.3 N m, DERIVED) and to the 2.R landing-loop chain (ring, pad, post, arm, cleat, member a, bracket_anchor_a, anchor a, screw a, nut a, ring; parallels through b, c). (d) Correct C's failure path to the collet nut collar after 25 mm, against "the nut is never a stop", and carry it into B5-2 (c). Dry run: hand arithmetic only, `calc.py` reproduces 400.06 N m and the nut table.
2. **R2-1, homing capacity at the 0.45 N m cap.** Basis 2.3 items 1, 2, 5. Add to R2-1 the lift need at the cap (empty 76 / 93 percent, with core 87 / 107 percent, DERIVED) and the conflict with "every return to park re-homes". Options for Sean at S2-A: (i) home only with no core aboard (sequence rule, firmware); (ii) reopen 1A, since on Tr14x3 stall_up at T 0.6 is 7.76 against SF 3 (DERIVED). Under R2-11 C the pin-in switch inhibits both directions. The pick is Sean's; the row reports the conflict.
3. **R2-5, the stall-down and weight loops pass through an undesigned joint.** Basis M2, 2.1. `drill_head|drill_tube` is "declared: no joint on file (A11)" in the torque, weight, stall_down and lateral chains; the barrel-socket face is "bottoms; else bond shear". R2-5 names both links, the 1583.10 / 1928.02 N they carry, and B4-2 as the dependency; section 4 lists it.
4. **One W for all rows.** Basis 2.3 item 5. Either fix the W-moving rows (R2-14, R2-11, R2-15, R2-17) first at S2-A and regenerate R2-5, R2-7, R2-8, R2-10, R2-13 and B5-2, B5-4, B5-8 at that W before batch 5 goes, or send batch 5 with each value stated as a function of W (9.81 N per kg on 3 F_stall + W, race and kept load; 2.04 N m per kg on the pad moment, DERIVED).
5. **R2-16 statuses.** Basis 2.4, M1, M4. Add rows for `stop.rated_load`, `icd.stop_rating` and ASSEMBLY.md l.116 "stop rating 1000 N"; `icd.column_foot_moment`; `icd.coaxiality_chain` (replacing function R2-4). Rewrite the l.109 text to the S6-5 route (drive side included, members a, b on the plate, c on the base frame, descent-end loop closed to the ring). Name the replacing function for the `park_lock` flag and the U15 jam-force limit, or record each as dropped.
6. **Label the four unflagged reopens** (section 3) as "reopens Design Note 31 M2 / 37 addendum after P2f / 37 1A"; drop R2-7 (b) as a duplicate of R2-11 B.
7. **Section 4 and batch 5.** Basis section 4 items 1 to 6. Add R2-4 / B5-7, R2-8 / B5-1, R2-9 / B2-3, R2-6 / B2-4, R2-8 / B2-5, R2-5 / B4-2; dispose B2-6 (withdraw the bearing mass); put the stopped-driver premise into B5-2; set B5-2's ASSUMED value to Sean's S2-A pick; tell Quinn in B5-1 that the on-hand class is unconfirmed.
8. **Checklist wording and row split.** Basis section 5. Gameplan item 3 below rewrites checklist items 2 and 3; the record (P3) splits R2-15, R2-16, R2-17 one item per line.

## NOTE

1. R2-1 firmware direction: the iris set's open and close sense depends on the spider, which belongs to the other developer (Quinn note 7). The sheet gives the pinion sense only; the open or close mapping waits on Quinn.
2. R2-4 reason should name R16 as departed by Design Note 37 C4 (M5); R14 retired by A3 goes with R2-16.
3. Design Note 16 and Design Note 1 still name the drill-to-ring bearing in the N5 chain; under configuration (A) the chain runs ring, boxes, iris pinions, iris mesh, race (S6-5). The R2-16 ASSEMBLY.md text is the place it lands.
4. The descent-end rating under B (three pads) needs a pad azimuth set; the Designer's 1.2 proposal predates the rails and box ring.

## Gameplan lines to change

1. Detail 2, descent-end row (l.453). Supersedes step2_engineer_options.md item 4.
Old:
```
and the off-axis moment of the one pad at theta 176, Design Notes 27, 37)
```
New:
```
and the off-axis moment of the one pad at theta 176 (400.06 N m at the pad mid-radius 207.5, DERIVED; the pad force enters member a 126.2 mm off its axis, 243.3 N m, DERIVED), with the landing loop ring, pad, post, arm, cleat, member a, bracket_anchor_a, anchor a, screw a, nut a, ring, which no check asserts (descent_arm, descent_stop_post, descent_stop carry chain [] in s6_spec.yaml; S6-5 is the cutter-obstruction loop); the option states whether it closes under a driven landing or only with the drivers stopped at contact, Design Notes 27, 37)
```

2. Detail 2, drill weight and stall-fault row (l.448).
Old:
```
iris pinions, iris mesh and race carry the stall-down fault; ratings against the S6 reported loads (S6-4, S6-5).
```
New:
```
iris pinions, iris mesh and race carry the stall-down fault; ratings against the S6 reported loads (S6-4, S6-5); both loops pass the cutter-to-outer-barrel joint, declared with no joint on file (A11, batch 4 B4-2), and the barrel-socket face (bottoms or bond shear), named in the row with the load each carries.
```

3. Detail 2, checklist (l.464).
Old:
```
every other row cites its source or batch 1 answer; every reason names a check ID or a DECLARED source;
```
New:
```
every other row cites its source, a batch answer, or the batch item ID with the ASSUMED value used (STOP S2-0 item 3 A); every reason names a check ID, a DECLARED source, or a DERIVED value with its premise and the Loftsman hand-check reference; a row holding several items (guards, statuses, carried items) is checked one item per line;
```

4. Detail 2, sync row (l.444).
Old:
```
with the homing current cap 0.45 N m on the approach to the top stop (Design Note 37 1A)
```
New:
```
with the homing current cap 0.45 N m on the approach to the top stop (Design Note 37 1A) and the lift need at that cap (empty ring 0.342 / 0.420 N m, with a captured core 0.392 / 0.481 N m per screw, mu 0.15 / 0.20, DERIVED from S3 r12 lift_torque) against the re-home at each return to park
```

5. Open Questions, row N5, status cell.
Old:
```
3 F_stall + W, 1699.68 to 1928.01 N (Tr14x3, T 0.6, W 71.32 kg; S3 r12 kept_axial)
```
New:
```
3 F_stall + W, 1699.68 to 1928.02 N (Tr14x3, T 0.6, W 71.32 kg; S3 r12 kept_axial)
```

6. Echo Site Registry, row "Stall-down force at holding torque".
Old:
```
**1699.68 to 1928.01 N** at Tr14x3, T 0.6 N m (mu 0.20 to 0.15, W 71.32 kg)
```
New:
```
**1699.68 to 1928.02 N** at Tr14x3, T 0.6 N m (mu 0.20 to 0.15, W 71.32 kg; S3 r12 wob_max)
```
