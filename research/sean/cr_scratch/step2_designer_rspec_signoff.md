## Corrections to the brief

1. W in newtons. The R0 table converted 76.0759 kg at g 9.80665, giving 746.05 N; the harness uses 9.81, giving 746.31 N (DERIVED). The loads() values stand: W 746.31 N, 248.77 N per screw, N5 1974.63 N (MEASURED by the Engineer, rspec 8.1). On Engineer item 6.1, the Designer side is "accept the loads() values". The ruled 1974.37 N in Design Note 47 addendum (c) is the same quantity at the other g.
2. Guard band ends in R0 1.5 read "fastened to the box side plates". The side plates start at supportbox.inner_plate_r_in 178.83 (ASSUMED), and the band lies at r 172 to 174, so no band end meets a side plate in plan. The band-end shape text is a geometric error in R0. FIX 1 replaces it.
3. Bolt-group method (Engineer 8.7 item 3). The R0 values 462.4 N and 963.7 N are biaxial: Mx 116.07 N m on the y rows plus My 28.70 N m on the x ±15 slots, elastic about the centroid (DERIVED, dry.log). The Engineer's 229.9 N and 479.2 N put the resultant 119.57 N m on the y lever only, which drops the My term (DERIVED, dry.log). Design Note 47 addendum (a) states SF 3.79 and 1.82, which are the biaxial figures. FIX 2.
4. The nut press pads and rear nut shoulder screw stay omit deferred to Step 4c (Engineer correction 6). R0 1.12 (b) said off_plane; the deferral to Step 4c stands, because the nut housing is not drawn.
5. S2-7 azimuth tolerance tol_deg 0.1 (Engineer item 6.3) equals the S2-1 azimuth tolerance, also 0.1 (MEASURED, s2_spec l.76). Confirmed. install.hook_height_min filed ASSUMED with Sean's words cited (item 6.2): accepted.

## Verdict

NOT SIGNED. Four FIXes. Everything not listed under a FIX signs as filed, against R0 sections 1.1 to 1.13:
- the overlay leaves;
- the pad rows;
- the S3 omits;
- the S4 literals;
- the S6 chains;
- the hexapod rows;
- the K7 relief rows;
- the mass-report items.

## FIX 1. Gear guard band ends against the pinions (ruling on Engineer 8.5 item 3, 8.7 item 1)

Measurement:
- At each band end, the band (r 172 to 174, ends at t ±30 from the box radial) overlaps the drawn pinion envelope by 6.087 mm² in plan (MEASURED, Engineer S2). Dry run: 3.0 × 2 = 6.0 (DERIVED).
- The drawn envelope is t ±33 out to r 177.33 (pinion.outer_diameter / 2, pinion.r_heel + pinion.hub_length) (DERIVED).
- On the true shape the hub is D30 (t ±15), 15 from the old band end. The pinion blank back face at r 168.83 sits 3.17 radially inside the band's inner face at r 172 (DERIVED). A spinning pinion 3.17 from a polycarbonate edge is poor practice even where the envelope did not flag it.

Ruling: the band ends move outboard of the pinion envelope by g_min 10, and each end closes to its box through a return wall and a steel angle.

| Item | Value | Status |
|---|---|---|
| guard.end_gap (new) | 10 mm | ASSUMED (K7 g_min seed) |
| band end t | ±(pinion.outer_diameter / 2 + guard.end_gap) = ±43.0 | DERIVED |
| band end angle from the box radial | 14.478 deg at r 172, 14.308 deg at r 174 | DERIVED, dry.log |
| plan gap, band end to pinion envelope (drill and iris) | 10.0 mm | DERIVED |
| guard.return_wall (new) | 2 mm polycarbonate, radial, t ±43 to ±45, r 172 to 198, band height | ASSUMED |
| guard.end_angle (new) | steel angle 20 × 20 × 2, r 190 to 198, t ±30 to ±45, M4 × 2 into the side-plate outer face (supportbox.half_width 30) | ASSUMED |
| angle to pinion envelope | 12.67 mm radial (190 − 177.33) | DERIVED |

Spec edits, wherever a band-end vertex expression names `supportbox.half_width` (gear_guard_1/2/3 plan_poly in S1, S2, S3 inset and S6 inset):
- Replace `supportbox.half_width` with `(pinion.outer_diameter / 2 + guard.end_gap)`.
- Keys gain pinion.outer_diameter and guard.end_gap.
- Shape text: "ends 10 outboard of the pinion envelope (t ±43), each closed to its box by a radial return wall r 172 to 198 and a steel angle on the side-plate outer face".
- The next chord vertex at pinion.angle + 15 sits 0.52 deg past the new end at r 172. Move it to +20 so no piece is shorter than 1 deg.
- The return wall and angle enter the not_drawn list as part of "gear-guard lid, raised bays and interlock switches" (FIX 4), drawn at the drawing pass.

