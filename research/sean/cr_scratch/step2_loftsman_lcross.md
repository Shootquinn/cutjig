# Corrections to the brief

1. The brief states the S3 series value as 3.53e7 N mm/rad (Correction 1 of L1). The three components the record lists (carrier web 6.05e7, cell torsion 9.6e7, seat clamp 7.74e8) give 3.54e7 in series (DERIVED). 3.53e7 is the clamp in series with L0's rounded 3.7e7; the unrounded pair is 3.711e7. See FIX 3.
2. The L1 change table (1.2) lists "coupling sleeves square" for S2. S2 draws no coupling row: s2_spec l.128 lists 'coupling sleeves a, b, c' as deferred to S1 and S3 (MEASURED). In S2 the square exists only inside the S2-9 code (checks_s2.py l.542). The text is wrong; the geometry is unaffected.

Frame: local s radial at jackscrew.angle [30, 150, 270] (b, a, c), t counter-clockwise, sign loadcell.side [-1, 1, -1]; plan point (s cos θ - t sin θ, s sin θ + t cos θ); z_S = z_A + 60 (base plate top z_A 12 = z_S 72, mass report base plate centre 66). Every row was evaluated from its plan_poly expressions and the overlay (ev.py in the spawn scratch). Every load-cell row is identical across S1, S2, S3 and S6 wherever it appears (22 ids, MEASURED).

## 1 Placements (hand value | drawn / JSON value)

| Item | Hand (DERIVED) | Drawn / record |
|---|---|---|
| Cell a corner (s 174, t 32) | x -150.69 - 16 = -166.69, y 87 - 27.71 = 59.29 | (-166.69, 59.29) MEASURED |
| Cell a corner (304, 62) | x -263.27 - 31 = -294.27, y 152 - 53.69 = 98.31 | (-294.27, 98.31) |
| Cell c | x = t = -32 to -62, y = -s = -174 to -304 | same |
| Cell envelope z | 917.5 - 6 to 939.5 + 6 = 911.5 to 945.5 | 911.5 to 945.5 |
| Web a pad corner (184, 21) | (-169.85, 73.81) | same |
| Web z | 945.5 to 998.5 (anchor_z 975.5 + body 23) | same |
| Foot a, inboard piece corner (174, 23) | (-162.19, 67.08) | same |
| Foot to coupling sleeve (t 23 vs 21) | 2.00 | G pair, g_min 0, declared envelope |
| Seat leg a corner (248, 30) | (-229.77, 98.02) | same |
| Seat leg / shelf | s 248 to 272, \|t\| 30 to 50, z 821.5 to 891.5 / s 272 to 304, \|t\| 30 to 64, z 891.5 to 911.5 | same (S2, S3) |
| Clamp c far heads | x 30 to 36.9 (30 + 1.6 + 5.3), y -254 to -270 (262 +- 8) | same |
| Clamp c bolt end | t = 80 - 30 - 1.6 = 48.4 inside the leg | x -48.4 |
| Clamp z bands | 896.5 +- 8 = 888.5 to 904.5; 836.5 +- 8 = 828.5 to 844.5 | same |
| Box | x 130 to 210, y -300 to -270 | same |
| a and b sets | mirror about x = 0 (cos 30 = -cos 150, side opposite) | mirrored to 0.01 |
| Stabilizer ring r 165 to foot | sqrt(174² + 23²) = 175.51, 10.51 | L0 10.51 |
| Same, to cell | sqrt(174² + 32²) = 176.92, 11.92 | L0 11.92 |
| Cell to motor body (t 32 vs 21) | 11.0 | L0 11.0 |
| Descent arm a to foot | z 965.64 - 955.5 = 10.14; plan t 70.96 - 62 = 8.96 (t_c 90.96 - 20) | S6 s6_clearances 10.14 (plan 8.96) |
| Pad azimuth check of t_c | R² - 492.54 R + 59144.5 = 0, R 207.48, t = R sin 26 = 90.95 | descent t_c 90.96 |
| Carrier top to nut housing at capture_end | 1016.34 - 998.5 = 17.84 | 17.84 |
| Seat leg to motor/sleeve corner | sqrt(22² + 9²) = 23.77 | L0b 23.77 |
| Seat to descent cleat a, b | 965.64 - 911.5 = 54.14 | 54.1 |
| Far heads c to cleat c | 965.64 - 904.5 = 61.14 | 61.1 |
| Far heads a to park-pin lug | 985.34 - 904.5 = 80.84 | 80.8 |
| Seat b corners, theta | 15.53 to 24.36 deg | 15.5 to 24.4 |
| Far heads b, theta | 36.34 to 38.27 deg, 6.73 deg (30.1 mm at r 256.7) inside the 45 edge | 36.3 to 38.3 |
| Bolt line s 262 | sleeve 255 to 269, hole 254.9 to 269.1; flats from 244 + 9.6 = 253.6 (outer) and 248 + 5.6 = 253.6 (inner); 1.3 | 1.3 |
| Sleeves inside the leg | s 255 to 269 in 248 to 272; z 829.5 to 843.5 and 889.5 to 903.5 in 821.5 to 911.5 | 7 / 3 in s, 8 / 8 in z |
| Engagement | 80 - 1.6 - 4 - 56 = 18.4 (18.1 to 18.3 with the sleeve faced 0.1 to 0.3 proud) | 18.4 |

