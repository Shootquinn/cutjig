# Step 1.5 (d) Designer inputs, second round (spawn A, P6j-des)

Sources: step1.5_engineer_draw_r1b.md (P6b), step1.5_designer_draw_r1_inputs.md (P6i-des), step1.5_software_engineer_draw_r1_inputs.md, step1.5_topologist_draw_r1_inputs.md, the wip PNGs. Dry runs ran on scratch copies of docs/sketches under D:\Unleashed Robotics\_scratch\cutjig\open15\p6jdes\ (dry: S6 and S3 arrow; dryC: S1 and S3; dryD: S2), with check_sketch.py --params (live) --overlay (copy). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp; the C: temp count stayed at 203. Crops and PNGs: ...\p6jdes\crops\. Full K4 issue lists of the live wip records: ...\p6jdes\k4_s1.txt to k4_s6.txt.

## Corrections to the brief

1. **The r1 PNG shows four leader crossings that K4 (b) does not report** (MEASURED, s6_legs.json): drill_bush_in_c crosses iris_bevel, support_box_c and pinion_c; load_stall_down crosses drill_head. leader_issues drops the leg of an unplaceable label before the crossing test. To The Software Engineer: an unplaceable label's fallback leg enters clause (b).
2. **callout_iris prints "NEMA 17".** Its key is pinion.iris_motor_class (fmt s), so the callout reads "...other developer (Quinn note 7) NEMA 17".
3. **The hanger stub meets no strut.** draw_callout starts the stub at (min u of the row ink, mid z of the ink). For the sloped strut 90_150 this point is (70, 724.34), and the strut is at u 152.5 at that z. The 210_270 stub has the same fault.
4. **frame_upper_c z_max cannot move to top_tie_z in this batch.** The S3 stack term member_top_c reads frame_upper_c z_max to place the top guide (offset -profile.height). Moving z_max moves jackscrew.top_guide_z. My P6i-des section 2 value is withdrawn.
5. **The placer and K4 (a) read the FancyArrowPatch head differently.** The placer anchored load_stall_down at (1.44, 241.66) in the arrowhead, and K4 (a) put that point 0.94 off the drawn part (MEASURED, dry try2). To The Software Engineer.
6. **Live tree.** My first S6 leg dump imported the live scripts, and Python wrote 4 .pyc files into docs/sketches/__pycache__. No other live file was written.

## 1 Values and rules per item

Tags: MEASURED (scratch run), DERIVED (hand), ASSUMED (new working value).

**1.1 drill_bush_in_c unplaceable (S6 K4 p).**
- Rule: drill_bush_in_c gets `label: null`. The bushings are named in the hatch legend. Rule for every material: when none of its drawn cut rows carries a label, the legend appends the rows' `legend_name` (or name) after the pattern. New spec field `legend_name: stub bushings` on the four bushing rows.
- Premise: hatch_legend_issues compares the drawn legend against the generator.
  - Z: S6 as dried.
  - B: the legend drawn without the tail fires.
- Why: the bushing wall is 2 mm. At 4.33 px/mm (1.2) that is 1.47 paper mm, so the wall midpoint is 0.74 paper mm from each line, under NP_OTHER_MM 0.75 (DERIVED). No anchor exists at this scale.
- Dry run (dry try3, MEASURED):
  - The S6 K4 drill_bush_in_c issues go to 0.
  - The legend reads "brass .. (lead-screw nut), bronze OO (stub bushings), PTFE oo (PTFE sleeve)".
  - K8 legend premise passes.
- A label on drill_stub_c was tried first and was unplaceable: 1484 candidates, end in hatch of the coupling and plates (MEASURED, try1).

**1.2 load_stall_down (p) on the drill axis.**
- Value: the arrow goes under the cutter face. z_rule becomes {z_min: tip - drill.reaction_arrow_length, z_max: tip}, with new overlay key `drill.reaction_arrow_length` 25 (ASSUMED, drafting). This applies in S3 and S6, because the row is X1-shared.
- S6 gets `label_anchor_frac: 0.4`, which puts the anchor on the shaft (Correction 5).
- The arrow now acts on the cutter face from outside. Before, it ran inside the head over the axis line.
- Premise: reaction_arrow_length < tip - crop.section_full bottom (30).
  - Z: 25.
  - B: 35 puts the tail below the crop.
- Dry run (MEASURED):
  - S6: K4 load_stall_down goes to 0 and X1 passes.
  - S3: the stall-down label passes. S3 K4 stays on the screw-c family (1.8).

**1.3 Callout rule without a floating stub.**
- Rule: a callout row draws one stub per leaders_to row. The stub starts at the point `stub_at` names on that row's drawn ink. The point is given as [u, z_A] expressions, or as {frac} along a two-point line row. The stub runs horizontal toward the row's `label_side` by profile.width. The placer's leader continues from the stub's free end. This works with the existing placer and needs no multi-leader alias.
- Values:
  - callout_iris: label_side left, stub_at back_cap [-drill.cap_od / 2, tip + drill.cap_top_above_tip - drill.cap_length / 2] = (-118, 1109.09 z_S). Its key becomes null (Correction 2).
  - callout_cutter_joint: leaders_to [drill_tube], label_side left, stub_at [-drill.tube_od / 2, tip + drill.head_length + 5] = (-76.2, 319.84 z_S). The stub ends 5 above the joint, 13.5 under the stabilizer ring.
  - callout_hanger: leaders_to [hanger_90_150], stub_at {frac: 0.5} = (152.5, 724.34). The text says six struts.
