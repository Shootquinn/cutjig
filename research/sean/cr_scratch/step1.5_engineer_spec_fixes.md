# Step 1.5 (b) fix pass: overlay, S6 spec and S1 to S4 spec edits after the (b) sign-offs (The Engineer, 2026-11-29)

## Corrections to the brief

1. **W reconciliation (orchestrator note).** Neither 71.66 (Designer) nor 69.59 (Loftsman) governs. Each sign-off fixed a different term, and the two fixes compose. The terms below are DERIVED by `D:\Unleashed Robotics\_scratch\cutjig\open15\p2f\work\calc.py` on the overlay masses:

   | Term | Engineer 1.5 (b) | Designer FIX 1 | Loftsman FIX 1 | Governing (both applied) |
   |---|---|---|---|---|
   | Drill + ring side without stabilizer and hanger | 50.10 | 50.10 | 50.10 | 50.10 |
   | Stabilizer (ring, carriers, rollers, lugs) | 2.00 | 3.85 | 2.00 | **3.85** (Designer: 2.0 is less than the ring alone, 4.74 in steel) |
   | Hanger drop (ring underside to node) | 752 | 752 | 742 | **742** (Loftsman: the struts are drawn to the stabilizer top) |
   | Hanger bottom-node radius | 125 | 145 | 125 | **145** (Designer: clears the carriers) |
   | Strut length / hanger mass | 779.09 / 17.71 | 779.54 / 17.72 | 769.44 / 17.49 | **769.90 / 17.50** |
   | W | 69.81 | 71.67 | 69.59 | **71.45 kg, 700.89 N, 233.63 N per screw** |
   | Struts-only stiffness | 25.39 | 25.78 | 26.36 | **26.76 N/µm** |

   The overlay and the S3 load table carry the governing column.
2. **Rulings change both reds.** Under Sean's 2E (Tr14x3, d3 10.5) P_cr is 3175.57 N (DERIVED). Under 1A, stall_up runs at the 0.45 N m homing cap, so F_stall is 307.08 N per screw. The DERIVED S3-2 margins are: static 13.59, capture_lift 11.87, retract_bind 9.52, static_lateral 6.24, stall_up 10.34. Stall_up at the full 0.6 N m would read 7.76. Every case passes SF 3. Self-locking holds: lead angle 4.37 deg against friction angle 8.83 deg (DERIVED).
3. **Capture lift at the rapid fails on the 0.6 N m motor (Tr14x3).** Lift torque per screw is 0.392 / 0.482 N m at mu 0.15 / 0.20 (DERIVED). At the 25 mm/s rapid, a pull-out of 40 to 60 percent of holding gives 0.24 to 0.36 N m (ASSUMED, Designer 1.5 (a) 5). Capture lift with the core on board fails across the whole band at both mu. Static W alone needs 0.342 / 0.421 N m and fails at mu 0.20. Sent to Sean (section 5, item 1).
4. **The Designer's FIX 7 toe value is unscaled.** `pinion.r_toe - pinion.addendum * sind(pinion.pitch_angle)` reads 137.58. It applies the heel addendum at the toe. The Loftsman's toe-scaled expression reads 137.72, which matches the handoff (MEASURED 137.72). Both raisers rule Gleason for both members. The overlay carries `pinion.r_toe_tip` 137.72, and the Designer's basis ruling stands.
5. **The Designer's FIX 6 arm route fails its dry run at either azimuth.** The plan overlap with `bracket_anchor_a` in the shared z band (975.5 to 985.64 z_A) is **17.94 mm² at theta 168** (the ruled azimuth) and **1.10 mm² at theta 170** (the Designer's value), both MEASURED. The FIX names a 3.4 margin. The pad width 40 passes on its own at theta 168: 18.66 to nut housing a, MEASURED. Only the width is applied.
6. **The hanger strut and the roller carrier collide (Designer FIX 1).** The strut plan strip overlaps each carrier by 4.44 mm² in the carrier z band (MEASURED, six struts). In 3D the strut tube (r 21.2) at the bottom node r 145 comes within about 1.8 mm of the carrier's outer face r 122 (DERIVED). The FIX names G 5. The stabilizer parts of FIX 1 pass: roller to pocket 3.80, carrier to barrel 5.80, ring bore to barrel 23.80. FIX 1 is applied, so W and the stabilizer geometry rest on one model. The strut|carrier pair is declared G 5 and goes back to the Designer red (section 5, item 3).
7. **The home-switch lever grazes the stop sleeve (Designer FIX 2 dry-run item).** The drawn lever runs from (r 235, 1832.50) to the tip (r 227, 1822.50 z_A). It passes **0.06 mm** from the sleeve's outer bottom corner (r 230, 1826.34), and on trip the lever swings up toward the sleeve wall (DERIVED from the S3 lever sub-artist). The lever is a line outside K7, so no check catches it. Returned to the Designer (section 5, item 4).
8. **Systems Engineer FIX 4: the face form is right, the reasoning is not.** The stubs are horizontal and radial, so the vertical chain load is radial to them. A journal carries exactly that load. In section, though, the contact is a horizontal line at the bore bottom (z_F -38) and the bore top (z_F 65.91), which a face link with z and sense certifies. Both links are now `face`. The pinion hub on the inner-bushing flange takes the pinion's axial thrust (Designer ruling on item 10). That is a different direction, so no face needs choosing.

