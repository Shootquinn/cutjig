# Corrections to the brief

1. L2d section 1 says the counterbores "sit above the free length (z 975.5 and up) and do not enter it". The lower counterbore is D11 at z 980.5, so it spans z_A 975.0 to 986.0 and enters the 20 free length (955.5 to 975.5) by 0.5 (DERIVED). It cuts a chord of at most 4.58 wide, 4.5 deep, over 0.5 of the 20 length. The effect on 3.50e7 is under 0.5 % (DERIVED). NOTE N1.
2. The L3 change table lists the S1 carrier mass row as "cites L2d 4.2". The row still enters the carriers at the web centre, z_S 1032.0 (MEASURED, wip/s1_mass_report_r16.json). At the 10 web the carrier CoM is z_A 964.13 = z_S 1024.13 (DERIVED: web 22260 at 972.0, pad 1932 at 987.0, foot 16080 at 950.5). The shift is 7.46 kg mm, which moves the CoM by 0.04 mm at load. This is my 2.L N1, still open as a NOTE; the tip forces are unchanged at 1 N.

Frame as in my 2.L review: s radial at jackscrew.angle [30, 150, 270] (b, a, c), t counter-clockwise, side [-1, 1, -1], z_S = z_A + 60. Hand values are against the overlay (docs/sketches/proposed_params.yaml), the wip records S1 r16, S2 r16 and S3 r14, and params.yaml profile.* (VERIFIED from the STEP). The bend dry run is bend.py in the spawn scratch, with its output in bend_out.txt.

## 1 Items I raised at 2.L

| Item | Status | Basis |
|---|---|---|
| FIX 1, free-end M6 head against the carrier web | **CLOSED** | Web \|t\| 23 to 33 (overlay web_t, MEASURED). Head D10 at hole \|t\| 39.5 spans 34.5 to 44.5, so it clears the web face by 1.50 (DERIVED). A hex head (11.05 across corners) would leave 0.97 (DERIVED; L2d states 0.97). The carrier-bolt heads are DIN 7984 dk 10 k 4 in D11 x 4.5 counterbores: floor \|t\| 28.5, head top 32.5, 0.5 under the face (DERIVED). Grip 5.5 + 2 = 7.5; M6 x 20 leaves 12.5 engaged (DERIVED). S2-8 tests 36 columns at \|t\| 39.5, 47 and 54.5: least free 1.50, fixed 2.00 (MEASURED, wip/s2_checks_r16.json). The fixed end is 274 - 272 = 2.00 (DERIVED). |
| FIX 2, routes a and c through column c; c drop off the plate | **CLOSED** as raised | Column c stands from z_A 22 up. a and c now run in the y -304 rail upper outer T-slot at z_A -12 and -18 (overlay cable_route_a, _c, MEASURED), below the column, so there is no crossing. c runs down the column c outer face at y -306.5, x -25 (cable edge -27.5 inside the face edge -30). The c drop is stated against the plate edge: cable edge out 5.0 on the drop, 22.5 at the exit (324 + 2.5 - 304), equal to cable_off_footprint 22.5 (DERIVED). Lengths from the keys: a 2023.5, b 1448.9, c 1295.5 (DERIVED). Off-plate length c 1019.96 (legs 0 to 3 975.39, plus 5 + 5 + 27.5 + 7.07); a 67.14 (DERIVED). These match the S2 note (2024 / 1449 / 1295; 1020; 67). The routes as drawn do not hold the stated bend radius: new finding LF2L-R1. |
| FIX 3, series 3.54e7 | **CLOSED** (superseded) | Web E I / L = 2.0e5 x (42 x 10³ / 12 = 3500) / 20 = 3.500e7. Series 1 / (2.857e-8 + 1.0417e-8 + 1.292e-9) = 1 / 4.0279e-8 = **2.483e7**. That is 4.52 x 5.49e6, and k L_t / E I = 2.483e7 x 870 / 1.193e8 = 181 (DERIVED). The overlay holds mount_stiffness_est 24800000 (MEASURED). The S3 NOTE reads 2.48e+07, 4.5 x, and S3-2 is 5.83 (MEASURED, L3 section 3). |
| N3, transmitter box mass | **CLOSED** | Row 0.25 kg at z_S 97.0 (MEASURED, mass report r16). fixed_mass_total 3 x (0.316 + 0.090 + 0.232 + 0.510 + 0.152) + 0.25 = 4.150 (DERIVED). The report rows sum to 4.150. |
| N1, mass-report z of carriers and seats | open as a NOTE | Correction 2. |
| N2, descent arm to the lower carrier-bolt head | **CLOSED** | Head below the face; arm \|t\| 70.96 to the web face 33 is 37.96 (DERIVED). |
| N4, coupling-sleeve wording | **CLOSED** | L3 Correction 8. |

## 2 L3 and L2d numbers, hand values