## 2 Clamp (2 x M8 x 80 8.8, 20 N m)

| Item | Hand (DERIVED) | L0b / overlay |
|---|---|---|
| Preload T / (K d), K 0.25 / 0.20 / 0.16 | 10000 / 12500 / 15625 N | 10.0 / 12.5 / 15.6 kN |
| Total clamp, min | 20.0 kN | 20.0 kN |
| Bolt stress, max preload + prying 418.8 / 36.6 | 426.9 + 11.4 = 438.3 MPa; 0.756 of 580 | 438, 0.76 |
| Proof load 580 x 36.6 | 21.2 kN | 21.2 |
| Sleeve on far wall, annulus 14 / 9.0 = 90.32 mm² | 138.4 / 173.0 MPa; 173 / 235 = 0.736 | 138 / 173, 0.74 |
| Washer on far wall, 16 / 9.0 = 137.44 mm² | 113.7 MPa | 114 |
| Sleeve axial, 14 / 8.5 = 97.19 mm² | 160.8 MPa | 161 |
| k_m, sleeve 347.1 kN/mm in series with far wall (90.3 mm² x 4) 4515 | 322.3 kN/mm | 322.3 |
| Clamp rotational, 2 (107.6 + 322.3) e3 x 30² | 7.738e8 N mm/rad | 7.74e8 |

Slip, per anchor, F at (s 205, t 0); torsion arm 262 - 205 = 57, prying arm 30, bolt pitch 60:

| Case | F, N | T = 57 F, N m | sqrt((T/60)² + (F/2)²), N | 0.2 (10000 - 30 F / 60), N | SF hand | SF L0b |
|---|---|---|---|---|---|---|
| Tension, landing | 409.44 | 23.34 | sqrt(388.97² + 204.72²) = 439.55 | 1959.06 | 4.457 | 4.46 |
| Static + tare | 289.80 | 16.52 | 311.11 | 1971.02 | 6.335 | 6.34 |
| Retract + tare | 389.80 | 22.22 | 418.47 | 1961.02 | 4.686 | 4.69 |
| static_lateral + tare | 565.09 | 32.21 | 606.65 | 1943.49 | 3.204 | 3.20 |
| Two-screw + tare | 837.63 | 47.74 | 899.24 | 1916.24 | 2.131 | 2.13 |

All agree to the last stated digit.

## 3 Fixed mass, W and the S1 mass report r16

| Row | Hand (DERIVED) | Mass report r16 (MEASURED) |
|---|---|---|
| Carrier, web 42 x 12 x 53 = 26712, pad 42 x 2 x 23 = 1932, foot 52 x 39 x 10 less web overlap 5040 = 15240; 43884 mm³ x 7.85e-6 | 0.3445 kg; x 3 = 1.033 | 1.032 |
| Filler 130 x 30 x 22 x 2.70e-6 + spacer pair 2 x 30 x 32 x 6 x 7.85e-6 | 0.2317 + 0.0904 = 0.322; x 3 = 0.966 | 0.966 at z_S 988.5 (cell centre 928.5 z_A) |
| Seat, leg 33600 + top band 31360 = 64960 mm³ | 0.510; x 3 = 1.530 | 1.53 |
| Clamp set: sleeves 2 x 5443 mm³ = 0.0855; bolts and washers 0.062 (A_s shank) to 0.079 (full shank) | 0.147 to 0.164; x 3 = 0.44 to 0.49 | 0.456 |
| Fixed total | 3.984 kg | 3.984 (194.94 - 190.96) |
| W | 82.5082 kg, no load-cell row tagged W | W_kg 82.5082 |

CoM (z_S), old mass 190.96 kg, added Σ m z_S = 1.032 x 1032.0 + 0.966 x 988.5 + 1.53 x 926.5 + 0.456 x 926.5 = 3859.94 kg mm:

