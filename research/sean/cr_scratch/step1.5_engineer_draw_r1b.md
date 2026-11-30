## Corrections to the brief

1. **Green is not reached on K4.** S1 r11, S2 r12, S3 r10 and S4 r3 pass every check except K4 (150, 37, 13, 22 issues). S6 r1 passes K1 to K3, K5 to K9, S6-1, S6-2, S6-8 to S6-11, X1, RPT, SYM and SYM-P; it fails K4 (5 issues) and S6-3 to S6-7 on stale S1 r10 to S4 r2 certifiers only (MEASURED). In the scratch acceptance copy S6-3 to S6-7 pass (section 4). K7 went from 71 to 0 and K8 from 22 to 0 (MEASURED).
2. **The placer as specified lands in section views only.** Plan placer (S2 plan, the S3 and S6 insets): with the judge on, S2 r12 K4 was 39 and the S2 build took 1462 s (under load, up to 8078 candidates per label). With the judge off it was 37 in 54 s (MEASURED). `NP_PLAN = False`. Side placer (S1): with the judge in `_side_collinear` S1 K4 was 172, without it 150 (MEASURED). The column alternative (P6i-swe 1.3) needs the Designer's signature, and the Designer's file does not give it. `NP_SIDE = False` until it is signed. Section views (S3 section, S4 both figures, S6 section and section_full) run the judge.
3. **S1 K4 rose from 137 (P6, with reroute) to 150.** reroute_leaders is retired (P6i-swe 1.5) and the side placer has no judge (item 2). S1 needs the column alternative.
4. **HELP-Z (P6i-swe 2.7) cannot hold as written.** S1, S3 and S6 do not draw identical back_cap and drill_flange pieces. S6 splits its pieces at the in-plane flange bolts and the V-insert pocket, because S6 draws those parts and S1 and S3 do not. S3 also draws its socket-band piece from `drill.inner_barrel_od / 2` (69.85), where S6 uses `drill.cap_plate_bore / 2` (70.5) (MEASURED). HELP-Z, B1 and B2 are not registered. Returned (section 7).
5. **Designer 1.6 band form (N2) is not drawn.** The struts behind the plane stay node-to-node centrelines (K5SI admission unchanged). The figure note says so. Returned.
6. **frame_upper_c z_max stays `frame_upper.member_length_rail`.** The z_rule is X1-shared with S2 and S3, and the column top (1987.40 z_A) lies above the section_full crop. The walls are drawn as steel tube 60 x 60 x 4 (new key `frame_upper.member_wall` 4). To the Designer if the shared z_rule is to move.
7. **The P6 R-CV rule 3 as written fired on S4** (the 0.75 m core entry deferred to S1, a side view). (d1) and (d2) now judge only deferred entries that name rows.
8. **Roller a, b to barrel contacts.** Under the new K7 converse (R-HN rule 3), roller_a|drill_tube and roller_b|drill_tube are C pairs that share no Axes. Putting the barrel in the inset gave a 0.012 mm2 overlap, a polygon artefact of the two circumscribed n-gons. The pairs are now declared N: measured on roller c in section_full, a and b by symmetry. To the Topologist.

## 1 Per-sketch check table

Records in docs/sketches/wip/ (MEASURED, check_sketch.py on the live tree, final runs d and e, five in parallel).

| Sketch | Record | Pass | Not pass (issues) | Wall |
|---|---|---|---|---|
| S1 r11 | s1_checks_r11.json | 18/19 | K4 (150) | 66.7 s |
| S2 r12 | s2_checks_r12.json | 17/18 | K4 (37) | 55.8 s |
| S3 r10 | s3_checks_r10.json | 15/16 + SYM, SYM-P | K4 (13) | 94.0 s |
| S4 r3 | s4_checks_r3.json | 13/14 | K4 (22) | 131.1 s |
| S6 r1 | s6_checks_r1.json | 18/24 (with SYM, SYM-P) | K4 (5); S6-3 (4), S6-4 (25), S6-5 (26), S6-6 (6), S6-7 (13), all stale certifiers | 80.9 s |

S6 K4, the 5 issues left (MEASURED):
- drill_bush_in_c is unplaceable. Its leader ends 0.52 mm from drill_stub_c and from support_box_c (p). The bushing walls are 2 and 1.5 thick between the stub and the plate. Designer: an anchor, or a (p) admission.
- load_stall_down is unplaceable. Its leader ends 0.47 mm from drill_axis (p), because the arrow lies on the axis. This is the Software Engineer's predicted (p), to the Designer.
- race is placed (P6i-swe predicted it unplaceable).

