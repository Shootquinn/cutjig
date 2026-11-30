# Step 1.5 (d) Designer inputs, third round (spawn A, P6k-des)

Sources: step1.5_engineer_draw_r1c.md (P6c), my r1 and r1b inputs, the wip PNGs. Dry runs on a scratch copy of the live tree (docs/sketches as at 16:30, wip and PNGs excluded) under D:\Unleashed Robotics\_scratch\cutjig\open15\p6kdes\ (live\, trees\s1e*, s2e*, s3e*), check_sketch.py --params params.yaml --overlay (copy), every issue listed (p6kdes\dbg.py); K4-only loops through p6kdes\k4only.py. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1 and python -B. No live file written. Logs: p6kdes\logs\.

## Corrections to the brief

1. **S4 rose from 22 to 30 on K4 (b) alone.** S4 with `K4B_SKIP_UNPL = True` gives 22; live gives 30, the 8 added being crossings of unplaceable fallback legs (P6c 2.5) (MEASURED, logs\s4_skip.txt, s4_k4.txt). No S4 drawing changed.
2. **S2 drill_tube and screw_b are placeable.** With the judge budget off both place (drill_tube on the left column) and only frame_upper_c stays unplaceable (MEASURED, logs\tab_s2_nb.txt). At budget 64 the left-column candidates of drill_tube are never judged.
3. **S3 runs at 1.58 px/mm** (section_yz 20 x 30, height-limited), not 2.45. Rule (l) D is then 7.60 mm; the free gap between the anchor-block top (1065.50 z_S) and the nut bottom (1076.34) is 10.84 mm, under 2 D, so no leader reaches the T arrows (MEASURED, kx.py).
4. **The four S3 label_anchor_frac values were set for the Tr12x3 geometry** (comments cite z_S 391, 353, 1220, 404). On r10 none of the four frac anchors is taken, and each fires the K4 anchor record (nut_c, anchor_c, guide_c, load_comp_c).
5. **The S1 pinion trapezoid is the footprint box projected** (x -170.07 to -102.77 at theta 210, includes the tangential half-width and the hub length). The true heel silhouette ends at |x| 162.71 (DERIVED).

## 1 Per sketch: value or rule, dry run, Engineer applies

Counts: K4 issues from check_sketch on the scratch tree (MEASURED).

**S1 r11 (20 to 0).**
- Rule: in S1 a row's label is null when (a) no S1 leader passes the K4 rules at the saved scale and (b) S3, S2 or S6 names the row. ring (S3 "ring above tip", same key ring.position_above_tip; delete its label_anchor_frac 0.5) and guide_b (S3 guide_c names the top guide).
- stabilizer_ring keeps its label; at start it needs NP_BUDGET 128. Budget is the Software Engineer's value. If declined: label null (S3 and S6 carry stabilizer.position_above_tip).
- Dry run: ring null 20 to 12; + guide_b null 12 to 2 (stabilizer_ring at start, budget stop); + NP_BUDGET 128: 0, full S1 19/19 (logs\full_s1e2b.log); + stabilizer null instead of the budget: 0, 19/19 (full_s1e4.log). S6 with NP_BUDGET 128: K4 0, the other results as P6c (full_s6b128.log). S2 with 128: 18/18.
- Premise of (a): the unplaceable record at NP_BUDGET 10^6 lists every candidate failing (ring 2806 candidates, guide_b 1036 at load and park, logs\tab_s1_nb.txt).

**S2 r12 (5 to 0).**
- drill_tube: `label_side: left`, delete `label_theta: 340`.
- frame_upper_c: `label: null`, delete `label_anchor: centroid`. Every plan edge of the member coincides with tie_post_c; the centroid (0, -274) fails rule (l) on gridline y -280 horizontally and K4 n2 on base_frame and base_slots vertices at all six angles (MEASURED). S3 names column c with the same key, frame_upper.member_length_rail.
- base_plate: `label_theta: 12` (was 5): the screw_b leader no longer runs through the base-plate text (i1).
- Dry run: 5 to 1 (i1) with the first two; 0 with base_plate 12 (also 0 at 355). Full S2 18/18 (logs\full_s2e3b.log).

**S3 r10 (13 to 0).**
- drill_bevel, iris_bevel: `label: null` (S6 section C-C names both; as S1 and S2 in P6c).
- Delete label_anchor_frac on nut_c, anchor_c, guide_c, load_comp_c (Correction 4). The placer judge covers the gridline and edge concerns those values were set for.
- Layout: `FIGSIZE_SKETCH["s3"] = {"section_yz": (20, 44)}`, and s3_jackscrew_section.py calls `setup_figure(..., layout=spec["sketch"])`. Scale 2.315 px/mm, D 5.18 mm.
- Premise (new, own Z and B): S3 section px/mm >= 2 COLLINEAR_PX_MIN / (nut bottom - anchor-block top) at every pose, i.e. 24 / 10.84 = 2.214. Z: 2.315 at 20 x 44. B: 20 x 30 (1.579) fires. Lint in K3, reading the stack at each pose.
- Dry run: 13 to 7 (bevels), to 3 (fracs; load_tension_c left), 0 with the figsize. 20 x 38 leaves 3; 20 x 42 gives 0 at 2.210, under the premise, so 44. Full S3 16/16 with SYM and SYM-P; S3-3 passes (logs\full_s3e9.log). The T leader enters the gap from below left (crops\s3e9_cluster.png).

