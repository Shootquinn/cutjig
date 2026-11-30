## Corrections to the brief

1. **Green is not reached.** S1 r11, S2 r12, S3 r10 and S4 r3 pass every check except K4 (MEASURED). S6 r1 fails K4, K7, K8 and S6-3 to S6-7 (MEASURED). S6-3 to S6-7 fail on stale S1 r10 to S4 r2 certifiers only: in the scratch copy with S1 r11 to S4 r3 accepted they pass (section 4). Nothing here is ready for M1 on K4.
2. **The K4 remedy as briefed does not reach (n), (o), (p) = 0.** shrinkA = shrinkB = 0 removes most (p) firings. Moving the anchor along the row's ink (the "routes moved" half) clears few leaders. The remaining (n1), (n2), (n3) and (o2) firings need the text position moved, i.e. the placer has to judge the clauses on its candidates (section 2). That is a placer change for the Software Engineer, beyond one fix pass.
3. **The S3-3 dry run can not use `--accept`.** `--accept` refuses a record with any check not pass, and every record fails K4. The scratch copy marks the wip records accepted by a script, the note naming the waived checks (section 4). The live tree was not touched by it.
4. **S3-3 reads no record under Design Note 37 B1** (local segment). Accepting S1 r11 and S2 r12 does not change it: 39 links before and after (MEASURED). The record certifiers the brief means are S6-3 to S6-7, run in the same copy (section 4).
5. **S1 r11 was drawn only after a spec change.** The S1 spec drill_flange and back_cap rows carried no section pieces, so the flange drew over the cap (K7 overlap 944 mm2, MEASURED). The S6 section pieces were copied into s1_spec.yaml. drill_tube|back_cap C was changed to G 0 as in S6 (the socket end is S6 row barrel_socket_end). Designer sign-off due.
6. **S6 spec edits were needed to draw it** (section 1, S6 notes). The race kind became sphere, iris_flange z_min moved to the hub bottom, the flange and cap aft-wall section pieces were split, four hatch_variant entries and the bronze hatch_alt were set, and inset N declarations were added (as s2_spec). Every one changes a signed spec: Designer and Topologist sign-off due.
7. **Topologist R1 (pinion hub) is not closed.** The hub half-height is not keyed, and a value would be a design value. K7 drill_bush_in_c|pinion_c and iris_bush_in_c|iris_pinion_c stay F at 8.498, and K8 projected_x on pinion_c and iris_pinion_c in section_full is off by 4.25. To The Designer.
8. **The brief's "one full --controls at the end" ran with other processes on the machine** (PNG renders, firing counts). The wall time 907.1 s is not comparable to the 297.5 s wall of record (MEASURED; contention).

## 1 Per-sketch check table

Records in docs/sketches/wip/ (MEASURED, check_sketch.py, the live tree).

| Sketch | Record | Pass | Not pass (issues) |
|---|---|---|---|
| S1 r11 | s1_checks_r11.json | 18/19 | K4 (137) |
| S2 r12 | s2_checks_r12.json | 17/18 | K4 (37) |
| S3 r10 | s3_checks_r10.json | 15/16 + SYM, SYM-P | K4 (26) |
| S4 r3 | s4_checks_r3.json | 13/14 | K4 (32) |
| S6 r1 | s6_checks_r1.json | 16/24 (with SYM, SYM-P) | K4 (51), K7 (71), K8 (22), S6-3 (4), S6-4 (25), S6-5 (26), S6-6 (6), S6-7 (13) |

K1, K2, K3, K5, K6, K9, X1 and RPT pass on all five, and every sketch's own checks pass on S1 to S4 (MEASURED). On S6, S6-1, S6-2, S6-8, S6-9, S6-10 and S6-11 pass on the live tree. S6-3 to S6-7 pass once S1 r11 to S4 r3 are accepted (section 4). DEPS: each record writes deps (spec, script, spec_read, certifiers), and S1 writes its record set wip/s1_mass_report_r11.json (MEASURED).

