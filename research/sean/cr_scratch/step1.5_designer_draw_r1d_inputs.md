# Step 1.5 (d) Designer inputs, fourth round (spawn A, P6l-des): S4 K4 nested family

Sources: step1.5_engineer_draw_r1d.md (P6d) section 3, my r1, r1b, r1c inputs, wip s4_base_section_r3.png. Dry runs on a scratch copy of docs/sketches (wip, PNGs excluded) at D:\Unleashed Robotics\_scratch\cutjig\open15\p6ldes\tree, through p6ldes\dbg.py (check_sketch, every issue listed, live params.yaml). TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, python -B. No live file written. Logs p6ldes\logs\; patch p6ldes\detail_d.patch (sketch_common.py, s4_spec.yaml, s4_base_section.py against live).

## Corrections to the brief

1. **No layout alone reaches K4 0.** collar is one_body with holder, core_seat one_body with collet. Every edge of each is on the group outline (`holder:outline`, `collet:outline`), so every anchor fires (p) at 0.00 mm against "another row" (MEASURED: 284 and 41 candidate firings, logs\tab_d1.log). A harness rule is needed (item 3).
2. **The slits sub-label anchors on the -u line** (`"on": "-u"`). A +u-side layout cannot place it (280 candidates, all (n1) pre-filter, tab_d1.log).
3. **The washer has one free face:** its +u face through the 0.80 mm slot (relief top to plate underside, nut.washer_pocket_depth). Every other face is shared with holder or wingnut.
4. The Software Engineer's step1.5_software_engineer_draw_r1d_inputs.md did not exist when this file was written. Items 2, 3, 4 and 7 are harness rules for its sign-off.

## Counts (MEASURED, S4 K4, both figures)

| Run | K4 | Log |
|---|---|---|
| Scratch baseline (live copy) | 30 | base_s4.log |
| Detail D only (item 1) | 15 (section 1, detail 14) | d1_s4.log |
| Items 1 to 7, liner in detail | 1 (o2, slits leader over liner hatch) | d4_s4.log |
| Items 1 to 8 (Z) | **0**; S4 14/14 | Z.log |

Same harness on S1 r11, S2 r12, S3 r10: all pass; S6 r1: S6-3 to S6-7 stale certifiers only, as P6d (oth_s*.log). Detail D 38.893 px/mm, main 9.692 px/mm (was 8.08) (MEASURED, pxmm.py). C:\...\Temp 208 entries, as at P6d.

## Items: value or rule, dry run, Engineer applies

**1. Detail D (layout).**
- s4_spec `insets: [{id: detail_d, view: section_yz, extent: {x: [44, 100], y: [96, 224]}, title "detail D: +u side of the nested base parts (bore side open: carrier, core and liner in the main Axes)"}]`.
- `axes: [detail_d, section]` (label home detail D) on collet, core_seat, collet_105, core_seat_105, collar, washer. `axes: [section, detail_d]` on receiver, holder, wingnut. carrier, core_100 and liner stay in section only: the bore side of the nest is open white.
- sketch_common: `FIGSIZE_SKETCH["s4"] = {"section_yz": (44, 38)}`, `FIGURE_LAYOUTS["s4"] = {"section": (0.03, 0.04, 0.42, 0.92), "detail_d": (0.64, 0.04, 0.33, 0.92)}`.
- s4_base_section.build: setup_figure with `layout=spec["sketch"]`; draw each row and its subs in every Axes of `axes`; render_section, finish_axes per Axes, detail limits from the inset extent; place_plan_labels per Axes (notes in section only). K1 passes.
- Dry run: K4 30 to 15; K3, K5 to K9, S4-1 to S4-3, X1, RPT pass in both Axes.

**2. Rule: a sub-artist label follows its row's label home** (sub_spec nulls the sub-block label outside the home Axes; flag SUBLABEL_HOME).
- Premise: the parent row draws in the home Axes (K9 per Axes).
- Z: Z.log K4 0. B (SUBLABEL_HOME False): K4 4, slits labels placed in section again (unplaceable, n1) (B_subh.log).

