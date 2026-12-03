## Corrections to the brief

1. Bolt basis. The Loftsman's 876.7 N is right and my R0 963.7 N is wrong. The elastic bolt-group method resolves the pad force to the centroid of the bolt group. For foot a, that centroid is the end-member slot centre (−232, 137). R0 took moments about the column centre (−237.29, 137) and put the ±15 slot lines about that point. Those two points are 5.29 mm apart (DERIVED). At the one-pad bound with N5 1974.62 N, the centroid basis gives Mx 241.94 N m, My 49.38 N m and T 876.7 N per corner bolt, SF 2.00 elastic (DERIVED, values.log). The ruled "1.82 at the one-pad bound" in Design Note 47 addendum (a) is the mixed-basis figure; the centroid figure is higher.
2. "As a/b" on member c fails the gate. Eight M8 in the rail-top slots carry the pad c offset (dx 90.96, dy 87.50 from the rail centroid) with Mx on the ±15 slot lever. That gives 1785.2 N per bolt, SF 0.98 elastic (DERIVED, values.log). Also, the 210 × 90 plate does not fit the 70 × 65 base.column_notch. Item 1 resolves both.
3. Fixing the R1s FIX 1 band ends and the LF2R-2 carriers moves W. The end fittings (N2), the top-node blocks (not on file), the carrier cut and the lug foot also move W. W goes 76.0762 → 78.8775 kg (DERIVED). Every W-dependent ruled number is restated in item 4.

## Values

Status as filed in the overlay. Unless tagged, each value is a new leaf or a replaced value, sourced to this file. All arithmetic is in D:\Unleashed Robotics\_scratch\cutjig\open2\r1d_des\ (footc.py, carrier.py, values.py, with .log files).

### 1. Member c foot (Design Note 47 addendum 2 (f))

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| frame_upper.foot_c_plate | 220 (x) × 130 (y) × 10 steel; x −110 to 110, y −304 to −174, on the base plate top, bridging base.column_notch (70 × 65) | mm | fitted to the rail at the notch; the outer edge sits flush with the plate edge y −304 | ASSUMED |
| frame_upper.foot_c_plate_mass | 2.245 | kg | 220 × 130 × 10 × 7.85e-6; fixed, outside W | DERIVED |
| frame_upper.foot_c_bolt_count | 12 (8 rail + 4 plate-support) | - | item 1 dry run | ASSUMED |
| frame_upper.foot_c_bolt_rows | x ±60, ±90 on the rail slot lines y −289 and −259 (rail centre −274 ± profile.slot_offset 15) | mm | as a/b rows, turned to the rail | ASSUMED |
| frame_upper.foot_c_support_bolts | x ±97 (frame.support_x 112 − 15, inner top slot), y −214 and −189 | mm | T-nut inside the support end (y −234) by 12.5 or more | ASSUMED |
| frame_upper.foot_c_slot_x | 15 (rail top slots about y −274) | mm | profile.slot_offset | DERIVED |
| capacity | slot-lip 1755 N elastic / 2632 N plastic per slot-8 M8 nut, rail and supports (30-6060) | N | frame_upper.foot_nut_lip_* | DERIVED |
| member c z_min | base.plate_thickness 12 + foot plate 10 = 22 (was rail top 0); tube 1913.5 as a/b; frame_upper.member_length_rail retires | mm | - | DERIVED |
| frame_upper.foot_moment_one_pad_x / _y (a, b) | 241.94 / 49.38 (sign per foot) | N m | N5 × pad offset from the group centroid (Loftsman basis) | DERIVED |

Edge distances (DERIVED):
- Bolts to the plate edge: 13 or more (x 110 − 97) and 15 or more (y).
- Bolts to the notch edge x 35: 25 or more.
- Rail bolts to the tube face x 30: 30 or more.

Dry run, biaxial about the group centroid at the one-pad bound N5 1974.62 N (values.log, DERIVED):

| Foot | Centroid | Mx / My N m | T max per bolt | SF elastic / plastic |
|---|---|---|---|---|
| a | (−232, 137) | 241.94 / 49.38 | 876.7 N | 2.00 / 3.00 |
| b | (232, 137) | 241.94 / 49.38 | 876.7 N | 2.00 / 3.00 |
| c, 8 rail bolts (literal "as a/b") | (0, −274) | 172.78 / 179.62 | 1785.2 N | 0.98 / 1.47 |
| c, 12 bolts (filed) | (0, −249.83) | 125.06 / 179.62 | 669.1 N | 2.62 / 3.93 |