Expected effect: the plan overlap goes to a 10.0 gap, clearing K7-Z10, K7-Z15, CUTC-Z and the 11 K7 B count mismatches the Engineer lists (re-measure at the redraw).

S3 gear guard 1 moves to a band end at theta 104.48 (x −43.3 at r 173, DERIVED), still inside the 60 band. It stays a beyond row and is drawn with the FIX 4 lid values.

## FIX 2. S6-13 bolt-group gate: biaxial

Measurement:
- S6-13 gates on M_bound · y_max / Σy², giving 479.2 N at 249.2 N m (MEASURED, rspec 8.4).
- Member a carries Mx 116.07 and My 28.70 N m (DERIVED, R0 1.2). The My term on the ±15 slots adds 239.2 N at 119.57 N m (DERIVED).

Edit:
- New overlay leaves:
  - frame_upper.foot_moment_x 116.07 N m (DERIVED, R0 1.2);
  - frame_upper.foot_moment_y 28.70 N m (DERIVED, R0 1.2).
- foot_moment stays the resultant.
- S6-13 computes T_max = Mx · y_max / Σy² + My · x_max / Σx² over the bolt points (rows foot_bolt_rows × slot x ±foot_bolt_slot_x).
- At the one-pad bound, both components scale by foot_moment_one_pad / foot_moment.

Dry run (dry.log, DERIVED):

| Case | Old gate (y only) | Biaxial | SF elastic on 1755 N |
|---|---|---|---|
| 8 × M8, ±60 / ±90, member 119.57 N m | 229.9 N | 462.4 N | 3.80 |
| 8 × M8, ±60 / ±90, one-pad 249.2 N m | 479.2 N | 963.7 N | 1.82 |
| B3 4 × M8 ±20, one-pad | 3115.0 N | 4020.7 N | 0.44 |

- Z stays clean, since 963.7 is at most 1755.
- B3 still fires; its reason text changes to 4020.7 N.
- A heel-pivot model (plate edges x ±45, y ±105) gives 263.3 N and 548.8 N (DERIVED, dry.log). The centroid biaxial value bounds it, which is the basis Sean ruled under.

## FIX 3. Part lists and not_drawn entries that contradict the drawn rows (detail 1 common (b))

Measurements are line numbers as read today.

1. S2 not_drawn l.120: "descent-stop pads at jackscrew.angle[0] and [2]", reason "declined by Sean ... one pad". Rows descent_stop_b and _c exist (l.839, l.945). Delete the entry.
2. S2 part_list l.184 to l.185 and l.200 name "descent-stop pad (one)" and single rows. Change to:
   - "descent-stop pads (three)", row "descent_stop, descent_stop_b, descent_stop_c";
   - posts "descent_stop_post, descent_stop_post_b, descent_stop_post_c";
   - arms "descent_arm, descent_arm_b, descent_arm_c".
   The duplicate "descent-stop arm" entry (l.200) merges into the arms entry.
3. S2 part_list (52 entries) has no entry for the drawn foot_plate_a/b and foot_bolt_a/b, park_pin, park_pin_lug, park_pin_block, gear_guard_1/2/3 and hood_23c. Add one entry each, worded as the S6 part list l.194 to l.197.
4. S2 not_drawn and figure_note:
   - Not_drawn: "stabilizer rollers and hanger struts 210-150, 210-270, 330-270, 330-30", reason "stand-in owned by The Designer (Design Note 37 B3)". D9 B removed the stand-in. New reason: "the four struts away from the sector and the rollers: drawn in S6 (designed hanger, Design Note 46 D9 B); S2 draws the two struts at the theta 90 node".
   - figure_note: drop "descent-stop pads at 30 and 270 (one pad, Design Notes 27); ", and replace "(S6, stand-in)" with "(S6)".
5. S1 not_drawn l.183: "stabilizer rollers and the hexapod hanger (six struts)", reason "the six strut rows enter S1 from S6 ... at the 2.R S1 drawing pass". The six hanger rows are in S1 now (hanger_90_30 l.2183). Change to part "stabilizer rollers", reason "drawn in S6 (plan inset and section)", and add a part-list or figure entry for the six struts as drawn rows.
6. S3 part_list has no entry for the cut rows gear_guard_2 (l.2108) and coupling_sleeve_c (l.2274). Add "gear-guard segment 2 (cut at theta 270)", row gear_guard_2, and "coupling sleeve c (cut, two walls)", row coupling_sleeve_c.
7. S6 part_list l.192 names "descent arm, post and pad" with rows descent_arm, descent_stop_post, descent_stop only. Add rows descent_arm_b/_c, descent_stop_post_b/_c and descent_stop_b/_c, with the text "descent arms, posts and pads a, b, c".

Each item is text or a row list, with no coordinate set. The Engineer's K4 not_drawn and figure_note checks are the dry run at the fix pass.

