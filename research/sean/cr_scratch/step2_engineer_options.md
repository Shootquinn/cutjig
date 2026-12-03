## Corrections to the brief

Tags: MEASURED (read from the named record field or file), DERIVED (arithmetic on MEASURED values, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p1o\calc.py`), DECLARED (Quinn, Sean, or a file's own tag), ASSUMED (working value).

1. **The 100 N lateral tip load does not overturn the jig.** It is the cutter-to-core reaction in severing (overlay `stabilizer.lateral_tip_load`, Quinn Detail 2 item 3(a), DECLARED); the core is clamped in the collet on the base, so the pair closes inside the jig and its net overturning moment is 0. R2-12 computes it as an external push only as a bound. The 10 N m drill torque closes inside the jig the same way (S6-3).
2. **The arm and cleat were sized at 1927.77 N, not 1928.01 N.** Designer P2 re-check R3 (arm.py): arm 48.8 MPa, cleat von Mises 86.3 MPa, 2.72 on S235 yield, at 1927.77 N (MEASURED, step1.5_designer_p2_recheck.md). The live stall-down is 1928.02 N (S3 r12 `wob_max`). Difference 0.25 N, 0.013 percent (DERIVED); the stresses stand within print rounding. The overlay source text of `frame_upper.descent_arm_thickness` says 1928.01.
3. **Quinn's race basis is not stated.** The feasibility race line gives "worst 0.581 at the 997.7 N fault", source Loftsman 3d, with no statement of whether 0.581 is a contact-stress or a load ratio (MEASURED, step12.1_feasibility.md). The F^(1/3) premise in F2-8 is one of two readings; R2-5 carries both.
4. **Screw labels.** Overlay `jackscrew.angle` [30, 150, 270] maps to screws b, a, c (`guide.rail_side` "by jackscrew.angle index (b, a, c)", MEASURED). Screw a is at theta 150, 26 deg from the pad at theta 176; the descent arm and cleat sit on member a.
5. **The pad touches the ring at capture_end.** Designer R3 measured "pad | ear a 14.43 at z contact" at capture_end, the lowest stop (MEASURED). The drawn pad is the descent end of every capture unless the controller ends the move above contact. No file states which.
6. **No check asserts the pad landing loop.** S6-5 (stall_down, 42 links) is the cutter-obstruction loop through drill_head, core and the kept base parts (MEASURED, s6_checks_r5.json S6-5 reason). The loop ring, pad, arm, cleat, member a, base has no chain.
7. **`--stale` does not see a W change at S1.** `s1_mass_report.py` reads `drill.mass`, `ring.mass`, `hanger.mass`, `jackscrew.nut_mass` and the other W_kg items through its own loader; none is in `s1_checks_r14.json` keys_read, and its deps `spec_read` is empty (MEASURED). S2 certifies the mass report by hash (deps certifier `s1_mass_report_r14.json`). A W change opens S1 and S2 only if named by hand. S3 and S6 record every W_kg key (MEASURED).
8. **`--stale` does not see a lift-speed change.** `liftload.lift_speed_loaded`, `lift_rpm_loaded` and `rapid_speed` are absent from `s3_checks_r12.json` keys_read, yet `lift_pullout` prints them (MEASURED). The torques do not depend on speed; the printed speeds would go stale undetected.
9. **The on-hand NEMA 17 class is unconfirmed.** Sean's counts are "enough: 6 and 3+" (Design Note 45). Batch 2 B2-2, Sean's own row, still reads "0.45 N m, 48 long, shaft 5 x 24, no brake" (MEASURED). At 0.45 N m the capture lift needs 106.9 percent of holding at mu 0.20 and the static hold 93.3 percent (DERIVED: 0.481 / 0.45, 0.420 / 0.45). Design Note 37 C2 rests on about 0.6 N m.
10. **Stale text in an accepted spec.** `s4_spec.yaml` reported_items `kept_axial` text quotes "2057.54 / 1813.68 N at W 69.81 kg", and `seat_bearing` text quotes 8.15 MPa; the printed values are 1928.02 / 1699.68 N and 12.21 MPa (MEASURED, s4_summary_r6.md). Added to R2-17.
11. **Strap keys are a loading aid.** `strap.rating` 80 kg "4 x the 20.8 kg core" and `strap.handle_radial` 250 "rigid side handle" (params, ASSUMED, U14). Detail 4a ties them to the hold row; their content belongs to the R2-15 loading aid. Section 7 item 5.
12. **Echo footprint row cites S2 r5 extents.** S2 r14 reports parts above the plate at x -310.09 to 310.00, y -310.00 to 333.83, past the plate y edges at 304 (MEASURED, s2_summary_r14 `outline_extents_above_plate`). Section 7 item 1.
13. Temp: `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 1 entry before and after the one Python run (MEASURED). No `check_sketch.py` run.
14. **Fix pass PF (2026-12-03).** P2Y FIX 1 to 8 (step2_systems_engineer_options_review.md) and P2L FIX 1 to 3 (step2_loftsman_hand_values.md) applied; each changed passage carries its FIX tag. Dry runs: `D:\Unleashed Robotics\_scratch\cutjig\open2\pf\calc.py` (log calc.log). Gameplan line numbers in this sheet are as read at P1O; at or above l.752 the gameplan now reads one higher (P2Y correction 1).
15. **Batch 2 B2-3 to B2-6 are Sean's rows** (Owner column "Sean", MEASURED, step1_quinn_batch2.md l.9 to 12). B2-3 F_bind is answered by Design Note 45 item 6 ("Keep 300 N"), B2-4 SF 3 by Design Note 31, B2-5 rapid by the Design Note 37 addendum after P2f ("Slow rapid, curve later"); B2-6 asks the mass of a drill-to-ring bearing that configuration (A) removed. Section 4 lists them as Sean-owned (P2Y FIX 7).
16. **The 1A homing cap no longer has its Tr12x3 reason.** On Tr14x3 at T 0.6 the stall_up margin is 3175.6 / 409.44 = 7.76 against SF 3 (DERIVED); 1A was taken when stall_up was 2.98 at T 0.6 on Tr12x3 (P2Y 2.3 item 1). R2-1 carries the cost (P2Y FIX 2).
17. **Closing pass PFb (2026-12-03).** P2Y-R FIX A and FIX 6, Loftsman P2L-R NOTE 1 and NOTE 2 applied (step2_engineer_fixes_b.md). Notation: in a force expression W is in N (699.70 N), with the mass in parentheses where both are needed; a W printed alone is a mass in kg.

## 1 Inventory

Every gameplan line that assigns an item to Step 2 (grep "Step 2" plus the rows detail 2 lists), mapped. Line numbers as read 2026-12-03.

| # | Line | Item | Maps to | Note |
|---|---|---|---|---|
| 1 | 85 | Objective 4: lift detail, guidance, bearing, loops, descent end, hold, frame | R2-1 to R2-13 | objective, no own row |
| 2 | 121, 129 | 1.6 (S5) runs after Step 2 | sequence | no row |
| 3 | 152 | `hold.*` power-off hold device, Step 2 | R2-11 | |
| 4 | 173 | `stand_in_owner` names a Step id (Step 2) | R2-14 | hanger stand-in owner The Designer |
| 5 | 206 | M2 picks consolidated at Step 2 | R2-1 to R2-4, R2-6, R2-11 | process |
| 6 | 207 | (i): Step 2 can change frame, guide, hold members | section 3 | process |
| 7 | 222 | gear guard and interlock (operator table) | R2-15 | |
| 8 | 223 | homing interlock and visible hold state | R2-11 | |
| 9 | 225 | hoist for drill install, Step 2 row | R2-15 | |
| 10 | 254 | descent stop drawn or absence stated (Step 2 row, N7) | R2-10 | |
| 11 | 263 | park held by the Step 2 hold device | R2-11 | |
| 12 | 267 | `upper.metal_stop` status per Step 2 | R2-16, R2-10 | |
| 13 | 298 | S2-4: R13 carried by the Step 2 guidance row | R2-4 | |
| 14 | 303 | footprint against the S1 tip force, R1 | R2-12 | |
| 15 | 311 | hold device options, Step 2 decides | R2-11 | |
| 16 | 319 | F_bind owned by Sean at Step 2 | R2-9 | |
| 17 | 322 | motor curve at both speeds before Step 2 | R2-8, R2-7 | |
| 18 | 332 | S3-2 failure goes to the screw-size row | R2-6 | |
| 19 | 334 | step-loss handling to the sync row | R2-1 | |
| 20 | 426, 434, 438 | S5 maps Step 2 record members; stock shortfall reopens a Step 2 row | 1.6 (S5) close; R2-4 (X2-3) | |
| 21 | 444 | sync, step-loss, homing cap, top stop, firmware direction | R2-1 | |
| 22 | 445 | anchoring | R2-2 | |
| 23 | 446 | nut mounting and K | R2-3 | |
| 24 | 447 | ring guidance | R2-4 | |
| 25 | 448 | drill weight and stall-fault path | R2-5 | |
| 26 | 449 | screw size and vendor length | R2-6 | |
| 27 | 450 | motors against stock | R2-7 | |
| 28 | 451 | lift speed, feed, pull-out | R2-8 | |
| 29 | 452 | F_bind | R2-9 | |
| 30 | 453 | descent end | R2-10 | |
| 31 | 454 | power-off hold, homing interlock | R2-11 | |
| 32 | 455 | bolt-down or footprint | R2-12 | |
| 33 | 456 | base carries the cut reaction (N5) | R2-13 | |
| 34 | 457 | stabilizer hanger | R2-14 | |
| 35 | 458 | guards and operator | R2-15 | |
| 36 | 459 | statuses set at Step 2 | R2-16 | |
| 37 | 460 | carried items | R2-17 | |
| 38 | 461 | batch 5 drafted at Step 2 | section 5 | |
| 39 | 494 | `upper.metal_stop`, `upper.park_lock` retire only on a Step 2 ruling; strap keys follow the hold row | R2-16 (R2-10, R2-11); strap to R2-15 | Correction 11 |
| 40 | 519 | Step 5 record: one line per Step 2 row | Step 5 | consumer |
| 41 | 551, 558 | Step 2 record as input to Steps 3 and 5.3 | Steps 3, 5.3 | consumer |
| 42 | 569 | Step 0 BLOCKS owned by S3-3, S6-5, N4, N5 and Step 2 rows | R2-5 (N4 answered), R2-13 | |
| 43 | 571 | Step 0 gate: base reaction to Quinn as N5 | R2-13 | |
| 44 | 576, 791, 900 | F6 to Step 2 and S2 | R2-15 (T2-a) | camera, Design Note 37 A13 |
| 45 | 608 | 12 mm bare shaft under each coupling (guard to Step 2); Tr12 nut mass 0.14 vs 0.05 | R2-15; R2-17 | |
| 46 | 670 | stiffer columns to Step 2 | closed at 1.5 | steel tube and box ring, Design Note 37 addenda; consolidated in R2-4 |
| 47 | 762 | Design Note 2 statuses set at Step 2 | R2-16 | |
| 48 | 768, 831 | decision locus: Step 2 consolidates | process | |
| 49 | 780 | Design Note 11 torque reaction, S6 and Step 2 | R2-4 | |
| 50 | 802 | vendor length at Step 2 (B2-1); coupling guard; nut mass 0.14 to the overlay | R2-6; R2-15; R2-17 | |
| 51 | 804, 941 | Design Notes 35 R5 leader NOTEs to Step 2 | closed at 1.5 | status at the 1.5 close: each caught by a landed K4 clause |
| 52 | 835 | reported values go to named decisions (Step 2 rows) | R2-5, R2-8, R2-12, R2-13 | |
| 53 | 920, 961 | S2-e: NEMA 23 strike to the Step 2 guard | R2-15 | |
| 54 | 922 | T2-a sight device | R2-15 | |
| 55 | 923, 948 | T2-b, LF1.1-9 to -11 | R2-17 | -9, -10 closed at 1.3; -11 open |
| 56 | 924 | T2-c power-off hold | R2-11 | |
| 57 | 925 | T2-d strike hazard, loading aid | R2-15 | |
| 58 | 926 | T2-e zero margins | R2-17 | |
| 59 | 927, 951 | S6-a Step 2 bearing row; S6-b, N1 | closed at 1.5 | configuration (A), S6-4; R2-5 consolidates |
| 60 | 935 | LF1.3-12 to Step 2 (bearing row) | R2-17 | concerns the anchor bearings; the drill-to-ring bearing row no longer exists |
| 61 | 939, 945, 946 | status lines: LF1.1-11, T2-a, T2-d, T2-e; Design Notes 38 R1, 39, 43 NOTEs to Step 2 and 4c | R2-17, R2-15 | |
| 62 | 977 | Design Note 31: hold state not visible, Step 2 operator item | R2-11 | |
| 63 | 994 | Design Note 37 addendum: motor curve before Step 2 | R2-8 | not read; Design Note 45 |
| 64 | 1010 | Design Note 45 inputs | R2-6, R2-7, R2-8, R2-9 | |
| 65 | 1025 | Echo screw: vendor length at Step 2 | R2-6 | |
| 66 | 1045 | Echo sync: step-loss handling to the sync row | R2-1 | |
| 67 | 1046 | Echo hold: visible state, brake or park pin to Step 2 | R2-11 | |
| 68 | 1058 | Echo footprint: R2-12 | R2-12 | Correction 12 |
| 69 | 1084, 1085 | Q7 detail; Q8 to R2-8 | R2-1 to R2-11; R2-8 | |
| 70 | 1089 | DN23-a | R2-7 | counts answered (Design Note 45) |
| 71 | 1095 | N2 consolidated in R2-4 | R2-4 | |
| 72 | 1098 | N5, Sean confirms at Step 2 | R2-13 | |
| 73 | 1100 | N7 descent end and hold | R2-10, R2-11 | |

Assigned to Step 2 in files outside the gameplan:

| # | File and field | Item | Maps to |
|---|---|---|---|
| 74 | s6_summary_r5 `s6_spin` | firmware direction to Step 2 | R2-1 |
| 75 | s3_summary_r12 `lift_pullout` | "curve not read (Step 2 row)" | R2-8 |
| 76 | overlay `hold.device` | "Step 2 decides" | R2-11 |
| 77 | overlay `liftload.f_bind` | "Sean owns, Step 2" | R2-9 |
| 78 | overlay `stabilizer.stud_d` | "confirm on the KRE32 sheet at Step 2" | **no row**: proposed into R2-17 |

Unmapped: item 78 (KRE32 stud sheet). Added by this sheet: the S4 r6 stale item text (Correction 10) to R2-17.

Added at the fix pass (P2Y section 1, M1 to M5):

| # | Source | Item | Maps to |
|---|---|---|---|
| 79 (M1) | params l.180, l.424; ASSEMBLY.md l.116 | `icd.stop_rating` 1000 N ("equals stop.rated_load"), `stop.rated_load` 1000 N ("equals loads.axial_design", retired by Design Note 37 A3), ICD row "stop rating 1000 N" | R2-10, R2-16d to R2-16f |
| 80 (M2) | s6_spec.yaml chains torque, weight, stall_down, lateral; batch 4 B4-2 | cutter-to-outer-barrel joint (`drill_head|drill_tube` "declared: no joint on file (A11)"); barrel-socket face ("bottoms; else bond shear") | R2-5, section 4 |
| 81 (M3) | step1_quinn_batch2.md B2-3 to B2-6 | bind force, buckling SF, rapid, masses (drill-to-ring bearing removed by configuration (A)) | R2-9, R2-6, R2-8, R2-17h; Correction 15 |
| 82 (M4) | params l.414 to 449; detail 4a seed list | `icd.column_foot_moment` 100 N m (slot-line column), `icd.coaxiality_chain` entries 0.283 (column foot) and 0.15 (carriage guide) | R2-4, R2-16g, R2-16h |
| 83 (M5) | critical path section 14 | R-row departures: R14 (1000 N axial, retired by A3), R16 (frame from on-hand 30-6060; columns are bought steel tube, Design Note 37 C4) | R2-4 reason (R16); R2-16d (R14) |

## 2 Option sheet

Consolidated rows (R2-1 to R2-4, R2-6) state the pick and the evidence; they are not re-decided (one decision locus).

### R2-1 Sync and step-loss handling (consolidated)

Pick: one controller, three drivers, home switch per screw at park, no belt (Design Note 31 M2 "Adopt all four"; drawn S3 r12 `sync_callout`, overlay `liftsync.method`, MEASURED). Homing approach to the top stop at the 0.45 N m cap, travel and rapid at full current (Design Note 37 addendum 1A; `liftmotor.stall_torque_up` 0.45, ASSUMED). Designed top stop: stop sleeve face 5.0 above the park nut-housing top (A10; `jackscrew.top_stop_overtravel` 5.0, ASSUMED), asserted by S6-6 (stall_up chain, 10 links, pass, S6 r5, MEASURED). Option raised and declined: belt link (Design Note 23 sync line; Design Note 31: a belt enclosing the axis crosses S2-5a).

Step-loss handling: a lost step is not detected during travel (open loop, SE-16); every return to park re-homes each screw on its own switch, which re-levels the ring. One full step moves a nut 0.015 mm (DERIVED: lead 3 / 200 steps, 1.8 deg motor ASSUMED). The case that matters is one motor stalling while two drive on; it tilts the ring until the floating-nut play and screw bending bind it (R2-10 carries the same mechanism at the pad).

Firmware direction (S6 r5 `s6_spin`, MEASURED): drill set dz +28.00, w_p / w_g -6.00; iris set dz -28.00, w_p / w_g +6.00, each about the outward radial axis. Holding the iris still on the drill turns each NEMA 17 opposite to its NEMA 23 about the common radial direction; the three motors of a set turn the same sense. The three lift screws share thread hand; one step direction for all three. The iris open or close sense depends on the spider, which belongs to the other developer (Quinn note 7); the sheet gives the pinion sense only (P2Y NOTE 1).

Homing capacity at the 0.45 N m cap (P2Y FIX 2). Homing lifts the ring to the switch at the cap. Lift need per screw, static (DERIVED, calc.py: T = F lead / (2 pi eta), F = m g / 3, eta 0.32582 / 0.26525 at mu 0.15 / 0.20; S3 r12 `lift_torque` reproduces):

| Load on the ring | mu 0.15 | mu 0.20 |
|---|---|---|
| empty ring, W 71.33 kg | 0.342 N m, 76.0 percent of 0.45 | 0.420 N m, 93.3 percent |
| with the captured core, W + 10.4 kg | 0.392 N m, 87.0 percent | 0.481 N m, **106.9 percent** |

Pull-out at homing speed sits below holding, so the margins are smaller than shown. Conflict: "every return to park re-homes" (above), and the return after a capture carries the core (operator row "Remove the 500 mm captured core from the raised drill", at park). At mu 0.20 the homing move with a core aboard needs more than the cap gives. The 1A cap was taken for stall_up 2.98 at T 0.6 on Tr12x3; on Tr14x3 stall_up at T 0.6 is 7.76 against SF 3 (Correction 16). Options for Sean at STOP S2-A:
- (i) home only with no core aboard: firmware sequence rule, the core is removed at park before the re-home. Cost: none drawn; one sequence rule.
- (ii) reopen Design Note 37 1A (homing at full current), stall_up 7.76 against SF 3 at T 0.6 (DERIVED). Step (i): S3 re-run (the stall_up case reads `liftmotor.stall_torque_up`), S6-6 loads.
Under R2-11 C the pin-in switch inhibits both up and down motion (R2-11). The pick is Sean's.

Record fields: s3_checks_r12.json S3-2 (stall_up 10.34 at the 0.45 cap); s6_checks_r5.json S6-6; reported_items `s6_spin`, `lift_torque`.

### R2-2 Anchoring and top guide (consolidated)

Pick: fixed anchor, two 7000-class angular-contact bearings 10 x 26 x 8 back-to-back in a 42-square block 30 tall, bolted cover, KM 0 M10x0.75 locknut, journal 10 on the D14 screw end; top guide one 6000-2RS radial bearing, journal axially free (Design Note 31; overlay `jackscrew.anchor_bearing`, `guide_bearing`, ASSUMED). K 0.7 credited on L_t 870.00. Evidence: S3-2 pass, least margin 6.245 against 3 (S3 r12, MEASURED); S6-6 closes through anchor_bearing_c. Anchor-pair rating not on file (catalogue class ASSUMED).

### R2-3 Nut mounting and its K (consolidated)

Pick: floating brass Tr14x3 flange nut (body D24, flange D42 x 8, length 30) on three shoulder screws d 6 / M5, PCD 32, 0.5 radial float, 0.05 axial play (Design Note 31; Design Note 37 2E; overlay `ring.nut_mounting`, ASSUMED). K 0.7 over L_t 870.00, P_cr 3175.6 N (S3 r12 `pcr_margin`, MEASURED). Flank pressure 1.09 MPa at 642.6 N per screw (Designer P2 re-check R4, DERIVED; 1928.02 / 3 = 642.67 N). Option declined: rigid nut, K 0.5 on 815.84, reported (P_cr 7077.9 N).

### R2-4 Ring guidance (consolidated)

Pick: HGR15 rails on steel-tube columns 60 x 60 x 4, HGH15CA carriages on ring ears, column tops welded into the S355 box tie ring r 200 to 310, 50 high (Design Note 37 B2 "Rails on tied members", "Steel tube + tie plate", "Adopt box ring"; drawn S6 r5, S1 r14, S2 r14; accepted Design Note 43). Anti-rotation and torque reaction: S6-3, 27 links (pass); reaction 12.17 N per carriage at arm 274.00 at the 10 N m driver cap (`s6_reaction_torque`, MEASURED). Lateral guide: S6-7, 29 links; S6-8 lateral term 0.263 against 0.30 at park, torque term 0.071, sum 0.335 reported (MEASURED). Coaxiality carrier: stabilizer ring and rollers; basis (a) 0.0498 against 0.047, reported (`s6_coax_a`, DECLARED Quinn); basis (b) 0.570 passes (feasibility, DECLARED). Superseded: Design Notes 27 guide rods (rods let the ring move 1.16 to 4.62 mm under 100 N against 0.79, feasibility open item 2). Options raised before the pick: Ø35 fixed rods (orchestrator), three rods (Designer G3), 30-6060 tied tops (Loftsman 0.169), paired 30-6060 (G5).

Members named in the record (P2S section 5 item 1, ruling recommended): rail_c, carriage_c, ring_ear_c, the set S6-3 lists (s6_checks_r5.json S6-3 `listed`, MEASURED); the a and b sets follow by the S6 symmetry premise (rows rail_a, carriage_a, ring_ear_a and the b rows exist in s6_spec.yaml). X2-3 reads the c set. Critical-path R16 (frame from the on-hand 30-6060) is departed by Design Note 37 C4: the columns are bought steel tube (P2Y NOTE 2, M5). `icd.column_foot_moment` and `icd.coaxiality_chain` name members this pick replaced: R2-16g, R2-16h.

### R2-5 Drill weight and stall-fault path, ratings

Path (Quinn R9, configuration (A); N4 answered): no drill-to-ring bearing; drill mesh, stub shafts and bronze bushings carry W_drill (S6-4, 44 links, pass); iris pinions, iris mesh and race carry the stall-down fault (S6-5, 42 links, pass) (MEASURED, s6_checks_r5.json).

Loads (MEASURED, s6_summary_r5 `s6_pinion_forces`, `s6_race_fault`):

| Member | Case | Load |
|---|---|---|
| Drill pinion mesh | static, 35.16 kg | vertical 114.97 N, axial thrust 19.16, cone normal 116.56, tangential 21.76 at the 10 N m cap |
| Drill pinion bushings | static | inner 232.3 N, outer 117.4 N |
| Iris pinion mesh | stall-down, mu 0.15 / 0.20 | vertical 527.70 / 451.59 N; axial thrust 87.95 / 75.26 |
| Iris pinion bushings | stall-down | inner 1066.4 / 912.6 N; outer 538.7 / 461.0 N |
| Race | stall-down | 1583.10 / 1354.76 N (3 F_stall + ring-side weight 36.17 kg) |

Ratings (DERIVED unless tagged):

1. Race. Quinn: 0.581 at 997.7 N (DECLARED). Load ratio 1583.10 / 997.7 = 1.5867.
   - Premise P1, 0.581 is a Hertz contact-stress ratio (stress ∝ F^(1/3)): 0.581 x 1.5867^(1/3) = **0.678** (mu 0.15); 0.643 at 1354.76 N.
   - Premise P2, 0.581 is a load ratio against a static rating: 0.581 x 1.5867 = **0.922**; 0.789 at 1354.76 N.
   - Both below 1.0. P2 leaves 8 percent. Quinn states the basis (B5-4 (a)).
   - Governing ASSUMED value: **0.922 (P2)** until Quinn states the basis; 0.678 reported beside it (P2L FIX 2). Neither premise reproduces 0.581: per-ball Hertz at 13.48 N (uniform over 74 balls) gives p0 about 950 MPa, which needs an allowable of about 1640 MPa; an ISO 76 thrust rating for 74 x Ø12.7 (about 2.6 MN) makes any 1 kN ratio negligible (Loftsman P2L section 4, DERIVED there). B5-4 (a) asks for the quantity, the allowable and the ball-load distribution.
2. Iris inner bushing. 1066.4 N on 12 x 10 = 120 mm2 = **8.89 MPa** (7.61 at mu 0.20). Allowable not on file. ASSUMED catalogue class: oil-impregnated sintered bronze (SAE 841 class) 14 MPa static, ratio 0.64; cast bronze (C93200 class) 27.6 MPa, ratio 0.32. The fault is static (motors stalled), so PV does not apply. Drill pinion running: 232.3 / 120 = 1.94 MPa at 0.113 m/s (180 rpm on D12), PV 0.219 MPa m/s.
3. Stub shafts D12 (overlay `pinion.stub_shaft_d`, ASSUMED). Overhang from the pitch load at u 153.20 to the inner bushing at 183.83 = 30.63 mm (MEASURED radii). Iris, stall-down mu 0.15: M = 527.70 x 30.63 = 16163 N mm, σ = 32 M / (π 12³) = **95.3 MPa** (81.5 at mu 0.20). Drill, static: 3522 N mm, 20.8 MPa. Shaft material not on file.
4. Mesh. No tooth rating on file. The iris mesh sees 1.587 x Quinn's fault load; Quinn's 12.1 verdict "weight, drive and iris hold pass on every member" was at 997.7 N (DECLARED). Quinn re-checks (B5-4 (d)).
5. Drill weight: 3 x 114.97 = 344.92 N = 35.16 kg x 9.81 (DERIVED). Quinn's 330.5 N excludes the 1.47 kg of race inserts (33.69 kg x 9.81 = 330.5, DERIVED).
6. Undesigned links in both loops (P2Y FIX 3). The weight (S6-4), stall-down (S6-5), torque (S6-3) and lateral (S6-7) chains pass `drill_head|drill_tube`, "declared: no joint on file (A11)", and the barrel-socket face, "barrel end on the socket floor if it bottoms; else bond shear (Quinn asked)" (s6_spec.yaml `chains:`, MEASURED). In the stall-down fault the joint carries between 1583.10 N (the race load, S6 r5 `s6_race_fault`) and 1928.02 N (the kept-part load, S3 r12 `kept_axial`); no record splits the drill-side weight below the race. In the weight loop it carries the drill weight below it, at most 344.92 N (S6-4). The joint form and owner are batch 4 B4-2 (open, Quinn and Sean); no rating is possible before it.
7. Bushings and stubs with the thrust couple (P2L section 5, NOTE): the S6 r5 figures take the vertical mesh force alone and are upper bounds; with the axial thrust at the pinion mean pitch radius the iris inner bushing is 991.6 N, 8.26 MPa and the iris stub 82.0 MPa at mu 0.15 (DERIVED there).

Options raised: (a) accept the path (configuration (A), answered) with the ratings reported and Quinn's re-check in batch 5 (F2-8, manager section 4); (b) a stall current cap that lowers the iris-path fault (Quinn 12.1 H12 current cap and stall stop; B2-7 "or a current limit"); **reopens Design Note 37 addendum 1A** (P2Y FIX 6). At a 0.45 N m descent cap the race load falls to 921.24 + 354.78 = 1276.02 N at mu 0.15 (DERIVED: ring-side weight 1583.10 - 1228.32 = 354.78 N).

### R2-6 Screw size and vendor length (consolidated; vendor open)

Pick: Tr14x3 single start, d3 10.5, d2 12.5, lead 3 (Design Note 37 addendum 2E; T8, TR10, Tr12x3 superseded). S3 r12 `pcr_margin`, floating K 0.7, L 870.00, P_cr 3175.6 N, per screw (MEASURED): static 13.62, capture_lift 11.88, retract_bind 9.53, static_lateral 6.24, stall_up 10.34, all at or above SF 3; S3-2 pass 6.245. n_crit fixed-pinned 2577 rpm, 5.15 x the 500 rpm rapid (MEASURED). Drawn bar 911.00; L_min 885.00 (889.55 with the shoulder-screw head 4.55); 1135.00 / 1139.55 for the 1 m class (MEASURED). Vendor and bar length: Sean, not available, due STOP S2-A (Design Note 45 item 6); bar 911.00 as drawn. Quinn has not seen Tr14x3 (B2-9 asked Tr12x3): B5-5.

### R2-7 Motors against stock

Need (S3 r12, S6 r5): six NEMA 17 (three lift, three iris), three NEMA 23 (drill). On hand: at least six and at least three (Sean, Design Note 45, DECLARED). X2-4 count condition met.

Class and model:
- Lift NEMA 17: about 0.6 N m holding (Design Note 37 C2, ASSUMED); model not available (Sean, due STOP S2-A). Correction 9: if the on-hand units are the B2-2 0.45 N m class, the capture lift (0.481 N m at mu 0.20) exceeds holding by 6.9 percent and the static hold uses 93.3 percent.
- Iris NEMA 17: Quinn H4 class (DECLARED); T12a-16 running load open (B5-1 (a)).
- NEMA 23: driver cap 1.24 A for 10 N m at the core (DN23-c answered); S6 r5 `s6_iris_torque`: 0.590 N m needed per NEMA 23 against 0.556 to hold the drill against the rod hold 10.62 N m, 6 percent short (MEASURED, "for Quinn"): B5-1 (b).

Options raised: on-hand stock as counted, model named by Sean (Design Note 45). The brake NEMA 17 is R2-11 B (reopens Design Note 31 M2); it is not repeated here (P2Y FIX 6). Quinn: B5-1 (class and the iris running load; the on-hand class is unconfirmed, Correction 9).

### R2-8 Lift speed, feed and pull-out (Q8)

Data (S3 r12 `lift_pullout`, `lift_torque`, MEASURED): loaded lift 7.5 mm/s = 150 rpm; capture-lift torque 0.392 / 0.481 N m per screw (mu 0.15 / 0.20); required pull-out 0.481 N m, 80.2 percent of 0.6; empty-ring rapid 25 mm/s = 500 rpm needs 0.342 / 0.420 N m (57 / 70 percent). Curve: not supplied (Design Note 45 item 6; 0.6 N m stays ASSUMED).

Needed to close: the named NEMA 17's pull-out torque at 150 rpm and at 500 rpm, at the supply voltage and driver current to be used. Pass condition at 7.5 mm/s: pull-out ≥ 0.481 N m times a margin Sean sets (no margin on file). The 500 rpm point is the tighter one: the Designer recorded pull-out at 500 rpm as "commonly 40 to 60 percent of holding" (step1.5_designer_params_review.md section 5, ASSUMED), 0.24 to 0.36 N m on a 0.6 N m motor, below the 0.420 N m the rapid needs at mu 0.20 (DERIVED). On that premise the rapid does not run with W on board.

Feed: the cut case is retired (Design Note 37 A3, precast cores); feed during capture is the loaded lift descent. Descent needs 0.114 / 0.187 N m with W, 0.130 / 0.215 N m with W and the 10.4 kg core, to drive the self-locking lead down (DERIVED: T = F (d2 / 2) tan(phi_n - lambda), F = W / 3 or (W + 102.02) / 3 in N, W 699.70 N (71.33 kg), core 102.02 N (10.4 kg), mu 0.15 / 0.20 ASSUMED; Loftsman P2L-R NOTE 2).

Options raised: (a) 7.5 mm/s loaded, rapid as ASSUMED, fixed when the curve is read (Design Note 37 addendum "Slow rapid, curve later"); (b) rapid 25 mm/s with W on board (Design Note 31, B2-5, ASSUMED): **reopens the Design Note 37 addendum after P2f** ("Slow rapid, curve later") (P2Y FIX 6). Speed change opens nothing a record detects (Correction 8); adding `liftmotor.pullout_torque_loaded` makes S3 print a margin (S3 re-run, values only). The curve read must include descent pull-out at the capped current if R2-10 D is picked: descent with W and the core needs 0.130 / 0.215 N m; on the Designer's ASSUMED 40 to 60 percent at 500 rpm, 0.45 N m gives 0.18 to 0.27 N m, which brackets 0.215 (P2Y 2.3 item 4). Quinn: B5-1 (motor class). Batch 2 B2-5 (rapid) is Sean's row, answered by the addendum (Correction 15).

### R2-9 F_bind (ruled at STOP S2-0)

300 N kept (Design Note 45 item 6, DECLARED Sean). Retract-with-bind margin 9.53 at K 0.7 (S3 r12, MEASURED). No option open. Batch 2 B2-3 (bind force) is Sean's row, answered by the same ruling (Correction 15). U15 carried a jam-force limit (`upper.raise_fuse` 300 N, "jam force on the core at most 150 N"); the powered lift meets a bound cutter on retract with its full stall-up force (749.99 to 921.24 N, S3 r12). The replacing limit is unnamed: R2-16i.

### R2-10 Descent end

Drawn: one pad at theta 176, r 200 to 215, width 40, on a steel flat bar 40 x 20 arm and cleat on member a (theta 150), arm 10 below rail a (S1 r14, S2 r14, S6 r5; Design Note 27 "keep one pad", Design Note 37 C3 and addenda "Designer sets azimuth + arm", "Accept 176"; overlay `frame_upper.stop_pad_*`, `descent_arm_*`, ASSUMED). Params `upper.metal_stop`: "rated 1000 N axial; the nut is never a stop" (DECLARED, gate B5).

Options raised (with source):
- **A. Keep one pad, re-rate to the stall-down fault** (detail 2 "hard stop kept ... rating against 3 F_stall + W"; Quinn feasibility "replace the rating with the 933 N stall fault"; drawn).
- **B. Three pads** (Designer 1.2 (a) Correction 6; declined by Sean, Design Note 27; listed because the one-pad moment is now quantified; reopening is Sean's call).
- **C. Limits in place of the stop: per-screw lower limit switches and per-screw homing** (detail 2; N7).
- **D. Descent current cap** (B2-7 "or a current limit"; Quinn 12.1 H12 current cap and stall stop; the 0.45 N m value exists for homing, Design Note 37 1A). Combines with A, B or C. **Reopens Design Note 37 addendum 1A** ("lift drivers at full current for travel and the rapid") (P2Y FIX 6).

Rating at 3 F_stall + W (DERIVED):

| Quantity | T 0.6, mu 0.15 | T 0.6, mu 0.20 | T 0.45 (D), mu 0.15 | T 0.45 (D), mu 0.20 |
|---|---|---|---|---|
| Landing force R = 3 F_stall + W | 1928.02 N | 1699.68 N | 1620.94 N | 1449.69 N |
| Against `upper.metal_stop` 1000 N | 1.93 x | 1.70 x | 1.62 x | 1.45 x |
| Pad bearing on the ring, 15 x 40 = 600 mm2 (ring r 130 to 230 covers r 200 to 215) | 3.21 MPa | 2.83 MPa | 2.70 MPa | 2.42 MPa |
| Moment about the axis, R x 0.2075 | **400.06 N m** | 352.68 N m | 336.34 N m | 300.81 N m |
| Arm, cleat (Designer R3 at 1927.77 N, scaled) | 48.8, 86.3 MPa (2.72 on S235) | 43.0, 76.1 | 41.0, 72.6 | 36.7, 64.9 |

Where the moment goes. Premises: rigid ring, W on the axis, pad force at r 207.5, three nuts at r 205 as the only other vertical supports, carriages vertical-free.
- Carriages and rails: 0. Carriages slide vertically and take tangential force through the radial ear flexures (S6 r5 `s6_reaction_torque` basis, DECLARED); they carry no vertical force and no moment about a horizontal axis by design.
- Member a (P2Y FIX 1 (c)): the pad force enters member a off its axis. Pad mid-point (r 207.5, theta 176) to the member a centre (`frame_upper.radius` 274, `jackscrew.angle[1]` 150, MEASURED overlay): 126.2 mm. Moment on member a, its weld and its 4 x M8 foot plate from the pad force alone (upper bound): 243.3 N m at 1928.02 N, 214.5 at 1699.68, 204.6 at 1620.94 (D), 183.0 at 1449.69 (DERIVED, calc.py). Anchor a bears on member a (bracket_anchor_a), so the screw a reaction enters the same member: stopped drivers, net 185.3 / 164.0 / 156.6 / 140.7 N m at the member a foot; driven-case split not computed (Loftsman P2L-R NOTE 1; arithmetic step2_engineer_fixes_b.md section 2). No record carries it; the only foot-moment value on file is `icd.column_foot_moment` 100 N m for the retired slot-line column (ASSUMED; R2-16g). The cleat weld and the column section under the 168.7 N m cleat torsion are not on file (P2L section 3).
- Nuts, **stopped-driver case** (P2Y FIX 1 (b)): all three motors stopped at the instant of contact and the self-locking lead holding each nut (statically determinate, three equations, three nut forces; positive = nut pushes the ring down). A driven landing does not reach this state: a driven nut pushes down at most F_stall, and screw b's negative force is a pull up against its own drive.

| Case | Screw a (150) | Screw b (30) | Screw c (270) | F_stall per screw |
|---|---|---|---|---|
| T 0.6, mu 0.15 | +1578.79 N | -669.15 N | +318.69 N | 409.44 N |
| T 0.6, mu 0.20 | +1364.19 | -617.53 | +253.32 | 333.33 |
| T 0.45, mu 0.15 | +1290.18 | -599.72 | +230.78 | 307.08 |
| T 0.45, mu 0.20 | +1129.24 | -561.01 | +181.76 | 250.00 |

  Row T 0.45, mu 0.20 added (P2L FIX 1; calc.py reproduces all four rows, screw c at T 0.6, mu 0.15 reads 318.68 unrounded).

  Screw a: 1578.79 N tension below the nut, 3.86 x its stall share; 18.2 MPa on the d3 10.5 root (86.59 mm2); nut flank 2.68 MPa on 589 mm2 (Designer R4 area); anchor pair a axial 1578.79 N (rating not on file). Screw b: 669.15 N compression on the 40.84 mm segment below the nut at capture_end (S3 r12 `tension_segment`, MEASURED); no buckling concern on that length.
- With the motors still driving (over-run fault, driven landing): screw b must hold the ring up against its own drive direction, which a driven motor does not do. With motor a stalled at the pad and motors b and c stepping on, the ring turns about the pad-to-nut-a line until motors b and c stall, each nut then pushing down at F_stall. Binding couple about that line, M_ov = F_stall (336.71 + 265.95) + W x 200.89, W 699.70 N (71.33 kg) (distances in mm from the line to nut b, nut c and the axis; Loftsman P2L-R NOTE 2): **387.3 N m** (T 0.6, mu 0.15), 341.4 (mu 0.20), 325.6 / 291.2 at T 0.45 (Loftsman P2L section 2, DERIVED; calc.py reproduces). The W term alone is 140.6 N m, so a current cap removes at most 16 percent. The floating nut tilts past its 0.05 axial play (0.09 deg on PCD 32) and the three screws bend: elastic root stress 1136 MPa at 0.61 deg; the three d3 10.5 roots hold M_ov plastically only at sigma_y at or above 669 MPa (T 0.6) or 563 MPa (T 0.45); screw material is not on file. Geometric bound: housing b on anchor block b after 10.84 of descent, 1.84 deg. **The screws yield before the geometric bound; no designed member carries the couple, with or without D.** Under B the over-run reaction centroid sits on the axis and M_ov falls to about 0 with all three pads bearing.
- Closure condition of each option (P2Y FIX 1 (a)):
  - A and A + D close the landing loop only if all three drivers stop at contact. Means that make the stopped premise true: a pad contact switch that cuts all three drivers, or per-driver stall detection that stops the other two when one stalls. Without either, an over-run is a driven landing and the loop is unclosed (screw yield is the failure mode). A firmware step-count soft limit above contact makes the pad an over-run device only; an over-run past it is again a driven landing.
  - B closes by geometry: each screw drives its side to its own pad and the stall reacts near its own member, centroid on the axis.
  - C: no pad; an over-run past capture_end meets the collet nut collar after `stop.g_stop` 25 (ASSEMBLY.md feature row "nut collar top | cutter lowest point ... the metal stop bears, not the nut"); the core top is 192.34 below the bore ceiling at capture_end (800 - 607.66, DERIVED P2Y). The first contact is the collet nut, against the DECLARED half of `upper.metal_stop`, "the nut is never a stop" (P2Y FIX 1 (d)).
- Landing loop for the 2.R chain (P2Y FIX 1 (c)): under B (Rec.), one closed loop per pad, ring, pad k, post, arm, cleat, member k, bracket_anchor_k, anchor k, screw k, nut k, ring, for k = a, b, c; under A, ring, pad, post, arm, cleat, member a, bracket_anchor_a, anchor a, screw a, nut a, ring, parallels through b and c (P2Y-R FIX A). `descent_arm`, `descent_stop_post`, `descent_stop` carry `chain: []` (s6_spec.yaml l.2519, 2536, 2551, P2Y MEASURED); S6-5 is the cutter-obstruction loop.

Hard stop against limits:

| | A one pad | B three pads | C limits, no stop | D cap (with A, B or C) |
|---|---|---|---|---|
| What stops an over-run | pad, mechanical; closes only with the drivers stopped at contact | pads, mechanical; closes by geometry | switch and firmware; on failure the collet nut collar after 25 mm (against "the nut is never a stop"), then the kept parts (R2-13) | lowers force only |
| Force | 1928.02 N on one pad | 1928.02 N shared; centroid on the axis | 1928.02 N into the collet nut and kept parts on failure | 1620.94 N at T 0.45 |
| Off-axis moment | 400.06 N m stopped; 387.3 N m binding couple driven (screws yield); 243.3 N m into member a, pad force alone (185.3 N m net with anchor a, stopped) | about 0 about the axis with all three in contact; about 81.1 N m into each member, pad force alone (R2-16g) | 0 | 336.34 N m stopped, 325.6 N m driven, with A |
| Every capture ends on contact (Correction 5) | yes unless a step-count soft limit ends the move above it | same | n/a | bounds the contact force |
| Drawn change | none | two arms, cleats, pads on members b, c | pad, arm, post removed; three lower switches added | none (firmware); new key read by S3 |
| `upper.metal_stop` | REWRITE to the re-rated text | REWRITE | RETIRE, replacing function named; Quinn consulted | REWRITE carries the cap |
| Quinn | B5-2 (a) | B5-2 (b) | B5-2 (c), waits on Quinn | B5-2 (d), B5-8 |

### R2-11 Power-off hold, visible state, homing interlock

Drawn: self-locking Tr14x3 lead (Design Note 31 M2; Design Note 37 2E; overlay `hold.device`). Back-drive (S3 r12 `backdrive`, MEASURED): lambda 4.37 deg; phi_n 8.83 deg at mu 0.15, 11.70 deg at mu 0.20; back-drive efficiency -1.021 / -1.684. Self-locks for mu ≥ tan(lambda) cos 15 = **0.0738** (DERIVED); the ASSUMED mu range sits 2.03 to 2.71 x above it. Friction is unmeasured (ASSUMED, no source). The parked load: W 71.32 kg at 1860.34 z_S, drill to 1019.84 z_S (operator table, S1 r14).

Options raised:
- **A. Self-locking lead only** (drawn; B2-8 working value "no visible state").
- **B. Brake on each lift NEMA 17** (overlay `hold.device` option; detail 2). **Reopens Design Note 31 M2** (hold device = self-locking lead, "Adopt all four") (P2Y FIX 6). Holds independent of mu. Three brake motors bought (B2-2 "no brake"); `liftmotor.length` likely grows (read by S1, S2, S3, S6).
- **C. Park pin with visible state** (params `upper.park_lock` "metal pin latch above the working range, visible locked flag", ASSUMED, flagged; detail 2; N7 "park pin flag"). Positive mechanical; drawn member on ring and frame; W rises by the ring-side hardware.
- **D. Enable lamp** (N7 "park pin flag or enable lamp"). Shows driver state, holds nothing.
- Homing interlock (T2-c, operator table l.223, N7 "interlock on homing"): no form raised beyond "interlock". Homing moves the ring up at most 2 to the switch and 5 to the top stop from park (overlay `liftsync.lever_free_gap`, `top_stop_overtravel`, ASSUMED); the hazard under the parked ring is descent. Pin C carries the interlock naturally: the pin-in switch inhibits up and down motion. Up must be inhibited too: a homing move with the pin engaged drives the ring into the pin at the stall-up band 749.99 to 921.24 N (S3 r12, MEASURED) (P2Y 2.3 item 2). `upper.park_lock` carries "visible locked flag"; under A and B nothing replaces the visibility (R2-16b).

### R2-12 Bolt-down or footprint

Data (S1 r14 mass report, MEASURED): mass 170.77 kg (155.17 at park); COM 1203.6 / 1146.0 / 874.5 / 1270.7 z_S; tip force at COM 423 / 444 / 582 / 364 N; at the frame top 243 / 243 / 243 / 221 N (load, start, capture_end, park); lever 304 (`icd.footprint_y` / 2). R1 "stands on the floor, free-standing" (DECLARED, critical path). Old `icd.tipover_statement`: 158 N at COM, bolt-down required with the cutter above z 400 (ASSUMED).

Restoring moment m g x 0.304 (DERIVED): 509.3 N m (load, start, capture_end), 462.8 N m (park).

100 N at the tip (Correction 1: internal; external bound only), tip z_S 1019.84 / 894.84 / 244.84 / 1019.84 (DERIVED from tip z_A + 60):

| Pose | Overturning 100 N x z_tip | Restoring | Ratio | Tip force at tip height |
|---|---|---|---|---|
| load | 102.0 N m | 509.3 | 4.99 | 499 N |
| start | 89.5 | 509.3 | 5.69 | 569 N |
| capture_end | 24.5 | 509.3 | 20.8 | 2080 N |
| park | 102.0 | 462.8 | 4.54 | 454 N |

Least external horizontal force to tip: 221 N at the frame top, park (MEASURED). No design push value is on file.

Options raised: (a) free-standing on the footprint (R1; SE-12 "footprint"); (b) bolt-down (old `icd.tipover_statement`; SE-12); (c) a wider footprint (detail 2 "footprint"; S2 reports the footprint open). (b) conflicts with R1 unless Sean waives it. Quinn N10 (feet) moves the lever and every z_S height.

### R2-13 Base carries the stall-down reaction (N5)

Kept parts (collet with core seat, receiver, base plate) see 3 F_stall + W = 1699.68 to 1928.02 N in a cutter obstruction (S3 r12 `kept_axial`; S4 r6 `kept_axial`; loop S6-5, MEASURED); carrier annulus 12.21 MPa if all of it bears on r 50.00 to 50.50 (S4 r6 `seat_bearing`, DERIVED there). Options raised (batch 1 N5, B2-7): accept with no rating check (ASSUMED); name a rating check; require a current limit (R2-10 D; **reopens Design Note 37 addendum 1A**, P2Y-R FIX 6). Quinn owns the kept parts: row OWNED by Quinn, due Step 3 (detail 2 permits); B5-8 re-states B2-7 at Tr14x3.

### R2-14 Stabilizer hanger, designed form, W

Drawn stand-in: hexapod, six 42.4 x 4 steel struts, drop 722, top nodes r 235, bottom nodes r 140, strut 750.47 long; struts-only 28.72 N/µm, six-DOF 28.37, Loftsman geometry 13.0, against 22.5 (Quinn, roller to ring); strut mass 17.06 kg in W 71.32 (S6 r5 `s6_hanger_stiffness`, `s6_W`, MEASURED; Design Note 37 A12, B3). Struts-only 28.72 leaves the rest of the chain (nodes, pins, rollers, ring lobe) 103.9 N/µm in series (DERIVED: 1 / (1/22.5 - 1/28.72)). The Loftsman's 13.0 on his geometry fails 22.5.

Options raised:

| Option | Source | Stiffness | Hanger mass | W | Notes |
|---|---|---|---|---|---|
| A. Hexapod as drawn, designed | Design Note 37 B3 | 28.72 struts only (DERIVED) | 17.06 kg | 71.32 kg | gate at 22.5 per A12; joints uncounted |
| B. Hexapod Ø48.3 x 4 | Designer 1.5 (a) section 4 "next step" | 33.13 on the drawn geometry (DERIVED; Designer 29.3 on his) | 19.68 kg | 73.95 kg | leaves 70.1 N/µm for the rest |
| C. Cylindrical steel skirt, r 125 | Designer 1.5 (a) section 4 | 22.5 (Designer, bending only, DERIVED there) | about 12 kg | about 66.27 kg | closes the barrel from view and access; blocks the roller setting task |
| D. Three plain cantilevers | Systems Engineer 1.5 (a) finding 7 | I about 5.0e6 mm4 each | over 50 kg | over 104.27 kg | 100 x 100 x 8 box |
| E. Ask Quinn whether the 100 N case survives precast cores | Designer G6 | target re-set | — | — | Design Note 37 A8 kept the case |

W effects (DERIVED; T 0.6; lift torques from the S3 r12 per-N slope):

| W | 3 F_stall + W (mu 0.15 / 0.20) | capture-lift torque mu 0.20 | percent of 0.6 |
|---|---|---|---|
| 71.32 (A) | 1928.02 / 1699.68 N | 0.481 N m | 80.2 |
| 73.95 (B) | 1953.73 / 1725.39 | 0.496 | 82.7 |
| 66.27 (C) | 1878.41 / 1650.07 | 0.451 | 75.2 |
| 104.27 (D) | 2251.19 / 2022.85 | 0.675 | 112.5 (fails holding) |

### R2-15 Guards and operator

Items and the options raised, one item per line (P2Y FIX 8):
- R2-15a Gear guard and interlock (operator table l.222): drill bevel r 168.58 and six pinions turning at 1.09 to 1.27 m z_S at capture_end (operator table, DECLARED). No form raised. A guard on the ring is moving mass (W, step (i)).
- R2-15b Coupling guard (Design Notes 13 S3-r7): 12 mm bare shaft under each coupling; couplings at 1013.5 to 1033.5 z_S, r 195.5 to 214.5 (operator table). No form raised. Fixed part, outside W.
- R2-15c Strike hazard (T2-d, S2-e, Design Note 27 O1-B): NEMA 23 at theta 90 over the stance at 1887.7 to 1944.9 z_S, head strike above about 1.85 m operator height (operator table). Option raised and taken: O1-B (keep the 60 deg pinion phase, guard at Step 2). No guard form raised.
- R2-15d Loading aid (T2-d): 15.6 kg core (20.8 kg 1 m class). Option on file: core strap 80 kg with rigid side handle at r 250 (params `strap.*`, ASSUMED, U14).
- R2-15e Hoist for drill install (operator table l.225): 35.16 kg lifted through the frame top 2097.40 z_S, tie-ring opening D400. No hoist form raised. A hoist eye on the box ring adds a vertical case (35.16 kg drill plus hoist) to a member sized for the 100 N lateral restraint (P2Y 2.3 item 6).
- R2-15f End-of-cut sight (T2-a, F6): options raised: sight window, camera, end-of-cut by the descent stop with an indicator (Design Notes 25 T2-a); picked: camera on the stabilizer ring (Design Note 37 A13; S6 r5 `s6_f6`). The camera is moving mass not in W_kg.

Premises any guard form proposed at 2.R meets (P2Y 2.3 item 6, operator table): removable for "Install or remove the drill" (boxes slide in radially, carriers set straight down past the struts at 3.11 plan clearance); clear of the roller-setting sightline "rollers through the hanger struts"; outside the strut sweep (struts to lift motors 14.30, S6 r5 `s6_clearances`); mass in W_kg if ring-mounted.

### R2-16 Statuses set at Step 2 (proposed, for the 4a list; executed at 4c after Quinn's review)

One item per line (P2Y FIX 8). Rows d to i and the texts of b, m, n, o changed at the fix pass (P2Y FIX 5).

| Key or line | Current | Proposed disposition | Replacing function or new text | Depends on |
|---|---|---|---|---|
| R2-16a `upper.metal_stop` | DECLARED "rated 1000 N axial; the nut is never a stop" | REWRITE (R2-10 A, B, D) or RETIRE (C) | B (D5 Rec.): "three metal descent pads, one each on members a, b, c at azimuths set at 2.R, each rated between 642.67 N (F_stall + W / 3, all three bearing under drive) and 1928.02 N (3 F_stall + W, one pad bearing first) (Tr14x3, T 0.6), rating set at 2.R; the nut is never a stop" (P2Y-R FIX A). A (alternative): "one metal descent pad on member a at theta 176, rated to the stall-down fault 3 F_stall + W 1928.02 N (Tr14x3, T 0.6); the nut is never a stop"; C: retired, replaced by per-screw lower limits and firmware travel limits; under C `stop.g_stop` and `icd.stop_height` lose the member that enforces them (A2b) | R2-10; B5-2 |
| R2-16b `upper.park_lock` | ASSUMED flagged "metal pin latch above the working range (above start_z 800), visible locked flag" | RETIRE (R2-11 A, B, D) or REWRITE (C) | A, B: "power-off hold by the self-locking Tr14x3 lead (S3 r12 backdrive)" (B: plus brakes); the visible locked flag is recorded as dropped by Sean's ruling. D: hold by the lead, visibility by the enable lamp (driver state, holds nothing). C: pin at park 959.84 z_A tip with the visible flag (start z now 834.84, the "800" text is stale) | R2-11; B5-3 |
| R2-16c `strap.rating`, `strap.handle_radial` | ASSUMED, U14 core strap | KEEP pending R2-15 loading aid; RETIRE if Sean picks another aid | core strap as the loading aid for 15.6 / 20.8 kg cores; test_A1e re-checked against the parked ring | R2-15d (Correction 11) |
| R2-16d `stop.rated_load` | 1000 N, "equals loads.axial_design" (params l.424; source key retired by Design Note 37 A3; critical-path R14 retired with it, M5) | REWRITE with R2-16a, or RETIRE under C | A, D: the R2-16a rating (1928.02 N at T 0.6; 1620.94 N under D); B: the R2-16a per-pad rating set at 2.R; C: retired with `upper.metal_stop` | R2-10; B5-2 |
| R2-16e `icd.stop_rating` | 1000 N, "equals stop.rated_load" (params l.180) | follows R2-16d | equals `stop.rated_load` | R2-16d |
| R2-16f ASSEMBLY.md l.116 ICD row "stop rating 1000 N" | 1000 N | follows R2-16d | the R2-16d value | R2-16d; N8 |
| R2-16g `icd.column_foot_moment` | 100 N m, "column foot on the frame slot lines" (params l.414 to 449, ASSUMED) | REWRITE | the steel-tube column foot moment from the R2-10 pick (P2Y-R FIX A; Loftsman P2L-R NOTE 1). B (D5 Rec.): about 81.1 N m into each of members a, b, c in a driven landing with all three pads bearing, 642.67 N x 126.2 mm (DERIVED; offset ASSUMED at the A-geometry value until the pad azimuths are set), pad force alone; 64.8 N m with the anchor reaction at F_stall at that offset; 68.2 N m under B + D; with the drivers stopped at contact the per-pad split is indeterminate by three and the per-pad value is a premise; symmetry zeroes the moment about the ring axis only. A (alternative): 243.3 N m into member a at 1928.02 N, pad force alone (upper bound); 185.3 N m net with the screw a anchor reaction, stopped drivers; driven-case split not computed; A + D 204.6 / 156.6 N m. C: no pad load | R2-10; R2-4 |
| R2-16h `icd.coaxiality_chain` entries 0.283 (column foot), 0.15 (carriage guide) | name the slot-line column and carriage guide R2-4 replaced; basis (a) "0.0498 against 0.047" | REWRITE | replacing function R2-4: rails on steel-tube columns in the box tie ring; coaxiality carrier stabilizer ring and rollers, basis (a) 0.0498 against 0.047 reported (S6 r5 `s6_coax_a`), basis (b) 0.570 | R2-4; B5-7 |
| R2-16i U15 jam-force limit (`upper.raise_fuse` 300 N, "jam force on the core at most 150 N") | carried by the manual raise ASSEMBLY.md l.111 | REWRITE or record as dropped | the powered lift meets a bound cutter on retract with its full stall-up force, 749.99 to 921.24 N (S3 r12); replacing function for Sean: a retract current limit (caps travel current, **reopens Design Note 37 addendum 1A**, P2Y-R FIX 6), or F_bind 300 N as the design bind (R2-9) with the jam limit recorded as dropped | R2-9; R2-1 |
| R2-16j `icd.torque_reaction` | ASSUMED "not carried by the base" | REWRITE (detail 4a) | "carried by the base: drill torque reacts through the carriages, rails, steel-tube columns, base frame, base plate, receiver, collet and core (S6-3, S6 r5)" | none |
| R2-16k `icd.tipover_statement` | ASSUMED "158 N at COM ... bolt-down required with cutter above z = 400 mm" | REWRITE | "unbolted tip force at COM 364 to 582 N over lever 304, 221 to 243 N at the frame top (S1 r14 mass report); " + R2-12 ruling | R2-12 |
| R2-16l ASSEMBLY.md l.103 last sentence | "Hard stop means the metal descent stop owned by the upper assembly." | REWRITE (A, B) or RETIRE (C) | per R2-10 | R2-10; N8 |
| R2-16m ASSEMBLY.md l.109 Descent | "1000 N path is cutter, carriage, metal stop, columns, frame. It never enters the nut, holder, collet, receiver or base plate. Drill torque is not carried by the base." | REWRITE | "Stall-down fault 3 F_stall + W up to 1928.02 N (Tr14x3, T 0.6). Obstruction loop (S6-5): ring, support boxes, iris pinions, iris mesh, race, drill flange, back cap, barrel, drill head, cutter, core, collet core seat, receiver, base plate; members a and b stand on the base plate, member c on the base frame; brackets, anchors, screws in tension, nuts, ring (S3 kept_axial, S6-5). Descent-end loop (R2-10), per pick: B (D5 Rec.), one closed loop per pad: ring, pad k, post, arm, cleat, member k, bracket_anchor_k, anchor k, screw k, nut k, ring, for k = a, b, c. A (alternative): ring, pad, post, arm, cleat, member a, bracket_anchor_a, anchor a, screw a, nut a, ring, parallels through b and c. C: no descent-end loop; an over-run ends on the collet nut collar, then the obstruction loop. D: the loop of the option it joins, at 1620.94 N. Drill torque is carried by the base through the carriages, rails and columns (S6-3)." Under configuration (A) the N5 chain runs ring, boxes, iris pinions, iris mesh, race; Design Notes 1 and 16 still name the drill-to-ring bearing (P2Y NOTE 3) | R2-10; N5, N8 |
| R2-16n ASSEMBLY.md l.111 Manual raise | U15 hoist, cross member | RETIRE | superseded (Design Note 2: `hoist.*`, `upper.manual_raise`); the lift function passes to the powered lift; its jam-force limit does not (R2-16i) | N8; R2-16i |
| R2-16o ASSEMBLY.md l.112 Column feet | "stand on the frame slot lines ... never on the base plate" | REWRITE | steel-tube columns on moment-fixed welded foot plates, 4 x M8 into the base frame (overlay `frame_upper.member_material`); members a and b on the base plate, member c on the base frame (S6-5 face records); foot moment per R2-16g | N8; R2-16g |

### R2-17 Carried small items

One item per line (P2Y FIX 8).

| Item | Status | Proposed owner and step |
|---|---|---|
| R2-17a T2-b, LF1.1-11 (descent post against block a) | closed by hand on S1 r14 / S6 r5: post at t 90.96 +- 20 against anchor block a at t +- 21 leaves 49.96 in t; `s6_clearances` arm to bracket_anchor_a 10.00, pad to housing a 46.62 (Loftsman P2L section 8) | closed (Loftsman P2L) |
| R2-17b LF1.3-12 (anchor faces against a bearing drawn solid) | drawing note | 2.R if S3 opens, else Step 4c |
| R2-17c T2-e (zero margins are identities) | open by nature | The Engineer, step (i) on any edit (2.R) |
| R2-17d Nut mass 0.14 kg | overlay `jackscrew.nut_mass` 0.05 (ASSUMED, "no source"); W +0.27 kg to 71.60, stall-down 1930.67 N (DERIVED) | 2.R if opened, else Step 4c; Tr14x3 vendor mass from Sean supersedes 0.14 |
| R2-17e Design Notes 38 R1, 39, 43 drawing NOTEs | carried | fold into any 2.R revision of the sketch, else Step 4c (STOP S2-0 item 4 A) |
| R2-17f KRE32 stud sheet (`stabilizer.stud_d` "confirm at Step 2") | unmapped until now | The Designer, at 2.R if S6 opens, else Step 4c |
| R2-17g S4 r6 stale item text (Correction 10) | spec literals | 2.R if S4 opens, else Step 4c |
| R2-17h Batch 2 B2-6 drill-to-ring bearing mass (1.5 kg) | withdrawn: configuration (A) has no drill-to-ring bearing; the other B2-6 masses stay Sean's row | batch 5 header (withdrawal) |
| R2-17i `--stale` blind spots (Corrections 7, 8) | harness | 2.R first harness edit (with `K4NP_EXEMPT`, Design Note 44 D2), else 1.6 step 0 |
| R2-17j Stale overlay source texts (P2L FIX 3; values unchanged): `frame_upper.descent_arm_thickness` "1928.01" (live 1928.02, arm.py 1927.77); `frame_upper.stop_pad_r_in` "15 clear of the nut housing (r 185)" (housings now at r 205, OD 50, r 180 to 230; clearance is angular, pad to housing a 46.62); `frame_upper.stop_pad_r_out` "ring.od / 2 210 + 5" (`ring.od` has NO ROLE; ring base r 230); `jackscrew.lead`, `jackscrew.starts` "Tr12x3 single start" (Tr14x3, 2E; lead 3 unchanged); `jackscrew.length` "L_min 885.84 at anchor_z 265" (anchor_z 975.5 since the ring shift; value stands) | source texts | The Engineer, at 2.R if S1, S3 or S6 opens, else Step 4c |

## 3 Step (i) table

Keys from each record's `keys_read` (MEASURED). "Opens" means a new revision where drawn geometry moves, else a re-run of the record (reported values only). W changes open S1 and S2 by hand (Correction 7) and S4 through `kept_axial` (S4 deps read `s3_spec.yaml`).

| Row, option | Keys an accepted spec reads that move | Members added or changed | W change | Opens |
|---|---|---|---|---|
| R2-1 (i) home with no core aboard | none (firmware sequence) | none | 0 | none |
| R2-1 (ii) reopen 1A, homing at full current | `liftmotor.stall_torque_up` (S3, S6) | none | 0 | S3, S6 re-run (stall_up case, S6-6 loads) |
| R2-5 (a) | none | none | 0 | none |
| R2-5 (b) / R2-10 D cap (reopens Design Note 37 addendum 1A) | new key (descent torque cap) read by the S3 load table | none | 0 | S3, S6, S4 re-run (reported) |
| R2-6 vendor length ≠ 911.00 | `jackscrew.length` (S1, S3, S6), bar rows | screw bar | 0 | S1, S2, S3, S6 if L or anchor heights move; none if the bar is cut to 911.00 |
| R2-7 model ≠ 0.6 N m | `liftmotor.holding_torque` (S3, S6), `liftmotor.length`, `body` (S1, S2, S3, S6) | lift motors if the frame differs | 0 | S3, S6 (loads); S1, S2 if the body differs |
| R2-8 curve read | new `liftmotor.pullout_torque_loaded` (S3 spec text) | none | 0 | S3 re-run |
| R2-10 A | none now; `upper.metal_stop` text at 4c (S1, S2, S6 read it); landing-loop chain added to S6 (P2Y FIX 1 (c)); pad switch or stall-detect keys if picked | none, or one pad switch | 0 | S6 (chain red-first); S1, S2, S6 re-run at 4c |
| R2-10 B | `frame_upper.stop_pad_count` (S2, S6), `stop_pad_theta` and `stop_pad_*` (S1, S2, S3, S6) | two pads, arms, cleats | 0 | S1, S2, S3, S6 |
| R2-10 C | `stop_pad_*`, `descent_arm_*` void (S1, S2, S3, S6); new lower-switch keys (S3) | pad, arm, post removed; three switches | 0 | S1, S2, S3, S6 |
| R2-11 A, D | none | none | 0 | none |
| R2-11 B | `liftmotor.length` (S1, S2, S3, S6) | brake motors | 0 (fixed) | S1, S2, S3, S6 |
| R2-11 C | new pin keys; ring-side mass in W_kg | pin, latch, flag on ring and frame | + pin hardware | S1, S2, S3, S4, S6 |
| R2-12 (a), (b) | none (`icd.tipover_statement` text at 4c) | floor anchors (b), no spec reads them | 0 | none |
| R2-12 (c) | `icd.footprint_x`, `footprint_y` (S1, S2, S3, S4), `base.*` (S2, S3, S4, S6) | base plate and frame | 0 | S1, S2, S3, S4, S6 |
| R2-14 A | none (gate predicate added to S6 per A12; `stand_in_owner` removed) | none | 0 | S6 (red-first of the gate) |
| R2-14 B | `hanger.strut_od` (S2, S3, S6), `hanger.mass` (S3, S6) | struts | +2.62 kg | S1, S2, S3, S4, S6 |
| R2-14 C, D | all `hanger.*` rows (S2, S3, S6) | new form | -5.06 / +33 kg or more | S1, S2, S3, S4, S6 |
| R2-15 gear guard on the ring | new keys; ring-side mass | guard | + guard mass | S1, S2, S3, S4, S6 |
| R2-15 coupling guard | new keys near `liftmotor.coupling_*` (S3) | guard sleeves | 0 (fixed) | S3 (S1, S2 if drawn) |
| R2-15 camera | ring-side mass if counted | camera on the stabilizer ring | + camera | S1, S2, S3, S4, S6 if counted in W_kg |
| R2-15 hoist on the frame | new frame keys | davit or eye on the box ring | 0 | S1, S2, S6 (none if a shop hoist) |
| R2-17 nut mass 0.14 | `jackscrew.nut_mass` (S3, S6) | none | +0.27 kg | S1, S2, S3, S4, S6 re-run |

Sketches touched by any option: S1, S2, S3, S4, S6.

## 4 Quinn-dependent rows

Under STOP S2-0 item 3 A each row proceeds on the ASSUMED value.

| Row | Batch item | ASSUMED value | What changes on a different answer |
|---|---|---|---|
| R2-5 | B5-4; batch 4 B4-2 (cutter-to-barrel joint) | race 0.922 (P2, governing; 0.678 P1 reported); bushing 8.89 MPa against 14 to 27.6 MPa ASSUMED; stub 95.3 MPa; joint as declared in 12.1, no rating | A failed rating moves Quinn's 12.1 race, bushing or stub parts, or forces a descent cap (R2-10 D); the joint form sets the one undesigned link of the stall-down and weight loops |
| R2-4 | B5-7 | basis (a) reported | A gated basis (a) adds an S6 predicate at the designed-hanger revision |
| R2-6 | B5-5 | Tr14x3 | An objection reopens Design Note 37 2E and the A8 lateral case (S3-2 static_lateral 2.71 at Tr12x3) |
| R2-7 | B5-1 | NEMA 17 about 0.6 N m x 6 (class on hand unconfirmed, Correction 9), NEMA 23 x 3 at the H11 cap | Another iris class moves the S6 iris pinion row and `s6_iris_torque`; a raised NEMA 23 cap moves the driver setting only |
| R2-8 | B5-1 | lift NEMA 17 about 0.6 N m, pull-out curve not read | Another lift class moves `lift_pullout` margins and the rapid rule (D4) |
| R2-10 | B5-2 (gate B5); B4-4 | Sean's STOP S2-A pick (STOP S2-0 item 3 A); until then the drawn state, one pad, nothing retires | Three pads or limits open S1, S2, S3, S6 (2.R); limits retire `upper.metal_stop` and change S6-5's end link |
| R2-11 | B5-3 (re-asks B2-8) | self-locking lead | A required positive latch adds a pin on the ring (W, 2.R) |
| R2-12 | batch 1 N10 | datum A 60, no feet | Feet change the tip lever and every z_S height (S1 to S6) |
| R2-13 | B5-8 (re-states B2-7), batch 1 N5 | accept with no rating check; OWNED by Quinn, due Step 3 | A rating check adds a Step 3 or 4a item; a current limit is R2-10 D |
| R2-14 | B5-6, B5-7 | Sean's designed hanger at 22.5 N/µm; basis (a) reported | A failed 12.1a re-run reopens R2-14 and S6; a gated basis (a) adds an S6 predicate |
| R2-16 | batch 1 N8, N9 | statuses land in ASSEMBLY.md and params at 4c | Another ICD authority moves where the statuses land |

No Quinn dependency: R2-2, R2-3, R2-9, R2-15, R2-17. R2-1 waits on Quinn only for the iris open or close sense (Quinn note 7, spider owned by the other developer).

Batch 2 rows owned by Sean, not Quinn (Correction 15; P2Y FIX 7): R2-9 / B2-3 bind force (answered, Design Note 45 item 6, 300 N); R2-6 / B2-4 buckling SF (answered, Design Note 31, SF 3); R2-8 / B2-5 rapid (answered by the Design Note 37 addendum after P2f, "Slow rapid, curve later"; the curve stays open, D3, D4); R2-17h / B2-6 masses (drill-to-ring bearing mass withdrawn, configuration (A)).

## 5 Batch 5

Path: `research/sean/cr_scratch/step1_quinn_batch5.md` (draft, unsent; Sean sends at STOP S2-A). Supersedes batch 1 N7 and N5, batch 2 B2-7, B2-8, B2-9. Every load in it is stated at W 71.33 kg with its slope per kg of W (P2Y FIX 4).

| ID | Item |
|---|---|
| B5-1 | Motors: on-hand class unconfirmed; T12a-16 iris NEMA 17 running load on the 0.6 N m class; NEMA 23 hold 0.590 against 0.556 N m |
| B5-2 | Descent stop under gate B5: kept and re-rated, three pads, limits, descent cap; one-pad moment 400.06 N m in the stopped-driver case, 387.3 N m binding couple under drive; ASSUMED value Sean's S2-A pick |
| B5-3 | Hold visibility on Tr14x3 (B2-8 re-asked) |
| B5-4 | Race basis (0.922 governing, 0.678 reported; quantity, allowable and ball-load distribution asked), iris bushing grade at 8.89 MPa, stub shaft 95.3 MPa, iris mesh at 1.587 x |
| B5-5 | Tr14x3 in place of Tr12x3 (B2-9) |
| B5-6 | Hanger re-run of the 12.1a fit and T12a-4 / -11 / -18 on the designed hanger |
| B5-7 | Basis (a) 0.0498 against 0.047: reported or gated |
| B5-8 | N5 at Tr14x3, 1699.68 to 1928.02 N (B2-7 re-stated; added: B2-7 carries a superseded load) |

## 6 Decisions for Sean

Consolidated rows R2-1 to R2-4 and R2-6's screw size, and R2-9 (F_bind 300 N, Design Note 45), need no decision, apart from the R2-1 homing capacity (D13).

One W for all rows (P2Y FIX 4). D6 C, D9 B, D10 A and D12 A move W (pin hardware, +2.62 kg, guards and camera, +0.27 kg); every value in this section and in batch 5 is at W 71.33 kg. Either Sean fixes those rows first at STOP S2-A and the W-dependent rows (R2-5, R2-7, R2-8, R2-10, R2-13; B5-2, B5-4, B5-8) are regenerated at the new W before batch 5 goes, or batch 5 goes with each value and its slope per kg of W: 9.81 N per kg on 3 F_stall + W and the kept load; 9.81 N per kg of ring-side mass on the race; 2.036 N m per kg on the pad moment about the axis; 1.238 N m per kg into member a; 4.79 / 5.89 mN m per kg on the static lift torque at mu 0.15 / 0.20 (DERIVED, calc.py). Batch 5 carries the slopes.

**D1. R2-5 Ratings of the weight and stall path.** Race 0.678 (contact-stress premise) or 0.922 (load premise) at 1583.10 N; iris inner bushing 8.89 MPa, allowable not on file; stub shaft 95.3 MPa.
- A. Accept the path (configuration (A)) with the ratings reported, race 0.922 governing (P2, 8 percent left) until Quinn states the basis; Quinn re-checks in B5-4; the cutter-to-barrel joint (B4-2) is the one undesigned link. **Rec.** Cost: none now. Step (i): none.
- B. Accept, and add a descent current cap (R2-10 D) to lower the race load to 1276.02 N. **Reopens Design Note 37 addendum 1A** (P2Y-R FIX 6). Cost: one firmware setting and a key. Step (i): S3, S6, S4 re-run.
- Quinn: B5-4.

**D2. R2-6 Vendor and bar length** (Sean's input, due today).
- A. Name the vendor and buy length; the bar is cut to 911.00. **Rec.** Step (i): none.
- B. A stock length that moves L or the anchor heights. Step (i): S1, S2, S3, S6.
- Quinn: B5-5 (Tr14x3).

**D3. R2-7 NEMA 17 model** (Sean's input, due today).
- A. Name the on-hand model with holding torque and pull-out curve. **Rec.** If it is the B2-2 0.45 N m class, the capture lift needs 106.9 percent of holding at mu 0.20: buy three lift motors of about 0.6 N m. Step (i): S3, S6 (and S1, S2 if the frame length differs).
- B. Keep 0.6 N m ASSUMED, owner Sean, due 2.R or Step 3. Cost: X2-4 passes on counts while the class stays unverified.
- Quinn: B5-1.

**D4. R2-8 Lift speed and pull-out.**
- A. Keep 7.5 mm/s loaded ASSUMED; Sean reads the curve at 150 and 500 rpm with D3; the rapid runs only with the ring unloaded until the 500 rpm pull-out is shown ≥ 0.420 N m. **Rec.** Cost: slower empty-ring moves if the curve is short. Step (i): S3 re-run when the curve enters.
- B. Keep 25 mm/s rapid with W on board (Design Note 31). **Reopens the Design Note 37 addendum after P2f.** Cost: on the Designer's ASSUMED 40 to 60 percent pull-out at 500 rpm it stalls.
- Quinn: none.

**D5. R2-10 Descent end.** One pad at 1928.02 N gives 400.06 N m with all drivers stopped at contact (1578.79 N in screw a; member a 243.3 N m pad force alone, 185.3 N m net with anchor a). Under continued drive the binding couple about the pad-to-nut-a line is 387.3 N m (325.6 N m at the 0.45 cap); the three Tr14x3 roots carry it only at sigma_y at or above 669 MPa (563 at T 0.45), and the geometric bound (1.84 deg, housing b on block b) is reached after the screws yield (Loftsman P2L, DERIVED). The landing loop has no check.
- A. Keep one pad, re-rate to 1928.02 N. Closes only if all three drivers stop at contact: pad contact switch or per-driver stall detection; with a firmware soft limit above contact the pad is the over-run device and screw yield is the over-run failure mode, accepted by Sean or not. Cost: none drawn (one switch if picked); member a carries 243.3 N m pad force alone (185.3 N m net with anchor a, stopped). Step (i): S6 (landing-loop chain); none drawn.
- B. Three pads. Closes by geometry; over-run couple about 0. Cost: two arms, cleats and pads; pad azimuths to be set on the rails and box ring (the Designer's 1.2 proposal predates them, P2Y NOTE 4). **Reopens Design Note 27.** Step (i): S1, S2, S3, S6.
- C. Limits in place of the stop. Cost: three switches; an over-run on a failed switch lands on the collet nut collar after 25 mm, against "the nut is never a stop", then the kept parts (R2-13). Step (i): S1, S2, S3, S6; Quinn must consent to the retirement.
- D. Add a descent current cap at 0.45 N m to A, B or C: 1620.94 N, 336.34 N m stopped, 325.6 N m driven; descent needs 0.114 to 0.215 N m. **Reopens Design Note 37 addendum 1A.** Cost: one key, firmware.
- **Rec.: B** (P2L FIX 1, by the D5 rule "B if the Loftsman finds the tilt unbounded": the tilt is bounded only by screw yield), with the landing-loop chain (ring, pad, post, arm, cleat, member, bracket_anchor, anchor, screw, nut, ring, per pad) added to S6 at 2.R. A + D stays an option only with a stop-at-contact means or with screw yield accepted as the over-run failure mode: Sean's call. Quinn: B5-2.

**D6. R2-11 Hold and interlock.** Self-locks above mu 0.0738, 2.03 x margin at the low ASSUMED mu; friction unmeasured.
- A. Self-locking lead only. Cost: none; hold state not visible.
- B. Brakes on the three lift NEMA 17. **Reopens Design Note 31 M2.** Cost: three brake motors; S1, S2, S3, S6 if longer.
- C. Park pin with visible flag and a pin-in switch that inhibits up and down motion (homing interlock). **Rec.** Cost: pin, latch, flag, switch; W rises slightly. Step (i): S1, S2, S3, S4, S6 (2.R).
- D. Self-locking lead plus enable lamp and a driver-disable interlock. Cost: electrical only. Step (i): none.
- Quinn: B5-3.

**D7. R2-12 Bolt-down or footprint.** Least tip force 221 N at the frame top (park); the 100 N tip load and the 10 N m torque are internal.
- A. Free-standing per R1 on the 644 x 608 footprint, tip forces recorded in `icd.tipover_statement`. **Rec.** Cost: none. Step (i): none.
- B. Bolt-down. Cost: floor anchors; waives R1.
- C. Wider footprint. Cost: base redesign. Step (i): S1, S2, S3, S4, S6.
- Quinn: N10.

**D8. R2-13 N5.**
- A. OWNED by Quinn, due Step 3; B5-8 sent. **Rec.** Step (i): none.
- B. Sean accepts provisionally at 1928.02 N with no rating check. Cost: a kept-part rating left unasked.
- Quinn: B5-8.

**D9. R2-14 Designed hanger.**
- A. Hexapod as drawn, made the designed hanger; S6 gates 22.5 on struts only (28.72) at 2.R; Quinn re-runs. Cost: 0 kg; 103.9 N/µm needed from joints and rollers. Step (i): S6.
- B. Hexapod Ø48.3 x 4: 33.13 N/µm, +2.62 kg, W 73.95, capture lift 82.7 percent of 0.6. **Rec.** (margin for joints, 70.1 N/µm). Step (i): S1, S2, S3, S4, S6.
- C. Skirt, about 12 kg, W 66.27. Cost: barrel hidden, roller setting blocked. Step (i): S1, S2, S3, S4, S6.
- D. Cantilevers, over 50 kg, W over 104 kg: capture lift exceeds holding. Not recommended.
- E. Hold A and ask Quinn whether the 100 N case survives (G6).
- Quinn: B5-6, B5-7.

**D10. R2-15 Guards and operator.** No form raised for the gear guard, coupling guard, strike guard or hoist.
- A. The Designer proposes forms with masses at 2.R (gear guard with interlock, coupling sleeves, NEMA 23 pad, hoist eye on the box ring or a shop hoist); camera mass entered in W_kg; core strap kept as the loading aid. **Rec.** Step (i): S1, S2, S3, S4, S6 for ring-mounted items.
- B. Record owners only (The Designer, Step 4c or Step 7 CAD). Cost: S5 maps no guard members; W excludes guard and camera.
- Quinn: none.

**D11. R2-16 Statuses.**
- A. Adopt the section 2 R2-16 dispositions for the 4a list, each conditional on D5, D6, D7, D10; nothing executes before Quinn's review. **Rec.** Step (i): S1, S2, S6 re-run at 4c (`upper.metal_stop` text).
- Quinn: N8, N9.

**D12. R2-17 Carried items.**
- A. Owners and steps as the R2-17 table; nut mass 0.14 and the `--stale` blind-spot fixes go into 2.R's first harness and overlay edit. **Rec.** Step (i): nut mass moves W by +0.27 kg (S1, S2, S3, S4, S6 re-run).
- B. All to Step 4c. Cost: W stays 0.27 kg low in every record through S5.
- Quinn: none.

**D13. R2-1 Homing capacity at the 0.45 N m cap** (P2Y FIX 2). With a captured core the homing lift needs 0.392 / 0.481 N m per screw (87.0 / 106.9 percent of the cap at mu 0.15 / 0.20, static); every return to park re-homes and the return after a capture carries the core.
- (i) Home only with no core aboard (firmware sequence: the core comes off at park before the re-home). Cost: one sequence rule. Step (i): none.
- (ii) Reopen Design Note 37 addendum 1A: home at full current; stall_up at T 0.6 is 7.76 against SF 3 on Tr14x3 (DERIVED). **Reopens Design Note 37 1A.** Step (i): S3, S6 re-run.
- No Rec.: the pick is Sean's. Quinn: none.

## 7 Gameplan lines to change

1. Echo Site Registry, row "Footprint **644 x 608 mm** (open)", status cell.
Old:
```
S2 r5 reported (MEASURED): drawn parts x -322.00 to 322.00, y -304.00 to 304.00 (the plate); parts above the plate x -278.27 to 278.27, y -304.00 to 218.00; members a, b 43.73 inside the plate x edge, member c in the -Y notch
```
New:
```
S2 r14 reported (MEASURED): drawn parts x -322.00 to 322.00, y -310.00 to 333.83; parts above the plate x -310.09 to 310.00, y -310.00 to 333.83 (past the plate y edges at 304); members a, b 43.73 inside the plate x edge, member c 0.00 to the plate y edge -304
```

2. Detail 1 common, operator-task table, row "Load a core under the parked ring held by the power-off hold", hazard cell.
Old:
```
ring assembly W 49.90 kg (67 to 70 kg with the hanger) at 1860.34 z_S
```
New:
```
ring assembly W 71.32 kg (50.10 without the stabilizer and hanger; S6 r5 s6_W) at 1860.34 z_S
```

3. Detail 1 common, operator-task table, row "Stand and watch during a cut", sightline cell.
Old:
```
axis limit 1.12 m at start, 0.47 m at capture_end; rim 1.37 / 0.72 m (section 6)
```
New:
```
axis limit 1.09 m at start, 0.44 m at capture_end; rim 1.22 / 0.57 m (S6 r5 s6_f6)
```

4. Detail 2, descent-end row (l.453). Superseded by step2_engineer_fixes.md item 1.
Old:
```
and the off-axis moment of the one pad at theta 176, Design Notes 27, 37)
```
New:
```
and the off-axis moment of the one pad at theta 176 (400.06 N m at the pad mid-radius 207.5, DERIVED) with the landing loop ring, pad, arm, cleat, member a, base frame, which no check asserts (S6-5 is the cutter-obstruction loop), Design Notes 27, 37)
```

5. Detail 4a, "Keys with a fixed disposition" bullet (l.494).
Old:
```
the strap keys follow the Step 2 power-off hold row
```
New:
```
the strap keys follow the Step 2 guards and operator row R2-15 (loading aid: `strap.*` is the U14 core strap and side handle)
```

6. Open Questions, row N7, status cell.
Old:
```
self-locking Tr12x3 lead (back-drive efficiency -0.70 to -1.25, DERIVED, friction ASSUMED), Tr14x3 from Design Note 37 addendum 2E (lambda 4.37 deg against phi_n 8.83 to 11.70 deg, still self-locking)
```
New:
```
self-locking lead, Tr14x3 since Design Note 37 addendum 2E (lambda 4.37 deg against phi_n 8.83 to 11.70 deg; back-drive efficiency -1.021 / -1.684, S3 r12 backdrive, DERIVED, friction ASSUMED; self-locking for mu above 0.0738)
```

7. Open Questions, row DN23-a.
Old:
```
| DN23-a | NEMA 17 count on hand | Open. Need at Step 1.5 close: six NEMA 17 (three lift motors, three iris pinions) and three NEMA 23 (drill pinions), S6 r5 and S3 r12 as accepted; X2-4 counts both NEMA 17 roles | Sean (owns the motors), Step 2 |
```
New:
```
| DN23-a | NEMA 17 count on hand | Counts answered 2026-12-03 (Design Note 45 item 6): at least six NEMA 17 and three NEMA 23 on hand against the need of six (three lift, three iris) and three (drill), S3 r12 and S6 r5; model and pull-out curve not available (batch 2 B2-2 still reads 0.45 N m against the 0.6 N m class of Design Note 37 C2) | Sean (owns the motors), STOP S2-A |
```