- Premise: the stub start lies within TOL_Z of the leaders_to row's drawn ink (ink_distance).
  - Z: the three callouts.
  - B: the hanger point moved 10 off the strut fires.
- Dry run (dry try3, MEASURED):
  - K4, K5, K9 pass.
  - The hanger leader and stub read as one horizontal line ending on the strut.
  - Code: draw_callout in s6_ring_gear.py (scratch copy ...\p6jdes\dry\s6_ring_gear.py).

**1.4 S6 view space (P6i-des 3.7, white band).**
- Values:
  - FIGURE_LAYOUTS["s6"] = section (0.04, 0.73, 0.78, 0.25), section_full (0.04, 0.04, 0.56, 0.62), inset_plan (0.70, 0.36, 0.26, 0.26).
  - spec crop.section u [-200, 340]. The -u half keeps the bevel ticks, race, flange and ring end.
  - rod `label_anchor_frac: 0.1`: anchor below the flange bore, inside the cap, left column.
- Close-up scale: 3.09 to 4.33 px/mm (DERIVED, 0.78 x 3000 / 540).
- Dry run (dry try5, MEASURED):
  - S6 K1 to K9, X1, SYM, SYM-P and RPT pass. K4 goes from 5 to 0.
  - S6-3 to S6-7 fail on stale certifiers only, as in P6b.
  - The white band is gone, and the rod leader no longer crosses the drive.

**1.5 N2 strut bands.** Withdrawn for r1. The struts stay node-to-node centrelines (K5SI as signed), and the figure note already says so. Dry run: K5 0, K8 0 (dry try5, MEASURED). The reader finding at 2.6 stands until the designed hanger.

**1.6 Hub in S1 and S3.**
- Rule: plane A-A (x = 0) cuts iris_pinion_c at theta 90. S3 therefore draws iris_pinion_c with sc.pinion_section_pieces, as S6 does (hub D30 to r 177.33, D12 bore). S1 projects pinions a and b with the hub piece from the same helper.
- No harness dry run in this pass. Held. The Engineer's dry run carries it under rule (h).

**1.7 Support-box far plate; carrier c screw head.**
- Far plate: the entry stays deferred with the foot bolts, owner The Designer, to the box detail. Dry run: K8 0 with the entry as is (MEASURED, try5).
- Carrier c screw head:
  - Value: ISO 7379 fitted shoulder screw, shoulder D8, M6 thread, head D13 x 5.5.
  - Drawn beyond at x -25: u -112.5 to -99.5, z_S 353.34 to 358.84 on the carrier top.
  - Clearance to node_block_270 (u -120) is 7.5 (DERIVED).
  - Hand dry run only. Held for the harness dry run.

**1.8 frame_upper_c z_max; S3 column and socket bore.**
- z_rule stays frame_upper.member_length_rail (Correction 4).
- S3 frame_upper_c becomes steel tube walls, as in S6:
  - section_u u -304 to -300 and -248 to -244, hatch steel, hatch_variant dropped, key frame_upper.member_wall;
  - label 'column c steel tube 60 x 60 x 4 on the rail top in the notch, length';
  - S3 inset frame_upper_a and _b texts read "steel tube 60 x 60 x 4".
- S3 back_cap socket-band piece: inner edge `drill.cap_plate_bore / 2` (70.5), as S6, with the key added. 69.85 is the inner-barrel surface, not the cap bore.
- Dry run (dryC, MEASURED):
  - S3 passes every check except K4.
  - K4 goes from 13 to 10, and n1 from 2 to 0. The left-column leaders cross two 4 mm walls, where they used to cross a solid hatched bar.
- The column above member_length_rail, to top_tie_z 1987.40 z_A, has no row. Held: a row column_top_c is needed, not dry-run.

**1.9 S1 column alternative and the S1 K4 family (150).**
- Signed: P6i-swe 1.3 as written (label_side column first, then the other; (n1) pre-filter). NP_SIDE True.
- S1 moves:
  - FIGSIZE["side_xz"] = (14, 30): scale 0.55 to 1.4 px/mm.
  - drill_bevel, iris_bevel and bore_ceiling get `label: null` in S1. S6 section C-C labels the bevels. The bore ceiling line is the back-cap underside, and both of its ends are vertices of the tube, cap and keep-out.
  - screw_a gets `label_side: left`. This stands in for the column alternative on the one n1 row.
