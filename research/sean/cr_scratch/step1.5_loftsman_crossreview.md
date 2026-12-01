# Step 1.5 (e) cross-review: S6 r1, changed rows of S1 r11, S2 r12, S3 r10, S4 r3 (The Loftsman, 2026-11-30)

Records read: docs/sketches/wip/s6_checks_r1.json and s6_summary_r1.md (19:07, P6e state), s1_checks_r11.json, s1_mass_report_r11.json, s1_summary_r11.md, s2_checks_r12.json, s2_summary_r12.md, s3_checks_r10.json, s3_summary_r10.md, s4_checks_r3.json; prior records s1_checks_r10, s2_checks_r11, s3_checks_r9, s4_checks_r2 for the K7 differences. Hand script and logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p7a\ (hand.py, k7diff.py, k7decl.py, dry_s1.log, dry_s2.log, dry_s6.log).

## Corrections to the brief

1. The S6 record no longer fails K4, K7, K8 (draw_r1 section 1 table). At P6e S6 r1 is 19/24, red only on S6-3 to S6-7 (stale S2 r11, S3 r9, S4 r2 certifiers) (MEASURED, s6_checks_r1.json 19:07).
2. "Per-pinion vertical and separating forces": the JSON reports the vertical force only. The s6_pinion_forces item text declares vertical, tangential and separating forces (FIX 4).
3. "Every changed K7 pair": the four revisions change 1747 (S1), 1629 (S2), 728 (S3) and 20 (S4) existing pair tests and add 5599, 9410, 442 and 44 (MEASURED, k7diff.py). Section 2 gives hand values for every declared-class pair (C, G, F) whose value is new or changed and whose least distance is under 30 mm, by pair family. The remainder are contacts (C) and depth- or z-separated pairs with no distance.
4. "Member lengths" are not an S1 r11 reported item. S1 draws the member row (1923.50 a, b; 1935.50 c) and the tie post (51.90) as one tube; the column lengths 1975.40 and 1987.40 are reported by S6 (s6_members_stock).

## 1. Hand values beside the JSON

Frame: tip-relative = z_F + 928.50 (`drill.cap_top_above_tip`), z_A = pose tip + tip-relative, z_S = z_A + 60. Pose tips z_A: load = park 959.84, start 834.84, capture_end 184.84 (DECLARED, S1 r11 record).

### 1.1 Bevels, both sets

| Quantity | Hand | JSON / record | Tag (hand) |
|---|---|---|---|
| Ratio | 96 / 16 = 6 | 6 (both sets) | DERIVED |
| Gear pitch angle Gamma | atan 6 = 80.5377 deg | `gear.pitch_angle` 80.538 | DERIVED |
| Pinion pitch angle gamma | 9.4623 deg | `pinion.pitch_angle` 9.462 | DERIVED |
| Cone distance A0; k_toe | 168 / sin 80.5377 = 170.317; 140.317 / 170.317 = 0.82386 | (not reported) | DERIVED |
| Toe pitch point r; b cos Gamma | 168 - 30 sin Gamma = 138.408; 4.932 | `pinion.r_toe` 138.41 | DERIVED |
| Gear OD (Gleason, a_g 1.936) | 336 + 2 x 1.936 x cos Gamma = 336.637 | `gear.od` 336.637 | DERIVED |
| Pinion OD (a_p 5.064) | 56 + 2 x 5.064 x cos gamma = 65.990 | `pinion.outer_diameter` 65.99 | DERIVED |
| Pinion toe tip r; heel tip r; blank back r | 138.408 - 5.064 x 0.82386 x sin gamma = 137.722; 168 - 0.8325 = 167.167; 168.833 | 137.72; 167.17; 168.832 | DERIVED |
| Drill apex | z_F -32.00 = tip + 896.50; z_S 1916.34 load/park, 1791.34 start, 1141.34 capture_end | `gear.apex_above_tip` 896.5 | DECLARED (H1, H3), z DERIVED |
| Iris apex | z_F +59.91 = tip + 988.41; z_S 2008.25 / 1883.25 / 1233.25 | `gear.iris_apex_above_tip` 988.41 | DERIVED |
| Spin | w_p / w_g = -R / dz = -168 / 28 = -6 (drill), +6 (iris) | -6.00, +6.00 | DERIVED |

