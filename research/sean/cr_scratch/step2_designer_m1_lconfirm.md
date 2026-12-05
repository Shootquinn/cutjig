# 2.L M1 raiser confirmation after the STOP M2-L short fix pass (round s2l2 findings)

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s2_plan_r16.png` (3510 x 2123) and `docs/sketches/wip/s3_jackscrew_section_r14.png` (4064 x 5850). Crops and colour masks (black, grey, green separated) in `D:\Unleashed Robotics\_scratch\cutjig\open2\l8m\crops\`; pre-fix crops in `open2\l4m\crops\` for comparison.

## 1. Findings

**s2_visual_gate_r16.md F1 (V7), load-cell parts not told apart; cable through the box: CLOSED.**
- Cell or filler bar: at each of a, b, c one long rectangle in green dashed outline, the only green on the plan (crops `s2_a.png`, `s2_bz.png`, `s2_cz.png`, masks `mask_b.png`, `mask_c.png`). At a and b it runs at 30 deg on the stated flank of the anchor block, inner end near r 174 and outer end at the screw-frame tube; at c it runs north-south at x about -62 to -30 from the anchor block to the plate edge at y -304. All four edges read green at a and b; at c the two long edges read green, the ends coincide with the black anchor-block line and the plate edge. In the pre-fix crop (`l4m/s2_b3.png`) the same envelope was a thin grey dashed band among others.
- Key: "cell or filler bar: green outline (carrier and seat beside it in grey)". A reader finds the cell in one step from the key. Carrier and seat: the mask shows thin grey dashed outlines at the bar's outer end and along its inner long edge, separate from the heavy black dashed anchor block, web, lift motor and mount. Carrier and seat are told apart from the black parts by colour and from each other by position along the bar; this meets the fix as written (cell distinguished; K8 cover (1) reason for outline instead of fill accepted).
- Box: the rectangle x 130 to 210, y -300 to -270 is empty: thin outline, dashed at its upper-left corner under the tie ring, no green inside or at its faces (crop `s2_box.png`). No cable strips anywhere on the plan; the green folded triangles at x about ±295 are gone. "cables in at its east face" is dropped from the key; the cable note states the text route and "Not drawn" lists "load-cell cables (text route, cable note)".

**s3_visual_gate_r14.md F1 residual (V7), seat c inner corner solid in the column c bore: CLOSED.**
- Between the hatched walls (crop `s3_bore.png`, 2x) the bore shows three horizontal edges at z_S about 1005, 973 and 954, all dashed wall to wall, and the leg below dashed. The vertical at u about -272 from z_S 954 to 973 is gone. No solid edge between the walls from z_S 881.5 to 1015.5.

## 2. New V7 / V8 findings on changed parts

None.
- S2 anchor blocks and carrier webs: heavy black dashed as the legend states ("anchor blocks and webs, load cells"); no part drawn as an outline-only functional seed. Nothing changed in the leaders.
- S2 note and key: legible at 100 percent, no overlaps; the part key load-cell line ends at x about 3495 of 3510, inside the frame (crop `s2_keyR.png`). Cable note lengths b 1.6, a 2.2, c 1.45 m read.
- S3 web c (section A-A, beyond): a rectangle right of the column inner wall under the cover, solid where clear, dashed across the coupling sleeve and across the grey-hatched NEMA 17 c (crop `s3_web.png`). Matches the hatch legend ("beyond the plane ... solid, dashed behind cut parts").
- S3 label "fixed anchor, / block 56": two lines, clear of other text; leader ends on the cover's outer top-right corner, outside fills, crossing no edge (crop `s3_anchor.png`).
- S3 inset c: anchor block square measures about 42 (x) by 56 (y) at 3.2 px/mm, centred on screw c; web strip at its -x side, carrier outline beside it (crop `s3_inset.png`). The dashed line over the web's left edge is as at the pre-fix inset (`l4m/s3_inset_c.png`), not new.

## 3. Verdict

**CONFIRMED.** S2 r16 F1 CLOSED; S3 r14 F1 residual CLOSED; no new V7 or V8 findings on the changed parts.

## Gameplan lines to change

none
