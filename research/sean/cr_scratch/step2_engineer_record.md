## Corrections to the brief

Tags: MEASURED (record field, file or run), DERIVED (arithmetic, premise stated; `D:\Unleashed Robotics\_scratch\cutjig\open2\p3\calc.py`, log calc.log), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value).

1. **D5 B moves no W.** Design Note 46 lists D5 B among the picks that move W. The pads, posts, arms and cleats are frame-mounted (on members a, b, c); the S1 mass report lists no pad item and W_kg holds only ring-side and drill items (MEASURED, s1_mass_report_r14 `items`). D5 B changes drawn members and the jig mass outside W; W from D5 B is 0 (option sheet step (i) row R2-10 B agrees).
2. **One W is stated with three masses missing.** D6 C (park pin), D10 A (ring-mounted guards, camera) add masses not on file; the Designer forms them at 2.R. The record states W 74.22 kg (DERIVED: 71.3252 + 2.621 hanger + 0.270 nuts) and carries the rest at the per-kg slopes (record DV-1). Batch 5 is regenerated at 74.22 kg.
3. **Three ruled values were stated at the accepted W and move at 74.22 kg** (DERIVED): D4 rapid threshold 0.420 N m becomes 0.437 N m; D8 N5 provisional 1928.02 N becomes 1956.38 N; D1 race 0.922 becomes 0.938 (6.2 percent left). The record cites the ruled values against the accepted records and shows the new-W values in section 3.2. No check is red; items to Sean, section 5. Sean held all three at the new W (Design Note 46 addendum (b)); PF2 writes 0.938, 0.437 N m and 1956.38 N into R2-5, R2-8, R2-13 as ruled.
4. **R2-16i is not decided by D11 A.** D11 A adopts the R2-16 dispositions conditional on D5, D6, D7, D10; none of those picks the U15 jam-force replacement (retract current limit or F_bind with the jam limit dropped). The row carries owner Sean, due Step 4a. Ruled by the Design Note 46 addendum (c): retract current limit. Band ruled by the Design Note 46 addendum 2 (e): set and checked at mu 0.15 inside 0.502 to 0.6 N m, 300 N freed up to mu 0.193; no core on retract (addendum 2 (f)).
5. **Record numbers at the new W are outside X2-6.** X2-6 resolves only fields of files in docs/sketches/. New-W and declared values sit in record section 3.2 (DV-1 to DV-13) with source and premise; section 2 holds 61 lines, 125 numbers, all accepted-record fields (MEASURED, run_live.json).
6. **First live run: X2-6 red on two of my lines, record errors.** `kept_axial:mu 0.15:` printed without the "3 F_stall + W" token that sits between the numbers; an anchor holding a comma ("mm2), outer") split the Field cell at the comma. Both lines rewritten (the outer bushing joined the inner line); second run green. Script unchanged, SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 before and after (MEASURED).
7. Batch 5 B5-2, B5-3, B5-6 now state Sean's picks (D5 B, D6 C, D9 B) as the ASSUMED value; B5-2 asks Quinn to accept three pads and lists (a), (c), (d) as the options raised.

## 1 Runs

| Run | Result | Seconds |
|---|---|---|
| step2_check.py on step2_lift_decision.md (live docs/sketches) | X2-1 pass (Tr14x3; floating K 0.7 margins 13.62, 11.88, 9.53, 6.24, 10.34 against SF 3); X2-2 pass; X2-3 deferred ("S5 branch deferred to 1.6 close"; s6 branch pass on rail_c, carriage_c, ring_ear_c); X2-4 pass (required 17: 6, 23: 3; on hand 6, 3); X2-5 pass (S1 r14, S2 r14, S3 r12, S4 r6, S6 r5; --stale exit 0); X2-6 pass (61 lines, 125 numbers); exit 0 | 18.8 (MEASURED; --stale inside 15.2) |
| step2_check.py --controls | Z 8/8 clean, B 25/25 fired, 0 mismatches, exit 0 | 112.2 (MEASURED; wall 115) |
| check_sketch.py --stale | 5 records, 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 95 shared rows; exit 0 | 15 (MEASURED) |
| calc.py (new-W arithmetic) | record section 3, DV-1 to DV-13 | <1 |