### 1.2 S6-2 drawn trapezoid values (apex from the drawn lines, z_F)

| Line | Hand points (r, z_F) | Hand apex | JSON miss | Tag |
|---|---|---|---|---|
| (ii) drill gear pitch line | (168.00, -4.00), (138.41, -8.93) | -32.000 | +0.000 | DERIVED |
| (iii) drill pinion pitch line | lower line (168.00, -60.00), (138.41, -55.07) | -32.000 | +0.001 | DERIVED |
| (i) drill tooth tip line, exact corners | heel (168.318, -5.910), toe (138.670, -10.505) | -32.000 | | DERIVED |
| (i) drill tooth tip line, declared corners | `gear.heel_tip_r` 168.32 / z_F -5.91, `gear.toe_tip_r` 138.67 / z_F -10.50 | -31.967, miss +0.033 | +0.033 | DERIVED |
| iris (i), (ii), (iii) | mirror about the race; heel tip z_F 33.82 (exact 33.820), toe tip 38.41 (exact 38.415) | +59.910 / -0.033 on the declared corners | -0.033, -0.000, -0.001 | DERIVED |
| tan(gear pitch angle) from (ii) | 29.592 / 4.932 = 6.000 | 6.000 | DERIVED |

The 0.033 is the two-decimal literal in `gear.toe_tip_above_tip` (928.5 - 10.5, exact -10.505) and `gear.heel_tip_above_tip` (-5.91, exact -5.910); inside the 0.5 tolerance (NOTE 1).

S6-1: flange face at capture_end 184.84 + 928.50 + 60 = 1173.34 z_S; in-plane bolts at u = +-142.01 / 2 = +-71.005 (DERIVED). JSON 1173.34, +-71.00.

### 1.3 Ring z at every S1 pose

| Pose | Hand ring underside to top, z_A | S1 r11 ring_position | Tag |
|---|---|---|---|
| load | 959.84 + 840.50 = 1800.34 to 1812.34 | 1800.34 to 1812.34 | DERIVED |
| start | 1675.34 to 1687.34 | 1675.34 to 1687.34 | DERIVED |
| capture_end | 1025.34 to 1037.34 | 1025.34 to 1037.34 | DERIVED |
| park | 1800.34 to 1812.34 | 1800.34 to 1812.34 | DERIVED |

Anchor block 975.50 to 1005.50, top guide 1845.50 to 1875.50, bearing lines 990.50 / 1860.50, L_t 870.00; L_min 775 + 30 + 30 + 30 + 2 x 10 = 885.00 (0.5 m), 1135.00 (1 m) (DERIVED). All equal to the S1 r11 record.

### 1.4 W and ring side

`load_cases.W_kg` term by term: 35.16 + 2.97 + 3 x 1.084 + 3 x 1.0 + 3 x 0.35 + 6 x 0.5 + 3 x 0.05 + 3 x 0.2 + 6 x 0.0827 + 12 x 0.01 + 6 x 0.05 + 4.17 + 17.057 = **71.3252 kg, 699.70 N, 233.23 N per screw** (DERIVED). JSON 71.325 kg, 699.70 N, 233.23. Ring side (W less drill) 36.1652 kg, 354.78 N (DERIVED); JSON 36.17 kg.

Hanger mass 6 x pi x 38.4 x 4 x 750.473 x 7.85e-6 = 17.057 kg (DERIVED; JSON 17.057). Box tie ring: flanges 2 x pi (310² - 200²) x 5, webs pi (203² - 200²) x 40 and pi (310² - 307²) x 40, steel: 16.854 kg (DERIVED; `frame_upper.tie_box_mass` 16.85).

