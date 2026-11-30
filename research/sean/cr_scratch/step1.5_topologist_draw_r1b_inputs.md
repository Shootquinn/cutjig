# Step 1.5 (d) Topologist inputs, second round (P6j-top)

Sources: step1.5_engineer_draw_r1.md, step1.5_engineer_draw_r1b.md, step1.5_topologist_draw_r1_inputs.md, gameplan detail 1.5, Design Notes 36, 37, wip/s6_ring_gear_r1.png, docs/sketches at the P6b hashes (s6_spec 2587dd6b3506, sketch_common ec118657e3ec, s6_ring_gear 825f64114a81, check_stack 99175f1e4777, checks_s6 451d6e66a1b3; MEASURED). Scratch copy D:\Unleashed Robotics\_scratch\cutjig\open15\p6jtop\tree (docs/sketches without PNGs, wip JSON). Drivers plant.py, lintz.py; logs ...\p6jtop\logs\. Each run builds S6 (or S1, S3, S4) from the copy with live params.yaml and runs K7 and K8 only. TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp. No live file edited.

## Corrections to the brief

1. **The K7 zero on the hub thrust face holds on the spec placement only.** Hub end planted 1 into the bushing flange (vertices.hub_to + 1): drawn overlap 10.000 mm2, K7 pass. The pair is passed as plan-contact on the radial footprints from `place` (r_out = r_heel + hub_length), which the plant does not move (MEASURED, logs/rct_hub.log, rct_hub_dump.log). K8 projected_extent catches the outward case (by 1.00). The inward case (hub_to - 1) fails K7 F 1.000 (MEASURED). Item 3.
2. **Declaring a pair N passes it by construction.** `_assess_pair` and `_plan_judge` return pass, state "nested (declared)", for every N pair, with no measure (sketch_common l.2431, l.2490). N on roller a, b to the barrel asserts a nest that does not exist and removes the contact from every check. My first-round R-HN rules 1 and 2 used N the same way for hanger|ring and stabilizer_ring|hanger (14 entries). Item 2 corrects them.
3. **Two first-round rules have no B on the tree.** R-HUB cross-view lint and R-CV rule 2 (cropped per section Axes) are not written (P6b section 7). The K7 and K8 zeros say nothing about those two classes.

## 1 Roller a, b to the barrel (P6b Correction 8)

Ruling: N refused. The pair is C, kind rolling, certified from roller c by symmetry.

Value per row (roller_a, roller_b):
`{id: drill_tube, class: C, g_min: 0, kind: rolling, sym_of: roller_c, source: 'rolling contact on the barrel OD r 76.2, by symmetry from roller_c (R-HN rule 3 sym_of)'}`

Rule (amends R-HN rule 3): a C pair a|b whose rows share no Axes passes the converse when the entry names `sym_of: ref` and:
- (s1) a and ref are equal in z_rule and place with the angle index swapped, and each theta names its own index of stabilizer.roller_angle (a 1, b 0, c 2);
- (s2) b is a body of revolution on the pattern axis (axis Z, place r_in 0, theta 0, footprint round);
- (s3) ref|b is declared C of the same kind, and ref and b share an Axes (K7 judges it there).

Premise: the distance from a roller at (R, theta) to a body of revolution about the same axis depends on R only, so one judged instance certifies the set. drill_tube|roller_c is judged in section_full: C, d 0.000, area 0.000 (MEASURED, wip/s6_checks_r1.json).

Dry run (scratch patch of c_pair_axes_issues; K7 / K8 issues, MEASURED):

| Case | Plant | K7 | K8 |
|---|---|---|---|
| live (N) | none | 0 | 0 |
| Z | both pairs C with sym_of | 0 | 0 |
| B1 | sym_of removed | 2 (share no Axes) | 0 |
| B2 (s1) | roller_a place r_in + 1 | 5 ((s1) 1; roller_a\|stabilizer_ring G 2.724, 4 poses) | 0 |
| B3 (s3) | sym_of roller_carrier_c | 3 ((s1) z_rule, place; (s3) not C rolling) | 0 |
| B4 (s2) | drill_tube place r_in 1 | 2 ((s2)) | 0 |

The barrel is not added to the inset. The 0.012 mm2 circumscribed n-gon artefact (P6b) does not arise.

## 2 Non-contact pairs are F, not N (supersedes R-HN rules 1, 2 wording)

Rule: a pair declared to have no contact is F (judged), never N. N stays for a true nest only. hanger_*|ring and stabilizer_ring|hanger_* (14 entries in s6_spec) become F, g_min 0.
- Z: the 14 as F: K7 0, K8 0; section_full tests 67 to 72, inset tests 967 to 991 (MEASURED, logs/nf.log).
- B: strut 210_270 bottom 25 lower (5 into the stabilizer ring). With F: K7 20, of which 8 are stabilizer_ring|hanger_210_270 overlap 4259.04 mm2. With N: K7 12, and the ring pair is silent (MEASURED, logs/nf_B.log, nN_B.log).

## 3 Spot check of the S6 K7 0 and K8 0, one plant per family

Live S6 Z on the copy: K7 0, K8 0 (MEASURED, logs/none.log).

