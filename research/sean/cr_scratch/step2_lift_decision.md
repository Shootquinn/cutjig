# Step 2 lift decision record (The Engineer, spawn P3, 2026-12-03)

Rows R2-1 to R2-17 from Sean's rulings at STOP S2-0 (Design Note 45) and STOP S2-A (Design Note 46), with the picks consolidated from Design Notes 13, 27, 31, 37 and 43. Accepted state: S1 r14, S2 r14, S3 r12, S4 r6, S6 r5. Every number in section 1 is in section 2 (accepted record field, checked by X2-6) or in section 3 table 3.2 (declared or derived, with source and premise). Tags: MEASURED (record field), DERIVED (arithmetic, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p3\calc.py`, log calc.log), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value). The DV-n references point to table 3.2.

## 1 Decision table

| ID | Item | Options | Choice | Reason | Sketch revision | Check ID or source | Owner | Due | Quinn |
|---|---|---|---|---|---|---|---|---|---|
| R2-1 | Sync method, step-loss handling, homing capacity, top stop, firmware direction | belt link (Design Note 23 sync line; declined, Design Note 31); one controller with a home switch per screw; homing (i) with no core aboard, (ii) reopen Design Note 37 addendum 1A at full current | one controller, three drivers, home switch per screw at park; no belt. Step loss: open loop in travel; every return to park re-homes each screw on its own switch and re-levels the ring. Homing approach to the top stop at the 0.45 N m cap, with no core aboard: the core comes off at park before the re-home (D13 (i)). Designed top stop 5.0 mm above park. Firmware: drill set dz +28.00, w_p / w_g -6.00; iris set dz -28.00, w_p / w_g +6.00; one step direction for all three lift screws | Consolidated: Design Note 31 M2 "Adopt all four", Design Notes 13 S3-r7, drawn S3 r12 (Design Notes 13 S3-r12, Design Note 43); top stop Design Note 37 A10 (S6-6). Ruled: D13 (i), Design Note 46; Design Note 37 addendum 1A stands. Empty-ring homing at mu 0.20 needs 0.420 N m against the 0.45 N m cap (S3 RPT lift_torque); at the picks' W 0.437 N m, 97.1 percent of the cap (DV-7) | S3 r12, S6 r5 | X2-2 (S3 sync_callout, liftsync.method); S6-6; S3 RPT lift_torque; S6 RPT s6_spin | | | no (iris open or close sense: spider, other developer, Quinn note 7) |
| R2-2 | Anchoring and top guide | fixed anchor pair; floating anchor | fixed anchor: two angular-contact bearings back-to-back in a 42 mm square block, bolted cover, KM 0 locknut, journal on the screw end; top guide one radial bearing, journal axially free; K 0.7 credited on L 870.00 mm | Consolidated: Design Note 31 M2 "Adopt all four", Design Notes 13 S3-r7, S3-r12, Design Note 43. S3-2 pass, least margin 6.245 against SF 3; anchor-pair rating not on file (catalogue class ASSUMED, overlay jackscrew.anchor_bearing) | S3 r12 | S3-2; S6-6 | | | no |
| R2-3 | Nut mounting and its K | rigid nut (K 0.5, L 815.84 mm, P_cr 7077.9 N, reported); floating nut | floating brass flange nut on three shoulder screws (overlay ring.nut_mounting, jackscrew.nut_*), K 0.7, P_cr 3175.6 N per screw | Consolidated: Design Note 31 M2, Design Note 37 addendum 2E, Design Notes 13 S3-r7, S3-r12, Design Note 43; S3 RPT pcr_margin | S3 r12 | S3-2; S3 RPT pcr_margin | | | no |
| R2-4 | Ring guidance: anti-rotation, lateral guide, coaxiality carrier, torque reaction (R13) | Design Notes 27 guide rods (superseded); fixed rods; three rods; tied 30-6060 tops; paired 30-6060; rails on tied members (Design Note 37 B2) | HGR15 rail rail_c and HGH15CA carriage carriage_c on ring ear ring_ear_c, one set per column; rails on steel-tube columns with the tops welded into the S355 box tie ring; coaxiality by the stabilizer ring and rollers | Consolidated: Design Note 37 B2 "Rails on tied members", addenda "Steel tube + tie plate" and "Adopt box ring"; drawn S6 r5, S1 r14, S2 r14 (Design Notes 13 S6-r5, S1-r14, S2-r14; Design Note 43); N2. The a and b sets follow by the S6 symmetry premise (SYM). S6-8 lateral term 0.2632 mm against 0.30; coaxiality basis (a) 0.0498 against 0.047, reported (DECLARED Quinn R10). Critical-path R16 departed: the columns are bought steel tube (Design Note 37 C4) | S6 r5, S1 r14, S2 r14 | X2-3; S6-3, S6-7, S6-8; S6 RPT s6_coax_a | | | yes (B5-7) |
| R2-5 | Drill weight and stall-fault path, ratings | (a) accept the configuration (A) path with the ratings reported; (b) add a descent current cap (reopens Design Note 37 addendum 1A) | A: drill mesh, stub shafts and bronze bushings carry the drill weight; iris pinions, iris mesh and race carry the stall-down fault; no drill-to-ring bearing. Race rating 0.922 (load-ratio reading) governs until Quinn states his basis, 0.678 (contact-stress reading) reported; bushings and stub shafts reported, no rating; the cutter-to-outer-barrel joint is the one undesigned link (batch 4 B4-2) | D1, Design Note 46; Quinn 12.1 R9 configuration (A), N4 answered. Race 1583.10 N against Quinn's 997.7 N fault at worst 0.581 (DECLARED); iris inner bushing 1066.4 N, 8.89 MPa; iris pinion vertical 527.70 N; drill pinion vertical 114.97 N (S6 RPT s6_race_fault, s6_pinion_forces). Ratings DERIVED, Loftsman P2L section 4 (DV-5); at the picks' W race 0.938 (DV-5) | S6 r5, S3 r12 | S6-4, S6-5; S6 RPT s6_race_fault, s6_pinion_forces | Quinn (race basis, bushing grade, stub material, mesh) | Step 3 (batch 5 B5-4 answer) | yes (B5-4; B4-2) |
| R2-6 | Screw size | T8; TR10; Tr12x3; Tr14x3 | Tr14x3, single start, d3 10.5 mm, lead 3 mm | Consolidated: Design Note 37 addendum 2E (T8, TR10 and the STOP S3-A screw superseded); Design Notes 13 S3-r12, Design Note 43. S3-2 floating per-screw margins static 13.62, capture lift 11.88, retract with bind 9.53, static lateral 6.24, stall up 10.34 against SF 3 (S3 RPT pcr_margin); at the picks' W least 6.13 (DV-9) | S3 r12 | X2-1; S3-2; S3 RPT pcr_margin | | | yes (B5-5) |
| R2-6a | Vendor and bar length | name the vendor, bar cut to the drawn length; a stock length that moves L or the anchor heights | bar 911.00 mm as drawn, ASSUMED; vendor not named | D2 "Keep ASSUMED, due 2.R", Design Note 46; S3 RPT L_min 885.00 mm, drawn bar 911.00 mm; batch 2 B2-1 is Sean's row | S3 r12 | S3 RPT L_min | Sean | 2.R | no |
| R2-7 | Motors against stock (counts) | on-hand stock as counted; shortfall plan | on hand at least NEMA 17 x 6 and NEMA 23 x 3, against six NEMA 17 (three lift, three iris) and three NEMA 23 (drill) | Design Note 45 item 6 (DECLARED Sean: "Enough: 6 and 3+"); role rows liftmotor, motor17, motor23 in the S3 and S6 specs | S3 r12, S6 r5 | X2-4 | | | yes (B5-1) |
| R2-7a | Lift NEMA 17 class and model | name the on-hand model with holding torque and pull-out curve; keep the class ASSUMED | lift NEMA 17 at 0.6 N m holding, ASSUMED (Design Note 37 C2); model not named | D3 "Keep ASSUMED, due 2.R", Design Note 46. Class risk: batch 2 B2-2 (Sean's row) reads 0.45 N m; on that class the capture lift at mu 0.20 needs 0.481 N m, 106.9 percent of holding (DV-7); on 0.6 N m it is 80.2 percent (S3 RPT lift_pullout). NEMA 23 hold 0.590 against 0.556 N m, 6 percent short (S6 RPT s6_iris_torque, for Quinn) | S3 r12, S6 r5 | S3 RPT lift_torque, lift_pullout; S6 RPT s6_iris_torque | Sean | 2.R | yes (B5-1) |
| R2-8 | Lift speed, feed and pull-out (Q8) | (a) loaded lift 7.5 mm/s, curve later; (b) 25 mm/s rapid with W on board (reopens the Design Note 37 addendum after P2f) | A: loaded lift 7.5 mm/s (150 rpm); the 25 mm/s rapid runs only with the ring unloaded until the 500 rpm pull-out is shown at 0.420 N m or more; feed during capture is the loaded descent | D4, Design Note 46; Design Note 37 addendum after P2f. Required pull-out 0.481 N m, 80.2 percent of 0.6 N m; empty-ring rapid needs 0.420 N m at mu 0.20, 70 percent (S3 RPT lift_pullout). At the picks' W the empty-ring need is 0.437 N m (DV-7): the 0.420 threshold is stale at 2.R | S3 r12 | S3 RPT lift_pullout, lift_torque | Sean (pull-out at 150 and 500 rpm with the model, R2-7a) | 2.R | yes (B5-1) |
| R2-9 | F_bind | 300 N; another value | 300 N | Design Note 45 item 6 (DECLARED Sean, "Keep 300 N"); Design Note 31; batch 2 B2-3 answered; retract-with-bind margin 9.53 (S3 RPT pcr_margin) | S3 r12 | S3-2 | | | no |
| R2-10 | Descent end | A one pad re-rated; B three pads; C limits in place of the stop; D descent current cap with A, B or C (reopens Design Note 37 addendum 1A) | B: three descent pads, one on each of members a, b, c; the stop closes by geometry with the over-run reaction centroid on the axis; each pad rated to the stall-down fault 3 F_stall + W (1928.02 N if one pad bears first; per pad under drive DV-10); one landing-loop chain per pad added to S6: ring, pad k, post, arm, cleat, member k, bracket_anchor_k, anchor k, screw k, nut k, ring; pad azimuths set at 2.R; the nut is never a stop | D5, Design Note 46 (reopens Design Note 27 "keep one pad"). One drawn pad at theta 176 deg (stop_pad_count 1): 400.06 N m about the axis with the drivers stopped, 387.3 N m binding couple under drive, the screws yield before the geometric bound (Loftsman P2L section 2, DERIVED; DV-11). S3 RPT wob_max 1928.02 / 1699.68 N; no check asserts the landing loop (S6-5 is the cutter-obstruction loop) | S1 r14, S2 r14, S3 r12, S6 r5 | S3 RPT wob_max; S6-5; S6 landing-loop chains (red-first at 2.R) | The Designer (azimuths, arms, cleats, pad rating); The Engineer (chains) | 2.R | yes (B5-2) |
| R2-11 | Power-off hold, visible state, homing interlock | A self-locking lead only; B brake on each lift NEMA 17 (reopens Design Note 31 M2); C park pin with visible flag; D enable lamp | C: the self-locking Tr14x3 lead holds; a park pin with a visible locked flag locks the ring at park; a pin-in switch inhibits up and down motion (homing interlock) | D6, Design Note 46; params upper.park_lock (ASSUMED, flagged). S3 RPT backdrive: lead angle 4.37 deg against friction angle 8.83 to 11.70 deg, back-drive efficiency -1.021 / -1.684; self-locks for mu at or above 0.0738 (DV-12). Up is inhibited because a homing move into an engaged pin meets the stall-up band 749.99 to 921.24 N (S3 RPT wob_max) | S3 r12 | S3 RPT backdrive, wob_max | The Designer (pin, latch, flag, switch: form and mass) | 2.R | yes (B5-3) |
| R2-12 | Bolt-down or footprint | (a) free-standing; (b) bolt-down; (c) wider footprint | A: free-standing on the 644 x 608 mm footprint (R1); tip forces recorded in icd.tipover_statement (R2-16k) | D7, Design Note 46; R1 (DECLARED, critical path). Unbolted tip force at the COM 364 to 582 N, 221 to 243 N at the frame top (s1_mass_report_r14); the 100 N tip load and the 10 N m drill torque close inside the jig (option sheet Correction 1) | S1 r14, S2 r14 | S1 RPT tip_force; S2 RPT tip_force_footprint | | | no (batch 1 N10, feet) |
| R2-13 | Base carries the stall-down reaction (N5) | A owned by Quinn, due Step 3; B Sean accepts provisionally | B: accepted provisionally at 1928.02 N with no rating check; B5-8 goes to Quinn as a confirmation | D8, Design Note 46 (replaces Design Note 45 (3) for N5). Kept parts (collet with core seat, receiver, base plate) see 1928.02 / 1699.68 N (S3 RPT kept_axial; S4 RPT kept_axial); carrier annulus 12.21 MPa (S4 RPT seat_bearing); loop S6-5. At the picks' W 1956.38 N (DV-4) | S3 r12, S4 r6, S6 r5 | S6-5; S3 RPT kept_axial; S4 RPT kept_axial, seat_bearing | Quinn (confirmation, B5-8) | Step 3 | yes (B5-8) |
| R2-14 | Stabilizer hanger, designed form, W | A hexapod as drawn; B hexapod on 48.3 x 4 struts; C cylindrical skirt; D three cantilevers; E ask Quinn whether the 100 N case survives | B: hexapod, six steel struts 48.3 x 4 on the drawn geometry, the designed hanger; struts only 33.13 N/um against 22.5; strut mass 19.68 kg, W +2.62 kg (DV-2); the Design Note 37 A12 gate lands at this revision | D9, Design Note 46; Design Note 37 A12, B3. Stand-in 42.4 x 4: struts only 28.72 N/um, Loftsman geometry 13, strut mass 17.057 kg (S6 RPT s6_hanger_stiffness) | S6 r5 | S6 RPT s6_hanger_stiffness, s6_W; S6 hanger gate (red-first at 2.R) | The Engineer (gate); The Designer (joints, nodes) | 2.R | yes (B5-6, B5-7) |
| R2-15a | Gear guard and interlock (operator-task row) | form proposed at 2.R; owners only | The Designer proposes the form with its mass at 2.R; a ring-mounted guard enters W_kg | D10 A, Design Note 46; gameplan detail 1 operator-task table | S6 r5 | operator-task table | The Designer | 2.R | no |
| R2-15b | Coupling guard | form proposed at 2.R; owners only | guard sleeves on the bare shaft under each coupling, form at 2.R; fixed part, outside W | D10 A, Design Note 46; Design Notes 13 S3-r7 "coupling guard to Step 2" | S3 r12 | operator-task table | The Designer | 2.R | no |
| R2-15c | NEMA 23 strike hazard (T2-d, S2-e) | guard at 2.R; owners only | strike guard on the NEMA 23 at theta 90 over the stance, form at 2.R; ring-mounted, mass in W_kg | D10 A, Design Note 46; Design Note 27 O1-B (60 deg phase kept, guard at Step 2); S2 RPT s2_5b_strike_list | S2 r14 | S2 RPT s2_5b_strike_list | The Designer | 2.R | no |
| R2-15d | Loading aid (T2-d) | core strap with side handle (params strap.*, U14); another aid | core strap with rigid side handle kept as the loading aid | D10 A, Design Note 46 ("core strap kept as the loading aid"); option sheet Correction 11 | | params strap.* (ASSUMED, U14) | | | no |
| R2-15e | Hoist for drill install (operator-task row) | hoist eye on the box ring; shop hoist | form at 2.R: hoist eye on the box ring or a shop hoist; an eye adds a vertical case to the box ring | D10 A, Design Note 46; operator-task table | S6 r5 | operator-task table | The Designer | 2.R | no |
| R2-15f | End-of-cut sight (T2-a, F6) | sight window; camera; descent stop with an indicator | camera on the stabilizer ring (picked, Design Note 37 A13); camera mass enters W_kg at 2.R | D10 A, Design Note 46; Design Note 37 A13; S6 RPT s6_f6 | S6 r5 | S6 RPT s6_f6 | The Designer (camera mass) | 2.R | no |
| R2-16a | Status: upper.metal_stop (DECLARED, gate B5, "rated 1000 N axial; the nut is never a stop") | REWRITE (A, B, D); RETIRE (C) | REWRITE: "three metal descent pads, one each on members a, b, c at the azimuths set at 2.R, each rated to the stall-down fault, between F_stall + W / 3 (all three bearing under drive) and 3 F_stall + W (one pad bearing first) at the 2.R W, value set at 2.R; the nut is never a stop" | D11 A on D5 B, Design Note 46; Design Note 2 status set at Step 2; S1, S2, S6 read the key | S1 r14 | Design Note 2; Step 4 list | The Engineer (Step 4 list) | Step 4a; executed at 4c after Quinn's review | yes (B5-2; N8) |
| R2-16b | Status: upper.park_lock (ASSUMED, flagged) | RETIRE (A, B, D); REWRITE (C) | REWRITE: "metal park pin latching the ring at park, visible locked flag, pin-in switch inhibiting up and down lift motion (homing interlock); form and position per the 2.R revision"; the "above start_z 800" text is stale | D11 A on D6 C, Design Note 46; Design Note 2 | | Design Note 2; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (B5-3) |
| R2-16c | Status: strap.rating, strap.handle_radial (ASSUMED, U14) | KEEP; RETIRE | KEEP as the loading aid (R2-15d) | D11 A on D10 A, Design Note 46; Design Note 2 | | Design Note 2; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | no |
| R2-16d | Status: stop.rated_load (source loads.axial_design retired, Design Note 37 A3) | REWRITE; RETIRE (C) | REWRITE to the R2-16a per-pad rating set at 2.R | D11 A on D5 B; Design Note 37 A3; critical-path R14 retired with it | | Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (B5-2) |
| R2-16e | Status: icd.stop_rating ("equals stop.rated_load") | follows R2-16d | equals stop.rated_load | D11 A | | Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (N8) |
| R2-16f | Status: ASSEMBLY.md ICD row "stop rating" | follows R2-16d | the R2-16d value | D11 A | | Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (N8) |
| R2-16g | Status: icd.column_foot_moment (slot-line column, retired by R2-4) | REWRITE | REWRITE: foot moment of each steel-tube column from its pad force in a driven landing with all three pads bearing, pad force alone (DV-10), offset ASSUMED at the one-pad geometry until the azimuths are set; with the drivers stopped at contact the per-pad split is indeterminate by three | D11 A on D5 B, R2-4; P2Y-R FIX A; Loftsman P2L-R NOTE 1 | | Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | no |
| R2-16h | Status: icd.coaxiality_chain entries for the column foot and carriage guide (members R2-4 replaced) | REWRITE | REWRITE: replacing function R2-4, rails on steel-tube columns in the box tie ring; coaxiality carrier the stabilizer ring and rollers, basis (a) 0.0498 against 0.047 reported | D11 A; S6 RPT s6_coax_a | S6 r5 | S6 RPT s6_coax_a; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (B5-7) |
| R2-16i | Status: U15 jam-force limit (upper.raise_fuse, carried by the manual raise) | retract current limit (reopens Design Note 37 addendum 1A); F_bind as the design bind with the jam limit recorded as dropped | none ruled: the D11 A conditions (D5, D6, D7, D10) do not decide this item | The powered lift meets a bound cutter on retract with its full stall-up force, 749.99 to 921.24 N (S3 RPT wob_max) | S3 r12 | Step 4 list | Sean | Step 4a | no |
| R2-16j | Status: icd.torque_reaction (ASSUMED "not carried by the base") | REWRITE | REWRITE: "carried by the base: drill torque reacts through the carriages, rails, steel-tube columns, base frame, base plate, receiver, collet and core (S6-3)" | D11 A; S6-3 | S6 r5 | S6-3; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | no |
| R2-16k | Status: icd.tipover_statement (ASSUMED, bolt-down text) | REWRITE | REWRITE: "free-standing per R1 on the 644 x 608 footprint; unbolted tip force at the COM 364 to 582 N over lever 304, 221 to 243 N at the frame top (S1 mass report of the accepted revision)" | D11 A on D7 A, Design Note 46 | S1 r14 | S1 RPT tip_force; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | no |
| R2-16l | Status: ASSEMBLY.md Load path sentence "Hard stop means the metal descent stop owned by the upper assembly." | REWRITE (A, B); RETIRE (C) | REWRITE: "Hard stop means the three metal descent pads on the column members, owned by the upper assembly." | D11 A on D5 B | | Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (N8) |
| R2-16m | Status: ASSEMBLY.md Descent ("1000 N path ... never enters the nut ... Drill torque is not carried by the base") | REWRITE | REWRITE: stall-down fault 3 F_stall + W at the 2.R W; obstruction loop per S6-5 (ring, support boxes, iris pinions, iris mesh, race, drill flange, back cap, barrel, drill head, cutter, core, collet core seat, receiver, base plate; members a and b on the base plate, c on the base frame; brackets, anchors, screws in tension, nuts, ring); descent-end loop one per pad per R2-10 B; drill torque carried by the base through the carriages, rails and columns (S6-3) | D11 A on D5 B; S6-3, S6-5; option sheet R2-16m | S6 r5 | S6-3, S6-5; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (N5, N8) |
| R2-16n | Status: ASSEMBLY.md Manual raise (U15 hoist, cross member) | RETIRE | RETIRE: superseded (Design Note 2: hoist.*, upper.manual_raise); the lift function passes to the powered lift; its jam-force limit per R2-16i | D11 A; Design Note 2 | | Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (N8) |
| R2-16o | Status: ASSEMBLY.md Column feet ("stand on the frame slot lines ... never on the base plate") | REWRITE | REWRITE: steel-tube columns on moment-fixed welded foot plates into the base frame; members a and b on the base plate, member c on the base frame (S6-5 face records); foot moment per R2-16g | D11 A; S6 RPT s6_members_stock | S6 r5 | S6-5; Step 4 list | The Engineer (Step 4 list) | Step 4a; 4c | yes (N8) |
| R2-17a | T2-b, LF1.1-11 (descent post against anchor block a) | closed by hand; re-check | closed on S1 r14 and S6 r5: pad to housing a 46.62, descent arm to bracket_anchor_a 10.00 (S6 RPT s6_clearances); re-measured for the three pads at 2.R | D12 A, Design Note 46; Loftsman P2L section 8 | S1 r14, S6 r5 | S6 RPT s6_clearances | The Loftsman (2.R cross-review) | 2.R | no |
| R2-17b | LF1.3-12 (anchor faces against a bearing drawn solid) | drawing note | fold into the S3 revision at 2.R | D12 A, Design Note 46 | S3 r12 | drawing note | The Engineer | 2.R | no |
| R2-17c | T2-e (zero margins are identities) | open by nature | step (i) on every 2.R edit | D12 A, Design Note 46 | | step (i) | The Engineer | 2.R | no |
| R2-17d | Nut mass 0.14 kg per nut (overlay jackscrew.nut_mass 0.05 kg, "no source") | overlay at 2.R; Step 4c | overlay set to 0.14 kg in 2.R's first overlay edit; W +0.27 kg (DV-3); a Tr14x3 vendor mass from Sean supersedes it | D12 A, Design Note 46; Design Notes 13 S3-r7 | S3 r12 | S3 keys_read jackscrew.nut_mass | The Engineer | 2.R | no |
| R2-17e | Design Notes 38 R1, 39, 43 drawing NOTEs | fold into 2.R; Step 4c | fold into the 2.R revisions of S1, S2, S6 | D12 A, Design Note 46; STOP S2-0 item 4 A | S1 r14, S2 r14, S6 r5 | Design Note 43 | The Engineer | 2.R | no |
| R2-17f | KRE32 stud sheet (stabilizer.stud_d "confirm at Step 2") | confirm at 2.R; Step 4c | confirmed on the vendor sheet at the S6 revision | D12 A, Design Note 46 | S6 r5 | overlay stabilizer.stud_d | The Designer | 2.R | no |
| R2-17g | S4 stale reported-item text (kept_axial, seat_bearing spec literals) | 2.R if S4 opens; Step 4c | fixed at the S4 revision of 2.R (S4 opens, section 3) | D12 A, Design Note 46; option sheet Correction 10 | S4 r6 | s4_spec.yaml reported_items | The Engineer | 2.R | no |
| R2-17h | Batch 2 B2-6 drill-to-ring bearing mass | withdraw; keep | withdrawn in the batch 5 header (configuration (A) has no drill-to-ring bearing); the other B2-6 masses stay Sean's row | D12 A, Design Note 46 | | batch 5 header | Sean (other B2-6 masses) | Step 3 | no |
| R2-17i | --stale blind spots: W_kg keys outside S1 keys_read; lift speed keys outside S3 keys_read | 2.R first harness edit; 1.6 step 0 | in 2.R's first harness edit, with K4NP_EXEMPT emptied (Design Note 44 D2) | D12 A, Design Note 46; option sheet Corrections 7, 8 | S1 r14, S3 r12 | check_sketch.py --stale | The Engineer | 2.R | no |
| R2-17j | Stale overlay source texts (descent_arm_thickness, stop_pad_r_in, stop_pad_r_out, jackscrew.lead and starts, jackscrew.length) | 2.R; Step 4c | rewritten at 2.R with the S1, S3, S6 revisions | D12 A, Design Note 46; Loftsman P2L FIX 3 | S1 r14, S3 r12, S6 r5 | overlay source texts | The Engineer | 2.R | no |

## 2 Cited values

| Quantity | Value | Record | Field |
|---|---|---|---|
| Screw nominal and lead | 14, 3 | s3_checks_r12.json | keys_read.jackscrew.nominal.value, keys_read.jackscrew.lead.value |
| Root diameter d3 | 10.5 mm | s3_checks_r12.json | keys_read.jackscrew.root_diameter.value |
| Anchor block width | 42 mm | s3_checks_r12.json | keys_read.jackscrew.anchor_block_width.value |
| Buckling SF | 3 | s3_checks_r12.json | keys_read.jackscrew.buckling_sf.value |
| S3-2 least buckling margin | 6.245 | s3_checks_r12.json | checks[S3-2].measured |
| Floating column K, L, P_cr | K 0.7, L 870.00 mm, P_cr 3175.6 N | s3_checks_r12.json | pcr_margin:floating (K |
| Per-screw margins, floating (static, capture lift, retract with bind, static lateral, stall up) | 13.62, 11.88, 9.53, 6.24, 10.34 | s3_checks_r12.json | pcr_margin:per screw static |
| Rigid alternative K, L, P_cr | K 0.5, L 815.84 mm, P_cr 7077.9 N | s3_checks_r12.json | pcr_margin:rigid (K |
| F_bind | 300 N | s3_checks_r12.json | keys_read.liftload.f_bind.value |
| Lift motor holding torque | 0.6 N m | s3_checks_r12.json | keys_read.liftmotor.holding_torque.value |
| Homing current cap | 0.45 N m | s3_checks_r12.json | keys_read.liftmotor.stall_torque_up.value |
| Captured core mass | 10.4 kg | s3_checks_r12.json | keys_read.liftload.core_mass_capture.value |
| Nut mass (overlay) | 0.05 kg | s3_checks_r12.json | keys_read.jackscrew.nut_mass.value |
| Top-stop overtravel | 5.0 mm | s3_checks_r12.json | keys_read.jackscrew.top_stop_overtravel.value |
| Lift torque per screw, mu 0.15, static and capture lift | 0.342, 0.392 N m | s3_checks_r12.json | lift_torque:mu 0.15: static |
| Lift torque per screw, mu 0.20, static and capture lift | 0.420, 0.481 N m | s3_checks_r12.json | lift_torque:mu 0.2: static |
| Loaded lift speed | 7.5 mm/s, 150 rpm | s3_checks_r12.json | lift_pullout:loaded lift |
| Required pull-out | 0.481 N m, 80.2 percent of 0.6 N m | s3_checks_r12.json | lift_pullout:required pull-out |
| Empty-ring rapid | 25 mm/s; mu 0.15 0.342 N m, 57 percent; mu 0.2 0.420 N m, 70 percent | s3_checks_r12.json | lift_pullout:empty-ring rapid |
| F_stall per screw and total, T 0.6 | 409.44 per screw, 1228.32 total; mu 0.2 333.33 per screw, 999.98 total | s3_checks_r12.json | f_stall:mu 0.15: |
| Stall-down force 3 F_stall + W | 1928.02 N; mu 0.2 1699.68 N | s3_checks_r12.json | wob_max:mu 0.15: |
| Stall-up band at the homing cap | 749.99 to 921.24 N | s3_checks_r12.json | wob_max:stall-up band |
| Kept-part load, stall-down fault | 1928.02 N at 3 F_stall + W; mu 0.2 1699.68 N | s3_checks_r12.json | kept_axial:mu 0.15: |
| Lead angle | 4.37 deg | s3_checks_r12.json | backdrive:lambda |
| Friction angle and back-drive efficiency, mu 0.15 | 8.83 deg, -1.021 | s3_checks_r12.json | backdrive:mu 0.15: phi_n |
| Friction angle and back-drive efficiency, mu 0.20 | 11.70 deg, -1.684 | s3_checks_r12.json | backdrive:mu 0.2: phi_n |
| L_min (0.5 m only) | 885.00 mm | s3_checks_r12.json | L_min:L_min |
| Drawn bar | 911.00 mm | s3_checks_r12.json | L_min:drawn bar |
| Critical speed, fixed-pinned | 2577 rpm, 5.15 x | s3_checks_r12.json | n_crit:fixed-pinned |
| Per-screw share, static | 233.23 N | s3_checks_r12.json | screw_share:static |
| Per-screw share, static lateral | 508.52 N | s3_checks_r12.json | screw_share:static_lateral |
| Tension segment at capture_end | 40.84 mm | s3_checks_r12.json | tension_segment:capture_end |
| Descent pad azimuth | 176 deg | s3_checks_r12.json | keys_read.frame_upper.stop_pad_theta.value |
| Hanger strut OD (stand-in) | 42.4 mm | s3_checks_r12.json | keys_read.hanger.strut_od.value |
| Hanger mass (stand-in) | 17.057 kg | s3_checks_r12.json | keys_read.hanger.mass.value |
| Descent pad count (drawn) | 1 | s6_checks_r5.json | keys_read.frame_upper.stop_pad_count.value |
| S6-8 lateral term against its threshold | 0.2632 mm against 0.30 | s6_checks_r5.json | checks[S6-8].measured, checks[S6-8].threshold |
| W | 71.325 kg, 699.70 N, 233.23 N per screw | s6_checks_r5.json | s6_W:W |
| Race and iris mesh, stall-down fault | 1583.10 N (527.70 per iris pinion); mu 0.2 1354.76 N (451.59) | s6_checks_r5.json | s6_race_fault:mu 0.15: |
| Ring-side weight in the race load | 36.17 kg | s6_checks_r5.json | s6_race_fault:ring-side weight |
| Drill pinion static vertical | 114.97 N | s6_checks_r5.json | s6_pinion_forces:drill pinion static vertical |
| Iris pinion stall-down vertical and axial thrust, mu 0.15 | 527.70 N, 87.95 N | s6_checks_r5.json | s6_pinion_forces:iris pinion stall-down mu 0.15 vertical |
| Iris inner and outer bushing, mu 0.15 | inner 1066.4 N (8.89 MPa on 120 mm2), outer 538.7 N | s6_checks_r5.json | s6_pinion_forces:iris pinion stall-down mu 0.15 inner |
| Drill pinion bushings inner and outer | 232.3 N, 117.4 N | s6_checks_r5.json | s6_pinion_forces:drill pinion static inner |
| Hanger stiffness and mass (stand-in) | struts only 28.72 N/um; Loftsman geometry 13; against 22.5; strut mass 17.057 kg | s6_checks_r5.json | s6_hanger_stiffness:struts only |
| Coaxiality basis (a) | 0.0498 against 0.047 | s6_checks_r5.json | s6_coax_a:basis (a) |
| NEMA 23 hold per motor against the iris reaction | 0.590 against 0.556 N m, 6 percent | s6_checks_r5.json | s6_iris_torque:(6 x 3) = |
| Firmware direction | drill set dz +28.00, w_p / w_g -6.00; iris set dz -28.00, w_p / w_g +6.00 | s6_checks_r5.json | s6_spin:drill set dz |
| Pad clearance to ring ear a and to nut housing a | 14.43, 46.62 mm | s6_checks_r5.json | s6_clearances:pad to ring ear a |
| Descent arm to bracket_anchor_a | 10.00 mm | s6_checks_r5.json | s6_clearances:descent arm to bracket_anchor_a |
| Struts to lift motors (swept) | 14.30 mm | s6_checks_r5.json | s6_clearances:struts to lift motors |
| Tip force at the COM, four poses | 364 to 582 N | s1_mass_report_r14.json | *.tip_force_at_com_N |
| Tip force at the frame top, four poses | 221 to 243 N | s1_mass_report_r14.json | *.tip_force_frame_top_N |
| Jig mass at load and at park | 170.77 kg, 155.17 kg | s1_mass_report_r14.json | load.mass_kg, park.mass_kg |
| W in the mass report | 71.33 kg | s1_mass_report_r14.json | load.W_kg |
| Footprint | 644 x 608 mm | s1_checks_r14.json | keys_read.icd.footprint_x.value, keys_read.icd.footprint_y.value |
| upper.metal_stop rating text | 1000 N | s1_checks_r14.json | keys_read.upper.metal_stop.value:rated |
| Lift stroke | 775 mm | s1_checks_r14.json | reported.lift_stroke_mm |
| Parts above the plate, plan extents | x -310.09 to 310.00, y -310.00 to 333.83 | s2_checks_r14.json | outline_extents_above_plate:x |
| Carrier annulus bearing, stall-down fault | 12.21 MPa | s4_checks_r6.json | seat_bearing:annulus r 50.00 to 50.50: |
| Kept-part load (S4) | 1928.02 / 1699.68 N | s4_checks_r6.json | kept_axial:3 F_stall + W |

## 3 Step (i) consequences

### 3.1 Picks that move a key an accepted spec reads, a drawn member or W

Keys from each accepted record's `keys_read` (MEASURED, s1_checks_r14 to s6_checks_r5). S1 does not read the W_kg keys; the S1 mass report reads them through its own loader and S2 certifies it by hash (option sheet Correction 7), so a W change opens S1 and S2 by hand. S4 reads s3_spec.yaml (deps spec_read), so a W change re-runs S4 `kept_axial` and `seat_bearing`.

| Pick | Keys read that move (reader) | Members added or changed | W | Opens |
|---|---|---|---|---|
| D5 B, R2-10 three pads | `frame_upper.stop_pad_count` 1 to 3 (S2, S6); `stop_pad_theta`, `stop_pad_r_in`, `stop_pad_r_out`, `stop_pad_width`, `descent_arm_*` (S1, S2, S3, S6) become per-member keys | two pads, posts, arms and cleats added on members b and c; pad azimuths set by the Designer; three landing-loop chains in s6_spec.yaml (`descent_arm`, `descent_stop_post`, `descent_stop` carry `chain: []` today) | 0 (frame-mounted; the S1 mass report lists no pad item) | S1, S2, S3, S6 (new revision each) |
| D6 C, R2-11 park pin | new pin, latch, flag and switch keys; `upper.park_lock` text at 4c (no spec reads it) | pin and flag on the ring, latch on a frame member, pin-in switch | + pin hardware on the ring, mass not on file (The Designer, 2.R) | S1, S2, S3, S6 (new revision); S4 re-run |
| D9 B, R2-14 hexapod on 48.3 x 4 | `hanger.strut_od` (S2, S3, S6); `hanger.mass` (S3, S6); `hanger.stiffness_struts` (S6); `stand_in_owner` removed and the A12 gate added (S6) | six struts | +2.621 kg (DV-2) | S2, S3, S6 (new revision); S1 mass report by hand; S4 re-run |
| D10 A, R2-15 guards, hoist, camera | new guard, hoist and camera keys | gear guard and NEMA 23 strike guard on the ring; coupling sleeves (fixed); hoist eye on the box ring if picked; camera on the stabilizer ring | + ring-mounted guards and camera, masses not on file (The Designer, 2.R) | S1, S2, S3, S4, S6 for ring-mounted items; S3 for the coupling sleeves |
| D12 A, R2-17d nut mass | `jackscrew.nut_mass` 0.05 to 0.14 (S3, S6) | none | +0.270 kg (DV-3) | S3, S6 re-run; S1 mass report by hand; S4 re-run |
| D12 A, R2-17i harness | none (harness: W_kg keys into the S1 deps, lift-speed keys into S3 keys_read) | none | 0 | every record's deps or keys_read on the first post-edit run |
| D13 (i), R2-1 | none (firmware sequence rule; operator-task text) | none | 0 | none |
| D4 A, R2-8 | none now; `liftmotor.pullout_torque_loaded` enters when the curve is read | none | 0 | S3 re-run when the curve enters |
| D2, D3 kept ASSUMED (R2-6a, R2-7a) | `jackscrew.length` (S1, S3, S6) if the vendor bar is not cut to 911.00; `liftmotor.holding_torque` (S3, S6), `liftmotor.length`, `body` (S1, S2, S3, S6) if the model differs | screw bar; lift motors | 0 | none while ASSUMED; S1, S2, S3, S6 on a different answer at 2.R |
| D1 A, D7 A, D8 B | none (`icd.tipover_statement` text at 4c; no spec reads it) | none | 0 | none |
| D11 A, R2-16 | `upper.metal_stop` (S1, S2, S6) at 4c | none | 0 | S1, S2, S6 re-run at 4c (key difference under --stale) |

One W from the picks (DV-1): 74.22 kg, from 71.33 kg (S1 r14 mass report) +2.621 kg hanger (D9 B) +0.270 kg nuts (D12 A). The park pin (D6 C), the ring-mounted guards and the camera (D10 A) add masses not on file; each adds at the per-kg slopes of batch 5. D5 B moves no W.

Sketches opened at 2.R: S1, S2, S3, S4, S6.

Expected changes at 2.R (DERIVED at W 74.22 kg, pin, guard and camera masses excluded; calc.py):

| Record item | Accepted value | At W 74.22 kg |
|---|---|---|
| W (S6 s6_W, S1 mass report W_kg, S3 wob_max basis) | 71.33 kg, 699.70 N, 233.23 N per screw | 74.22 kg, 728.06 N, 242.69 N per screw |
| S3-2 per-screw margins (static, capture lift, retract with bind, static lateral, stall up) | 13.62, 11.88, 9.53, 6.24, 10.34; least 6.245 | 13.09, 11.48, 9.27, 6.13, 10.34; least 6.13 (static lateral), above SF 3 |
| S3 wob_max, kept_axial; S4 kept_axial | 1928.02 / 1699.68 N | 1956.38 / 1728.04 N |
| S3 lift_torque (static, capture lift; mu 0.15 / 0.20) | 0.342 / 0.420, 0.392 / 0.481 N m | 0.356 / 0.437, 0.406 / 0.498 N m |
| S3 lift_pullout required, percent of 0.6 | 0.481 N m, 80.2 | 0.498 N m, 83.0 |
| S3 lift_pullout empty-ring rapid percent of 0.6 | 57 / 70 | 59 / 73 |
| S4 seat_bearing | 12.21 MPa | 12.39 MPa |
| S6 s6_race_fault | 1583.10 / 1354.76 N; ring-side 36.17 kg | 1611.46 / 1383.12 N; ring-side 39.06 kg |
| S6 s6_pinion_forces iris inner bushing, mu 0.15 | 1066.4 N, 8.89 MPa | 1085.5 N, 9.05 MPa |
| S6 s6_hanger_stiffness | struts only 28.72 N/um, 17.057 kg, reported | 33.13 N/um, 19.68 kg, gated against 22.5 (A12) |
| S6 s6_clearances struts to lift motors | 14.30 mm | about 11.35 mm (radial growth of the strut only; re-measured on the swept geometry) |
| S1 mass report mass (load / park) | 170.77 / 155.17 kg | 173.67 / 158.07 kg, plus pin, guards, camera, two pads and arms |
| S1 mass report tip force at the COM | 364 to 582 N | 370 to 594 N |
| S1 mass report tip force at the frame top | 221 to 243 N | 225 to 247 N |
| S2 RPT tip_force_footprint | 423 / 444 / 582 / 364 N | 428 / 450 / 594 / 370 N |
| S2 RPT plan extents, strike list | as accepted | pads on members b and c and the ring guards enter the outline and strike rows |

### 3.2 Declared and derived values (not on an accepted record)

| ID | Quantity | Value | Tag | Source or premise | Hand check |
|---|---|---|---|---|---|
| DV-1 | W at the STOP S2-A picks | 74.22 kg (74.2159), 728.06 N, 242.69 N per screw | DERIVED | 71.3252 (s1_mass_report_r14 load.W_kg) + DV-2 + DV-3; pin, ring guards, camera not on file | new (P4L) |
| DV-2 | Hexapod on 48.3 x 4 struts | strut mass 19.677 kg (+2.621); struts only 33.13 N/um; the rest of the chain needs 70.1 N/um in series at 22.5 (103.9 for the stand-in) | DERIVED; 48.3 x 4 DECLARED Sean (D9 B) | hanger.mass expr with strut_od 48.3, strut_wall 4.0, strut_length 750.473 (s6 keys_read); stiffness scales with the wall area; Sean's D9 text "33.13 N/um, +2.62 kg" agrees | option sheet R2-14 |
| DV-3 | Nut mass change | +0.270 kg (3 x (0.14 - 0.05)) | DERIVED; 0.14 kg DECLARED (Design Notes 13 S3-r7) | | option sheet R2-17d |
| DV-4 | 3 F_stall + W at DV-1 | 1956.38 / 1728.04 N at T 0.6 (mu 0.15 / 0.20); 1649.30 / 1478.05 N at T 0.45 | DERIVED | F_stall totals 1228.32 / 999.98 and 921.24 / 749.99 (S3 RPT f_stall, wob_max) + 728.06 N | new (P4L) |
| DV-5 | Race rating | accepted W: 0.922 (load ratio, governs), 0.678 (F^(1/3)); at DV-1: 1611.46 / 1383.12 N, 0.938 / 0.805 (load ratio), 0.682 / 0.648 (F^(1/3)) | DERIVED; Quinn 0.581 at 997.7 N DECLARED (step12.1_feasibility.md race line) | race = F_stall total + (W - 35.16 kg) g; ratio = race / 997.7 | P2L section 4 (accepted W); new at DV-1 (P4L) |
| DV-6 | Iris bushing and stub at DV-1, mu 0.15 | inner 1085.5 N, 9.05 MPa on 120 mm2; outer 548.3 N; axial thrust 89.53 N; stub 97.0 MPa; with the thrust couple 1009.4 N, 8.41 MPa, 83.5 MPa | DERIVED | linear in the per-pinion vertical force 537.15 N (k_lever 2.0208 / 1.0208, overhang 30.63 mm, D12 stub); allowables not on file (bronze 14 to 27.6 MPa ASSUMED catalogue class) | P2L section 5 (accepted W); new at DV-1 (P4L) |
| DV-7 | Lift torque per screw at DV-1 | static 0.356 / 0.437 N m, capture lift 0.406 / 0.498 N m (mu 0.15 / 0.20); of the 0.45 cap 79.0 / 97.1 and 90.1 / 110.7 percent; of 0.6: 59.3 / 72.8 and 67.6 / 83.0 percent. Accepted W: capture lift 0.481 = 106.9 percent of 0.45, static 0.420 = 93.3 percent | DERIVED | T = F lead / (2 pi eta), F = m g / 3, eta 0.32582 / 0.26525, lead 3; slopes 4.792 / 5.886 mN m per kg | P2L-R section 2 (accepted W); new at DV-1 (P4L) |
| DV-8 | Homing headroom at the 0.45 cap | the empty-ring static lift at mu 0.20 reaches 0.45 N m at W 76.45 kg: 2.23 kg above DV-1 for the pin, ring guards and camera together (static; pull-out at homing speed sits below holding) | DERIVED | DV-7 premises | new (P4L) |
| DV-9 | S3-2 per-screw margins at DV-1 | 13.09, 11.48, 9.27, 6.13, 10.34 | DERIVED | P_cr 3175.6 N over F: W / 3; (W + 10.4 kg) / 3; (W + 300 N) / 3 below the 409.44 cap; W / 3 + 275.29 N couple (508.52 - 233.23, independent of W, S3 load case static_lateral); stall up 307.08 N | new (P4L) |
| DV-10 | Three pads, driven landing, all three bearing | per pad F_stall + W / 3 = 642.67 N at the accepted W, 652.13 N at DV-1; into each member 81.1 / 82.3 N m at 126.2 mm offset (one-pad geometry, ASSUMED until the azimuths are set); 68.2 / 69.4 N m under a 0.45 cap | DERIVED | step2_engineer_fixes_b.md section 2 | P2Y-R FIX A (accepted W); new at DV-1 (P4L) |
| DV-11 | One pad (declined option A) | accepted W: 400.06 N m about the axis (drivers stopped), 387.3 N m binding couple under drive, root yield at or above 669 MPa; at DV-1: 405.95 N m, 393.0 N m, 679 MPa | DERIVED | Loftsman P2L section 2 premises; yield stress linear in the couple | P2L section 2 (accepted W) |
| DV-12 | Self-locking threshold | mu 0.0738 (tan lambda cos 15) | DERIVED | lambda 4.37 deg (S3 RPT backdrive) | option sheet R2-11 |
| DV-13 | Rapid threshold at DV-1 | the D4 rule's 0.420 N m becomes 0.437 N m (empty-ring static at mu 0.20) | DERIVED | DV-7 | new (P4L) |

## 4 Quinn-dependent rows

Rows proceed on the ASSUMED value (Design Note 45 (3) A), except R2-13, which Sean accepted provisionally (Design Note 46 D8). Batch 5 is regenerated at W 74.22 kg (DV-1) with the per-kg slopes.

| Row | Batch item | ASSUMED value used | What changes on a different answer |
|---|---|---|---|
| R2-5 | B5-4 (race basis, bushing grade, stub material, mesh); batch 4 B4-2 (cutter-to-outer-barrel joint) | race 0.922 governs (load-ratio reading), 0.938 at the 2.R W; bushings and stubs reported, bronze allowable 14 to 27.6 MPa catalogue class; joint as declared in 12.1, no rating | A failed rating moves Quinn's 12.1 race, bushing or stub parts, or brings back the descent current cap (R2-5 (b), reopens Design Note 37 addendum 1A); the joint form sets the one undesigned link of the weight and stall-down loops |
| R2-4 | B5-7 | coaxiality basis (a) reported only | A gated basis (a) adds an S6 predicate at the 2.R S6 revision with the 0.017 roller premise |
| R2-6 | B5-5 | Tr14x3 | An objection reopens Design Note 37 addendum 2E and the A8 lateral case |
| R2-7, R2-7a | B5-1 | lift NEMA 17 at 0.6 N m x 3, iris NEMA 17 (Quinn H4 class) x 3, NEMA 23 x 3 at the H11 cap | Another iris class moves the S6 iris pinion rows and s6_iris_torque; a raised NEMA 23 cap moves the driver setting only |
| R2-8 | B5-1 | lift NEMA 17 at 0.6 N m, curve not read | Another lift class moves the lift_pullout margins and the D4 rapid rule |
| R2-10 | B5-2 (gate B5); batch 4 B4-4 | three pads (Sean, D5 B), drawn at 2.R; `upper.metal_stop` REWRITE at 4c | A Quinn objection to three pads returns R2-10 to Sean; a retirement under limits changes S6-5's end link and retires `upper.metal_stop` |
| R2-11 | B5-3 | park pin with visible flag and pin-in switch (Sean, D6 C) on the self-locking lead | A brake requirement adds brake motors (`liftmotor.length`, S1, S2, S3, S6) |
| R2-12 | batch 1 N10 | datum A 60 mm above the floor, no feet | Feet change the tip lever and every z_S height (S1 to S6) |
| R2-13 | B5-8 (re-states B2-7); batch 1 N5 | accepted provisionally by Sean at 1928.02 N, no rating check; 1956.38 N at the 2.R W | A named rating check adds a Step 3 or 4a item; a current limit is R2-5 (b) or R2-10 D (reopens Design Note 37 addendum 1A) |
| R2-14 | B5-6, B5-7 | hexapod on 48.3 x 4 struts, 33.13 N/um struts only against 22.5 roller to ring | A 22.5 that excludes the joints, or a failed 12.1a re-run, reopens R2-14 and S6 |
| R2-16 | batch 1 N8, N9 | statuses land in params.yaml and ASSEMBLY.md at 4c | Another ICD authority moves where the statuses land |

No Quinn dependency: R2-2, R2-3, R2-9, R2-15a to f, R2-17. R2-1 waits on Quinn only for the iris open or close sense (Quinn note 7).

## 5 Gameplan lines to change

none