| Item | Hand (DERIVED) | Record (MEASURED) |
|---|---|---|
| Carrier volume: 22260 + 1932 + (20280 - 4200) = 40272 mm³ x 7.85e-6 | 0.3161 kg; x 3 = 0.948 | carrier_mass 0.316; row 0.948 |
| Mass at load: 194.944 - 1.032 + 0.948 + 0.25 | 195.110 | 195.105 |
| CoM load: added Σ m z_S 3797.51 kg mm, base 190.96 x 1196.2 | 1190.22 | 1190.19 |
| CoM start / capture_end / park | 1132.67 / 857.75 / 1247.04 | 1132.64 / 857.8 / 1247.0 |
| Tip at CoM, 9.81 m 304 / z: load, start, capture_end, park | 488.9 / 513.7 / 678.4 / 429.3 | 488.87 / 513.71 / 678 / 429 |
| Tip at the frame top, 9.81 x 195.11 x 304 / 2097.4 | 277.42 | 277.415 |
| Web bending stress at 409.44 N: 7.3 x (12/10)² | 10.5 MPa | 10.5 |
| bracket_anchor_k azimuth: atan((21 + 33) / (184 + 226)) = atan(27 / 205) | 7.503 deg; b 22.497, a 157.503, c 262.497 | L2d same |
| S2-11 F1, F2 | 945.5 - 939.5 - 6 = 0; 917.5 - 911.5 - 6 = 0 | hold |
| S2-11 F8: free 12 - 3.3 = 8.7 >= 0 and 25 + 3.3 = 28.3 <= 32; \|t\| 32 <= 36.2 and 57.8 <= 62 | holds, 3.7 / 4.2 in hand | holds |
| S2-11 free length 272 - 206 | 66 | 66 |
| S2-11 least: flex box \|t\| 32 to the column flank at 30 (side_gap) | 2.00 | 2.00 |
| spacer_hole_d, M6 ISO 273 medium | 6.6 | 6.6 |
| Upper counterbore: top 993.5 + 5.5 = 999.0; head 993.5 + 5.0 = 998.5 | open 0.5; head in the web | as L2d |

Slot fit (profile.* VERIFIED). Neck 2.2575, cavity 16.5 wide, a 2.689 straight wall, then 45 deg flanks to the floor at 9.165; upper outer slot centre z_A -15. The cable centre depth is 304 - 299.24 = 4.76. For cable a (centre +3 off the slot centre) the clearances are: neck underside 0.0025, side wall 5.25, flank (3 + 4.76 - 13.1965) / √2 = 3.84 less 2.5. Cable c is the mirror. The two cables are 1.0 apart (DERIVED). The cables fit the cavity.

## 3 New findings

**FIX LF2L-R1. The cable routes do not hold cable_bend_r 15 at 15 of 41 legs; the a and c box approaches cannot be laid at R 15 as drawn.**

The key source states "square corners (cable bends inside each at bend_r or more)". An R arc inside a corner of turn θ needs a tangent length R tan(θ/2) on each adjacent leg, so each leg needs L >= T_i + T_(i+1). bend.py over cable_route_a, _b, _c (DERIVED, bend_out.txt) finds these legs short:

| Route, leg | L | Needed |
|---|---|---|
| a, b: foot-plate legs 4, 5, 6 | 7.36 / 10.31 / 7.20 | 26.71 / 23.42 / 26.71 |
| a: slot entry and exit, legs 10, 12 | 7.26 | 30.00 |
| c: slot entry and exit, legs 4, 6 | 7.26 | 30.00 |
| a: edge wraps, legs 8, 14 | 7.07 | 12.43 |
| c: edge wrap, leg 8 | 7.07 | 12.43 |
| a: approach to the box, leg 15 | 16.50 | 21.21 |
| c: approach to the box, legs 9, 10 | 8.50 / 12.50 | 21.21 / 15.00 |

What a planar R 15 path does at each place (DERIVED):

- **Edge wraps: realizable.** An R 15 arc tangent to the plate top (centre z 14.5) and the face (centre y -306.5) has its centre at (y -291.5, z -0.5). The plate corner (-304, 12) is 17.68 from that centre, so the cable clears it by 0.18. The drawn chamfer passes its centreline through the corner.
- **Box approach, a and c: not realizable as drawn.** After the wrap the cable lies on the plate heading +y no sooner than y -291.5. The R 15 turn to -x then ends at y -276.5 or above, at x = x_exit - 15: c at 210 (the box face, with no straight before the gland), a at 216. The entries at y -285 (a) and -293 (c) cannot be reached. The planar path ends on b's line at y -277 (b edge band -279.5 to -274.5).
- **Slot entries and exits: realizable, not as drawn.** A 90 deg turn from +y into +x inside the slot needs 15 of y; the cavity is 6.9 deep below the neck. The drawn entry legs at z_A -12 and -18 also pass through the 8.0 opening (z_A -19 to -11) with the cable spanning -14.5 to -9.5 (a) and -20.5 to -15.5 (c): 1.5 into the neck lip. A real path turns in the face plane outside the rail, S-jogs 7.26 in y through the neck at the slot centre (about 19.5 of x at R 15), then shifts 3 up or down behind the neck.
- **Foot-plate descent, a and b: realizable, not as drawn.** The R 15 arc from the column face (\|x\| 277.94) down to the plate top has its centre at (\|x\| 292.94, z 29.5). The foot-plate corner (282.3, 22) is 13.02 from that centre, inside the cable band 12.5 to 17.5: 0.52 into the cable. The cable must ride over the corner and lands heading outboard at \|x\| >= 292.94, so the run along \|x\| 295 moves to about \|x\| 308. The cable edge is then about 310.5, still inside 322.

