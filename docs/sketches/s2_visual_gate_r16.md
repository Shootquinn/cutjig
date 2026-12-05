# S2 r16 M1 visual gate, 2.L L3 revision (after M1 round s2l1)

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s2_plan_r16.png` (3478 x 2123, about 1.75 px/mm). Crops are in `D:\Unleashed Robotics\_scratch\cutjig\open2\l4m\crops\`. Controls: see s1_visual_gate_r16.md section 1.

## 1. Prior finding F1 (V7): does the part key name the box and the load-cell sets so a reader finds each?

- **Transmitter box: yes.** The key reads "transmitter box (placeholder): the rectangle x 130 to 210, y -300 to -270 on the plate back edge, cables in at its east face". On the grid there is one rectangle at those coordinates, white, thin outline, dashed at its upper-left corner where the box tie ring passes over (crop `s2_box3.png`). A reader finds it in one step.
- **Cables at the box: partly.** The three green strips arrive from the east and stop about 5 px short of the east face. One green strip also runs the full width of the box inside its outline, along y about -296, and on west past it to screw a and screw c. As drawn, a cable passes through the box, against "cables in at its east face".
- **Load-cell sets: the zone, not the parts.** The key reads "load-cell sets b, a, c: carrier, cell or filler (s 174 to 304 from the axis), seat and leg beside each anchor block, b and c clockwise, a counter-clockwise ..., dashed under the box tie ring". It sends the reader to the right flank of each anchor block. In that zone at b (crop `s2_b3.png`) there are eight or more dashed rectangles at 30 deg: anchor block and web, lift motor, motor mount, column, carrier, cell envelope, seat, leg, all in the same dash weight and none filled. At c (crop `s2_c3.png`) the set sits under the NEMA 17 c and the box tie ring band. "s" is not drawn or marked on the figure; the grid is x-y. Knowing the flank and the radial range, I still cannot say which rectangle is the cell, which is the carrier and which is the seat.

## 2. Rubric (V2, V6 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V2 | PASS | Datum B cross at the centre. Bevel annulus, tube, cutter rim and keep-out concentric about it. Pinion trapezoids at 90 / 210 / 330 radial. The three load-cell sets repeat at 120 deg about the axis |
| V6 | PASS | Plan view: circles for screws, ring, bevels and tie ring; rectangles for motors, columns, load-cell parts and the box; cables as strips |
| V7 | FAIL (F1) | Ring, lobes, support boxes, NEMA 23 c, screws, columns, tie ring, pads and brown hanger strips read as before. The box reads and is named (section 1). The load-cell sets are located by flank but their parts cannot be told apart, and a cable is drawn through the box. Cable ends at screws a and b are green triangles folded back on themselves at x about ±295, y about 120 (crop `s2_cableA3.png`); they read as a knot, the legend's "vertical legs are points" explains them |
| V8 | PASS | Text legible at 100 percent, no two texts overlap. The part key line runs to the right edge of the PNG ("... dashed under the box tie ring" ends inside the frame). Box dimensioned by its corners in the key; cable lengths in the cable note |
| V9 | PASS | See below |
| V10 | PASS | The theta 90 ± 45 sector is open below the ring. Load-cell sets a and b sit on the outer flanks of screws a (150) and b (30), outside the sector. The cables run along the plate edges at x about ±295 and along the back edge at y about -300, outside the sector. NEMA 23 c and the two brown struts are overhead in the sector, as the strike list states |

Handedness: PASS. +X points right along slot line C (y +259), +Y up, theta arc counter-clockwise from +X. Screws a 150, b 30, c 270; pinions a 210, b 330, c 90.

**V9.** From the figure: everything is concentric on datum B and inside the 644 base plate in x; NEMA 23 c, the box tie ring and cable c pass the plate's y edge (cable note: c 1020 of 1295 off the plate edge, out by up to 22.5). The theta 90 ± 45 sector is open for loading and collet changes, with NEMA 23 c and two struts overhead. Matches the spec question.

## 3. Findings

**F1 (V7), load-cell parts not distinguishable; cable drawn through the box (narrowed from s2l1 F1).**
- The box is now found from the key. Closed for the box.
- The key gives each set a flank and a radial range but no way to pick the cell, carrier or seat out of the eight-plus overlapping dashed rectangles at each screw, all in one dash weight.
- One cable strip runs inside the box outline across its full width.
- **Fix:** (1) give the cell envelope a light fill (the pale green of the cable outline, or a sparse hatch) at all three sets, and add to the key "cell or filler: green-tinted bar"; the fill needs no leader and leaves K4 out of it. Optionally a bare key numeral "2" inside the cell bar at b, no leader, like the S1 "1" mark. (2) Route the cable a and c strips to leave from the box's east face and pass outside its outline (below y -300 is the plate edge; use the band y -265 to -270 above the box, or start them at the east face and run south of the box along y -303 if the 22.5 allowance permits), or end the through-strip at the east face.
- **Dry run:** render; read three tinted cell bars at screws a, b, c on the flanks the key states; read no green inside the box outline; run K4 (part key, no new leader), S2-9, S2-11, K7 on loadcell_cable_*|loadcell_box.

## 4. NOTEs (not counted)

- **Prior s2l1 NOTEs:** the dashed legend now reads "anchor blocks and webs, load cells" (stale "anchor arms" text closed). The figure note lists "coupling sleeves a, b, c (S1, S3)" as not drawn, matching what I see (closed).
- **Carried, unchanged:** DN39 S2 F2 (box tie ring leader end at three outlines), DN38 R1 leader classes (the left "descent stop pad r 200" leader passes under the "y (mm)" axis label), DN39 S2 F3 (tie ring inner edge r 200 not drawn). None worsened.

## 5. Verdict

S2 r16: **FAIL**. One finding: F1 (V7), narrowed: the box is named; the load-cell parts are not distinguishable and a cable runs through the box.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/5 matched; round s2l2; key file outside the tree.
