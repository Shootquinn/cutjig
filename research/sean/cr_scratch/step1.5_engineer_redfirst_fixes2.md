## Corrections to the brief

1. **NEW 2 does not show on a whole-figure K7.** `CHECKS["K7"]` on S6 runs per Axes and ends on `inset_plan`, which has no groove rows, so `GROOVE_ROWS` is left empty and the guard reads nothing (MEASURED, p5f2 rf tree). The state is left behind by a K7 on the `section` sub-context, which is how GROOVE-Z2, GROOVE-B2 and the S6-VERD helpers call it. DRAW-Z2 runs K7 that way.
2. **The SWE's RUN-B and DRAW-B5 are Z-shaped.** Each one is clean on the fixed code and fires on the old code. They are registered as Zs: RUN-Z5 and DRAW-Z2 (DRAW-B5 is already taken). Each is red on the pre-change code.
3. **Brief item E: Topologist N1 is contained.** It is landed, not returned.
4. **Five K8 S3 fixture counts moved because of this pass's own C items.** These are K8-B55, B77, B78, B82 and B87. N1 takes the home switch body out of the section (3 issues gone). V2 adds barrel_socket_end next to the back_cap alternate hatch (+1 in B82 and in B87). Each is re-counted with its cause (section 3).
5. **The earlier export form `TEMP="$TMP"` left TEMP on C: for some in-process dry runs.** Two folders were created under C:\Users\UR\AppData\Local\Temp (lock_2zikzb30, sel_pw1with6). Both are deleted. 0 entries from this pass remain (MEASURED). Eight `sel_*` folders dated 2026-11-29 are still there; they predate this pass and were left as found.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p5f2\. Trees:
- pre: start-of-pass copy.
- rf: pre-change code with the new fixture module.
- rfc: live tree with the pre sketch_common.py.
- rfs: live tree with the pre s6_spec.yaml.
- del: live tree with the K7 groove branch deleted.
- dr: spec dry runs.

Scripts are in scripts\ and logs in work\.

## 1 Items

