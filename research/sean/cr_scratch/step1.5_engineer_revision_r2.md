## Corrections to the brief

1. **K4 0 is not reached on any of the five r2 drawings.** The extended reader is in, red on every r1 drawing, and the placer now searches white space inside the Axes, but some targets have no clean route at all: they are enclosed by other cut parts in the view, or the white space round them is narrower than their label text. Residual K4 on the wip records (MEASURED): S1 r12 22, S2 r13 4, S3 r11 8, S4 r4 17, S6 r2 7. Section 2 lists each one and why it is returned to the Designer.
2. **The rule as ruled over-fires in plan and on nested parts.** On S2 every leader to a part inside the ring bore crosses the ring fill or the base-plate fill, and no other route exists. In section views a core inside a drill head can only be reached through the head outline. Two premises were added to make the rule closable: a plan underlay admission and a nested-target admission. Each has its own Z and B, and both await signature (section 5).
3. **S2 F1 is not a leader finding.** The "pinion c 90 deg" tags are plain Axes texts with no gid, and no K4 clause read them. The new clause K4 (i3) does.
4. **S6 F3 is a placement fallback.** stub_at puts the cutter-joint point at tip + 75, but the placer leaves the stub point whenever its judge fails, and no lint names the move. The new lint K4 stub end catches it. It fires on both callouts in section_full: callout_cutter_joint ends 390.93 mm from its stub point, callout_iris 237.75 mm (MEASURED).
5. **Placer cost.** With (q) in the placer judge, S3 took 558 s and S4 348 s per build (MEASURED, P6e build 28 s and 18 s). Two cost changes brought S3 to 192 s and S4 to 308 s:
   - RegionIndex.contains_np vectorises the region test.
   - _samples uses numpy with the same float operations (0 mismatches in 3000 random paths, MEASURED).
