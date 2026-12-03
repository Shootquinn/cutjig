## Corrections to the brief

1. N5. Rounded terms give 3 F_stall + W = 1228.32 + 746.31 = 1974.63 N (DERIVED). Unrounded, it is 1974.62 N (DERIVED; loads() in the dry run gives 1974.62, MEASURED). The RPT text prints 1974.62. The two agree to 0.01 N.
2. The S6-13 gate figure T_max 479.2 N is a one-axis value. Design Note 47 addendum (a) rules "1.82 at the one-pad bound", which is 1755 / 963.7 N (DERIVED), the biaxial value. The two figures cannot both stand. FIX LF2R-1.
3. Rule slip. The dry runs used `python -I`, which ignores PYTHONDONTWRITEBYTECODE. Three bytecode caches were rewritten under docs/sketches/__pycache__ (checks_s6, sketch_common and checks_s3 .cpython-312.pyc, 15:00:14 to 15:00:18, MEASURED). They sit outside the SHA lists (method excludes __pycache__). No source file under docs/sketches/ changed.
4. TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp) held 2 entries before and 2 after (MEASURED). No process was stopped. No git command was run. No --controls run of any tier.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open2\r1s_lof\ (scripts\hand.py, scripts\dryrun_s6_13.py, scripts\carrier.py, scripts\rows.py; dryrun_s6_13.log, carrier.log).

## Verdict

**NOT SIGNED.** 5 FIXes: LF2R-1 to LF2R-5.

W, N5, the S3 load table, the pad azimuths, the foot-plate and bolt-row placement, the hood, the camera, the hanger struts and the hook height agree with the spec at 0.01. The bolt gate, the lug screw placement, the roller-carrier lift-off clearance at the new strut OD, the member c foot, and two overlay source texts do not.

## 1 Hand values against the spec

Pencil arithmetic is checked on scratch\hand.py. Spec values are read from the live overlay, the S3 load_cases block and S2 row evaluation (scratch\rows.py, MEASURED).

### 1.1 W and the load table

The overlay term list (MEASURED) sums as follows:
- drill 35.16, ring 2.97, boxes 3.252, NEMA 23 3.00, NEMA 17 iris 1.05, pinions 3.00, nuts 0.42, carriages 0.60, stub shafts 0.4962, bushings 0.12, couplings 0.30, stabilizer 4.17, hanger 19.678;
- lug 0.35, guard 0.80, hood 0.31, camera 0.15, end fittings 0.25.

The total is W = 76.0762 kg (DERIVED). Check: 71.33 + 2.62 + 0.27 + 1.86 = 76.08 (DERIVED).

| Quantity | Spec | Hand | Status |
|---|---|---|---|
| W | 746.31 N | 76.0762 x 9.81 = 746.31 N | DERIVED, agrees |
| W per screw | 248.77 | 248.77 | agrees |
| Designer R0 746.05 N | — | 76.0759 x 9.81 = 746.30; 746.05 does not follow (Engineer correction 2 stands) | DERIVED |
| lead angle | 4.37 deg | atan(3 / (pi 12.5)) = 4.3686 deg | agrees |
| eta, mu 0.15 / 0.20 | — | 0.32582 / 0.26525 | DERIVED |
| F_stall per screw at T 0.6 | 409.44 / 333.33 | 2 pi 0.6 eta / 0.003 = 409.44 / 333.33 | agrees |
| N5 = 3 F + W | 1974.63 / 1746.29 | 1974.62 / 1746.29 | agrees (correction 1) |
| 3 F - W (uplift, pin drive-up) | 482.01 | 482.01 / 253.67 | agrees; the Designer's 482.27 / 253.93 are 0.26 high |
| iris mesh and race | 1629.71 / 1401.37 | ring side 40.9162 x 9.81 = 401.39; 1228.32 + 401.39 = 1629.71 | agrees |
| race rating | 0.949 | 0.581 x 1629.70 / 997.7 = 0.9490 | agrees |
| capture per screw | 282.78 | (746.31 + 102.02) / 3 = 282.78 | agrees |
| retract per screw | 348.77 | (746.31 + 300) / 3 = 348.77 | agrees |
| retract torque | 0.511 / 0.628 | 0.5111 / 0.6278 N m | agrees |
| mu limit at 0.6 N m | 0.188 | eta needed 0.27755, lambda + phi 15.389 deg, mu 0.1881 | agrees |
| rapid threshold (static, mu 0.20) | 0.448 | 0.4478 N m | agrees |
| capture torque | 0.414 / 0.509 | 0.4144 / 0.5090 N m, 84.8 % of 0.6 | agrees |
| S3-2 margins | 12.77, 11.23, 9.11, 6.06, 7.76 | 3175.6 / 248.77, 282.78, 348.77, 524.05, 409.44 = 12.77, 11.23, 9.11, 6.06, 7.76 | agrees |
| CF-PC uplift | 566.87 | 482.01 + 8.65 x 9.81 = 566.87 | agrees |