| Item | Raiser | Status | Change | Controls |
|---|---|---|---|---|
| A1 NEW 1 | SWE | closed | `builders.script_module` loads scripts by path and registers them in sys.modules. It is used by `_script_ctx`, `k8_b51`, `k4_ring_mass`, DRAW-B1, `_draw_guard` and DRAW-B3. `check_sketch.run_control` restores sys.path and the 4 script modules after each control (snapshot taken after `builders_module()`). `deps_run_s2` restores both in its `finally` | RUN-Z4, RUN-Z5 |
| A2 NEW 2 | SWE | closed | `GROOVE_ROWS` deleted. `sc.groove_rows(rows)` is passed per call (`assess_pair(..., groove=)`), from k7 and from checks_s1.s1_5b | DRAW-Z2 |
| A3 NEW 3 | SWE | closed | Partial file is `controls_results_partial_<UTC>_<pid>_<token>.json` (`run_id`, `partial_path`), written to .tmp then `os.replace`. The record path takes an O_EXCL `.lock` holding the pid for the run (a dead holder is taken over). RUN-B3, B4, B5 read the per-run names | SEL-Z3, ACC-B4 |
| A4 FIX 2 (b) | SWE | closed | B for the K7 groove measure branch | GROOVE-B3 |
| A5 FIX 2 (c) | SWE | closed | S6-VERD records issue identity for K4 to K8: `fixtures/s6_verd_issues.json` (multiset of issue texts with their Axes head). A new or missing issue is an S6-VERD issue. `write_s6_verd_issues()` regenerates it; no control writes it | S6-VERD-B2; S6-VERD-B re-counted 1 to 10 |
| A6 FIX 5 | SWE | closed | K4-B31 plant is relative (drawn z_S - 10). The K4 stack_z reason carries `off -10.00`. The reason is `['nut_station_start: label', 'against check_stack nut_z at start', 'off -10.00 (K4 stack_z)']` | K4-B31 (S3 base noise remains, section 3) |
| A7 FIX 7 | SWE | closed except the 22 base-noise controls | Retired-row plants re-planted and S3 fixture plants fixed (section 2) | as listed |
| B FIX 4 a, b | SE | closed | Weight a and b parallels each read `screw_x\|anchor_bearing_x` (S3 record anchor_bearing_c\|screw_c (SYM)) and `anchor_bearing_x\|anchor_x` (anchor_bearing_c\|anchor_c (SYM)). The l.2531 note reads "12 x M6 in tension, heads on the flange top" | S6-4-B6 |
| B FIX 1 | SE / Designer V1 | closed | roller_stud_c row with keys `stabilizer.stud_d` 12, `stud_nut_height` 8, `stud_nut_af` 19 (ASSUMED, Designer). Lateral chain roller_c\|roller_stud_c journal + roller_stud_c\|roller_carrier_c fastened. `spec_fixes`, `s6_fixed` and `_fx` deleted; S6-7-Z is on s6_live | S6-7-B6 |
| C V2, V3 | Designer | closed | S3 barrel_socket_end row; drill_tube\|back_cap G 0; stop-sleeve top plate pieces, keys and guide_c neighbour (Designer apply_s3.py) | K7-Z18, K7-B35 match |
| C V4 | Designer | closed | `liftsync.switch_bracket_thickness` 3 (ASSUMED). Bracket not_drawn changes to omit: hidden. Figure note reads "(hidden; lever drawn)" | BODYAX-B2 (the entry is judged) |
| C N1 | Designer | closed | New spec field `body_axes`. home_switch_c has `body_axes: [inset_plan]` and its lever stays in the section. not_drawn entry "home switch c body (section)" omit: hidden, `body_of: home_switch_c`. The fixture and script drawers skip the body (`sc.body_drawn`). sub_spec marks `body_out`. K5, K6, K8 and K9 skip the body, K7 drops its pairs, and K9 lints the premise (`body_axes_issues`) | BODYAX-Z, B1, B2, B3 |
| C V5, V6 | Designer | signed, no change | The spec already reads pinion\|drill_flange N (S1, S2). drill_bevel ticks_radial reads pinion.r_toe to gear.pitch_diameter / 2, count gear.tooth_count (s2_spec l.1184) | none |
| C V7 / R1 | Designer | landed, **pending the Topologist's co-sign** (`sc.STAND_IN_R1`) | `stand_in` on the 6 strut rows and the shape text. `sc.stand_in_issue` is reached from `zero_area_issue(row, a, rows)`. Premise: the named row is kind callout, its axes name the line's Axes, and leaders_to names a stand-in strut. The line has 2 points | K5SI-Z, B1, B2 |
| D NOTE 2 | Loftsman | closed | S6-8 premise (3): delta_rot is taken at the 10 N m core holding torque. At 20.1 N m the term is 0.1435 and the sum 0.407, report only (DERIVED) | text |
| E N1 | Topologist | closed (contained) | k5 on a SECTION_VIEW context whose stack frame_view is not the reflected one returns one issue, "section record not reflected". `REFLECTED_FRAME` is shared with `reflect_stack` | K5REF-Z, K5REF-B |
| E R1, N2 | Topologist | recorded for S6 r1; nothing drawn | R1: the pinion hub (vertices.hub_to unread; inner-bushing C pairs read F 8.498) goes to the Designer at S6 r1. N2: the section_full strut band is superseded at this revision by R1, which keeps the Line2D. It is open for the Designer and Topologist at S6 r1 / the designed-hanger revision | none |

## 2 Dry-run tables (MEASURED unless tagged)

Each table lists: premise; Z (live); B (live); value read; view; red evidence.