At the restated N5 2002.10 N (item 4), the values scale by 1.0139: a and b 888.9 N, SF 1.97; c 678.4 N, SF 2.59 (DERIVED).

Per-bolt basis, 963.7 against 876.7: see Corrections 1. S6-13 uses the centroid of the actual bolt points. The R1s FIX 2 expected value of 963.7 is superseded by 876.7 (888.9 at the new W).

### 2. Park-pin switch and lug screws (addendum 2 (g); LF2R-3)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| park_pin.switch_withdrawn_clear | 10 (K7 g_min); enable only with the tip at s 284 or more = lug_s_out 274 + 10 | mm | addendum 2 (g), at most 12 | ASSUMED |
| park_pin.switch_cam | pin neck D10 at s 289 to 292 with the pin latched out (tip 286); 45° ramp to D16 over s 292 to 295; switch roller at s 292 through a slot in the block underside | mm | positive opening by cam | ASSUMED |
| park_pin.switch_operating | contacts open at 1.0 plunger travel (pin in 1.0, tip 285); positive opening complete at 3.0 (tip 283); held open on the D16 shank down to engaged (tip 254) | mm | switch class | ASSUMED |
| park_pin.switch_engagement | retired as the trip point (addendum 2 (g)) | - | - | - |
| park_pin.collar | D24 × 6, in-stop against the block face s 304 when engaged; no switch duty | mm | - | ASSUMED |
| park_pin.lug_t_out | −80 (was −60), foot only, over s 195 to 225; the hanging leg stays t −40 to −60 | mm | LF2R-3 | ASSUMED |
| park_pin.lug_screws | 2 × M8 countersunk (ISO 10642) from below at (s 205, t −52) and (205, −70) | mm | LF2R-3 | ASSUMED |
| park_pin.lug_mass | 0.42 (0.35 + 0.071 foot strip 30 × 20 × 15) | kg | in W | DERIVED |

Dry run (DERIVED, hand):
- Holes (205, −52): r 211.49, theta 135.77. Hole (205, −70): r 216.62, theta 131.15.
- Edge to the ring r 230: 18.51 and 13.38, against 1.5 d = 12.
- Spacing 18.0, against head dk 16.
- Head edges: 2.0 to s 195, 2.0 to t −80, 4.0 to t −40.
- Foot corner (195, −80): theta 127.69, r 210.77, at 1845.34 z_S. This is above the hand band and under the S2-5b relief.
- Lug root and pin stresses are unchanged in geometry; at N5 2002.10 they scale by 1.0139: shear 9.96, bending 99.6, bearing 6.26 MPa.
- Enable window: tip 285 to 286. The least tip-to-lug gap is 11 inside the window and 10 at the trip. The window before the change was 15 mm with the tip inside the lug band; it is now 0.

### 3. Roller-carrier lift-off (LF2R-2; addendum 2 (h))

Plan clearance from the strut surface to the carrier outline, all six struts against all three carriers (carrier.log, DERIVED):

| Outline | D42.4 | D48.3 |
|---|---|---|
| filed: r 82 to 112, 64 wide | 3.11 | 0.16 |
| r_out 107, 56 wide | - | 5.57 (fasteners do not fit, below) |
| chevron chamfers 4 to 14 at r_out 112 | - | 0.60 to 1.70 |
| filed new: chevron, r 82 to 107.3 at \|t\| 28, apex 110.3 on the radial, 56 wide | 8.23 | 5.28 |

The strut runs nearly tangential, about 24 off the outer edge. The outer edge sets the clearance and corner chamfers do not.

The present M6 fitted shoulder screws (head D13 at r 106) cannot stay inside any outline with 5 or more. The fasteners move below the ring.

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| stabilizer.carrier_r_out | 107.3 at \|t\| 28; apex 110.3 at t 0 (chevron following the strut) | mm | LF2R-2 | ASSUMED |
| stabilizer.carrier_width | 56 | mm | - | ASSUMED |
| stabilizer.carrier_fastener | 2 × ISO 7379 shoulder screw D5 / M4, inverted: head under the stabilizer ring, shoulder fitted H7 in the ring at (r 104, t ±23), thread M4 into the carrier | - | - | ASSUMED |
| carrier_screw_r / _t / head_d / head_h | 104 / 23 / 8 / 4.5 (replaces 106 / 25 / 13 / 5.5) | mm | - | ASSUMED |
| bearing on the ring | \|t\| 18 to 28, r 100 to 107.3: 146 mm² (was 336) | mm² | - | DERIVED |
| stabilizer.mass | 4.071 (carriers 0.118 each, was 0.151) | kg | - | DERIVED |

