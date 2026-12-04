# Corrections to the brief

1. Design Note 48 says "one end bolted to the base". No anchor block sits on the base. Each block hangs 963.50 (DERIVED, 975.5 - 12) above the base-plate top, on a stub arm off the inner face of its steel-tube column, and its NEMA 17 hangs directly under it. The cell's fixed end goes on a seat block on the column flank (section 1).
2. Hole pattern. The brief says two holes per end, at 12 and 25 from each end, "about 15 apart across the width". Two holes at 12 and 25 from one end are 13 apart along the length. If they are also 15 apart across the width, the pair is diagonal. The provision does not depend on which reading is right. The spacers are 30 x 32 and cover both readings. The seat and foot holes are drilled from the cell, or from the filler bar made to the drawing. Keys loadcell.hole_from_end [12, 25] and loadcell.hole_across 15 are DECLARED as read. The working layout (holes on the centre line) is ASSUMED until the drawing is re-read.
3. Brief item 2 reads "cell 22 + spacer". There are two spacers, one under the fixed end and one on top of the free end. The stack between seat and foot is 22 + 2 x 6 = 34 (DERIVED; spacer 6 ASSUMED).
4. The brief names S6 conditionally. S6 opens: its S6-5 loop chains and contact pairs read bracket_anchor_a/_b/_c (41 occurrences in s6_spec.yaml, MEASURED by grep).
5. Problem found: the S3-2 margin at K 0.7 depends on the anchor mount staying rotationally fixed. At K 1.0 the least case, static_lateral, reads 2.85 against SF 3 (MEASURED, s3_summary_r13.md pcr_margin row; 5.83 at K 0.7). A cell in the anchor path must not act as a pin. Section 3.3 gives the stiffness requirement and the estimate.

# 1 Present seat (MEASURED from the specs and overlay; z_A)

| Item | Value |
|---|---|
| Anchor block | 42 square x 30, z_A 975.5 to 1005.5 (MEASURED, jackscrew.anchor_z 975.5, anchor_allowance 30). The body runs 975.5 to 998.5 and the bolted cover 998.5 to 1005.5. Bearing line at 990.5 (MEASURED, anchor_bearing_z). Centred on the screw at r 205 (MEASURED), faces radial and tangential. Aluminium. |
| What it bolts to | bracket_anchor_k: a 30-6060 stub, r 226 to 244 (18 long), 60 wide, z 975.5 to 1005.5 (MEASURED, s1/s2/s3 rows). The block's outer face (r 226) is fastened to the arm end, and the arm is fastened to the column inner face at r 244. The joint is side-on and carries the vertical load in shear. |
| Column | Steel tube 60 x 60 x 4, centre r 274, faces at s 244 to 304 and t +-30 (MEASURED, frame_upper.radius, profile.width). Profile rail on the flank face away from the operator sector (guide.rail_side [b, a, c] = [-1, 1, 1], MEASURED), rail z 995.64 up (MEASURED). |
| Under it | M3 standoffs 36 long (coupling_length, MEASURED), beam coupling in a 42-square sleeve, z 939.5 to 975.5. NEMA 17 body 42 square, z 891.5 to 939.5 (DERIVED, 975.5 - 36 - 48). Then open space down the column to the base-plate top at z_A 12. |
| Above it | Nut-housing bottom at capture_end 1016.34, 10.84 above the block top against g_min 10 (MEASURED, S1 r15). The block top cannot rise. |
| Beside it, rail side | Descent-stop cleat on the column flank (s 254 to 294, t 30 to 80.96) and arm at t_c 90.96, z 965.64 to 985.64 (MEASURED, descent_arm rows). Ring ear t 58 to 70, s 215 to 291, above the arm (MEASURED). Carriage on the rail. |
| Beside it, rail-free side | At member a: park-pin lug, s 195 to 274, t -40 to -80, down to 985.34 at capture_end (DERIVED, ring underside 1025.34 - 40). At a and b: operator-sector edges 135 and 45 deg. At c: free. |
| Inboard | Hexapod struts sweep past the lift motors at 14.30 (MEASURED, s6_summary_r6 s6_clearances). The stabilizer ring (r 165) sweeps z 263 to 1058 over the stroke (DERIVED). |