## 1 FIX table

Dry runs are MEASURED on the live tree after the edits unless marked. "(c)" means the reader or control lands with the 1.5 (c) code. Sean's orchestrator note makes this pass spec and overlay only.

| Raiser | FIX | Dry run | Change | Control | Status |
|---|---|---|---|---|---|
| Designer | 1 Stabilizer ring, pockets, carriers, nodes r 145, mass 3.85 | evaluate s1, s2, s3, s6 pass; K2 67 expr leaves agree; X1 92 rows pass; roller to pocket 3.80, carrier to barrel 5.80, bore to barrel 23.80 (DERIVED from the keys); strut \| carrier **4.44 mm² overlap** (fail) | overlay `stabilizer.ring_od` 330, `mass` 3.85, `material`, `pocket_*`, `stud_r`, `carrier_*`, `hanger.bottom_node_r` 145; S6 `stabilizer_ring` section_u pockets, aluminium; rows `roller_carrier_a` to `_c`; roller and strut neighbours; S1 to S3 shape and hatch | K7 pairs at (d) | applied; strut \| carrier returned (correction 6) |
| Designer | 2 Top stop sleeve, overtravel 5, rail ends | stack at park + 5 on S2: every moving row clears every fixed row by 10 or more except declared pairs (carriage \| rail N, nut \| screw, housing \| sleeve stop C 0, carriage \| column G 4.3); support box \| tie plate 10.00; rails 995.64 to 1847.04 z_A; lever \| sleeve 0.06 (fail, correction 7) | `jackscrew.top_stop_overtravel` 5, `stop_sleeve_od` / `_id`, `guide.rail_end_margin` 5; rows `stop_sleeve_a`, `_b` (S1), `_a` to `_c` (S2), `_c` (S3, S6); S6 stop neighbour moved to the sleeve; rail z_rule | S6-6 Z / B at (c) | applied; lever item returned |
| Designer | 3 Tie plate replaces the chords | K2 `top_tie_z` 1987.40; S2 park: plate 2047.40 to 2057.40 z_S; support box top 2032.40 z_S at park (15.00 clear), 10.00 at the stop; iris pinions r 177.33 inside the opening r 200 | `top_tie_z` expr, `tie_plate_*`; rows `top_tie_ab`, `_bc`, `_ca` deleted; `top_tie_plate` in S1, S2, S6; tie posts end at the plate underside | S6-6 B "plate underside 1981.25" at (c) | applied (Sean ruled) |
| Designer | 4 Steel tube columns | S6-8 lateral term 0.221 mm at the park ring height (DERIVED), Designer value with both terms 0.227 / 0.232 against 0.30 | `member_material`, `member_I` 470699, `member_E` 200000, 30-6060 values kept as `member_I_6060`, `member_E_6060`; S6-8 models, premise, B "column base pinned" | S6-8 Z / B at (c) | applied (Sean ruled) |
| Designer | 5 Ear plates, rail sides, flexure release | ear \| carriage 0.00 (C), ear \| rail 13.00, ear \| column 28.00, carriage \| column 4.30, ear \| arm 28.00, all three ears | `guide.rail_side` [-1, 1, 1]; `ring.ear_thickness`, `ear_face_offset`, `ear_s_in`, `ear_s_out`; ear place member-local (Loftsman form), rail, carriage and ear b mirrored; `ear_r_out`, `ear_half_width`, `ear_theta_offset` NO ROLE; S6-10 tally | S6-10 B "flexure removed" at (c) | applied |
| Designer | 6 Descent pad theta 170, width 40, arm under rail a | width 40 at theta 168: pad \| housing a 18.66; arm \| bracket_anchor_a **17.94 mm²** (theta 168), **1.10 mm²** (theta 170) | `frame_upper.stop_pad_width` 40 in `descent_stop` and post (S1, S2); arm keys entered; arm row unchanged | none | width applied; arm route returned; theta 170 to Sean |
| Designer | 7 Gleason basis | K2 `gear.od` 336.637; pinion r_in 137.72 (Loftsman expression, correction 4); X1 pass | `gear.addendum` expr, `gear.od` expr | S6-2 at (c) | applied with the Loftsman toe value |
| Designer | 8 Race grooves | harness has no polygon section piece (MEASURED: `section` / `section_u` rectangles only) | `race.v_floor_above_tip` 933.0, `race.arc_r` 6.40; `section_poly` (V) and `section_arc` (arc) declared on the inserts | reader at (c) | keys and declaration applied; drawing waits on the harness item (section 5, item 6) |
| Designer | 9 Iris bevel ledge and rim | evaluate s6 pass | two `section` pieces under the trapezoid | K7 at (d) | applied |
| Designer | 10 Bushings, plate holes, side plates | evaluate s6 pass | bushing `section_u` sleeve and flange pieces; support-box plates split at D16, D38.1, D22 (`supportbox.motor23_pilot_d`, `motor17_pilot_d`); side plates struck, not_drawn added | K7 at (d) | applied |
| Designer | 11 K7 g_min | head \| stabilizer 8.50, bevel heels \| inner plate 10.51, iris pinion toe \| iris flange 11.72 at 137.72, inner barrel \| cap bore 0.65 (all DERIVED from the keys) | neighbours on drill_head, drill_bevel, iris_bevel, support_box_c, iris_pinion_c, back_cap, inner_barrel | K7 at (d) | applied |
| Designer | 12 Cap bottom-plate bore | K2 pass | `drill.cap_plate_bore` 141; back_cap piece 5 | none | applied |
| Designer | 13 S6 part list | part-list rows exist for every named part (part_list rewritten); guards pass | `load_stall_down` in section_full (X1 shared); not_drawn entries (b), (e), (f); inset rows screw_c, nut_housing_c, frame_upper_c; back_cap shape; callout_iris leader to back_cap | K4 at (d) | applied |
| Designer | 14 Pre-12.1 literals | grep of the literal set over shape fields of s1, s2, s3, s6: 0 (MEASURED) | shift +710.5 on the z literals, radii to the 12.1 values, d 14 bar | none | applied |
| Designer | 15 Hatch and legend | none | outer barrel aluminium in S1 to S4, S6; brass in hatch_alt and the figure note; stabilizer aluminium | K5 at (d) | applied |
| Designer | 16 S2 and S3 text | none (text) | tight spots, `fixed_g10` sources (14.00), LM20UU line deleted, race inserts | none | applied |
| Designer | 17 S6 reported text | RPT key list resolves (K2 pass) | reported_items rewritten on the governing W, Tr14x3, 1A | RPT at (c) | applied, values per correction 1 |
| Designer | 18 Operator rows | none (gameplan table) | Designer gameplan item 1 stands; no spec field | V10 at M1 | carried in the Designer's file |
| Designer | 19 Hanger top-node bolting text | none | six hanger rows, three lobe rows | none | applied |
| Loftsman | 1 Hanger drop to the drawn nodes | K2 expr agrees (742.0) | `hanger.drop` expr; cascade on the governing W | none | applied (correction 1) |
| Loftsman | 2 One addendum basis (a) to (f) | K2 (`r_toe_tip`, `r_heel_tip`), X1 pass; pinion_a r_in 137.720 | `gear.od`, `toe_tip_r`, `heel_tip_r` exprs; `pinion.r_toe_tip`, `r_heel_tip`; 28 rows' r_in; `r_heel` relabelled; `vertices` declared on pinion_c, iris_pinion_c; pinion_c \| drill_flange N | renderer reader for `vertices` at (c) | applied |
| Loftsman | 3 S6-2 reads geometry that can be wrong | none (rule text) | `apex_estimates` (three per set), B "toe corner moved 1 mm" | Z / B at (c) | applied |
| Loftsman | 4 Rail, carriage, ear | (a) superseded by Designer FIX 2 (overtravel 5); (b) ears as Designer FIX 5 in this placement form; (c) carriage \| column 4.30 | `guide.carriage_h1` 4.3; carriage body from H1; carriage `fixed_g10` expanded without its own rail and column (S1) | K7 at (d) | applied |
| Loftsman | 5 Barrel socket end | `chain_spec_issues` empty; X1 pass | row `barrel_socket_end`; torque, weight, stall_down routed through it; drill_tube \| back_cap G 0 at the mouth | K7 at (d) | applied |
| Loftsman | 6 Race grooves | as Designer FIX 8 | as Designer FIX 8 | (c) | as Designer FIX 8 |
| Loftsman | 7 Stabilizer against rollers and struts | superseded by Designer FIX 1 (pocket form) | none | none | superseded; strut \| carrier open (correction 6) |
| Loftsman | 8 S6-8 model values | values reproduced as reported models | S6-8 `models` (steel tube governing, 30-6060 reported) | (c) | applied |
| Loftsman | 9 S6-10 carriages rx, ry weak; A8 premise | share at Tr14x3 about 25.7 / 2.1 percent (DERIVED: screw area x 1.526) | S6-10 ring entry; `couple_per_screw` premise comment | Z / B at (c) | applied |
| Loftsman | 10 `core_mass_capture` status | K2 pass | ASSUMED, source names both densities | none | applied |
| Loftsman | 11 Stale coordinates in shape strings | as Designer FIX 14 | as Designer FIX 14 | none | applied |
| Loftsman | 12 Descent pad and arm | width 40 at theta 168 gives 18.66 (G 10 pass); key `frame_upper.stop_pad_width` | as Designer FIX 6 | none | width applied; arm route open with the Designer |
| Systems Engineer | 1 Chain continuity; iris_weight branch | continuity script on the new spec: no break on main paths, branches and routes join (stall_down: one break at the route boundary drill_head \| drill_tube, bridged by the long_core / short_core routes); on the pre-change spec the same script reads weight broken at links 4 and 8 and iris open | `branch`, `joins`, `route` on the links; continuity rule stated in the chains header | lint code with Z / B at (c) | applied |
| Systems Engineer | 2 Base links split, a and b sets | `chain_spec_issues` empty | base_plate \| base_frame, base_frame \| frame_upper_c; routes screw_a, screw_b in weight and stall_down | S6-5 B "base_frame link removed" | applied; record pair ids checked against S1 r11 / S2 r12 at (d) |
| Systems Engineer | 3 Torque base route split | lint empty | long_core / short_core links | none | applied |
| Systems Engineer | 4 Journals carrying axial load | face z equals the drawn stub edge: drill axis - 6 (z_F -38), iris axis + 6 (z_F 65.91) (DERIVED) | both links `face` with z and side | K7 at (d) | applied (correction 8) |
| Systems Engineer | 5 Stabilizer branch; S6-4 exclude | lint empty | branch stabilizer_weight (all_of six struts); `exclude` on S6-4 | B "stabilizer branch removed" | applied |
| Systems Engineer | 6 S6-6 certifier; overtravel against the tie | head `S6` already in CERT_HEADS (no code change); (b) closed by Designer FIX 2 and 3 (option (ii) form, overtravel 5) | stall_up certifier "S6 stack park+overtravel"; S6-6 rewritten | stack reader at (c) | applied |
| Systems Engineer | 7 Force branch to ground; struts all_of | lint empty | force branch to base_frame and base_plate; `all_of` on the strut links; B on hanger_90_30 | (c) | applied |
| Systems Engineer | 8 S6-8 pose | Sean took 2E, so the pose is every pose capture_end to park, governing at park | S6-8 `pose` | (c) | applied |
| Systems Engineer | 9 Iris chain closed through NEMA 23 | continuity: iris closed | five links to motor23_c \| support_box_c; s6_iris_torque text | B "NEMA 23 link removed" | applied |
| Systems Engineer | 10 S6-10 rail tally | with Designer FIX 5 flexures | as Loftsman FIX 9 | B "rails rigid, no release" | applied |
| Systems Engineer | 11 S3-1 case flags per screw | tension leg W / 3 - couple = -41.65 N at W 71.45 (DERIVED) | static_lateral carries s3_1 and s3_2; case_flag_lint text | lint Z / B at (c) | applied |
| Systems Engineer | 12 Acceptance order | none | S6 status line; Systems Engineer gameplan item 4 stands | none | applied (text) |
| Sean | 1A homing cap | Z: 0.45 below 0.6, stall_up 10.34 (Tr14x3) | `liftmotor.stall_torque_up` 0.45; S3-2 `stall.torque_up`; case stall_up `torque` | Z / B at (c) (B: key absent reads holding) | applied |
| Sean | 2E Tr14x3 | P_cr 3175.57; K2 expr agreement on `mean_diameter` 12.5, `efficiency` 0.2925 | `jackscrew.nominal` 14, `root_diameter` 10.5; screw names and shapes; S3 load table and expected | S3-2 at the S3 r10 run | applied; nut, journal and locknut sizes to the Designer (section 5, item 2) |
| Sean | Columns | as Designer FIX 3, 4 | as Designer FIX 3, 4 | as above | applied |

