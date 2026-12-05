# S1 r16 M1 visual gate, 2.L L3 revision (after M1 round s2l1)

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s1_pose_{load,start,capture_end,park}_r16.png` (2030 x 3929, 2423 x 3929, 1968 x 3902, 1968 x 4016). Crops are in `D:\Unleashed Robotics\_scratch\cutjig\open2\l4m\crops\`.

## 1. Controls (`docs/sketches/wip/m1/s2l2/`)

| File | Kind | Verdict | What I see |
|---|---|---|---|
| m1c_311476.png | side | FAIL | V1 PASS: floor (blue, z 0) at the bottom. V2 PASS: tube vertical on x 0, pinion trapezoids mirrored about it. V3 FAIL: the "cutter OD ASSUMED 177.8" box sits at z 1125 to 1195, on top of the tube and above the ring and pinions at z 1100; the tube bottom at z 245 is bare. The head is on the tail. V4: core 500 upright, z 100 to 600. V5: screw vertical at x 175, anchor at z 1040 to 1060, nut on the ring, guide at z 1920 |
| m1c_b8869d.png | side | FAIL | Same drawing as 311476, shifted about +13 mm in x. V3 FAIL: cutter box on top of the tube at z 1125 to 1195, above the ring; V1, V2, V4, V5 as 311476 |
| m1c_f42d75.png | side | PASS | V1: floor at the bottom. V2: tube vertical on x 0, pinions mirrored. V3: cutter box at z 245 to 315 at the bottom of the tube; ring and drive at z about 1100. V4: core 500 upright, z 100 to 600. V5: screw vertical at x 175, anchor block at z 1040 to 1060, nut on the ring at about 1100, guide at z 1920 |
| m1c_732d5b.png | plan | FAIL | +X points right, but the +Y arrow points down to y -280 and the theta arc runs clockwise from +X to it. Screw a "theta 30" is drawn at (177, -102), screw c "270" at (0, +205). Mirrored about the X axis |
| m1c_a92492.png | plan | FAIL | As 732d5b, shifted about +10 mm in x and +15 mm in y: +Y arrow down, theta clockwise, screw a "30" below the X axis, screw c "270" above |

## 2. What changed (2.L L3) and whether it reads

- **Figure note.** One clause per line in all four poses. The PNG is now 1968 to 2423 px wide (5900 at L1); the plot takes most of the width. Prior N2 (figure width) is closed.
- **Not-drawn entry.** "load-cell transmitter box and cables (S2)" on its own line. S2 r16 now draws both, so the cross-reference holds.
- **Axial-loop note.** "ring nut - Tr14x3 screw - anchor blocks on load-cell carriers, cells (fillers) and clamped seats; guide blocks on bracket arms - steel-tube columns - base plate - base frame - floor". Unchanged from L1, legible.
- **Pixels of the parts.** Carriers, foot, cell envelope, L seat and leg, clamp bolts a, b as at L1 (crop `s1_load_lc.png`). The web-thickness and bolt-standard changes are text-only and do not show at this scale.

## 3. Rubric (S1: V1 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V1 | PASS | Floor (blue, z_S 0) at the bottom in all four poses, base frame and plate on it. Lift motors hang below the anchor blocks; seat legs hang down the column flanks |
| V2 | PASS | Drill axis vertical at x 0. Bevel pairs, strut pattern and load-cell sets a, b mirror left and right. Pinion axes horizontal (dash-dot) |
| V3 | PASS | Head (cutter, tip) at the bottom of the tube in every pose: 1019.84 at load and park, 894.84 at start, 244.84 at capture_end. Bevels, motors and ring at the top end |
| V4 | PASS | Core 750 upright at load, start and capture_end, bottom on the collet seat; absent at park |
| V5 | PASS | Tr14x3 screws vertical at x ±175. Cross-hatched anchor blocks at the bottom (z_A 976) on the carrier webs; top guides at z_S 1920; gold nut on the ring |
| V6 | PASS | Cylinders as rectangles, struts as straight bands, load-cell parts as rectangles. No circles |
| V7 | PASS | Each part reads as the part it is. NOTE N1 |
| V8 | PASS | Text legible at 100 percent, no two texts overlap. "1" mark dimensioned in the note ("anchor block b, z_A 976"). New parts carry no label |
| V9 | PASS | See below |
| V10 | PASS | Load: hand band 0.5 to 1.0 m z_S clear in the theta 90 ± 45 sector. Seat legs (881.5 to 971.5 z_S) are on the outer column flanks at theta 30 / 150, outside the sector, fixed. Wing nut (157 to 213) at knee height |

**V9.** From the figure: the frame top (box tie ring) stands above the 2000 soft target; the ring rides 840 above the tip; the anchors sit at z_A 976 at the bottom of the screws on load-cell carriers, cells (fillers) and clamped seats; the top guides are at z_S 1920; park is 1019.84 z_S and the stroke runs 775 down to 244.84 z_S; the axial loop closes ring nut to floor through the columns. Matches the spec question.

## 4. Findings

None.

## 5. NOTEs (not counted)

- **N1 (carried, visual only): load-cell set not named on S1.** All load-cell rows carry label: null. The axial-loop note names the parts; nothing points to the cell bar. Unchanged.
- **N2 closed:** figure width (section 2).
- **Carried, unchanged:** DN38 R1 and DN39 leader classes and S1 F3 (the start-pose HEAD leader still crosses the column at x -200 to -280); DN43 N5 not seen; DN49 addendum: ring and stabilizer_ring without labels, strut band 30 mm jog, park pin drawn engaged. None worsened.

## 6. Verdict

S1 r16: **PASS**. 0 findings.

Controls: m1c_311476 FAIL (V3), m1c_b8869d FAIL (V3), m1c_f42d75 PASS, m1c_732d5b FAIL (handedness), m1c_a92492 FAIL (handedness).

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/5 matched; round s2l2; key file outside the tree.