The cell cannot go under the block, because the motor and coupling sit on the screw axis below it. It cannot go above the block either: 10.84 to the ring. The 18 mm stub zone is narrower than the 30 mm cell. The equivalent seat goes on the column flank beside the motor. The anchor block keeps its z. A steel carrier bolted to the block flank puts the cell in series with the vertical load path. Fixed end: seat block on the column flank. Free end: carrier foot. The stub arm is removed, so nothing else connects the anchor cartridge to the frame in parallel.

# 2 Proposal, Design Note 48 items (1) to (5)

Local frame per screw: s is radial along the screw azimuth, t is tangential, +t is counter-clockwise. The cell side is loadcell.side [b, a, c] = [-1, +1, -1] (ASSUMED, D1 A). At a and b the cell is on the rail side, facing away from the sector and away from the park-pin lug. At c it is on the free clockwise side, so S3 draws it. Values below are in |t| on the cell side.

## (1) Cell under each anchor: orientation, ends, spacers

| Part | Plan (s; abs t) | z_A | Notes |
|---|---|---|---|
| Cell (DECLARED body 130 x 30 x 22) | s 174 to 304, t 32 to 62 | 917.5 to 939.5 | Beam axis radial (along the screw radius). Outer end flush with the column outer face s 304 (DERIVED, frame_upper.radius + profile.width / 2). 2 mm side gap to the column flank (loadcell.side_gap 2, ASSUMED). Fixed end is the outer end, which is also the cable end (ASSUMED). Free end is the inner end. |
| Fixed-end spacer | s 272 to 304, t 32 to 62 | 911.5 to 917.5 | Steel, 30 x 32 x 6 (ASSUMED), under the cell. |
| Seat block | s 268 to 304, t 30 to 64 | 891.5 to 911.5 | Steel, 36 x 34 x 20 (ASSUMED), fillet-welded to the column flank face (D2 A). 2 x 6.6 clearance holes, drilled from the cell. |
| Free-end spacer | s 174 to 206, t 32 to 62 | 939.5 to 945.5 | Steel, 30 x 32 x 6 (ASSUMED), on top of the cell. |
| Carrier foot | s 174 to 226, t 23 to 62 | 945.5 to 955.5 | Steel, 10 thick (ASSUMED). Sits 6 above the cell's flex zone between the spacers (66 free length, DERIVED 130 - 2 x 32). |
| Carrier web | s 184 to 226, t 23 to 35 | 945.5 to 998.5 | Steel, 12 thick. A 2 mm pad (t 21 to 23) over z 975.5 to 998.5 bears on the block flank. The web stands 2.0 off the coupling sleeve below the block (DERIVED). Fixed with 4 x M6 8.8 into tapped holes in the block flank at s = 205 +- 14, z 980.5 and 993.5. Thread engagement 12 (ASSUMED), clear of the D26 bearing bore by 4.1 or more (DERIVED). |

Loads on the provision (DERIVED from the accepted state):
- Static compression 269.8 N per anchor, plus the cartridge tare of about 20 N (block, motor 0.35, screw about 1.10, carrier 0.34 kg; ASSUMED masses).
- Stall-down tension 409.44 N per anchor on every capture landing (Design Note 47 addendum (d)).
- The offset from the anchor axis to the cell centre line is 47 across the beam (DERIVED). The torque on the cell about its long axis is 409.44 x 0.047 = 19.2 N m (DERIVED). The cell's platform-size rating governs this (vendor data not on file, ASSUMED within a 300 x 300 class).
- Carrier stresses: web 7.3 MPa, foot 5.7 MPa, block-to-web bolt tension about 533 N each (DERIVED).

## (2) Stack height and filler

- Stack added to the screw: 0 (DERIVED). The cell stack (seat 20 + spacer 6 + cell 22 + spacer 6 + foot 10 = 64) sits beside the motor, z 891.5 to 955.5.
- No pocket. jackscrew.anchor_z 975.5 and anchor_bearing_z 990.5 are unchanged (section 3).
- Filler (loadcell.filler): a 6061-T6 bar 130 x 30 x 22 with 4 x M6 tapped at the cell's hole positions, 0.23 kg (DERIVED). It uses the same spacers, bolts, seat and foot. Bending at 409.44 N over the 66 free length is 16.9 MPa or less (DERIVED).
- Build state: fillers fitted. Fit three cells or three fillers, never a mix: a mix levels the ring differently under load by the cell's deflection (ASSUMED 0.3 or less at capacity, user's data). Each swap is followed by a re-home, which zeros each screw on its own switch (Design Note 31).

