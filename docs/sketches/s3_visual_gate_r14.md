# S3 r14 M1 visual gate, 2.L L3 revision (after M1 round s2l1)

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s3_jackscrew_section_r14.png` (4064 x 5903, about 2.32 px/mm in the section). Crops are in `D:\Unleashed Robotics\_scratch\cutjig\open2\l4m\crops\`. Controls: see s1_visual_gate_r16.md section 1.

## 1. Prior findings

- **s2l1 F2 (V9), stall-down loop text: closed.** The loop now reads "head - core 750 - core seat - collet - receiver - base plate - base frame (off the plane, S1/S2) - foot bolts c - foot plate c - member c - seat c (clamp bolts) - cell or filler c - carrier foot c - carrier web c - anchor block - bearing pair - locknut - screw c (tension) - nut c - housing - ring; ring to head through the iris path in S6 (S6-5)" (crop `s3_loop.png`). No retired anchor arm.
- **s2l1 F1 (V7), load-cell set c inside column c: mostly fixed, one piece left.** In the column c bore (cut walls at u about -304 to -300 and -248 to -244; crop `s3_anchor3.png`): the cell envelope top edge (z_S about 1005) is now dashed across the bore; the shelf bottom (z_S about 954) and the leg edges below it are dashed. Still solid inside the bore: the cell-bottom / shelf-top edge at z_S about 973 from u about -272 to the inner wall at -248, and a vertical edge at u about -272 from z_S 954 to 973. That is a 24 x 19 mm solid L inside the tube, the inner corner of seat c, reading as a block standing in the bore.

## 2. Rubric (V1, V5 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V1 | PASS | Floor at z_S 0 at the bottom. NEMA 17 c (grey hatch) hangs under the anchor block at z_S about 950 to 1000. Seat leg hangs to z_S 881.5 (dashed). Gold nut in the ring housing |
| V5 | PASS | Screw c vertical. Fixed anchor at the bottom (z_S about 1040 to 1060), radial top guide at z_S 1920, nut on the ring at about 1085 |
| V6 | PASS | Rectangles in the section. Circles only in the inset and as bearing balls |
| V7 | FAIL (F1) | Screw, anchor, locknut, floating nut, guide, motor, column walls and ring read as at r13. Load-cell set c beyond the plane reads hidden except the solid L of seat c inside the bore (section 1). Inset: set c at x -32 to -62 beside the cross-hatched column c, sets a, b on their flanks |
| V8 | PASS | Text legible, no overlaps. "fixed anchor, block 42" ends on the block. Figure note one clause per line. NOTE N2 |
| V9 | PASS | See below |
| V10 | PASS | Couplings sleeved; lift motor at z_S 950 to 1035 under the anchor, above the kneeling hand zone at r <= 115. Ring held at park on the self-locking lead (power-off hold label) |

Handedness: section PASS (screw c left, theta 90 drive stack right); inset PASS (+X right, +Y up, theta counter-clockwise, A-A on x 0).

**V9.** Screw c is anchored at the bottom in a fixed two-bearing block on the load-cell carrier, guided radially at z_S 1920 and driven by the NEMA 17 under the anchor; the three screws are synced by one controller with three drivers and home switches; stall-down puts the screw in tension (409 N, opposed arrows) along the loop member c, seat, cell or filler, carrier, anchor block, screw, nut, ring; the self-locking lead holds the ring with the power off. Matches the spec question.

## 3. Findings

**F1 (V7), seat c inner corner drawn solid inside column c (residual of s2l1 F1).**
- Two edges of seat c inside the bore stay solid: the top edge at z_S about 973 from u about -272 to -248, and the vertical at u about -272 from z_S 954 to 973. The rest of the set inside the bore is dashed.
- Seat c is at |x| beyond the column far wall; seen from +X the wall hides it across the whole bore. Same class as the cycle 1.5 hidden-strut ruling.
- **Fix:** dash those two segments with the depth clause (iv) split; check that loadcell_seat_c is in the depth_outlines set against frame_upper_c over u -300 to -246 at z_S 951.5 to 971.5.
- **Dry run:** render; read no solid edge between the two hatched walls from z_S 881.5 to 1015.5; run K5, K7 (loadcell_seat_c|frame_upper_c, loadcell_seat_leg_c|frame_upper_c), K8, K9.

## 4. NOTEs (not counted)

- **N1 (DN38 R1, carried):** "floating nut" and "screw c per screw" leaders run inside the screw outline. As r13.
- **N2 (new, visual only): split clauses in the not-drawn list.** Splitting at "; " breaks inside brackets and sentences: "load-cell cables a and c (cut in the rail T-slot, deferred: harness circle form;" / "S2);", "home switch c body and home-switch bracket (hidden;" / "lever drawn);", and the load-cell provision sentence ends on the lines "the filler bar meets it;" / "fit three cells or three fillers, never a mix." Legible; the lines read as separate entries.
- **Section arrow A (carried from s2l1, visual only):** the bottom A arrow of the inset runs along the column c outer face and the seat shelf c edge.
- **Figure note value:** "2.5e7 N mm/rad" against 2.48e7 in the record; rounding, as the change list states.

## 5. Verdict

S3 r14: **FAIL**. One finding: F1 (V7), residual seat c corner solid in the bore. s2l1 F2 closed.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/5 matched; round s2l2; key file outside the tree.
