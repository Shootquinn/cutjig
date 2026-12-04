# Corrections to the brief

1. **Lower carrier-bolt head is not the only head in the way.** The brief names the lower carrier-bolt head (s 191 +- 5, z 975.5 to 985.5). The upper bolt in the same column (s 191, z 993.5, head z 988.5 to 998.5) also meets the free-end path. The withdrawal column runs to z 991.5, 3.0 into that head, and the S2-8 tool envelope (+100 above the head) passes both (DERIVED). Thinning the web clears the free-end head from the web face. It does not clear the carrier-bolt heads at s 191: those sit on the web face, at |t| 33 to 39 after thinning. Both s 191 heads must stand below the web face. The fix in section 1 counterbores all four.
2. **Basis of the web stiffness 6.05e7 (L0 3.3, not stated there).** The web is a cantilever plate bending about s over its free length, from the carrier-foot top (955.5) to the block bottom (975.5), so L 20: k = E I / L, I = 42 x 12^3 / 12 = 6048 mm^4, E 2.0e5, k = 6.048e7 N mm/rad (DERIVED). The restated value in section 1 uses the same basis.
3. **Cell c cannot keep its cable inside the 608 footprint.** At theta 270 the cell's fixed (cable) end sits at s 304 = y -304, flush with the plate edge (loadcell.s_out = frame_upper.radius + profile.width / 2). A cable leaving that end face along its axis is outside the footprint from its first millimetre. The overshoot is at least the strain relief plus the bend radius (section 2). No route choice removes it; only moving cell c inboard or reversing the beam would. Reversing the beam breaks the flexure premise (section 3). Moving the cell is not proposed.
4. **The tray rectangle already overlaps the frame.** Tray 560 x 520 (x +-280, y +-260, params.yaml tray.length / width, ASSUMED). Foot plates a and b reach x +-282.3, and the column a and b outer faces reach x +-278.3, both inside that rectangle (DERIVED). The tray must already be cut around the columns. Route clearances to the tray below are given off the foot plates.
5. **Series stiffness.** The Loftsman's 3.541e7 (FIX 3) is right for the old web (DERIVED, 1 / (1/6.05e7 + 1/9.6e7 + 1/7.74e8)). Section 1 supersedes it with the thinner web.

Frame as L0: s radial along jackscrew.angle [30, 150, 270] (b, a, c), t counter-clockwise, loadcell.side [-1, 1, -1], |t| on the cell side, z_A. Dry runs: D:\Unleashed Robotics\_scratch\cutjig\open2\l2d_des\route.py. It evaluates every S2 row at every pose through check_stack.evaluate_spec against the live docs/sketches specs and overlay; output in route_out.txt. Read only, no check_sketch run. TMP D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before, 2 after (MEASURED).

## 1 Head clearance (Loftsman FIX 1)

**Pick: thin the web to 10 over its full length, and counterbore the four carrier bolts as low-head socket screws.** The cell holes stay as declared, and both readings of hole_across stay admissible.

| Item | Old | New |
|---|---|---|
| Carrier web \|t\| (loadcell.web_t) | 23 to 35 (12 thick) | **23 to 33 (10 thick)** (ASSUMED) |
| Web s, z, pad | s 184 to 226, z 945.5 to 998.5, pad \|t\| 21 to 23 over 975.5 to 998.5 | unchanged |
| Carrier bolts | 4 x M6 8.8, heads on the web face (\|t\| 35 to 41) | **4 x M6 x 20 DIN 7984 8.8 low-head socket (dk 10, k 4) in counterbores D11 x 4.5**. Head top 0.5 below the web face (\|t\| 32.5). Same pattern: s 191 / 219, z 980.5 / 993.5. Grip: web 5.5 + pad 2 = 7.5, so 12.5 engaged in the block (ASSUMED) |
| Upper counterbores (z 993.5) | none | Open 0.5 through the web top (993.5 + 5.5 = 999.0 against 998.5). The head bearing annulus (r 3.2 to 5.0) lies wholly in the web: 993.5 + 5.0 = 998.5 (DERIVED). web_z_top stays 998.5 |
| Free-end and fixed-end M6 | free 8.8 (head type open), fixed ISO 4762 | **both ISO 4762 8.8 socket head, D10 x 6** (section 4) |