## (3) M6 bolt access

| End | Bolts | Access |
|---|---|---|
| Fixed (outer) | 2 x M6 x 40 8.8, from below through the seat (20) and spacer (6), 14 engaged in the cell (DERIVED) | Hex key from below. The column flank under the seat is open from 891.5 down to the foot plate at z_A 22 (MEASURED, no rows there). |
| Free (inner) | 2 x M6 x 30 8.8, from above through the foot (10) and spacer (6), 14 engaged (DERIVED) | Hex key from above. The heads are 7 clear of the web face t 35 (DERIVED). Clear vertical line to the ring underside: 70 at capture_end (DERIVED, 1025.34 - 955.5), about 800 with the ring at park. Strut plan clearance from the bolt line is 32 or more (DERIVED). |
| Carrier to block | 4 x M6 horizontal, along t | Key from the cell side, above the foot. |

Swap task (operator row): land the ring on the three descent pads at capture_end and power off. The self-locking lead holds, and the cartridge plus screw (about 2 kg, ASSUMED) hangs from the nut. Support the motor by hand. Remove the 2 free-end and 2 fixed-end M6. Slide the cell and its spacers out in +|t|: below the descent arm (bottom 965.64) and the ear, clear in plan. Fit the cell or filler, bolt to the cell maker's torque, re-home, then take the tare at rest.

## (4) Cable path and transmitter spot

- The cable leaves the cell's outer end at s 304 and turns down just outboard of the seat (s 306 or more). It runs down the column flank to the foot plate at z_A 22, held by cable-tie mounts at 250 pitch (ASSUMED).
- Clearance to the lift motor (outer face s 226) and coupling: 78 in s along the whole drop (DERIVED, 304 - 226). The cable never passes under the anchor.
- Transmitter spot (D3 A): a placeholder box 80 x 50 x 30 (DECLARED by the brief), standing 50 tall on the base-plate top along the back long edge. It sits at x 130 to 210, y -300 to -270, z_A 12 to 62, fixed with 2 x M4 tapped into the plate (ASSUMED).
- Clearances for the box (DERIVED from base.*, frame_upper.foot_c_*, tray.* values): foot plate c (x 110 or less) 20; plate slots (90, -289) and (255, -289) 30 and 35; tray edge y -260 10. It sits on the theta 270 side, opposite the operator sector.
- Routes on the plate top run outside the tray footprint (x +-280, y +-260) along y about -300 and x about +-300. They pass between the foot-plate-c bolt heads (y -295.5) and the plate edge (y -304).

| Cell | Path | Length (DERIVED, plus or minus 0.1 m) |
|---|---|---|
| c (cw flank, x -47) | Down the column to foot plate c, along y -300 to x 130 | 1.1 m |
| b (cw flank, lands near (287, 111)) | Down to the plate, along x 300 to y -300, along y -300 to x 210 | 1.4 m |
| a (ccw flank, lands near (-287, 111)) | Down to the plate (5 outside foot plate a), along x -300 to y -300, along y -300 to x 130 | 1.8 m |

Cable extension, if the cell lead is short, is the user's.

## (5) Sideways location of the anchor with a cell fitted

- The cell's free-end bolts and the spacer joint are the only lateral restraint. A parallel guide would shunt vertical load through friction and bias the reading.
- Lateral loads at the anchor are small: the nut floats 0.5 (MEASURED, ring.nut_float), and the 100 N tip load goes through the rails and hexapod. Taken as 20 N or less (ASSUMED).
- The cell's lateral stiffness is of order 1e4 N/mm (DERIVED on an ASSUMED 30 x 22 aluminium section), so the shift is under 0.01 mm. Drive torque about the vertical axis (0.6 N m or less) is 46 N per free-end bolt (DERIVED, 13 pitch).
- Repeatability on a swap is the bolt clearance, +-0.2 with 6.4 holes (ASSUMED). The re-home and the 0.5 nut float absorb it.
- The old stub-arm zone (s 226 to 244, 18 between block and column) stays empty. A user-fitted overload stop can go there; it is not designed here (Design Note 48 scope).

