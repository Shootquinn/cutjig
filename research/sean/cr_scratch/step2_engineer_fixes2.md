## Corrections to the brief

Tags: MEASURED (file, record field or run), DERIVED (arithmetic, premise stated; `D:\Unleashed Robotics\_scratch\cutjig\open2\pf2\calc.py`, log calc.log), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value).

1. P4Y Correction 2 reads the Design Note 46 addendum as absent from the gameplan. It stands at gameplan l.1032 (MEASURED). PF2 carries the gameplan text, which matches the brief's.
2. s3_spec.yaml l.174 `torque_note` already reads "stall_up at holding reads 7.76" (MEASURED), which agrees with addendum (a) and P4L section 4 (7.756).
3. No new or changed B. step2_check.py is signed (SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 before and after, MEASURED), and every PF2 change is record text. The two gated cells PF2 changed are covered by existing Bs: R2-1 choice by X2-2-B1 (liftsync.method substring) and R2-6 reason by X2-1 (the choice still names Tr14x3). The new chains (S6 park pin, three landing loops) go red-first at 2.R.
4. step2_lift_decision.md has CRLF line endings, and PF2 writes it back with CRLF. A pipe inside a backtick (`collet|receiver`) split the R2-18a cells and was rewritten as "`collet` to `receiver` pair". Every R2 row has 10 cells (MEASURED).

## 1 FIX table

