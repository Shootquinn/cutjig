## Corrections to the brief

1. Item 4 names `drill.kerf_standoff`. That is a params.yaml key (106.369, 7 in model, ASSUMED). params.yaml stays unchanged until Step 4c (Design Notes 6), and K2 fails on an overlay leaf that shadows a params key. The value 70 therefore enters as the new overlay key `drill.kerf_standoff_jig` (70, ASSUMED). It is read by the S4 kerf line and by `checks_s4.slice_numbers`, and is promoted at 4c in place of the params key. params `core.min_exposed` 143.12 and `drill.dome_pole_offset` 34.93 still derive from 106.369 (DECLARED, params.yaml l.28, l.66). They go to the Loftsman (section 3).
2. Item 8: S2 F2, S2 F3 and S1 F3 failed their dry runs and are returned to the raiser under rule (h). S2 r14 is therefore drawn from the S2 r13 spec and script. The PNG is byte-identical to s2_plan_r13.png (MEASURED, cmp), and the spec and script SHA-256 equal the r13 deps.
3. Three findings belong to one class: S1 F4, S3 F4 and S6 F4 (label text 3 to 10 px from an outline). The white-space placer kept only 3 px round a text (`LABEL_FREE_PAD_PX` 3.0), and K4 (i3) judged a label text against a line only at 0 px. The fix is at class scope: rule (l) 12 px for every label text inside an Axes. It is the new predicate TXCL, with its own Z and B (section 1).
4. Item 5 and S6 F5 meet in the same note lines. The two drawn-content lines left the Not drawn list and became their own note entry. That entry also states the hidden bottom node of strut 90_150.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3\. It holds pre\ (live files before P9r3), pre_tree\ (live tree with the pre-change sketch_common.py), dev\ (iteration tree), acc\ (scratch acceptance copy), returned\ (dry-run sources and logs of the returned fixes), crops\, py\ (probes) and logs\. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1 and python -B. Nothing was written to C:. No --accept was run in the live tree and git was not used. No python process was left running (MEASURED, tasklist 0).

## 1 Findings (item 1)