Walls (DERIVED):
- Ring hole to the bore r 100: 1.50.
- Ring hole to the pocket |t| 18: 2.50.
- Carrier M4 thread to the outline at t 23: 1.84.

Access: a hex key from below at r 104, 15.1 outside the head r 88.9.

Spec rows to change: the six "plan 3.11" texts (s6_spec l.708, 750, 816, 945 to 947, 993 to 995) read "plan 5.28 at D48.3 (Designer 2.R R1d)". The lift-off plan check is red-first at the Engineer's fix pass.

### 4. Strut end fittings, top nodes, W restated (N2; addendum 2 (h))

The R0 end fitting (welded 4 mm cap with a tab on its face) puts cap-plate bending in the strut load path. A hand plate estimate gives about 130 N/um per cap (DERIVED from ASSUMED plate coefficients), against 148.4 N/um for the bare strut. The end fitting changes to a slotted tube: the tab passes through a slot in the tube end and is fillet-welded to the wall, with a 2 mm seal cap.

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| hanger.end_fitting | 8 mm tab, 40 into a slotted tube end (width 40.3) + 30 × 30 outside, D12 k6 pin 30 long with head, 2 mm seal cap | - | - | ASSUMED |
| hanger.end_fitting_mass | 2.514 (12 ends × 0.2095: tab 0.1507, cap 0.0262, pin 0.0326) | kg | in W | DERIVED |
| hanger.top_node_mass (new) | 0.565 (3 steel blocks 30 × 40 × 20 under the lobes, as the bottom node blocks) | kg | not on file before; in W | DERIVED |

ΔW = +2.264 (end fittings) + 0.565 (top nodes) − 0.099 (carriers) + 0.071 (lug foot) = +2.801 kg (DERIVED). The S3 W_kg and ring_side_kg expressions add hanger.top_node_mass.

| Quantity | At 76.0762 kg | At 78.8775 kg | Slope per kg |
|---|---|---|---|
| W | 746.31 N | 773.79 N (257.93 per screw) | 9.81 N |
| N5 (mu 0.15 / 0.20) | 1974.62 / 1746.29 N | 2002.10 / 1773.77 N | 9.81 N |
| race rating | 0.949 | 0.965 | 0.005713 |
| rapid threshold (static, mu 0.20) | 0.4478 N m | 0.4643 N m | 0.005886 N m |
| capture torque (mu 0.15 / 0.20) | 0.4144 / 0.5090 (84.8 %) | 0.4278 / 0.5255 (87.6 %) | - |
| retract per screw | 348.77 N | 357.93 N | 3.27 N |
| retract torque (mu 0.15 / 0.20) | 0.5111 / 0.6278 N m | 0.5245 / 0.6443 N m | 0.004792 / 0.005886 N m |
| retract band | 0.511 to 0.6 N m | 0.525 to 0.6 N m | - |
| retract mu limit at 0.6 N m | 0.1881 | 0.1816 | −0.002286 |
| uplift 3F − W (pin up) | 482.01 / 253.67 N | 454.53 / 226.19 N | −9.81 N |
| S3-2 static / capture / retract / lateral | 12.77 / 11.23 / 9.11 / 6.06 | 12.31 / 10.88 / 8.87 / 5.96 | - |

All values in the table are DERIVED (values.log). S3-2 stall up stays 7.76: F_stall does not depend on W. The S1 mass report fixed items add foot plate c 2.245 kg and drop the member c tube by 22 mm (0.155 kg).

### 5. Guard ends (R1s FIX 1) and deferred parts (R1s FIX 4) as filed values

