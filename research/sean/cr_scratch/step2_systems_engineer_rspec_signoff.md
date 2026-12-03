## Corrections to the brief

1. The brief names "landing_b with the foot-moment branch". On the live spec, landing_a and landing_b both carry the branch (s6_spec.yaml chains landing_a l.3515 to 3516, landing_b l.3524 to 3525, MEASURED). landing_c carries none (FIX 3).
2. S6-14's rule text (s6_spec.yaml s6_checks S6-14) lists "anchor a, screw a" with no bearing. The chain itself has anchor_a|anchor_bearing_a and anchor_bearing_a|screw_a, and R1b section 8.3 lists the bearing (MEASURED). See FIX 4.

## Verdict

**NOT SIGNED.** 6 FIX, 5 NOTE.

| Item | Status |
|---|---|
| S3 load cases at W 76.08 kg | signed: every literal re-derived (section 1) |
| S6-12 hanger gate | signed with NOTE N1 |
| S6-13 landing chains and foot moment | FIX 1, 2, 3 |
| S6-14 park-pin chain | FIX 4, 5, 6 |

Dry-run scripts and logs are in D:\Unleashed Robotics\_scratch\cutjig\open2\r1s_sys\: dry.py / dry.log for the values, lint.py / lint.log for the chain lint. They read docs/sketches and write nothing there. TMP held 2 entries before and 2 after (MEASURED). docs/sketches/__pycache__ has no file newer than 2026-12-01 (MEASURED).

## 1 S3 load cases at W 76.08 kg

W is 76.0762 kg, 746.31 N, 248.77 N per screw (MEASURED by The Engineer, loads()). The checks below use g 9.81, and each result is DERIVED from the s3_spec.yaml load_cases literals.

| Case | Spec literal | Check |
|---|---|---|
| static | 248.77 / 373.15 | 746.31 / 3, / 2: holds |
| capture_lift | 282.78 / 424.17 | (76.0762 + 10.4) x 9.81 = 848.33 N: holds |
| retract_bind | 348.77 / 523.15 | (746.31 + 300) / 3, / 2: holds; matches Design Note 46 addendum 2 (f) ("never with the core") |
| static_lateral | 524.05 / 786.08, tension 26.52 | 248.77 + 275.28; 373.15 + 412.93; 275.28 - 248.77 = 26.51 (rounding): holds |
| stall_down | 409.44 / 333.33; N5 1974.63 / 1746.29 | 3 x 409.44 + 746.31 = 1974.63: holds |
| stall_down iris_mesh_race | 1629.71 / 1401.37; 543.24 per pinion | ring side 40.9162 x 9.81 = 401.39 N; 1228.32 + 401.39: holds. Race 0.581 x 1629.71 / 997.7 = 0.949, matching Design Note 47 addendum (c) |
| stall_up | 409.44 / 333.33 at stall_torque_up = holding (D13 (ii)); uplift 482.01 / 566.87 | 1228.32 - 746.31 = 482.01; CF-PC drill (35.16 - 26.51) x 9.81 = 84.86 N more: holds |

- W_kg and ring_side_kg add exactly the five ring-side masses of Design Note 47 addendum (c) and Designer R0 1.13. The fixed items are left out: pad sets, foot plates, park-pin fixed parts and sleeves.
- The 0.26 N gap between N5 1974.63 (loads()) and the ruled 1974.37 (DERIVED) is arithmetic in the ruled figure. The foot moment at the one-pad bound moves from 249.20 to 249.24 N m (DERIVED). No ruled number changes class. I concur with The Engineer's item 6.1 recommendation.

## 2 S6 chains as a system

At every capture, landing on the pads at full current (Design Note 47 addendum (d)) puts N5 = 3 F_stall + W into the pads. The two parts of that load close differently:
- 3 F_stall, 1228.32 N, is 62.2 percent of N5 (DERIVED). It is self-equilibrated: the nuts pull the ring down onto the pads, the pads push up through the members, and the screws in tension return the load through the anchors.
- Only W, 746.31 N, goes to ground.

The ruling calls this a "landing-loop chain" (Design Note 46 D5 B). As filed, the three landing chains are open and end at the base, so the screw half of the loop is in no landing chain. FIX 2 closes them.

## 3 FIX

### FIX 1. S6-13 bolt-group gate leaves out the My term: gate 479.2 N against the ruled 963.7 N