## FIX 4. Deferred Designer values (Engineer 8.7 item 2)

These close the three deferred not_drawn entries. They become rows at the drawing pass. All values are ASSUMED unless tagged.

Park pin hardware (member-a frame: s radial, t tangential, −t clockwise; pin axis 1840.34 z_S, DERIVED):

| Item | Value |
|---|---|
| park_pin.plunger | lift-and-turn index plunger, M16 × 1.5 body threaded into the block, D16 pin |
| park_pin.knob_d | 30; knob s 304 to 354, t −50 ± 15; theta 139.60 to 144.35, r 355.7 to 359.9 (DERIVED, dry2.log) |
| park_pin.collar | D24 × 6 steel collar on the pin at s 306 to 312 |
| park_pin.flag | 40 × 8 × 2 aluminium bar across the knob end; green face along the bar's long side shows when vertical (pin in), red when horizontal (pin out) |
| park_pin.switch_body | 31 × 31 × 70 positive-opening safety switch, roller plunger (IEC 60947-5-1 class), under the block: s 284 to 315, t −35 to −65, z_S 1820.34 to 1750.34; roller up to the collar |
| switch corners | theta 137.11 to 143.66 (DERIVED, dry2.log), outside the sector edge 135 |

Gear-guard lid, bays and mounts (z_F is drill-relative, cap top 0; ring top z_F −76.00, DERIVED from supportbox.top_above_tip and top_above_ring_top):

| Item | Value |
|---|---|
| guard.lid_z_F | 44 to 46 (unchanged) = ring top +120 to +122 (DERIVED), on the band top |
| guard.bay | roof r 140 to 180, z_F 96 to 98, side walls t ±43 to ±45 from z_F 46 to 98; roof 11.94 above the box top z_F 84.06 (DERIVED); outboard skirt at r 178 to 180 down to z_F 85.06, 1.0 above the plate top |
| bay span at the box | 18.75 deg each side at r 140, 14.48 deg at r 180 (DERIVED, dry2.log) |
| guard.switch | coded magnetic interlock, body 25 × 88 × 13, one per segment on the FIX 1 steel angle at the segment's leading end; actuator on the return wall |
| guard.lid_mount | lid fastened to the bay walls; no separate frame |

The bay lies in the theta 90 sector at ring height (1872 to 1994 z_S, R0 section 2). This is the S2-5b moving-part relief, as for the ring.

With these values, the not_drawn owner fields "knob diameter and switch body not on file" and "lid z_F frame and switch mounts not on file" close. The entries become rows, or stay as not_drawn with a resolution reason, at the drawing pass.

## Shape-text and part-list check against R0

| R0 part | Rows and not_drawn as filed | Result |
|---|---|---|
| 1.1 pads a, b, c | S1, S2, S6 rows; S3 off_plane b, c; S1 no ring C for pad c (bore band, 17.774 MEASURED) | signed; S2 and S6 part lists under FIX 3 |
| 1.2 foot plates, 8 × M8 | rows S1, S2, S6; S3 off_plane; moment branch S6-13 | signed after FIX 2 and FIX 3 item 3 |
| 1.3 pad coplanarity | S1-8 at 0.05; shim packs not_drawn (fitting) | signed |
| 1.4 park pin | rows S1, S2, S6; S3, S4 off_plane; chain S6-14 closed | signed; knob, switch, flag under FIX 4 |
| 1.5 gear guard | band rows S1, S2, S3, S6; K7 relief per Design Note 47 addendum (b) | NOT SIGNED: FIX 1, FIX 3 item 6, FIX 4 |
| 1.6 strike hood | S2, S6 rows; S1 off_plane | signed |
| 1.7 coupling sleeves | S1 a, b; S3 a, b inset, c cut; S2 not_drawn | signed after FIX 3 item 6 |
| 1.8 hoist | S1 not_drawn, shop equipment | signed |
| 1.9 camera | S1, S6 rows; S2 not_drawn | signed |
| 1.10 hexapod 48.3 × 4 | six S6 rows; S1 rows; S6-12 gate; clevis deferred | signed after FIX 3 items 4, 5 |
| 1.11 D13 (ii), D12 A | stall_torque_up expr, S3-2-B5, nut 0.14 | signed |
| 1.12 collet foot key, nut.pad_angle | overlay leaves; nut pads and rear screw deferred Step 4c | signed |
| 1.13 W terms | S3 W_kg expr, s1_mass_report masses(), 76.0762 kg at every pose (MEASURED) | signed |

## Runs

- Two arithmetic dry runs, dry.py and dry2.py, are under D:\Unleashed Robotics\_scratch\cutjig\open2\r1s_des\, with logs alongside.
- No check_sketch.py run. No control selection.
- TMP held 2 entries before and 2 after (MEASURED).
- Every process started here exited by itself.

## Gameplan lines to change

none
