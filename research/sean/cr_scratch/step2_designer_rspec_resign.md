## Corrections to the brief

1. My R1d bolt values were computed at the old N5. Design Note 47 addendum 3 (i) carries them, but they are not at W 78.88 kg:
   - R1d gave feet a/b 876.7 N (Mx 241.94, My 49.38 N m) and foot c 669.1 N (Mx 125.06, My 179.62). Each moment divided by its live lever gives F = 1974.6 N, the N5 at W 76.08 kg, where it should have been 2002.10 N (DERIVED, dry.log).
   - At the live W 82.51 kg (N5 2037.72 N), S6-13 measures a/b 904.8 N, SF 1.94, and c 690.4 N, SF 2.54, against the 1755 N lip capacity (MEASURED, dry.log).
   - The ruled SF 2.00 (a/b) and 2.62 (c) restate to 1.94 and 2.54 for STOP M2-R (Design Note 47 addendum 2 (h) restatement). Both still pass the gate.
2. Engineer Correction 3 says SF 2.62 "sits between" the corner bound and the signed-elastic value. It does not: 2.62 is the same corner bound taken at the old N5 (correction 1). The gate's corner bound, 690.4 N and SF 2.54, is the value of record. NOTE closed.
3. FIX 2 asked for the overlay leaves frame_upper.foot_moment_x and foot_moment_y. The fix pass instead computes Mx and My in S6-13 from the filed pad r, pad theta and bolt points (Engineer Correction 4). That gives one source for a geometric value. Accepted in place of the leaves.
4. FIX 3 item 5 asked for an S1 part-list or figure entry for the six struts. S1 has no part_list. The S1 not_drawn entry now names the six drawn strut rows hanger_90_30 to hanger_330_30 (s1_spec l.183). Accepted (Engineer Correction 6).

## FIX status

| FIX | Status | Control or measurement |
|---|---|---|
| FIX 1 guard ends | CLOSED | gear_guard_1/2/3 plan_poly in S1, S2, S3, S6 (s1 l.1955, s2 l.2304, s3 l.2087, s6 l.3082 and the two other segments in each file): both end pairs take t ±(pinion.outer_diameter / 2 + guard.end_gap); the far end has the sign reversed. Band end t 42.995 (MEASURED from the overlay). Angle from the box radial: 14.476 deg at r 172 and 14.306 at r 174 (DERIVED). Plan gap to the pinion envelope (t 32.995): 10.0 (DERIVED). Chord vertices sit at +20 and at +100 (= next box −20), so the shortest end piece is 5.5 deg. Keys: pinion.outer_diameter, guard.end_gap, guard.return_wall, guard.end_angle. Overlay leaves end_gap 10, return_wall and end_angle are filed ASSUMED (proposed_params l.567 to 569). Shape text matches. Return walls and end angles appear in the not_drawn entry and the figure_note of S1, S2 and S6. K7-Z15, K7-B33 and K7-B40 cleared in selected 3 (MEASURED by the Engineer). K7-Z10 (gear_guard_2\|ring 5.48) clears at the S1/S2 redraw on the new outline, per the fix pass. |
| FIX 2 biaxial gate | CLOSED | checks_s6._bolt_tmax: T = Mx·y_max/Σy² + My·x_max/Σx² about the bolt-point centroid, with Mx = F\|dy\| and My = F\|dx\| taken from the pad point. s6_13_spec_issues has 0 issues and 3 chains (MEASURED, dry.log). a/b: centroid (∓232, 137), 8 bolts at x ±217/±247 and y 47/77/197/227, 904.8 N. c: centroid (0, −249.83), 12 bolts, 690.4 N. Planted B: S6-13-B3 (4 bolts) and S6-13-B4 (slot_x 0, "foot a: bolt T_max inf N over 8 bolts") fire on their own plants, and sibling_lint is 0 (Engineer selected 3). |
| FIX 3 part lists | CLOSED | Item 1: the S2 one-pad not_drawn entry is gone. Item 2: the S2 part list gives pads, posts and arms as three rows each, with the duplicate arm entry merged. Item 3: S2 entries for foot_plate_a/b/c, foot_bolt_a/b/c, park_pin, lug, block, gear_guard_1/2/3 and hood_23c. Item 4: the S2 hanger not_drawn reason and figure_note are restated, and "30 and 270" and "stand-in" are gone from the figure_note. Item 5: correction 4. Item 6: the S3 part list has gear_guard_2, coupling_sleeve_c and foot_plate_c. Item 7: the S6 inset part-list row lists descent_arm/_b/_c, descent_stop_post/_b/_c and descent_stop/_b/_c. The K4 not_drawn and figure_note families were in --fast at 111/113 Z; the two Z misses are the S6-4 and S6-VERD redraw items (MEASURED by the Engineer). |
| FIX 4 deferred values | CLOSED | Overlay leaves on file, ASSUMED: park_pin.plunger, knob_d 30, collar, flag, switch_body [31, 31, 70], switch_cam; guard.lid_z_F, bay, interlock. The not_drawn owner fields in S1, S2 and S6 read "values on file (...); rows at the drawing pass". |

Class repeats among my FIXes: none. All four are closed.

## New findings from the fix pass

None in the Designer's scope. The chevron carriers, the L-shaped lug, the M16 friction-grip strut texts and the S1 strut rows (48.3 × 4.0) agree with R1d and R1j.

### NOTE N1 (class of FIX 3; the fix pass did not introduce it; for the orchestrator)

- The two S2 strut rows are wrong in text only:
  - hanger_90_30 (s2_spec l.1300) and hanger_90_150 (l.1320) still have the shape text "steel tube strut 42.4 x 4.0 ... (S6 stand-in, Design Note 37 B3; M1 s15r1 S2 F4)".
  - Their neighbour sources (l.1313, l.1333) read "stand-in struts share the top node".
  - The s2_plan.py legend (l.328) reads "S6 stand-in hanger struts".
- The geometry reads hanger.strut_od 48.3 (D9 B), so the plan strip is right. The text contradicts D9 B and the S2 not_drawn reason the fix pass wrote under FIX 3 item 4.
- The text has been the same since 0175d0f (pf_r\pre\s2_spec.yaml, 2 hits; live, 2 hits; MEASURED). I signed "hexapod rows" at R1s without reading the S2 pair.
- Fix text for the S2 redraw:
  - shape: "steel tube strut 48.3 x 4.0 (designed hanger, Design Note 46 D9 B) from the ring-lobe node at theta 90 (r 235) down to the stabilizer node at theta 30 [150] (r 140), in the load and collet sector: its projected strip drawn phantom";
  - neighbour source: "designed struts share the top node at theta 90 (M16 friction-grip joints, S6)";
  - legend: "phantom, brown: hanger struts 90-30 and 90-150 (the load-sector pair)".
- No coordinate is set, so no dry run is needed. The S2 K4 shape controls run at the redraw.

## Verdict

SIGNED. FIX 1 to FIX 4 are closed. N1 goes to the orchestrator as a class repeat of FIX 3 (text only, carried to the S2 redraw). The SF restatement 1.94 / 2.54 (correction 1) goes to STOP M2-R.

## Runs

- One read-only arithmetic run: D:\Unleashed Robotics\_scratch\cutjig\open2\r1r_des\dry.py, log dry.log. It imports checks_s6 and evaluates s6_13_spec_issues and _bolt_tmax on the live overlay; nothing is written.
- No check_sketch.py run. No control selection.
- TMP held 2 entries before and 2 after (MEASURED).
- The process exited by itself.

## Gameplan lines to change

none