S1 mass report (MEASURED items, DERIVED sum): M 170.691 kg, CoM 1203.65 / 1146.05 / 874.44 / 1270.79 (park 155.091 kg) z_S; JSON 1203.6 / 1146.1 / 874.4 / 1270.8. Tip force at the CoM (lever 304): 423 / 444 / 582 / 364 N, equal to the JSON. Tip force at the frame top: JSON uses 1995.50 z_S (the member-row top); the frame top is the box-ring top 2097.40, giving **242.70 N** (load, start, capture_end) and **220.52 N** (park) (DERIVED) against the JSON 255 / 232 (FIX 1). Column mass: JSON 3 x 1975.40 x 7.0336 = 41.683 kg; hand 2 x 1975.40 + 1987.40 = 5938.20 mm, **41.767 kg** (DERIVED; FIX 1).

### 1.5 Pinion forces

| Quantity | Hand | JSON | Tag |
|---|---|---|---|
| Drill pinion static vertical V | 35.16 x 9.81 / 3 = 114.97 N | 114.97 | DERIVED |
| Drill pinion axial thrust (separating, along the pinion axis) H = V / tan Gamma | 19.16 N | not reported | DERIVED |
| Drill cone-normal force S = V / sin Gamma | 116.56 N; per flank 170.40 N at 20 deg | not reported | DERIVED |
| Drill tangential at the 10 N m cap, mean pitch r 168 - 15 sin Gamma = 153.20 | 21.76 N | not reported | DERIVED |
| Iris pinion stall-down vertical, mu 0.15 / 0.20 | 527.70 / 451.59 N | 527.70 / 451.59 | DERIVED |
| Iris pinion axial thrust | 87.95 / 75.26 N | not reported | DERIVED |

### 1.6 Stall-fault force (Tr14x3, d2 12.5, lead 3, half angle 15)

lambda = atan(3 / (pi x 12.5)) = 4.3686 deg. mu 0.15: phi_n = 8.827 deg, eta = 0.32582; mu 0.20: eta 0.26525 (DERIVED).

| Quantity | Hand | JSON | Tag |
|---|---|---|---|
| F_stall per screw at T 0.6, mu 0.15 / 0.20 | 409.44 / 333.33 N | 409.44 / 333.33 | DERIVED |
| Stall-down band 3 F_stall | 999.98 to 1228.32 N | same | DERIVED |
| Stall-up band at T 0.45 | 749.99 to 921.24 N; Quinn 933 is 11.76 above | same | DERIVED |
| Race and iris mesh, 3 F_stall + ring side | 1583.10 / 1354.76 N (527.70 / 451.59 per pinion) | 1583.10 / 1354.76 | DERIVED |
| Kept parts, 3 F_stall + W | 1928.02 / 1699.68 N | same (S3, S4) | DERIVED |
| Lift torque per screw static / capture lift (0.5 m core 10.4 kg) | 0.342 / 0.392 (mu 0.15), 0.420 / 0.481 (mu 0.20) N m | same | DERIVED |
| Quinn's race check scaled (cube root), F_a 39.85 + 24.88 + 1583.10 | 0.581 x (1647.83 / 997.7)^(1/3) = 0.687 | not reported | DERIVED (scaling ASSUMED) |
| Iris inner bushing scaled (linear) | 0.385 x 527.70 / 311.0 = 0.653 | not reported | DERIVED (scaling ASSUMED) |

S3 r10 column and lateral: P_cr = pi² x 200000 x (pi 10.5⁴ / 64) / (0.7 x 870)² = 3175.57 N; couple per screw 100 x 846.5 / (1.5 x 205) = 275.28; static_lateral 233.23 + 275.28 = 508.52 N, margin 6.24; two-screw 349.85 + 412.93 = 762.78; n_crit pinned-pinned 1650 rpm (DERIVED). All equal to the S3 r10 record.

### 1.7 Guide deflection (S6-8) and reaction torque