Dry run (DERIVED, route.py head_check; head D10, holes at s 186 and 199):

| Hole \|t\| (reading) | Head \|t\| | To web face, old (35) | To web face, new (33) |
|---|---|---|---|
| 47 (centre line, working layout) | 42 to 52 | 7.00 | 9.00 |
| 39.5 (diagonal, hole_across / 2 inboard) | 34.5 to 44.5 | **-0.50** | **1.50** |
| 54.5 (diagonal, outboard) | 49.5 to 59.5 | 14.50 | 16.50 |

- Carrier-bolt heads: no part stands beyond \|t\| 33 over s 184 to 226, z 945.5 to 998.5. The free-end withdrawal column (z 955.5 to 991.5) and the tool column above it clear the web and every carrier-bolt head by 1.50 or more at both readings (DERIVED).
- Hex head M6 at the free end (10 AF, 11.05 across corners) would leave 0.97. A 10 AF socket (D16) would not clear the web. Hence the socket head and a 5 mm key or bit from above (section 4).
- Fixed end: unchanged at 2.00 (heads s 274 or more against the leg face 272; \|t\| 34.5 against the flank at 30).
- Expected S2-8 after Software Engineer FIX 1 (a) (both readings tested): least 1.50 at the free end, 2.00 at the fixed end. S2-8-B2 (plant web_t [23, 45]) still fires at the free end.

Restated values (DERIVED):

| Quantity | Old | New |
|---|---|---|
| Carrier web rotational stiffness, E I / L (b 42, L 20, E 2.0e5) | 6.05e7 (h 12, I 6048) | **3.50e7** (h 10, I 3500 mm^4). The counterbores sit above the free length (z 975.5 and up) and do not enter it |
| Series: web + cell torsion 9.6e7 (ASSUMED section) + seat clamp 7.74e8 | 3.54e7 (Loftsman FIX 3) | **2.48e7** (1 / (2.857e-8 + 1.042e-8 + 1.292e-9) = 1 / 4.028e-8) |
| Ratio to the requirement 5.49e6 (mount_stiffness_min) | 6.45 | **4.52** |
| k L_t / E I (L_t 870, E I 1.193e8) | 258 | 181. The mount still reads as fixed, so K stays 0.7 |
| Web bending stress at 409.44 N | 7.3 MPa (L0) | 10.5 MPa (scaled by (12/10)^2) |
| Carrier mass, each: web 42 x 10 x 53 = 22260, pad 1932, foot 20280 - 4200 = 16080; 40272 mm^3 x 7.85e-6 (holes and counterbores not deducted, as L0) | 0.344 | **0.316 kg** |
| Three carriers | 1.032 (mass report r16) | 0.948 |

Other effects:
- Carrier-foot pieces: side*t 33 to 62 at s 174 to 226, and 23 to 33 at s 174 to 184. The rows that read web_t follow.
- Topologist FIX 2 azimuth for bracket_anchor_k: atand((23 - 2 + 33) / (184 + 226)) = 7.503, giving b 22.497, a 157.503, c 262.497 (DERIVED; was 22.222 / 157.778 / 262.222).
- Descent arm a to the web face: \|t\| 70.96 - 33 = 37.96 (was 30 to a head top at 41; Loftsman N2).
- The 2.0 off the coupling sleeve (pad face \|t\| 23 against the sleeve face 21) is unchanged.

## 2 Cable routes (Loftsman FIX 2)