**A1 NEW 1.**
- Premise: no control binds a script from a frozen or temporary tree.
- Z: RUN-Z4 clean. Over DEPS-Z4, K4-Z9, Z27, B62 and B35 in one process: all match, and deps_tree is off sys.path. RUN-Z5 clean: _script_ctx s1 is bound to the live file.
- B: none (see Correction 2).
- Value read: sys.path and `sys.modules[...].__file__`.
- View: all script-drawn views.
- Red (rf):
  - RUN-Z4 fires 4: K4-Z9 KeyError 'place'; K4-B35 15 issues; deps_tree on sys.path; s2_plan bound to deps_tree (red_rf.log).
  - RUN-Z5 fires: s1_side_poses is bound to deps_tree ("draw_gear_section() missing ... 'rise'").
- Parallel run with DEPS (sel.log, 680 controls, 12 jobs): K4-Z9, B35, B62, Z27, DEPS-Z4 and RUN-Z4 all match yes.

**A2 NEW 2.**
- Premise: K7 leaves no module state.
- Z: DRAW-Z2 clean (no new patched constant; disk_status reads miss).
- Value read: `patched_callables` over sketch_common, check_stack, builders and s1_side_poses.
- View: S6 section Axes.
- Red (rf): fires 2, "K7 left patched ['sketch_common.GROOVE_ROWS']" and "bypass: patched sketch_common.GROOVE_ROWS".

**A3 NEW 3.**
- Premise: one partial file per run; one record run at a time.
- Z: SEL-Z3 clean (2 runs in the same second and pid give 2 files, each named in its console line).
- B: ACC-B4 fires ("exit 1", "locked by pid", "results written False").
- Red (rf):
  - SEL-Z3 fires: "1 partial file(s) for two runs: ['controls_results_partial.json']".
  - ACC-B4 clean: "exit 0 ... results written True".

**A4 FIX 2 (b).**
- Premise: groove pieces are measured as simple polygons, and only groove rows are.
- B: GROOVE-B3, v_insert drawn 8.0 low. It fires 2: v_insert\|race and race\|v_insert both read C, distance 3.130 mm, state F.
- Value read: pair_measure_nonconvex.
- View: section.
- Red, deletion tree (del): the reason is lacking, "non-convex piece in ['v_insert']; split it in the spec" (red_del.log). GROOVE-Z2 also fires there.

**A5 FIX 2 (c).**
- Premise: a K4 to K8 issue change on the faithful S6 moves S6-VERD.
- Z: S6-VERD clean on the record (K4 23, K5 0, K6 3, K7 226, K8 284 texts).
- B: S6-VERD-B2, drill_bevel\|support_box_c g_min 20. It fires 6, "K7: new issue [inset_plan] .../drill_bevel\|support_box_c G ... g_min 20" (4 poses + 2).
- View: all three Axes.
- Red (rf): S6-VERD-B2 is clean (verdict-only record).

**A6 FIX 5.**
- Premise: B reasons carry key names and deltas.
- B: K4-B31 reads "off -10.00 (K4 stack_z)".
- Value read: drawn z_S against check_stack nut_z at start.
- View: section.
- K4-B31 still reads 4 against 1 on the S3 r9 script base (3 anchor-record issues). It clears with the base noise.

**A7 FIX 7.** Each re-plant matches in the full run. For K4-B68, B69 and B83, the old fixtures read clean on the faithful drawing (0 firings on span_lt / load_comp_c), which is the red evidence for the re-plant.

| Control | Was | Now | Planted |
|---|---|---|---|
| K8-B112 | row gear, StopIteration | drill_bevel hatch popped, on the S3 fixture | 1 |
| K4-B68 | n3 on drill_top_block (retired) | back_cap piece placed so span_lt runs 1.0 under its top face, along 40 % of the leader | 1 |
| K4-B69 | motor23_c zorder 200 (lost) | motor23_c moved to the leader midpoint, zorder 200 | 1 |
| K4-B83 | o2 as drawn at r9 (lost) | motor23_c at 1/3 and pinion_c at 2/3 of the leader | 2 |
| K8-B60, B69 | standoff at z_S 330 / 315 (lost) | placed from the drawn anchor_c underside (+2, -10) | 1, 1 |
| K8-B85 | pinion_a footprint 0.34 into the band (lost on 1.5 geometry) | rows_s2 pinion_a, pinion_c: "(s2 pinion_c) plan x [-32.99, 33.00] lies in the section band" | 1 |
| K8-B54 | 141 | 164 (the 1.5 S3 rows mirrored) | 164 |
| K7-B37 | S3 r9 script base | S3 fixture base (K7 clean) | 1 |
| K7-B20 | 12, guide_tie_b reason | 35 (the turned 60 x 60 tube also reaches rail_a, carriage_a, ring, nut_housing_a and descent_arm at each pose; guide_tie_b retired) | 35 |