**S4 r3 (30): no Designer anchor reaches 0.** Every nested-family candidate fails end-in-hatch on the near half and (n1) on the far half (as r1b). The bore column stays with the Software Engineer (p6kswe). Designer values for it:
- Members: collet or collet_105, the slits sub-label, collar, washer, core_seat, in both figures.
- Text left-aligned at u -47 (3 mm inside the core outline at u -50), stacked in z 105 to 170. In the carrier figure that band is empty inside the core; the -X wing outline starts at z 173.
- Leaders start at the text left edge and end on the -u half. No leader crosses u = 0; the text may.
- Fit (MEASURED, s4fit.py at 8.08 px/mm): widths 11.1, 26.7, 49.0, 15.5, 46.1 mm; line 1.87 mm. Five lines need 14 mm of the 65 mm band. The widest, 49.0, ends at u +2.0.
- Premise: each text box is at least one text line from every drawn line. Leader on its own half.
- Not dry-run to K4: the column needs placer code.

## 2 Returned items

**S1 hub.**
- Rule: no hub piece in S1. The S1 pinions stay the footprint box (Correction 5). At theta 210 and 330 the projected hub, |x| <= 177.33 cos 30 + 15 sin 30 = 161.07 and |z| <= 15, lies inside the heel silhouette, |x| <= 168.83 cos 30 + 33.0 sin 30 = 162.71 and |z| <= 33.0. The same holds for the iris pinions.
- Premise check (pinion rows of a side_xz view): r_hub |cos t| + hub_d/2 |sin t| <= r_heel |cos t| + OD/2 |sin t| and hub_d <= OD. Z: 161.07 <= 162.71. B: pinion.hub_d 40 gives 163.57 and fires (DERIVED, p6kdes, values from the overlay).
- The R-HUB lint keeps S1 out of scope: S1 pinion rows carry no vertices.hub_h.
- Shape text, S1 pinion_a, pinion_b, iris_pinion_a and iris_pinion_b: append "; hub D30 hidden inside the heel silhouette in this view".

**column_top_c: withdrawn.** tie_post_c is that row: the column above the top-guide arm to the box ring underside. S2 plan and the S6 inset draw it. S3's not_drawn entry "steel-tube column tops and tie plate" (omit cropped) already lists tie_post_c. Dry run: S3 K8 and K9 pass with the entry as is (full_s3e9.log).

**S3 callout scope** (the orchestrator's ruling stands: harness no-own-artist form, stub_at offered first).
- Rule: a callout row either draws no own artist (S6 form) or draws own Line2D leaders, each with one end on a leaders_to row's ink (within TOL_Z) or inside a closed piece of it (S3 form: hold_callout stub, sync_callout dotted leaders). S3 keeps its accepted form.
- Lint: K4, alongside callout_leg_issues.
- Dry run (p6kdes\owncall.py on the S3 drawing):
  - Z: 4 lines, 0 issues. The hold stub starts on screw_c at (-198, 1480.5); the sync leaders end inside liftmotor_a, b and c.
  - B1: hold stub +10 in u fires 1.
  - B2: sync leaders cut to 0.8 of their length fire 3.

## 3 Engineer applies

1. s1_spec: ring label null and its label_anchor_frac deleted; guide_b label null and its label_anchor_frac deleted. stabilizer_ring: NP_BUDGET 128 (Software Engineer to sign); else label null. Shape text per section 2.
2. s2_spec: drill_tube label_side left, label_theta deleted; frame_upper_c label null, label_anchor deleted; base_plate label_theta 12.
3. s3_spec: drill_bevel and iris_bevel label null; four label_anchor_frac lines deleted. sketch_common FIGSIZE_SKETCH s3 section_yz (20, 44); s3 script layout argument; the K3 scale premise lint with Z and B.
4. The own-artist callout lint with Z, B1 and B2.
5. Re-run S1, S2 and S3 in the live tree, plus the controls the edits touch: K3, K4, BUDGET, PLC, CALL, and every fixture drawn at S1 or S3 scale. This pass ran no control.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i, P6b, P6j and P6c lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Designer inputs, third round (research/sean/cr_scratch/step1.5_designer_draw_r1c_inputs.md): scratch dry runs to K4 0 on S1 (ring and guide_b labels null, named in S3; stabilizer_ring needs NP_BUDGET 128, else null; 19/19), S2 (drill_tube left column, frame_upper_c label null, base_plate label_theta 12; 18/18) and S3 (bevel labels null, four Tr12x3-era label_anchor_frac values deleted, section_yz figsize 20 x 44 with a scale premise of 2.214 px/mm from the 10.84 mm anchor-to-nut gap; 16/16). S4 30 = 22 + 8 unplaceable-leg crossings; bore column values given (u -47, z 105 to 170, widest text 49.0 mm), placer code with the Software Engineer. S1 hub: not drawn, hidden inside the heel silhouette (161.07 against 162.71, premise with Z and B). column_top_c withdrawn (tie_post_c). S3 callouts keep the own-artist form under a lint (own leader ends on target ink; Z 0, B1 1, B2 3).
```