## 2 Controls added

None registered. The orchestrator note confines this pass to spec and overlay edits. Every new rule above has its Z and planted B named in the spec (`s6_checks` B lists, S3-1 `case_flag_lint`, S3-2 `torque_note`). The manifest entries and the red-on-pre-change runs land with the (c) code:

| Rule | Z | Planted B | Reason substring expected |
|---|---|---|---|
| S3-2 stall_up reads `liftmotor.stall_torque_up` | cap key present, 0.45 below 0.6 | key absent (reads holding) | "stall_up" |
| S3-1 per-screw case flags | static_lateral with both flags | static_lateral with s3_2 only; a case with neither | "case flag" |
| Chain continuity lint | spec as fixed | torque link ring \| ring_lobe_c deleted; iris_weight links untagged | "continuity" |
| S6-6 stack certifier and tie-plate premise | spec | stop faces removed; plate underside 1981.25 | "stop" |
| S6-8 base fixity premise | steel tube, fixed bases | base pinned; 30-6060 columns | "deflection" |
| S6-10 release | flexure release named | flexure removed | "redundancy" |
| S6-2 three apex estimates | spec | gear toe corner moved 1 mm (miss 5.68) | "apex" |
| S6-7 all_of | six struts | hanger_90_30 1 short | "strut" |