**Finding.** `checks_s6._bolt_tmax` computes T_max = M y_max / sum(y_i^2) with the whole moment about one axis. The pad offset from member a has two components, dx -30.3 and dy 122.53 mm (Designer R0 Correction 1, DERIVED), and |d| = 126.22 = descent.pad_member_offset (DERIVED, dry.log).
- The bolt group is long in y (rows ±60, ±90) and narrow in x (slots ±15).
- My = N5 x |dx| loads that ±15 mm lever. At the one-pad bound it adds 498.4 N per corner bolt (DERIVED).

**Dry run (dry.log, DERIVED).** Elastic about the centroid, heel ignored, 8 bolts at (±15, ±60 / ±90):

| Case | Gate as filed (uniaxial) | Biaxial (Mx y / Σy² + My x / Σx²) | Designer R0 1.2 table |
|---|---|---|---|
| 119.57 N m | 229.9 N, SF 7.63 | 462.4 N, SF 3.80 | 462.4 N, SF 3.79 |
| one-pad 249.2 N m | 479.2 N, SF 3.66 | 963.7 N, SF 1.82 | 963.7 N, SF 1.82 |
| 4 x M8 ±60, 119.57 | n/a | 962.0 N | 962.0 N |
| 4 x M8 ±40, 119.57 | n/a | 1203.9 N | 1203.8 N |
| 4 x M8 ±60, one-pad | n/a | 2005.0 N, SF 0.88 | 2004.9 N, SF 0.88 |

- The biaxial form reproduces every row of the Designer's table. The Designer's 462.4 N is therefore the correct method, and the S6-13 measured value of SF 3.66 contradicts the ruled "1.82 at the one-pad bound" (Design Note 47 addendum (a)).
- R1b 8.4 note and 8.7 item 3 call the difference a method question for The Designer. It is the missing My term.

**Fix.**
- (a) Add overlay leaves frame_upper.foot_moment_dx -30.3 and frame_upper.foot_moment_dy 122.53 (DERIVED, Designer R0 Correction 1), with an expr check that hypot equals descent.pad_member_offset within 0.05.
- (b) `_bolt_tmax` takes the bolt points (±frame_upper.foot_bolt_slot_x, ±rows) and splits M_bound into Mx = M dy / |d| and My = M |dx| / |d|. It returns Mx y_max / Σy² + My x_max / Σx².
- (c) S6-13 Z expects 963.7 N against 1755 N (DERIVED). The B3 reading becomes 4021.0 N (DERIVED; 3115.0 uniaxial, MEASURED by The Engineer).
- (d) New red control S6-13-B4: planted foot_moment_dx 0 against a Z expectation of 963.7. Pre-change it is silent: the filed gate reads 479.2 in both cases. Post-change the measured value is 479.2, not 963.7, so the planted control fires.

The Designer states one open point at the drawing pass: whether dx is measured to the member centre or to the bolt-group centroid. The slots fall at +20.3 / -9.7 about the column a centre, so the centroid sits 5.3 mm off it in x (Designer R0 1.2, DERIVED). At the one-pad bound:
- Centroid on the pad side: 876.5 N, SF 2.00.
- Centroid away from the pad: 1050.9 N, SF 1.67.

Both are within 1755 N (DERIVED, dry.log).

### FIX 2. Landing chains are open; the ruled landing loop does not close through the screws

**Finding.**
- landing_a, landing_b and landing_c are in chain_closure.open and end at base_plate or base_frame (MEASURED, s6_spec.yaml l.3546).
- The 1228.32 N screw-tension share of N5 (DERIVED) leaves through the anchors. No landing chain carries that return: ring|nut_housing (face, down sense), nut|screw, screw|anchor locknut, anchor to bracket to member.
- The stall_down chain certifies those links, but it closes through the core, so it does not close the pad loop.
- The landing_a and landing_b moment branches end at base_frame while their main paths end at base_plate. The couple (bolt tension into base_frame, heel onto base_plate) has no base_plate|base_frame link in those chains.
- landing_c ends at base_frame.

**Fix.**
- Move landing_a, landing_b and landing_c to chain_closure.closed.
- landing_a main path: ring, descent_stop, post, arm, frame_upper_a, foot_plate_a, base_plate, base_frame, frame_upper_c, screw_c (S3-3 segment anchor_locknut_c to frame_upper_c), nut_c, nut_housing_c (S3-3 segment nut_c|nut_housing_c, face), ring.
- landing_a parallels:
  - screw_a ends on frame_upper_a.
  - screw_b runs on through frame_upper_b and foot_plate_b and ends on base_plate.
  - Both use the stall_down certifiers with SYM.
