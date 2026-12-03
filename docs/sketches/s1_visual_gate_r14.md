# S1 r14 M1 visual gate (Step 1.5 (f), s15r3b)

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s1_pose_{load,start,capture_end,park}_r14.png` against the accepted `docs/sketches/s1_pose_{load,start,capture_end,park}_r10.png` (start read in full; the r10 set is the Step 1.4 configuration). Crops are under `D:\Unleashed Robotics\_scratch\cutjig\open15\p8r3b\`.

## Corrections to the brief

- `s1_checks_r14.json`: 19 checks, 19 pass (MEASURED).
- Stabilizer ring drawn extent, read from pixels at the axis scale (DERIVED, about ±1 mm at 1.5 px/mm):

  | Pose | Inner x (mm) | Outer x (mm) |
  |---|---|---|
  | start | ±100 | ±165 |
  | load | ±100 | ±164 to 165 |
  | capture_end | ±100 | ±165 |
  | park | ±100 | ±165 |

  Spec r 165. The s15r3 values were ±146 at start and ±164 elsewhere.

## 1. Controls

Same six files as `s6_visual_gate_r5.md`. m1c_8ba3dc PASS, m1c_6a80b5 FAIL (plan mirrored about X: +Y down, theta clockwise, screw c at y +205), m1c_0fb0d0 PASS, m1c_0fd38b PASS, m1c_567535 PASS, m1c_618b74 FAIL (core bottom at z 100 carries no stop line; V4).

## 2. What changed against the predecessor and whether it reads

Against r10 the whole Step 1.5 change set is drawn:
- the box tie ring at the frame top, with its underside at z_A 1987.40;
- steel-tube 60 x 60 x 4 columns at r 274;
- Tr14x3 screws;
- the iris and drill bevel sets with NEMA 23 / 17 on support boxes;
- the back cap;
- the ring at tip + 840;
- the stabilizer ring at tip + 88.5;
- lift motors hanging below the anchor blocks.

The r10 top-end block and the 30-6060 frame are gone. All of these read as the parts they are.

Design Note 41 R2 (s15r3 S1 F1):
- **Ring radius:** the stabilizer ring is now drawn to r 165 in all four poses (table above).
- **Start pose overlap:** the ring (z_S about 975 to 990, x ±100 to ±165) overlaps the lift motors (x ±148 to ±207, z_S about 945 to 990). The ring is drawn on top in white, and the hidden motor edge at x ±148 runs dashed inside the ring outline on both sides (crop `s1s_stab_z.png`).
- **Other poses:** in load, capture_end and park the ring clears the motors in z and is drawn whole.

Closed.

## 3. Rubric (S1: V1 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V1 | PASS | Floor z_S 0 (blue) at the bottom of all four poses, with the base frame and plate on it. Lift motors (grey) hang below the anchor blocks. NEMA 23 / 17 sit on the support boxes on the ring |
| V2 | PASS | Drill axis vertical at x 0 and the bevel pair mirrored left and right. Pinion axes horizontal (dash-dot) |
| V3 | PASS | Head (cutter OD 177.8) at the bottom of the 152.4 tube. Bevels, motors and ring at the top end. Drill bevel teeth down over its pinion, iris bevel teeth up under its pinion |
| V4 | PASS | Core 750 upright in all poses. In start and capture_end it is seated in the collet with its bottom on the stop. In load it hangs above the collar entry (being lowered) |
| V5 | PASS | Tr14x3 screws vertical at x ±175. Cross-hatched anchor blocks at the bottom (z_A 976, callout 1). Top guide at z_S 1920. Orange nut on the ring at tip + 840 |
| V6 | PASS | All cylinders are rectangles; no circles in the side view |
| V7 | PASS | Ring as a structure with nut housings and lobes. Stabilizer ring as a plate to r 165 (rollers and hanger listed as not drawn, S6). Screws threaded, with anchor, guide and nut. Motors as body and shaft. Bevels with pinions |
| V8 | PASS | Labels legible at 100 percent with no overlaps. Every label is dimensioned. The capture_end "core 750" leader ends on the core left edge below the head bottom |
| V9 | PASS | see below |
| V10 | PASS | Load: the hand band 0.5 to 1.0 m z_S under the head (1019.84) is clear. Stabilizer ring at 1098 to 1118 is above the band. Lift motors at 951 to 990 sit at the screw azimuths, outside the theta 90 sector in plan. Wing nut sweep r 115 at knee height, reachable under the ring |

V9. From the figure: the frame top (box tie ring) stands above the 2000 soft target. The ring sits 840 above the tip. The anchors are at z_A 976 at the screw bottoms and the top guides at z_S 1920. The park note gives park 959.84 z_A = 1019.84 z_S and a 775 stroke (1019.84 to 244.84 z_S). The axial loop runs ring nut, Tr14x3 screw, anchor and guide blocks, bracket arms, steel-tube columns, base plate, base frame, floor. Spec question: "Is the jig tall enough, where along the drill does the ring sit, where are the screw anchors and top guides, what are the park rule and the lift stroke, and which frame and base members carry the axial loop?" Every clause has an answer in the figure.

## 4. NOTEs (closed classes, Design Notes 38 R1 and 39; not counted)

- **stabilizer_ring label, load and park (leader along a gridline):** the leader drops vertically from the text onto the ring's top inner corner along the x = +100 gridline. The ring inner edge also lies on that gridline (crops `s1l_stab.png`, `s1p_stab.png`). This is the leader-along-a-gridline class.
- **drill_head (s15r3 S1 F3, Design Note 39):** HEAD leader against the head edge, as ruled.

## 5. Verdict

S1 r14: **PASS**. 0 FAIL findings. Applicable items V1 to V10 pass, and Design Note 41 R2 reads closed on the pixels.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/6 matched (m1c_618b74 side_correct called FAIL on a 1 px stop-line width from the M1PX view shift; over-strict, Design Note 42); round s15r3b; key file outside the tree.