### 1.2 Pad azimuths and the landing

| Item | Spec | Hand | Status |
|---|---|---|---|
| pad_theta | [4, 176, 296] | 30 - 26, 150 + 26, 270 + 26, with rail_side [-1, 1, 1] | agrees |
| clear of the S2-5a sector 90 +- 45 | — | pad half-angle at r 200: atan(20 / 200) = 5.71 deg. Pads span 358.3 to 9.7, 170.3 to 181.7, 290.3 to 301.7 | agrees |
| clear of the support boxes at 90 / 210 / 330 (half 8.2 deg at r 207.5) | — | least angular gap: pad a to box 210, 20.1 deg | DERIVED |
| pad_member_offset | 126.22 | 274^2 + 207.5^2 - 2 x 274 x 207.5 x cos 26 gives 126.216 | agrees |
| landing at N5 1974.62, resultant on the axis | Designer R_b 884.84, R_a 947.33, R_c 142.2 (at 1974.37) | 884.96 / 947.45 / 142.22 | agrees, scaled by 1974.62 / 1974.37 |
| axis to the pad a–b line | — | line a–b at y = 14.474 (pads a, b at y 207.5 sin 4 deg); the axis is 14.47 inside the triangle | DERIVED |
| pad c lift-off at screw c force k F | about 68 % | 205 F (1 - k) = 14.474 ((2 + k) F + W) gives k = 0.682 | agrees |
| foot moment, member a | 119.57 N m | 947.45 x 0.126216 = 119.58 N m (Mx 116.09, My 28.70 about the member centre) | agrees within 0.01 |
| foot moment, member b | — | 884.96 x 0.126216 = 111.70 N m | DERIVED |
| one-pad bound | 249.2 N m | 1974.62 x 0.126216 = 249.23 N m | agrees |
| pad bearing at the one-pad bound | 3.29 MPa | 1974.62 / (40 x 15) = 3.29 | agrees |
| arm, cleat at N5 | 50.0 / 88.4 MPa | 48.8 and 86.3 x 1974.62 / 1928.01 = 49.98 and 88.39 | agrees |

The asymmetric ring-side masses shift the resultant: hood 0.31 kg at theta 90, lug 0.35 kg at theta 137, camera 0.15 kg at theta 270. The shift is about +0.64 mm toward line a–b (DERIVED), and R_c falls about 4 %, to roughly 136 N (DERIVED). This is a NOTE and does not change the gate.

### 1.3 Foot plates and bolt rows (S2 rows, MEASURED)