- landing_a branch foot_moment_a takes closes_on base_frame.
- landing_b mirrors landing_a.
- landing_c main path: ring, pad c, post c, arm c, frame_upper_c, screw_c, nut_c, nut_housing_c, ring. Parallels screw_a and screw_b each run ring to foot_plate to base_plate to base_frame and end on frame_upper_c.
- S6-13's rule text names the closure.

**Dry run (lint.log, chain_continuity_issues on a scratch copy of the spec).**
- Live spec: clean.
- Proposed landing_a and landing_c: clean.
- Red, landing_a without frame_upper_c|screw_c: fires "main path broken between base_frame|frame_upper_c and screw_c|nut_c".

This FIX sets no value.

### FIX 3. Member c landing foot is unrated at the one-pad bound

**Finding.**
- The one-pad bound puts N5 on any single pad at 126.22 mm offset: 249.2 N m (DERIVED). That bound is the basis of the a and b rating in Design Note 47 addendum (a).
- Pad c is on member c, which stands on the rail through base.column_notch on "4 x M8 into the base frame" (frame_upper.member_material, MEASURED). It has no bolt-pattern keys and no capacity.
- landing_c carries no moment branch, and S6-13 gates `feet: [a, b]` only (MEASURED).
- Indicative figure: a 4 x M8 group at ±60 / ±15 gives 2005.0 N at the one-pad bound, SF 0.88 on the 1755 N lip (DERIVED, dry.log). The pattern is ASSUMED to match a and b, and member c's pattern is not on file.

**Fix.**
- landing_c carries a foot_moment_c branch (frame_upper_c|foot_bolt_c fastened with moment, foot_bolt_c|base_frame thread, closes_on base_frame).
- S6-13 `feet: [a, b, c]`, with member c keys from The Designer at 2.R: frame_upper.foot_c_bolt_count, rows, slot_x and a capacity key.
- Until those keys are filed, S6-13 fails on c with the cause "member c foot pattern not on file". This is a value the Designer owns. The dry run above is the indicative reading.

### FIX 4. park_pin chain mixes load senses and closes through one screw of three

**Finding.**
- The chain carries two cases (s6_spec.yaml l.3534 note): drive up against the pin, 3 F_stall - W = 482.01 N, and drive down, N5 1974.63 N (DERIVED, section 1).
- Its links mix two senses:

| Link | Certifier | Sense |
|---|---|---|
| anchor_a / anchor_bearing_a / screw_a | S3 compression certifiers | up (screw in compression) |
| nut_a\|nut_housing_a | S3-3 segment nut_c\|nut_housing_c, counterbore face | down (screw in tension) |

  As a result, neither case is certified end to end:
  - Up: the nut lifts the housing on the shoulder screws (weight chain, nut_housing_c|nut_screws_c, thread).
  - Down: the screw reacts at the anchor locknut (stall_down chain, S3-3 segment anchor_locknut_c to frame_upper_c).
- The chain closes through screw a only. Screws b and c each carry F_stall, 409.44 N at mu 0.15 (DERIVED), which is two thirds of the motor force. That force returns through members b and c, the base and member a, and no link carries it.

**Fix.**
- Replace park_pin with two closed chains, park_pin_down and park_pin_up. Each has main path ring, lug, pin, block, frame_upper_a, bracket_anchor_a, anchor_a, then the screw a links in its own sense, nut_a, nut_housing_a, ring.
- park_pin_down uses the stall_down certifiers. park_pin_up uses the weight / stall_up certifiers.
- Each chain has parallels screw_b and screw_c that run ring, housing, nut, screw, anchor, member, foot / base and end on frame_upper_a through foot_plate_a and base_plate. Sense per chain as above.
- S6-14 lists both chains, and its rule text names the anchor bearing.
- B controls: one per chain with a wrong-sense certifier planted, for example the up chain with the counterbore face. They are red-first.

This FIX sets no value.

### FIX 5. Park-pin engagement is certified in plan only, at the capture_end figure

**Finding.**
- The S6 figure is at capture_end (s6_spec.yaml l.42, MEASURED). `_s6_cert` reads "(inset)" certifiers as plan contact with no z and no pose (checks_s6.py l.558 to 580, MEASURED).
- At capture_end the lug rides with the ring at 1025.34 z_A, while the pin sits at park, 1780.34 z_A (Designer R0 1.4, DERIVED). The lug|pin and pin|block links therefore certify in plan a contact that is 755 mm apart in z at the figure pose (DERIVED).
- In S1, park_pin_lug|park_pin and park_pin|park_pin_block are class N (s1_spec.yaml l.1894, 1918, 1938 to 1939, MEASURED). No check reads either of these:
  - the vertical engagement at park;
  - the withdrawn tip clearing the lug sweep at the other poses.