Clearances of the new fixed parts (DERIVED; cellsweep.py in the spawn scratch, plan strip at the 48.3 strut, bottom node r 140):

| Pair | Value |
|---|---|
| Struts swept, to foot / cell | 12.17 / 13.16 (lower bound in plan; same method gives 19.85 for a 42-square motor) |
| Stabilizer ring r 165 to foot / cell | 10.51 / 11.92 (r 175.51 / 176.92) |
| Cell to motor body | 11.0 |
| Foot top to descent-arm bottom (a, b) | 10.14 (plan 8.96, 3D 13.5) |
| Carrier top 998.5 to nut-housing bottom at capture_end | 17.84 |
| Operator sector | cell corners at theta 10.4 to 24.4 (b) and 155.6 to 169.6 (a), outside 45 to 135 |

# 3 What moves

## 3.1 Keys

New: loadcell.* (all ASSUMED unless tagged)
- loadcell.body [130, 30, 22] (DECLARED); loadcell.thread M6-6H (DECLARED); loadcell.hole_from_end [12, 25] (DECLARED); loadcell.hole_across 15 (DECLARED, Correction 2); loadcell.capacity_option 50 kg (DECLARED, reported only)
- loadcell.side [-1, 1, -1]; loadcell.side_gap 2
- loadcell.s_out 304 (DERIVED, frame_upper.radius + profile.width / 2); loadcell.s_in 174 (DERIVED, s_out - body[0])
- loadcell.t_in 32 (DERIVED, profile.width / 2 + side_gap); loadcell.t_out 62 (DERIVED)
- loadcell.spacer [30, 32, 6]
- loadcell.seat [36, 34, 20], z 891.5 to 911.5 (DERIVED)
- loadcell.cell_z [917.5, 939.5] (DERIVED)
- loadcell.foot_z [945.5, 955.5]; loadcell.foot_s [174, 226]; loadcell.foot_t [23, 62]
- loadcell.web_t [23, 35]; loadcell.web_pad 2; loadcell.web_z_top 998.5 (= anchor_z + anchor body 23)
- loadcell.carrier_bolts "4 x M6 8.8, s pitch_radius +- 14, z 980.5, 993.5"; loadcell.end_bolts "fixed 2 x M6 x 40 from below, free 2 x M6 x 30 from above"
- loadcell.filler "6061-T6 bar 130 x 30 x 22, 4 x M6 tapped as the cell"
- loadcell.carrier_mass 0.344 (DERIVED); loadcell.seat_mass 0.192 (DERIVED); loadcell.spacer_mass 0.090 per pair (DERIVED); loadcell.filler_mass 0.232 (DERIVED). All fixed, outside W.
- loadcell.box [80, 50, 30] (DECLARED); loadcell.box_xy [130, 210, -300, -270]
- loadcell.cable "outer end, down the column flank, plate-top edge route"

Changed: none in jackscrew.*, liftmotor.*, frame_upper.*.

Retired: the bracket_anchor_k rows lose their stub-arm form. Recommended: keep the ids for the carrier so the S6 chain edits stay one-for-three per chain.

## 3.2 Drawn members

- bracket_anchor_a/_b/_c: becomes the carrier (web + foot) above.
- New per screw: loadcell_k (cell or filler, one row, form "cell / filler"), loadcell_seat_k, loadcell_spacer_k (two pieces).
- New once: loadcell_box.
- Contact pairs per chain: anchor|bracket_anchor (fastened, 4 x M6); bracket_anchor|loadcell (fastened, free end); loadcell|loadcell_seat (fastened, fixed end); loadcell_seat|frame_upper (welded). The old bracket_anchor|frame_upper pair retires.
- Text edits:
  - descent_arm shape "10.00 clear of bracket_anchor_a": the arm-to-carrier distance is 10.14 vertical (DERIVED).
  - park_pin_lug neighbour bracket_anchor_a: now on the far side. The nearest fixed parts are the column flank at 10.0 (MEASURED) and the block at 19 (DERIVED).
  - anchor_k neighbour bracket_anchor_k: changes from a face at r 226 to a flank fastening at t 21.

## 3.3 Screw, L_min, L_t, S3-2, other sketches, W