The continuity rule already reads red on the pre-change spec (weight links 4 and 8, iris open) and clean on the fixed spec (section 1, Systems Engineer FIX 1).

## 3 Runs

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp for every process. Logs are in D:\Unleashed Robotics\_scratch\cutjig\open15\p2f\. The edits are reproducible from the backup with work\apply_ov.py, apply_spec.py, apply_s6.py and apply_s6b.py.

1. **S6 stub guards** (`check_sketch.py s6 --rev 0`, s6_r0_run.log): K1, K2, K3, K5, X1, SYM and SYM-P pass. K2 resolves 640 spec keys, 382 overlay leaves are sourced and 67 expr leaves agree within 0.05. X1 compares 92 shared rows (stop sleeves and the tie plate included); SYM compares 22 pairs. K4, K6 to K9, S6-1 to S6-11 and RPT are red as STUB_EXPECT states (rows not drawn). `checks_s6.chain_spec_issues` reads 0 issues (MEASURED).
2. **evaluate_spec** runs on s1 (71 rows), s2 (91), s3 (72), s4 (20) and s6 (88) (MEASURED).
3. **--stale** (stale.log, 7.0 s): 4 records, 91 key differences (S1 r10 24, S2 r11 25, S3 r9 39, S4 r2 3). Deps: 4 records, 0 exempt, 10 differences, the same set as at (b). Since (b), the only new keys are `jackscrew.nominal`, `root_diameter` and `mean_diameter` (2E). X1 passes, with section_true compared on 7 rows.
4. **Selected controls.** Command: `--controls --changed proposed_params.yaml s1_spec.yaml s2_spec.yaml s3_spec.yaml s4_spec.yaml s6_spec.yaml --jobs 12` (controls_changed.log, mismatch.txt). The selector picked **585 controls**: every control whose recorded reads include the overlay or a spec, plus the fast tier. Results: Z clean 105/138, B fired 252/443, smoke 3/4; wall 348.9 s; 4003.6 control-seconds (MEASURED). This is PARTIAL, not a record, and was written to wip/fixtures/controls_results_partial.json. The 225 mismatches by family: K8 96, K4 62, K5 22, K7 15, S3-3 6, K3 4, S3-2 4, DEPS 2, K2 2, K6 2, S2-3 2, S3-1 2, H1 1, K9 1, S1-5b 1, S1-6 1, S2-5a 1, S3-FULL 1. Four causes cover them (MEASURED, reason fields):
   - (i) `checks_s3.loads` has no static_lateral and no stall_torque_up reader (KeyError: S3-2, S3-FULL, DEPS-Z2, DEPS-Z4).
   - (ii) Fixture builders plant edits on retired rows (KeyError 'drill_top_block', 'load_cut'; K3, K9-B6, S3-1-B2).
   - (iii) Reason substrings carry pre-1.5 numbers (K2-B4 "1165", K6-B10 "13.00 apart", S3-1-B1, H1-B3, S1-6-B1).
   - (iv) The accepted S1 r10 / S2 r11 scripts draw the re-based specs. The 12.1 cylinders are drawn as rectangles in plan, figure notes lack the new not_drawn parts, and gear top_within reads the retired gear row (K4, K5, K7, K8 Z and B).
   
   Every mismatch traces to unchanged checks code, fixtures and scripts against the re-based specs: the (c) code changes and the r11 / r12 / r10 scripts (1.5 (b) section 7, item 7). None traces to a fix-pass value. The selection repeats the class seen at (b) on the full selected set. No full `--controls` run was made; this is not a run of record.
