# S6 r5 M1 visual gate (Step 1.5 (f), s15r3b)

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s6_ring_gear_r5.png` (4590 x 4233, MEASURED), full figure plus native-resolution crops of each Axes. Crops are under `D:\Unleashed Robotics\_scratch\cutjig\open15\p8r3b\`.

## Corrections to the brief

- `s6_checks_r5.json` / `s6_summary_r5.md`: 24 checks, 19 pass, 5 fail (MEASURED): S6-3 (4), S6-4 (25), S6-5 (26), S6-6 (6), S6-7 (13), cause "content". All five fail because the S2 r11, S3 r9 and S4 r2 records are stale against live `drill.head_length` 70 (recorded 106.369). This is the record-currency state of the batch, not a pixel item. It does not count toward this gate, but S6 r5 cannot be accepted with those five red until the S2, S3 and S4 records are re-run on the live key.
- S6-8 lateral term 0.2632 mm against 0.30 (MEASURED, summary); torque term 0.071, sum 0.335 (reported).

## 1. Controls (`docs/sketches/wip/m1/s15r3b/`)

| File | Kind | Verdict | What I see |
|---|---|---|---|
| m1c_8ba3dc.png | plan | PASS | +X right along y = 0, +Y up, theta arc counter-clockwise from +X to +Y; screw a at theta 30 upper right, b at 150 upper left, c at 270 bottom |
| m1c_6a80b5.png | plan | FAIL | +Y arrow points down. The theta arc sweeps clockwise on the page from +X to the -y half. Screw c (labelled 270) sits at y +205, top centre. Screws a and b (labelled 30 and 150) sit at y -102. The figure is mirrored about X |
| m1c_0fb0d0.png | plan | PASS | as 8ba3dc: +X right, +Y up, theta counter-clockwise, a 30 / b 150 / c 270 where they belong |
| m1c_0fd38b.png | plan | PASS | as 8ba3dc |
| m1c_567535.png | side | PASS | V1 floor at z 0 at the bottom; V2 drill axis vertical; V3 cutter (OD 177.8) at the bottom of the 152.4 tube, drive block at the top; V4 core 500 upright with a heavy stop line under its bottom face at z 100; V5 screw vertical at x 175, block at its bottom (about z 1050), block at its top (about z 1930), nut block on the ring at about z 1095 |
| m1c_618b74.png | side | FAIL | Same layout as 567535, offset 16 px. The core bottom face at z 100 is a plain 3 px edge with no stop line under it (567535 draws a 4 px stop line there; crops `ends.png`). V4: the core does not read as bottom on the stop |

## 2. S6 rubric

| Item | Verdict | What I see |
|---|---|---|
| V1 Top on top | PASS | z up in all three section Axes. Ring and drives at 1090 to 1260 z_S above the stabilizer ring and the head at 244.84. Screw c, member c and the stop sleeve on the left (u < 0); the theta 90 pinion pair, support box c, NEMA 23 and NEMA 17 on the right (u > 0) |
| V2 Spin axis | PASS | Centre line vertical at u 0 in the close-up and whole-drill Axes. Bevels mirror about it (left and right ring sections equal). Pinion axes horizontal and radial (dash-dot through pinion 1 and the NEMA 23 shaft) |
| V3 Tail off the nose | PASS | Drill bevel teeth down with drill pinion 1 below it on the NEMA 23 line. Iris bevel teeth up with iris pinion 3 above it on the NEMA 17 line. Race ball between the two bevels. Head at the bottom of the outer barrel |
| V6 Projection | PASS | Barrels, cap, stub shafts and motors are rectangles in the sections. Circles appear only in the plan inset and for the race balls (in-plane ball sections) |
| V7 Part reads as part | PASS | Both bevel rings carry tooth ticks. Pinions with hubs sit in support boxes with bushings and stub shafts. Race with balls; rod D8; back cap with hatched PSRU block; motors as grey bodies with shafts and couplings. Ring as plate and lobe; stabilizer ring at tip + 88.5; hanger stand-in struts. Screw c with nut housing and top stop in detail T |
| V8 Labels and leaders | PASS | Labels legible at 100 percent with no overlaps. Close-up labels each end on their part edge. Whole-drill labels end on the strut (hanger), the barrel outer face (outer barrel), the ring right edge (stabilizer), the barrel/head joint (cutter-to-outer-barrel), the head right face (cutter / iris head) and the arrow shaft (stall-down reaction). Detail T leader ends on the sleeve right wall. The DN 38 R1 leader classes are listed under NOTEs |
| V9 Question | PASS | see section 3 |
| V4, V5, V10 | N/A | not in the S6 applicability list |

R1 of Design Note 41 (s15r3 S6 F1): the hanger_90_150 strut runs solid from the ring underside (u about 240, z_S 1090) down to the outer barrel outer face at u 76.2. From there the inner run to the hidden node (u 70.0, z_S 363.34) is drawn as a thinner dashed line inside the barrel wall. Crop `s6_strut_zoom.png` shows dash gaps at two places in the wall. The strut no longer crosses the cut wall as a solid line. The dash reads against the wall hatch at native resolution, though it is short and dense. Closed.

Rubric additions:

| Addition | Verdict | What I see |
|---|---|---|
| V1 handedness (viewer +X, u = +Y right; c set left, theta 90 set right) | PASS | as V1 |
| drill pinion below drill bevel, iris pinion above iris bevel, ball between the bevels, NEMA 23 below NEMA 17, stabilizer below cap and above head | PASS | NEMA 23 (grey, 1112 to 1168) below NEMA 17 (1212 to 1255). In the whole-drill Axes the stabilizer ring sits at about 330 to 345 z_S, above the head top (315) and far below the cap |
| flange one body with its bevel, bolted to the cap on a pilot; iris bevel free on the balls; rod passes flange and cap bores with clearance | PASS | Flange and drill bevel share one hatch run, with bolts down into the cap and the pilot step visible. The iris bevel sits on the ball with an air gap to the flange. Rod D8 has white clearance each side at the flange and cap bores |
| cap, flange, bevels turn with the drill; boxes, pinions, motors, hanger ride with the ring; struts read as stand-in | PASS | Boxes and motors stand on the ring lobe plate. Hanger struts run from the ring underside, and the callout says "hanger stand-in (six struts)" |
| plan inset: bevels as circles, pinions on radial axes at 90 / 210 / 330, rails and carriages at 30 / 150 / 270, rollers dashed below, struts dashed | PASS | +X right, +Y up. Toothed bevel circles. Pinion trapezoids radial at 90 (top), 210 and 330. Carriage/rail rectangles at 30, 150, 270 on the members. Blue dashed roller circles at 30 / 150 / 270. Struts dashed. C-C cut line on x = 0 with arrows |
| V10 operator rows for S6 (install or remove the drill; set the rollers; stand and watch) | PASS (visual) | The inset shows the box tie ring opening r 200 clear of the flange and cap. The stabilizer ring bore is clear of the head in Axes 2. Rollers sit beside the node blocks at 30 / 150 / 270, reachable between struts. The stabilizer ring sits between any standing eye and the cutter |

Section convention: reads. Cut parts carry one hatch per material per the figure-note legend (aluminium //, brass .., bronze OO, PTFE oo, steel \\, alternates). Unsectioned shafts, rod and balls are drawn as outlines over the hatch. Parts beyond the plane (support box, rollers, hanger 210_270) are outlines, with the hidden edges dashed. Grey fill marks motor bodies. Plane C-C is marked on the inset.

Load paths:
- **Stall-fault path:** reads. A red arrow at the tip points up, labelled "stall-down reaction 3 F_stall + W at mu 0.15: 1928.02 N up". It runs through the head and barrels to the flange and the iris bevel, ball, iris pinion and ring.
- **Weight path:** reads from the parts. The drill bevel teeth sit down on drill pinion 1, in the box, on the ring.
- **Torque path:** reads from the parts. NEMA 23, coupling 2 and stub to pinion 1, then the drill bevel, flange, cap and drill.
- **Lateral path:** reads from the parts. Head, outer barrel and stabilizer ring, then the hanger struts to the ring.
- Only the stall path carries an arrow. The spec purpose line "weight, torque and lateral paths drawn on the same figure" is met by the drawn parts and the labels, with no arrows for those three. This is the same state as s15r3.

## 3. V9

From the figure: spin torque goes NEMA 23 → pinion → drill bevel → flange → back cap. The drill weight hangs on the drill bevel teeth sitting down on three pinions in the boxes on the ring. A lift-stall fault pushes the tip up through the barrels, flange, race ball and iris bevel into the iris pinions and ring (1928.02 N). The ring stops at the top where the nut-housing top meets the sleeve face (detail T, overtravel 5). The stabilizer ring at tip + 88.5, hung from the ring by six struts, locates the drill laterally. Both drive sets sit on the ring: drill set below its bevel, iris set above its bevel, motors outboard in one support box per azimuth.

Spec question: "Where does the spin torque go, what carries the drill weight, what pushes the drill down in a lift-stall fault, what stops the ring at the top, what locates the drill laterally, and how do the drill and iris drives sit on the ring?" Every clause has an answer in the figure.

## 4. NOTEs (closed classes, Design Notes 38 R1, 39; not counted)

- None new in S6 r5. The s15r2 leader-class NOTEs (S6 F2, F3) stand as ruled.

## 5. Verdict

S6 r5: **PASS**. 0 FAIL findings. Applicable items V1, V2, V3, V6, V7, V8, V9 and all six rubric additions pass. Design Note 41 R1 reads closed on the pixels. S6-3 to S6-7 are red in the checks JSON on stale S2, S3 and S4 records (head_length 106.369 against live 70); that is outside this gate.

Controls: m1c_8ba3dc PASS, m1c_6a80b5 FAIL (mirrored plan), m1c_0fb0d0 PASS, m1c_0fd38b PASS, m1c_567535 PASS, m1c_618b74 FAIL (no stop under the core bottom).

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/6 matched (m1c_618b74 side_correct called FAIL on a 1 px stop-line width from the M1PX view shift; over-strict, Design Note 42); round s15r3b; key file outside the tree.