- Dry run (dryC try5, MEASURED):
  - S1 K4 goes from 150 to 42. n1, n2-on-bevels, o2 and bore_ceiling go to 0. Other S1 checks pass.
  - Left: ring 24 and guide_b 16 (collinear and n3: horizontal leaders inside stacked plate, lobe, ear and box edges in the top band), and stabilizer_ring 2 (i1).
  - Move for ring and guide_b: angled candidates (LEADER_ANGLES) in the side placer, as in the plan placer. Owner: The Software Engineer.
  - With FIGSIZE alone, K4 went to 158 (MEASURED, try1).

**1.10 S2 K4 (37).**
- Moves:
  - FIGSIZE["plan_xy"] = (13, 13). Keep-out r 86.2 and cutter r 88.9 are 2.7 apart: 0.63 paper mm at 10 x 10, 0.82 at 13 x 13 (DERIVED).
  - drill_bevel and iris_bevel get `label: null` in S2. Their heel circles coincide with the flange OD (p 0.00).
- Dry run (dryD, MEASURED): S2 K4 goes from 37 to 26 (figsize) and then to 17 (labels).
- Left, by family:
  - Coincident outlines (slot_line_c on base frame and plate; frame_upper_b and _c on the tie posts; descent_stop on its post: p 0.00). Move: anchor inside the row's own outline at its footprint centroid (ASME dot), premise centroid ≥ NP_OTHER_MM from every other line. Not dry-run; needs a placer anchor source (Software Engineer).
  - Hidden base-frame lines under stabilizer_ring and keepout (p 0.12, 0.37).
  - Text: descent_stop over "y (mm)", drill_head leader through the base_plate text.

**1.11 S4 K4 (22), nested family.**
- collet, collet_105, slits, collar, washer and core_seat lie between the core and the holder/receiver. Every near-half anchor fails end-in-hatch, and every far-half anchor fails (n1) (unplaceable tables, MEASURED).
- Move: a bore column. These labels stack inside the core outline (white, u -45 to -5 at z 105 to 170 in carrier) and reach their part on the same half with no u = 0 crossing. Premise: each text box ≥ one line from every drawn line, leader on its own half.
- Not dry-run: placer column. Owner: The Software Engineer. S4 stays at 22.

## 2 What a reader cannot read (wip PNGs, live r1 / r11 / r12 / r10 / r3)

1. S6: four leader pairs cross (Correction 1). The fallback leaders of drill_bush_in_c and load_stall_down cut across the drive and head labels.
2. S6: the stall-down arrow runs inside the head, over the axis line, with its tail at the tip. It reads as a force inside the cutter (1.2).
3. S6: the hanger stub floats in the bore at u 10 to 70 (Correction 3). The iris callout prints NEMA 17 (Correction 2).
4. S6: a white band of about 0.25 of the figure height lies between the close-up and the lower Axes. The close-up is at 3.09 px/mm (1.4).
5. S6: the rod leader runs diagonally across the ring, support box and motor (1.4).
6. S6: the bottom end of strut 90_150 lands on the outer-barrel wall at u 70, because node block 150 is not in section_full. The strut reads as fixed to the barrel.
7. S6: the major gridlines (z 1150, 1200, 1250) run through the parts in a grey near the leader grey. The support-box leader runs 5 mm above the z 1200 gridline, and a reader cannot tell leader from grid. No value set (K3 grid, renderer co-owners).
8. S1: the machine fills about 10 percent of the figure at 0.55 px/mm. Seven leaders converge into about 110 px at the top end. The one-line footnote sets the figure width (3692 px) and leaves the right half empty. The screw_a leader crosses the drill axis.
9. S2: keep-out and cutter-OD circles are 4.3 px apart, and four circles coincide at r 168. A reader cannot tell which line a leader names. The descent-stop label sits on "y (mm)". The F6 label is 900 px long.
10. S3: member c is a solid 30-6060 bar with extrusion hatch, and the inset reads "screw frame 30-6060 r 274" (stale against Design Note 37). Motor bodies are dark-hatched grey here and plain grey in S6. The compression and fixed-anchor leaders cross the whole drill from the right column.
11. S4: the collet, PTFE washer, slits and core-stop leaders cross the drill axis to the -u half. The collet and core-stop leaders run nearly parallel into the same corner.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i and P6b lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Designer inputs, second round (research/sean/cr_scratch/step1.5_designer_draw_r1b_inputs.md): S6 K4 5 to 0 in a scratch dry run (bushings named in the generated hatch legend, label null; stall-down arrow under the cutter face, new key drill.reaction_arrow_length 25, S3 and S6; callout stubs from a stub_at point on the target ink; layout section 0.78 wide with crop u -200 to 340, 4.33 px/mm; callout_iris key null). N2 bands withdrawn for r1. frame_upper_c z_max stays member_length_rail (S3 top-guide stack term); S3 member c steel-tube walls and socket bore drill.cap_plate_bore / 2 (S3 K4 13 to 10). Column alternative signed; S1 side_xz figsize 14 x 30 and three S1 labels moved to S6 (S1 K4 150 to 42); S2 plan figsize 13 x 13 and two labels (37 to 17). Held without dry run: hub in S1 and S3, carrier c screw head D13 x 5.5, column_top_c row, S4 bore column, plan centroid anchor. K4 (b) skips unplaceable legs (four crossings in r1 unreported).
```