Basis (ASSUMED until the user's cell data replaces it):
- Cable D 5 (4-core shielded PVC load-cell lead).
- Minimum static bend radius 15 (3 D, fixed installation).
- Strain relief 5 straight from the cell end face.
- Exit at the end-face centre: s 304, \|t\| 47, z_A 928.5 (cell_z mid).
- Clearances below are cable edge to part (centreline less 2.5). The polylines carry square corners: each corner is a vertex, and the cable bends inside it at R 15 or more.

**Route form, each cell:**
1. Exit along +s.
2. Turn down at s 324 (304 + 5 + 15).
3. Return in an S to the column outer face at (s 306.5, \|t\| 25) by z_A 828.5.
4. Run down that face on adhesive tie mounts at 250 pitch (ASSUMED) to the foot plate.
5. Go to the box on the base-plate top (b) or in the upper outer T-slot of the y -304 base-frame rail (a, c).

The slot is VERIFIED from the STEP (params.yaml profile.*):
- opening 8.0;
- cavity 16.5 x 6.9;
- floor 9.165 below the face.

Two D5 cables lie side by side in it: a at z_A -12, c at z_A -18, cable centres y -299.24. A standard slot-8 cover strip closes it. Both cables enter the box through its east face (x 210), whose gland is the user's.

Plan points (x, y, z_A), DERIVED:

| Cell | Points |
|---|---|
| b | (286.77, 111.30, 928.5) > (304.09, 121.30, 928.5) > (304.09, 121.30, 868.5) > (277.94, 131.60, 828.5) > (277.94, 131.60, 24.5) on foot plate b > (285.30, 131.60, 24.5) > (287.80, 131.60, 14.5) on the plate > (295, 131.60, 14.5) > (295, -277, 14.5) > (212.5, -277, 14.5) box east face |
| a | (-286.77, 111.30, 928.5) > (-304.09, 121.30, 928.5) > (-304.09, 121.30, 868.5) > (-277.94, 131.60, 828.5) > (-277.94, 131.60, 24.5) on foot plate a > (-285.30, 131.60, 24.5) > (-287.80, 131.60, 14.5) > (-295, 131.60, 14.5) > (-295, -301.5, 14.5) > over the plate edge (-295, -306.5, 9.5) > (-295, -306.5, -12) > in the slot (-295, -299.24, -12) > (231, -299.24, -12) > out (231, -306.5, -12) > (231, -306.5, 9.5) > (231, -301.5, 14.5) > (231, -285, 14.5) > (212.5, -285, 14.5) box east face |
| c | (-47, -304, 928.5) > (-47, -324, 928.5) > (-47, -324, 868.5) > (-25, -306.5, 828.5) > down the column c outer face, the foot plate c edge and the rail outer face (-25, -306.5, -18) > in the slot (-25, -299.24, -18) > (225, -299.24, -18) > out (225, -306.5, -18) > (225, -306.5, 9.5) > (225, -301.5, 14.5) > (225, -293, 14.5) > (212.5, -293, 14.5) box east face |

The routes do not cross:
- In the slot, a passes behind c's exit at x 225 and leaves at x 231.
- On the plate, b runs at y -277, a at -285, c at -293.
- a's rise at x 231 ends at y -285. b at y -277 passes 3.0 clear, edge to edge.

Least clearances (DERIVED, route.py, every S2 row at load, start, capture_end and park; touches with the faces the cable is tied to or lies on are intended):

| Pair | b | a | c |
|---|---|---|---|
| Seat shelf (exit leg) | 17.50 | 17.50 | 17.50 |
| Seat leg | 32.36 | 32.36 | 32.36 |
| Clamp bolts (far heads / low) | 55.07 / 35.00 | 55.07 / 35.00 | 55.07 / 35.00 |
| Lift motor (own) | 77.04 | 77.04 | 68.93 |
| Foot bolts (own foot) | 51.45 | 51.45 | 28.05 (foot_bolt_c) |
| Plate fastener slots (base_slots) | 6.00 to slot (255, -289), 4.50 to a D10 head at its centre | 14.49 (rise x 231) | 19.70 (rise x 225) |
| Foot plate c | 100.00 | 100.00 (box entry) | on its edge face (y -304), tied |
| Column c (frame_upper_c) | 435.87 | 424.48 | on its outer face, tied; no crossing (was 60.0 overlap) |
| Stabilizer ring, hangers, drill head (swept poses) | 110.44 | 110.44 | 136.50 |
| Tray rectangle, off the foot plates | 2.80 at the drop off foot plate b (x 285.3); 12.50 along x 295; 14.50 along y -277 | same, mirrored | 30.50 |
| Base-plate edge x +-322 (a, b) | 15.41 (exit leg edge x 306.59) | 15.41 | n/a |

Every moving part clears at every pose. Parts above the route (descent arm, carriage, ring) start at z_A 965.64 or higher; the route tops out at 931.0 (DERIVED).

**c drop against the plate edge.** These figures supersede the "s 306" drop.
- The exit leg runs at y -324 (cable edge -326.5), 22.5 outside the base-plate edge y -304, over z_A 868.5 to 928.5.
- The S segment returns it to the column c outer face (cable edge y -309, 5.0 outside) at z_A 828.5.
- From there it runs down the column face, the foot plate c edge (z_A 12 to 22) and the rail outer face to the slot at z_A -18. It bridges the 12 mm notch gap (x -35 to 35, z_A 0 to 12) under foot plate c.
- It enters the slot at x -25, inside the footprint.

**Leaving the 608 footprint.** Allowed on the back long edge (y -304, theta 270 side, away from the operator sector) only. By how much (DERIVED, cable edge):
- c exit and S: up to 22.5, over z_A 828.5 to 928.5.
- c drop: 5.0 (the cable diameter), z_A -18 to 828.5.
- a and c plate-edge wraps into and out of the slot: 5.0 over 27 mm height at x -295, 225 and 231.

b stays inside throughout, and a stays inside apart from its two wraps. The x extents stay inside +-322: a to -306.59, b to 306.59. The tip lever (icd.footprint_y / 2 304) is a base-plate edge and does not move.

**Lengths** (polyline, corners square, DERIVED): b 1.45 m, a 2.02 m, c 1.30 m; with a 10 % service loop 1.6 / 2.2 / 1.45 m. L0's 1.4 / 1.8 / 1.1 are superseded. An extension, if the cell lead is short, is the user's.

**Operator task (swap).** Lift the slot cover strip, then free the cable from the slot and the tie mounts. Unplug at the box. The cell comes out with its cable.

**S2 not_drawn text (proposed):**

> route by plan points (loadcell.cable_route; Designer 2.L L2d): cable D 5, bend R 15 (ASSUMED); from each cell's fixed end along +s, down at s 324, back to the column outer face (s 306.5, |t| 25) by z_A 828.5, down the face. b runs on the plate top along x 295 and y -277 to the box east face. a runs along x -295 on the plate top, then in the upper outer T-slot of the y -304 base-frame rail to x 231. c runs down the column c outer face into the same slot to x 225. a and c rise over the plate edge to the box east face. c leaves the 608 footprint by up to 22.5 at its exit (z_A 828.5 to 928.5) and by the cable diameter on its drop.

**S2-9 (Software Engineer FIX 2).** Inputs for the route branch:
- Drop branch: the first vertical leg at s >= loadcell.cable_s 324 lies on the base plate or foot plate, or inside the off-plate allowance loadcell.cable_off_footprint 22.5, on the y -304 edge only.
- Route branch: the cable_route polylines buffered by cable_d / 2, against every row whose z band meets them, with the touch list:
  - the column outer face;
  - foot plates a, b, c;
  - base plate;
  - base frame;
  - box.
- The motor, coupling and anchor test now meets the route at the exit leg: lift motor 68.93 (c) and 77.04 (a, b). It stays meaningful.

## 3 Flexure premise (Topologist FIX 3)

Statement: single-point parallel-beam cell. The **inner end (s_in 174) is the free end**: bolted from above, through the free-end spacer (on top of the cell), to the **carrier foot**, so the anchor load goes in here. The **outer end (s_out 304) is the fixed end and the cable end**: bolted from below, through the fixed-end spacer (under the cell), to the **seat shelf**, so the load goes to the frame here. Between the spacers the beam is unsupported, and nothing may touch it above or below.

Premise clauses (each DERIVED from keys; live values in brackets):

| # | Clause | Expression | Live |
|---|---|---|---|
| F1 | free spacer fills foot to cell | loadcell.foot_z[0] - loadcell.cell_z[1] - loadcell.spacer[2] = 0 | 945.5 - 939.5 - 6 = 0 |
| F2 | fixed spacer fills cell to shelf | loadcell.cell_z[0] - loadcell.seat_shelf_z[1] - loadcell.spacer[2] = 0 | 917.5 - 911.5 - 6 = 0 |
| F3 | both flex gaps at least g_min | loadcell.spacer[2] >= loadcell.flex_gap_min | 6 >= 2.0 |
| F4 | free end inner and under the foot | foot_s[0] <= s_in and s_in + spacer[1] <= foot_s[1] | 174 <= 174; 206 <= 226 |
| F5 | foot stops short of the fixed spacer | (s_out - spacer[1]) - foot_s[1] > 0 | 272 - 226 = 46 |
| F6 | fixed end outer and on the shelf | seat_shelf_s[0] <= s_out - spacer[1] and s_out <= seat_shelf_s[1] | 272 <= 272; 304 <= 304 |
| F7 | seat leg starts beyond the free spacer | seat_leg_s[0] - (s_in + spacer[1]) > 0 | 248 - 206 = 42 |
| F8 | end holes inside their spacers, both readings | free: s_in + max(hole_from_end) <= s_in + spacer[1]; fixed: s_out - max(hole_from_end) >= s_out - spacer[1]; across: t_in <= 47 -+ hole_across / 2 -+ 3.3 and 47 + hole_across / 2 + 3.3 <= t_out | 199 <= 206; 279 >= 272; 32 <= 36.2; 57.8 <= 62 |
| F9 | cable leaves the fixed end | loadcell.cable_s >= loadcell.s_out and the first cable_route point at s = s_out | 324 >= 304; route head at s 304 |
| F10 | flex zone empty | no drawn row other than loadcell_k meets the box s (s_in + spacer[1]) to (s_out - spacer[1]), \|t\| t_in to t_out, z (cell_z[0] - flex_gap_min) to (cell_z[1] + flex_gap_min) | box s 206 to 272, \|t\| 32 to 62, z 915.5 to 941.5. Nearest: foot 4.0 above (945.5); seat leg 4.0 below (911.5); web bottom 945.5; lift motor \|t\| 21 (11.0) |

Basis for flex_gap_min 2.0 (ASSUMED): cell deflection 0.3 at the 490.3 N rating (L0, ASSUMED) is linear to 0.51 at the S3 two-screw bound of 837.63 N with tare. A 2.0 minimum is about 4 x that and leaves room for shim and flatness. The 6.0 spacer gives 3 x the minimum.

Controls (the Topologist's B1 to B3 stand; one added):
- B1 foot_z[0] 939.5 fires F1, F3, F10.
- B2 foot_s [174, 280] fires F5, F10.
- B3 seat_shelf_s [174, 206] fires F6, F7.
- B4 cable_s 170 (cable at the free end) fires F9.
- Red-first: the check is absent.

Where: a check beside S2-8 to S2-10 in checks_s2.py; F10 is the geometric clause. At the next S1/S2 redraw the spacers become rows (Topologist NOTE). K7 then reads foot to cell and seat to cell at 6.0 with G g_min = flex_gap_min.

## 4 L1 items to the Designer

1. **end_bolt_head [10, 6]: keep.** Both ends use ISO 4762 M6 8.8 socket head (D10, k 6). The free end changes from "8.8 hex" to socket head: a hex head leaves 0.97 to the thinned web, and its socket does not fit (section 1). Tool from above: 5 mm hex key or bit, inside the D10 column. Fixed end: 5 mm key from below (unchanged).
2. **Transmitter box mass: 0.25 kg (ASSUMED)**, placeholder enclosure with amplifier. Fixed, outside W. CoM at the box centre: x 170, y -285, z_A 37 (z_S 97). It enters the mass report as a fixed row. Fixed total: 3 x (0.316 + 0.090 + 0.232 + 0.510 + 0.152) = 3.900 kg, plus the box, gives **4.15 kg** (DERIVED; was 4.0).
3. **web_s [184, 226]: confirmed.** It equals the block flank, jackscrew.pitch_radius 205 +- 21 (half the 42 block). Written as expr "jackscrew.pitch_radius - 21" / "+ 21" it becomes DERIVED.
4. **Cable coordinates:** section 2 (loadcell.cable_route).

## 5 Key changes (proposed_params.yaml, loadcell.*)

| Key | Old | New |
|---|---|---|
| web_t | [23, 35] | [23, 33] ASSUMED, source "10 thick; Designer 2.L L2d 1 (free-end M6 head clear 1.50 at hole_across / 2)" |
| web_s | [184, 226] ASSUMED, read from the L0 table | [184, 226] DERIVED, expr ["jackscrew.pitch_radius - 21", "jackscrew.pitch_radius + 21"], source "block flank, Designer 2.L L2d 4.3" |
| carrier_bolts | "4 x M6 8.8, s pitch_radius +- 14, z 980.5, 993.5" | "4 x M6 x 20 DIN 7984 8.8 low-head socket in counterbores D11 x 4.5 in the web (head 0.5 below the web face; upper counterbores open 0.5 at the web top), s pitch_radius +- 14, z 980.5, 993.5, tapped into the block, 12.5 engaged" |
| end_bolts | "fixed 2 x M6 x 40 ISO 4762 from below through shelf and spacer; free 2 x M6 x 30 8.8 from above through foot and spacer" | "fixed 2 x M6 x 40 ISO 4762 8.8 from below through shelf and spacer; free 2 x M6 x 30 ISO 4762 8.8 from above through foot and spacer; 5 mm hex key both ends" |
| end_bolt_head | [10, 6], source "the free-end 8.8 hex head is lower" | [10, 6], source "ISO 4762 M6 D10, k 6, both ends (Designer 2.L L2d 4.1)" |
| carrier_mass | 0.344 | 0.316 DERIVED |
| fixed_mass_total | 4.0 | 4.15 DERIVED (3.900 + box 0.25) |
| box_mass (new) | none | 0.25 kg ASSUMED, CoM (170, -285, z_A 37) |
| cable | "outer end, down the column flank, plate-top edge route" | "fixed (outer) end along +s, down at s 324, back to the column outer face (s 306.5, \|t\| 25) by z_A 828.5; b on the plate top (x 295, y -277); a on the plate top (x -295) then in the upper outer T-slot of the y -304 base-frame rail; c down the column c outer face into the same slot; a, c rise over the plate edge at x 231 / 225; all enter the box east face; points in loadcell.cable_route (Designer 2.L L2d 2)" |
| cable_s | 306 | 324 DERIVED, expr "loadcell.s_out + loadcell.cable_relief + loadcell.cable_bend_r" |
| cable_d (new) | none | 5 mm ASSUMED, clearance basis |
| cable_bend_r (new) | none | 15 mm ASSUMED (3 x cable_d, static) |
| cable_relief (new) | none | 5 mm ASSUMED |
| cable_face (new) | none | [306.5, 25] (s, \|t\|) DERIVED (s_out + cable_d / 2; \|t\| 25 ASSUMED) |
| cable_route (new) | none | {b: [...], a: [...], c: [...]}, the section 2 point lists as [x, y, z_A], DERIVED |
| cable_off_footprint (new) | none | 22.5 mm DERIVED, c only, y -304 edge (cable edge) |
| flex_gap_min (new) | none | 2.0 mm ASSUMED (section 3) |
| mount_stiffness_est (new, reported) | none (3.53e7 / 3.54e7 in text) | 24800000 N mm/rad DERIVED, written as an integer (the L1 PyYAML note), source "web 3.50e7 + cell torsion 9.6e7 (ASSUMED section) + clamp 7.74e8 in series; Designer 2.L L2d 1" |

Text edits the Engineer carries:
- s3_spec.yaml l.277 and checks_s3.py l.612 (Loftsman FIX 3 sites): "in series 2.48e7 N mm/rad, 4.5 x the requirement".
- S3 figure note: "an estimate of 2.5e7 N mm/rad" (was 3.5e7).
- S3 record NOTE: "carrier web 3.50e7 (10 thick, E I / L over the 20 free length), cell torsion about 9.6e7 (ASSUMED section), seat clamp 7.74e8; in series 2.48e7 N mm/rad, 4.5 x the requirement".
- S2 not_drawn cable text: section 2.
- loadcell_box shape: "cables enter the east face".

## 6 Gameplan lines to change

1. Design Notes, 48 addendum (line 1082): the K 0.7 credit value. Supersedes step2_loftsman_lcross.md item 1 and step2_engineer_loadcell.md item 1.

Old:
```
the K 0.7 credit with cells (3.7e7 N mm/rad on an ASSUMED cell section) is an S3 NOTE
```
New:
```
the K 0.7 credit with cells (2.48e7 N mm/rad in series: carrier web 3.50e7 at 10 thick, cell torsion 9.6e7 on an ASSUMED section, seat clamp 7.74e8; 4.5 x the requirement; Designer 2.L L2d 1) is an S3 NOTE
```

2. Design Notes, 48 addendum (line 1082): fixed mass with the thinner web and the box.

Old:
```
fixed mass about 4.0 kg.
```
New:
```
fixed mass about 4.15 kg (carriers 0.316 each at the 10 web, transmitter box 0.25 ASSUMED; Designer 2.L L2d 4).
```