| Pose | Hand CoM | Report | Tip at CoM, 9.81 x m x 304 / z | Report | Frame top, at 2097.4 | Report |
|---|---|---|---|---|---|---|
| load | (190.96 x 1196.2 + 3859.94) / 194.944 = 1191.55 | 1191.5 | 1912.35 x 304 / 1191.53 = 487.91 | 488 | 277.18 | 277 |
| start | 1133.95 | 1133.9 | 512.69 | 513 | 277.18 | 277 |
| capture_end | 858.80 | 858.8 | 676.94 | 677 | 277.18 | 277 |
| park (179.34 kg, no core) | (175.36 x 1254.9 + 3859.94) / 179.344 = 1248.55 | 1248.5 | 1759.36 x 304 / 1248.55 = 428.37 | 428 | 255.0 | 255 |

The report uses g 9.81 and lever 304 (icd.footprint_y / 2); S2 tip_force_footprint r16 carries the same 488 / 513 / 677 / 428 over lever 304 (MEASURED, s2_summary_r16.md l.97).

## 4 S3 mount stiffness

| Item | Hand (DERIVED) | Record (MEASURED, s3_summary_r14.md l.92) |
|---|---|---|
| Root d3 Tr14x3 | 14 - (3 + 2 x 0.25) = 10.5 | 10.5 |
| I = π d⁴ / 64 | π x 12155.06 / 64 = 596.66 mm⁴ | 596.65 (L0) |
| E I, E 2.0e5 | 1.1933e8 N mm² | 1.193e8 |
| 10 x 4 E I / L_t, L_t 870 | 10 x 548653 = 5.487e6 | 5.49e6 (overlay 5490000, 0.06 % above) |
| P_cr K 0.7: π² E I / 609² | 1.17777e9 / 370881 = 3175.6 N | 3175.6 |
| static_lateral per screw: 3175.6 / 5.826 | 545.07 | 545.09 |
| K 1.0: 0.49 x 3175.6 / 545.09 | 2.855 | 2.85 |
| Series, 1 / (1/6.05e7 + 1/9.6e7 + 1/7.74e8) = 1 / 2.82376e-8 | **3.541e7** | 3.53e7 |
| Ratio to 5.49e6 | 6.45 | 6.4 x |

## 5 S2-8, S2-9, S2-10

| Item | Hand (DERIVED) | Record (MEASURED, s2_checks_r16.json) |
|---|---|---|
| Columns | 3 screws x 2 ends x 2 holes = 12 | 12 |
| Fixed-end holes, s | 304 - 12 = 292, 304 - 25 = 279; t 47 | as coded |
| Fixed-end column z | 891.5 - 40 - 6 = 845.5 to 891.5 | as coded |
| Least plan distance | inner head edge 279 - 5 = 274 to leg face 272: 2.00 | 2.00 |
| Lower clamp band 828.5 to 844.5 to the column bottom 845.5 | 1.0 in z; not in the column | 0 issues |
| Free-end holes, s | 174 + 12 = 186, 199; t 47 | as coded |
| Free-end column z | 955.5 to 955.5 + 30 + 6 = 991.5 | as coded |
| Free-end head to web face (centre-line layout) | 42 - 35 = 7.0 | (above 2.00) |
| S2-9 least: cell end (304, 47) to motor/sleeve corner (226, 21) | sqrt(78² + 26²) = 82.22 | 82.219 |
| S2-10: box to foot plate c (x 110) / tray (y -260) | 20.00 / 10.00 | 20.00 / 10.00 |

S2-8 runs at load. The swap runs at capture_end: ring underside 1025.34 to the free-end column top 991.5 is 33.84 (DERIVED); the struts stay 12.17 or more from the foot in plan (L0, swept), and the foot contains every free-end column. The swap pose is clear.

## 6 Findings

**FIX 1. The free-end M6 head meets the carrier web under the DECLARED hole layout.** Design Note 48 takes the hole pairs as 12 and 25 from the ends, about 15 apart across the width. Any reading that puts the pair 15 apart across the width puts one free-end hole at |t| 47 - 7.5 = 39.5 (DERIVED). Its D10 head (loadcell.end_bolt_head) spans |t| 34.5 to 44.5. The carrier web is at |t| 23 to 35 over s 184 to 226. Both free-end holes (s 186 and 199) lie inside that s range, so the head runs 0.5 into the web (DERIVED). An ISO 4017 M6 hex head (10 AF) also runs 0.5 in, or 1.0 across corners. The same column comes 0.5 within the lower carrier-bolt head (s 191 +- 5, |t| 35 to 41, z 975.5 to 985.5; not drawn) over the withdrawal band. S2-8 tests only the centre-line working layout (checks_s2.py l.502, tm = 47), so it passes with 7.0. The fixed end clears under either reading: heads at s 274 or more against the leg at 272, and |t| 34.5 against the flank at 30. Required: S2-8 tests both readings of loadcell.hole_across (centre line, and +-hole_across / 2), and the Designer clears the |t| 39.5 head. Options: thin the web to |t| 23 to 33 at the free end (1.5 clear; 6.05e7 restated), notch the web, or use a low head. Dry run: the S2-8 column at |t| 39.5, s 186, D10, overlaps bracket_anchor_l by 0.5 mm in |t| (expected red until the geometry changes).