Expected residue is the 22 S3 base-noise controls (r9 script on the r10 spec): K8-Z17, Z18, Z22, B91 to B96, B113, B117, B119, B122; K4-Z8, B26 to B31, B36, B64. They clear at S3 r10 (P6).

**B FIX 4 (a, b).**
- Premise: each weight parallel reads the screw shoulder on the upper inner race, not the stall-down cover face.
- Z: S6-4-Z clean, 43 links (41 before).
- B: S6-4-B6, S3 record without anchor_bearing_c\|screw_c. It fires 3 (c link, screw_a\|anchor_bearing_a, screw_b\|anchor_bearing_b).
- View: chain (records).
- Red (rfs, pre spec): fires 1. The reason lacks the a and b links.

**B FIX 1 / V1.**
- Premise: the lateral link passes through a drawn stud.
- Z: S6-7-Z on s6_live clean, 28 links. Before, it failed with "roller_c\|roller_carrier_c 3.00 apart".
- B: S6-7-B6, stud not drawn. It fires 2.
- Value read: section_full stud D12 shank (tip + 81.5 to 108.5) and nut AF 19 x 8.
- K8 on S6: 279 to 284 (the Designer's +5, open renderer classes, recorded in s6_verd_issues.json). K7 226, unchanged.
- Red (rfs): S6-7-B6 reason lacks; S6-7-Z fires.

**C V2, V3.**
- Premise: a bond line is no contact error, and the stop sleeve hangs from a drawn plate.
- Z: K7-Z18 clean on the S3 fixture.
- B: K7-B35 fires 1 of 1.
- S3 fixture (dr, then live): K5, K6, K7, K8 and K9 read 0. K4 reads 25 (the fixture draws no labels, unchanged).

**C N1 / V4 (body_axes).**
- Premise: only the main Axes may be left out, and not_drawn carries an omit: hidden body_of entry whose samples are judged hidden.
- Z: BODYAX-Z clean (lever drawn in the section, body in the inset, K5 to K9 clean on home_switch_c).
- B1: entry removed. K9 fires 1 with the body_axes premise.
- B2: entry stretched over the lever span. K8 fires (h3), "56 of 546 samples behind the plane not occluded", the Designer's figure.
- B3: body drawn in the section. K9 fires 1.
- View: section and inset.
- Red (rfc, pre sketch_common): all four error (no `body_drawn`).

**C V7 / R1 (pending co-sign).**
- Premise: the callout is in the same Axes and leads to a stand-in strut.
- Z: K5SI-Z clean. S6 K5 reads 6 to 0, and the S6-VERD K5 verdict changes from fail to pass.
- B1: stand_in dropped on hanger_90_30. Fires 1, TP1.1-9.
- B2: callout_hanger removed. Fires 6.
- View: section_full.
- Red (rfc): K5SI-Z fires 6; B1 reads 6 against 1; B2 reason lacks.

**D.** S6-8-Z is unchanged: lateral 0.263, torque 0.071, sum 0.335. The premise text gains clause (3). No value is gated.

**E N1.**
- Premise: K5 reads the reflected record.
- Z: K5REF-Z clean (per-Axes K5 on S6).
- B: K5REF-B, unsplit k5 on S6. Fires 1, "section record not reflected".
- Red (rfc): 48 axis issues; reason lacks.

## 3 Runs

TMP and TEMP were set to D:/Unleashed Robotics/_scratch/cutjig/tmp for every recorded run (see Correction 5).

| # | Run | Result (MEASURED) |
|---|---|---|
| 1 | Families: `--only "RUN-*,DRAW-*,SEL-*,ACC-*,DEPS-*,K4-*,K5-*,K6-*,K7-*,K8-*,K9-*,GROOVE-*,S6-*,BODYAX-*,K5SI-*,K5REF-*,K5ADM-*,FACE-*,LINT-*,S3-*,S1-5b-*" --jobs 12` | 680 controls; Z 143/147, B 508/531, smoke 2/2; 361.5 s. 27 mismatches: the 22 base noise + K8-B55, B77, B78, B82, B87 (re-counted after, Correction 4). work\sel.log |
| 2 | Full `--controls --jobs 12` (not a run of record) | **845 controls; Z 192/196, B 626/644, smoke 5/5; 386.7 s; 4326.0 control-seconds; 22 mismatches**, exactly the S3 base-noise set in A7. work\full.log, wip\fixtures\controls_results.json |
| 3 | `--controls --fast --jobs 12` | **146 controls; Z 70/70, B 71/71, smoke 5/5; 0 mismatches; 65.7 s** |
| 4 | `s6 --rev 0` | K1, K2 (740 keys, 400 leaves, 68 expr), K3, **K5 now pass**, X1 (93 rows), SYM, SYM-P pass. K4, K6 to K9 and S6-1 to S6-11 are red (stub: absent); RPT is red. 13.7 s |
| 5 | `--stale` | 4 records, 93 key differences; deps 4 records, 0 exempt, 10 differences (the same count as P5f; s3_jackscrew_section.py now carries the body_axes skip) |

Every remaining mismatch is caused by the S3 r9 script drawing the r10 spec: K4 anchor-record misses, K4 p offsets, and K8 bevel tooth-rim and mirror issues (SWE R4). All 22 clear at the S3 r10 drawing.

SHA-256 (first 12; before = p5f2\pre):

| File | Before | After |
|---|---|---|
| check_sketch.py | 3c13d5da594b | 3616ab4f121c |
| checks_s1.py | a5cdc78fac8a | 46c351fa1793 |
| sketch_common.py | 711175bc5556 | 790b2731d600 |
| s3_jackscrew_section.py | fd24f8e066a8 | 53e9bd1cf440 |
| proposed_params.yaml | 77c07334b035 | 1aecf857c554 |
| s3_spec.yaml | 256da845fb38 | ac9d26bc2184 |
| s6_spec.yaml | 523cd7acedf7 | a1e38767a496 |
| fixtures/builders.py | e86fb9e6fde3 | 5cfe9d0cc589 |
| fixtures/manifest.yaml | 1ee83661c08e | dd4d1819bced |
| fixtures/fast.yaml | f419616b67a5 | 7f14672232d1 |
| fixtures/s3_fixtures.py | 5532efce866b | d38c7b44f97d |
| fixtures/s4_fixtures.py | 019a1ac2f3a1 | f60a3afbc84c |
| fixtures/s6_fixtures.py | 82f5c301609d | 202c67a9ddc1 |
| fixtures/s6b_fixtures.py | 45c0cd2048da | 5015678cc425 |
| fixtures/step0_fixtures.py | 463c644ccfa8 | 3bfe6a6ffdbd |
| fixtures/step14_fixtures.py | b690444389ac | 3c5cca783019 |
| fixtures/step14r2_fixtures.py | 46d676d32c9d | 543970a529de |
| fixtures/step15_fixtures.py | 1e890aadef1e | eeb47039971e |
| fixtures/step15f_fixtures.py | b29bb5e9856b | 69f243c36dc6 |
| fixtures/step15f2_fixtures.py | 7a9c4db7bea9 | 0a018f2b8969 |
| fixtures/step15f3_fixtures.py | new | 0cbf652d1c5a |
| fixtures/s6_verd_issues.json | new | 7111fe5bf5c1 |

Line endings:
- Every YAML file is LF.
- checks_s1.py, checks_s2.py, s3_jackscrew_section.py, s4_fixtures.py and step15f2_fixtures.py keep CRLF throughout.
- checks_s1.py had one mixed edit mid-pass, which was re-normalised to CRLF.

No other file under docs/sketches changed. Nothing was drawn, nothing was accepted, and no git command was run.

## 4 Open and to whom

1. **Topologist:** co-sign R1 (the stand-in admission; `sc.STAND_IN_R1` reads "pending Topologist co-sign"; K5SI-Z, B1, B2).
2. **Designer at S6 r1:**
   - Topologist R1 (pinion hub: vertices.hub_to unread, inner-bushing thrust pairs read F 8.498).
   - Topologist N2 (strut band; R1 keeps the centreline until the designed-hanger revision).
   - The Designer's NOTE 2 (guide_c to guide_block_od).
   - TP1.5c-9 (f) ticks and (g) race balls.
3. **S3 r10 (P6):** the 22 base-noise controls, re-counted and re-based on the r10 drawing with reasons as deltas (FIX 5 rule).

## 5 Gameplan lines to change

1. Detail 1.5, insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set" (line 376 as read today). Apply after research/sean/cr_scratch/step1.5_engineer_redfirst_fixes.md item 2.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) residual pass P5f2 (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes2.md): sketch scripts load by path and run_control restores sys.path and the script modules (RUN-Z4, RUN-Z5); K7 groove rows passed per call, no module state (DRAW-Z2); a partial results file per run and an O_EXCL lock on the record path (SEL-Z3, ACC-B4); K7 groove measure branch B (GROOVE-B3); S6-VERD records issue identity for K4 to K8 (fixtures/s6_verd_issues.json, S6-VERD-B2); weight a, b parallels read anchor_bearing_x|screw_x and anchor_bearing_x|anchor_x (S6-4-B6); F2 closed by roller_stud_c (stabilizer.stud_d 12, stud_nut_height 8, stud_nut_af 19, Designer V1; S6-7-B6; spec_fixes deleted); S3 barrel_socket_end and stop-sleeve top plate (Designer V2, V3); home-switch bracket omit hidden (V4); spec field body_axes, home switch c body in the inset only with a not_drawn body_of entry (Designer N1; BODYAX-Z, B1 to B3); stand-in strut admission R1 pending the Topologist's co-sign (K5SI-Z, B1, B2); K5 reflected-frame guard (Topologist N1; K5REF-Z, B); S6-8 premise (3) torque basis 10 N m, 20.1 N m report only (Loftsman NOTE 2). Residue: 22 S3 base-noise controls close at S3 r10.
```
2. Section "Harness checks" / tools paragraph (line 155 as read today), fragment.
Old:
```
`--only <id globs or check ids>` writes `wip/fixtures/controls_results_partial.json`, "PARTIAL, not a record"
```
New:
```
`--only <id globs or check ids>` writes `wip/fixtures/controls_results_partial_<UTC>_<pid>_<token>.json` (one name per run, written whole then moved into place; a full run holds an O_EXCL lock beside `controls_results.json` and a second record run is refused naming the holder pid; 1.5 (c) P5f2, SEL-Z3, ACC-B4), "PARTIAL, not a record"
```
3. Section "Harness checks", K5 row (line 170 as read today), fragment. Supersedes research/sean/cr_scratch/step1.5_designer_p5_recheck.md item 1.
Old:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1);
```
New:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1); 1.5 (c) R1, pending the Topologist's co-sign: a strut row carrying stand_in {callout, owner, retires} admits one two-point Line2D (its node-to-node centreline), premise the named row is a callout declared in that Axes leading to a stand-in strut, retired at the designed-hanger revision (Design Note 37 A12) (K5SI-Z, K5SI-B1, B2); K5 on a section context whose record is not reflected returns one issue (Topologist 1.5 (c) N1; K5REF-Z, B); a row's body_axes leave its body out of the main Axes only, with a not_drawn omit: hidden body_of entry (Designer 1.5 (c) N1; BODYAX-B1);
```