Test selection: no check_sketch.py --controls of any tier (Step 2 outside the 2.R block); no harness, spec or script file touched. TMP `D:\Unleashed Robotics\_scratch\cutjig\tmp`: 1 entry before, 1 after (`mpl`, MEASURED). No `__pycache__` under research/sean/cr_scratch/ (MEASURED). Nothing written under docs/sketches/. Logs: `D:\Unleashed Robotics\_scratch\cutjig\open2\p3\` (run_live.json/.log, run_controls.json/.log, stale.log, calc.log).

## 2 Checklist self-run

Checklist (detail 2): (a) a consolidating row cites the accepted revision and the Design Notes 13 entry or Design Note of the pick; (b) every other row cites its source, a batch answer or the batch item with the ASSUMED value; (c) the reason names a check ID, a DECLARED source, or a DERIVED value with premise and hand-check reference; (d) one item per line; (e) a choice, or an owner and a due step.

| Row | (a) / (b) | (c) | (d) | (e) | Result |
|---|---|---|---|---|---|
| R2-1 | (a) S3 r12, S6 r5; Design Note 31, Design Notes 13 S3-r7, S3-r12, Design Note 43; D13 Design Note 46 | X2-2, S6-6, RPT lift_torque, s6_spin; DV-7 (P2L-R; new value to P4L) | sync, step loss, homing, top stop, firmware in one row as detail 2 words it | choice | pass |
| R2-2 | (a) S3 r12; Design Note 31, Design Notes 13 S3-r7, S3-r12, 43 | S3-2, S6-6 | one item | choice | pass |
| R2-3 | (a) S3 r12; Design Note 31, 37 2E, Design Notes 13 | S3-2, RPT pcr_margin | one item | choice | pass |
| R2-4 | (a) S6 r5, S1 r14, S2 r14; Design Note 37 B2, Design Notes 13, 43 | X2-3, S6-3, S6-7, S6-8; s6_coax_a DECLARED Quinn R10 | one item | choice | pass |
| R2-5 | (b) D1 Design Note 46; B5-4, B4-2 | S6-4, S6-5, RPT; DV-5 (P2L section 4) | one item | choice; owner Quinn, Step 3 | pass |
| R2-6 | (a) S3 r12; Design Note 37 2E, Design Notes 13 S3-r12, 43 | X2-1, S3-2 | one item | choice | pass |
| R2-6a | (b) D2 Design Note 46 | RPT L_min | one item | owner Sean, 2.R (choice: as drawn) | pass |
| R2-7 | (b) Design Note 45 item 6 | X2-4 | one item | choice | pass |
| R2-7a | (b) D3 Design Note 46; B5-1 | RPT lift_torque, lift_pullout, s6_iris_torque; DV-7 | one item | owner Sean, 2.R | pass |
| R2-8 | (b) D4 Design Note 46; B5-1 | RPT lift_pullout; DV-7, DV-13 (P4L) | one item | choice; owner Sean, 2.R (curve) | pass |
| R2-9 | (b) Design Note 45 item 6; Design Note 46 addendum 2 (e), (f) | S3-2; DV-14 | one item | choice; owner Sean (R2-7a model read), 2.R | pass |
| R2-10 | (b) D5 Design Note 46, addendum 2 (g), (h); B5-2 | RPT wob_max, S6-5; DV-10 (P2Y-R), DV-11 (P2L), DV-16 | one item | choice; owner Designer and Engineer, 2.R | pass |
| R2-11 | (b) D6 Design Note 46; B5-3 | RPT backdrive, wob_max; DV-12 | one item | choice; owner Designer, 2.R | pass |
| R2-12 | (b) D7 Design Note 46; N10 | RPT tip_force, tip_force_footprint; R1 DECLARED | one item | choice | pass |
| R2-13 | (b) D8 Design Note 46; B5-8 | S6-5, RPT kept_axial, seat_bearing; DV-4 | one item | choice; owner Quinn, Step 3 | pass |
| R2-14 | (b) D9 Design Note 46; B5-6, B5-7 | RPT s6_hanger_stiffness; DV-2 | one item | choice; owner Engineer and Designer, 2.R | pass |
| R2-15a to f | (b) D10 Design Note 46; operator-task table, Design Notes 13 S3-r7, Design Note 27 O1-B, Design Note 37 A13 | operator-task table (DECLARED rows), RPT s2_5b_strike_list, s6_f6 | split a to f | a, b, c, e, f owner Designer, 2.R; d choice | pass |
| R2-16a to o | (b) D11 Design Note 46 on D5, D6, D7, D10; Design Note 2 | Design Note 2 and the Step 4 list; S6-3, S6-5, s6_coax_a where a value is quoted | split a to o | a to o choice (disposition) with owner Engineer, Step 4a; i limit check Engineer, 2.R, model read Sean, 2.R; o nut pull-out rating Designer, 2.R | pass |
| R2-17a to j | (b) D12 Design Note 46 | s6_clearances, keys_read, Design Note 43, option sheet corrections | split a to j | owner and step each | pass |

All rows pass by self-run. Rows whose Sketch revision cell is empty (R2-15d, R2-16b to g, l, n, R2-17c, h) carry no sketch pick; their source is the Design Note in the Reason.

## 3 Step (i) summary

Sketches opened at 2.R: **S1, S2, S3, S4, S6** (record section 3.1).

| Pick | Opens | Expected change |
|---|---|---|
| D5 B three pads | S1, S2, S3, S6 (new revision) | `stop_pad_count` 1 to 3 and per-member pad keys; two pads, posts, arms, cleats on members b, c; three S6 landing-loop chains (red-first) |
| D6 C park pin | S1, S2, S3, S6; S4 re-run | pin, flag, latch, switch drawn; W + pin mass |
| D9 B hexapod 48.3 x 4 | S2, S3, S6; S1 mass report by hand; S4 re-run | W +2.621 kg; S6 hanger gated 33.13 against 22.5 N/um; struts to lift motors about 11.35 mm |
| D10 A guards, camera | S1, S2, S3, S4, S6 (ring items); S3 (coupling sleeves) | W + guard and camera masses |
| D12 A nut 0.14, harness | S3, S6 re-run; S1 mass report; S4 re-run; harness first edit | W +0.270 kg; W_kg keys and lift-speed keys under --stale |

W: 71.33 to 74.22 kg plus pin, guards, camera. S3-2 margins at 74.22 kg: 13.09, 11.48, 9.27, 6.13, 7.76 (stall up at T 0.6 under the Design Note 46 addendum (a); 10.34 at the 0.45 cap), least 6.13 against SF 3. S1 mass report at the known parts: 173.67 / 158.07 kg, tip at COM 370 to 594 N, at the frame top 225 to 247 N. S2 RPT tip_force_footprint 428 / 450 / 594 / 370 N. S3 wob_max 1956.38 / 1728.04 N; S6 race 1611.46 / 1383.12 N; S4 seat_bearing 12.39 MPa (all DERIVED, record section 3.1). After the 2.R acceptances, X2-5 and X2-6 on this record go red against the superseded cites until the orchestrator re-cites the new revisions (ORCH-R).

## 4 Step 4 list entries (Design Note 2 statuses, D11 A)

Executed at 4c after Quinn's review (Design Notes 15 T4).

| Key or line | Proposed status | Replacing function or new text | Record row |
|---|---|---|---|
| params `upper.metal_stop` | REWRITE | three metal descent pads, one on each of members a, b, c at the 2.R azimuths, each rated to the stall-down fault between F_stall + W / 3 and 3 F_stall + W at the 2.R W; the nut is never a stop | R2-16a |
| params `upper.park_lock` | REWRITE | metal park pin latching the ring at park, visible locked flag, pin-in switch inhibiting up and down lift motion; form per 2.R | R2-16b |
| params `strap.rating`, `strap.handle_radial` | KEEP | core strap with side handle, the loading aid (R2-15d) | R2-16c |
| params `stop.rated_load` | REWRITE | the R2-16a per-pad rating (source `loads.axial_design` retired, Design Note 37 A3) | R2-16d |
| params `icd.stop_rating` | REWRITE | equals `stop.rated_load` | R2-16e |
| ASSEMBLY.md ICD row "stop rating 1000 N" | REWRITE | the R2-16d value | R2-16f |
| params `icd.column_foot_moment` | REWRITE | steel-tube column foot moment from its pad force, three pads bearing under drive (about 82.3 N m per member at 74.22 kg, offset ASSUMED until the azimuths are set) | R2-16g |
| params `icd.coaxiality_chain` (column foot, carriage guide entries) | REWRITE | rails on steel-tube columns in the box tie ring; carrier the stabilizer ring and rollers, basis (a) 0.0498 against 0.047 reported; entries 0.283 and 0.15 kept, sum 0.953 (Design Note 46 addendum 2 (h)) | R2-16h |
| U15 jam-force limit (`upper.raise_fuse`) | REWRITE | firmware retract current limit, checked against F_bind 300 N (Design Note 46 addendum (c)), set and checked at mu 0.15 inside 0.502 to 0.6 N m; 300 N freed up to mu 0.193; no core on retract (addendum 2 (e), (f); record DV-14) | R2-16i |
| params `icd.torque_reaction` | REWRITE | carried by the base through the carriages, rails, steel-tube columns, base frame, base plate, receiver, collet and core (S6-3) | R2-16j |
| params `icd.tipover_statement` | REWRITE | free-standing per R1 on 644 x 608; unbolted tip forces from the S1 mass report of the accepted revision at 4c (the 2.R revision) | R2-16k |
| ASSEMBLY.md Load path "Hard stop means ..." | REWRITE | the three metal descent pads on the column members, owned by the upper assembly | R2-16l |
| ASSEMBLY.md Descent | REWRITE | stall-down fault 3 F_stall + W; S6-5 obstruction loop; one descent-end loop per pad; drill torque carried by the base (S6-3) | R2-16m |
| ASSEMBLY.md Manual raise | RETIRE | superseded (Design Note 2); the powered lift carries the function; jam limit per R2-16i | R2-16n |
| ASSEMBLY.md Column feet | REWRITE | steel-tube columns on moment-fixed welded foot plates; a, b on the base plate, foot plates through-bolted 4 x M8 through the 12 mm base plate into the end members (Design Note 46 addendum 2 (g); R2-10), c on the base frame; foot moment per R2-16g | R2-16o |

Open Questions the record changes: N2 (consolidated, R2-4), N5 (provisional acceptance, R2-13), N7 (three pads, park pin, R2-10, R2-11), Q8 (R2-8), DN23-a (R2-7, R2-7a). Echo rows: moving mass W, sync, power-off hold, descent pad, footprint, screw length (section 6).

## 5 Items to Sean

1. **Homing headroom.** Ruled: Design Note 46 addendum (a), D13 (ii), homing at full current; DV-8 retired. At W 74.22 kg the empty-ring static lift at mu 0.20 needs 0.437 N m, 97.1 percent of the 0.45 N m homing cap; the cap is reached at W 76.45 kg, 2.23 kg above for the park pin, ring guards and camera together (DERIVED; pull-out at homing speed sits below holding, so the real headroom is smaller). D13 (i) rests on empty-ring homing. Options raised: a 2.23 kg mass budget to the Designer at 2.R, or D13 (ii) (reopen Design Note 37 addendum 1A, homing at full current).
2. **Ruled values at the new W** (Correction 3): ruled, addendum (b), all three hold. D4 rapid threshold 0.437 N m in place of 0.420; D8 N5 provisional acceptance at 1956.38 N in place of 1928.02; D1 race 0.938 in place of 0.922. Confirm each ruling carries to 74.22 kg.
3. **R2-16i U15 jam-force limit**: ruled, addendum (c), retract current limit; band ruled, addendum 2 (e): limit set and checked at mu 0.15 inside 0.502 to 0.6 N m, 300 N freed up to mu 0.193. Closed by Sean's rulings; FIX 8 of step2_systems_engineer_p4_recheck.md (orchestrator) removed the unruled option text.
4. **D5 B moves no W** (Correction 1); W from the picks is 74.22 kg plus pin, guards, camera. Agreed, addendum (d).
5. **Due at 2.R**: Tr14x3 vendor and bar length (R2-6a) and the lift NEMA 17 model and curve (R2-7a, R2-8). On a 0.45 N m class the capture lift needs 110.7 percent of holding at 74.22 kg.
6. **PF2 items** (step2_engineer_fixes2.md section 3): retract with bind at mu 0.20 (R2-9, R2-16i); member a and b foot joint; pad-face height tolerance; coaxiality chain entries [2] and [3] (R2-16h). Ruled, Design Note 46 addendum 2: (e) A, (f) never with the core, (g) A, (h) both A; written into the record by PF2b (step2_engineer_fixes2b.md).

## 6 Gameplan lines to change

1. Steps table, row 2, Status cell.
Old:
```
| Open 2026-12-03 (research/sean/cr_scratch/step2_manager_open.md) |
```
New:
```
| Open 2026-12-03 (research/sean/cr_scratch/step2_manager_open.md); STOP S2-0 and S2-A ruled (Design Notes 45, 46); P3 record research/sean/cr_scratch/step2_lift_decision.md: step2_check.py X2-1, X2-2, X2-4, X2-5, X2-6 pass, X2-3 deferred (S5 branch), controls Z 8/8, B 25/25; batch 5 regenerated at W 74.22 kg; 2.R opens S1, S2, S3, S4, S6 at STOP S2-B |
```

2. Open Questions, row Q8, status and owner cells. Superseded by research/sean/cr_scratch/step2_engineer_fixes2.md item 1.
Old:
```
so lift speed, feed and pull-out go to Step 2 row R2-8 | Sean, Step 2 |
```
New:
```
so lift speed, feed and pull-out go to Step 2 row R2-8. Ruled 2026-12-03 (Design Note 46 D4 A; Step 2 R2-8): loaded lift 7.5 mm/s; the 25 mm/s rapid runs only with the ring unloaded until the 500 rpm pull-out is shown at 0.420 N m or more (0.437 N m at the 2.R W 74.22 kg, DERIVED); feed during capture is the loaded descent; the motor curve comes with the R2-7a model | Sean, 2.R |
```

3. Open Questions, row DN23-a, status and owner cells.
Old:
```
(batch 2 B2-2 still reads 0.45 N m against the 0.6 N m class of Design Note 37 C2) | Sean (owns the motors), STOP S2-A |
```
New:
```
(batch 2 B2-2 still reads 0.45 N m against the 0.6 N m class of Design Note 37 C2); 0.6 N m kept ASSUMED (Design Note 46 D3; Step 2 R2-7, R2-7a; on a 0.45 N m class the capture lift needs 110.7 percent of holding at the 2.R W 74.22 kg, DERIVED) | Sean (owns the motors), 2.R |
```

4. Open Questions, row N2, status and owner cells.
Old:
```
Consolidated in Step 2 row R2-4 | Sean; Step 2 R2-4 |
```
New:
```
Consolidated in Step 2 row R2-4 (research/sean/cr_scratch/step2_lift_decision.md, 2026-12-03; X2-3 S6 branch pass on rail_c, carriage_c, ring_ear_c, S5 branch due at the 1.6 close) | Sean; Step 2 R2-4 (consolidated) |
```

5. Open Questions, row N5, status cell (start). Superseded by research/sean/cr_scratch/step2_engineer_fixes2.md item 2.
Old:
```
| Open. The cut case is retired (Quinn 12.1 R2a); the kept parts
```
New:
```
| Accepted provisionally by Sean 2026-12-03 at 1928.02 N with no rating check (Design Note 46 D8; Step 2 R2-13; 1956.38 N at the 2.R W 74.22 kg, DERIVED); batch 5 B5-8 asks Quinn to confirm. The cut case is retired (Quinn 12.1 R2a); the kept parts
```

6. Open Questions, row N5, owner cell.
Old:
```
the loop asserted by S6-5 (S6 r5) | Quinn (kept parts are his design); batch 1; Sean confirms at Step 2 |
```
New:
```
the loop asserted by S6-5 (S6 r5) | Quinn (confirmation, batch 5 B5-8), Step 3 |
```

7. Open Questions, row N7, status cell (start).
Old:
```
| Open. Power-off hold picked at the S3 M2 pass
```
New:
```
| Ruled 2026-12-03 (Design Note 46 D5 B, D6 C; Step 2 R2-10, R2-11): three descent pads, one per column member, rated to the stall-down fault, azimuths and landing-loop chains at 2.R; park pin with visible flag and a pin-in switch inhibiting up and down motion on the self-locking lead; `upper.metal_stop` and `upper.park_lock` REWRITE at 4c (R2-16a, b); Quinn consulted in batch 5 B5-2, B5-3. Power-off hold picked at the S3 M2 pass
```

8. Open Questions, row N7, end of status cell and owner cell.
Old:
```
Descent end (B5 stop or limits) still open; S2/S1 draw one descent-stop pad | Sean, Step 2 rows; Quinn consulted on B5 in batch 1 |
```
New:
```
S2/S1 draw one descent-stop pad until 2.R | The Designer and The Engineer, 2.R; Quinn consulted (batch 5 B5-2, B5-3) |
```

9. Echo Site Registry, row "Moving mass W", value cell.
Old:
```
Moving mass **W 71.32 kg** (699.70 N at g 9.81; per screw 233.23) with the 17.06 kg hexapod hanger
```
New:
```
Moving mass **W 71.32 kg** (699.70 N at g 9.81; per screw 233.23; accepted records) and **74.22 kg** at the STOP S2-A picks (hexapod on 48.3 x 4 struts +2.62, nuts 0.14 kg each +0.27, plus the park pin, ring guards and camera, masses not on file; research/sean/cr_scratch/step2_lift_decision.md DV-1; re-printed at 2.R) with the 17.06 kg hexapod hanger
```

10. Echo Site Registry, row "Sync", status cell. Superseded by research/sean/cr_scratch/step2_engineer_fixes2.md item 3.
Old:
```
step-loss handling to the Step 2 sync row
```
New:
```
step-loss handling ruled in Step 2 row R2-1 (each screw re-homes on its switch at every return to park; homing at the 0.45 N m cap only with no core aboard, Design Note 46 D13 (i))
```

11. Echo Site Registry, row "Power-off hold", status cell.
Old:
```
visible hold state, brake or park pin to Step 2 (N7)
```
New:
```
park pin with visible flag and a pin-in switch inhibiting up and down motion (Design Note 46 D6 C; Step 2 R2-11), drawn at 2.R
```

12. Echo Site Registry, row "Bracket arms", value cell.
Old:
```
one descent-stop pad r 200 to 215, 40 wide, at **theta 176**
```
New:
```
one descent-stop pad r 200 to 215, 40 wide, at **theta 176** (three pads, one per column member, from Design Note 46 D5 B; azimuths, arms and cleats set at 2.R)
```

13. Echo Site Registry, row "Footprint", value cell.
Old:
```
| Footprint **644 x 608 mm** (open) |
```
New:
```
| Footprint **644 x 608 mm** (free-standing per R1, Design Note 46 D7 A) |
```

14. Echo Site Registry, row "Footprint", status cell.
Old:
```
bolt-down or footprint to the Step 2 row R2-12
```
New:
```
free-standing per R1, tip forces to `icd.tipover_statement` at 4c (Design Note 46 D7 A; Step 2 R2-12, R2-16k)
```

15. Echo Site Registry, row "Screw length", value cell.
Old:
```
vendor length at Step 2, B2-1); L_min
```
New:
```
vendor and bar length kept ASSUMED at 911.00, owner Sean, due 2.R, Design Note 46 D2, B2-1); L_min
```