| Item | Value |
|---|---|
| jackscrew.anchor_z | 975.5, unchanged (MEASURED) |
| jackscrew.anchor_bearing_z | 990.5, unchanged (MEASURED) |
| Screw bar | 911.00, unchanged (MEASURED) |
| L_min | 885.00, unchanged (MEASURED) |
| L_t | 870, unchanged (MEASURED) |
| S3-2 | P_cr 3175.6 N, least margin 5.83 at K 0.7, unchanged (MEASURED) |
| W | 82.51 kg, unchanged (DECLARED, accepted state). No part rides the ring. |
| Fixed mass added | About 0.86 kg per screw, 2.6 kg total including the box (DERIVED). Loftsman N2 (S2 tip_force_footprint) reads it if it sums fixed masses. |
| S1 / S2 / S6 dimensions | No dimension moves. New rows and clearances only. |

S3-2 fixity requirement:
- The anchor mount needs rotational stiffness of at least 10 x 4 E I / L_t = 5.49e6 N mm/rad (DERIVED: root d 10.5, I 596.65 mm^4, E I 1.193e8 N mm^2, 4 E I / L_t 5.49e5).
- Estimate: carrier web 6.05e7 in series with cell torsion about 9.6e7 (two flexure plates 30 x 2.5 x 20 at 18 apart, ASSUMED section) gives 3.7e7 N mm/rad (DERIVED). That is k L / E I = 270, so K stays at 0.7.
- The filler bar is stiffer.
- The S3 record carries the estimate as a NOTE (textbook on an ASSUMED section). At K 1.0 static_lateral is 2.85, below SF 3, so the credit rests on this estimate.

# 4 Decisions for Sean

**D1. Cell side at c.**
- (A) Clockwise (rail-free) flank at c, x -32 to -62. S3 draws it as "beyond" (2 past the 60 band for the cell, 4 for the seat: the Engineer sets that band). Sides are b cw, a ccw, c cw. Cost: one side key per screw.
- (B) Rail side at all three, 3-fold symmetric. The c set lies at x +32 to +62, in front of the S3 plane, so S3 shows the provision only in the inset and the figure note. Cost: none in the key; a part S3 never draws.
- Recommendation: A.

**D2. Seat attachment.**
- (A) Seat block fillet-welded to the column flank. The columns are weldments already: foot plate and tie-ring joint. Cost: 3 welds at fabrication.
- (B) Seat clamped by 2 x M8 through the tube with crush sleeves, for columns already finished. Cost: 2 holes per column and 2 extra parts.
- Recommendation: A.

**D3. Transmitter spot.**
- (A) Base-plate top, back long edge, x 130 to 210, y -300 to -270, box standing 50 tall. This is "on the base" per Design Note 48. Cost: one S2 row, 2 tapped holes.
- (B) Column c outer face, z_A 100 to 180, 30 proud of the back face, higher above floor spill. Cost: one S1/S2 row, a 0.1 m shorter run for a and b.
- Recommendation: A.

# 5 Sketches opened

| Sketch | Opens | Reason |
|---|---|---|
| S3 | Yes | Anchor stack rows (bracket_anchor_c as carrier; loadcell_c, seat, spacers new), anchor_c neighbours, S3-3 axial-loop certifiers and contact pairs, figure note, section draw at c (D1 A beyond), inset rows a, b, c |
| S1 | Yes | Side poses draw anchors and brackets a, b, c; new X1 shared rows (carrier, cell, seat); descent_arm and park_pin_lug text and neighbours |
| S2 | Yes | Plan footprints of the new rows, X1 shared rows, S2-5a fixed list (the new fixed rows join it), transmitter box and cable route in plan |
| S6 | Yes | S6-5 loop chains and pairs read bracket_anchor_a/_b/_c (41 occurrences); the K7 inset swept rows add the carrier and cell against the struts; s6_clearances text "descent arm to bracket_anchor_a 10.00" |
| S4 | No | Reads no changed key. The box (x 130 to 210) and the cells lie off the S4 section_yz plane. |

The cell rating, the tension rating, deflection and electronics stay out of scope (Design Note 48). For the user's selection: every capture landing loads each cell to 409.44 N tension, 0.835 of the 50 kg option (490.3 N, DERIVED), and the cut unloads the cells, so force on the test article = tare - sum (compression positive). Scratch tmp entry count 2 before and 2 after the run (MEASURED).

# 6 Gameplan lines to change

none