Independent closed form (cantilever flexibility with a rotational spring k_t at the top, top translation shared through the tie, tangential carriage force 2/3 F t_i per column; not the FE of checks_s6.guide_lateral): a 1806.34, L 1987.40, E 200000, I 470699 (DERIVED).

| Quantity | Hand | JSON | Tag |
|---|---|---|---|
| Lateral term at k_t 5.12e8 | 0.2632 mm | 0.2632 | DERIVED |
| Lateral term at k_t 2.47e8 (premise floor) | 0.3000 mm | (premise) | DERIVED |
| Lateral term, tops fixed | 0.2220 mm | 0.222 (item text) | DERIVED |
| Torque term (10 N m, at r 205) | 0.0714 mm; sum 0.3346 | 0.071, 0.335 | DERIVED |
| Lateral term over the stroke | capture_end 0.101, start 0.240, park 0.263 (park governs) | park | DERIVED |
| Reaction per carriage, 10 N m over three carriages | arm = the carriage's radial coordinate 274.00 (a tangential force on a line at s 274): **12.17 N** | 12.00 at r 277.86 | DERIVED (FIX 3) |

Carriage centroid radius sqrt(274² + 46.15²) = 277.86 reproduces the JSON radius; the tangential offset 46.15 has no moment arm about the axis.

### 1.8 Hanger stiffness as reported

h = sqrt(235² + 140² - 2 x 235 x 140 cos 60) = 204.756; drop 840.5 - 88.5 - 10 - 20 = 722.00; L = 750.473; A = pi x 38.4 x 4 = 482.55 mm². Pinned-strut hexapod, top and bottom triangles 60 deg apart (octahedral, non-singular): K = 3 E A h² / L³ = **28.72 N/µm** (DERIVED). JSON 28.72 struts only; Loftsman geometry 13.0 and the 22.5 requirement as declared; gated at the designed-hanger revision (Design Note 37 A12).

### 1.9 Highest point and member lengths

| Quantity | Hand | JSON | Tag |
|---|---|---|---|
| Highest moving point, park | 959.84 + 988.41 + 65.99 / 2 + 60 = 2041.25 z_S (iris pinion OD top) | 2041.25 | DERIVED |
| Box-ring underside `frame_upper.top_tie_z` | 959.84 + 1012.56 + 5 + 10 = 1987.40 z_A | 1987.40 | DERIVED |
| S1 highest point, every pose | 1987.40 + 50 + 60 = 2097.40 z_S (top_tie_plate) | 2097.40 | DERIVED |
| Member row a, b; c | 1875.50 + 60 - 12 = 1923.50; 1935.50 | 1923.50; 1935.50 | DERIVED |
| Tie post | 1987.40 - 1935.50 = 51.90 | drawn | DERIVED |
| Columns a, b; c | 1975.40; 1987.40; total 5938.20 | 1975.40; 1987.40 | DERIVED |
| Support-box top to box-ring underside | 1987.40 - (959.84 + 1012.56) = 15.00 at park, 10.00 at the stop | 15.00, 10.00 | DERIVED |
| Iris pinion top to box-ring underside | 1987.40 - 1981.25 = 6.15 at park, 1.15 at the stop; plan offset 19.63 (K7 G, MEASURED) | zgap 6.155 | DERIVED (NOTE 6) |

### 1.10 Reported clearances (s6_clearances, DECLARED) by hand

Cap to ring bore 130 - 118 = 12.00; drill pinion toe to cap 137.72 - 118 = 19.72; ring rim to member 244 - 230 = 14.00; head top to stabilizer (88.5 - 10) - 70 = 8.50; bevel heel to inner plate 178.83 - 168.32 = 10.51; ear to rail 58 - 45 = 13.00; pad (theta 176, r 200 to 215, width 40) to ear a (s 215 to 291, t 58 to 70 in member-a axes, 26 deg away) 14.42, to housing a 71.61 - 25 = 46.61 (DERIVED). All agree with the declared list within 0.01.

### 1.11 F6 eye limits