| Key | Value | Unit | Status |
|---|---|---|---|
| guard.end_gap | 10 | mm | ASSUMED |
| band end t (expr) | pinion.outer_diameter / 2 + guard.end_gap = 43.0; 14.478 deg past the box radial at r 172 | mm | DERIVED |
| guard.return_wall | 2 polycarbonate, t ±43 to ±45, r 172 to 198, band height | mm | ASSUMED |
| guard.end_angle | steel 20 × 20 × 2, r 190 to 198, t ±30 to ±45, 2 × M4 into the side-plate outer face | mm | ASSUMED |
| guard.bay | roof r 140 to 180 at z_F 96 to 98; walls t ±43 to ±45, z_F 46 to 98; skirt r 178 to 180 to z_F 85.06 | mm | ASSUMED |
| guard.lid_z_F | 44 to 46 = ring top +120 to +122 (ring top z_F −76.00) | mm | DERIVED |
| guard.switch | coded magnetic, 25 × 88 × 13, on the end angle at the leading end; actuator on the return wall | mm | ASSUMED |
| park_pin.knob_d | 30; knob s 304 to 354 engaged, t −50 | mm | ASSUMED |
| park_pin.flag | 40 × 8 × 2 aluminium bar on the knob end: green vertical = pin in, red horizontal = out | mm | ASSUMED |
| park_pin.switch_body | 31 × 31 × 70 positive-opening roller-plunger switch under the block: s 284 to 315, t −35 to −65, z_S 1820.34 to 1750.34; theta 137.11 to 143.66 | mm | ASSUMED |

Dry run, R1s dry.log and dry2.log (DERIVED):
- Plan gap from the band end to the pinion envelope: 10.0.
- End angle to the envelope r 177.33: 12.67.
- Bay roof to the box top: 11.94.

The R1s FIX 4 text "roller up to the collar" is superseded by park_pin.switch_cam (item 2).

### 6. S6-12 residual stiffness (Systems Engineer N1)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| hanger.residual_stiffness_min (new) | 70.1 = 1 / (1/22.5 − 1/33.13) | N/um | series requirement on everything but the bare struts | DERIVED |
| owner | The Designer: strut joints (tabs, pins, clevises, node blocks, top-node bolting). Quinn 12.1: stabilizer-ring and ring flex inside his 22.5 basis | - | - | DECLARED by this file |
| status | open, not certified; S6-12 reports it as open | - | - | - |

Indicative series value with two pinned joints per strut (values.log; joint stiffness ASSUMED):

| Joint stiffness, each | Strut effective (bare 148.4) | Hexapod | Rest of chain needs |
|---|---|---|---|
| 400 N/um | 85.2 | 19.02 N/um | below 22.5 with no other compliance |
| 1000 N/um | 114.4 | 25.55 N/um | 188.5 N/um |
| 2000 N/um | 129.2 | 28.85 N/um | 102.2 N/um |

The joints alone can consume the margin. Due: a load-deflection test of one strut with both joints at Step 4 (owner The Designer), read against 2000 N/um per joint or more.

## Items for Sean

1. Member c foot: 12 bolts, against the ruled "8 × M8, as a/b".
   - A (Rec.): 12 × M8. Eight go into the rail slots and four into the plate-support top slots, on a 220 × 130 × 10 plate bridging the column notch. SF 2.62 at the one-pad bound.
   - B: 8 × M8 on the rail only. SF 0.98 elastic, 1.47 plastic; S6-13 fails on c.
   - C: 8 × M8 with c excluded from the one-pad bound. Premise: R_c 142 N at the equal-stall landing. This reopens addendum 2 (f).
2. W 78.88 kg restated for STOP M2-R, with the ruled numbers:
   - race 0.965;
   - rapid threshold 0.464 N m;
   - N5 2002.10 N;
   - retract mu limit 0.182;
   - band 0.525 to 0.6 N m, with the model read against 0.644 N m.
   Rec.: accept the restated values.
3. Hanger joint stiffness. Rec.: a Step 4 strut-and-joint test, item 6. The R0 welded cap plate is replaced by the slotted-tube tab (item 4).
4. Carrier fasteners move under the stabilizer ring: D5 shoulder screws from below, 1.50 wall to the bore. An alternative is stabilizer.ring_id 196, which gives a 3.5 wall but cuts the head pass to 9.1 a side (from 11.1). Rec.: keep ring_id 200.

## Gameplan lines to change

1. Gameplan l.225, operator table, "Install or remove the drill" row (fragment). Supersedes step2_loftsman_rspec_signoff.md item 1.
Old:
```
carriers set back straight down past the hanger struts (3.11 plan clearance) on their fitted shoulder screws
```
New:
```
carriers set back straight down past the hanger struts (5.28 plan clearance at D48.3; chevron carriers r 82 to 110.3, 56 wide, Designer 2.R R1d) on two D5 shoulder screws each, fitted in the stabilizer ring from below
```
