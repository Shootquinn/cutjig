# Corrections to the brief

1. **Brief, task 1, lists "move the bearing seat" as a separate option. It is the same as growing the block on one side.** The D26 seat is coaxial with the screw at s = jackscrew.pitch_radius 205 (DECLARED by Quinn, ASSUMED in the overlay), and the screw does not move. Moving the seat inside the block therefore means moving block material off-centre. This is weighed in 1.3 as the one-sided growth options (B and D).
2. **The L5d dry run read the a and b columns as axis-aligned bounding boxes.** l5d_des/clamp.py `pieces()` takes `place.x/y` as a box. For frame_upper_a/_b (radial footprint at 150 and 30 deg) that box is 112 x 112 in the block frame, where the true column is 60 x 60. So the L5d values "0.0 to frame_upper" for the clamp ears and shanks at a and b are artefacts. The straddle-clamp refusal still stands, because the park-pin lug (a plan_pieces row) is read correctly: 7.0 from the plate and 1.0 from the bolt heads (MEASURED in L5d). The L6d script clr.py builds radial and round footprints from `r_in`, `r_out`, `theta`, `half_width` and `rot` through check_stack.radial_corners. Every number in section 2 comes from it.
3. **The anchor block is aluminium, so tapped engagement is 2d.** The block is hatched aluminium in s3_spec anchor_c (DECLARED in the spec). L5d section 1 proposed a steel integral part. The pick here keeps the block aluminium.

Frame: s radial along jackscrew.angle [30, 150, 270] (b, a, c); t on the cell side, positive (loadcell.side [-1, 1, -1]); z in z_A. Dry runs are in D:\Unleashed Robotics\_scratch\cutjig\open2\l6d_des\, all read-only, run through check_stack.evaluate_spec against the live docs/sketches at every pose:
- nb.py: neighbour extents;
- clr.py, output clr_out2.txt: the base 42 block, the pick 56 + M4, and the alternative 58 + M5, against every S1, S2 and S6 row.

There was no check_sketch run. TMP D:\Unleashed Robotics\_scratch\cutjig\tmp held 2 entries before and 2 after (MEASURED).

## 1 Block change and bolt pattern

### 1.1 Pick

**The anchor block is lengthened radially from 42 to 56: s 177 to 233, t +-21, z_A 975.5 to 1005.5. The cover is lengthened with it (56 x 42 x 7).** The carrier web and pad grow to the same s 177 to 233. The carrier is fastened by 4 x M4 tapped into the cell-side flank, outboard of the M3 standoff holes in s. These items do not change:
- the D26, D20 and D16 bores and their z;
- the NEMA 17 31-square M3 pattern (plan_rot 0);
- the screw axis;
- block t width 42 and block height 30;
- web t 23 to 33, pad t 21 to 23, foot, cell, seat and clamp.

| Item | Value | Tag |
|---|---|---|
| Block, plan | 56 (s) x 42 (t), centred on the screw: s 177 to 233 at pitch_radius 205 | ASSUMED |
| Block, height | 30: body 975.5 to 998.5, bolted cover 998.5 to 1005.5, both 56 long | ASSUMED (height and z unchanged) |
| Carrier bolts | 4 x M4 x 20 DIN 7984 8.8 low-head socket. Heads stand on the web face (t 33 to 35.8), with no counterbores | ASSUMED |
| Bolt positions | s = 205 +- 23.5 (181.5, 228.5); z_A 980.5 and 993.5 (the L2d rows) | ASSUMED |
| Carrier holes | 4.5 clearance through web and pad (12 grip), ISO 273 medium | ASSUMED |
| Tapped hole | M4, tap drill 3.3 x 13 deep from the flank (to t 8), thread 10 deep (to t 11), 8 engaged (2d in 6061-T6), 2 thread runout past the screw end | ASSUMED |
| Wall, carrier hole to M3 standoff hole | **4.50** at both major diameters (23.5 - 2.0 - 15.5 - 1.5); 5.10 at the tap drills (3.3 / 2.5) | DERIVED |
| Wall, carrier hole to D26 seat | **10.17** at the drill point (t 8): hypot(23.5, 8) - 13 - 1.65. 10.95 at the thread end (t 11, major) | DERIVED |
| Seat wall basis | The least wall from the seat to any carrier hole has to be at least the accepted flank wall of 8.0 (21 - 13, the L5d block value): 10.17 against 8.0 | DERIVED |
| Wall, carrier hole to block end | 2.50 at the major (28 - 23.5 - 2.0); centre to edge 4.5 = 1.1 d | DERIVED |
| Wall, M3 hole to D26 seat | 7.42, unchanged | DERIVED |
| Wall, M3 hole to the 21 flanks | 4.00, unchanged; the block t width does not move | DERIVED |