| Raiser | FIX | Dry run | Change | Control | Status |
|---|---|---|---|---|---|
| P4Y | FIX 1 rows the accepted specs assign to Step 2 | none (no value set) | Rows R2-18a to d added. a: collet foot key, torque link `collet` to `receiver` pair (s6_spec.yaml l.2726). Owner The Designer (key form, rating against 10 N m), The Engineer (S6 torque link), 2.R, S4 and S6. b: nut press pads (s4_spec.yaml l.151), The Designer, 2.R, S4. c: rear nut shoulder screw (s3_spec.yaml l.278), The Designer, 2.R, S3. d: push rod, pucks and taller collet (s4_spec.yaml l.153, 154), retired by Design Note 34, The Engineer re-owns the omit entries at 2.R. Section 3.1 Opens row added (S3, S4, S6, all already open) | none (record text) | closed |
| P4Y | FIX 2 R2-9 retract with bind, drive capacity | calc.py: per screw (W g + 300) / 3 against F_stall at T 0.6. Accepted W 333.23 N, 81.4 / 100.0 percent (mu 0.15 / 0.20). W 74.22 kg 342.69 N, 83.7 / 102.8. With the 10.4 kg core 367.24 / 376.69 N, 89.7 / 110.2 and 92.0 / 113.0. Torque to free 300 N at 74.22 kg: 0.502 / 0.617 N m (0.552 / 0.678 with the core). Bind freed at mu 0.20: 271.92 N (169.90 with the core). 300 N freed up to mu 0.193 (0.169) (DERIVED; percentages equal P4Y 3.1) | R2-9 reason carries the drive need (DV-14). The case as filed carries no core. Owner Sean, due STOP S2-B. R2-16i carries "no working band at mu 0.20" | none | to Sean (section 3 item 1) |
| P4Y | FIX 3 R2-11 park pin, load case and chain | calc.py at W 74.22 kg: hold 728.06 N. Failed interlock at T 0.6: up 3 F_stall - W 500.26 / 271.92 N, down 3 F_stall + W 1956.38 / 1728.04 N (DERIVED, DV-15) | R2-11 choice names the latch on a frame member (member named by the Designer at 2.R), the pin load cases, the 2.R S6 chain (ring, pin, latch, member k, bracket_anchor_k, anchor k, screw k, nut k, ring, red-first) and the operator sequence: return to park, re-home with the pin out, pin in, load or unload, pin out before any lift move. R2-1 choice carries the same sequence. Owner adds the rating against DV-15 and The Engineer for the chain | S6 park-pin chain, red-first at 2.R | closed (latch member: Designer, 2.R) |
| P4Y | FIX 4 (a) member a, b foot joint | calc.py: pad 652.12 N, 82.31 N m per member. 4 x M8 bolt tension 686 / 514 / 412 N at bolt rows 60 / 80 / 100 mm apart (spacing ASSUMED), 3.1 / 2.3 / 1.9 percent of the M8 8.8 proof load of 22.0 kN (ASSUMED catalogue class) (DERIVED, DV-16) | R2-10 reason names the interface and that the 2.R landing chains record the foot with its kind and a moment branch. R2-16o text follows the joint picked. No joint picked | none | to Sean (section 3 item 2) |
| P4Y | FIX 4 (b) pad-face height tolerance | calc.py: ring tilt dh / (1.5 x 207.5) = 0.321 mrad per 0.1 mm, 0.020 mm over the 61.4 mm carriage length (pads 120 deg apart ASSUMED; DERIVED, DV-16) | R2-10 reason names it, owner The Designer, 2.R. No value set | none | to Sean (section 3 item 3) |
| P4Y | FIX 5 (R2-16h) chain entry values; ICD rows | none for the listing | R2-16h lists entries in order with their values, the ASSEMBLY.md ICD row "coaxiality 1.0 (chain 0.953)", test_P10_coaxiality_chain_sums_inside_budget, and `base.spigot_hole_dia` (reads entry [1], not moved). The values of entries [2] and [3] go to Sean | none | listing closed; values to Sean (section 3 item 4) |
| P4Y | FIX 5 (R2-16n) ICD row "U15 manual raise" | none | R2-16n: the ICD row entry "U15 manual raise" (l.116) is retired with the bullet, and the jam-force limit follows R2-16i (retract current limit) | none | closed |
| P4Y | FIX 6 hand-check references | none | DV-2: P2L section 7 l.142. DV-3: section 1 l.36. DV-12: section 1 l.29 (step2_loftsman_hand_values.md) | none | closed |
| P4Y | FIX 7 Quinn column R2-16c, g, j, k | none | Set to "yes (N9: ... in ICD_FROZEN)". Section 4 row R2-16 reads "Quinn column per row" | none | closed |
| P4Y | NOTE 1 controller I/O | none | R2-1 reason: inputs and modes listed as one interface at 2.R; owner The Engineer, 2.R | none | closed |
| P4Y | NOTE 2 R2-16k values | none | R2-16k: r14 values quoted. At 4c the text takes the 2.R S1 mass report (370 to 594, 225 to 247 N at 74.22 kg before the pin, guards and camera) | none | closed |
| P4Y | NOTE 3 S5 stock map | none | no record change (X2-3 S5 branch at 1.6) | none | carried |
| P4L | NOTE 1 capture lift 0.405 | P4L 0.40547 | DV-7 and 3.1 lift_torque print 0.405 | none | closed |
| P4L | NOTE 2 jackscrew.length 900 against the 911.00 bar | S3 RPT L_min "drawn bar 911.00 (screw_end_c bottom to guide_c top)"; overlay l.217 900 DECLARED, "reported, never asserted" (MEASURED) | R2-6a: 900 is the DN23 estimate. The vendor question names the 911.00 drawn bar. The source text is rewritten under R2-17j | none | closed |
| P4L | NOTE 3 s2_spec tip_force_footprint literal r8 | none | R2-17g carries the s2_spec.yaml l.94 literal, fixed at the S2 revision of 2.R; S2 r14 cited | none | closed |
| Addendum (a) | R2-1 choice, options, reason | 3175.6 / 409.44 = 7.756 (DERIVED) | Homing at full current, D13 (ii). D13 (i) withdrawn. Design Note 37 addendum 1A reopened for homing. Stall up 409.44 N per screw, margin 7.76 | X2-2 pass | closed |
| Addendum (a) | R2-11 reason | S3 RPT f_stall 999.98 to 1228.32 N (MEASURED) | Full stall force in place of the 749.99 to 921.24 N cap band | none | closed |
| Addendum (a) | R2-6 reason, DV-9, X2-1 premise | DV-9 13.09, 11.48, 9.27, 6.13, 7.76 | R2-6 states that X2-1 reads the S3 r12 stall_up margin at the cap (10.34) until the 2.R S3 revision prints 7.76, both above SF 3. DV-9 restated | X2-1 pass | closed |
| Addendum (a) | Section 3.1 D13 row, expected changes | uplift 1228.32 - 728.06 = 500.26 N; CF-PC 643.20 N W, 585.12 N (DERIVED) | D13 (ii) row: `liftmotor.stall_torque_up` (S3, S6), S3-2 cap_key rule and its B inverting (s3_spec.yaml l.175), stall-up band, receiver uplift, S6-6; opens S3, S6 (re-run). Expected-change rows added: stall-up band, screw_share stall_up, receiver uplift, S6-6 top-stop load | none | closed |
| Addendum (a) | DV-8, record Items to Sean 1 | none | DV-8 retired. Item 1 marked ruled | none | closed |
| Addendum (a) | Batch 5 B5-1, B5-5 | B5-5 stall up 7.76 | B5-1: homing at full current, retract limit. B5-5: stall up 7.76 at T 0.6 (10.34 on S3 r12 at the cap). B5-3 adds the pin loads (DV-15). Header states the addendum | none | closed |
| Addendum (a) | Record gameplan item 10 (Sync echo) | none | Superseded by item 3 below | none | closed |
| Addendum (b) | R2-5, R2-8, R2-13; DV-4, DV-5, DV-13; section 4; B5-8 | P4L section 2 agrees (0.9384, 0.43684, 1956.37) | Ruled values written as ruled: race 0.938, rapid threshold 0.437 N m, N5 1956.38 N. "Stale at 2.R" wording removed. Record gameplan items 2 and 5 superseded by items 1 and 2 below | X2-6 pass (section 2 unchanged) | closed |
| Addendum (c) | R2-16i | DV-14 | Choice: firmware retract current limit, checked against F_bind 300 N; `upper.raise_fuse` REWRITE at 4c; no band at mu 0.20 (to Sean). Record section 4 table follows | none | closed; band to Sean |
| Addendum (d) | Correction 1, DV-1 | none | no change; record Items to Sean 4 marked agreed | none | closed |