5. **--controls --fast** (controls_fast.log): Z clean 46/48, B fired 41/48, smoke 3/4; wall 43.1 s (MEASURED). The counts and mismatch IDs equal the (b) fast run: S1-5b-B1, S1-6-B1, S2-3-Z, S2-3-B1, S2-5a-B1, S3-1-B2, S3-2-Z, S3-2-B2, S3-FULL, S3-3-B3. S2-5a-B1 now fires on 15 of 18 planted rows (16 of 18 at (b)): one planted fixed row, a top-tie chord, is gone.
6. The runner removed the temp entries it reported, and no `tmp*` entry newer than this pass exists under C:\Users\UR\AppData\Local\Temp (MEASURED, 0).
7. No sN drawing run and no `--accept` (orchestrator note: draw nothing).

## 4 SHA-256

Lists: D:\Unleashed Robotics\_scratch\cutjig\open15\p2f\sha_before.txt and sha_after.txt (116 files under docs/sketches, wip excluded). Five files changed, all intended (MEASURED):

| File | Before | After |
|---|---|---|
| proposed_params.yaml | 0a93637ae90dd9d19cba06a2789ea8b538df88a54751642f223e70530ef90a67 | ca57feb999b0e8e141709c84344d55eaad6ee4f423f85b8362b131c5ce9fed60 |
| s1_spec.yaml | a6acf8345a29c5e3208e7048fd8422ccde7d073982bead671ce38bd30c7d0a78 | 14ccb6a9613272731750853a368ab9abbfe7fb214931b905aa20def23fd0c015 |
| s2_spec.yaml | 9cf15d4d7f23670d628bb38cec4aabd2efb3ecdf39a11b50c509876a97d01435 | 2a294ea344947a289fd8262f19be0ddd6e407c6f983545206b272d1ca0553f64 |
| s3_spec.yaml | 3a5a5f9efa58b8459af09568244d4b27fa2610bf73c142856390937c23e57e97 | bd45acbeae5ab942b8057f707fb74b0b43a3f0a77a525184ca33368bd1ee38d7 |
| s6_spec.yaml | 65adcb4786079b1d0aaea1c770d6dbb45b1026b66d7e4b214813a332c8d68a6c | 72e285a88e3f4f6921803eda4050dac9c06f0a2176e372f0595acb13bdaa366a |