## 2 Harness and placer

### 2.1 Section 3 causes (P6i-swe)

| Item | Change | Evidence |
|---|---|---|
| 3.1 DEPS-Z4 | `checks_s2.resolve_certifiers(ctx)`. check_sketch.run_sketch calls it before `smod.run` (CERT-B: `sc._CERT_B` deletes the call). | DEPS-Z4 clean, CERT-B fires (MEASURED, rerun2) |
| 3.2 RUN-Z4 | builders._script_ctx shrink override only when `spec_mut is None` | RUN-Z4 clean (rerun2) |
| 3.3 S6-VERD-B | s6_verd_issue_sets drops the summaries of passing Axes. `VERDF_B` deletes the filter. s6_verd_issues.json re-recorded on the P6b faithful drawing: K4 23, K5 0, K6 0, K7 50, K8 331 (fixture shortcuts: no labels, no renderer hatch). | S6-VERD clean; S6-VERD-B 7 issues (planted 7, re-based); VERDF-B 10 (MEASURED) |

### 2.2 K4 placer (P6i-swe section 1)

- **One judge.** `_np_axes_judge(ax, view)` returns `judge(pose, fid, disp, lz, lg, first=False)`, and leader_drawn_issues calls it.
  - Per-Axes caches: rings, bounding boxes, drawn vertices, straight edges, segment arrays, later-Axes areas. Each clause pre-filters by bounding box.
  - `first=True` (placer pass/fail) runs the clauses n1, p, n2, n3, o, o2 and stops at the first that fires. The full mode gives the messages in the check's order.
  - The fast judge against the prototype judge on 105 S6 legs (drawn leaders plus perturbed anchors): 0 differences. Mean 0.0066 s against 0.0856 s per call (MEASURED, jtime compare).
  - The prototype `_np_axes_judge_ref` stays in sketch_common.py for that comparison. Delete it at sign-off.
- **Speed gate (0.02 s per judge call; S6 build ≤ 177 s)**, MEASURED with jtime.py, machine otherwise idle:

| Sketch | Judge calls | Mean per call | Build |
|---|---|---|---|
| S6 r1 | 1085 | 0.0056 s | 30.7 s |
| S3 r10 | 1044 | 0.0184 s | 48.5 s |
| S4 r3 | 4129 | 0.0136 s | 79.9 s |

  The gate is met, and the placer is landed. Before early exit the S6 figures were 5462 calls at 0.0167 s mean and a 216.6 s build (MEASURED).
- **Other changes:**
  - Predicted leg: np_leg.
  - (n1) pre-filter: `n1_prefilter`, with `N1F_FLIP` for N1F-B.
  - Determinism: `DET_B` (hash tie-break plant).
  - Score: unplaceable labels go to the least-score candidate. The record carries score, index, least and least_index (`SCORE_B` plant).
  - PREM: `placer_fingerprint` is taken at the first placer call (`fig._sc_prem`) and checked by `placer_premise_issues`.
  - `ANCHOR_IN_VIEW`: candidates with the anchor inside the Axes limits go first. This fixes Designer finding 3.3, the barrel leader that ended in white space.
  - reroute_leaders, REROUTE_MAX and `np_only` are no longer called. The reroute_leaders function body is left in sketch_common.py, unused.
- **Firings and issues against P6:** S3 K4 26 to 13, S4 32 to 22, S6 51 to 5, S2 37 to 37 (no judge in plan), S1 137 to 150 (no reroute, no judge).

### 2.3 Controls registered (fixtures/step15d_fixtures.py, manifest tail; each B red by its plant or by branch deletion)