**FIX 2. The cable routes for cells a and c cross column c, and the c drop leaves the footprint.** Route by text (S2 not_drawn, l.130; L0 2 (4)): a and c run along y -300 on the plate top to the box at x 130. Column c stands on foot plate c at x -30 to 30, y -304 to -244, z_A 22 up (frame_upper.radius 274 +- 30). Both routes cross that tube over its full 60 mm width:
- cell c runs from x -47 to 130;
- cell a runs from x -300 to 130.

No plate-top path goes around the column outside the tray footprint. Outboard, the tube's outer face is flush with the plate edge at y -304. Inboard, the tray edge y -260 lies outboard of the column's inner face y -244 (DERIVED). The c drop at s 306 is at y -306, 2 outside the base-plate edge and outside the 608 footprint (icd.footprint_y / 2 304). S2-9 tests only the segment s 304 to 306 (checks_s2.py l.541), so it passes. Design Note 48 item (4) asks for a path from each cell to the transmitter spot. Required: the Designer restates the a and c routes. Options: run on the outer face of column c and the foot plate c edge (outside the footprint by the cable diameter, stated); take a by the front edge and x +300, as b; or move the box. The c drop must be stated against the plate edge. The route text in S2 not_drawn, the overlay loadcell.cable source and the L0 2 (4) table carry the change. Dry run: the segment (-47, -300) to (130, -300) meets the column c piece (-30..30, -304..-244) over 60.0 mm.

**FIX 3. The series value is 3.54e7, not 3.53e7.** 1 / (1/6.05e7 + 1/9.6e7 + 1/7.74e8) = 3.541e7 N mm/rad, 6.45 x the 5.49e6 requirement (DERIVED). The L0b value carries the rounded L0 pair (3.7e7 for 3.711e7). Text change in checks_s3.py l.612 ("in series 3.54e7 N mm/rad, 6.5 x the requirement"), s3_spec.yaml l.277 (item text), the s3_summary on the re-run, and the Design Note 48 addendum (gameplan item 1 below). The S3 figure's "3.5e7" stands. Dry run: text only. No check reads the value, and the S3 r14 measures are unchanged.

NOTEs (no action at this pass):
- N1. Mass-report z for two rows. The carriers are entered at the web centre, 1032.0 z_S; the carrier CoM is 1025.20 (DERIVED). The seats are entered at the bolt centroid, 926.5; the seat CoM is 938.22 (DERIVED). Net CoM shift +0.056 mm at load (+0.061 at park). The CoMs would read 1191.6 / 1134.0 / 858.9 / 1248.6 against 1191.5 / 1133.9 / 858.8 / 1248.5. The tip forces are unchanged at 1 N.
- N2. Lower carrier-bolt row, z 980.5 at a and b. The descent arm (|t| 70.96 to 110.96, z 965.64 to 985.64, s 186 to 294) leaves 30 from the head top (|t| 41) for the key. It is a build-time joint, and a swap does not touch it.
- N3. Transmitter box: no mass row (Engineer item 5.2). fixed_mass_total 4.0 states the box in; the report sums 3.984 kg without it.
- N4. L1 Correction 2 above: the S2 "coupling sleeve square" claim refers to the S2-9 code only.

## Verdict

**FIX** (3): FIX 1 free-end M6 head against the carrier web under the declared hole layout (0.5 mm); FIX 2 cable routes a and c through column c (60 mm), c drop outside the plate edge (2 mm); FIX 3 series stiffness 3.54e7 (text). Every other placement, stack value, clamp number, mass, CoM, tip force, stiffness requirement and S2-8/9/10 measure agrees with the record to its last stated digit.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open2\l2l\ (ev.py, ev_s1/s2/s3/s6.txt, crops). TMP D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before, 2 after (MEASURED). No check_sketch run.

## Gameplan lines to change

1. Design Notes, 48 addendum (line 1079): the K 0.7 credit value. Supersedes step2_engineer_loadcell.md item 1.

Old:
```
the K 0.7 credit with cells (3.7e7 N mm/rad on an ASSUMED cell section) is an S3 NOTE
```
New:
```
the K 0.7 credit with cells (3.54e7 N mm/rad in series: carrier web 6.05e7, cell torsion 9.6e7 on an ASSUMED section, seat clamp 7.74e8; L0b 3, Loftsman 2.L FIX 3) is an S3 NOTE
```