| Item | Spec / drawn | Hand | Status |
|---|---|---|---|
| foot plate a | x -282.29 to -192.29, y 32 to 242, z_S 72 to 82 | member centre (-237.29, 137.00) +- 45 / +- 105; base plate top 72 | agrees |
| bolt heads a | x -247, -217; y 47, 77, 197, 227 | -232 -+ 15; 137 -+ 60 / -+ 90 | agrees |
| foot plate mass | 1.484 | 210 x 90 x 10 x 7.85e-6 = 1.4837 | agrees |
| bolt to tube (tube rotated 150 deg) | >= 17.1 | least bolt centre to tube corner 19.06 (bolt -247, 197); 17.10 is the face-line distance | agrees, conservative |
| rotated tube within the plate in x | — | half-extent 30 (cos 30 + sin 30) = 40.98; weld land 4.02 each side of x | NOTE |
| slot-lip capacity | 1755 / 2632 | 2 x 241 x 15 x 2.2575^2 / 6 / 3.5 = 1754.6; x 1.5 = 2631.9 | agrees |
| member a/b tube | z_min 22 above the base plate top | tube 1913.5 long. frame_upper.member_length 1923.5 now reads base plate top to member top | NOTE: mass and stiffness readers of member_length are 10 mm (0.5 %) long |
| bolt T_max at the one-pad bound | 479.2 N (S6-13) | biaxial 876.7 N (about the group centroid) / 963.8 N (Designer, about the member centre) | **FIX LF2R-1** |

### 1.4 Park pin (member-a frame, theta = 150 - atan(-t / s))

| Item | Spec | Hand | Status |
|---|---|---|---|
| lug corners | theta 132.9 to 141.7, r 199 to 281 | (195, -60): 132.90 / 204.02; (274, -40): 141.69 / 276.90; (195, -40): r 199.06; (274, -60): r 280.49 | agrees |
| lug in the sector | Designer R0 "r < 205" | the t -60 edge is inside theta 135 for s < 60 / tan 15 = 223.9, which is r up to 231.8 | DERIVED; R0 text only, the spec does not carry it |
| block corners | theta >= 137.11 | (284, -65): 137.11 | agrees |
| pin, lug, block z_S at park | 1832.34 to 1848.34; 1820.34 to 1860.34 | ring underside 959.84 + 840.5 + 60 = 1860.34; -20 = 1840.34 -+ 8 | agrees |
| pin travel | engaged s 254 to 304 | 274 - 20 = 254; withdrawn tip 286, 12 clear of the lug, 2 into the block | agrees |
| knob | r about 357, theta about 141; 334 to the stance | (354, -50): r 357.51, theta 141.96; to (0, 400): 334.03 | agrees |
| pin stresses at N5 | shear 9.82, bending 98.2, lug bearing 6.17 MPa | 1974.62 / 201.06 = 9.82; 39492 / 402.1 = 98.2; 1974.62 / 320 = 6.17 | agree (source text: **FIX LF2R-5**) |
| lug screw holes | s 202 and 220, t -50 | r 208.10 and 225.61. The ring is the base circle r 230 at theta 137.2 (lobes at 90 / 210 / 330, ear on the +t side), so the outer hole is 4.39 from the ring edge | **FIX LF2R-3** |

### 1.5 Guard, hood, camera, hook

| Item | Spec | Hand | Status |
|---|---|---|---|
| band to stop sleeve | 6.0 | 205 - 25 - 174 = 6.0 | agrees; K7 relief ruled |
| band to guide block D42 | 10.0 | 205 - 21 - 174 = 10.0 | agrees |
| band to bevel heel | 3.68 | 172 - 168.32 = 3.68. The 10-deg chords put the drawn inner edge at 172 cos 5 = 171.35 mid-chord, 3.03 from the heel | NOTE for the drawing pass |
| band ends | t +- 30 at r 169.36 | sqrt(172^2 - 30^2) = 169.36, 10.05 deg past the box axis | agrees |
| hood r_out | 348.33 | 333.83 + 3 + 1.5 + 10 | agrees |
| hood underside | 1883.2 (drawn 1883.24) | 1887.7 - 3 - 1.5 = 1883.2 | agrees |
| camera | r 140 to 165, z tip + 48.5 to 78.5 | under the stabilizer ring r 100 to 165; 140 - 88.9 = 51.1 to the head | agrees |
| hook height | 3307.8 | 2097.40 + 960.41 + 250 = 3307.81 | agrees |
| collet foot key | 146 N, 8.0 MPa | 10 / 0.068515 = 146.0 N; 146 / (3.05 x 6) = 7.98 MPa | agrees |