| Family | Controls | Result (MEASURED) |
|---|---|---|
| Placer (P6i-swe 1.8) | PLC-Z, PLC-B, LEG-Z, LEG-B1, LEG-B2, N1F-Z, N1F-B, DET-Z, DET-B, PREM-Z, PREM-B, SCORE-Z, SCORE-B | all match |
| Causes | CERT-B, VERDF-B | match |
| P6 harness changes | LAYOUT-Z, B; HALT-Z, B1, B2 (new refusal branch: a material with neither a pattern nor an alternate raises by name); NARC-Z, B | match. RSEC (2.2) and OMIT (2.4) are not registered. HELP (2.7) returned (Correction 4). DRAW-B3 still plants 1 (it matches). 2.9 RECORD_SCRIPTS now also holds `s2: record_scripts/s2_plan_pre_r12.py` (SHA-256 25b267ee7aca, the P6 script). |
| Topologist rules | RSP-B1, B2, B3; HULL-B1, B2; RHN-B; RST-B1, B2, B3; RCV1-B; RCV3-B1, B2; PATT-B1, B2, B3; RPK-B1, B2; RTK-B1, B2; RRB-B. The Z of each is S6-VERD (faithful drawing, issue identity). | all match |
| Designer premise | LEGEND-Z, LEGEND-B | match |

fast.yaml gains one Z and one B per new family (20 entries, DET among them: two spawn builds each).

## 3 Drawing items