**3. Rule: the outline of a one_body group is ink of every member row** (`_own_gid`; ONE_BODY_OF filled by draw_cut_outlines; flag ONEBODY_OWN). Applies to every K4 clause that reads `_own_gid`.
- Premise: the outline is the union boundary of the group's pieces (existing K8 cut_outline_issues, o1 to o3, with its own Z and Bs).
- Z: collar and core_seat placed (collar top face (76.2, 216.84) right column; core stop (47.5, 101.25) left column). B (ONEBODY_OWN False): K4 6, collar and core_seat unplaceable, (p) on holder and collet (B_oneb.log).

**4. Rule: K4 (p) relief for a sub-artist label at its parent's lines** (`_p_parent`, both (p) sites; flag SUBP_PARENT). The parent's pieces and outline do not count as "another row" at the leader end; (p) still requires the end on the sub-artist's own ink within NP_END_MM. Hatch, cover and (n) keep the parent as another row (1.4 P6 unchanged there).
- Premise: the slit line meets the parent face at its open end (the tick reaches the bore face u 50.5; the top-open line ends on the top face z 132).
- Z: slits anchored at (50.5, 107.0) carrier and (57.4, 132.0) liner area, left column. B (SUBP_PARENT False): K4 4, both slits labels unplaceable, (p) 0.00 mm on collet / collet_105 (B_subp.log).

**5. Value: collet slits label `"on": "+u"`** (was "-u"). Dry run inside Z.

**6. Value: washer `label_anchor_frac: 0.69`** (z_S 205.99, centre of the 0.80 slot; restores the r1 value removed at 1.4 (h) r2, now at the detail scale).
- B (frac deleted, treeF): K4 4, washer unplaceable, (p) on holder (B_frac.log).

**7. Rule: scale premise in a named Axes with a key gap** (K3 scale_premise_issues: `axes` field, default the main Axes; `gap_key` in place of lower/upper). s4_spec `scale_premise: {axes: detail_d, gap_key: nut.washer_pocket_depth, clearances: 2}`: need 2 x 12 / 0.80 = 30.000 px/mm.
- Z: 38.893 px/mm, K3 0. B (figsize 44 x 26): K3 2, "scale 28.031 px/mm below the scale premise 30.000"; same drawing with SCALE_PREMISE_OFF: K3 0, K4 8 (washer unplaceable, anchor record) (B_scale3.log, B_scale3off.log). S3 premise unchanged (S3 16/16).

**8. Value: liner not in detail D.** With liner drawn there the liner-figure slits leader runs 3.5 mm over the liner '--' hatch (K4 o2, 1 issue, d4_s4.log); without it K4 0.

**Engineer applies:** p6ldes\detail_d.patch (items 1 to 8). Controls: SUBH-B, ONEB-B, SUBP-B (flags, red by deletion), WFRAC-B (frac deleted), SCALE4-Z, SCALE4-B (44 x 26) as above; one Z on the S4 drawing (K4 0). Re-run S4 and the controls whose inputs this touches: K3, K4, SCALE, CALL, OWNCALL, PLC, BUDGET, every S4 fixture and the "s4 script" prebuild (the S4 drawing now carries two Axes), plus --fast. This pass ran no control.

**NOTE (M1, not dry-run):** the main view carries no "D" boundary mark for the detail; the detail title names it.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i, P6b, P6j, P6c, P6k and P6d lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Designer inputs, fourth round (research/sean/cr_scratch/step1.5_designer_draw_r1d_inputs.md): S4 K4 30 to 0 in a scratch dry run, S4 14/14, S1, S2, S3 pass, S6 as P6d. Detail D (section_yz inset, u 44 to 100, z_S 96 to 224, 38.89 px/mm; figsize 44 x 38) holds the nested labels with the bore side open (carrier, core, liner in the main Axes); sub-artist labels follow their row's home Axes; a one_body group outline is ink of each member (collar, core_seat); K4 (p) relief for a sub-artist label at its parent's lines (slits, now on +u); washer label_anchor_frac 0.69 through the 0.80 slot under a K3 scale premise in detail D (30.00 px/mm). Bs red: SUBH 4, ONEB 6, SUBP 4, WFRAC 4, SCALE4 K3 2.
```
