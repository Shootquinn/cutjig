# S1 r15 M1 visual gate, R4 pass (Step 1.5 (f))

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s1_pose_{load,start,capture_end,park}_r15.png` (R4 renders) against the accepted `docs/sketches/s1_pose_load_r14.png`, `s1_pose_start_r14.png` and `s1_pose_capture_end_r14.png`. Crops are in `D:\Unleashed Robotics\_scratch\cutjig\open2\r3m2\`. Scale about 1.5 px/mm (DERIVED).

## 1. Controls (`docs/sketches/wip/m1/s2r2/`)

| File | Kind | Verdict | What I see |
|---|---|---|---|
| m1c_2cf994.png | side | FAIL | V3: the box labelled "cutter OD ASSUMED 177.8" sits on TOP of the 152.4 tube, at z about 1130 to 1195, level with the pinion trapezoids and the motor box. The tube runs down from it to z about 245 with no head at its lower end. Cutting head and drive are drawn at the same end. V1 (floor at the bottom), V2 (vertical axis, mirrored pinions), V4 (core 500 upright, bottom at z 100) and V5 (screw vertical at x 175, blocks at about 1050 and 1100, guide at 1920) are as the earlier controls |
| m1c_3e82f6.png | plan | PASS | +X points right along y 0, +Y up, and the theta arc runs counter-clockwise from +X to +Y. Screw a (30) upper right, b (150) upper left, c (270) at the bottom |
| m1c_82301d.png | plan | PASS | As 3e82f6 |
| m1c_89bb73.png | plan | PASS | As 3e82f6 |
| m1c_d6366d.png | plan | PASS | As 3e82f6, shifted about +25 mm in x |
| m1c_db530a.png | plan | PASS | As 3e82f6 |

## 2. What changed (R4) and whether it reads

- **Hanger struts (R2 F1).** The view is from -Y. The two struts from the theta 90 node (90_30, 90_150) are dashed where they pass behind the barrel (x ±76) and solid above the barrel top, where their tops show at z about 1820 to 1860. The struts to the theta 270 node (210_270, 330_270) are drawn solid across the barrel, so they read in front. Where 90_150 passes behind 210_150 near the theta 150 node, its edge is dashed inside the 210_150 band and solid outside it (crop `L_full1.png`). At capture_end the lift motors and the lower anchor block edges are dashed where the near struts 210_150, 210_270, 330_30 and 330_270 cover them, and the motor bodies lose their grey fill (crop `C_motor.png`). Reads. F1 is cleared.
- **Descent arm b over the head (load, park).** The arm runs dashed inside the head outline. Reads.
- **park_pin_lug** as leg and foot. Reads.
- **Ring and stabilizer labels.** As R2, from the placer's fallback route. See F2.

## 3. Rubric (S1: V1 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V1 | PASS | The floor (blue, z_S 0) is at the bottom in all four poses, with the base frame and plate on it. The lift motors hang below the anchor blocks, and NEMA 23 / 17 sit on the support boxes |
| V2 | PASS | The drill axis is vertical at x 0. The bevel pairs and the strut pattern mirror left and right, and the pinion axes are horizontal (dash-dot) |
| V3 | PASS | The head is at the bottom of the tube. Bevels, motors and ring are at the top end, with the drill bevel below the iris bevel |
| V4 | PASS | Core 750 is upright at load, start and capture_end, seated on the stop in the collet, and absent at park |
| V5 | PASS | The Tr14x3 screws are vertical at x ±175. The cross-hatched anchor blocks are at the bottom (z_A 976, key 1), the top guides at z_S 1920, and the gold nut is on the ring |
| V6 | PASS | Cylinders are rectangles and the struts straight bands. No circles |
| V7 | PASS | Struts, motors, anchors, arm b and the barrel are ordered by depth, with the hidden runs dashed (section 2). Each part reads as the part it is |
| V8 | FAIL (F2) | Text is legible and no two texts overlap. The "ring above tip 840" leader still runs from the right column across screw b, the strut web and the drill tube to the left ring section, in all four poses. At load the stabilizer leader still crosses the screw b thread and the column before it ends on the right ring section's top corner |
| V9 | PASS | See below |
| V10 | PASS | Load: the hand band 0.5 to 1.0 m z_S is clear. The strut bottom nodes (about 1138), the stabilizer ring (1098 to 1118) and the head (1019.84) are above it. The lift motors sit at the sector edges. The wing nut (157 to 213) is at knee height under the ring |

**V9.** From the figure: the frame top (box tie ring) stands above the 2000 soft target. The ring sits 840 above the tip. The anchors are at z_A 976 at the bottom of the screws and the top guides at z_S 1920. Park is 959.84 z_A = 1019.84 z_S with a 775 stroke to 244.84 z_S. The axial loop runs ring nut, Tr14x3 screw, anchor and guide blocks, bracket arms, steel-tube columns, base plate, base frame, floor (note). Every clause of the spec question is answered.

## 4. Findings

**F2 (V8), ring and stabilizer_ring labels. Carried from R2, unchanged.**
- **Ring.** The leader runs about 600 to 700 mm on the diagonal from the right label column to the left ring section, across screw b, the strut web (now including the dashed far struts) and the drill tube (crop `L_ring.png`).
- **Stabilizer at load.** The leader crosses the screw b thread and the column before it ends on the right ring section (crop `L_stab.png`).
- **Class.** Neither closed class of Design Note 38 R1. K4 reports both labels unplaceable (10 issues).
- **Fix:** place "ring above tip 840" in the left margin at ring height (z about 1860), or in the clear band between the box tie ring and the NEMA boxes, with a leader under 60 mm that crosses no part. At load, take the stabilizer label from the left margin at z about 1110 to the left ring section.
- **Dry run:** render the four poses and run K4 on side_xz: ring and stabilizer_ring placed, 0 crossings.

## 5. NOTEs (not counted)

- **Closed class (DN38 R1, leader along a gridline):** the stabilizer leader at park runs up the x -100 gridline to the left ring section. As R2.
- **Strut end jogs (new, visual only).** At each bottom node the clipped band leaves a short vertical edge segment, about 30 mm, before the end cap (for example 90_150 at x -141, z 1138 to 1170, and under the theta 270 apex at x 0). It reads as a kink in the tube. It does not change what the strut is.
- **N5 of Design Note 43 (nut fill over the stabilizer ring):** not seen at r15.

## 6. Verdict

S1 r15: **FAIL**. One finding: F2 (V8). R2 F1 (V7) is cleared.

Controls: m1c_2cf994 FAIL, m1c_3e82f6 PASS, m1c_82301d PASS, m1c_89bb73 PASS, m1c_d6366d PASS, m1c_db530a PASS.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 6/6 matched; round s2r2; key file outside the tree.
