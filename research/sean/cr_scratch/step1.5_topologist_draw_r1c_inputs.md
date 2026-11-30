# Step 1.5 (d) Topologist inputs, third round (P6k-top)

Sources: step1.5_engineer_draw_r1.md, step1.5_engineer_draw_r1c.md, step1.5_topologist_draw_r1_inputs.md, step1.5_topologist_draw_r1b_inputs.md, gameplan detail 1.5, Design Notes 36, 37, wip/s6_ring_gear_r1.png. Scratch copy D:\Unleashed Robotics\_scratch\cutjig\open15\p6ktop\tree: docs/sketches at the P6c hashes (sketch_common 4c1407beaba1, s6_spec 0fb176b3f6ad, check_sketch 7ebb8d9cee92, checks_s6 0db91e805939, s6_ring_gear ab1ffb6b2e0d; MEASURED), no PNGs. Amended copy ...\p6ktop\tree_am (sketch_common with the item 1 edits only). Driver ...\p6ktop\plant.py: one S6 build per plant, then the k3 clause (as step15e _k3crop), K6, K7, K8; logs ...\p6ktop\logs\<plant>.log. TMP, TEMP, MPLCONFIGDIR under D:/Unleashed Robotics/_scratch/cutjig/tmp; PYTHONDONTWRITEBYTECODE=1; no tmp* entry on C: this session (MEASURED). No live file edited. Live S6 Z on the copy: k3 0, K6 0, K7 0, K8 0 (MEASURED, none.log).

## Corrections to the brief

1. **The visible-crop form of R-CV rule 2 passes artists drawn above the crop.** The landed premise is clip_on and no clip path. It does not test that the clip box is the Axes box. The 11 above-crop artists in section_full (screw_c, frame_upper_c, guide_c, stop_sleeve_c, bracket_guide_c) re-clipped to the figure box: k3 0, K6, K7, K8 0. The PNG shows the screw and column run above section_full through the close-up to the figure top (MEASURED, rcv_clipbox.log, rcv_clipbox.png). Item 1.
2. **The landed form reads the Axes top before the draw.** With section_full set to adjustable 'datalim', the view is 214.84 to 1273.34 before the draw and 179.45 to 1308.73 after it (35.39 above the crop). On the undrawn figure k3 gives 0 (MEASURED, rcv_datalim.log, rcv_datalim_nodraw.log). Item 1.
3. **TP-P6j-2 was K6's existing test.** I ran K7 and K8 only in r1b. The Engineer's Correction 5 stands, and the NOTE is withdrawn as a new lint (item 5).

## 1 R-CV rule 2, visible-crop form: amended (FIX TP-P6k-1)

Rule as amended: k3 runs on every declared section Axes. The first Axes keeps the data form. On any other Axes, an artist that reaches above the crop passes when:
- (v1) the Axes view top is at or below crop + TOL_Z, read after `ax.apply_aspect()` (the view as drawn);
- (v2) the artist has clip_on, and its clip box equals the Axes box (`ax.bbox` extents) within 0.5 px.

A clip path does not void (v2). matplotlib clips to the clip box and the clip path together (Artist._set_gc_clip; DECLARED, matplotlib 3.11.2 source). On a (v2) failure the reason reads "clip box is not the Axes box". Today it reads "clipped to a path".

Premise: the pixels of section_full above the crop are empty when the drawn view ends at the crop and every artist is cut at that view's box.

Dry run (tree_am; MEASURED):