Rule of S2 f6_eye_limits: the line from the cut at capture_end (z_S 244.84, r 0 or r 88.9) through the stabilizer-ring underside edge (r 165, z_S 323.34) to r 400. Axis: 244.84 + 400 x 78.5 / 165 = 435.1 z_S, 0.44 m; cutter rim: 244.84 + 311.1 x 78.5 / 76.1 = 565.7, 0.57 m; at start (+ 650): 1.09 and 1.22 m (DERIVED). S2 r12 reports 0.44 / 0.57 (agrees). S6 r1 s6_f6 (DECLARED text) reports axis 1.12 / 0.47, rim 1.37 / 0.72 m: 0.03 m and 0.15 m off the same quantity (FIX 5).

## 2. Changed K7 pairs, S1 to S4

S4 r3: no section pair changed. The 16 new tests are the detail_d Axes repeating the section values exactly (collar|wingnut 0.75, holder|wingnut 0.50, receiver|holder 0.25, contacts C) (MEASURED against s4_checks_r2).

Declared pairs with a new or changed value under 30 mm (least over poses, MEASURED), hand value beside (DERIVED):

| Sketch | Pair family | JSON | Hand |
|---|---|---|---|
| S3, S2, S1 | ring \| frame_upper | 14.00 (c), 13.938 / 14.00 (a, b) | 244 - 230 = 14.00 (13.94 the polygonal ring) |
| S3, S2, S1 | nut_housing \| frame_upper | 14.00 / 13.993 (old 59.0 / 32.75) | 244 - (205 + 25) = 14.00 |
| S2, S1 | nut \| frame_upper | 18.00 / 17.994 | 244 - (205 + 21) = 18.00 |
| S3 | anchor_c \| screw_c | 1.00 (old 2.00) | 16 / 2 - 14 / 2 = 1.00 |
| S3 | guide_c \| screw_c | 6.00 (old 7.00) | 26 / 2 - 7 = 6.00 |
| S3 | nut_screws_c \| screw_c | 4.00 (old 5.00) | 32 / 2 - 10 / 2 - 7 = 4.00 |
| S3 | stop_sleeve_c \| screw_c | 2.00 | 18 / 2 - 7 = 2.00 |
| S3 | ring \| screw_c | 18.00 (old 19.00) | 25 - 7 = 18.00 |
| S3, S2, S1 | back_cap \| ring | 12.00 | 130 - 118 = 12.00 |
| S3, S1 | drill_tube \| back_cap | 0.10 | 152.6 / 2 - 76.2 = 0.10 |
| S3 | drill_tube \| stabilizer_ring | 23.80 | 100 - 76.2 = 23.80 |
| S2, S1 | drill_bevel, drill_flange, iris_bevel \| guide | 15.68 / 15.674 / 15.653 | 205 - 21 - 168.32 = 15.68 |
| S2, S1 | drill_bevel, drill_flange, iris_bevel \| stop_sleeve | 11.68 / 11.673 | 205 - 25 - 168.32 = 11.68 |
| S2 | drill_bevel, drill_flange, iris_bevel \| screw | 29.68 | 205 - 7 - 168.32 = 29.68 |
| S2, S1 | carriage \| frame_upper | 4.30 | H1 4.30 |
| S2 | ring_ear \| rail; ring_ear \| frame_upper | 13.00; 28.00 | 58 - 45 = 13.00; 58 - 30 = 28.00 |
| S2, S1 | stabilizer_ring \| anchor | 19.00 | (205 - 21) - 165 = 19.00 |
| S2, S1 | stabilizer_ring \| liftmotor | 10.30 (c) / 10.294 | 205 - 21√2 - 165 = 10.30 (square drawn with a diagonal radial) |
| S1 | support_box \| top_tie_plate | 15.00 | 1987.40 - 1972.40 = 15.00 |
| S1 | motor17 \| top_tie_plate | 18.00 | 1987.40 - (959.84 + 1009.56) = 18.00 |
| S2, S1 | iris_pinion \| top_tie_plate | 19.627, zgap 6.155 | z 6.15 (section 1.9) |
| S1 | ring_ear \| bracket_anchor | 19.84 | 1025.34 - 1005.50 = 19.84 |
| S1 | stop_sleeve \| nut_housing | 5.00 | `jackscrew.top_stop_overtravel` 5.00 |
| S1 | descent_arm z band | 965.64 to 985.64 z_A | 1031.34 - 30.7 - 5 - 10 - 20 = 965.64 |