### 1.6 Hanger struts

| Item | Spec | Hand | Status |
|---|---|---|---|
| strut horizontal, length | 204.756 / 750.473 | sqrt(235^2 + 140^2 - 235 x 140) = 204.756; sqrt(722^2 + 204.756^2) = 750.473 | agrees |
| mass | 19.678 | 6 pi 44.3 x 4 x 750.473 x 7.85e-6 = 19.6775 | agrees; +2.621 on 17.057 |
| stiffness | 33.13 N/um | 3 x 2e5 x 556.69 / 750.473 x (204.756 / 750.473)^2 / 1000 = 33.131 | agrees |
| A12 gate S6-12 | 33.13 >= 22.5 | the rest of the chain needs 1 / (1/22.5 - 1/33.13) = 70.13 N/um | agrees |
| strut to lift motor | 11.35 | 14.30 - (24.15 - 21.20) = 11.35 | agrees |
| strut to nearest pad | 18.26 | 42.41 - 24.15 | agrees |
| strut to roller carrier, plan (lift-off path) | S6 text "plan 3.11" (carriers a, b, c; six K7 sources) | D42.4: 3.11 (reproduced). D48.3: **0.16** (strut 330-30 to the outer corner of carrier b, 0.83 along the strut, about 123 above the bottom node) | **FIX LF2R-2** |

### 1.7 Pad coplanarity

| Item | Spec (source text) | Hand | Status |
|---|---|---|---|
| tilt at 0.05 | 0.1606 mrad, 12.85 N m, about 13 % of M_P | 0.1606 = 0.05 / 311.25, the altitude of a symmetric 120-deg set (1.5 r). The pad triangle has altitudes 200.97 (c to line a–b), 231.50 (b) and 358.53 (a). Worst case: 0.2488 mrad, 80000 x 0.2488e-3 = 19.90 N m, 19.9 % of M_P 100 N m; 0.0153 over 61.4 | **FIX LF2R-5** (text); 0.05 stands |

## 2 FIX list

### FIX LF2R-1: S6-13 bolt gate is one-axis; T_max 479.2 N understates the corner bolt by a factor 1.83

- Measurement. checks_s6._bolt_tmax applies |M| about one axis: T = M y_max / sum(y^2) = 249200 x 90 / 46800 = 479.2 N (MEASURED, dryrun_s6_13.log).
- Hand values. The pad offset has two components, and the bolts sit 30 apart in x (sum x^2 = 8 x 15^2 = 1800) and 120 to 180 apart in y (sum y^2 = 46800).
  - Pad a centre: (-206.995, 14.474).
  - Bolt-group centroid (end-member slot centre, member y): (-232, 137).
  - Offset: dx 25.005, dy -122.526.
  - At the one-pad bound F = 1974.62 N: Mx = 241.94 N m, My = 49.38 N m.
  - Corner bolt (15, 90): T = 241940 x 90 / 46800 + 49380 x 15 / 1800 = 465.3 + 411.5 = **876.7 N**. SF on 1755 N: **2.00** (DERIVED).
  - Member b mirrors member a: 876.7 N.
- The Designer's R0 table takes the offset about the member centre (dx 30.296). That gives 963.8 N one-pad and 462.4 N at 119.57 N m (223.2 + 239.2): the biaxial sum, not a different method. Engineer 8.7 item 3 resolves the same way.
- The ruled SF 1.82 (Design Note 47 addendum (a)) is 1755 / 963.7. The gate's printed SF 3.66 contradicts the ruling.
- The gate passes 1755 under either biaxial basis. It is blind to the weak axis:
  - planted My 160 N m: biaxial 1798.6 N (fires), current gate 557.8 N (clean);
  - bolts on one line (slot_x 0): biaxial fires, current gate 474.9 N (clean) (MEASURED, dry run).