Joint loads, from loadcell.user_load_basis (DERIVED):
- Shear: up to 817.63 N at the S3 two-screw bound, 204.4 N per bolt.
- Moment about s at the flank plane: 817.63 x 26 (t 21 to the free-end bolt line, t 47) = 21.26 N m. Checked also at the 39.4 N m torsion bound.
- Bolt tension with prying about the pad edge (z 975.5 or 998.5, levers 5 and 18): 548 N at 21.26 N m and 1016 N at 39.4 N m per outer-row bolt (DERIVED).

Bolt and thread capacity:
- M4 8.8 proof 5092 N (As 8.78 x 580, DECLARED standard): SF 5.0 at 39.4 N m.
- Preload 3565 N at 0.7 proof (ASSUMED): slip SF 3.49 at mu 0.20 on 817.63 N.
- Thread strip in 6061-T6 over 8 engaged: 60.3 mm2 x 165 MPa = 9.95 kN (DERIVED, tau ASSUMED), 9.8 x the 39.4 N m tension.

Carrier stiffness and mass:
- Web stiffness about s scales with web length 56 / 42: 3.50e7 to 4.67e7 N mm/rad.
- In series with the cell (9.6e7) and the seat clamp (7.74e8): 3.02e7 N mm/rad, 5.50 x loadcell.mount_stiffness_min 5.49e6 (DERIVED; was 2.48e7, 4.52 x).
- Removing the counterbores closes Topologist NOTE 2 (counterbore in the web free length) and Loftsman LF2L-R2. The lower bolt edge sits at z 978.5, 3.0 above the free length top at 975.5.

### 1.2 Neighbour logic that sets 56

- Bolts in s: the M3 hole axis is at |s - 205| 15.5. With a 4.5 wall at the major diameters, an M4 needs |s - 205| >= 15.5 + 1.5 + 4.5 + 2.0 = 23.5. An M5 needs 24.0 and an M6 24.5 (DERIVED).
- Block end in s: 23.5 + 2.0 + 2.5 edge = 28, giving 56 (DERIVED).
- The outer end is set by the column at s 244, both columns c and a/b: 244 - 233 = 11.0 against K7 g_min 10 (MEASURED).
- An M5 needs 58 (s 176 to 234), which puts the block and web 10.00 from column c, equal to the gate (MEASURED, alt58_M5). Refused for zero margin.

### 1.3 Options weighed: build effort

One line per option: part count per anchor, machining, shop difficulty.

| Option | Parts per anchor | Machining | Shop difficulty | Gate result |
|---|---|---|---|---|
| **A (pick): block 56 x 42, 4 x M4 in the flank outboard of the M3 holes** | 3 + 4 screws (block, cover, carrier; same as L2d) | Block: 1 extra setup on the flank, 4 blind M4 taps; bores and M3 pattern as accepted. Carrier: 4 plain 4.5 holes, no counterbores (2 fewer operations than L2d). Tolerance-critical: D26 H7 seat and D20 shoulder only, unchanged | Low: aluminium block, one more face op | All clear (section 2); tightest new value 11.0 to the column |
| B: grow the block in +t on the cell side | 3 + 4 | Same as A | Low | Fails: the web has to move out by the growth. At web t 33 it is already 1.50 from the free-end M6 heads (loadcell.web_t). Thinning the web instead (5 thick at 5 growth) drops it to 4.4e6, below mount_stiffness_min 5.49e6 |
| C: rotate or move the NEMA 17 M3 pattern | 3 + 4 | Same as L2d | Low | Fails: a 31-square pattern (r 21.92) inside a 42 square with a 2 wall keeps every hole in the corner band |s|, |t| 13.2 to 17.5. A flank bolt can only sit at s 15 to 19 (L5d Correction 1). No angle clears both |
| D: grow one s end only (move the seat off-centre in the block) | 3 + 2 screws | As A, 2 taps | Low | Two bolts on one end carry the moment off-centre (torsion about t). The other end still has nowhere to put a bolt. Refused |
| E: carrier integral with the block (L5d) | 2 (no carrier screws) | Steel L-part from about 60 x 62 x 60 stock: H7 bore in steel, web and foot pocketing, 3 or more setups | Medium to high | Ruled out by Sean: "Bolted, move the block" (Design Note 50 addendum) |
| F: block 58, 4 x M5 | 3 + 4 | As A, M5 taps | Low | 10.00 to column c, equal to K7 g_min 10. Refused for margin |