## 2 Runs

| Run | Result | Seconds |
|---|---|---|
| step2_check.py --record step2_lift_decision.md (live docs/sketches) | X2-1 pass, X2-2 pass, X2-3 deferred ("S5 branch deferred to 1.6 close"), X2-4 pass, X2-5 pass (S1 r14, S2 r14, S3 r12, S4 r6, S6 r5), X2-6 pass (61 lines, 125 numbers); exit 0. Re-run after the R2-18a cell repair: same | 17.4, 17.7 (MEASURED) |
| step2_check.py --record step2_fixtures/empty_record.md | red 6/6, each by "row absent" | 0.3 (MEASURED) |
| step2_check.py --controls | Z 8/8 clean, B 25/25 fired, 0 mismatches, exit 0 | 112.7 (MEASURED) |
| check_sketch.py --stale | 5 records, 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 95 shared rows; exit 0 | 15 (MEASURED) |
| calc.py | DV-14 to DV-16, section 1 dry runs | <1 |

Test selection: step2_check.py only. No check_sketch.py --controls of any tier (outside 2.R). No harness, spec, overlay or script file touched, and nothing written under docs/sketches/ or research/quinn/. TMP `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 1 entry before and 1 after (`mpl`, MEASURED). No `__pycache__` written (MEASURED). Logs are in `D:\Unleashed Robotics\_scratch\cutjig\open2\pf2\` (run_live.json/.log, run_live2.json/.log, run_controls.json/.log, stale.log, calc.log).

Files changed: research/sean/cr_scratch/step2_lift_decision.md (R2-1, R2-5, R2-6, R2-6a, R2-8, R2-9, R2-10, R2-11, R2-13, R2-16c, g, h, i, j, k, n, o, R2-17g; R2-18a to d new; section 2 labels of two cap lines; 3.1 rows; DV-2, 3, 4, 5, 7, 8, 9, 12, 13 restated, DV-14 to 16 new; section 4), step2_engineer_record.md (Corrections 3, 4; section 3 margins; section 4 R2-16i, k, o; section 5 items 1 to 4 ruled, item 6 new; gameplan items 2, 5, 10 marked superseded), step1_quinn_batch5.md (header, B5-1, B5-3, B5-5, B5-8).

## 3 Items returned or sent to Sean

Returned to a raiser: none.

1. **Retract with bind at mu 0.20 (P4Y FIX 2; R2-9, R2-16i).** At W 74.22 kg, full current (T 0.6) frees 271.92 N of bind at mu 0.20 (169.90 N with the 10.4 kg core aboard) against F_bind 300 N. Freeing 300 N needs 0.617 N m per screw (0.678 with the core). The addendum (c) retract current limit therefore has no working band at mu 0.20. At mu 0.15 the band is 0.502 to 0.6 N m (0.552 to 0.6 with the core) (DERIVED, DV-14).
   - A: keep F_bind 300 N and the 0.6 N m class, and record the powered retract as freeing 300 N up to mu 0.193 (0.169 with the core). The retract limit is set and checked at mu 0.15 inside 0.502 to 0.6 N m, and at mu 0.20 the stated limit is a bind of 271.92 N (169.90). Design Note 45 item 6 unchanged.
   - B: F_bind lowered to what full current frees at mu 0.20, 271.92 N without the core (169.90 with it). This reopens Design Note 45 item 6 ("Keep 300 N"), and the limit then equals full current at mu 0.20, which is still no band.
   - C: the R2-7a lift motor model (due 2.R) is read against 0.617 N m (0.678 with the core) plus the limit band. A class above 0.6 N m reopens Design Note 37 C2 only if the on-hand motors fall short.
   - Separate statement needed under any option: whether a retract ever carries the core (the S3 case as filed carries none).
   - Rec.: A, with C's read folded into the R2-7a model check at 2.R.
2. **Member a and b foot joint under the pads (P4Y FIX 4 (a); R2-10, R2-16o).** Each of members a and b takes about 82.31 N m from its pad at W 74.22 kg (DV-10). S6 records a and b to the base plate as `face_record` with no moment branch, while the overlay reads "moment-fixed welded foot plate with 4 x M8 into the base frame" (MEASURED).
   - A: foot plate through-bolted, 4 x M8 through the 12 mm base plate into the end members, with S6 recording a and b as `fastened` with a moment branch as member c has. Bolt tension is 514 N per bolt at 80 mm rows (686 at 60, 412 at 100; spacing ASSUMED), 2.3 percent of the M8 8.8 proof load. The end-member nut pull-out is not on file; the Designer rates it at 2.R.
   - B: foot plate bolted to the base plate only, so the moment passes through the plate and its undeclared plate-to-frame fastener (S6 base_plate to base_frame note). That adds a second undesigned joint.
   - C: pads on posts standing on the base plate, with no member moment. This departs from D5 B ("one on each of members a, b, c") and reopens it.
   - Rec.: A.
3. **Pad-face height tolerance (P4Y FIX 4 (b); R2-10).** Under three pads each screw drives to its own pad, and the ring takes the pad-face height difference as tilt: 0.321 mrad per 0.1 mm, 0.020 mm across the 61.4 mm carriage (DERIVED, DV-16). The home-switch repeatability and the HGH15CA moment rating are not on file.
   - A: pad faces shimmed coplanar at assembly to a tolerance the Designer states at 2.R against the HGH15CA moment rating (catalogue value put on file).
   - B: adjustable pads (jack screw and lock nut) set to the home-switch plane at commissioning, with the tolerance set by switch repeatability.
   - C: no tolerance stated, leaving the carriages to take the built tilt as an undesigned imposed moment.
   - Rec.: A.
4. **Coaxiality chain entries [2] and [3] (P4Y FIX 5; R2-16h).** The entries are 0.283 column foot (radial) and 0.15 carriage guide, sum 0.953. The replacing members are the steel-tube column foot plate and the HGR15 rail with the HGH15CA carriage.
   - A: keep 0.283 and 0.15 as the allocations for the replacing members. The sum 0.953, `base.spigot_hole_dia` 160.4 and the P10 value pin stay; A3b measures the built fits.
   - B: new values from the replacing members (the S6 model gives deflections under load, for example the S6-8 lateral term 0.2632 at park, which are not fit tolerances). The sum, the ICD row and the P10 pin are rewritten at 4c.
   - Rec.: A.

## 4 Gameplan lines to change

1. Open Questions, row Q8, status and owner cells (l.1107). Supersedes research/sean/cr_scratch/step2_engineer_record.md item 2.
Old:
```
so lift speed, feed and pull-out go to Step 2 row R2-8 | Sean, Step 2 |
```
New:
```
so lift speed, feed and pull-out go to Step 2 row R2-8. Ruled 2026-12-03 (Design Note 46 D4 A with the addendum (b); Step 2 R2-8): loaded lift 7.5 mm/s; the 25 mm/s rapid runs only with the ring unloaded until the 500 rpm pull-out is shown at 0.437 N m or more at W 74.22 kg (0.420 N m at the accepted W); feed during capture is the loaded descent; homing runs at full current (addendum (a)); the motor curve comes with the R2-7a model | Sean, 2.R |
```

2. Open Questions, row N5, status cell (start) (l.1120). Supersedes research/sean/cr_scratch/step2_engineer_record.md item 5.
Old:
```
| Open. The cut case is retired (Quinn 12.1 R2a); the kept parts
```
New:
```
| Accepted provisionally by Sean 2026-12-03 at 1956.38 N at W 74.22 kg with no rating check (Design Note 46 D8, held at the new W by the addendum (b); 1928.02 N at the accepted W; Step 2 R2-13); batch 5 B5-8 asks Quinn to confirm. The cut case is retired (Quinn 12.1 R2a); the kept parts
```

3. Echo Site Registry, row "Sync", status cell (l.1067). Supersedes research/sean/cr_scratch/step2_engineer_record.md item 10.
Old:
```
step-loss handling to the Step 2 sync row
```
New:
```
step-loss handling ruled in Step 2 row R2-1 (each screw re-homes on its switch at every return to park with the park pin out; homing at full current, Design Note 46 addendum (a), D13 (ii); retract under a firmware retract current limit, addendum (c))
```

4. Detail 1.3, load-case line "Stall thrust" (l.320), end of the stall-up sentence.
Old:
```
Quinn's 933 N (eta 0.33) lies 11.76 N above it, inside the Tr12x3 band 846.64 to 1029.54 only (Systems Engineer 1.5 (b) re-check N1, N4).
```
New:
```
Quinn's 933 N (eta 0.33) lies 11.76 N above it, inside the Tr12x3 band 846.64 to 1029.54 only (Systems Engineer 1.5 (b) re-check N1, N4). From 2.R homing runs at full current (Design Note 46 addendum (a), D13 (ii)): stall up 999.98 to 1228.32 N total, 409.44 N per screw, S3-2 margin 7.76, receiver uplift 500.26 N at W 74.22 kg (DERIVED; Step 2 R2-1, DV-9); `liftmotor.stall_torque_up` and the S3-2 cap_key rule are re-set at the 2.R S3 revision.
```