| Control | Plant | Landed (tree) | Amended (tree_am) |
|---|---|---|---|
| RCV2-Z (live) | none | 0 | 0 |
| RCV2-B (Engineer's form, top raised) | section_full top + 50 | 5 (top 1323.34) | 5 |
| RCV2-B2 (v2) | the 11 above-crop artists clipped to the figure box | **0** | 5 |
| RCV2-B3 (v1) | section_full adjustable 'datalim', checked undrawn | **0** | 5 (top 1308.73) |
| RCV2-Z2 (v2, clip path) | renderer-style clip path in data on the 11 artists, Axes clip box kept | 5 (false fire) | 0 |

Pre-change scope (CROPK3_MAIN_ONLY True) with top + 50: 0 (MEASURED, rcv_top_off.log). The landed form is not signed. I sign the amended form once RCV2-B2 and B3 are red on the landed code (as above) and green on the amended code.

## 2 Rollers a, b to the barrel, C rolling with sym_of: signed

The landing matches my r1b text with one difference. (s1) asks that the two thetas be different indices of one key list. It does not ask that each be its row's own index (a 1, b 0, c 2). Accepted: the premise (the distance to a body of revolution about the axis depends on R only) holds at any theta. My "own index" clause bound nothing. The K8 azimuth sense rows place each roller.

Plant (MEASURED, symof_zrule.log): roller_b z_rule + 1. K7 1, "roller_b|drill_tube C sym_of roller_c: (s1) z_rule differs from roller_c"; K6, K8 0.

## 3 hanger|ring and stabilizer_ring|hanger, F g_min 0: signed

14 entries F, g_min 0 in s6_spec (MEASURED, grep). Plant (MEASURED, nf_top.log): hanger_90_150 bottom 25 lower (z_rule z_min and ends.bottom), 5 into the stabilizer ring. K7 17, including "hanger_90_150|stabilizer_ring F: plan distance 0.000, overlap 4259.043 mm2, z gap -5.000, state overlap" in the inset. Also fired: node_block_150|hanger_90_150 C interference 599.510 mm2 and roller_carrier_a G. Under N the pair is silent (r1b NF-B, Engineer NF-B with the pairs N: 0).

## 4 TP-P6j-1, no plan relief between two true-section rows: signed

The landing (`cut_pair`: section_true, or section_class cut in a section view, refused at the three assess_pair call sites) matches my text. Plant (MEASURED, cutc_iris.log, cutc_iris_off.log): iris_pinion_c hub_to + 1. K7 1, "iris_bush_in_c|iris_pinion_c C: distance 0.000, overlap 10.000 mm2, state overlap". With CUTC_OFF True, K7 0. K8 4 in both runs (projected_x, projected_extent by 1.00).

## 5 TP-P6j-2, drawn z hull against z_rule: closed as K6

Plant (MEASURED, zhull_coupling.log): drill_coupling_c z_rule + 1, section_u unmoved. K6 1, "drill_coupling_c: drawn z [1128.84, 1153.84] vs stack [1129.84, 1154.84] z_S, off 1.00" (section); K7, K8 0. The ZHULL-Z and ZHULL-B registration stands. No new lint.

## What the Engineer applies

| Item | Harness | Controls |
|---|---|---|
| 1 | cropped_entry_issues: `ax.apply_aspect()` before reading the top of every non-first section Axes; relief condition `a.get_clip_on() and clip box extents == ax.bbox extents (0.5 px)` in place of `get_clip_path() is None`; the "why" text for a (v2) failure | RCV2-B2 (figure clip box, 5), RCV2-B3 (datalim undrawn, 5), RCV2-Z2 (clip path with Axes box, clean); each B red on the P6c code (0, as table 1) |
| 2 to 5 | none | none |

Expected after item 1: S6 k3 0 on the live drawing (MEASURED on tree_am, am_none.log).

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i, P6b, P6j and P6c lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Topologist inputs r1c (research/sean/cr_scratch/step1.5_topologist_draw_r1c_inputs.md): R-CV rule 2 visible-crop form not signed as landed: artists clipped to the figure box pass (11 artists drawn above section_full, k3 0) and the Axes top is read before the draw (datalim view top 1308.73, k3 0); FIX TP-P6k-1: view top read after apply_aspect, clip box equal to the Axes box (a clip path does not void it); RCV2-B2, B3 red on the P6c code, 5 each on the amended copy, RCV2-Z2 clean. Signed with one plant each: sym_of rollers (roller_b z_rule + 1, (s1) fires; own-index clause dropped), hanger pairs F (strut 5 into the stabilizer ring, overlap 4259.043 mm2), TP-P6j-1 (iris hub + 1, 10.000 mm2; CUTC_OFF 0); TP-P6j-2 closed as K6 (coupling + 1, off 1.00).
```