A adds one flank setup and four blind tapped holes to the accepted 42 block. That is the same operation count L2d already carried, and it removes the four counterbores. There is no new tolerance-critical feature.

## 2 Clearances

Pick A was read against every S1, S2 and S6 row, at every pose, in true plan polygons (clr_out2.txt). The base column is the 42 block and the L2d web as accepted (MEASURED in the same run). Gate: K7 g_min 10 unless stated.

| Pair | Base | Pick A | Gate | Tag |
|---|---|---|---|---|
| Block top to nut housing / nut, capture_end (z) | 10.84 | **10.84** | 10 | MEASURED (plan already overlapped; unchanged) |
| Web top to nut housing, capture_end | 17.84 | 17.84 | 10 | MEASURED |
| Block outer end to column (a, b, c face s 244) | 18.00 | **11.00** | 10 | MEASURED |
| Web outer end to column a, b, c | 18.0 (S6 a, b) | 11.00 | 10 | MEASURED |
| Bolt head (s 228.5) to column | none | 12.37 | 10 | MEASURED |
| Block c to camera, load pose | 19.21 | 12.33 | 10 | MEASURED |
| Block inner end to hexapod hanger strut (all three) | 20.00 | 13.00 | 10 | MEASURED |
| Web inner end to hanger strut | 21.89 (c) | 14.93 | 10 | MEASURED |
| Bolt head (s 181.5) to hanger strut | none | 17.25 | 10 | MEASURED |
| Block a (t -21 face) to park-pin lug, capture_end | 19.00 | 19.00 | 10 | MEASURED (lug s 195 to 274 already spans the block; the s growth does not move the t gap; at park the lug is higher) |
| Coupling sleeve (42 square, s 184 to 226) to web | pad on the sleeve flank line, 2.0 to the web | unchanged | g_min 1 (S3 coupling) | DERIVED (sleeve and standoffs unchanged; the web extensions at s 177 to 184 and 226 to 233 have nothing beside them) |
| Web bottom to lift motor (z 939.5) | 6.00 | 6.00 | as accepted | MEASURED |
| Web extension (s 226 to 233) bottom to cell top over t 32 to 33 | 6.0 at s 206 to 226 | 6.0 over s 206 to 233 | loadcell.flex_gap_min 2.0 | DERIVED |
| Bolt heads to descent arm a / b | none | 22.00 | 10 | MEASURED |
| Bolt heads to carriage a / b | none | 25.26 | 10 | MEASURED |
| Block or web to ring / ring ear / stabilizer ring | 23.69 (stabilizer, start) | 18.06 | 10 | MEASURED |
| Descent pads and posts | 33.2 or more | 34.08 (head to post) | 10 | MEASURED |
| Cell envelope and seat (z_A 821.5 to 945.5) | foot on the spacer | unchanged: web and foot over s 174 to 233 above z 945.5; seat leg s 248 to 272 below 911.5 | as accepted | DERIVED |

Tightest value the change creates: block and web ends to the columns, 11.00 against g_min 10. The tightest overall stays the accepted block-top-to-nut-housing gap of 10.84.

## 3 What moves

### 3.1 Keys (docs/sketches/proposed_params.yaml)

