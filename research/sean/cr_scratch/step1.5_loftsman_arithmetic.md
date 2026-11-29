# Step 1.5 (a): S6 arithmetic (The Loftsman, 2026-11-29)

Sources: research/quinn/step12.1_feasibility.md (wins), research/quinn/cr_scratch/step12.1a_s6_handoff.md, research/quinn/cr_scratch/step12.1a_fit_r6.md and fit_r6.json, step12.1b_engineer_loads.md and loads.json, step12.1b_loftsman_materials.md, step12.1b_check_results.md, step12.1a_orch_rulings.md R15; docs/sketches/proposed_params.yaml, check_stack.py, s3_spec.yaml, checks_s3.py loads(); S1 r10 mass report. Script and full output: D:\Unleashed Robotics\_scratch\cutjig\open15\p1l\s6_arith.py, s6_arith.json, hz2.py.

## Corrections to the brief

1. "Apexes z_F -32.00 and +59.91 (tip-relative)": those are z_F values. Tip-relative they are tip + 896.50 and tip + 988.41 (DERIVED, z_F + 928.5).
2. "Per drill pinion 110.2 N": 110.2 N is 33.69 kg x 9.81 / 3 (handoff drill mass). At the feasibility drill mass 35.16 kg it is **114.97 N** (CF-PC 26.51 kg: 86.69 N) (DERIVED). The feasibility file repeats the old drill weight "330.5 N steel / 245.6 N CF-PC" beside its own 35.16 / 26.51 kg; at 35.16 / 26.51 kg the drill weight is **344.92 / 260.06 N** (DERIVED). Feasibility correction F7 below.
3. "Toe r 137.72" is the pinion **tip corner at the toe** on the Gleason pinion addendum 5.064 (the basis of the pinion OD 65.99), not the toe pitch point (r 138.41). The gear OD 337.15 is on the equal addendum 3.50. H1 and H3 mix two addendum bases (section 4.3).
4. 933 N is 3 x 2 pi x 0.45 x 0.33 / 0.003 with the rounded mid efficiency 0.33 (`jackscrew.efficiency`). It is neither end of the S3 r7 range 846.64 to 1029.54 N (section 3).
5. Quinn's guide-rod values 1.16 / 4.62 mm put the 100 N at rod mid-span (z_A 967.25). The ring never reaches mid-span; at its lowest station (capture_end) the values are 1.15 / 4.60 mm (section 5.1).
6. W 49.90 kg (DERIVED) holds on the premise that W carries drill.mass, and it still omits the stabilizer ring, rollers and hanger (ring side, moving) and the iris head (another developer's). A hanger built to 22.5 N/µm weighs about 15 kg (section 5.3).

## 1. Heights and radii

Frame: z_F = 0 at the cap aft face, +Z up (handoff, DECLARED). Tip at z_F -928.5 (DERIVED: ring underside z_F -88 = tip + 840.5). Tip-relative = z_F + 928.5. z_A = pose tip z_A + tip-relative. z_S = z_A + 60 (`check_stack.to_shop_floor`, Design Notes 17). Pose tips z_A (S1 r10, MEASURED from s1_mass_report_r10 ring rows): load = park 959.84, start 834.84, capture_end 184.84. One conversion, z_A to z_S, as check_stack.py does it; z_F enters only through the tip-relative offset.

### 1.1 Drill-carried heights (move with the tip)

All z_A, z_S, tip-relative DERIVED from the z_F column; z_F tag in the last column. F = feasibility correction.

| Item | z_F | tip + | z_A load = park | z_A start | z_A capture_end | z_S load = park | z_S capture_end | z_F tag |
|---|---|---|---|---|---|---|---|---|
| Stabilizer ring (F4) | -840.00 | 88.50 | 1048.34 | 923.34 | 273.34 | 1108.34 | 333.34 | DECLARED (feasibility) |
| Cap underside, barrel socket mouth | -128.50 | 800.00 | 1759.84 | 1634.84 | 984.84 | 1819.84 | 1044.84 | DECLARED (H7) |
| Barrel socket floor (H9 x 10) | -118.50 | 810.00 | 1769.84 | 1644.84 | 994.84 | 1829.84 | 1054.84 | DERIVED (H7 joints) |
| Ring underside (A) | -88.00 | 840.50 | 1800.34 | 1675.34 | 1025.34 | 1860.34 | 1085.34 | DERIVED (fit r6 (A)) |
| Ring top (12 plate) | -76.00 | 852.50 | 1812.34 | 1687.34 | 1037.34 | 1872.34 | 1097.34 | DERIVED |
| Drill pinion OD bottom | -65.00 | 863.51 | 1823.35 | 1698.35 | 1048.35 | 1883.35 | 1108.35 | DERIVED (-32 - 65.99/2) |
| NEMA 23 body bottom | -60.60 | 867.90 | 1827.74 | 1702.74 | 1052.74 | 1887.74 | 1112.74 | DERIVED (H4) |
| Rod bottom, 81.24 rod (F2) | -49.33 | 879.17 | 1839.01 | 1714.01 | 1064.01 | 1899.01 | 1124.01 | DERIVED (rod top 31.91 - 81.24; Quinn floor -51.3) |
| Drill pinion axis = drill apex | -32.00 | 896.50 | 1856.34 | 1731.34 | 1081.34 | 1916.34 | 1141.34 | DECLARED (H1, H3) |
| Drill bevel toe pitch point | -8.93 | 919.57 | 1879.41 | 1754.41 | 1104.41 | 1939.41 | 1164.41 | DERIVED (section 4) |
| Drill bevel heel pitch point | -4.00 | 924.50 | 1884.34 | 1759.34 | 1109.34 | 1944.34 | 1169.34 | DERIVED (section 4) |
| NEMA 23 body top | -3.40 | 925.10 | 1884.94 | 1759.94 | 1109.94 | 1944.94 | 1169.94 | DERIVED (H4) |
| Mounting face (cap aft face) | 0.00 | 928.50 | 1888.34 | 1763.34 | 1113.34 | 1948.34 | 1173.34 | DECLARED (H1) |
| V insert recess (F6), bottom to top | 2.50 to 12.00 | 931.00 to 940.50 | 1890.84 to 1900.34 | | 1115.84 to 1125.34 | 1950.84 to 1960.34 | | DECLARED (feasibility) |
| Flange back face | 12.00 | 940.50 | 1900.34 | 1775.34 | 1125.34 | 1960.34 | 1185.34 | DECLARED (H1) |
| Iris bevel underside on the race | 15.91 | 944.41 | 1904.25 | 1779.25 | 1129.25 | 1964.25 | 1189.25 | DERIVED (H2) |
| Arc insert recess (F6) | 15.91 to 22.83 | 944.41 to 951.33 | 1904.25 to 1911.17 | | 1129.25 to 1136.17 | 1964.25 to 1971.17 | | DECLARED (feasibility) |
| Iris flange disc | 23.91 to 31.91 | 952.41 to 960.41 | 1912.25 to 1920.25 | | 1137.25 to 1145.25 | 1972.25 to 1980.25 | | DERIVED (H2) |
| Iris heel pitch point; rod top | 31.91 | 960.41 | 1920.25 | 1795.25 | 1145.25 | 1980.25 | 1205.25 | DERIVED |
| Iris toe pitch point | 36.84 | 965.34 | 1925.18 | 1800.18 | 1150.18 | 1985.18 | 1210.18 | DERIVED (section 4) |
| NEMA 17 body bottom | 38.76 | 967.26 | 1927.10 | 1802.10 | 1152.10 | 1987.10 | 1212.10 | DERIVED (H4) |
| Iris pinion axis = iris apex | 59.91 | 988.41 | 1948.25 | 1823.25 | 1173.25 | 2008.25 | 1233.25 | DERIVED (H2, H3) |
| NEMA 17 body top | 81.06 | 1009.56 | 1969.40 | 1844.40 | 1194.40 | 2029.40 | 1254.40 | DERIVED (H4) |
| Iris pinion OD top (heel), highest point | 92.91 | 1021.41 | 1981.25 | 1856.25 | 1206.25 | **2041.25** | 1266.25 | DERIVED (59.91 + 65.99/2) |

Highest point: 1981.245 z_A + 60 = 2041.245 z_S at load and park, the iris pinion OD top; agrees with Quinn's 2041.25 (DERIVED). On the equal-addendum pinion (OD 62.90) it is 2039.70 (DERIVED). Removed by the feasibility file: the drill top-end block (`drill.top_block_*`); the rod bottom -34.20 (66.11 rod) and socket floor -36.20 (handoff H6) are superseded by -49.33 and -51.3 (F2).

Feasibility corrections: F1 drill mass 33.69 / 25.04 to 35.16 / 26.51 kg; F2 rod 66.11 to 81.24 (R15, hex 22.1 deep, floor z_F -51.3); F3 running torque 40.1 to 20.1 N m; F4 stabilizer ring at z_F -840; F5 1000 N retired; F6 insert recesses (V: r 141.0 to 161.0, z_F 2.5 to 12.0; arc: r 143.0 to 159.0, z_F 15.91 to 22.83); F7 the feasibility file's drill weight 330.5 / 245.6 N is on F1's old masses (correction 2).

### 1.2 Lift-side heights (frame, pose-independent, z_A)

Shift from S1 r10: 840.5 - 130 = 710.5 (DERIVED).

| Item | S1 r10 z_A | (A) z_A | (A) z_S | Expression | Tag |
|---|---|---|---|---|---|
| `jackscrew.anchor_z` | 265 | 975.50 | 1035.50 | 265 + 710.5 | DERIVED (handoff) |
| `jackscrew.anchor_bearing_z` | 280 | 990.50 | 1050.50 | anchor_z + 30/2 | DERIVED |
| thread start / end | 300 / 1120 | 1010.50 / 1830.50 | 1070.50 / 1890.50 | + 710.5 | DERIVED |
| `jackscrew.guide_bearing_z` | 1150 | 1860.50 | 1920.50 | top_guide_z - 30/2 | DERIVED |
| `jackscrew.top_guide_z` | 1165 | 1875.50 | 1935.50 | anchor_z + length 900 | DERIVED |
| guide rod top in the tie | 1212 | 1922.50 | 1982.50 | rod bottom 12 + `guide.length` 1910.5 | DERIVED |
| member tops a, b, c | 1225 | 1935.50 | **1995.50** | top_guide_z + profile.height 60 | DERIVED |
| nut centre load / start / capture_end | 1095.84 / 970.84 / 320.84 | 1806.34 / 1681.34 / 1031.34 | | ring underside + 12/2 | DERIVED |
| descent-pad top (ring underside at capture_end) | 314.84 | 1025.34 | 1085.34 | stop tip 184.84 + 840.5 | DERIVED (fit r6) |

Span L_t = 1860.50 - 990.50 = 870.00 (DERIVED), unchanged; P_cr unchanged. Lift stroke 775 and `jackscrew.length` 900 stand (stroke depends on tips only).

### 1.3 Radii

| Item | r | Tag |
|---|---|---|
| Barrel outer / inner OD | 76.20 / 69.85 | DECLARED (R7) |
| Back cap OD 236 | 118.00 | DECLARED (H7) |
| Bevel toe pitch radius | 138.41 | DERIVED (168 - 30 sin 80.538) |
| Pinion toe tip corner (Gleason / equal addendum) | 137.72 / 137.93 | DERIVED (section 4.3) |
| Toe clear of the cap | 19.72 | DERIVED (137.72 - 118) |
| Race ball circle Ø302 | 151.00 | DECLARED (H5) |
| Bevel heel pitch radius | 168.00 | DERIVED (3.5 x 96 / 2) |
| Gear tip radius, OD 337.15 / 336.64 | 168.58 / 168.32 | DERIVED |
| Inner bushing plate; outer bushing plate | 178.83 to 188.83; 208.83 to 218.83 | DECLARED (fit r6 (A)) |
| Jack screws (window 199.58 to 209) | 205.00 | DECLARED (H4) |
| Guide rods | 230.00 | ASSUMED (`guide.radius`) |
| Motor faces (A) | 257.83 | DECLARED (H4) |
| Ring lobes at 90 / 210 / 330 | 262.00 | DECLARED (handoff) |
| Ring bore 260 | 130.00 | DECLARED (handoff) |
| Frame members | 274.00 | ASSUMED (Design Notes 27) |

## 2. W, per-screw load, S3-2

### 2.1 W term by term (premise: W carries drill.mass, as S3 W_kg does today)

| Term | kg | Tag / source |
|---|---|---|
| drill (steel PSRU, inserts) | 35.16 | DERIVED (feasibility, F1) |
| drill (CF-PC PSRU) | 26.51 | DERIVED (feasibility) |
| ring plate, lobed, bore 260 | 2.970 | DERIVED (fit_r6.json lift_items (A)) |
| support boxes x 3 | 3.252 | DERIVED (fit r6) |
| NEMA 23 x 3 | 3.000 | ASSUMED (`pinion.motor_mass` 1.0) |
| NEMA 17 x 3 (iris) | 1.050 | ASSUMED (0.35 each, as `liftmotor.mass`) |
| pinions x 6 | 3.000 | ASSUMED (`pinion.mass` 0.5) |
| nuts x 3 | 0.150 | ASSUMED (`jackscrew.nut_mass`) |
| guide bushings with housings x 2 | 0.400 | ASSUMED (`guide.bushing_mass`) |
| stub shafts x 6 | 0.496 | DERIVED (fit r6) |
| bronze bushings x 12 | 0.120 | DERIVED (fit r6) |
| jaw couplings x 6 | 0.300 | DERIVED (fit r6) |
| ring side subtotal | **14.738** | DERIVED |
| rod 81.24 against 66.11 | +0.006 | DERIVED (Ø8 x 15.13 steel; below rounding) |

W steel = 35.16 + 14.738 = **49.898 → 49.90 kg, 489.50 N** (DERIVED). W CF-PC = 26.51 + 14.738 = **41.248 → 41.25 kg, 404.64 N** (DERIVED). Handoff 48.43 / 39.78 = 33.69 / 25.04 + 14.738 (DERIVED, reproduced). Ring side alone 14.738 kg = 144.58 N (DERIVED).

Not in W (each a live decision): stabilizer ring, rollers and hanger, about 16 kg if the hanger meets 22.5 N/µm (section 5.3, ASSUMED form); iris head (another developer, no value). The overlay `ring.mass` is 6 (ASSUMED, the S1 plate with housings); fit r6 gives 2.97. If W_kg keeps reading `ring.mass` 6, W is 52.93 kg (DERIVED). Terms with no role under (A): `gear.mass` 3, `gear.hub_mass` 0.7, `bearing.mass` 1.5, `drill.top_block_mass` 2 (the bevels, cap and flange are inside drill.mass 35.16). The S3 W_kg expression needs rewriting at (b) to this term list.

### 2.2 Per screw (equal share, ASSUMED)

Static: 489.50 / 3 = **163.17 N** per screw, 244.75 N two-screw (DERIVED). CF-PC 134.88 / 202.32 N.

### 2.3 S3-2 compression cases at the new W

P_cr = pi² E I / (K L_t)², I = pi 8.5⁴ / 64 = 256.24 mm⁴, E 200000, K 0.7, L_t 870: pi² x 200000 x 256.24 / 609² = 5.0580e8 / 370881 = **1363.77 N** (DERIVED; unchanged, the span is unchanged). F_stall per screw 343.18 N at mu 0.15 (section 3). SF 3.

| Case | Per screw steel (N) | P_cr / F | Per screw CF-PC (N) | P_cr / F | S3 r9 (W 26.25) |
|---|---|---|---|---|---|
| static W | 163.17 | 8.36 | 134.88 | 10.11 | 15.89 |
| capture lift, 0.5 m core 10.4 kg | (489.50 + 102.02) / 3 = 197.17 | 6.92 | 168.89 | 8.07 | 11.38 |
| capture lift, 0.75 m core 15.6 kg (reported) | 214.18 | 6.37 | 185.89 | 7.34 | |
| retract with bind (W + 300, cap F_stall) | 263.17 | 5.18 | 234.88 | 5.81 | 7.34 |
| stall up | 343.18 | **3.97** | 343.18 | 3.97 | 3.97 |

All DERIVED. **F_stall still governs.** Retract reaches the stall cap only when (W + 300) / 3 = 343.18, W = 729.54 N = 74.37 kg (DERIVED); with a 16 kg hanger W is about 66 kg, still below it. Least margin 3.97 against SF 3 is unchanged.

Other S3 values that move with W (DERIVED, mu 0.15 / 0.20, steel): kept-part force in stall down 3 F_stall + W = 1029.54 + 489.50 = **1519.04 / 1336.14 N** (CF-PC 1434.18 / 1251.29); receiver uplift in stall up while bound 3 F_stall - W = **540.04 N** steel, **624.90 N** CF-PC (S1.3 value 772.03 at W 26.25); the CF-PC drill governs the uplift.

## 3. Stall-fault force

Hand arithmetic (inputs ASSUMED: T 0.45 N m `liftmotor.holding_torque`, lead 3, d2 10.5, half angle 15):
- lambda = atan(3 / (pi x 10.5)) = atan(0.090946) = 5.1965 deg.
- mu 0.15: phi_n = atan(0.15 / 0.965926) = 8.827 deg; eta = 0.090946 / tan(14.024) = 0.090946 / 0.24976 = 0.36413; F = 2 pi x 0.45 x 0.36413 / 0.003 = **343.18 N per screw, 1029.54 N total**.
- mu 0.20: phi_n = 11.698 deg; eta = 0.090946 / tan(16.894) = 0.29944; F = **282.21 per screw, 846.64 total**.
- eta 0.33 (overlay `jackscrew.efficiency`, rounded mid): 2 pi x 0.45 x 0.33 / 0.003 = **311.02 per screw, 933.05 total** = Quinn's 933.
- mu 0.175 exact: eta 0.32871, 309.80 per screw, 929.39 total.

All DERIVED. Reconciliation: Quinn's 933 N and S3 r7's range are the same formula; 933 N uses one rounded efficiency, S3 r7 uses both ends of `jackscrew.thread_mu`. 933 sits inside the range. The governing value is the low-friction end, **343.18 N per screw, 1029.54 N total**.

Which force reaches which part in stall down (tip on an obstruction above the stop):
- screw, anchor to nut, tension: F_stall per screw, 282.21 to 343.18 N.
- iris pinions, iris mesh and race: 3 F_stall + ring-side weight = 1029.54 + 144.58 = **1174.12 N** (991.22 at mu 0.20), **391.37 N per iris pinion** (330.41) (DERIVED). Quinn's 933 (311 per pinion) omits the ring side. Quinn's own results scaled to 1174.12 N: race F_a = 39.85 + 24.88 + 1174.12 = 1238.85 N, contact ratio 0.581 x (1238.85 / 997.7)^(1/3) = **0.624** (Hertz point contact goes as the cube root); worst iris inner bushing 0.385 x 391.37 / 311.0 = **0.484** (linear, upper bound). Both pass (DERIVED).
- kept parts (core, core seat, collet, receiver, plate), when the obstruction is the core: 3 F_stall + W = **1519.04 N** steel at mu 0.15.
- ring landing on the descent-stop pad (z_A 1025.34): ring to pad to frame; the drill and iris path carry no fault load; screw tension as above.

The Design Notes / registry replacement of the "metal stop 1000 N" rating by "933 N" understates the stop load. The stop sees 3 F_stall + W, up to 1519.04 N (steel, mu 0.15).

What the checks read: `checks_s3.loads(P, spec)`, `thread[mu]["F_stall_per_screw"]` at both ends of `jackscrew.thread_mu`, governing `F_stall_max` (343.18), times `jackscrew.count` for the total. S6 stall-fault rows import that function and add the ring-side weight from the same W_kg terms. No check reads 933 as a literal; 933 is reported as Quinn's mid-friction figure. `loads()` today also computes `per["cut"] = (loads.axial_design - W) / n`; that entry and S3-1's `case: cut` go when 1000 N retires (section 6).

## 4. Bevel geometry, both sets

### 4.1 Angles and cone (hand)

- Ratio 96 / 16 = 6 (DECLARED).
- Gamma = atan(96/16) = atan 6 = **80.5377 deg**; gamma = atan(1/6) = **9.4623 deg**; sum 90 (DERIVED).
- R = 3.5 x 96 / 2 = 168.00; r_p = 3.5 x 16 / 2 = 28.00 (DERIVED).
- Cone distance A0 = 168 / sin 80.5377 = 168 / 0.986394 = 170.317; toe A_t = A0 - 30 = 140.317; k_toe = 140.317 / 170.317 = 0.82386 (DERIVED).
- Back cone distance R / cos Gamma = 168 / 0.164399 = 1021.90 (DERIVED; = H1).
- b sin Gamma = 30 x 0.986394 = 29.592; b cos Gamma = 4.932 (DERIVED).
- Apex identity: heel pitch point lies r_p above (drill) or below (iris) the apex, because R / tan Gamma = 168 / 6 = 28 = r_p.

### 4.2 Drawn-trapezoid expressions (pitch cone; S6-2 judges these)

Section x = 0 (if STOP S6-A picks section_yz as for S3/S4) contains the θ 90 drill and iris pinions at u = +r and screw c at u = -205. Coordinates (r or u, z_F); add 928.5 for tip-relative.

Symbols: z_ad drill apex (-32.00 DECLARED), z_ai iris apex (+59.91 DERIVED), R, r_p, b, Gamma.

| Line | Heel end | Toe end | Values (heel; toe) |
|---|---|---|---|
| Drill gear pitch line (teeth down) | (R, z_ad + r_p) | (R - b sin Gamma, z_ad + r_p - b cos Gamma) | (168.00, -4.00); (138.41, -8.93) |
| Drill pinion upper pitch line (shared element) | same as gear | same as gear | |
| Drill pinion lower pitch line | (R, z_ad - r_p) | (R - b sin Gamma, z_ad - r_p + b cos Gamma) | (168.00, -60.00); (138.41, -55.07) |
| Drill pinion axis | z = z_ad | | -32.00 |
| Iris gear pitch line (teeth up) | (R, z_ai - r_p) | (R - b sin Gamma, z_ai - r_p + b cos Gamma) | (168.00, 31.91); (138.41, 36.84) |
| Iris pinion lower pitch line (shared) | same as iris gear | | |
| Iris pinion upper pitch line | (R, z_ai + r_p) | (R - b sin Gamma, z_ai + r_p - b cos Gamma) | (168.00, 87.91); (138.41, 82.98) |
| Iris pinion axis | z = z_ai | | 59.91 |

All DERIVED. Toe pitch radius of the pinion r_p k_toe = 23.07 (DERIVED). Pinion heel edge vertical at r 168 from z_a - 28 to z_a + 28, midpoint on the pinion axis (S2-3 drawn pitch point convention).

S6-2 hand values: gear pitch line extended to r = 0: z = -4.00 - 168 x (4.932 / 29.592) = -4.00 - 28.00 = **-32.00** (iris: 31.91 + 28.00 = **59.91**); miss distance 0.00 against 0.5. tan(gear pitch angle) from the drawn line = 29.592 / 4.932 = **6.000** against 96/16 = 6, 0.00 percent against 0.5 (DERIVED). Pinion pitch lines meet the drill axis at the same apex (lower drill line: -60 + 168 / 6 = -32.00). B control proposal: gear and pinion pitch angles swapped (line slope 1/6 against the axis) reads tan = 0.1667, 97.2 percent off.

Tooth envelope (tapered depth, converging to the apex): tip line = pitch line offset by a along the cone normal (+-0.164399 in r, -+0.986394 in z), a scaled by k_toe at the toe. Gear heel tip on equal addendum 3.5: (168.58, -7.45) drill, (168.58, 35.36) iris.

### 4.3 Addendum bases (problem)

- Gear OD 337.15 needs a_g = (337.15 - 336) / (2 cos 80.5377) = **3.498** (equal addendum, m) (DERIVED).
- Pinion OD 65.99 needs a_p = (65.99 - 56) / (2 cos 9.4623) = **5.064** (Gleason long addendum) (DERIVED); its mate is a_g = 7.0 - 5.064 = 1.936, gear OD 336.64 (the handoff's "Gleason 336.64").
- H1 draws the gear at 3.50 and H3 the pinion at 5.06: addenda sum 8.56 against working depth 2m = 7.00, 1.56 over at the heel; with a standard dedendum (addendum of the mate + 0.188 m) the drawn tips cross the mate's root line by about 0.90.
- Toe tip corner: Gleason 138.41 - 5.064 x 0.82386 x sin 9.4623 = **137.72** (= H3); equal addendum 137.93 (DERIVED).

S6 draws one basis for both members of a set. Gleason (336.64 / 65.99) keeps H3's toe 137.72 and the 2041.25 highest point; equal addendum (337.15 / 62.90) keeps T12a-3 and moves the highest point to 2039.70. Designer's pick at (b).

### 4.4 Mesh loads (pressure angle 20 deg)

Quinn's 163.3 N per flank on 110.2 N vertical: sin phi = 110.2 / (2 x 163.3 x sin 80.5377) = 0.34209, **phi = 20.00 deg** (DERIVED, fit r6 item 4).

Static weight case, both flanks seated, per drill pinion. Vertical V (gear axial) = drill weight / 3; separating force along the cone normal S = V / sin Gamma; outward pinion thrust H = S cos Gamma = V / 6; normal per flank F_n = S / (2 sin 20).

| Basis | V (N) | S (N) | H, pinion thrust on the inner bushing flange (N) | F_n per flank (N) |
|---|---|---|---|---|
| 35.16 kg steel (feasibility) | **114.97** | 116.56 | **19.16** | 170.40 |
| 26.51 kg CF-PC | 86.69 | 87.88 | 14.45 | 128.48 |
| 33.69 kg (handoff, check) | 110.17 | 111.69 | 18.36 | 163.27 |

All DERIVED; 33.69 kg row reproduces Quinn's 110.2 / 18.4 / 163.3. Drive cap adds 21.8 N tangential per pinion (fit r6, DERIVED), which loads one flank and unloads the other.

Iris pinion in stall down, mu 0.15: V = 391.37 N, H = 65.23 N, F_n both flanks 580.0 N (DERIVED; before the iris hold torque term).

## 5. Lateral: guide deflection and hanger stiffness

### 5.1 Guide options, ring deflection under 100 N (ASSUMED load, Detail 2 item 3(a))

Model: Euler-Bernoulli beam FE (s6_arith.py beam_defl), rods from z_A 12 to 1922.5 (L 1910.5, DECLARED handoff), steel E 200000 (ASSUMED), load at the bushing centre z = ring underside - 30 + 42/2 = ring underside - 9 (`guide.bushing_drop`, `guide.bushing_length`); all rods deflect equally (ring translates), round rods isotropic so k_total = n k_rod. Screws contribute nothing laterally (floating nut, 0.5 radial float). Bushing clearance and housing compliance are not counted. Stations: capture_end bushing at 1016.34 (a 1004.34 from the rod bottom), start 1666.34, load / park 1791.34. "Worst" = maximum over the stroke 1025.34 to 1800.34. Cutting happens with the ring between 1025.34 and 1521.63 (option D slices, tip 184.84 to 681.13), so the capture_end column is the cutting case. Allowance 0.79 at the ring (Quinn, basis (b)).

Hand check of Quinn's basis: EI = 200000 x pi 20⁴ / 64 = 1.5708e9 N mm²; L³ = 6.9733e9; fixed-fixed mid-span 2 x 192 EI / L³ = 86.50 N/mm, 1.156 mm; pinned 2 x 48 EI / L³ = 21.62 N/mm, 4.624 mm. **Reproduces 1.16 / 4.62.** Off-centre (capture_end) per rod at 50 N: pinned P a² b² / (3 E I L) = 50 x (1004.34 x 906.16)² / (3 x 1.5708e9 x 1910.5) = 4.600; fixed P a³ b³ / (3 E I L³) = 1.147.

| Option | Ends | capture_end (mm) | load / park (mm) | worst (mm) | against 0.79 |
|---|---|---|---|---|---|
| 2 x Ø20 rods (as S2 r11) | fixed-fixed | 1.147 | 0.019 | 1.147 | FAIL |
| | pinned-pinned | 4.600 | 0.302 | 4.600 | FAIL |
| | fixed foot, pinned top (base clamp, tie bore) | 2.100 | 0.216 | 2.177 | FAIL |
| 2 x Ø25 | fixed-fixed / pinned / fixed-pinned | 0.470 / 1.884 / 0.860 | | 0.470 / 1.884 / 0.892 | pass / FAIL / FAIL |
| 2 x Ø30 | same | 0.227 / 0.909 / 0.415 | | 0.227 / 0.909 / 0.430 | pass / FAIL / pass |
| 2 x Ø35 | same | 0.122 / 0.490 / 0.224 | | 0.122 / 0.490 / 0.232 | pass all |
| 2 x Ø40 | same | 0.072 / 0.287 / 0.131 | | 0.072 / 0.287 / 0.136 | pass all |
| 3 x Ø20 | same | 0.765 / 3.067 / 1.400 | | 0.765 / 3.067 / 1.452 | 0.025 margin / FAIL / FAIL |
| 3 x Ø25 | same | 0.313 / 1.256 / 0.574 | | 0.313 / 1.256 / 0.595 | pass / FAIL / pass |
| 3 x Ø30 | same | 0.151 / 0.606 / 0.277 | | 0.151 / 0.606 / 0.287 | pass all |
| Rails on 2 members 30-6060 (L 1923.5) | foot fixed, top free | 0.816 | 4.530 | 4.528 | FAIL |
| | foot fixed, tops tied (pinned) | 0.162 | 0.020 | 0.169 | pass |
| | fixed-fixed | 0.089 | 0.002 | 0.089 | pass |
| Rails on 3 members | top free / tied / fixed | 0.544 / 0.108 / 0.059 | 3.020 / 0.013 / 0.001 | 3.018 / 0.112 / 0.059 | FAIL / pass / pass |

All DERIVED (fixity ASSUMED). Rails: 30-6060 I = 3.0e5 mm⁴ ASSUMED (catalogue value not on file; the outer wall alone gives 2.84e5, DERIVED), E 69000, rail carriage compliance and the member splice (section 7) not counted. Rod diameters for pinned ends: Ø31.1 for 2 rods (DERIVED, 20 x (4.624 / 0.79)^0.25); for fixed ends Ø22.0.

Smallest passing options for every end condition: 2 x Ø35 rods, 3 x Ø30 rods, or rails on members whose tops are tied together. Rails on untied cantilever members fail by 5.7x.

Ring tilt (outside Quinn's term set): the 100 N tip load puts 100 x 831.5 = 83,150 N mm on the ring about the guide-bushing plane (bushing centre 9 below the ring underside; agrees with the Systems Engineer's 83.15 N m), carried by the screws as axial couples (single short bushings take no moment). Worst screw ± 83,150 x 205 / (1.5 x 205²) = **270.41 N** (DERIVED; Systems Engineer 270.4). Elastic tip shift from screw stretch, nut to anchor bearing: capture_end 0.004 mm, start 0.067, load 0.080 (DERIVED, root area 56.75 mm²). The floating nut's 0.05 axial play (`ring.nut_axial_play`) opens on the unloading screw when 270.41 exceeds the static 163.17 N, i.e. above L = 100 x 163.17 / 270.41 = **60.3 N** steel (49.9 N CF-PC); the dead band then adds 0.05 / 307.5 x 840.5 = **0.137 mm** at the tip (DERIVED). Finding for S2/S3: the floating-nut play is a tilt dead band under the lateral load.

### 5.2 Hanger requirement

Hanger length 752 (z_F -88 to -840, DERIVED). Quinn: at least 22.5 N/µm, roller to ring. If 22.5 applies to the roller set and hanger in series, the hanger needs 1 / (1/22.5 - 1/50) = **40.9 N/µm** with rollers at 50 N/µm (DERIVED; 50 is the Engineer's analysis value).

Premise of every value below: the hanger root sits on the three support boxes, the same points that carry the drill pinions, so ring-plate flex tilts drill and hanger together. Rooted on the 12 mm plate between those points, ring flex alone limits the hanger to 1.5 R² / (c_r L²) = 1.5 x 175² / (1.34e-3 x 752²) = **0.061 N/µm** at R 175 (c_r 1.34e-3 mm/N, Quinn's ring compliance at a pinion support) (DERIVED). The ring flex term exceeds the requirement by 370x; the root must be on the support boxes or on a much stiffer ring.

### 5.3 Hanger forms (s6_arith.py truss_k, hz2.py; steel E 200000, G 79300; top fixed, bottom ring rigid in plane, load a pure force at the ring centre)

| Form (ASSUMED geometry) | k (N/µm) | mass (kg) | against 22.5 |
|---|---|---|---|
| Three-leg tower, chords at R 175 on 90 / 210 / 330, single diagonal per face, 4 bays: chords Ø30x3, diagonals Ø20x2 | 8.41 | 10.7 | FAIL |
| same, chords Ø40x4, diagonals Ø30x3 | 16.67 | 20.3 | FAIL |
| Three-leg tower, X-braced faces, 3 bays, chords Ø30x3, diagonals Ø20x2 | 11.63 | 12.4 | FAIL |
| X-braced, 3 bays, chords Ø40x3, diagonals Ø25x2.5 | 16.62 | 17.6 | FAIL |
| **X-braced, 3 bays, chords Ø40x4, diagonals Ø30x3** | **22.22** | **23.8** | FAIL by 0.28 |
| Hexapod (three bipods), top r 170 at 90 / 210 / 330, bottom r 130 at 30 / 150 / 270, struts Ø25x2 / Ø40x4 | 4.16 / 13.01 | 5.2 / 16.4 | FAIL |
| Closed shroud tube, steel Ø270 x 3, flange on the support boxes | **25.55** (bending 31.64, shear 132.68) | **14.9** | pass |
| Closed shroud, steel Ø270 x 5 | 42.6 | 24.6 | passes 40.9 |
| Closed shroud, 6061 Ø270 x 8 | 22.15 | 13.4 | FAIL by 0.35 |

All DERIVED. Shroud hand check: r = 133.5, I = pi r³ t = 2.2424e7 mm⁴; k_b = 3 E I / L³ = 3 x 200000 x 2.2424e7 / 4.2526e8 = 31,638 N/mm; k_s = G (A/2) / L = 79300 x 1258.2 / 752 = 132,680; series 25,547 N/mm; mass 2516.4 mm² x 752 x 7.85e-6 = 14.85 kg.

The braced three-leg hanger the brief names reaches 22.2 N/µm at 23.8 kg in its best tried size; it is shear-limited (face diagonals), and bending alone would need only about 350 mm² chords at R 175. A closed tube reaches 22.5 at 14.9 kg. Legs must stay inside r 171 where they pass the anchor brackets and lift motors (r 181 / 184 inner faces, z_A 891.5 to 1005.5) at capture_end, outside r 130 past the cap. A hanger to 22.5 N/µm adds about 15 to 24 kg of moving mass (W about 66 to 75 kg, ASSUMED form); 75 kg would bring retract with bind level with the stall cap (74.37 kg, section 2.3). Roller and band compliance in series not counted.

## 6. S3-3 order in the stall-down fault; S3-1 senses

Stall down = tip on an obstruction above the stop (core or stub), lift motors driving down at stall. The drill mesh unloads (pinions below the drill bevel move away from it; fit r6 l.164, premise DECLARED by Quinn). Iris and spider joint belong to another developer: the barrel-to-head link is declared.

Ring-to-drill segment, replacing `ring|bearing`, `bearing|drill_tube`, `drill_tube|drill_head` in chains a, b, c:

| # | Pair | Kind | Direction of the load in the fault | Face z_F (z_A at capture_end) |
|---|---|---|---|---|
| 1 | nut \| nut_housing | face | nut flange pushes the housing counterbore shoulder down (as the old cut case) | shoulder: nut_z + 15 - 8 |
| 2 | nut_housing \| ring | one_body | | |
| 3 | ring \| support_box (90 / 210 / 330) | fastened | box pushed up off the lobe top; box bolts in tension (Quinn 222.6 N per bolt at 933 N) | lobe top -76.00 (1037.34) |
| 4 | support_box \| bushing (iris axis) | one_body | plates carry the bushing up | |
| 5 | bushing \| iris stub shaft | face | shaft top bears up on the bushing bore top | 59.91 + 6 = 65.91 (1179.25) |
| 6 | iris stub shaft \| iris pinion | one_body | | |
| 7 | iris pinion \| iris bevel | mesh (new kind, or declared) | pinion teeth push the iris bevel down; 330.41 to 391.37 N per pinion | pitch element, heel 31.91 |
| 8 | iris bevel \| race (arc insert, balls, V insert) | face | race in compression, downward on the iris bevel (H5) | 15.91 (1129.25) and the V at 12.00 |
| 9 | race \| drill flange-bevel | one_body (V insert bonded) | | |
| 10 | drill flange \| back cap | face | flange underside presses the cap aft face down; M6 bolts unloaded | 0.00 (1113.34) |
| 11 | back cap \| outer barrel | declared or face | socket floor on the barrel end if the barrel bottoms in the Ø152.60 x 10 socket; otherwise bond and 6 dowels in shear (fastened). Handoff does not say which | -118.50 (994.84) |
| 12 | outer barrel \| drill head | declared | other developer's joint | |
| 13 | drill head \| core | declared | load application, reaction up on the cutter (+Z), as the old cut arrow | tip |

Base route and screw (unchanged order): core | core_seat (face), core_seat | collet (one_body), collet | receiver (face), receiver | base_plate (face, shoulder z_A 12), base_plate | base_frame, frame member, bracket, anchor, anchor bearing, locknut, screw. Every link keeps its old sense: the obstruction reaction at the tip points up, as the cut reaction did.

S3-1 senses:
- **Stall down:** the obstruction pushes the ring up through the iris path; the nut pushes the screw up; the anchor below reacts it. Anchor-to-nut segment in **tension**, F_stall per screw 282.21 to 343.18 N; nut-to-guide segment unloaded (radial top guide). S3-1 keeps its form with `case: stall_down` in place of `cut`; the load arrow stays +Z on the cutter; least margin nut bottom - anchor line at capture_end = (1031.34 - 15) - 990.50 = **25.84** (DERIVED, unchanged from S1 r10).
- **Stall up** (ring driven up into the top guide blocks at 1875.50): the ring pushes the nut down; anchor-to-nut segment in **compression**, 343.18 N per screw; S3-2 covers it. The drill path carries weight only.
- **Static W:** compression 163.17 N per screw, ring hangs from the shoulder-screw heads (lifting cases, `nut_screws_c`).

Static weight chain (S6-4 under (A), for comparison): drill head, barrel, cap, flange-bevel, drill mesh (both flanks), drill pinion, stub shaft (shaft bottom on bushing bore bottom, z_F -38.00), bushings, plates, box bottom on the lobe top z_F -76 (face, compression), ring, housing, shoulder screws, nut, screw, anchor.

## 7. Frame members and stock

| Member | Expression | Length | Tag |
|---|---|---|---|
| a, b (feet on the plate top z_A 12) | top_guide_z 1875.5 + 60 - 12 | **1923.50** | DERIVED |
| c (foot on the rail top z_A 0, in the notch) | 1875.5 + 60 | **1935.50** | DERIVED |
| frame top | 1935.5 + 60 | 1995.50 z_S (4.50 under the soft 2000) | DERIVED |

Stock: 30-6060 on hand 1540 x 4, 980 x 4, 952 x 1, 728 x 2 unallocated (params `stock.on_hand`, DECLARED; base frame uses 644, 488, 468, bom_stock_allocation.md). Shortfall per member against 1540: **383.50** (a, b), **395.50** (c); total 5782.50 for three members against 4620 in three 1540s, short 1162.50 (DERIVED). Spliced from stock: 3 x 1540 plus two 980s cut 383.5 + 383.5 and 395.5 (+ kerf) covers it (DERIVED); one joint per member at about z_A 1552 (a, b) / 1540 (c), inside the ring stroke 1025 to 1812. A splice in a member that carries a guide rail or the top guide breaks the stiffness and straightness assumed in section 5.1; a new single length of 1935.5 or more (vendor stock) removes it. The guide rods (1910.5, steel, bought) have no stock limit.

## Gameplan lines to change

1. Echo Site Registry, row "Axial design load **1000 N**: retired" (line 874 as read today), drill-weight fragment.
Old:
```
axial loads are drill weight (330.5 N steel / 245.6 N CF-PC) and the lift-stall fault
```
New:
```
axial loads are drill weight (344.92 N steel / 260.06 N CF-PC at the feasibility masses 35.16 / 26.51 kg; Quinn's 330.5 / 245.6 N are on the handoff 33.69 / 25.04 kg; Loftsman 1.5 (a)) and the lift-stall fault
```
2. Same row, kept-part fragment.
Old:
```
kept parts see 3 F_stall + W, 1504.64 / 1321.74 N at W 48.43 kg;
```
New:
```
kept parts and the metal stop see 3 F_stall + W, 1519.04 / 1336.14 N at W 49.90 kg (drill 35.16 kg, hanger excluded); the iris mesh and race see 3 F_stall + ring-side weight, 1174.12 / 991.22 N (research/sean/cr_scratch/step1.5_loftsman_arithmetic.md section 3);
```