What changed per sketch (drawn changes; scripts and specs SHA-256 in section 6):
- **S1 r11** (s1_side_poses.py): the drill_top_block, bearing, gear, gear_hub, motor mounts, guide lugs, bushings, guide rods and ties are retired. The back cap, flange and both bevels are drawn in true section through the new shared helper `sc.top_end_half_pieces` (spec section pieces plus the tooth rim from the corner keys, `sc.bevel_tooth_rim`). The ring plate is drawn to r_base; the stabilizer ring and the box tie ring from their section pieces; both pinion sets as trapezoids; NEMA 17 bodies. Every other placed or plan_poly row (lobes, boxes, rails, carriages, ears, columns, tie posts, stop sleeves, descent arm) is drawn as its projected extent. The axial-loop note reads Tr14x3 and steel-tube columns. s1_mass_report.py takes the W item list of s3_spec load_cases.W_kg (1.5 (b)), steel-tube columns (wall 4 ASSUMED, working value of the report) and the box tie ring.
- **S2 r12** (s2_plan.py): the drill bevel carries the dashed radial tooth ticks (K8 ticks_radial) and the gear fill. checks_s2.reported is re-based: toe to cap OD and pinion to box replace the hub item; F6 eye limits through the stabilizer ring and the ring rim; ear and carriage to rail and member replace the rod item.
- **S3 r10** (s3_jackscrew_section.py): back cap, flange, drill and iris bevels in true section (shared helper; axis-aligned pieces drawn as Rectangles); iris pinion c as a trapezoid; NEMA 17 fill; the stall-down arrow up at the cutter (S3-1); title and loop note on the stall-down fault (local segment, ring to head in S6-5). The 22 S3 base-noise mismatches of 1.5 (c) are gone (MEASURED in section 6).
- **S4 r3**: no script change; drawn change from drill.head_length 70 (S4 r2 stale on 3 keys).
- **S6 r1** (new, s6_ring_gear.py): three Axes through the new `layout` argument of setup_figure (sc.FIGURE_LAYOUTS["s6"], per-Axes rectangle). Section rows come from the spec section, section_u, groove pieces and pinion vertices. Bevel tooth rims come from the corner keys; the race is two ball circles. Stand-in struts are node-to-node centrelines; callouts are leaders to their rows, the text placed by the placer. The inset carries the S2 plan forms: the ring annulus to r_base, pinion trapezoids with hub pieces. The renderer runs in both section Axes (`render_section(..., aid=)`), and the crop follows spec crop.

S6 remaining red, by class (MEASURED, run e):
- **K7 (71):** pinion and coupling bores (the stub shaft drawn through a solid pinion outline and coupling: C overlap); the pinion hub (R1, F 8.498); hanger node blocks not drawn while hanger|ring and hanger|stabilizer_ring are declared C (z gap 20, the deferred node block); the stabilizer ring drawn as a circle in the inset over the roller pockets (roller|stabilizer_ring G 3); arc_insert|iris_bevel overlap (the arc insert sits inside the iris-bevel rim piece; the rim piece needs the insert pocket, as the flange got its V pocket); v_insert|arc_insert "non-convex on both sides, no measure".
- **K8 (22):** the hanger struts reach in front of the plane or past one profile width (section conventions 3 and 4: a stand-in centreline crosses the band); roller_carrier_a, tie_post_c, top_tie_plate, liftmotor_c and anchor_c lie in the section band and are drawn in no section Axes; not_drawn entries without rows for race balls, flange bolts, side plates, nut screws, flexures, studs; pinion projected_x (R1).
- **K4 (51):** the figure note lacks 7 not_drawn heads (spec figure_note text, Designer), the callout_iris leader crosses u = 0, and (n2), (p), (o2) on the top-end labels (section 2).

## 2 K4 remedy

Helper changes (docs/sketches/sketch_common.py):
- `LEADER_SHRINK_PT = 0`: shrinkA = shrinkB = 0 at every placer annotate site (`_leader_arrowprops`, the four sites of place_labels and place_plan_labels). The annotate calls without a leader (notes) carry no arrow.
- `reroute_leaders(ax, P, spec, pose, view)`, called at the end of place_labels and of place_plan_labels (margin layouts). For each label whose drawn leader fires a clause of leader_drawn_issues, it tries anchors on the row's own ink, nearest first, at most REROUTE_MAX 48. A candidate must not be covered by another area, must not end in another row's hatch, and must stay on its side of u = 0 in the section and side views. The first candidate with no clause firing is taken (placer record source `reroute`, `rerouted_from`). Rows with label_anchor_frac or label_theta, and sub-artist labels (label.on), keep the placer anchor. `leader_drawn_issues` gained `ctx.np_only` (one leader judged at a time).