| Key | Old | New |
|---|---|---|
| jackscrew.anchor_block_length (new) | none | 56 mm ASSUMED, "anchor block radial length (s 177 to 233 at pitch_radius 205), cover the same; 4 x M4 carrier bolts at s +-23.5 clear the M3 standoff holes by 4.5 and the D26 seat by 10.17 (Designer 2.L L6d 1)" |
| jackscrew.anchor_block_width | 42, source "anchor block 42 square, faces radial and tangential ..." | 42 ASSUMED; source text: "tangential width (t +-21); radial length in jackscrew.anchor_block_length (Designer 2.L L6d 1); ..." |
| loadcell.web_s | [184, 226] "= pitch_radius -+ 21 (half the 42 block)" | [177, 233] DERIVED, "= pitch_radius -+ jackscrew.anchor_block_length / 2 (Designer 2.L L6d 1)" |
| loadcell.carrier_bolts | "4 x M6 x 20 DIN 7984 ... counterbores D11 x 4.5 ..., s pitch_radius +- 14, z 980.5, 993.5, tapped into the block, 12.5 engaged" | "4 x M4 x 20 DIN 7984 8.8 low-head socket, heads on the web face (no counterbores), through 4.5 holes in web and pad, tapped M4 into the block flank (3.3 drill x 13, thread 10), 8 engaged, s pitch_radius +- loadcell.carrier_bolt_s, z loadcell.carrier_bolt_z (Designer 2.L L6d 1)" ASSUMED |
| loadcell.carrier_bolt_s (new) | none | 23.5 mm ASSUMED, "\|s - pitch_radius\| of the carrier bolts; M3 hole wall 4.50, seat wall 10.17, block end wall 2.50 (Designer 2.L L6d 1)" |
| loadcell.carrier_bolt_z (new) | none | [980.5, 993.5] mm ASSUMED |
| loadcell.carrier_bolt_engage (new) | none | 8 mm ASSUMED, "2d in the 6061 block" |
| loadcell.carrier_bolt_runout (new) | none | 2 mm ASSUMED, "thread 10 deep past 8 engaged; tap drill 13 deep to t 8" |
| loadcell.carrier_mass | 0.316 | 0.379 DERIVED, "web 56 x 10 x 53 (29680) + pad 56 x 2 x 23 (2576) + foot 16080 = 48336 mm3 x 7.85e-6; holes not deducted (Designer 2.L L6d 1)" |
| loadcell.mount_stiffness_est | 24800000 | 30200000 DERIVED, "web 4.67e7 (56 long, 10 thick, 20 free length) + cell 9.6e7 + clamp 7.74e8 in series; 5.50 x mount_stiffness_min (Designer 2.L L6d 1)" |

Unchanged: jackscrew.anchor_z, anchor_allowance, anchor_bearing_*, anchor_shoulder_bore, anchor_cover_bore, liftmotor.*, loadcell.web_t, web_pad, web_z_top, foot_*, cell_z, seat_*, spacer.

### 3.2 Rows per sketch (Engineer)

Each anchor row moves its radial extents from `anchor_block_width / 2` to `anchor_block_length / 2`. Tangential extents stay on anchor_block_width.

- **S1:** anchor_a, anchor_b (place r_in / r_out; shape "56 x 42"); bracket_anchor_a, _b (shape text: M4 pattern, no counterbores; plan_poly follows web_s); neighbour sources bracket_anchor|anchor ("4 x M4 ... s +-23.5").
- **S2:** anchor_a, _b, _c; bracket_anchor_a, _b, _c (same edits). The nut_housing|anchor and nut_housing|bracket_anchor sources stand (10.84, 17.84).
- **S3:**
  - anchor_c place and section_u: the radial (u) terms at u = 205 sind(270) -+ 21 become -+ 28, so the outer pieces run from the bore walls out to the 28 ends;
  - anchor_c shape text "56 x 42 x 30, cover 56 x 42 x 7";
  - anchor_a, _b inset rows;
  - bracket_anchor_c, _a, _b shape texts;
  - the not_drawn web text "s 184 to 226" becomes "s 177 to 233". The web still lies wholly behind the cut block c;
  - anchor_c label_at x -178 now sits 1 inboard of the block inner end (u -177) and above it (z 1025 against the block top 1005.5). The Engineer checks TXCL.
- **S6:** anchor_a, _b, _c and bracket_anchor_a, _b, _c (same edits as S2). The S6-5 contact read is unchanged.
- **Harness:** no checks_*.py reads jackscrew.anchor_block_width (grep, MEASURED). The K2 lint covers the new scalar keys.

### 3.3 Reported values

- W: 82.51 kg (809.41 N), unchanged. The anchor block and carrier are frame-side, outside W (DERIVED).
- CoM of W: unchanged.
- Fixed mass per anchor: block +0.048 kg (14 x 42 x 30 mm3 x 2.70e-6, 6061) and carrier +0.063 kg, so +0.111 kg per anchor and +0.33 kg for three (DERIVED).
- Load-cell fixed mass: about 4.0 kg rises to about 4.3 kg (Design Note 48 addendum value, DERIVED).
- The tip-over margins in icd.tipover_statement move by less than their stated rounding: 0.33 kg at r about 205 on three azimuths (DERIVED).

## 4 Gameplan lines to change

none