- Fix (The Engineer, S6-13; spec and checks_s6):
  1. T_max = Mx y_max / sum(y_i^2) + My x_max / sum(x_i^2) over the bolts at (+-foot_bolt_slot_x, +-foot_bolt_rows).
  2. Mx and My come from N5 (checks_s3.loads) times the offset of pad k from its bolt-group centroid. The centroid is x = frame.end_x x sign(cos jackscrew.angle[k]), y = frame_upper.radius sin jackscrew.angle[k]. The pad centre is at mid stop_pad r, descent.pad_theta[k].
  3. Alternatively, file the components as DERIVED leaves frame_upper.foot_moment_one_pad_x 241.94 and _y 49.38 N m (group-centroid basis).
  4. Rule text and Z text: "T_max 876.7 N at 241.94 / 49.38 N m within 1755 N".
  5. Add B4 "My 160 N m planted" and B5 "foot_bolt_slot_x 0". Both are clean under the current gate and fire under the fix (red-first evidence in dryrun_s6_13.log). B3 stays: 3847.2 N biaxial, fires.
- Dry run: scratch\dryrun_s6_13.py on the live overlay, S3 and S6 specs (log dryrun_s6_13.log, MEASURED). Lines:
  - N5 1974.62
  - foot a and foot b: Mx 241.94, My 49.38, T 876.7 N
  - current gate 479.2
  - B3 3847.2 fires; B4 1798.6 fires / 557.8 clean; B5 fires / 474.9 clean.
- The overlay source of foot_bolt_count quotes the ruling (3.79 / 1.82) and stays.

### FIX LF2R-2: roller-carrier lift-off clearance falls from 3.11 to 0.16 mm at the D48.3 struts

- Measurement.
  - The strut 330-30 axis passes 24.31 from the outer corner (r 112, t +32) of carrier b at theta 30 (DERIVED, scratch\carrier.py over all six struts and three carriers).
  - D42.4: 24.31 - 21.20 = 3.11 (reproduces the spec figure).
  - D48.3: 24.31 - 24.15 = **0.16** (DERIVED; carrier.log).
  - The three carriers are equal by rotation.
- Where the spec still reads 3.11 (rows untouched by R1 and R1b; the strut OD moved under them, step (i)):
  - The S6 carrier rows state "lifts straight off past the struts (plan 3.11)" (s6_spec l.708, l.750, l.816).
  - The hanger K7 neighbour sources state "plan 3.11" (l.945 to 947, l.993 to 995).
  - The gameplan install row states "3.11 plan clearance".
- K7 passes on the 10.00 z gap, so no check reads the vertical lift-off path the install row relies on.
- Fix (The Designer, 2.R drawing pass): restore at least g_min 5 in plan. Candidates (carrier.log, DERIVED):
  - carrier_r_out 106 gives 6.13. The carrier screw heads D13 at r 106 then overhang; not usable without moving the screws.
  - r_out 108 gives 4.14.
  - Width reduction does little: 52 gives 0.82.
  - An outer-corner chamfer is the likely form.
  - The Designer picks and states the value with its plan clearance. The Engineer then rewrites the six "plan 3.11" texts and adds a lift-off plan check, red-first.

### FIX LF2R-3: park-pin lug outer screw 4.39 mm from the ring edge

- Measurement.
  - park_pin.lug_screws places the tapped holes at s 202 and 220 on t -50: r 208.10 and **225.61**, theta 137.2 (DERIVED).
  - At theta 137.2 the ring is the base circle r 230. The lobe at 90 spans about 80 to 100. The ear a is on the +t side (rail_side[1] +1).
  - Edge distance 4.39; ligament outside the M8 major diameter 0.39 mm (DERIVED).