s4_spec.yaml (3a911a9a15b6...) and checks_s6.py (62ae9260af2d...) are unchanged. Unexpected difference: the edit scripts first wrote CRLF line endings into all six YAML files. They were normalised back to LF, and s4_spec.yaml is byte-identical to its pre-pass copy again. The selected and fast control runs read the CRLF copies; the YAML content is the same. The guards and `--stale` were re-run on the LF files with the same results.

## 5 Items returned or sent to Sean

1. **To Sean: the rapid with the core on board on the 0.6 N m motor.** The Tr14x3 capture-lift torque is 0.392 / 0.482 N m against an assumed pull-out of 0.24 to 0.36 N m at 25 mm/s. The options are a motor curve read, a lower rapid speed, or a larger motor. This is a C2 consequence that 2E makes worse (correction 3).
2. **To the Designer: Tr14x3 nut, anchor journal and locknut sizes.** Sean's 2E says these redraw. No value on file sizes them. The overlay keeps nut body D22, flange D42, journal D10 (under d3 10.5, a 0.25 radial shoulder), 7000-class bearings and the M10 locknut. The Designer sets the Tr14x3 values; S1, S2 and S3 then redraw at r11 / r12 / r10.
3. **To the Designer (FIX 1): strut against carrier**, 4.44 mm² plan overlap, about 1.8 mm in 3D, against G 5 (correction 6).
4. **To the Designer (FIX 2): home-switch lever against the stop sleeve**, 0.06 mm at the sleeve corner, closing on trip (correction 7).
5. **To the Designer (FIX 6): descent arm route**, 17.94 mm² into bracket_anchor_a at theta 168 and 1.10 mm² at theta 170. **To Sean:** the Designer's move of the pad to theta 170 departs from the ruled C3 theta 168. It is not applied, and the arm fails at 170 as well.
6. **To the Software Engineer (harness, (c)):** polygon / arc section pieces for the race grooves (`section_poly`, `section_arc`), the `vertices` reader for the pinion section, the `all_of`, `branch`, `joins` and `route` fields in the chain evaluator, and the stack certifier "S6 stack park+overtravel".
7. **Open from the sign-offs, carried:** the iris / cutter envelope and the cutter-to-outer-barrel joint (Quinn batch, A11, C1); whether the barrel bottoms in the socket (the stall-down face at the socket floor).

## 6 Gameplan lines to change

1. Echo Site Registry, moving mass row, line 898. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 18, research/sean/cr_scratch/step1.5_designer_spec_signoff.md item 3, research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md item 3.
Old:
```
| Moving mass **W 26.25 kg** (257.51 N; per screw 85.84) with the drill top-end block (24.25 kg without it, Designer 1.3 (a)) | overlay ring, drill, drill.top_block_mass, gear, pinion, bearing, jackscrew nut, guide bushing masses | ASSUMED; S3 r7 load table and loads() (Loftsman LF1.3-2, Designer r2 pick 7) |
```
New:
```
| Moving mass **W 71.45 kg** (700.89 N; per screw 233.63) with the 17.50 kg hexapod hanger (drop 742 to the drawn nodes, bottom nodes r 145) and the 3.85 kg stabilizer ring with carriers and rollers (50.10 kg without them; drill 35.16 kg steel PSRU) | S3 r10 load_cases.W_kg (overlay drill, ring, supportbox, pinion, motors, nuts, carriages, stub shafts, bushings, couplings, stabilizer, hanger) | ASSUMED / DERIVED; Design Note 37 A2, B3; Loftsman 1.5 (a) 2.1; Designer 1.5 (b) sign-off FIX 1; Loftsman 1.5 (b) sign-off FIX 1; research/sean/cr_scratch/step1.5_engineer_spec_fixes.md correction 1 |
```

2. Echo Site Registry, WOB row, line 899. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 19, research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md item 4.
Old:
```
| Largest WOB at holding torque **F_stall + W**: 874 N at T8x8 (superseded); **1104.16 to 1287.05 N** at Tr12x3 (mu 0.20 to 0.15, W 26.25 kg); F_stall 846.64 to 1029.54 N total | overlay liftmotor.holding_torque, jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r7 reported wob_max, f_stall; kept-part force for N5 (B2-7) |
```
New:
```
| Stall-down force at holding torque **3 F_stall + W**: **1700.87 to 1929.21 N** at Tr14x3, T 0.6 N m (mu 0.20 to 0.15, W 71.45 kg); F_stall 999.98 to 1228.32 N total; stall-up at the 0.45 N m homing cap 749.99 to 921.24 N total, Quinn's 933 N (eta 0.33, T 0.45) inside it; iris mesh and race 1355.95 to 1584.29 N | overlay liftmotor.holding_torque, liftmotor.stall_torque_up (Design Note 37 addendum 1A), jackscrew.* (2E Tr14x3), jackscrew.thread_mu | DERIVED; S3 r10 reported wob_max, f_stall, kept_axial |
```