**Fix.**
- The lug|pin and pin|block links take `pose: park` and a stack certifier "S6 stack park park_pin_lug|park_pin", on the pattern of stack_stop_cert. At park it checks three things:
  - the pin z band lies inside the lug z band;
  - radial engagement = park_pin.lug_s_out - pin tip >= park_pin.switch_engagement;
  - the pin lies in the block band.
- A second stack reading checks the withdrawn tip against the lug sweep over every pose.

**Dry run (dry.log, DERIVED from the overlay).**
- Pin band 12.0 to 28.0 below the ring underside, inside the lug band 0 to 40.
- Engaged tip at s 254: engagement 20 against 15.
- Withdrawn tip at s 286, 12 mm outside the lug (lug_s_out 274) and 2 mm inside the block (s_in 284).

Red: lug_drop 10 puts the pin band outside the lug and fires.

### FIX 6. Pin-in switch window: lift enabled with the pin tip inside the lug band

**Finding.** park_pin.switch_engagement is 15: the NC switch opens at engagement of 15 or more (overlay, ASSUMED from Designer R0 1.4).
- At engagement 0 to 15 the lift stays enabled while the pin tip sits at s 259 to 274, inside the lug band s 195 to 274. That is a 15 mm window (DERIVED, dry.log).
- A drive in that state is the drive-against case with a short engagement: N5 down on 1 to 15 mm of lug bearing. At 2 mm engagement the bearing is 1974.63 / (16 x 2) = 61.7 MPa, against 6.17 MPa at 20 (DERIVED).
- Design Note 46 D6 C asks for "pin-in switch inhibiting up and down motion".

**Fix.** The enable closes only with the pin latched fully out, with the tip at s ≥ park_pin.lug_s_out + a clearance The Designer states. Any departure from the withdrawn latch opens the switch.
- New key park_pin.switch_withdrawn_clear (ASSUMED, The Designer), at most 12 (the withdrawn gap, DERIVED).
- Retire switch_engagement as the trip point.
- Dry run: drive-enabled window 15 mm before, 0 after (DERIVED).

This is a Designer value. The red control plants switch_engagement 15 against the rule "enable window 0".

## 4 NOTE

- **N1. S6-12 gates part of a series chain against the whole-chain requirement.**
  - stabilizer.stiffness_min 22.5 N/um is the roller-to-ring lateral stiffness (overlay source, Quinn 12.1, MEASURED). hanger.stiffness_struts 33.13 N/um is the struts only, with pinned ideal joints.
  - In series, the rest of the chain must be at least 1 / (1/22.5 - 1/33.13) = 70.1 N/um (DERIVED; Designer R0 1.10 gives the same). Nothing certifies that: clevises, node blocks, ring and stabilizer-ring flex.
  - The gate form is Design Note 37 A12, so this NOTE does not reopen it. S6-12's measured text should report the 70.1 N/um residual requirement as open, owner The Designer or Quinn.
- **N2. hanger.end_fitting_mass 0.25 kg covers all six struts, 12 ends.**
  - The Designer's own description (end cap, 8 mm tab, D12 pin per end) estimates at about 0.16 kg per end: pin 0.027, tab 30 x 40 x 8 0.075, cap Ø48.3 x 4 0.058. That is 1.91 kg for twelve (DERIVED from ASSUMED dimensions, dry.log).
  - At +1.66 kg, W is 77.74 kg and the race rating 0.958 (0.00571 per kg, DERIVED). All the ruled W-dependent numbers move with it.
  - The Designer to mass the fittings at the drawing pass.
- **N3. Full-current homing raises the stall_up top-stop loop load per screw.**
  - Before: F_up - W/3 = 307.08 - 233.22 = 73.86 N (0.45 cap, W 71.32).
  - Now: 409.44 - 248.77 = 160.67 N (DERIVED), a factor of 2.18.
  - The ten stall_up links (stop sleeve, guide, bracket_guide, screws) are K7 certifiers with no strength row. The Designer should confirm the stop-sleeve and guide-block fasteners at 160.67 N.
- **N4. Park hold with power off.** W is shared between the pin and the self-locking lead, which is statically indeterminate. No chain carries the hold case. Under FIX 4, park_pin_down at N5 bounds the pin. The open hold path, pin to block to member a to ground, is a candidate open chain if Sean wants the hold drawn.
- **N5. Restated N5.** I concur with keeping the loads() values: 746.31 N and 1974.63 N (The Engineer's items 6.1 and 8.1 1).

## Gameplan lines to change

none
