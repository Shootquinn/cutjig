## Corrections to the brief

1. **Green is not reached on K4 in four sketches.** S1 r11, S2 r12, S3 r10 and S4 r3 pass every check but K4 (20, 5, 13, 30 issues). S6 r1 passes every check but S6-3 to S6-7, which fail on stale S1 r10 to S4 r2 certifiers only; in the scratch acceptance copy they pass (section 4). S6 K4 is 0 (MEASURED, final run e). The K4 issues left are anchors and admissions (Designer) and the S4 bore column (Software Engineer placer), section 1.
2. **The Designer's callout stubs and the Software Engineer's multi-leader callout conflict as written** (P6j-des 1.3 draws one stub Line2D per target under the callout id; P6j-swe 4.1 and CALL-B1 refuse any artist under the callout id). Applied: the harness form (no artist under the callout id, ink alias, legs from one start), with the Designer's `stub_at` point offered first among each target's anchors and its premise (the point lies on the target ink) checked. The leg is not required to end at `stub_at`: the iris and cutter-joint legs fail the leader rules there and end at the next anchor on the target (MEASURED, CALL-Z run 1). To the Designer and the Software Engineer.
3. **callout_hanger keeps one target (hanger_90_150), the Designer's value.** With two targets (P6b), the leg to hanger_210_270 crosses u = 0 (K4 n1) and runs 187.5 mm along leg 0 (K4 collinear) (MEASURED, run a). The two-leg path is exercised by CALL-Z2 and CALL-B3 on a planted two-target spec.
4. **The multi-leader alias applies only to callouts that draw no artist of their own.** S3's sync_callout and hold_callout draw their own dotted leaders and stub (accepted S3 form); aliasing them moved S3 labels onto the motors (run c). The rule scope is the S6 form; the S3 callouts are to the Software Engineer and the Designer if the convention is to cover them.
5. **TP-P6j-2 (drawn z hull against z_rule) is K6's existing test.** K6 compares every row's drawn z extent with its z_rule in every section Axes; the Topologist's plant (node_block_270 z_rule + 1) fires K6 "off 1.00" in section_full (MEASURED, ZHULL-B). The Topologist ran K7 and K8 only. ZHULL-Z and ZHULL-B register it; no new lint.
6. **R-CV rule 2 is written in a visible-crop form.** k3 now runs on every declared section Axes. On an Axes other than the first, an artist reaching above the crop passes when the Axes view ends at the crop and the artist is clipped by the Axes box; the first Axes keeps the data form. P6b returned the rule because section_full draws frame_upper_c and screw_c above the crop; in this form no piece cutting and no K6 change is needed. To the Topologist for signature.
7. **BUDGET-B2 fires on two S6 labels (pinion_c, race), not on an unplaceable label's least score** (S6 has no unplaceable label). The Z judges that no budget flag appears outside plan_xy and side_xz.
8. **The per-view FIGSIZE edit (Designer 1.9, 1.10) moved every record and fixture drawing.** The full run showed 21 mismatches from it (S1 of record at 14 x 30: K3-Z2, B8, B9, K4-Z29; S2 fixtures at 13 x 13: K4-Z3, B7 to B24, B34, B35, B63, RUN-Z4; MEASURED). The sizes are now per sketch (`FIGSIZE_SKETCH`, read through setup_figure(layout=<sketch>) and recorded on the figure for K3); record scripts and fixture drawers keep FIGSIZE. Reruns: clean.
9. **The faithful S6 fixture drew the inset pinion hub at w / 2 and ignored the spec crop.** The new hub lint fired on it (K5, 2 issues). The fixture now draws the hub at hub_d / 2 and applies the spec crop to both section Axes; s6_verd_issues.json is re-recorded (K4 23 to 22, K5 0, K6 0, K7 50, K8 331 to 332; the added K8 issue is carrier_screw_c inside roller_stud_c's outline on the fixture drawing, which draws beyond rows unsplit; the script drawing passes K8).

## 1 Per-sketch check table

Records in docs/sketches/wip/ (MEASURED, check_sketch.py on the live tree, final run f after the last harness edit, five in parallel; run e gave the same counts).

| Sketch | Record | Pass | Not pass (issues) | Wall |
|---|---|---|---|---|
| S1 r11 | s1_checks_r11.json | 18/19 | K4 (20) | 85 s |
| S2 r12 | s2_checks_r12.json | 17/18 | K4 (5) | 168 s |
| S3 r10 | s3_checks_r10.json | 15/16 (with SYM, SYM-P) | K4 (13) | 63 s |
| S4 r3 | s4_checks_r3.json | 13/14 | K4 (30) | 127 s |
| S6 r1 | s6_checks_r1.json | 19/24 (with SYM, SYM-P) | S6-3 (4), S6-4 (25), S6-5 (26), S6-6 (6), S6-7 (13), stale certifiers only | 108 s |

K4 left, by family (MEASURED, full lists from a debug build with every issue listed, p6c\dbgwip):
- S1 (20): ring at load, start, capture_end, park (leader within 0.51 and 0.91 mm of the ring_ear_b and ring_lobe_b corners, n2; 8); guide_b (n2 on bracket_guide_b and motor23_b, p on frame_upper_b; 9); stabilizer_ring at start (n3 and p on liftmotor_b; 2); 1 more n2. Every one is a label at its judge-off choice after 64 judge calls. With NP_BUDGET 400 S1 K4 is 16, with guide_b unplaceable at load and park (MEASURED, dry run b400). Owner: The Designer (ring and guide_b anchors; angled side candidates per P6j-des 1.9).
- S2 (5): drill_tube and screw_b unplaceable, their legs cross, screw_b leader through the base_plate text (i1), frame_upper_c end on the tie_post_c line (p). Owner: The Designer.
- S3 (13): anchor_c, nut_c, load_comp_c, load_tension_c unplaceable on the screw-c side; their fallback legs cross (now counted, P6j-des Correction 1); anchor-record and n2 issues of the same four. Owner: The Designer.
- S4 (30): collet, collet_105, slits, collar, washer, core_seat unplaceable in both figures (9), their legs cross (7), n1, n2, p and o2 on the same family. Owner: The Software Engineer (bore column, P6j-des 1.11, not dry-run, section 3).
- S6 (0).

## 2 Harness (P6j-swe) and Topologist rules

### 2.1 Fast tier, budget, judge budget

| Item | Change | Evidence (MEASURED) |
|---|---|---|
| 1.1 N1F | judge `only=`; `_n1f_issues(stop_first)`; N1F-B builds before setting the flag | treeF patch applied as is |
| 1.2 cache | step15d s6_script through builders.draw_cache; `fresh="build"` for PLC-B, SCORE-B | treeF patch |
| 1.3 DET | fast.yaml `full_only: {DET: ...}`; fast_issues skips it, refuses a non-family and a family also listed | FAST-Z clean; FAST-B4 fires 2 ("DET has no Z / no B"); FAST-B5 fires 1 ("also listed"); FAST-B5 on the pre-change fast_issues does not give the "also listed" reason |
| 1.5 budget | fast.yaml header: wall 150 s and 1400 control-seconds at 12 jobs; check_sketch prints the controls over 60 s when a --fast run is over budget (summary `fast_budget`) | section 6 |
| 2.1 judge budget | `NP_BUDGET` 64, `NP_BUDGET_VIEWS` ("plan_xy", "side_xz"), `NP_PLAN` True, `BUDGET_FALLBACK`. The budget holds in the first pass and in the placer passes; a label stopped in the passes keeps its choice (record `budget_stop`); a judge-off choice records `budget: true` and the call count; the record holds `judge_calls`. Section views keep the full search. | BUDGET-Z (S2) and BUDGET-Z2 (S1) clean; BUDGET-B1 fires 1 (frame_upper_c); BUDGET-B2 fires 2 (pinion_c, race in section_yz) |
| 2.2 S1 column alternative | s1_side_poses through place_plan_labels (both columns, predicted legs, judge with the budget); the park lift-stroke note is a free note | S1 K4 150 (P6b) to 20; S1 build 94 s |
| 2.3 side judge | NP_SIDE and the place_labels judge branch deleted (np_fail returns False) | record script draws unchanged |
| 2.4 PLC on S1, S2 | PLC-Z2: judge-placed labels (not unplaceable, no budget flag, no budget_stop) fire no K4 (n) to (p) | clean |

### 2.2 HELP region rule (P6j-swe 3)

step15d `_help` is the region rule with `HELP_SPLIT_BY` (back_cap: flange_bolts; drill_flange: flange_bolts, v_insert; iris_bevel: arc_insert), exact areas by coordinate compression. S3 back_cap socket band reads `drill.cap_plate_bore / 2` (Designer P6j-des 1.8, same edit). HELP-Z clean; HELP-B1 6 issues (128.500, 16.000, 12.000 mm2 under (a) and (b)); HELP-B2 (SPLIT_BY emptied) 6 issues (60.000, 262.000, 110.720 mm2 on S1 and S3) (MEASURED). Registered as HELP-Z, B1, B2.

### 2.3 Multi-leader callout (P6j-swe 4) and the Designer's stub_at

- s6_ring_gear: a callout row draws no artist (`CALLOUT_STUB_B` restores the pre-P6c stub for CALL-B1). `stub_points` evaluates each `stub_at` ([u, z_A] expressions or {frac} on the target Line2D) into `ax._sc_stub_at`.
- sketch_common `leader_own_row(gid, spec, ax)`: leg 0 of a callout that draws no own artist belongs to leaders_to[0], leg `label:<id>@<target>` to its target. Used by the placer (ink, anchors, angled candidates, rule (l) lines, judge), leader_issues, collinear_issues, leader_drawn_issues; K9 counts the `@` gids as the callout row's.
- `_callout_legs`: after the final layout each further target gets an empty annotation from the drawn start of leg 0; its anchor is the stub_at point, then anchor_candidates; first passing the judge and crossing no placed leader, else least score; record `legs`.
- K4 `callout_leg_issues`: no own artist; one leader per target; legs from one start within 0.05 px; each leg ends within NP_END_MM of its target's ink; stub_at point within TOL_Z of the target ink.
- judge (p): a leader whose row draws no ink in the Axes fires "end not on its row's ink" (before P6c the clause was silent).
- Controls (MEASURED, full run and reruns): CALL-Z clean; CALL-Z2 (two targets, structure) clean; CALL-B1 3; CALL-B2 3 ("not on its row's ink"); CALL-B3 1 ("1 leader for 2 targets"); STUB-Z clean; STUB-B 3.

### 2.4 SIBL self-contained (P6j-swe 5)

check_sketch.controls runs sibling_lint on the rows of each run (full manifest for siblings; in a partial run a sibling with no row is counted untested), prints it, writes `summary.sibling_lint`, and exits 1 on an issue. step15f5 reads fixtures/sibl_rows_k6.json (the 12 frozen K6 B rows) and the live K6 entries: SIBL-Z clean (132 pairs), SIBL-B1 1, SIBL-B2 1. SIBL-RUN-B (runner, temporary manifest, K6-B2 reason core_500): exit 1 with the sibling issue (MEASURED, 4.3 s).

### 2.5 K4 (b) on unplaceable legs (Designer P6j-des Correction 1)

leader_issues adds the fallback leg of an unplaceable label to the crossing test (`K4B_SKIP_UNPL` restores the pre-change skip). K4UNPL-Z (S6) clean; K4UNPL-B (unplaceable leg planted across drill_head's) fires 1; on the pre-change branch 0 (MEASURED, redfirst.log).

### 2.6 Topologist r1b

| Item | Change | Controls (MEASURED) |
|---|---|---|
| 1 rollers a, b | `{id: drill_tube, class: C, g_min: 0, kind: rolling, sym_of: roller_c}` on both; c_pair_axes_issues admits sym_of on (s1) z_rule and place equal but theta, thetas two indices of one key list; (s2) partner axis Z, place r_in 0, theta 0, round; (s3) ref\|b C of the same kind sharing an Axes | SYMOF-Z clean; B1 2; B2 1; B3 3; B4 2. B2 with the admission deleted reports "share no Axes", not (s1) |
| 2 N to F | 14 entries F, g_min 0 | NF-Z clean; NF-B 8 (stabilizer_ring\|hanger_210_270 overlap); with the pairs N (pre-change) 0 |
| FIX TP-P6j-1 | `cut_pair`: no plan-gap or plan-contact relief between two true-section rows (section_true, or section_class cut in a section view) at the three assess_pair call sites | CUTC-Z (S6, S3, S4 script drawings) clean; CUTC-B 1 (drill_bush_in_c\|pinion_c overlap); with CUTC_OFF 0 |
| NOTE TP-P6j-2 | K6 (Correction 5) | ZHULL-Z clean; ZHULL-B 1 |
| R-HUB cross-view lint (returned at P6b) | `hub_view_issues` in K5 (once per figure): per gear row with vertices.hub_h, the plan hub piece half-width and the section hub half-height equal hub_h in every Axes that draws a hub | RHUB-Z clean, hub measured in inset_plan, section and section_full for pinion_c and iris_pinion_c; RHUB-B (inset hub at w / 2) 2; with the lint off 0 |
| R-CV rule 2 (returned at P6b) | k3 on every declared section Axes (Correction 6) | RCV2-Z clean; RCV2-B (section_full top raised 200) 5; with CROPK3_MAIN_ONLY 0 |

## 3 Designer r1b

| Item | Disposition |
|---|---|
| 1.1 S6 legend | drill_bush_in_c label null, `legend_name: stub bushings` on the four bushing rows; hatch_legend_text appends row names for a material none of whose drawn cut rows is labelled. Drawn: "aluminium //, brass .. (lead-screw nut), bronze OO (stub bushings), PTFE oo (PTFE sleeve), steel \\". LEGEND-Z clean; LEGEND-B2 (no tail) 1; with LEGEND_TAIL_OFF 0 |
| 1.2 reaction arrow | `drill.reaction_arrow_length` 25 (ASSUMED); load_stall_down z_rule tip - 25 to tip in S3 and S6; S6 label_anchor_frac 0.4. Premise as K6 arrow-in-view (both arrow ends inside the Axes view): ARROWV-Z clean; ARROWV-B (35) 1; with ARROW_VIEW_OFF 0 |
| 1.3 stubs | Correction 2; callout_iris key null (no "NEMA 17"); cutter joint to drill_tube; hanger one target |
| 1.4 layout | FIGURE_LAYOUTS s6 as given; crop.section u -200 to 340; rod label_anchor_frac 0.1. S6 K4 0 |
| 1.5 N2 bands | withdrawn by the Designer |
| 1.6 hub in S1 and S3 (held) | S3: dry run (p6c\dryH) with iris_pinion_c drawn by pinion_section_pieces and its vertices: K1 to K3, K5 to K9, S3-1 to S3-3, X1 pass, K4 13 unchanged; landed. S1: returned (the side projection of a radial hub at theta 210 / 330 needs a projected-cylinder form the helper does not have; not dry-run) |
| 1.7 carrier c screw head (held) | dry run (p6c\dryS): row carrier_screw_c, beyond in section_full, head D13 x 5.5 at r 106, t -25 (place r_in sqrt(r² + t²), theta roller_angle[2] - atand(t / r)), C fastened on carrier c; overlay keys `stabilizer.carrier_screw_head_d` 13, `carrier_screw_head_h` 5.5 (ASSUMED, Designer); the not_drawn entry now names the x +25 screw and the shanks off_plane. S6 K1 to K9, X1, S6-1, S6-2, S6-8 to S6-11 pass; landed. Far plate: stays deferred (Designer) |
| 1.8 S3 column and socket bore | frame_upper_c steel-tube walls (steel hatch, key frame_upper.member_wall), labels and inset texts steel tube 60 x 60 x 4; socket band `drill.cap_plate_bore / 2`. column_top_c (held): returned, no view or crop draws the column above member_length_rail (S3 and S6 crops stop below it); a row needs its Axes named |
| 1.9 S1 | figsize side_xz 14 x 30; drill_bevel, iris_bevel, bore_ceiling labels null; screw_a label_side left; ring label_anchor_frac 0.5; column alternative per 2.1 |
| 1.10 S2 | figsize plan_xy 13 x 13; drill_bevel, iris_bevel labels null; centroid anchor (held): dry run (p6c\dryA) with `label_anchor: centroid` on frame_upper_b, frame_upper_c, descent_stop (a new anchor_candidates source: the footprint centroid of the row's largest closed piece, first; K4 (p) judges its NP_OTHER_MM premise): S2 K4 8 to 5, no new issue; landed. The ASME dot is not drawn |
| 1.11 S4 bore column (held) | returned to the Software Engineer: a third placer column inside a part outline is a placer change the Designer assigned to the Software Engineer; not dry-run |

## 4 PNG paths and the scratch acceptance dry run

PNGs (D:\Unleashed Robotics\cutjig\docs\sketches\wip\, written by the scripts' main):
- s6_ring_gear_r1.png
- s1_pose_load_r11.png, s1_pose_start_r11.png, s1_pose_capture_end_r11.png, s1_pose_park_r11.png
- s2_plan_r12.png
- s3_jackscrew_section_r10.png
- s4_base_section_r3.png, s4_liner_section_r3.png

Scratch acceptance dry run (copy D:\Unleashed Robotics\_scratch\cutjig\open15\p6c\dry\sketches; S1 r11, S2 r12, S3 r10, S4 r3, S6 r1 marked accepted with p6\dbg\force_accept.py, waived checks named; --params live, --overlay the copy's; logs p6c\logs\dry_s3.log, dry_s6.log; MEASURED):
- S3-3 passes, 39 links, local segment.
- S6-3 torque 27, S6-4 weight 44, S6-5 stall_down 42, S6-6 stall_up 10, S6-7 lateral 29, S6-9 iris 18 links. All pass.

## 5 Reported items

RPT passes on all five (MEASURED). Values as in the P6b file, section 5. S1 mass report r11 re-run: unchanged (W 71.33 kg).

## 6 Runs with selections

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp and PYTHONDONTWRITEBYTECODE=1 for every process. C:\Users\UR\AppData\Local\Temp held 205 entries at the start and 203 at the end; no tmp* entry is dated this session (the newest tmp* is 2026-11-29 17:21) (MEASURED). Logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p6c\logs\. Pre-change copies: ...\p6c\pre\.

1. Sketch runs a to e (S6 a, b; all five c; S3 d; all five e); debug builds with every issue listed (dbg_*.log); dry runs dryH (S3 hub), dryA (S2 centroid), dryS (S6 screw head), b400 (S1 budget).
2. Selected controls before the full run, through p6c\runfx.py (fx_*.log): every step15e control, HELP, FAST-B4/B5, SIBL; pre-change branches in redfirst.log.
3. Full --controls (not a run of record; no other agent running controls; my sketch runs stopped): Z 215/223, B 653/707, smoke 5/5, wall 648.3 s, 7349.4 control-seconds at 12 jobs; sibling_lint 11 issues over 37672 pairs (MEASURED, logs\full.log). 62 mismatches, by cause:
   - 21 from the per-view figsize (Correction 8): fixed; rerun1 and rerun2 clean.
   - S3 iris pinion hub on the S3 fixture drawer (K5-Z4, Z6, Z7, B25, B33 to B48): the fixture drew the old trapezoid against the new vertices (TP1.5c-9 e). s3_fixtures draws it by pinion_section_pieces; rerun1 clean.
   - K8-B54 164 to 166 (the mirrored S3 plant with the hub pieces): re-planted 166.
   - RSP-B1 4 to 5 and RSP-B3 120 to 122: K7 now judges the hub and unsplit pinion pairs with no plan relief (TP-P6j-1): re-planted.
   - K5SI-B1 (dropping stand_in on hanger_90_150 also left callout_hanger leading to no stand-in): re-planted on hanger_210_270.
   - SCORE-B (S6 has no unplaceable label since P6c): SCORE-Z and SCORE-B judge the S3 r10 script drawing (four unplaceable labels); SCORE-Z keeps S6 too.
   - BUDGET-B2 3 issues (back_cap, pinion_c, race): planted 3.
   - sibling_lint: LEGEND-B and LEGEND-B2 cross-matched (reasons sharpened: "bronze xx"; "bronze OO, PTFE oo"); SIBL-B1 against SIBL-RUN-B (RUN-B reason now "post-pass names K6-B2 against K6-B2b"); K5SI-B2 (closed by the re-plant); K4-B35 and B48 (closed by the figsize fix).
   - Open (12, as at P6b): the S3 r10 base group K4-Z8, B26, B28 to B31, B36, B64, B83, K8-B119 (the S3 base drawing is not K4-clean, 13 issues), and the sibling issue K4-B27 against B28, B30, B31, B36, B64 on the same drawing.
   - Reruns (MEASURED): rerun1 (73 selected) Z 10/12, B 48/60, open the S3 group plus K3-Z2, B8, B9 (S1 of record judged against the S1 sketch size) and K8-B54; rerun2 (9 selected, after K3 reads the size the figure was drawn for and the K8-B54 re-plant) all match, sibling_lint 0; rerun3 (jobs 1) RCV2-Z, RCV2-B, K4UNPL-Z, B, STUB-Z, CALL-Z all match after the fix in item 4.
4. --controls --fast: Z 92/93, B 95/95, smoke 5/5, 193 controls, wall 257.7 s, 1909.9 control-seconds (MEASURED, logs\fast.log). Over the 150 s / 1400 budget; controls over 60 s: BUDGET-B1 181.7, BUDGET-Z 139.8, K4UNPL-Z 94.9, K4UNPL-B 94.3, STUB-Z 91.7, CALL-B3 89.4, STUB-B 88.6, PLC-B 86.9, ARROWV-B 86.8, RHUB-B 85.6, CUTC-Z 76.6 s. To the Software Engineer (full_only or a ruling that they stay; each S6 script control waits on one S6 build per worker). Mismatch: RCV2-Z, which read the drawing RCV2-B had mutated (step15d s6_script returns the per-process cached object when fresh is False); RCV2-B and K4UNPL-B now take a copy (fresh=True); rerun3 clean. sibling_lint 0 issues, 2 same_firing pairs untested (partial run).
5. --stale (MEASURED): 4 records, 93 key differences (S1 r10 24, S2 r11 25, S3 r9 41, S4 r2 3); deps 4 records, 0 exempt, 11 differences; X1 passes, 93 shared rows.
6. Changed files:

| File | SHA-256 first 12 |
|---|---|
| check_sketch.py | 7ebb8d9cee92 |
| checks_s6.py | 0db91e805939 |
| s1_side_poses.py | 0a1ffe712600 |
| s2_plan.py | 30f619f9b6bd |
| s3_jackscrew_section.py | df8f60774d31 |
| s6_ring_gear.py | ab1ffb6b2e0d |
| sketch_common.py | 4c1407beaba1 |
| proposed_params.yaml | 496c72deb66d |
| s1_spec.yaml | 80b4905ada7c |
| s2_spec.yaml | 4142d0736d2f |
| s3_spec.yaml | 80c1e37b5acd |
| s6_spec.yaml | 0fb176b3f6ad |
| fixtures/s3_fixtures.py | 4e67e7ecfbec |
| fixtures/s6_fixtures.py | e1a72825b6d7 |
| fixtures/step14_fixtures.py | be155f2d3dfe |
| fixtures/step15d_fixtures.py | d3765484c591 |
| fixtures/step15e_fixtures.py | new, 6b72ba58e65f |
| fixtures/step15f3_fixtures.py | a55e194197e9 |
| fixtures/step15f5_fixtures.py | 0675272cf5b4 |
| fixtures/fast.yaml | 9f1433c058dd |
| fixtures/manifest.yaml | 15bcf76008ba (934 entries, 38 added) |
| fixtures/s6_verd_issues.json | re-recorded, bb485bc50ae2 |
| fixtures/sibl_rows_k6.json | new, d07e3fbb14bc |

   s4_spec.yaml, checks_s1 to checks_s4, check_stack.py and builders.py are unchanged. YAML is written LF.

## 7 Closed or returned, per input

| Input | Item | Status |
|---|---|---|
| P6j-swe | 1.1 N1F, 1.2 cache, 1.3 DET full_only, 1.5 budget | closed (FAST-B4, B5) |
| P6j-swe | 2.1 judge budget, 2.2 S1 section placer, 2.3 side judge retired, 2.4 BUDGET, PLC-Z2 | closed |
| P6j-swe | 3.1 to 3.3 HELP region rule, S3 socket band | closed |
| P6j-swe | 4.1 to 4.4 multi-leader callout | closed in the S6 form; S3 callouts and the stub_at leg end returned (Corrections 2, 4) |
| P6j-swe | 5.1 to 5.3 SIBL post-pass, frozen rows, SIBL-RUN-B | closed |
| P6j-swe | 6 C: entries | no action |
| Designer C1 | K4 (b) on unplaceable legs | closed (K4UNPL-Z, B) |
| P6j-top | 1 sym_of, 2 N to F, TP-P6j-1, TP-P6j-2 | closed (TP-P6j-2 as K6) |
| P6j-top / P6b | R-HUB cross-view lint, R-CV rule 2 | closed; rule 2 in the visible-crop form, to the Topologist (Correction 6) |
| P6j-des | 1.1, 1.2, 1.4, 1.8 (column, socket), 1.9, 1.10 (figsize, labels) | closed |
| P6j-des | 1.3 stubs | applied in the harness form (Correction 2) |
| P6j-des | 1.6 hub S3 | closed (dry run clean) |
| P6j-des | 1.6 hub S1, 1.8 column_top_c, 1.11 S4 bore column | returned |
| P6j-des | 1.7 carrier c screw head, 1.10 centroid anchor | closed (dry runs clean); far plate stays deferred |

Open items and owners:
1. K4: S1 20 (ring, guide_b, stabilizer_ring anchors), S2 5, S3 13 (screw-c family). Owner: The Designer.
2. K4 S4 30: bore column. Owner: The Software Engineer.
3. Callout leg end at stub_at, S3 callout form. Owners: The Designer, The Software Engineer.
4. R-CV rule 2 visible-crop form: Topologist signature.
5. s6_verd_issues.json re-recorded (one K8 fixture issue added): signature of the Software Engineer.
6. Fast tier over budget (257.7 s, 1909.9 control-seconds): the 11 controls over 60 s. Owner: The Software Engineer.
7. The S3 r10 base group of 12 controls and the K4-B27 sibling issues wait on S3 K4.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6, P6i, P6b and P6j lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) draw P6c (research/sean/cr_scratch/step1.5_engineer_draw_r1c.md): S6 r1 passes every check but S6-3 to S6-7 (stale certifiers; in the scratch acceptance copy S3-3 39, S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29, S6-9 18 links, all pass); S1 r11, S2 r12, S3 r10, S4 r3 pass every check but K4 (20, 5, 13, 30). Harness: judge budget 64 in plan and side views (S1 through the section placer, side judge retired), fast.yaml full_only DET and the 150 s / 1400 budget line, HELP region rule, multi-leader callout by ink alias with the Designer's stub_at points, sibling_lint as a run post-pass and on frozen K6 rows, K4 (b) on unplaceable legs, sym_of, hanger pairs F, no plan relief between true-section rows, cross-view hub lint, k3 on every section Axes, per-sketch figsize. Designer items landed, with the S3 hub, the carrier c screw head and the S2 centroid anchor after clean dry runs; S1 hub, column_top_c and the S4 bore column returned. 38 new controls. Full --controls (not of record) 62 mismatches, 50 closed by reruns; open the S3 r10 base group (12). --fast 257.7 s, over the 150 s budget (11 controls over 60 s, to the Software Engineer).
```