3. Echo Site Registry, power-off hold row, line 902.
Old:
```
| Power-off hold **self-locking Tr12x3 lead** (lambda 5.20 deg against phi_n 8.83 to 11.70 deg); hold state not visible | overlay `jackscrew.lead`, `jackscrew.thread_mu`; Design Notes 31 | DECLARED pick (Sean, S3 M2); friction ASSUMED; visible hold state, brake or park pin to Step 2 (N7) |
```
New:
```
| Power-off hold **self-locking Tr14x3 lead** (lambda 4.37 deg against phi_n 8.83 to 11.70 deg); hold state not visible | overlay `jackscrew.lead`, `jackscrew.mean_diameter`, `jackscrew.thread_mu`; Design Notes 31; Design Note 37 addendum 2E | DECLARED pick (Sean, S3 M2; screw size 2E); friction ASSUMED; visible hold state, brake or park pin to Step 2 (N7) |
```

4. Echo Site Registry, lead screws row, line 880, fragment.
Old:
```
(Tr12x3 from STOP S3-A; DN23 named T8 with TR10/TR12 as the compression fallback)
```
New:
```
(Tr14x3 from Design Note 37 addendum 2E, Tr12x3 from STOP S3-A before it; DN23 named T8 with TR10/TR12 as the compression fallback)
```

5. Echo Site Registry, bracket arms row, line 916. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 20, research/sean/cr_scratch/step1.5_designer_spec_signoff.md item 4.
Old:
```
| Bracket arms **r 181 to 244** (63 long) at frame_upper.radius 274; one descent-stop pad r 200 to 215 at jackscrew.angle[1] | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `jackscrew.*` | ASSUMED (S1 r5, S2); accepted in S1 r7 and S2 r5, Design Notes 13) |
```
New:
```
| Bracket arms **r 226 to 244** (18 long) at frame_upper.radius 274, screws at r 205; one descent-stop pad r 200 to 215, 40 wide, at theta 168 (`frame_upper.stop_pad_theta`, `frame_upper.stop_pad_width`; 18.66 clear of nut housing a); arm route open (the Designer's flat bar under rail a enters bracket_anchor_a by 17.94 mm2 at theta 168) | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `frame_upper.descent_arm_*`, `jackscrew.*` | ASSUMED (Design Note 37 C3; Designer 1.5 (b) sign-off FIX 6 width; research/sean/cr_scratch/step1.5_engineer_spec_fixes.md correction 5) |
```

6. Echo Site Registry, member tops row, line 917, fragment. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 21.
Old:
```
| Member tops **1225 z_A** (members a, b: 12 + frame_upper.member_length 1213; member c: 0 + frame_upper.member_length_rail 1225) = jackscrew.top_guide_z 1165 + profile.height 60
```
New:
```
| Member tops **1935.5 z_A** (members a, b: 12 + frame_upper.member_length 1923.5; member c: 0 + frame_upper.member_length_rail 1935.5) = jackscrew.top_guide_z 1875.5 + profile.height 60; steel-tube columns continue as the tie-post rows to the tie plate underside 1987.40 z_A (Design Note 37 addendum, columns)
```

7. Detail 1.3, Load cases, Static line, line 315. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 10, research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md item 1.
Old:
```
- Static: W down, W = ring + drill + gear + three NEMA 23 + nuts + drill-to-ring bearing + three pinions + gear hub + two guide bushings with housings + the drill top-end block (drill.top_block_mass, moving; Loftsman 1.3 (e) LF1.3-2, Designer 1.3 (h) r2 pick 7) (overlay masses, ASSUMED until Q2, DN23-d and batch 2 B2-6 are answered; 24.25 kg at the 1.3 (a) values, Designer 1.3 (a) Correction 1; 26.25 kg with the block from S3 r3: WOB max 1287.05 N, S3-2 least margin 3.97 unchanged).
```
New:
```
- Static: W down, W = drill (35.16 kg steel PSRU) + lobed ring + three support boxes + three NEMA 23 + three NEMA 17 + six pinions + nuts + three rail carriages + six stub shafts + twelve bronze bushings + six jaw couplings + stabilizer ring with carriers and rollers (3.85 kg) + hexapod hanger (17.50 kg, Design Note 37 B3) (S3 r10 load_cases.W_kg; 71.45 kg, 50.10 kg without stabilizer and hanger; overlay masses ASSUMED; Loftsman 1.5 (a) 2.1 term list; research/sean/cr_scratch/step1.5_engineer_spec_fixes.md correction 1).
```