Every listed JSON value agrees with the hand value to the polygon resolution (largest 0.027, ring|frame_upper on the polygonal ring).

## 3. Verdict: FIX 6

**FIX 1 (S1 r11, s1_mass_report.py).** The frame-top tip force divides by `frame_upper_a` z_max 1995.50 z_S (the member-row top). The frame top is the box-ring top 2097.40. Hand 242.70 / 220.52 N against the JSON 255 / 232. The column mass counts column a's length three times (41.683 kg); c is 12 longer (41.767 kg). Change: `h_top` = `top_tie_plate` z_max; columns 2 x (top_tie_z - base.plate_thickness) + top_tie_z. Dry run (scratch copy p7a\dry, S1 r11 accepted in the copy, `s1 --rev 11`, dry_s1.log): RPT pass, tip_force "243 N at the frame top 2097.40 z_S" (load, start, capture_end), 221 (park); mass 170.77 kg; CoM 1203.6 / 1146.0 / 874.5 / 1270.7 (MEASURED). Owner: The Engineer. Controls to select: the S1 RPT family plus the fast tier.

**FIX 2 (S2 r12 record, acceptance order).** S2 r12 tip_force_footprint reads s1_mass_report_r10.json (351 / 379 / 563 / 269 N), the latest accepted S1 report. On S1 r11 the values are 423 / 444 / 582 / 364 N (+72 N at load). Change: at M2, S2 r12 is re-run after S1 r11 is accepted and before its own `--accept`. Dry run (p7a\dry with S1 r11 force-accepted, `s2 --rev 12`, dry_s2.log, 60.6 s): RPT pass, "423 / 444 / 582 / 364 N ... s1_mass_report_r11.json" (MEASURED). Owner: the orchestrator (M2 order); gameplan item 1.