Firings of K4 (n) to (p), every Axes, remedy off (matplotlib's 2 pt shrink, no reroute) against on (MEASURED, D:\Unleashed Robotics\_scratch\cutjig\open15\p6\dbg\np_count.py, logs np_<s>_<off|on>.log):

| Sketch | Off: n1 / n2 / n3 / o2 / p (total) | On: n1 / n2 / n3 / o2 / p (total) | Reroute moved / kept |
|---|---|---|---|
| S1 r11 | 6 / 47 / 17 / 0 / 124 (194) | 6 / 58 / 18 / 0 / 45 (127) | 11 / 25 |
| S2 r12 | 0 / 14 / 4 / 0 / 26 (44) | 0 / 14 / 4 / 0 / 16 (34) | 0 / 4 |
| S3 r10 | 10 / 8 / 1 / 1 / 22 (42) | 10 / 9 / 1 / 1 / 2 (23) | 2 / 7 |
| S4 r3 | 7 / 2 / 12 / 5 / 38 (64) | 7 / 3 / 9 / 5 / 8 (32) | 3 / 13 |
| S6 r1 | 3 / 19 / 2 / 4 / 21 (49) | 3 / 19 / 2 / 4 / 7 (35) | 3 / 9 |

K4 issue totals (all clauses, including i1, i2, collinear, anchor record): S1 151 (r11 before the remedy) to 137; S2 39 to 37; S3 46 to 26; S4 35 to 32; S6 58 to 51 (MEASURED, run a against run d / e).

Reading: (p) falls by 64 to 91 percent with the zero shrink. (n1) is unchanged on every sketch. n1 is a leader from the right column to an anchor left of u = 0, and the reroute keeps the side, so the label has to move columns. (n2) rises on S1 (47 to 58): an anchor moved off a line can pass nearer a vertex. The remedy is the placer judging (n) to (p) per candidate (column, text z, angle, anchor) the way rule (l) is judged in `_side_collinear`. Owner: The Software Engineer (placer), with the Designer's thresholds unchanged.

## 3 PNG paths

All in D:\Unleashed Robotics\cutjig\docs\sketches\wip\ (written by the scripts' main, sketch_loader output rule):
- S6 r1: s6_ring_gear_r1.png (first render path sent in D:\Unleashed Robotics\_scratch\cutjig\open15\p6\first_png.txt; re-rendered after the legend fix)
- S1 r11: s1_pose_load_r11.png, s1_pose_start_r11.png, s1_pose_capture_end_r11.png, s1_pose_park_r11.png; s1_mass_report_r11.json, s1_summary_r11.md
- S2 r12: s2_plan_r12.png
- S3 r10: s3_jackscrew_section_r10.png
- S4 r3: s4_base_section_r3.png, s4_liner_section_r3.png

## 4 S3-3 dry run

Scratch copy D:\Unleashed Robotics\_scratch\cutjig\open15\p6\dry\sketches (docs/sketches copied, wip records copied). The copy marks S6 r1, S1 r11 and S2 r12 accepted with D:\Unleashed Robotics\_scratch\cutjig\open15\p6\dbg\force_accept.py; the note names the waived checks (S1, S2: K4; S6: K4, K7, K8, S6-3 to S6-7). Older revisions are marked superseded. It runs with `--params D:/Unleashed Robotics/cutjig/params.yaml --overlay <copy>/proposed_params.yaml`, because the copy has no params.yaml above it.

- **s3 --rev 10 in the copy:** S3-3 pass, 39 links closed in the stall_down case, local segment (MEASURED, logs dry_s3.log). Listed 24: 13 declared, 8 by symmetry from c (a, b screw sets), 3 fastened. The other 15 are certified on the S3 figure (chain c). No S1, S2, S4 or S6 record is read (Design Note 37 B1); the live run gives the same 39.
- **s6 --rev 1 in the copy, S3 r10 and S4 r3 also accepted there** (the S6 record certifiers): S6-3 torque 27 links, S6-4 weight 43, S6-5 stall_down 42 (both base routes; short core by the S4 record), S6-6 stall_up 10, S6-7 lateral 28, S6-9 iris 18, all pass (MEASURED, logs dry_s6.log). Certifier kinds read: S6 figure, S1 / S2 / S3 / S4 record (face_record, fastened), declared, by symmetry. On the live tree the same checks fail only on stale certifiers (S1 r10 24 keys, S2 r11 25, S3 r9 41, S4 r2 3). In the copy K4, K7 and K8 stay red as on the live tree.

## 5 Reported items

RPT passes on all five; every declared item has a value (MEASURED; values from the wip records, reported_drawn.items).

S1 r11 (8): highest point 2097.40 z_S at every pose (top_tie_plate), margin -97.40 to the 2000 soft target. Ring underside 840.5 above the tip. Anchor block 975.5 to 1005.5 z_A, top guide 1845.5 to 1875.5 z_A, L_t 870.00, S1-4 least margin 0.84. Lift stroke 775.0 (0.5 m only). L_min 885.0 (0.5 m) and 1135.0 (1 m) against jackscrew.length 900. CoM 1203.6 / 1146.1 / 874.4 / 1270.8 z_S, W 71.33 kg, total 170.69 kg (park 155.09). Tip force at the CoM 423 / 444 / 582 / 364 N (all DERIVED or MEASURED as tagged in the record).

S2 r12 (12): outline x -322.00 to 322.00, y -310.00 to 333.83. Members a, b 43.73 inside the x edge, c 0.00 to the y edge. Tip force 351 / 379 / 563 / 269 N (from the accepted S1 r10 mass report). Cutter overhang 2.70. F6 eye limits: stabilizer ring 0.44 m (axis) and 0.57 m (cutter rim) z_S; ring rim 1.71 and 2.10 m. Ear and carriage to rail and member 4.30. Rim to member 14.00. Lift motors to the sector 23.36 (bound) / 27.34 (square). Drill pinion toe to cap OD 19.72; pinion to support box 1.50 (plan, circumscribed outline). Highest 2097.40 z_S.

S3 r10 (11): L_min as S1; drawn bar 911.00. n_crit 1650 rpm pinned-pinned (3.30 x). P_cr 3175.6 N, least margin 6.24 (static_lateral). F_stall 409.44 per screw at mu 0.15 and 333.33 at mu 0.2. Kept axial 1928.02 / 1699.68 N (3 F_stall + W). Lift torque capture lift 0.392 / 0.481 N m against 0.6. Lift pull-out at 7.5 mm/s 0.481 N m, 80.2 percent of 0.6, curve not read. Self-locking at both mu. Screw share static_lateral 508.52 / 762.78. Tension segment 40.84 at capture_end.

S4 r3 (11): exposure 149.41 on the carrier against 143.12. Least slice 76.44 (axis). Seat bearing 12.21 MPa on the carrier annulus. Kept axial as S3. Q10 min on stop 253.71.

S6 r1 (17): ratio 6, both sets. Drill torque cap 10 N m against loads.torque_design 10 (DECLARED). Race and iris mesh in the stall-down fault 1583.10 N (527.70 per iris pinion) at mu 0.15 and 1354.76 N at mu 0.2. W 71.325 kg, 699.70 N. Hanger struts only 28.72 N/µm, Loftsman 13 against 22.5 (reported, gated at the designed hanger). Lateral term 0.263 mm against 0.30, torque term 0.071, sum 0.335. Columns a, b 1975.40 and c 1987.40 against on-hand stock 1540. Reaction 12.00 N per carriage at r 277.86. Highest moving point 2041.25 z_S (iris_pinion_c), frame top 2097.40. Spin drill -6, iris +6. F6 with the stabilizer ring. Least clearances (DECLARED list).

The F_stall per screw in S3 (409.44 at mu 0.15, T 0.6, Tr14x3) differs from the 457.57 of the 1.5 (b) Tr12x3 table. The stall-down band printed by S3 and S6 is 999.98 to 1228.32 N at T 0.6; the stall-up band is 749.99 to 921.24 N at T 0.45, with Quinn's 933 N 11.76 above its top. The A9 text ("846.64 to 1029.54 N at T 0.45 ... Quinn's 933 N inside") was written for Tr12x3 and no longer holds on Tr14x3 (DERIVED from the records). To The Systems Engineer and Sean.

## 6 Runs with selections

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp for every process. Logs are in D:\Unleashed Robotics\_scratch\cutjig\open15\p6\logs\. The C:\Users\UR\AppData\Local\Temp entry count was 202 before and after (MEASURED).

1. **Sketch runs:** check_sketch.py s1 --rev 11, s2 --rev 12, s3 --rev 10, s4 --rev 3, s6 --rev 1, iterated (runs a to e). Final wall times with the reroute: S1 200.6 s, S2 197.6 s, S3 155.6 s, S4 111.0 s, S6 196.9 s (MEASURED; 5 in parallel). The label placer with the reroute is most of that: the S6 build is 3.6 s without labels and about 95 s with them; S4 121 s against about 40 s before the reroute.
2. **--controls --fast** (150 controls, after the first harness pass): Z 70/72, B 71/73, smoke 5/5, wall 66.3 s. Mismatches: S6-VERD, S6-VERD-B, K5ADM-Z, K5ADM-B2. Cause: the S6 fixture drew the race as a rectangle against the new sphere row. Fixed in fixtures/s6_fixtures.py (sphere drawn as its two balls). S6_VERDICTS K6 becomes pass. fixtures/s6_verd_issues.json was re-recorded by `write_s6_verd_issues` (K4 23, K5 0, K6 0, K7 121, K8 263 issues on the faithful drawing; was K7 226, K8 284).
3. **Full --controls** (not a run of record; 853 controls; other processes running): Z 186/198, B 613/650, smoke 5/5, wall 907.1 s, 9267.6 control-seconds (MEASURED). 49 mismatches by cause:
   - 31 errors `KeyError: 'back_cap'`. The script-drawn controls draw the S1 r10 inputs of record (builders.RECORD_SPECS s1) with the live S1 script, which now draws the 1.5 rows only. Fixed by builders.RECORD_SCRIPTS: a frozen copy of the pre-r11 S1 script (fixtures/record_scripts/s1_side_poses_pre_r11.py, SHA-256 bb7889a5006a of the source before this pass) runs with that spec until S1 r11 is accepted and those controls are re-planted. Drop both entries then.
   - 11 on the S3 r10 drawing (K4-Z8, B26 to B31, B36, B64, B83, K8-B119). The plants assume an S3 base drawing clean on K4; S3 r10 K4 carries 3 anchor-record issues (label_anchor_frac anchors on nut_c, anchor_c, load_comp_c no longer on the r10 geometry) and (n) firings. Open until S3 K4 is clean.
   - K4-B67, K4-B68: the plants read the drawing of record form. `_live_draw` now draws with the remedy off. For B68 the S3 back_cap pieces are drawn as Rectangles (the plant moves one).
   - DRAW-B3: the plant set LEADER_SHRINK_PT to 0, now the disk value; it plants 1.
   - K1-B4: S1 r11 calls no draw_gear_section; the plant scans the S3 script, whose retired gear branch still calls it. That branch is dead code under the 1.5 spec; this B needs a live target at S3 r11.
   - S6-1-B2: the plant edited section piece 1, now a disc piece; it finds the pilot-lip piece by its key.
   - S6-VERD-B: the S6-2-B2 plant no longer adds a K7 issue on the re-recorded base (reason text). Open.
   - DEPS-Z4, RUN-Z4: deps certifiers [] against the S1 r8 entry. Cause not found in this pass. RUN-Z4 fires on DEPS-Z4 and on the three KeyError controls.
4. **Selected re-runs of the 49** (`--only`, after the fixes in item 3; MEASURED):
   - First re-run: Z 8/12, B 24/37, wall 429.3 s, 17 mismatches.
   - The frozen S1 script still rerouted (K4-Z4, B60, B62: rule (l) on moved anchors). builders._script_ctx now draws RECORD_SCRIPTS inputs with LEADER_SHRINK_PT None.
   - Second re-run, 12 selected (K3-Z2, K4-Z4, K5-B20, K4-B60, K8-Z21, K4-B62, K4-B67, K4-B68, K1-B4, DRAW-B3, S6-1-B2, RUN-Z4): 11/12 match, wall 464.5 s.
   - Open, 14: K4-Z8, K4-B26 to B31, B36, B64, B83 and K8-B119 (the S3 r10 base drawing not K4-clean), S6-VERD-B, DEPS-Z4, RUN-Z4.
5. **--stale** (15.7 s): 4 records, 93 key differences (S1 r10 24, S2 r11 25, S3 r9 41, S4 r2 3); deps 4 records, 0 exempt, 11 differences (spec SHA of s1 to s4, script SHA of S1, S2, S3, spec_read of S3 and S4); X1 pass, 93 shared rows, section_true on 7 (MEASURED). Every accepted record is stale on the moved keys: drill.head_length, ring.position_above_tip, jackscrew.anchor_z, top_guide_z, pitch_radius, nominal, frame_upper.member_length, gear and pinion keys (full list in stale.log).
6. **Changed files** (SHA-256, first 12): s6_ring_gear.py 5845576f47b5 (new); s1_side_poses.py 70d7064765fa; s2_plan.py 25b267ee7aca; s3_jackscrew_section.py af6c64d71f79; s1_mass_report.py 248b77b50f56; checks_s2.py 691256a7709f; sketch_common.py 4efe72f8c04f; s1_spec.yaml 8da157892544; s6_spec.yaml 9f6d4b7a9271; fixtures/builders.py 6b499dc59feb; fixtures/s6_fixtures.py 32edc026520a; fixtures/step15_fixtures.py e88779d63d0c; fixtures/step15f_fixtures.py d2536772f1fe; fixtures/s6_verd_issues.json 10a4ec357ad4; fixtures/record_scripts/s1_side_poses_pre_r11.py fd9241da21ed (new). Pre-change copies are in D:\Unleashed Robotics\_scratch\cutjig\open15\p6\pre\. YAML written LF.

Harness changes without their own new Z and B in this pass (rule (h), each needs one before M1):
- `setup_figure(layout=)` with `FIGURE_LAYOUTS`;
- `render_section(aid=)`;
- `cut_hatch` falling back to hatch_alt for a material with no base pattern (bronze);
- `omitted_row_issues` counting a row drawn in any declared section Axes (the converse on the multi-Axes figure);
- `reroute_leaders`;
- `HELPER_DEFAULT_EXEMPT` groove_section_polys n_arc (GROOVE_N_ARC 32);
- `section_pieces`, `bevel_tooth_rim`, `top_end_half_pieces`.

Their red-on-pre-change evidence is not produced.

Open items and owners:
1. K4 (n) to (p) placer (section 2): The Software Engineer.
2. Pinion hub R1, pinion and coupling bores, arc-insert pocket in the iris-bevel rim, stabilizer ring roller pockets in plan: The Designer (values), the Topologist (admission of a bored pinion outline).
3. Hanger node blocks against the declared C pairs; strut stand-ins crossing the plane (K8 conventions 3, 4): The Designer and the Topologist.
4. S6 figure_note heads and hatch legend, the hatch_alt line-family lint (bronze OO set ASSUMED, brass alternate dropped), the four hatch_variant entries, the S1 spec section pieces: The Designer's sign-off.
5. not_drawn entries for repeated features (race balls, bolts, side plates) without row bands: The Topologist (convention).
6. F_stall band text of Design Note 37 A9 on Tr14x3 (section 5): The Systems Engineer, Sean.
7. DEPS-Z4 / RUN-Z4 cause; K1-B4 target; S6-VERD-B reason: The Engineer, next pass.

## 7 Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) draw P6 (research/sean/cr_scratch/step1.5_engineer_draw_r1.md): S6 r1 (s6_ring_gear.py, three Axes, sc.FIGURE_LAYOUTS) and S1 r11, S2 r12, S3 r10, S4 r3 drawn to wip/; S1 to S4 pass every check but K4 (137, 37, 26, 32 issues); S6 r1 16/24, red K4, K7, K8 and S6-3 to S6-7 (stale certifiers; pass in the scratch copy with S1 r11 to S4 r3 accepted). K4 remedy: LEADER_SHRINK_PT 0 and reroute_leaders; (n) to (p) firings 194 to 127 (S1), 44 to 34, 42 to 23, 64 to 32, 49 to 35; (n1) unchanged; the placer must judge (n) to (p) per candidate (Software Engineer). S3-3 local segment 39 links, unchanged by the S1 r11 / S2 r12 records. Open: pinion hub R1 and bores, hanger node blocks, stand-in struts across the plane, S6 figure note and hatch legend (Designer); F_stall band text of A9 on Tr14x3 (Systems Engineer); new harness branches without Z and B (rule (h)).
```