- Placement limits on the present foot (t -40 to -60):
  - The ring edge at 1.5 d = 12 limits holes to r <= 218, so s <= 212.2 at t -50.
  - The countersunk head dk 16 to the lug end s 195 needs s >= 203.
  - That leaves 9 mm of s for two heads that need 16 between centres. Two M8 do not fit.
  - Most of the lug (s 230 to 274) lies outside the ring (r to 280.5).
- Fix (The Designer): widen the lug foot under the ring or take one screw elsewhere, at >= 12 to r 230 and >= 16 between head centres; restate lug_screws, the lug shape and the lug root stress.
  - One candidate, foot t -40 to -80, holes (205, -50) and (203, -70) (dry run, hand): r 211.01 and 214.71, edges 18.99 and 15.29, spacing 20.10.
  - Foot corner (195, -80): theta 127.70, r 210.77. That is deeper in the sector, at 1845.34 z_S, above the hand band, under S2-5b.

### FIX LF2R-4: member c foot not gated at the one-pad bound

- Measurement.
  - S6-13 `feet: [a, b]`. landing_c ends at frame_upper_c|base_frame fastened, with no moment branch.
  - Pad c sits at the same offset 126.216 from member c, so its one-pad bound is the same, 249.2 N m (DERIVED).
  - At the equal-stall landing, R_c is 142.2 N, a foot moment of 17.95 N m (DERIVED).
- Design Note 47 addendum (d) rates "pads and feet" to N5 each cycle.
- The member c foot (4 x M8 into the base frame) has no bolt-row keys, so no hand value exists.
- Fix:
  - The Designer files the member c bolt pattern and nut type, and rates it at the one-pad bound (biaxial, as LF2R-1), or states the premise that excludes c.
  - The Engineer then adds c to S6-13 `feet` with a moment branch on landing_c.

### FIX LF2R-5: two overlay source texts carry superseded numbers

- park_pin.d: "at N5 1974.37 N" becomes "at N5 1974.63 N". The stresses 9.82 / 98.2 MPa are unchanged at the printed precision (hand, 1.4).
- descent.pad_coplanar_tol: "tilt 0.1606 mrad, carriage moment 12.85 N m, about 13 percent of guide.carriage_MP" becomes "tilt 0.2488 mrad at the least pad-triangle altitude 200.97 (pad c to line a–b), carriage moment 19.90 N m, about 20 percent of guide.carriage_MP". 0.1606 is the altitude of a symmetric 120-deg set, which Correction 1 of the R0 retired (hand, 1.7).
- Dry run: text only. Neither key value changes, and K2 and the expr agreement are untouched.

## 3 Signed items

The following are SIGNED on the hand values in section 1:
- W 746.31 N and the S3 load table (1.1);
- N5 1974.63 N (1974.62 unrounded);
- pad azimuths and S2-7 premise; descent.pad_member_offset (1.2);
- foot plate and bolt-head placement (1.3);
- park-pin lug, block and pin coordinates and z (1.4, except the lug screws);
- hood; camera; hook height; collet foot key (1.5);
- hanger strut mass and stiffness, S6-12 (1.6).

NOTEs for the drawing pass: band chord sag (1.5), the member_length reading (1.3) and the resultant offset (1.2).

## Gameplan lines to change

1. Gameplan l.225, operator table, "Install or remove the drill" row (fragment). If step2_designer_params_review.md item 5 is applied first, this item replaces its "(plan clearance re-measured at 2.R)" instead.
Old:
```
the carriers set back straight down past the hanger struts (3.11 plan clearance)
```
New:
```
the carriers set back straight down past the hanger struts (3.11 plan clearance at D42.4; 0.16 at D48.3, below g_min 5: Loftsman 2.R R1s FIX LF2R-2, the Designer restores it)
```