**FIX 3 (S6 r1, checks_s6.reported s6_reaction_torque).** The force per carriage uses the carriage centroid radius 277.86 as the arm. A tangential carriage force acts on a line at the radial coordinate 274.00, so it is 10000 / (3 x 274) = **12.17 N** (the Designer's 12.2), not 12.00. guide_lateral already uses R 274. Change: arm = radial component of the drawn carriage centroid on its column azimuth. Dry run (p7a\dry, `s6 --rev 1`, dry_s6.log, 105.7 s): RPT pass, "12.17 N per carriage at arm 274.00" (MEASURED). Owner: The Engineer.

**FIX 4 (S6 r1, s6_pinion_forces).** The item declares vertical, tangential and separating forces per drill pinion; the value carries the vertical only. Change: add the axial thrust V / tan Gamma, the cone-normal force V / sin Gamma and the tangential force at the driver cap over the mean pitch radius. Dry run (same run): "vertical 114.97 N ..., axial thrust 19.16, cone normal 116.56, tangential 21.76 at the driver cap (mean pitch r 153.20); iris ... 527.70 N, axial thrust 87.95, ... 451.59 N, axial thrust 75.26", RPT pass (MEASURED). Owner: The Engineer.

**FIX 5 (S6 r1, s6_spec.yaml reported_items s6_f6).** The DECLARED text (axis 1.12 / 0.47, rim 1.37 / 0.72 m) contradicts S2 r12's computed f6_eye_limits through the same stabilizer ring (0.44 / 0.57 m at capture_end) and the hand values (start 1.09 / 1.22). Change: the S6 text takes the S2 rule values, axis 1.09 / 0.44 m, rim 1.22 / 0.57 m (or the item is computed by the S2 rule). Dry run (same run): RPT pass with the new text (MEASURED). Owner: The Designer (signed spec text), applied by The Engineer.

**FIX 6 (S6 r1, s6_members_stock text; s1, s2, s6 tie_post shape "one 6 m length cuts all three columns").** Columns total 5938.20; one 6 m length leaves 61.80 before kerfs, and the three 40 stubs need 120. The text "three 60 x 60 x 4 stubs 40 long (120 offcut)" does not close. Change: stubs from a second length or offcut, stated in the item; the "41.8 kg" is the columns only (41.77, DERIVED). Dry run (same run): RPT pass with "5938.20 of column tube (41.8 kg, fixed) from one 6 m length (61.80 left before kerfs), three 60 x 60 x 4 stubs 40 long (120) from a second length or offcut" (MEASURED). Owner: The Designer (stock decision).

Every other value in section 1 and 2 is signed as computed. The S6 placement (both apexes, both trapezoids, the race heights), W, the stall-fault force, the guide-deflection gate, the hanger stiffness as reported, the highest point, the member lengths and every changed K7 pair listed agree with the hand values.

NOTEs (no revision):
1. S6-2 (i) misses +0.033 / -0.033 on the two-decimal literals in `gear.toe_tip_above_tip`, `gear.heel_tip_above_tip`, `gear.iris_toe_tip_above_tip`, `gear.iris_heel_tip_above_tip`; written as expressions of the cone (pitch point plus a_g k along the cone normal) the miss is 0.000.
2. `frame_upper.member_I` 470699 omits the corner radii. With EN 10219 radii (r_o 8, r_i 4) I = 4.355e5 and the lateral term is 0.281 against 0.30 (DERIVED): still a pass, margin 0.019.
3. guide_lateral takes every column base at z_A 0; columns a, b stand at 12. With a - 12 and L - 12 the lateral term is 0.258 (DERIVED). The gated model is the conservative one.
4. The hanger CoM in s1_mass_report.py uses the stabilizer-ring top; the struts end at the node-block top, 20 higher. CoM moves +1.0 mm (DERIVED).
5. Stale source text in proposed_params.yaml: `pinion.pitch_angle` ("90 - gear.pitch_angle 71.565"), `pinion.pitch_diameter` ("module 4.1667"); `frame_upper.member_profile` value "30-6060" (read by no spec); s6_spec.yaml frame_upper_a shape "30-6060 member end-on (inset)".
6. The iris pinion top sits 6.15 under the box-ring underside at park and 1.15 at the top stop; the clearance is the 19.63 plan offset. The S6-6 premise skips rows inside r 200. Quinn's iris / cutter envelope (C1 request) is to be read against this when it arrives.
7. Quinn's race and iris-bushing results scaled to the stall-down 1583.10 N: 0.687 and 0.653 of their limits (DERIVED, scaling ASSUMED).

Runs: sketch runs in the scratch copy D:\Unleashed Robotics\_scratch\cutjig\open15\p7a\dry\sketches only (s1 --rev 11 78.6 s, s2 --rev 12 60.6 s, s6 --rev 1 105.7 s; `--params` the live params.yaml, `--overlay` the copy's overlay). No controls run; the carrier of FIX 1, 3, 4 selects the S1 and S6 RPT controls plus `--controls --fast`. Live tree not edited. TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1.

## Gameplan lines to change

1. Detail 1.5, line 387 (acceptance order).
Old:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r11, S2 r12, S3 r10, S4 r3 first, S6 is re-run on those records, then S6 r1 is accepted; M1 rounds on S6 run on wip records with record links reported "pending accept".
```
New:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r11, S2 r12, S3 r10, S4 r3 first, S6 is re-run on those records, then S6 r1 is accepted; S2 r12 is re-run after S1 r11 is accepted and before its own `--accept` (its tip_force_footprint reads the latest accepted S1 mass report: 351 / 379 / 563 / 269 N on r10, 423 / 444 / 582 / 364 N on r11; Loftsman 1.5 (e) FIX 2); M1 rounds on S6 run on wip records with record links reported "pending accept".
```
