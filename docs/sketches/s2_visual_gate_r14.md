# S2 r14 visual gate (M1, Step 1.5 (f), s15r3)

## Corrections to the brief

None. Pixel values MEASURED on the saved PNG (1.45 px/mm at the displayed scale, x 0 at the datum B cross); spec values DECLARED. Controls: see s6_visual_gate_r4.md section 1.

## 1. Rubric (V2, V6 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V2 | PASS | Datum B cross at the centre; bevel annulus, tube, cutter rim and keep-out concentric about it. |
| V6 | PASS | Plan view: circles for screws, ring, bevels and tie ring; squares for motors and columns. |
| V7 | PASS | Lobed ring with support boxes on lobes, pinion trapezoids narrowing inward, NEMA 23 outboard (grey at 90, 210, 330), screws with housings, steel-tube columns at r 274, box tie ring r 310, stabilizer ring under the flange, hanger struts 90-30 and 90-150 brown phantom. |
| V8 | PASS with NOTEs | Labels legible, none overlapping. Closed items seen: NOTE N1, N2. |
| V9 | PASS | See section 3. |
| V10 | PASS | Load sector theta 90 +- 45 open below the ring; the lift motors and members at 30 / 150 sit outside the sector edges; NEMA 23 c and hanger struts 90-30 / 90-150 overhead in the sector, as the strike list states. |

Rubric additions: handedness PASS (+X right on slot line C, +Y up, theta counter-clockwise; screws a 150, b 30, c 270; pinions a 210, b 330, c 90). All three sets drawn PASS. Motor outboard, pinion inboard narrowing PASS. Lobed ring reads as a structure PASS. Member c notch outline PASS (solid notch rectangle round the dashed column at theta 270).

## 2. Change against r11

- Configuration (A): lobed ring r 230 to 262 with three support boxes, NEMA 23 outboard at 90 / 210 / 330, bevel teeth annulus; gear PD 250 and rod top ties removed. Reads correctly.
- Screw pitch r 205 (was 160); steel-tube columns; box tie ring r 310 outline; stabilizer ring and keep-out labels; F6 label now "the stabilizer ring hides the cut at every pose". Reads correctly.
- Descent-stop pad at theta 176, dashed under the ring. Reads.

## 3. V9

From the figure: the parts sit inside the 644 base plate in x, with NEMA 23 c (to y about 335) and the box tie ring (r 310) past the plate's y edge 304; everything is concentric on datum B; the theta 90 +- 45 sector is open for loading and collet changes, with NEMA 23 c and two hanger struts overhead in it.

Spec question: "Does it fit, stay coaxial, and leave the operator a side to load the core and change collets?" Answered; the y overhang is reported (outline extents, not asserted).

## 4. Findings

None.

## 5. NOTEs (closed, Design Notes 38 R1 and 39)

- N1 (DN39, S2 F2): box tie ring leader ends at r 310 where three outlines meet at the plate edge.
- N2 (DN38 R1, leader inside a part): "screw pitch r 205" leader ends on the centre of screw b inside its outline.
- N3 (DN39, S2 F3): box tie ring inner edge r 200 not drawn in the plan.

## 6. Verdict

S2 r14: PASS, 0 findings.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/5 matched; round s15r3; key file outside the tree.
