## Corrections to the brief

1. The brief says the S2 hanger text should be "replaced to match the 48.3 x 5 struts". Design Note 47 addendum 4 (m) ended at "Switch to A": friction-grip M16 joints on **48.3 x 4** struts. The overlay has hanger.strut_wall 4.0 (DECLARED, overlay ASSUMED). The S2 text reads 48.3 x 4.0, which is the correct value. I checked the correction against 48.3 x 4.
2. TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp) had 2 entries before my runs (mpl, system-commandline-sentinel-files) and 3 after (MEASURED). The third, cutjig_run_2wotfpdp, holds per-control folders: BUDGET-B3, B4, B5, CALL-B3, HDEP-B, K4-B26, LPOSES-Z. It is another process's check_sketch.py --controls run root (check_sketch.py l.1206). It is not mine. I ran no check_sketch.py of any tier, stopped no process and ran no git command. Python ran with -B and PYTHONDONTWRITEBYTECODE=1.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open2\r3l\ (scripts\hand.py, hand.log; scripts\struts.py, struts.log; rd_diff.txt).

## Verdict

**FIX.** There are 2 FIXes (LF2RX-1, LF2RX-2) and 2 class-repeat referrals to the orchestrator for an A.4 ruling (LF2RX-3, LF2RX-4).

- **Agrees with the JSON.** Every changed reported value in S3 r13, S4 r7 and S6 r6 matches my hand value to the printed digit. So do W, the S3-2 margins, the S6-12 to S6-15 measured values and the placements of the new parts (section 1).
- **LF2RX-1.** The S1 mass report puts the hanger struts and end fittings 10 mm low and foot plate c 11 mm low. com_height moves 1.38 to 1.50 mm. Two of the eight tip-force prints move 1 N.
- **LF2RX-2.** The S6 members-stock row still prints the r14 column lengths.

## 1 Hand values beside the JSON

These come from the wip records (MEASURED) and the overlay keys, recomputed in scripts\hand.py (DERIVED). W = 82.5082 kg, 809.405 N.

### 1.1 W and S3 (Tr14x3)

Thread: d2 12.5, P 3, d3 10.5, flank 15 deg. lambda = atan(3 / (pi x 12.5)) = 4.367 deg.