| Family (rule) | Plant | K7 | K8 | Verdict |
|---|---|---|---|---|
| bores, couplings (R-SP) | coupling hub 1 not split at the stub bore | 1 (overlap 120.000) | 0 | holds |
| hub thrust face (R-CT) | hub_to + 1 | **0** | 4 (projected_x, projected_extent 1.00) | K7 blind; caught by K8 (Correction 1) |
| hub thrust face (R-CT) | hub_to - 1 | 1 (F 1.000) | 2 | holds |
| race inserts (R-CT G 3) | arc_insert 1 lower | 1 (hull 2.910) | 0 | holds |
| hanger converse (R-HN 3) | hanger_90_30 C to drill_tube | 1 (share no Axes) | 0 | holds |
| hanger nodes (R-HN 2) | node_block_270 z_rule + 1 | 24 (inset) | 0 | holds; section_full silent (item 5) |
| roller pockets (R-PK) | slot half-width - 3 | 16 (G 0.41) | 0 | holds |
| converse rows (R-CV 1) | roller_carrier_a out of section_full | 0 | 1 (convention 4 converse) | holds |
| pattern (R-PT) | flange-bolt phase 15 | 0 | 1 (q2, q3) | holds |
| projected_x (R-HUB) | hub not drawn (hub_to = r_heel) | 1 | 6 | holds |
| stand-in struts (R-ST) | 210_150 drawn in section_full | 0 | 1 (convention 4) | holds |

The K7 0 and K8 0 hold for eight families. The thrust face holds in one direction (item 4).

## 4 TP-P6j-1 (FIX). No plan relief between two true-section rows

Rule: in a side or section Axes, the plan-contact and plan-gap reliefs of assess_pair are refused when both rows are true sections there (section_class cut, or section_true). The pair is judged on the drawn pieces only.

Premise: the relief exists because two parts at different depths overlap in projection. Two pieces cut by the same plane lie in that plane, so a drawn overlap is a 3D overlap (the TP1.1-3 class). Scope: SIDE_VIEWS (S1 side_xz section_true rows, S3, S4, S6 section_yz Axes), declared and undeclared pairs.

Dry run (scratch wrap of plan_gap_fn and plan_contact_fn, MEASURED):
- Z: S1 1375 tests, S3 356 + 39, S4 55, S6 69 + 67 + 967, all clean (logs/cc2_*.log).
- B: hub_to + 1 gives drill_bush_in_c|pinion_c C overlap 10.000 mm2, state overlap (logs/cc2_s6_rct_hub.log). The same plant passes on the live harness.

## 5 TP-P6j-2 (NOTE). Drawn z hull of a cut row against its z_rule

The inset K7 reads z_rule bands. section_u repeats those expressions without reading them, and K8 projected_extent tests x only. node_block_270 z_rule + 1 fires 24 in the inset, while section_full stays C 0.000 on the unmoved section_u (MEASURED, logs/rhn_block_dump.log).

Proposed lint: every cut row's drawn z hull in a section Axes equals its z_rule band within TOL_C.
- Z: S6 43, S3 36, S4 19 row-Axes, 0 differ (MEASURED, logs/lintz_*.log; plan Axes excluded).
- B: the same plant fires once in section_full (logs/lintz_s6_plant.log).

This is a NOTE because each Axes already judges its own geometry. To the Engineer for the next harness pass.

## What the Engineer applies

| Item | Spec | Harness | Controls (Z, B red on pre-change or by deletion) |
|---|---|---|---|
| 1 | roller_a, roller_b drill_tube entry C rolling sym_of roller_c | c_pair_axes_issues admits sym_of on (s1) to (s3) | SYMOF-Z; B1 to B4 as table 1 |
| 2 | 14 hanger\|ring, stabilizer_ring\|hanger entries N to F | none | NF-Z; NF-B (strut 5 into the ring, 8 firings) |
| 4 | none | refuse plan relief for true-section pairs in SIDE_VIEWS | CUTC-Z (S1, S3, S4, S6 clean); CUTC-B (hub_to + 1) |
| 5 | none | z-hull lint (NOTE) | ZHULL-Z, ZHULL-B when written |
| 3 | none | R-HUB cross-view lint, R-CV rule 2 (still returned) | their Bs before M1 |

Expected S6 r1: K7 0, K8 0 after items 1, 2, 4 (MEASURED on the copy with each change alone; the combined run is the Engineer's).

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i, P6b lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Topologist inputs r1b (research/sean/cr_scratch/step1.5_topologist_draw_r1b_inputs.md): rollers a, b to the barrel stay C rolling with sym_of roller_c (same place and z_rule under the angle swap, barrel a body of revolution, roller c judged in section_full); N refused (N passes by construction); hanger|ring and stabilizer_ring|hanger N to F (14). Spot check, one plant per family: S6 K7 0 and K8 0 hold, except the pinion hub planted 1 into the bushing flange passes K7 (plan-contact relief on the spec placement; K8 projected_extent catches it). FIX TP-P6j-1: no plan relief between two true-section rows in a side or section Axes (Z clean on S1, S3, S4, S6; B 10.000 mm2). NOTE TP-P6j-2: drawn z hull equals z_rule for cut rows (Z 0 of 98 row-Axes).
```