| Finding | Source | Dry run (MEASURED) | Fix | Predicate / control | Class scope |
|---|---|---|---|---|---|
| S6 F1 iris callout cut by the inset; leader across strut 90_150 | s6_visual_gate_r2 | s6 dev build: K3, K4 pass. The text sits on four lines at `label_at` (110, 900) in the white triangle between the outer barrel and strut 90_150. The leader runs to the cap underside at u 91.2, z_S 1044.84 and crosses no strut (crop s6b_callout.png). TXCL is clean | s6_spec callout_iris: text with `\n` breaks, `label_at {x: 110, z: 900}`, `stub_at back_cap: [drill.tube_od / 2 + 15, drill_top]` | K3, K4 (i3 + TXCL); S6-9 K9 presence (pass) | all S6 callouts judged by TXCL |
| S6 F4 jaw couplings: no leader, 4 px off the motor plate | s6_visual_gate_r2 | dev build: key marks "2" and "3", each with a leader to its own coupling (crop s6b_coupling.png). K4 KEYMARK note lines "2: jaw coupling (drill) D25 x 30" and "3: jaw coupling (iris) D25 x 30". TXCL clean | drill_coupling_c label becomes key mark 2; iris_coupling_c label (was null) becomes key mark 3 (R3 form, as mark 1) | K4 key mark (R3), TXCL | TXCL, every Axes text |
| S6 F5 strut 90_150 ends in the outer-barrel hatch | s6_visual_gate_r2 | dev build: K5, K7, K8 (S6-11 node) pass. The hidden run is drawn `(0, (10, 3))` long-dashed (crop s6b_strut.png). The note reads "hanger_90_150 bottom node hidden behind the outer barrel at u 70.0, z_S 363.34" | sketch_common `STRUT_HIDDEN_LS` for the strut depth copy (was "--"); s6_ring_gear `hidden_nodes()` appends the node line | visual only (style); S6-11 unchanged | every strut hidden run (depth_split strut branch) |
| S6 F6 box tie ring inner edge r 200 | s6_visual_gate_r2 | dev and live: inset annulus r 200 to 310 (crop s6b_inset.png); K5, K7, K8, X1 pass | s6_ring_gear draw_inset_row: top_tie_plate drawn as an Annulus from `frame_upper.tie_plate_r_in` and `_r_out` | K5, X1 (pass) | inset plan only (S2 is returned, row S2 F3) |
| S1 F3 HEAD leader colinear with the head top edge (capture_end) | s1_visual_gate_r12 | **FAILED.** `label_anchor_frac` 0.5, 0.25 and 0.0 were tried (logs\s1frac_*.log). The placer refuses the right-edge anchor in all four poses and takes the ink anchors (82.91, z) / (59.21, 894.84). K4 anchor record fires 4 times on each frac | **returned to the Designer**: no change | (K4 anchor record) | |
| S1 F4 stabilizer label 3 to 4 px under the bracket arm (start) | s1_visual_gate_r12 | live r13: three-line text "stabilizer / ring at / tip + 88.5" placed by the white-space search at the 12 px pad below the left ring piece (crops s1_start_13.png, s1_load_13.png); K4 pass with TXCL | s1_spec stabilizer_ring text `"stabilizer\nring at\ntip +"`; TXCL class fix. The tube label to `"tube\nOD"` and `label_at x` 96 (was 93, 10 px off the keep-out line; TXCL fired 7 times on the old placement) | TXCL | TXCL |
| S2 F2 tie-ring leader end at three meeting outlines | s2_visual_gate_r13 | **FAILED.** `label_theta` 300 (the gate's example) gives K4 n3 "drawn leader runs 50.2 mm inside the part of base_frame" and K4 q "49.75 mm through the fill of base_plate" (returned\k4_s2_F2_theta300_annulus.log). The circle r 310 leaves the base plate (y +-305) only in caps 5 mm deep, so no end on the circle is 12 px clear of the plate edge and outside the fill | **returned to the Designer**: no change | (K4 n3, q) | |
| S2 F3 inner edge r 200 | s2_visual_gate_r13 | **FAILED.** An Annulus or a second circle r 200 under top_tie_plate puts screws a, b, c (r 198 to 212) under the ring area in plan from +Z. screw_b ("screw pitch r 205") becomes unplaceable: all 910 candidates read "anchor on hidden ink (e1) / row has visible ink" (returned\k4_s2_theta30.log; placer record in the P9r3 probe rec.py). With the annulus the K4 p end sits 0.01 mm from the r 200 line. Dry-run sources: returned\s2_plan_F3_dryrun.py, s2_spec_F3_dryrun.yaml | **returned to the Designer** (a value or convention: tie ring drawn as an overlay above the plan, or screws hidden under it with the label moved) | (K4 e1, p) | |
| S3 F4 label column 10 px right of the S3-2 span line | s3_visual_gate_r11 | live r12: K4 pass with TXCL (12 px). nut_c and load_comp_c `label_at x` -145 (was -150); the white-space labels move with the 12 px pad. anchor_c `label_at x` -181 (was -183, 8.7 px from the standoffs; TXCL fired) | s3_spec label_at x on nut_c, load_comp_c, anchor_c; TXCL class fix | TXCL | TXCL |
| S3 F5 "-X wing" leader through the core | s3_visual_gate_r11 | live r12: wing label removed; note line "-X wing of the wing nut: dashed, behind the plane, span 230"; K4, K5 pass | s3_spec wingnut wing block: `label` replaced by `note {template, keys}`; new `sketch_common.sub_note_lines`; s3 script appends it | K4 (no annotation needed: label null form) | S3, S4 wing (same class) |
| S4 F2 "-X wing" leader inside the carrier (fig. 1) | s4_visual_gate_r4 | live r5: both figures carry the note line; K4 pass | s4_spec wing: label and label_poses replaced by `note`; s4 script appends `sub_note_lines` | K4 | as S3 F5 |
| S4 F3 core label / kerf line against the 70 head | s4_visual_gate_r4, Design Note 38 R3 | live r5: kerf line at z_S 314.84 = head top (DERIVED 244.84 + 70); core label "core 100 (dashed, inside the drill head and outer barrel)"; S4-2 pass, margin 6.29 (unchanged, section 3) | overlay `drill.kerf_standoff_jig` 70; s4_spec line_kerf reads it (label "kerf centre at the head top, stop + kerf standoff, ASSUMED 70.00 (drill.kerf_standoff_jig = head length, Design Note 38 R3)"); core_100 suffix; checks_s4.slice_numbers reads it | K2 (no shadow, pass), K4, S4-2 | S4 only (no other spec reads the kerf key) |

S4 F3 closes per Design Note 38 R3.

## 2 Other items

| # | Item | State | Evidence (MEASURED) |
|---|---|---|---|
| 2 | Leader-class NOTEs | listed in section 6 | |
| 3 | TP1.5r2-1 block path | CLOSED | sketch_common.block_sub_issues: first vertex repeated before closed=True. **Pre-change code** (pre_tree, logs\pre_block_b45.log): BLOCK-B4 and BLOCK-B5 observed clean, 0 of 2 each (red). **Live** (logs\only_block.log): BLOCK-Z clean; B, B2, B3, B4, B5 each 2/2; sibling_lint 0 over 20 pairs |
| 3a | BLOCK-B4, BLOCK-B5 | new | step15r2b_fixtures `block_b4` (a back_cap lug at u -112 to -95, z 1120 to 1130) and `block_b5` (piece u -98 to -90, z 1120 to 1130). Each plants a closed Polygon under gid back_cap in every S6 Axes holding back_cap:psru, planted 2. Reason values are tagged plant |
| 4 | S4 kerf | CLOSED (S4 F3) | section 1; Loftsman dry run in section 3 |
| 5 | S6 Not drawn list | CLOSED | the figure_note ends "base parts (S3, S4)."; new spec field `figure_note_drawn` "Hanger: six-strut stand-in (The Designer); struts behind the plane drawn as node-to-node centrelines, hidden runs long-dashed", printed as its own note entry with the hidden-node clause |
| 6 | SWE NOTE 2, m1pxk_pre_z | CLOSED | `tempfile.TemporaryDirectory(prefix="m1pxk_", dir=<CUTJIG_RUN_TMP or gettempdir()>)`, removed on exit. M1PXK-Z, -B, -PRE-Z match (logs\only_block.log) |
| 7 | Redraw all five | CLOSED | section 4 |
| — | TXCL (class fix for S1 F4, S3 F4, S6 F4) | new rule | sketch_common: `TEXT_LABEL_CLEAR_PX` 12. K4 (i3) adds "a drawn line of <row> lies within 12 px of the label text (i3, rule (l) text clearance)" for every label text inside its Axes (`_inside_axes`). `text_line_rows(px=)`; `LABEL_FREE_PAD_PX` 12 (was 3). Controls in step15r2_fixtures: TXCL-Z (line 20 px below the text, clean), TXCL-B (6 px, fires 1), TXCL-PRE-Z (B plant with `TEXT_LABEL_CLEAR_PX` 0, clean: red on the pre-change form). TXCL-Z and TXCL-B were added to fast.yaml |
| — | Control records moved by the drawing changes | updated | s6_verd_issues.json regenerated with `write_s6_verd_issues` (one line added: "[section] capture_end/iris_coupling_c: no annotation label:iris_coupling_c", the faithful fixture drawing places no labels). manifest planted: BUDGET-B2 3 to 4 (key mark 3 is a budget label), BUDGET-B3 1 to 2, ONEB-B 1 to 5 (receiver unplaceable in both figures with the 12 px pad), FREE-B 17 to 13 (reason core_750 replaced by hold_callout), STUB-B and STUB-B2 3 to 2 (the callout_iris stub on the cap underside stays on the ink when moved 10 in u; the STUB-B2 back_cap substring replaced by hanger_90_150) |

## 3 S4-2 exposure dry run for the Loftsman (Design Note 38 R3; logs\kerf_dry.log)

| Quantity | kerf 106.369 (params) | kerf 70 (`drill.kerf_standoff_jig`) | Delta |
|---|---|---|---|
| kerf centre at the stop, z_A | 291.209 | 254.840 | -36.369 |
| sphere at the core surface, z_A | 240.186 | 203.817 | -36.369 |
| minimum core top (nut-plate top + core.min_exposed), z_A | 296.210 | 296.210 | 0 |
| least slice, axis | 76.439 | 76.439 | 0 |
| least slice at r 50 | 56.024 | 92.393 | +36.369 |
| least core on the stop / on the carrier | 253.710 / 93.710 | same | 0 |
| 0.75 m stub on the stop, surface | 197.686 | 161.317 | -36.369 |
| 100 mm core stub on the carrier, surface | 37.686 | 1.317 | -36.369 |
| 0.75 m core slices | 7 | 7 | 0 |

All values DERIVED. S4-2 reads `core.min_exposed` (params 143.12), not the kerf key. Its result is unchanged: least exposure margin 6.29 mm on r4 and on r5 (MEASURED, s4_checks_r4.json, s4_checks_r5.json).

By the F4 rule with the new key, the core top must be at least kerf + stop.margin = 259.84 z_A. The `core.min_exposed` datum gives 296.21, which is 36.37 more (DERIVED). The slice arithmetic still uses params `drill.dome_pole_offset` 34.93 (= 106.369 - 71.4375). With the kerf at 70 the sphere radius 71.4375 exceeds the standoff, and the dome-pole and surface figures above mix the two kerf values.

For the Loftsman: (a) does `core.min_exposed` follow the 70 kerf (143.12 - 36.37 = 106.75, DERIVED) or stay; (b) is `dome_pole_offset` re-based; (c) the 1.32 mm surface stub of the 100 mm core on the carrier.

## 4 Check results and PNGs (live wip, MEASURED)

The last drawing-input edits were s1_spec.yaml at 13:09:36 and the S2 restore at about 13:13 (s2_spec.yaml and s2_plan.py, byte-equal to their r13 deps). Every PNG and record below is later. The fixture-only edits after the redraw (manifest, step15r2_fixtures, s6_verd_issues.json, 13:39) are read by no drawing.

| Sketch | Record | Pass | PNG (time) |
|---|---|---|---|
| S1 r13 | s1_checks_r13.json 13:23:43; s1_mass_report_r13.json 13:26:34 | 19/19 | s1_pose_load_r13.png 13:21:38, s1_pose_start_r13.png 13:21:40, s1_pose_capture_end_r13.png 13:21:42, s1_pose_park_r13.png 13:21:44 |
| S2 r14 | s2_checks_r14.json 13:25:31 | 18/18 | s2_plan_r14.png 13:22:46 (byte-identical to r13) |
| S3 r12 | s3_checks_r12.json 13:23:38 | 16/16 | s3_jackscrew_section_r12.png 13:21:47 |
| S4 r5 | s4_checks_r5.json 13:21:57 | 14/14 | s4_base_section_r5.png 13:20:51, s4_liner_section_r5.png 13:20:57 |
| S6 r3 | s6_checks_r3.json 13:24:41 | 19/24 | s6_ring_gear_r3.png 13:22:13. Not passing: S6-3 to S6-7, stale certifiers (target) |

The PNGs are in D:\Unleashed Robotics\cutjig\docs\sketches\wip\. Walls (draw / check, s): S1 77 / 118, S2 139 / 164, S3 80 / 111, S4 29 / 60, S6 106 / 147, run in parallel (logs\redraw.log).

## 5 Runs (MEASURED; no other agent running controls)

| Run | Result | Log |
|---|---|---|
| --only BLOCK-B4, BLOCK-B5 (pre_tree, pre-change sketch_common) | B fired 0/2 (red), 88.8 s | logs\pre_block_b45.log |
| --only BLOCK-*, M1PXK-* (live) | Z 3/3, B 6/6, sibling_lint 0 over 20 pairs, 89.3 s | logs\only_block.log |
| --only 39 touched families (BLOCK, M1PXK, TXCL, TXL, TXA, FREE, WRAP, YLAB, LAT, PLC, DET, SCORE, BUDGET, LPOSES, LWITH, KEYMARK, HDEP, NODE, CALL, OWNCALL, STUB, STUBE, DETT, S6-VERD, K4UNPL, K5ADM, SUBH, SUBP, ONEB, WFRAC, S4-1, S4-2, S4-3, S6-9, S6-11, K2, X1, RPT, PREM), first pass | 178 controls: Z 51/52, B 97/126. The mismatches are the records moved by the drawing changes (section 2 last row) and the TXCL-B fixture (it measured the annotation extent with its arrow) | logs\only_touched.log |
| --only re-run of every mismatched family after the record updates and the TXCL-B fixture fix (S6-VERD, VERDF, RSP, HULL, RHN, RST, RCV1, RCV3, PATT, RPK, RTK, RRB, BUDGET, STUB, ONEB, TXCL, FREE) | 40 controls: Z 7/7, B 33/33, sibling_lint 0 over 526 pairs, 364.7 s, 2712.5 control-seconds | logs\only_rerun.log |
| --controls --fast, 12 jobs | 212 controls: Z 102/103, B 105/105, smoke 4/4. Wall 173.3 s against 180, 1353.9 control-seconds against 1400: gate met. sibling_lint 0 over 629 pairs. One mismatch, DRAW-Z2: "disk_status script s1: bypass: patched sketch_common.LABEL_WITH" (finding P9r3-1) | logs\fast2.log |
| --only DRAW-* | Z 2/2, B 6/6: DRAW-Z2 clean when run alone | logs\only_draw.log |
| Scratch acceptance (acc\: S1 r13, S2 r14, S3 r12, S4 r5 force-accepted with p6\dbg\force_accept.py, none forced past a check) | S6 r3 24/24: S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links; S6-8 0.263 against 0.30 (torque term 0.071, sum 0.335). S3 r12 16/16, S3-3 39 links (stall_down, local segment) | logs\force.log, dry_s6.log, dry_s3.log |

The first --fast run (201 s, 1432.8 control-seconds) overlapped a fixture rebuild of mine and is void. No full --controls was run and --stale was not run.

**Finding P9r3-1 (to the Software Engineer).** DRAW-Z2 depends on order. `sketch_common.LABEL_WITH` is a module dict that `set_label_rules` rewrites per spec on every `place_plan_labels`. When a worker has placed labels for a spec with `label_with` before DRAW-Z2, the disk-cache guard reads the changed dict as a patched constant (repr SHA-256 at first sight). Run alone it is clean. It is not caused by a P9r3 value (LABEL_WITH code is unchanged). Proposed: add LABEL_WITH and LABEL_POSES to the guard's process-state exceptions (as DRAW_LOG and BUILD_SECONDS), with a Z and B.

## 6 NOTE list for STOP M2 (Design Note 38 R1, visual only, no change)

| NOTE | Class | State in r3 (MEASURED by eye on the r3 PNGs) |
|---|---|---|
| S6 F2 race leader in the 17 px gap | leader inside a part | unchanged |
| S6 F3 rod label inside the cap cavity | leader inside a part | unchanged |
| S1 F1 "ring above tip 840" inside the back cap | leader inside a part | unchanged |
| S1 F2 stabilizer leader along the keep-out line (load, park) | leader along a reference line | moved by the S1 F4 text change: at load the three-line text sits right of the keep-out line with a short leader to the ring end (crop s1_load_13.png) |
| S2 F1 descent-stop leader onto y = 0 | leader along a gridline | unchanged (S2 r14 = r13 pixels) |
| S3 F1 nut leaders inside the screw | leader inside a part | the label_at texts moved 5 to the right; leaders as before |
| S3 F2 stall-down and HEAD labels | leader inside a part | unchanged |
| S3 F3 nut station leaders colinear with their lines | leader along a reference line | unchanged |
| S4 F1 core 100 leader inside the head | leader inside a part | figure 1: the leader now runs from the right column through the head to the core's dashed right edge |

## 7 Rules and items awaiting signature

| Item | Premise and its check | Signer |
|---|---|---|
| BLOCK (R4) path closure, TP1.5r2-1 | BLOCK-B4, B5 red 0/2 on the pre-change code, 2/2 live; BLOCK-Z clean | Topologist |
| TXCL: rule (l) text clearance, K4 (i3) at 12 px for label texts inside an Axes; white-space pad 12 px | TXCL-Z, TXCL-B, TXCL-PRE-Z (pre-change form silent); K4 pass on all five records | Software Engineer (rule), Designer (raiser class S1 F4, S3 F4, S6 F4) |
| Sub-artist note form (`note {template, keys}`, `sub_note_lines`) for S3 F5 and S4 F2 | K4 pass; the wing still admitted (K5) | Designer |
| S6 key marks 2 and 3 for the jaw couplings; callout_iris label_at and stub_at; figure_note split and `figure_note_drawn`; inset annulus | KEYMARK and K4 pass; S6-9 pass; X1 pass | Designer |
| `STRUT_HIDDEN_LS` long dash for strut hidden runs, hidden-node note line (S6 F5) | visual only | Designer, Topologist (HDEP convention) |
| `drill.kerf_standoff_jig` 70 ASSUMED; S4 line_kerf and core label; checks_s4.slice_numbers | K2 pass (no shadow); section 3 dry run | Designer (spec), Loftsman (S4-2 and slice arithmetic) |
| Control record updates (s6_verd_issues.json, BUDGET-B2, BUDGET-B3, ONEB-B, FREE-B, STUB-B, STUB-B2 planted or reason) | --only re-run 40/40 | Software Engineer |
| Returned on a failed dry run: S1 F3, S2 F2, S2 F3 | section 1 | Designer (raiser) |
| P9r3-1 DRAW-Z2 order dependence | section 5 | Software Engineer |

Live files changed: sketch_common.py, s6_ring_gear.py, s3_jackscrew_section.py, s4_base_section.py, checks_s4.py, proposed_params.yaml, s1_spec.yaml, s3_spec.yaml, s4_spec.yaml, s6_spec.yaml, fixtures/step15r2_fixtures.py, fixtures/step15r2b_fixtures.py, fixtures/manifest.yaml (BLOCK-B4, BLOCK-B5, TXCL-Z, TXCL-B and TXCL-PRE-Z new; 7 rows re-planted), fixtures/fast.yaml (TXCL-Z, TXCL-B), fixtures/s6_verd_issues.json. All are LF. s2_plan.py and s2_spec.yaml are back at their pre-P9r3 bytes.

## Gameplan lines to change

1. Progress Log, insert after line 704.
Insert after:
```
| 1.5 | 2026-12-02 | Sean on M1 s15r2: leader classes "NOTEs to M2, r3 fixes rest (Rec.)"; block fix "One-line fix in r3 (Rec.)"; S4 kerf "Kerf at the head top" (kerf_standoff 70, ASSUMED). Design Note 38. Next: P9 r3 (S6 r3, S1 r13, S2 r14, S3 r12, S4 r5), sign-offs, fresh M1, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | P9r3 (Engineer, `step1.5_engineer_revision_r3.md`): closed S6 F1 (callout four lines at label_at in the barrel / strut triangle, leader to the cap underside), F4 (jaw couplings as key marks 2 and 3 with own leaders), F5 (strut hidden run long-dashed, hidden bottom node in the note), F6 (inset tie ring annulus r 200 to 310); S1 F4, S3 F4 by class rule TXCL (K4 i3 rule (l) 12 px for label texts in an Axes, white-space pad 12; TXCL-Z, -B, -PRE-Z); S3 F5, S4 F2 (-X wing in the note); S4 F3 (kerf at the head top via overlay `drill.kerf_standoff_jig` 70 ASSUMED, params key not shadowed; core label). Returned on failed dry runs: S1 F3 (right-edge anchor refused in all poses), S2 F2 (no end on r 310 clear of the plate edge and fill), S2 F3 (inner edge puts the screws under the ring: screw_b unplaceable). TP1.5r2-1 block path closed, BLOCK-B4, B5 (0/2 pre-change, 2/2 live). SWE NOTE 2 closed. S6 Not-drawn list split (`figure_note_drawn`). Redrawn to wip 13:20 to 13:26: S1 r13 19/19, S2 r14 18/18 (pixels = r13), S3 r12 16/16, S4 r5 14/14, S6 r3 19/24 (stale certifiers). `--only` touched families matched after record updates (40/40 re-run); `--fast` 173.3 s, 1353.9 control-seconds, 1 mismatch DRAW-Z2 (order-dependent LABEL_WITH, P9r3-1; clean alone). Scratch acceptance S6 r3 24/24, S3-3 39. S4-2 kerf dry run to the Loftsman (margin 6.29 unchanged; core.min_exposed 36.37 above kerf + margin). |
```