| Quantity | Hand | JSON |
|---|---|---|
| W, sum of the 23 W items | 82.508 kg (71.3252 + hood 0.31 + camera 0.15 + struts 2.621 + end fittings 5.546 + top node 0.865 + nuts 0.27 + lug 0.42 + guard 0.80 + stabilizer 0.201) | 82.5082 kg |
| W/3, W/2 | 269.80, 404.70 N | 269.80, 404.70 |
| tan(lambda + rho'), mu 0.15 / 0.2 | 0.23447 / 0.28801 | (not printed) |
| F_stall at T 0.6 = 2T / (d2 tan) | 409.44 / 333.33 N | screw_share stall 409.44 |
| 3 F_stall (band) | 1228.32 / 999.98 N | 999.98 to 1228.32 |
| N5 = 3 F_stall + W | 2037.72 / 1809.39 N | 2037.72 / 1809.39 |
| Quinn 933 against the band top | -295.32 | -295.32 |
| Torque, static | 0.3954 / 0.4857 N m | 0.395 / 0.486 |
| Torque, capture lift (W/3 + 34.01) | 0.4452 / 0.5469 N m | 0.445 / 0.547 |
| Torque, retract (W/3 + 100 = 369.80) | 0.5419 / 0.6657 N m | 0.542 / 0.666 |
| Pull-out share, 0.547 / 0.6 | 91.1 % | 91.1 % |
| Rapid share, 0.395 / 0.6 and 0.486 / 0.6 | 65.9 %, 81.0 % | 66, 81 |
| Retract mu limit, solved at 0.6 N m | 0.1735 | 0.174 |
| Bind freed (3 screws) | 418.91 / 190.58 N | 418.91 / 190.58 |
| P_cr, K 0.7, L 870, E 200000, I = pi 10.5^4 / 64 | 3175.6 N | 3175.6 |
| S3-2 per screw (static / capture / retract / lateral / stall_up) | 11.77 / 10.45 / 8.59 / 5.83 / 7.76 | 11.77 / 10.45 / 8.59 / 5.83 / 7.76 |
| S3-2 two-screw | 7.85 / 6.97 / 5.72 / 3.88 | 7.85 / 6.97 / 5.72 / 3.88 |
| K 1.0, L 870 (P_cr 1556.0) | 5.77 / 5.12 / 4.21 / 2.85 / 3.80; two 3.84 / 3.41 / 2.81 / 1.90 | same |
| K 0.5, L 815.84 (P_cr 7077.9) | 26.23 / 23.30 / 19.14 / 12.98 / 17.29; two 17.49 / 15.53 / 12.76 / 8.66 | same |
| K 1.0, L 815.84 (P_cr 1769.5) | 6.56 / 5.82 / 4.78 / 3.25 / 4.32; two 4.37 / 3.88 / 3.19 / 2.16 | same |
| S3-2 least margin | 5.826 (lateral) | 5.826 |

The ruled numbers of Design Note 47 addendum 4 (n) all hold at this W: N5 2037.72, race 0.986 (unchanged W), rapid threshold 0.486, retract mu limit 0.174, band 0.542 to 0.6.

### 1.2 S4 and S6

| Quantity | Hand | JSON |
|---|---|---|
| S4 seat bearing, 2037.72 / (pi (50.5^2 - 50^2) = 157.86 mm2) | 12.908 MPa | 12.91 |
| Ring-side weight, W - drill 35.16 | 47.348 kg, 464.48 N | 47.35 kg |
| Race fault, 1228.32 + 464.48 / 999.98 + 464.48 | 1692.80 / 1464.47 N | 1692.80 / 1464.47 |
| Per iris pinion | 564.27 / 488.16 N | 564.27 / 488.16 |
| Axial thrust (x 1/6, the r5 ratio) | 94.04 / 81.36 | 94.04 / 81.36 |
| Bushings, k (213.83 - 153.20) / 30 and (183.83 - 153.20) / 30 | 1140.4 / 576.1; 986.6 / 498.4 N | 1140.3 / 576.0; 986.5 / 498.3 |
| Bushing pressure on 120 mm2 | 9.50 / 8.22 MPa | 9.50 / 8.22 |

The bushing difference of 0.1 N is the printed k at u 153.20. The r5 ratio 1066.4 / 527.70 = 2.0209 is the same. This is NOTE only.

| Quantity | Hand | JSON |
|---|---|---|
| Strut horizontal, sqrt(235^2 + 140^2 - 235 x 140) | 204.756 | 204.756 |
| Strut length, sqrt(722^2 + 204.756^2) | 750.473 | 750.473 |
| Strut A, pi x 44.3 x 4 | 556.69 mm2 | (not printed) |
| Strut mass, 6 A L x 7.85e-6 | 19.677 kg | 19.678 |
| Strut axial k, EA / L | 148357 N/mm | (not printed) |
| 3 k (h/L)^2 | 33.131 N/um | 33.13 |
| With joints, 1/k = L/EA + 2/905000 | 24.951 N/um | 24.95 (S6-12) |
| Residual, 1 / (1/22.5 - 1/k_lat) | 229.08 (229.14 on the rounded 24.95) | 229.13 |

The 0.05 residual difference comes from the key reading the rounded stored stiffness_lateral. This is NOTE only.

The remaining S6 checks:

- **S6-13** (W unchanged since my re-sign): a, b 904.75 N, c 690.4 N. JSON 904.8, 690.4.
- **S6-15:** 5.275. JSON 5.28.
- **S6-14:**
  - Engaged tip 274 - 20 = 254; withdrawn 254 + 32 = 286.
  - 286 - 274 = 12 outside the lug; 286 - 284 = 2 into the block.
  - Trip 274 + 10 = 284 <= 286, so the window inside the band 195 to 274 is 0.
  - JSON: "withdrawn tip 12 outside the lug, 2 into the block; enable trip s 284.00 ... window 0".
  - The cam text (contacts open at tip 285, positive at 283) lies inside the key bound (s >= 284). Consistent.

### 1.3 Placements of the parts that changed (MEASURED from check_stack at load and capture_end, hand beside)

- **hood_23c.**
  - z (park): underside 1916.34 - 28.6 - 3 - 1.5 = 1883.24; top 1949.44. JSON S2-5b: 1883.24 to 1949.44.
  - r_out: 333.83 + 3 + 1.5 + 10 = 348.33, which is S2 extent y 348.33.
  - At capture_end (S6): ring top 1097.34, axis 1141.34. The U is cut as follows:
    - top wall r 257.83 to 336.83, z 1172.94 to 1174.44;
    - end wall r 336.83 to 338.33, z 1108.24 to 1174.44;
    - underside r 257.83 to 336.83, z 1108.24 to 1109.74.
  - Gap to the motor (r 333.83, z 1112.74 to 1169.94): 3.00 on every face. Foam r 338.33 to 348.33 is not drawn, as the row says.
- **camera.** tip + 98.5 - 10 - 30 gives z_S 1068.34 to 1098.34 at load (stack 1068.34 to 1098.34) and 293.34 to 323.34 at capture_end (stack the same). The plane x = 0 holds the theta 270 radial. Radial gap to carrier c apex: 140 - 110.3 = 29.7.
- **park_pin_lug.** z_S 1820.34 to 1860.34 at load (ring underside - 40, stack the same); mass item at 1840.34, the pin axis.
- **Foot plates a, b.** z_S 72 to 82, mid 77.0 (stack 72.0 to 82.0).
- **S2-5b strike list.**
  - Lug 1820.34 to 1860.34.
  - Guards 1, 3: ring top 1872.34 + 120 = 1992.34.
  - Hood 1883.24 to 1949.44.
  - All agree.
- **S1 strut outlines (_strut_outline).** For hanger_90_30:
  - xt 0, xb 121.24, z 1138.34 to 1860.34.
  - Horizontal half-width 24.15 x 732.11 / 722 = 24.49 (poly 24.49).
  - Plan x band -19.46 to 140.70.
  - The left edge meets x -19.46 at z 1860.34 - 5.03 x 722 / 121.24 = 1830.39 (poly 1830.4).

  hanger_210_270:

  | Quantity | Hand | Poly |
  |---|---|---|
  | Half-width, 24.15 x 750.14 / 722 | 25.09 | -25.09 bottom |
  | Cut at x -206.17 | z 1860.34 - 22.44 x 722 / 203.52 = 1780.74 | 1780.74 |

  hanger_210_150 is cut at 1841.11 (hand 1841.04 on a rounded dx).

  Every vertex checks. The projection is right: a cylinder projects orthographically to a band of half-width R about its projected axis. See NOTE N1 for the corner cut.

## 2 FIXes

### LF2RX-1 S1 mass report: hanger struts and end fittings 10 low, foot plate c 11 low (s1_mass_report.py l.61 to 68, l.92)

**Struts and end fittings.**

1. l.61 sets zh = (ring z_min + stabilizer_ring z_max) / 2 = (1860.34 + 1118.34) / 2 = 1489.34 at load.
2. The struts run from the node-block top, at stabilizer top + hanger.node_block_height 20 = 1138.34, to the ring underside 1860.34. This is hanger.drop 722 (overlay expr), the S1 row z_rule and the S2-5b extents 1138.34 to 1860.34. The midpoint is **1499.34**.
3. The 19.678 kg of struts and the 5.546 kg of end fittings (12 ends, 6 per node plane) are both placed 10.00 low.
4. The formula dates from the 742 drop to the stabilizer top (Loftsman 1.5 (b) FIX 1). The node block came in at the P2 re-check. The accepted r14 carried the same 10 mm on 17.057 kg.

**Foot plate c.**

1. S1 has no foot_plate_c row, so _mz("foot_plate_c", zb) falls back to the base-plate mid 66.0.
2. The plate lies on the base plate top, z_A 12 to 22, which is z_S 72 to 82, mid **77.0**. This is frame_upper.foot_c_plate_x source, the S3 and S6 foot_plate_c rows, and member c z_min base.plate_thickness + foot_plate_thickness.

**Top node.**

1. hanger.top_node_mass 0.865 is 3 top-node blocks 30 x 40 x 20 under the lobes (0.565) plus the top clevis cheeks (0.30).
2. It is placed at the ring mid 1866.34. The blocks sit at ring underside - 20 to the underside, mid 1850.34, which is at least 16 low of the filed value.
3. The cheeks hang lower still. The row label "clevis cheeks (6 joints)" also omits the blocks.

**Corrected values** (hand.py, DERIVED; all three corrections, top node at ring_bottom - 10):

| Pose | com_height JSON | Hand | Tip at CoM JSON | Hand |
|---|---|---|---|---|
| load | 1194.80 | 1196.17 | 476.63 (477) | 476.08 (476) |
| start | 1135.99 | 1137.37 | 501.30 (501) | 500.70 (501) |
| capture_end | 855.14 | 856.52 | 665.94 (666) | 664.87 (665) |
| park | 1253.39 | 1254.89 | 417.23 (417) | 416.73 (417) |

The struts and fittings alone account for 252.24 kg mm / 190.956 = 1.32 mm (park 1.44). Mass, W and the frame-top tip forces 272 / 249 N do not move.

**Fix (The Engineer):**

- l.61: zh = mid(feats["hanger_90_30"]), the strut row z band.
- l.92: fallback for foot_plate_c is mid(feats["foot_plate_a"]), the same z band, in place of zb.
- l.68: top-node z = feats["ring"]["z_min"] - g("hanger.node_block_height") / 2, and the label "top-node blocks and clevis cheeks".
- Dry run: hand.py above. Re-run s1_mass_report.py --rev 15 and s1 --rev 15. The S1 RPT com_height and tip_force rows move as tabulated.

### LF2RX-2 S6 s6_members_stock prints the r14 column lengths (checks_s6.py l.1559)

1. The row prints "columns a, b 1975.40 and c 1987.40 long ... columns 5938.20 from one 6 m length".
2. Those are top_tie_z - base.plate_thickness and top_tie_z: tubes from the plate top and from z_A 0.
3. Since Design Note 47 addendum (a) and addendum 3 (i), all three tubes stand on 10 mm foot plates on the plate top. frame_upper_a, b and c z_min are base.plate_thickness + frame_upper.foot_plate_thickness = 22 in S1, S3 and S6.
4. Each tube is 1987.40 - 22 = **1965.40**; the three total **5896.20**.
5. The S1 r15 mass report already uses 5896.20 (columns 41.472 kg = 5.8962 x 7.0336 kg/m; r14 41.767 = 5.9382 x 7.0336).

Fix (The Engineer): l.1559 reads each length as top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness, and the total as 3 x that. Dry run: 1965.40 x 3 = 5896.20 <= 6000, so one 6 m length still serves (DERIVED).

## 3 Class repeats to the orchestrator (A.4)

These are text only. No key, gate or control reads them.

- **LF2RX-3 (class of Designer N1, stand-in text on designed struts).**
  - The S1 and S6 strut shape texts still end "stand-in drawn as its node-to-node centreline in section_full ... (stand-in, owner The Designer, Design Note 37 B3...)". Examples: s1_spec.yaml l.2194, 2235, 2275, 2316; s6_spec.yaml l.947, 996, 1044.
  - In 2.R, S1 draws the tube outline and S6 draws the struts in the inset.
  - The neighbour sources "stand-in struts meet at a shared node ... node detail deferred to the designed hanger" remain: S1 l.2207, 2208, 2248, 2288; S6 l.960, 961, 1009.
  - The s6_spec figure verdict line l.128 still reads "the hanger struts read as a stand-in (callout_hanger)".
  - The S2 rows are corrected (section 4).
- **LF2RX-4 (class of LF2R-6, superseded carrier numbers).** The node_block_30 / 150 / 270 shape texts, s6_spec.yaml l.879, 901, 923, read "block to carrier 8.00". The sources two rows down now read 9.70 (r 120 - apex r 110.3). The shape should read "block to the carrier apex 9.70".

## 4 Orchestrator A.4 text corrections

- **Designer N1 (S2 hanger text): CLOSED.**
  - s2_spec.yaml l.1302 and l.1322 read "steel tube strut 48.3 x 4.0 (designed hanger, Design Note 46 D9 B) ... its projected strip drawn phantom".
  - s2_plan.py l.329 reads "phantom, brown: hanger struts 90-30 and 90-150 (the load-sector pair)".
  - No "42.4" in s2_spec.yaml or s2_plan.py. The value matches hanger.strut_wall 4.0 (Correction 1).
- **LF2R-6 (S6 carrier and screw texts): CLOSED.**
  - s6_spec.yaml l.891, 913, 935 read "block r 120 to the carrier apex r 110.3: 9.70 (Designer 2.R R1d 3; was r 112: 8.00 ...)".
  - l.170 reads "screws at r 104, t +-23 (Designer 2.R R1d 3)".
  - l.171 reads "x +23" and "the x -23 head".
  - l.860 and 861 read x -23, r 104, t -23.
  - The shape texts l.879, 901, 923 are LF2RX-4.

## 5 NOTEs

- **N1, S1 strut corner cut.**
  - _strut_outline clips the true band to the plan-strip x band. The strip ends square at the node points.
  - The horizontal cut of the tube at a node plane is an ellipse with semi-axes 24.15 and 24.15 / cos 15.83 deg = 25.10. Its x reach is the band half-width: 24.49 for 90_30, 25.09 for 210_270.
  - The drawn outline therefore loses a corner triangle at each node:

    | Strut | x | z |
    |---|---|---|
    | 90_30, 90_150 | 5.03 | 29.95 |
    | 210_150, 330_30 | 2.20 | 19.3 |
    | 210_270, 330_270 | 22.44 | 79.6 |

  - The real tube stops short of the node (tab 40 into a slotted end, clevis), so neither outline is the hardware. The cut is the K8 projected_extent convention. It hides no K7 pair in S1, because the side view's y separation is not tested. The Designer may state the tube-end cut when item 6 (bolt heads, cheeks) is drawn.
- **N2, S2 r15 tip_force_footprint.** It reads s1_mass_report_r14.json: 423 / 444 / 582 / 364 N against S1 r15's 477 / 501 / 666 / 417 N (476 / 501 / 665 / 417 under LF2RX-1). The acceptance order (S1 first, S2 re-run, gameplan l.387) clears it. S2 must be re-run after S1 r15 is accepted, not accepted as filed.
- **N3, residual stiffness print.** The print is 229.13, read from the rounded stiffness_lateral 24.95. The unrounded value is 229.08.
- **N4, bushing prints.** They sit 0.1 N under k = 2.021 x F, because u 153.20 is printed rounded. The ratio is unchanged since r5.

## Gameplan lines to change

none