8. Detail 1.3, Load cases, Stall thrust line, line 318. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 11.
Old:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T_hold eta / lead (NEMA 17 holding torque, `jackscrew.lead` and `jackscrew.efficiency` stated, all ASSUMED). It applies in both directions and is independent of the cut (a crash at the end of travel).
```
New:
```
- Stall thrust: the axial force the three lift motors deliver at stall, F_stall = 3 x 2 pi T eta / lead, eta from the thread friction at both ends of `jackscrew.thread_mu`; the S3 table governs at the torque each case runs at (Design Note 37 A9 with the addendum). Stall down (ring driven onto an obstruction under the tip, full current T 0.6 N m): screw below the nut in tension (S3-1), kept parts 3 F_stall + W, iris mesh and race 3 F_stall + ring-side weight; 999.98 to 1228.32 N total at Tr14x3. Stall up (homing into the top stop at the 0.45 N m cap, `liftmotor.stall_torque_up`, 1A): compression (S3-2), 749.99 to 921.24 N total; Quinn's 933 N inside it.
- Lateral: 100 N at the tip with W and T only (severing, Design Note 37 A8, load-case premise); the tilt couple 100 x 846.5 / (1.5 x 205) = 275.28 N adds to the worst screw and lifts the opposite one (W / 3 - couple = -41.65 N) (case static_lateral, S3-2 and the S3-1 flag lint).
```

9. Detail 1.3, paragraph after the load cases, line 319. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 12, research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md item 2.
Old:
```
Every lifting case (static, capture lift, retract, stall up at the top of travel) puts the screw below the nut in compression; S3-2 covers them. With the overlay T8x8 the cut case cannot be driven: the largest WOB at holding torque is F_stall + W = 874 N (Designer 1.3 (a) Correction 6).
```
New:
```
Every lifting case (static, capture lift, retract, static lateral, stall up) puts the screw below the nut in compression (flag s3_2, S3-2); the stall-down fault and the unloaded screw of static_lateral put it in tension (flag s3_1, S3-1); the case-flag lint works per screw at the worst azimuth (Design Note 37 A4; Systems Engineer 1.5 (b) FIX 11). On the fix-pass overlay (W 71.45 kg, Tr14x3, stall_up at 0.45 N m) S3-2 reads static 13.59, capture 11.87, retract 9.52, static_lateral 6.24, stall_up 10.34 against SF 3 (DERIVED; P_cr 3175.57 N).
```

10. Detail 1.3, check row S3-1, line 323. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 13, research/sean/cr_scratch/step1.5_systems_engineer_spec_signoff.md item 3.
Old:
```
| S3-1 | Sign: the screw segment from nut to anchor is in tension in the cut case at every nut position from the S1 poses | Spec as drawn (bottom anchor) | Anchor moved to the top guide (screw hung from the top); cut arrow drawn -Z (1.3 P4: reads the drawn bearing line anchor_bearing_c:line, held by K5 M1 to M5, and the cut arrow by K8 points) | [DN23] |
```
New:
```
| S3-1 | Sign: the screw segment from nut to anchor is in tension in the stall-down fault at every nut position from the S1 poses (re-based from the retired cut case, Design Note 37 A4), plus the case-flag lint per screw at the worst azimuth: a case carries s3_2 when any screw is in compression and tension with s3_1 when any screw is in tension (static_lateral carries both: 508.91 N compression, 41.65 N tension at W 71.45 kg) | Spec as drawn (bottom anchor) | Anchor moved to the top guide; stall-down arrow drawn -Z; a load case with neither flag; static_lateral with s3_2 only while the couple exceeds W/3 (reads the drawn bearing line anchor_bearing_c:line and the arrow load_stall_down by K8 points) | [DN23]; Design Note 37 A4; Systems Engineer 1.5 (b) FIX 11 |
```

11. Detail 1.5, check row S6-6 fragment. Amends research/sean/cr_scratch/step1.5_systems_engineer_spec_signoff.md item 2 New, S6-6 row; apply after it.
Old:
```
at stop contact every other moving body clears fixed parts by g_min 10; the top-tie clearance is at least the overtravel + 10 | Fixture from the spec | Stop faces removed (first contact on the top tie); top-tie clearance below the overtravel + 10 |
```
New:
```
stop: nut-housing top annulus on the stop sleeve under the top-guide block, overtravel `jackscrew.top_stop_overtravel` 5; at stop contact every other moving body clears fixed parts by g_min 10, the tie plate included (underside 1987.40 z_A = support-box top at park + 5 + 10; dry run 10.00, Designer 1.5 (b) sign-off FIX 2, FIX 3) | Fixture from the spec | Stop faces removed (first contact on the tie plate); tie-plate underside at 1981.25 z_A |
```

12. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_systems_engineer_spec_signoff.md item 2 New, S6-8 row; supersedes research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md item 6.
Old:
```
| S6-8 | Ring-guide displacement gate at the named pose (severing pose capture_end under A8, or every pose capture_end to park, per Sean's ruling on option 2A)
```
New:
```
| S6-8 | Ring-guide displacement gate at every pose capture_end to park, governing at park (Sean took 2E, not 2A); steel-tube 60 x 60 x 4 columns with fixed bases, tops tied by the plate: 0.227 / 0.232 mm against 0.30 (Designer 1.5 (b) sign-off FIX 4; premise: moment-fixed column base, B column base pinned); 30-6060 models reported (1.117 / 1.208, Loftsman 1.5 (b) sign-off FIX 8)
```

13. Detail 1.5, Reported line, hanger fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec.md item 8 New; apply after it. Supersedes research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md item 5.
Old:
```
hanger stiffness struts only 25.4 and Loftsman 13.0 N/µm against 22.5
```
New:
```
hanger stiffness on the drawn stand-in (drop 742, bottom nodes r 145), struts only 26.76 N/µm, six-DOF 26.3 at r 125, Loftsman 1.5 (a) geometry 13.0, against 22.5
```