S2-9 gates the drawn polyline (least 14.14), and the base frame, base plate, foot plates, columns and box are on its touch list. No check sees these departures.

Required: the Designer restates the a and c approach to the box, the slot entries and exits, and the a and b foot-plate descent, so that every leg holds L >= T_i + T_(i+1) at cable_bend_r. Then state the least clearance to b and to the plate fastener slots on the restated path. Options for the box approach:
- cross the plate edge obliquely: at a projected wrap radius of 2.5 about the corner, the crossing angle to the edge must be 24.1 deg or less (sin² β <= 2.5 / 15);
- move the slot exits east with a stated return;
- move the box entries or the box.

The cable_route source text and the Engineer's gameplan item 3 (route text) change with it. Dry run: bend.py on the restated keys reports no SHORT leg.

**FIX LF2L-R2. The carrier bolts set at L2d (M6 x 20, 12.5 engaged, s pitch_radius +- 14) run 0.9 from the anchor bearing seat, and the lower row crosses the NEMA 17 M3 standoff holes.**

1. **Bearing seat.** The anchor bearings are 7000 class, OD 26, back-to-back at z 990.5, so the seat is r 13 over z_A 982.5 to 998.5 (overlay jackscrew.anchor_bearing_*). The bolt enters at the flank \|t\| 21 and ends at \|t\| 8.5, at s offset 14 +- 3 from the screw axis. Its tip corner (s offset 11, \|t\| 8.5) is sqrt(121 + 72.25) = 13.90 from the axis: 0.90 of wall to the seat (DERIVED). Both rows reach the seat band: the lower row spans z 977.5 to 983.5, which overlaps 982.5 by 1.0, and the upper row (993.5) lies wholly inside it. A tap drill carried past the last full thread breaks into the seat. At a 5.0 drill to \|t\| 5, the point (11.5, 5) is 12.54 from the axis.
2. **M3 standoff holes.** The NEMA 17 M3 standoffs sit on the 31 square at (s offset +-15.5, \|t\| 15.5) in the block underside, with plan_rot 0 (overlay liftmotor.bolt_pattern, standoff). The lower carrier-bolt axis (s offset 14, along t) passes 1.5 from the M3 axis, against 3.0 + 1.5 = 4.5 needed (DERIVED). The M6 hole spans z_A 977.5 to 983.5, so any M3 hole deeper than 2.0 above the block bottom (975.5) intersects it. If the M3 are through-screws from above, both rows cross.

Part 2 dates from L0's pattern, which L2d restates ("same pattern"), and my 2.L review missed it. Part 1 follows from the length and engagement L2d set. Neither the bolts nor the seat and M3 holes are drawn rows, so no check reads them.

Required: the Designer places the carrier bolts clear of the M3 holes and the bearing seat, states the wall to each, and restates carrier_bolts. Options:
- move the bolts to s offset <= 11 less a margin, with engagement short enough to keep the wall to the seat;
- move the lower row above the M3 hole depth;
- move the M3 standoffs to blind holes clear of both rows.

Dry run: hand values above, against the overlay.

NOTEs:
- N1. Lower counterbore 0.5 into the free length (Correction 1). Text only; 3.50e7 stands to 3 figures.
- N2. Carrier mass-report z (Correction 2). No action.
- N3. DIN 7984 M6 takes a 4 mm key. At the lower row (z 980.5) the key works from the web face at \|t\| 33 toward the descent arm at \|t\| 70.96: 37.96 of room. Build-time joint.
- N4. The cables sit 0.0025 under the neck, inside the opening band, so a slot cover strip with any tongue below the neck meets both cables. The strip is not specified.

## Verdict

**NOT SIGNED.** Closed: my 2.L FIX 1, FIX 2 (as raised) and FIX 3, plus N2, N3 and N4. Open: LF2L-R1, the routes do not hold the stated R 15 bend at 15 legs, and the a and c box approaches land on b's line at y -276.5; LF2L-R2, the carrier bolts sit 0.90 from the bearing seat, and the lower row crosses the M3 standoff holes (1.5 against 4.5). Every other L3 and L2d number agrees with the record to its last stated digit: web 3.50e7, series 2.48e7, 4.52 x, masses 0.948 and 4.150, CoM, tip forces, azimuth 7.503, S2-8 1.50 / 2.00, S2-11 F1 to F10, spacer_hole_d 6.6, cable lengths and off-plate lengths.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open2\l4l\ (bend.py, bend_out.txt). No check_sketch run. TMP D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before, 2 after (MEASURED).

## Gameplan lines to change

none