| Input item | Disposition |
|---|---|
| D 1.1 / T R-HUB hub D30 | New overlay key `pinion.hub_d` 30. `pinion.hub_length` is now DERIVED (expr = bushing flange face - r_heel = 8.498). In S6, vertices hub_to, hub_h and bore_h are spec expressions. The S6 inset hub half-width and S2 plan hub half-width are `hub_d / 2`. K7 drill_bush_in_c\|pinion_c C 0 (MEASURED). The cross-view hub lint (R-HUB B) is not written. S1 (side projection) and S3 (iris_pinion_c projected trapezoid) draw no hub: returned. |
| D 1.2 / T R-SP bores, couplings | `sc.pinion_section_pieces`: toothed and hub pieces above and below the D12 bore, with the premise bushing_flange_d/2 ≤ hub_h ≤ heel half. Couplings are cut (aluminium), with five section_u pieces (D12, D8 and D5 bores, spider band). motor shaft\|coupling is C fastened. K7 bore and coupling issues 0. |
| D 1.3 / T R-CT rim pocket | iris_bevel rim split into three convex pieces. v_insert\|arc_insert is G 3, measured on convex hulls (`HULL_OFF` B), 3.91. |
| D 1.4 / T R-PK pockets | New plan_poly form `annulus_slots` in check_stack (63 convex pieces, 5 deg chords). plan_outline, K5 piece admission and K6 plan centre read the pieces. roller\|stabilizer_ring G 3 holds. |
| D 1.5 / T R-HN node blocks | node_block_30, _150 and _270 added (new keys `hanger.node_block_radial` 40, `hanger.node_block_width` 30). Block 270 is cut in section_full; 30 and 150 are inset only (Topologist amendment). Top nodes are C on the lobes, and hanger\|ring and stabilizer_ring\|hanger are N. The weight and lateral chains gain the block link (S6-4 44 links, S6-7 29). The K7 multi-Axes C converse is `c_pair_axes_issues`, and a neighbour `axes` list narrows the Axes that judge a pair (carrier a\|ring: inset). |
| D 1.6 / T R-ST struts | 90_30, 330_270, 330_30 and 210_150 are omitted from section_full. Their centreline-depth classes are front, front, front and past (`stand_in_x`, `stand_in_class`, `STAND_IN_CENTRELINE` B). S6-7 reads the omitted struts from their inset strips. The N2 band form is not drawn (Correction 5). callout_hanger leads to 90_150 and 210_270. |
| D 1.7 / T R-TK ticks | 3 ticks per bevel on -u, section only (`sc.section_tick_segments`, spec ticks face, side and dir). Pinion ticks are count 0. K5 admits ticks in side and section views. The premise covers every other row's drawn patch and an outward test against the row's own pieces. |
| D 1.8 / T R-RB race once | The sphere body branch is removed, so race:balls is the only artist. K5 sphere_balls_issues, K6 and K9 read the balls (`BODY_SUB`), and so do pieces() and the placer ink. |
| T R-CV converse | Rule 1 (entry rows skipped by the converse, `CONVERSE_SKIPS_ENTRIES` B) and rule 3 ((d1), (d2) for deferred-to-sketch entries naming rows) are written. Rule 2 (cropped k3 on every section Axes) is not written: section_full draws frame_upper_c and the screw above the crop, clipped by the Axes. It would need the pieces cut at the crop and K6 reading the crop. Returned. roller_carrier_a is drawn beyond in section_full, split at the cut-part edges (draw_beyond). |
| T R-PT pattern | omit kind `pattern` with (q1), (q2) and (q3): race balls (free) and flange bolts (phase 0). The far side plate (beyond row) is not drawn: the support-box side plates and foot bolts entry is deferred to The Designer. Carrier c screws are deferred to The Designer (head size). Studs and carrier screws a, b are off_plane x bands on new keys `stabilizer.carrier_screw_r` 106 and `carrier_screw_t` 25 (from the Designer's P2 text). Guide bearing and nut shoulder screws are deferred to S3 with rows. Ear flexures read the ear rows. |
| D 1.9 NOTE 2 | Not applied (guide_c on guide_block_od). The values are equal (42) and nothing drawn changes. Open for the next spec edit. |
| D 1.10 in-band rows | anchor_c and liftmotor_c are deferred to S3 r10 section A-A (rule 3). tie_post_c and top_tie_plate are cropped, z_above `stop.height_z + drill.cap_top_above_tip + 100`. |
| D 1.11 figure note | Rewritten: one head per entry, Topologist amendments. K4 figure-note clause clean. |
| D 1.12 hatch legend | Generated: `sc.hatch_legend_text`, gid note:hatch_legend, premise `hatch_legend_issues` in K8. Drawn: "aluminium //, brass .., bronze OO, PTFE oo, steel \\; second: aluminium \|\|". Motor bodies are unsectioned with grey fill 0.8 (0.6 failed K4 (o2) against the 0.35 leader). Motor shafts are drawn as outlines. |
| D section 2 corrections | frame_upper_c is steel tube walls (Correction 6). S1 l.896, 912, 920 and S2 l.390, 405, 412, 421 now read steel tube 60 x 60 x 4. bracket_guide_c hatch_variant re-run: K8 adjacency clean with the entry kept. S3 frame_upper_c still reads 30-6060 (not in the Designer's list). |
| D 3.1 drive labels | 7 labels added. drill_bush_in_c is unplaceable (section 1). |
| D 3.2 leaders across the drive | Labels now take placer-judged legs (K4 clean apart from section 1). |
| D 3.3 barrel leader | Closed (ANCHOR_IN_VIEW). |
| D 3.7 layout | FIGURE_LAYOUTS["s6"]: close-up across 0.70 of the width, notes under it, section_full and inset in the lower band. |
| D 3.9 callout stubs | Not closed. A callout row with no Line2D of its own needs the placer, the K4 ink and the judge to alias leaders_to ink (multi-leader). To the Software Engineer. |
| D 3.10 callout texts | Hanger text and suffix fixed. Cutter joint: `key: null`, a text-only label (label_text, label_value and spec_keys accept it). Stall-down: 1928.02 N from checks_s3.loads on s3_spec (`S3_KEPT_PATH`). Iris callout clipping is unchanged. |
| D 3.11 inset | C-C plane: new reference row plane_cc (chain line x = 0, view arrows toward -X, lettered C). Pockets and node blocks are drawn. Struts under the rings are not dashed. |
| (p) firings and S1 column alternative | The Designer's file does not answer them: returned (race now places; load_stall_down (p) remains). |
| Sys N1, N2 | Recorded as notes on the S6 stall_up stop-sleeve link and the base_plate\|base_frame links (torque, lateral). No revision. |

## 4 PNG paths and S3-3 / S6 dry run

PNGs (D:\Unleashed Robotics\cutjig\docs\sketches\wip\, written by the scripts' main):
- s6_ring_gear_r1.png
- s1_pose_load_r11.png, s1_pose_start_r11.png, s1_pose_capture_end_r11.png, s1_pose_park_r11.png
- s2_plan_r12.png
- s3_jackscrew_section_r10.png
- s4_base_section_r3.png, s4_liner_section_r3.png

Scratch acceptance dry run:
- Copy: D:\Unleashed Robotics\_scratch\cutjig\open15\p6b\dry\sketches.
- S1 r11, S2 r12, S3 r10, S4 r3 and S6 r1 are marked accepted with p6\dbg\force_accept.py, with their waived checks named. The run passes `--params` (live) and `--overlay` (the copy's).
- Results (MEASURED, logs dry_s3.log, dry_s6.log):
  - S3-3 passes, 39 links, local segment.
  - S6-3 torque 27 links, S6-4 weight 44, S6-5 stall_down 42, S6-6 stall_up 10, S6-7 lateral 29, S6-9 iris 18. All pass.
  - S6-4 and S6-7 each gain the node-block link.

## 5 Reported items

RPT passes on all five (MEASURED). The values are as in the P6 file, section 5, except:
- S6 load_stall_down prints 1928.02 N at mu 0.15.
- The hanger callout prints 28.72 N/um against 22.5.

## 6 Runs with selections

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp for every process. C:\Users\UR\AppData\Local\Temp held 202 entries before and through the full controls run, and 203 at the end (MEASURED). The two new files, 1eb19d2e-....tmp and 9e42c723-....png (both 14:11), are not Python temp folders; their writer is not identified. Logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p6b\logs\. Pre-change copies: ...\p6b\pre\.

1. **Sketch runs:** iterated (runs a to e) as above.
2. **Selected controls** (`--only`), before the full run: ctl_a, 40 controls; ctl_b, 37 (Z 9/9, B 30/32, two RTK fixed after).
3. **Full --controls** (not a run of record; no other agent running; my own sketch runs stopped):
   - Z 196/208, B 629/684, smoke 5/5, wall 967.6 s, 7569.2 control-seconds (MEASURED). 67 mismatches, by cause:
     - 40 errors `KeyError pinion.hub_d`: script-drawn controls drawing S2 of record with the live s2_plan.py. Fixed by the RECORD_SCRIPTS s2 entry.
     - S4 base K4 group (K4-Z14, B57 to B61): the placer judge turned (n) to (p) firings, exempt by record, into "unplaceable". Fixed: builders draws every script control as of record (`NP_PLACER` off inside `_make`).
     - DEPS-Z6, B14: CERT-B lacked the `_frozen` guard. Fixed.
     - K8-B51: the plant reached the live s2_plan module, not the record script. Fixed.
     - RUN-Z5 re-targeted to S3, because S1 and S2 draw record scripts.
     - S6-4-B4, S6-7-B3, K5SI-B1, B2, B3, S6-7-B2 re-planted on hanger_90_150. S6-5-B1: skipped rows draw no sub-artists. K5ADM-B4 planted 4.
     - The S3 r10 base group (K4-Z8, B26 to B31, B36, B64, B83, K8-B119; 11) is open as at P6. The S3 base drawing is not K4-clean (13 issues).
     - SIBL-Z, B1, B2: sibling matches on the record firings (K8-B93 against K8-B91; HALT-B1 against HALT-B2). K8-B93's reason was sharpened ("head_width 0.5)", plant tag) and HALT-B2 was re-planted on copper. Both read the record of the next full run (not verified).
   - Reruns: rerun1 (the 67) 51 match; rerun2 (18 selected, the 2 remaining fixes among them) 16 match; 53 of 67 closed; open (14): SIBL-Z, B1, B2 and the S3 group (11).
4. **--controls --fast** (after the full-run fixes): Z 81/82, B 82/83, smoke 5/5, wall 795.8 s, 2181.6 control-seconds (MEASURED). Mismatches: SIBL-Z and SIBL-B1, which read the full-run record (item 3). The fast tier grew from 38 s at P10f to 796 s, mostly from the placer families: DET-Z and DET-B make four spawn builds, and PLC-B, LEG-B1, PREM-B and SCORE-B make fresh S6 builds. To the Software Engineer for the fast-tier pick.
5. **--stale** (13.9 s):
   - 4 records, 93 key differences (S1 r10 24, S2 r11 25, S3 r9 41, S4 r2 3).
   - deps: 4 records, 0 exempt, 11 differences.
   - X1 passes, 93 shared rows. stabilizer_ring plan_poly is listed as S6 only (MEASURED).
6. **Changed files**, SHA-256 first 12:

| File | SHA-256 |
|---|---|
| s6_ring_gear.py | 825f64114a81 |
| s2_plan.py | 4cf491dbc9a7 |
| sketch_common.py | ec118657e3ec |
| check_stack.py | 99175f1e4777 |
| check_sketch.py | f2458282a338 |
| checks_s2.py | 0670b2c665b4 |
| checks_s6.py | 451d6e66a1b3 |
| s1_spec.yaml | ac74dab8ea6b |
| s2_spec.yaml | d0fd34641617 |
| s6_spec.yaml | 2587dd6b3506 |
| proposed_params.yaml | 276c551a493b |
| fixtures/builders.py | changed after the hash list (record drawings) |
| fixtures/s6_fixtures.py | changed |
| fixtures/step15f3_fixtures.py | changed |
| fixtures/step15f4_fixtures.py | changed |
| fixtures/step15d_fixtures.py | new |
| fixtures/record_scripts/s2_plan_pre_r12.py | new, 25b267ee7aca |
| fixtures/manifest.yaml | changed |
| fixtures/fast.yaml | changed |
| fixtures/s6_verd_issues.json | re-recorded, ec4468fa1f17 |

   s1_side_poses.py, s3_jackscrew_section.py, s3_spec.yaml and s4_spec.yaml are unchanged. YAML is written LF.

## 7 Closed or returned, per input

| Input | Item | Status |
|---|---|---|
| P6 (own) | K7 71, K8 22 | closed (0, 0) |
| P6 (own) | DEPS-Z4, RUN-Z4, S6-VERD-B, K1-B4 target | DEPS-Z4, RUN-Z4, S6-VERD-B closed; K1-B4 matches |
| P6i-swe | 1.1 to 1.8 placer | landed in section views, gate met; plan and side off (Correction 2) |
| P6i-swe | 2.1, 2.3, 2.6, 2.8, 2.9, 2.10, 2.11 | closed with controls |
| P6i-swe | 2.2 RSEC, 2.4 OMIT | returned (no controls written) |
| P6i-swe | 2.7 HELP | returned (Correction 4) |
| P6i-swe | 3.1 to 3.3 | closed |
| P6i-des | 1.1, 1.2, 1.3, 1.4, 1.5, 1.7, 1.8, 1.10, 1.11, 1.12, section 2 (S1, S2 texts, frame_upper_c walls) | closed as amended by the Topologist |
| P6i-des | 1.6 bands, 1.9 NOTE 2, 3.9 callout stubs, 3.11 dashed struts under the rings, hub in S1 and S3, frame_upper_c z_max | returned |
| P6i-des | 3.1 drive labels | closed except drill_bush_in_c (unplaceable) |
| P6i-top | R-SP, R-CT, R-HN, R-ST, R-CV 1 and 3, R-PT, R-PK, R-TK, R-RB | closed with Z (S6-VERD) and B |
| P6i-top | R-HUB cross-view lint, R-CV rule 2, support-box far plate row, carrier c screw head | returned |
| P6i-sys | N1, N2 | recorded in spec notes |
| P6i-sys | Stall band text (gameplan items) | the Systems Engineer's own gameplan items 1 to 3 stand |
| Orchestrator | (p) firings, S1 column alternative | returned (the Designer's file does not answer them) |

Open items and owners:
1. S1 K4 150: column alternative (Designer signature) and the side-placer judge. Owners: The Designer, The Software Engineer.
2. S2 K4 37, S3 13, S4 22: unplaceable labels and the remaining clauses. Owner: The Designer (anchors, admissions). The S3 r10 base group of 11 controls depends on S3 K4.
3. S6 K4: drill_bush_in_c and load_stall_down (p). Owner: The Designer.
4. Callout leaders with no stub (multi-leader alias). Owner: The Software Engineer.
5. HELP-Z premise. Owners: The Software Engineer; the S3 socket bore value to The Designer.
6. RSEC, OMIT and R-HUB controls; R-CV rule 2. Owner: The Engineer, next pass.
7. SIBL-Z, B1, B2: confirm at the next full run.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6 and P6i lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) draw P6b (research/sean/cr_scratch/step1.5_engineer_draw_r1b.md): S6 r1 K7 71 to 0, K8 22 to 0, K4 51 to 5 (drill_bush_in_c, load_stall_down (p): Designer); S6-3 to S6-7 pass in the scratch acceptance copy (27, 44, 42, 10, 29, 18 links; S3-3 39). S1 r11, S2 r12, S3 r10, S4 r3 pass every check but K4 (150, 37, 13, 22). K4 placer landed in section views (judge 0.0056 / 0.0184 / 0.0136 s per call on S6 / S3 / S4, S6 build 30.7 s); plan and side placer judges off (S2 39 in 1462 s with it; S1 172 with it) pending the column alternative. Designer and Topologist items applied (hub D30, bores, rim pocket, node blocks, slotted stabilizer plan, strut centreline classes, ticks, race once, pattern and deferred-to-sketch not_drawn kinds, one generated hatch legend, steel-tube column texts); 44 new controls. Full --controls (not of record) 67 mismatches, 53 closed by selected reruns; open: the S3 r10 base group (11) and SIBL-Z, B1, B2 (record firings).
```