6. **S4 F1 is a value item and is returned.** `drill.kerf_standoff` 106.369 (params.yaml l.65, ASSUMED, double_dong 7 in model) is its own key and is not the retired head length key. Dry run on live params (DERIVED): kerf centre z_A 184.84 + 106.369 = 291.21; head top 184.84 + 70 = 254.84; the kerf line sits 36.37 above the head top. S4-1 and S4-2 do not read `drill.head_length`; S4-2 least exposure margin 6.29 on core.min_exposed 143.12 (MEASURED, s4_checks_r4.json). No value is set; to the orchestrator (Quinn's cutter envelope, Design Note 37 C1).

## 1 Rules and code (live tree)

| Item | File | Form |
|---|---|---|
| K4 (q) | sketch_common._np_axes_judge c_q | (q1) another row's hatch, fill (alpha > 0) or solid outline of a row cut in the Axes, any run past the (p) end relief (NP_OTHER_MM 0.75); (q2) its own row (pieces, sub-artists, one_body, parent), every kind including a dashed outline, any run past the relief; (q3) another row's uncut solid outline holding the last sample before the relief (ends inside another part). Message "(K4 q, <kind>)". Flags NPQ_OFF (pre-change), NPQ_UNDERLAY, NPQ_NESTED. |
| (q1) plan underlay | same | plan_xy: an area drawn below the target's top piece (draw rank) is admitted (the stack the target is drawn on). |
| (q3) nested target | same | a target whose whole ink lies inside the other outline (or within TOL_Z of it) is admitted. |
| K4 (i3) | sketch_common._text_line_issues, text_line_rows | a drawn line of a tagged row (Line2D, or a Patch's stroked boundary, solid or dashed) through any Axes text box (labels, tags, datum texts). TEXT_LINE_OFF is the pre-change code. |
| K4 (i4) | sketch_common._text_area_issues | a label text box inside its Axes over a hatch, fill or solid outline (the premise of in-Axes labels). TEXT_AREA_OFF. |
| K4 stub end | sketch_common.anchor_record_issues | each callout leg ends at its stub_at point within TOL_Z + 0.01. STUB_END. |
| Placer: white space | sketch_common._free_space (LABEL_FREE, section and side views) | a label with no clean margin candidate is placed at the nearest in-Axes white box on a one-line grid (box off every area, line and text, LABEL_FREE_PAD_PX 3). The anchor is the nearest one on the facing side that passes every placer rule and K4 (n1) to (q). A spec-fixed anchor (label_anchor_frac, label_theta) stays fixed. Labels over their judge budget are included. Recorded in placer record free_space. |
| Placer: wrap | same (LABEL_FREE_WRAP) | when no single-line position exists, the label is tried once on two lines (broken at " (" or the middle space). K4 text match reads whitespace-normalised text. Sub-artist labels are never wrapped. |
| Placer: y label | place_plan_labels tick_clash (TICK_YLABEL) | a left-column text must also clear the y axis label (S2 r13 i2 on 'y (mm)' after (q) moved two labels left). |
| label_at | place_plan_labels (LABEL_AT) | a spec text point {x, z} or {x, dz, ref}. No spec uses it and it has no control; the Software Engineer keeps it with a Z and B, or deletes it. |
| S2 tags | s2_plan._tags, _datum_b, _clear_text, _grid_pts | screw/pinion tags and the +X, +Y, theta datum texts are placed after the final limits, at the nearest grid point whose box meets no drawn line and no text (constants sc.TAG_GRID, DATUM_KS, DATUM_ANGLES, DATUM_GRID for K1). |
| SUPS | checks_s6.support_sense_issue | Topologist TP1.5e-1 as dry-run at P7b. The first transfer cut the body after its `return None`; SUPS-B1 and B2 read silent until the body was restored. |
| M1PX | check_sketch.m1_save, m1_distinct_issues | each control instance is drawn with every Axes' view shifted by a seeded fraction (up to M1_SHIFT 0.03, seed sha256 of the token); a round whose files are not pairwise distinct is refused and its files are removed. |
| Cost | RegionIndex.contains_np, _samples | the same tests, vectorised. |

## 2 Findings

| Finding | Source | Dry run | Fix | Predicate | B fixture | Class scope |
|---|---|---|---|---|---|---|
| S6 F1, F2; S1 F1, F2; S3 F1, F2; S4 F2 (leaders through or inside parts) | M1 s15r1; orchestrator A.4 | r1 drawings under the extended reader (P6e tree, NPQ_OFF on the draw, on in the judge; MEASURED): S1 22, S2 15, S3 19, S4 24, S6 14 firings | K4 (q); white-space placer and wrap | K4 (q) | Q-HATCH-B, Q-FILL-B, Q-CUT-B, Q-END-B, Q-OWN-B, Q-OVER-B; Q-PRE-Z (all six silent with NPQ_OFF) | every leader, every Axes, every view; kinds hatch, fill, cut outline, own part, uncut end |
| S2 F1 (tags crossed by r 310, plate edge) | M1 s15r1 | i3 on S2 r12: 12 firings (pinion a, b, c on top_tie_plate, base_frame, base_plate, base_slots, slot_lines; +X, +Y on drill_tube; theta on operator_sector) | (i3); tag and datum placement | K4 (i3) | TXL-B (TXL-PRE-Z silent) | every text drawn in an Axes |
| S2 F2 (leader ends inside the dashed column b outline) | M1 s15r1 | q2 hidden outline fires on frame_upper_b (9.50 mm) on S2 r12 | K4 (q2) | K4 (q) | Q-OWN-B | own row, every kind |
| S6 F4 (leader along the axes spine) | M1 s15r1 | not run | not fixed | none | none | rule (l) families do not include the Axes spines; open |
| S6 F3 (cutter-joint leader 300 mm off its feature) | M1 s15r1 | lint on S6 r2: fires 2 | K4 stub end lint; placement not fixed | K4 stub end | none written (pending) | every callout leg with stub_at |
| S6 F5, F6 (solid edges behind the cut barrel; strut on the cap edge) | M1 s15r1 | not run | not fixed | none | none | open |
| S6 F7 (A10 top stop), F8 (PSRU block) | M1 s15r1 | not run | no spec drafted; F8 needs a sub-artist admission rule for a block (psru has none, K9 would refuse it) | none | none | to the Designer (spawn A) |
| S2 F3 (ring reads as a washer), F4 (struts in the load sector) | M1 s15r1 | not run | no spec drafted | none | none | to the Designer (spawn A) |
| S4 F1 (kerf line at the retired head length) | M1 s15r1 | Correction 6 | none: value item | S4-1, S4-2, K6 unchanged | none | to the orchestrator |
| S1 F3 (ring and top-guide labels dropped) | M1 s15r1 | S1 r12: ring placed in white space at every pose; guide_b fires at load and park (n2 0.20 mm from motor_shaft_b, p 0.57 mm to frame_upper_b, q3 in frame_upper_b, q1 through motor23_b fill) | s1_spec ring label (ring.position_above_tip) and guide_b label (jackscrew.guide_bearing_z, z_S) restored | K4 | none | spec text: Designer re-sign |
| Loftsman FIX 1 | step1.5_loftsman_crossreview.md | p7a dry run | s1_mass_report.py h_top = top_tie_plate z_max; columns 2 (top_tie_z - plate) + top_tie_z | RPT | none | tip force at the frame top 242.82 N, at the COM 423.15 N (s1_mass_report_r12.json, MEASURED) |
| Loftsman FIX 2 | same | p7a | not mine (M2 order) | none | none | orchestrator |
| Loftsman FIX 3 | same | p7a | arm = radial coordinate of the carriage centroid on its column azimuth | RPT | none | s6_reaction_torque "12.17 N per carriage at arm 274.00" (MEASURED) |
| Loftsman FIX 4 | same | p7a | pinion forces: axial thrust, cone normal, tangential | RPT | none | "vertical 114.97 N ..., axial thrust 19.16, cone normal 116.56, tangential 21.76 ... (mean pitch r 153.20); iris ... 527.70 N, axial thrust 87.95, ... 451.59 N, axial thrust 75.26" (MEASURED) |
| Loftsman FIX 5, 6 | same | p7a | s6_spec s6_f6 and s6_members_stock text as dry-run; column shape text "the three stubs from a second length or offcut" in s1, s2, s6 specs | RPT | none | spec text: Designer re-sign |
| TP1.5e-1 | step1.5_topologist_crossreview.md | p7b dry run | s6_spec l.2747, 2818, 2819 (support fields, link to iris_bush_in_c); checks_s6.support_sense_issue | S6-4, S6-5 | SUPS-B1 (1), SUPS-B2 (2); SUPS-PRE-Z silent with SUPPORT_SENSE_OFF | every face link on a shaft with two or more journal supports |
| TP1.5e-3 | same | none | records re-run after the full controls file of section 3 | z_result, b_result | none | five wip records |
| SWE byte-identical M1 figures | s6_visual_gate_r1.md Correction 1 | M1PX-B with M1_PERTURB False reproduces MD5 032226eaa396a20e7d37523bd03f7ef6 three times | seeded view shift per instance; distinct-file lint | M1PX | M1PX-B (2) | every M1 round |

### Residual K4 on r2 (MEASURED, wip records), returned to the Designer (spawn A) for anchors, label text or label home

| Sketch | Label (pose) | Firing | Why no clean route |
|---|---|---|---|
| S6 r2 section | pinion_c | unplaceable (2156 candidates, white space tried 5432 anchors); drawn route n1, q1 back_cap hatch | the drill pinion is enclosed by the drill bevel above, the ring below, the inner box plate outboard and the cap; the toe-to-cap channel is 19.72 wide |
| S6 r2 section | race | unplaceable (1792; white space 20224); n2 0.65 mm to iris_bevel | the ball sits between the v and arc inserts, hatched both sides |
| S6 r2 section | rod | anchor record: the white-space text kept the frac anchor 0.1 only after this pass's fix; to confirm on the next run | |
| S6 r2 section_full | callout_iris, callout_cutter_joint | stub end 237.75, 390.93 | stub points on -u (stub_at), legs end on +u: placer fallback when the stub leg fails the judge |
| S3 r11 section | anchor_c, nut_c, load_tension_c | unplaceable; q1 through the column c hatch (1.75 mm), q3 load_tension_c inside screw_c | the left label column is outboard of column c's two cut walls; the white space right of the screw is narrower than these texts |
| S4 r4 section (both figures) | core_100, holder, carrier (liner), wingnut:wing (liner) and 11 more | unplaceable (756 to 4116 candidates); white space found none (tried 0) | the S4 crop (u +-130) holds no white box the texts fit; holder, core and carrier are behind the wing nut, receiver and head |
| S1 r12 | anchor_b (4 poses), drill_tube (load, park), guide_b (load, park), drill_head (start) | q3 in bracket_anchor_b and frame_upper_b, q1 screw_b hatch, n2, p | the tube is behind screw b over its full height; the anchor block lies under the bracket box; the free white column between tube and screw (keep-out r 86.2 to screw r 171) is narrower than "tube OD 152.4 (keep-out basis)" on two lines |
| S2 r13 | frame_upper_b (p 0.00 to tie_post_b), descent_stop (n3, q2 hidden outline 1.75 mm), drill_tube (n2 0.62 mm) | | pre-existing (n) to (p) plus q2 |

## 3 Check results

Records in docs/sketches/wip/ (MEASURED, check_sketch.py on the live tree):

| Sketch | Record | Pass | Not pass |
|---|---|---|---|
| S1 r12 | s1_checks_r12.json | 18/19 | K4 22 |
| S2 r13 | s2_checks_r13.json | 17/18 | K4 4 |
| S3 r11 | s3_checks_r11.json | 15/16 | K4 8 |
| S4 r4 | s4_checks_r4.json | 13/14 | K4 17 |
| S6 r2 | s6_checks_r2.json | 18/24 | K4 7; S6-3 to S6-7 stale certifiers (records of S2 r11, S3 r9, S4 r2 read drill.head_length 106.369) |

RPT passes on all five: S1 8, S2 12, S3 11, S4 11, S6 17 items. s1_mass_report_r12.json written.

New controls (--only Q-*, TXL-*, SUPS-*, M1PX-*; MEASURED): Z 11/11, B 12/12, 30.3 s at 4 jobs. Planted counts: Q-HATCH-B 1, Q-FILL-B 1, Q-CUT-B 1, Q-END-B 1, Q-NEST-B 1, Q-OWN-B 2, Q-UNDER-B 1, Q-OVER-B 1, TXL-B 1, SUPS-B1 1, SUPS-B2 2, M1PX-B 2.

Full --controls (not a run of record, 12 jobs, no other controls running; MEASURED, logs\full.log): Z 235/240, B 697/737, smoke 5/5. Wall 1743.6 s, 18128.7 control-seconds; the step-0 run of record was 297.5 s. sibling_lint 6 over 37749 pairs (K4-B35, B38, B48 same_firing stale; K4-B64 against B38 and B47). 45 mismatches, by cause:
- **Live-drawing residue (40).** These controls build a live S1 to S4 drawing and count planted issues; each now carries the residual K4 (q) / (i) firings of section 2 on top of its plant: K4-B7, B8, B10 to B12, B14 to B19, B23, B24, B26 to B31, B34 to B36, B52, B57 to B59, B61, B63, B64; BUDGET-B1, B2, B3; PLC-B2; SCRIPT-B; SUBH-B, SUBH-B2; ONEB-B; SUBP-B; WFRAC-B. Z: K4-Z8, K4-Z14 (live S3, S4 judge on), BUDGET-Z2. These close when the drawings reach K4 0, or by re-plant once the Designer's anchors land.
- **Fixed after the run.** K4-Z3 and RUN-Z4: (i3), (i4) judged a record drawing accepted before r2. (i3) and (i4) now take the K4 (n) to (q) gate and exemption. S6-5-B8: the plant named the r1 link iris_stub_c|iris_bush_out_c; re-planted on iris_stub_c|iris_bush_in_c. Rerun of K4-Z3, RUN-Z4, S6-5-B8, TXL-*, SUPS-*: Z 6/6, B 4/4 (267.4 s at 8 jobs).
- **K4-B29.** 10 issues against 13 planted: the white-space placer moves three S3 labels the plant counted.

--controls --fast (12 jobs; MEASURED, logs\fast.log): Z 100/100, B 100/106, smoke 5/5. **Wall 734.1 s, 4455.3 control-seconds: over the 180 s / 1400 gate.** Controls over 60 s include DRAW-Z 725.7, S4-FULL 419.7, ONEB-B 399.5, SUBP-B 398.3, WFRAC-B 376.3 and CUTC-Z 359.2. Cause: every S4 build now runs the white-space search for 17 unplaceable labels (up to LABEL_FREE_MAX 2500 positions each, tried 0 to 5440 anchors), about 360 s against 18 s at P6e. Mismatches PLC-B2, SCRIPT-B, SUBH-B2, ONEB-B, SUBP-B, WFRAC-B (live-drawing residue).

--stale (logs\stale.log): 4 records, 93 key differences; deps 4 records, 0 exempt, 12 differences (spec and script hashes of S1 to S4 against the accepted r10, r11, r9, r2 records); X1 passes on 93 shared rows.

Scratch acceptance dry run (copy D:\Unleashed Robotics\_scratch\cutjig\open15\p9r2\dry\sketches, S1 r12, S2 r13, S3 r11, S4 r4 force-accepted past K4 with p6\dbg\force_accept.py, live params.yaml; MEASURED, logs\dry_s6.log, dry_s3.log): S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links pass, S6-8 0.263 against 0.30; S6 r2 23/24 in the copy (K4 only); S3-3 39 links pass.

TP1.5e-3: the five wip records were re-run after the full controls file of this section (logs\chk4_*.log); their z_result and b_result read that file, which carries the 45 mismatches above. The check results are unchanged (S1 18/19, S2 17/18, S3 15/16, S4 13/14, S6 18/24). The K4 tally on every record reads Z clean 34/37, B fired 76/105 (MEASURED).

## 4 PNG paths

D:\Unleashed Robotics\cutjig\docs\sketches\wip\: s6_ring_gear_r2.png; s1_pose_load_r12.png, s1_pose_start_r12.png, s1_pose_capture_end_r12.png, s1_pose_park_r12.png; s2_plan_r13.png; s3_jackscrew_section_r11.png; s4_base_section_r4.png, s4_liner_section_r4.png.

## 5 Rules awaiting signature

| Rule | Premise and its check | Raiser / signer |
|---|---|---|
| K4 (q) q1, q2, q3 | the drawn path K4 reads (premise (d) of (n) to (p), unchanged) | orchestrator A.4; Software Engineer signs the rule |
| (q1) plan underlay | plan views: the later-drawn part covers (draw rank is cover order); Q-UNDER-Z, Q-UNDER-B (by deletion) | The Engineer; Software Engineer, Topologist |
| (q3) nested target | the target's whole ink inside the other outline; Q-NEST-Z, Q-NEST-B (by deletion) | The Engineer; Software Engineer, Topologist |
| K4 (i3) | none beyond K4 (i) | Designer (S2 F1); Software Engineer |
| K4 (i4) | none | The Engineer; Designer. No control written (pending TXA-Z, TXA-B) |
| K4 stub end | stub_at points from the script (_sc_stub_at) | Designer (S6 F3); no control written (pending STUBE-Z, STUBE-B) |
| White-space placer, wrap, y-label clash | white box test equal to (i3), (i4), (i2) | The Engineer; Software Engineer. No control written (pending FREE-Z, FREE-B by deletion, WRAP-B, YLAB-B) |
| SUPS | Topologist's lever form | Topologist (raiser); Systems Engineer signs the link text |
| M1PX | the shift keeps orientation, handedness and parts | Software Engineer |
| Anchors and label text (section 2 residual table) | | The Designer (spawn A) |

## Gameplan lines to change

1. Progress Log, insert after line 693.
Insert after:
```
| 1.5 | 2026-11-30 | STOP-T5 (Sean, on wip s1_pose_load_r11, s3_jackscrew_section_r10, s4_base_section_r3): "All correct". Design Notes 13 rows S1-r11, S3-r10, S4-r3. |
```
New:
```
| 1.5 | 2026-11-30 | (h) P9 r2 (Engineer) (`step1.5_engineer_revision_r2.md`): K4 (q) (hatch, fill, cut outline, own part, uncut end; plan underlay and nested-target premises), (i3) text crossed by a drawn line, (i4) text over a part, stub-end lint, white-space placer with two-line wrap; red on every r1 drawing (S1 22, S2 15, S3 19, S4 24, S6 14). Loftsman FIX 1, 3, 4, 5, 6 and TP1.5e-1 (SUPS-Z, B1, B2) applied; M1 control instances drawn with distinct pixels (M1PX-Z, B). r2 records not green: K4 S1 r12 22, S2 r13 4, S3 r11 8, S4 r4 17, S6 r2 7 (enclosed targets; returned to the Designer for anchors, label text or label home); S6 F3 to F8, S2 F3, F4 open; S4 F1 to the orchestrator (kerf_standoff a separate key, kerf 36.37 above the head top). Scratch acceptance: S6 r2 23/24 (K4), S6-3 27, -4 44, -5 42, -6 10, -7 29, -9 18, S3-3 39. Full --controls (not of record) Z 235/240, B 697/737, 1743.6 s (40 of 45 mismatches the live-drawing K4 residue); --fast 734.1 s, 4455.3 control-seconds, over the 180 s / 1400 gate (S4 white-space search). |
```
