## Corrections to the brief

1. **TP1.5c-8 does not hold on the live K5.** K5 runs per Axes on the reflected section record (`sketch_common.reflect_record`: theta' = 90 - theta, normal along y'). In that frame `|sin t'| > |cos t'|` is the Topologist's `|a . n| > |a x n|` for the true normal X. On the faithful S6 drawing the pre-change K5 reads no axis-X projection issue on the 13 radial rows (MEASURED, work\s6full_pre.txt). The Topologist's rule applied to the reflected record turned all 13 rows to "needs circle": about 40 issues on S6-FULL and 20 K5 control mismatches in S1 to S3 (MEASURED, work\s6full_1.txt). Reverted; returned (section 5).
2. **Orchestrator note 1 (S2-3): the two texts are one rule.** The Loftsman measures the pitch point as r_heel_edge - a_p sin(gamma_p) against R. The Designer measures the heel edge against R + a_p sin(gamma_p). These differ only by moving one term across the inequality. Applied: the Loftsman's expression (`heel_offset`), the Designer's geometry text (the heel edge is the Gleason blank back face), and the rule scope over all six pinions.
3. **The 202 K-family count was 222 at this pass's start** (K5 41, not 22). The K5 extra came from my TP1.5c-8 edit, which ran during the sub-run (MEASURED, p5f\b\run0.log). It is reverted (Correction 1).
4. **Systems Engineer FIX 1 (F2 roller stud) sets design values.** These are `stabilizer.stud_d` 12 and `stud_nut_height` 8, both ASSUMED by the Systems Engineer. They go to The Designer (brief rule) and were not applied. `s6_fixtures.spec_fixes` keeps the F2 line; S6-7-Z still reads the F2-fixed spec.
5. **Designer FIX 2 and Systems Engineer FIX 2 give different values.** They differ on `pinion.iris_motor_shaft_length` (21 against 24) and the motor-to-coupling `g_min` (6 against 5). The Designer owns values: 21 and 6 applied. The link forms are identical.

## 1 FIX table

Dry-run trees: D:\Unleashed Robotics\_scratch\cutjig\open15\p5f\dr (spec edits before applying), rf (pre-change code with the live specs and fixtures), rf2 (pre-change tree with the live fixtures and manifest). Scripts: p5f\scripts. Work logs: p5f\work. Sub-run scratch: p5f\b (K families) and p5f\fk (branch Bs).

| Raiser | FIX | Dry run | Change | Control | Status |
|---|---|---|---|---|---|
| Loftsman | FIX 1 (S2-3 premise) | Patched, 6 pinions: Z clean, pitch points 168.000 (MEASURED, Loftsman p5l\dr; re-run live, sel1.log). On the pre-change code: Z fires +0.83, B2 clean (rf_new.txt) | checks_s2.s2_3: `heel_offset` subtracted from the heel-edge radius; docstring, module text, SOURCES. s2_spec S2-3: six pinions, `heel_offset`, source with the Designer geometry. CRLF kept (403 CR) | S2-3-Z desc; S2-3-B1 planted 6, reason 167.49; **S2-3-B2** new (step15cf_fixtures.s2_3_b2), fast tier | closed |
| Designer | FIX 3 (S2-3) | as Loftsman FIX 1 (one rule, Correction 2) | as above | as above | closed |
| Loftsman | FIX 2 (S6-8 text) | S6-8-Z reads torque term 0.071, sum 0.335 (MEASURED, s6full_3.txt) | s6_spec S6-8 models drawn_box_ring, designer_steel_tube, B[1]; s6_guide_deflection; overlay top_restraint_min source (Designer NOTE 1) | text | closed |
| Loftsman | FIX 3 (S6-2 B text) | S6-2-B3 reads 5.71 | s6_spec S6-2.B[2] "5.71 on the drawn corners"; apex_estimates text per NOTE 1 | text | closed |
| Designer | FIX 1 (F1 stop-sleeve top plate) | dr tree: S6-6-Z clean, 10 links (MEASURED, work\dry1.txt) | overlay `jackscrew.stop_plate_thickness` 5, `stop_plate_bore` 18 (ASSUMED, Designer); stop_sleeve_c keys, two section_u plate pieces, shape; guide_c neighbour stop_sleeve_c C fastened; screw_c source. spec_fixes F1 line deleted (note 4); S6-6-Z on s6_live | **S6-6-B3** (plate removed: "stop_sleeve_c\|guide_c not certified", "1.50 apart"); red: S6-6-Z fires on the pre-change tree (rf2) | closed |
| Designer | FIX 2 (F3 NEMA 17 shaft) | dr tree: S6-9-Z clean, 18 links | overlay `pinion.iris_motor_shaft_length` 21 (ASSUMED, Designer); row motor17_shaft_c; four motor/coupling neighbours G, g_min 6, plus the shaft C/N neighbours; not_drawn and figure_note entries deleted; part list; iris chain stator-to-rotor declared + shaft-to-coupling fastened. spec_fixes F3 line deleted; S6-9-Z on s6_live | **S6-9-B5** (shaft not drawn); red: S6-9-Z fires on rf2 | closed |
| Systems Engineer | FIX 2 (F3 form) | as Designer FIX 2 | link form applied once (orchestrator note 1); values from the Designer (Correction 5) | S6-9-B5 | closed |
| Systems Engineer | FIX 3 (NEMA 23 form) | dr tree: S6-3-Z 27 links, S6-9-Z 18 links | torque motor23_c\|motor_shaft_c declared + motor_shaft_c\|drill_coupling_c fastened; iris drill_coupling_c\|motor_shaft_c + motor_shaft_c\|motor23_c declared; motor_shaft_c chain [torque, iris] | **S6-3-B3** (motor_shaft_c not drawn); red: clean on rf2 | closed |
| Systems Engineer | FIX 4 (anchor split) | dr tree: S6-4 41 links, S6-6 10, S6-7 27; LINT-Z 0 | weight, stall_up, lateral moment: screw_c\|frame_upper_c replaced by four S3 record links (anchor_bearing_c\|screw_c, anchor_bearing_c\|anchor_c, anchor_c\|bracket_anchor_c, bracket_anchor_c\|frame_upper_c) | **S6-6-B4** (S3 record without anchor_bearing_c\|screw_c; also SW FIX 1 tag g); red: fires on rf2 for F1, not for the pair (reason lacks) | closed |
| Systems Engineer | FIX 5 (declared + record certifier) | S6-3, -4, -5, -6, -7, -9 Z clean on fresh records (sel1.log) | lint in checks_s6.chain_spec_issues; core_750\|collet certifier declared text (torque, lateral); core_100\|carrier, carrier\|collet face_record (torque, lateral) | **LINT-B5**, **S6-3-B4** (S4 record without the two pairs); red: LINT-B5 clean on rf, S6-3-B4 clean on rf2 | closed |
| Systems Engineer | FIX 1 (F2 roller stud) | not run | none: sets `stabilizer.stud_d` 12 and `stud_nut_height` 8 (design values) | none | sent to The Designer (section 5) |
| Systems Engineer | FIX 6 (S3-1 case-flag lint) | fork sel2.log | checks_s3.case_flag_issues: the static_lateral clause reads loads()["tension_per_screw"] > 0 | **S3-1-Bt1, Bt2, Bt3** (fork) | closed |
| Systems Engineer | FIX 7 (S3-3 form) | fork sel2.log | absent or other `form` is a spec error; cross_record reader deleted; texts stall-down | **S3-3-Bform** (fork) | closed |
| Topologist | TP1.5c-1 (K8 face_rises, taper) | FACE-Z clean live; FACE-Z fires on rf (MEASURED, rf_new.txt) | sketch_common: tooth_rim_pieces; face_rises_issue reads the unique slanted edge of each four-vertex non-rectangular piece (premise: exactly one, else an issue); K8 taper reads the non-rectangular pieces (pinion six-vertex outlines kept, rectangles out) | **FACE-Z**, **FACE-B** | closed |
| Topologist | TP1.5c-2 (tooth piece by toe corner) | S6-2-Z2 clean live, fires on rf | checks_s6._tooth_face: the piece with an off-plane corner at gear.toe_tip_r | **S6-2-Z2** (P1, draw order) | closed |
| Topologist | TP1.5c-3 (race contact sense) | GROOVE-B4 to B6 fire live, clean on rf | checks_s6.ball_seat_issue: contact set at r within TOL_C; sign((c - o) . z) = groove seat side; V contacts on both flanks; sketch_common.groove_seat_side | **GROOVE-B4** (P2), **B5** (P3), **B6** (P4) | closed |
| Topologist | TP1.5c-4 (groove premise) | GROOVE-Z3 clean live; Z3, B7, B8 error on rf (no reader) | groove_section_polys raises on section_arc.open other than underside and on a V end point off the top face; groove_seat_side | **GROOVE-Z3**, **B7**, **B8** | closed |
| Topologist | TP1.5c-5 (spin) | RPT on s6_live: drill dz +28.00, -6.00; iris dz -28.00, +6.00 (MEASURED) | RPT s6_spin (checks_s6.spin_text, reported only); S6-11 rule text | reported, no gate | closed |
| Topologist | TP1.5c-6 (face load sense) | S6-4-B5, S6-5-B8 fire live, clean on rf | face links carry `face.upper`; face_issue(upper); lint: S6 face link without upper; open chain main-path upper = pair[0] | **S6-4-B5** (P6), **S6-5-B8** (P5), **LINT-B7** | closed |
| Topologist | TP1.5c-7 (cap hangs on the bolts) | S6-4-Z clean, 41 links | weight back_cap\|flange_bolts thread + flange_bolts\|drill_flange fastened ("12 x M6 in tension") | **LINT-B6** (the pre-fix face link: upper not load-side); link text to the Systems Engineer | closed (text to sign) |
| Topologist | TP1.5c-8 (K5 parallel test) | Rule applied to the reflected record: about 40 S6-FULL issues and 20 K5 control mismatches (MEASURED) | reverted; axis_parallel docstring states the reflected frame | none | returned to the Topologist (Correction 1) |
| Topologist | TP1.5c-9 (a) pitch | K5ADM-Z clean live, fires on rf | sketch_common.pitch_sub_issues | **K5ADM-B1** | closed |
| Topologist | TP1.5c-9 (b) pin | same | pin_sub_issues; s6_spec pin.through: rod | **K5ADM-B2** | closed |
| Topologist | TP1.5c-9 (c) groove pieces | same | section_piece_admission (c) | **GROOVE-B2** | closed |
| Topologist | TP1.5c-9 (d) gear section rectangles | same; S1, S3 K5 Zs clean after the spec field | section_piece_admission (d) in side and section views; `section` field added to the S1 and S3 iris_bevel rows (from s6_spec) | **K5ADM-B3** | closed |
| Topologist | TP1.5c-9 (e) pinion hub | same | section_piece_admission (e): the pinion outline equals its spec vertices outline. The fixture draws the six-vertex outline, so the "trapezoid + hub" form in TP1.5c-9 (e) is not taken | **K5ADM-B4** | closed (form differs, section 5) |
| Topologist | TP1.5c-9 (f) section ticks | not run: the fixture draws no ticks, and S6 r1 draws them | none | none | open (S6 r1) |
| Topologist | TP1.5c-9 (g) race balls without a body | not run: S6-11, K6 and K7 read the race body rectangle | none | none | open; S6-VERD lists the race rectangle as a fixture shortcut |
| Software Engineer | FIX 1 (24 branches) | p5f\fk\del (all branches deleted): each new B clean or reason/count lost (fk\del.log) | none deleted (all reachable) | 20 S6 Bs (S6-1-Ba to Bd, S6-2-Br, Bw, S6-3-Bh, Bq, S6-4-Bf, S6-5-Bi, Bo, Bn, S6-6-Be, Bp, S6-7-Bj, Bs, S6-9-Bk, S6-10-Bl, S6-11-Bm1, Bm2); tag g = S6-6-B4; t1 to t3 = S3-1-Bt1 to Bt3 | closed |
| Software Engineer | FIX 2 (groove type in K5, K7; S6-FULL verdicts) | GROOVE-Z2 clean live, fires on rf | K5 (c); K7: groove rows measured as simple polygons (pair_measure_nonconvex, GROOVE_ROWS), non-convex on both sides still refused; S6-VERD records the per-check verdicts with classification | **GROOVE-Z2**, **GROOVE-B2**, **S6-VERD**, **S6-VERD-B**; GROOVE-B kept (GROOVE-B3 not written) | closed except the K8 convention-4 converse on the multi-Axes figure (open, section 5) |
| Software Engineer | FIX 3 (duplicate keys, every YAML) | live params, overlay and five specs: 0 duplicates (MEASURED) | sketch_loader.SpecDict (.path, .duplicates); Params.params_duplicates; K2 names "<file> duplicate key" | **DUPKEY-B2** (s6_spec copy), **DUPKEY-B3** (params copy); red: clean on rf | closed |
| Software Engineer | FIX 4 (S3-3 cross_record) | fork | branch deleted; `_records` kept (step15_fixtures l.279 reads it); S3-3 temp dirs gone | S3-3-Bform | closed |
| Software Engineer | FIX 5 (reason texts) | sub-run p5f\b | K2-B4 / B5 reasons as key names and deltas; K4, K5, K7, K8 reasons re-based | reasons | closed for the re-based controls |
| Software Engineer | FIX 6 (DEPS-Z4) | sub-run | deps_run_s2 reads the frozen s2_spec_r11.yaml and s2_plan.py (fixtures/deps_tree) | DEPS-Z4 clean | closed |
| Software Engineer | FIX 7 (202 mismatches) | see section 3 | see section 3 | see section 3 | partly closed (section 3) |
| Software Engineer | NOTE 1 | n/a | s6_fixtures: tempfile, `_new_tmp`, `_cleanup_tmp`, `_records_dir` and atexit deleted; docstring | n/a | closed |
| Software Engineer | NOTE 2 | fork | cap_key required while a stall_up case exists | S3-2-Bcap | closed |
| Software Engineer | NOTE 4 | GROOVE-Z, S6-5-Z clean after | section_poly and section_arc radii as race.* / drill.* expressions | n/a | closed |
| Software Engineer | NOTE 5 | n/a | spec_fixes keeps F2 only; S6-6-Z and S6-9-Z run on the live spec | n/a | partly (F2 open) |
| Designer | NOTE 1 (top_restraint_min text) | n/a | overlay source reads 0.071 / 0.335 | text | closed |
| Designer | NOTE 2 (guide_c on guide_block_od) | n/a | none (no drawn change; next S6 spec edit) | n/a | open |

## 2 Controls added

All MEASURED on the live code (work\sel1.log, fk\sel2.log, b\pass2_final.log, work\full.log). "Red" is the result on the pre-change code. rf = pre-change code with the live specs and fixtures; rf2 = the pre-change tree with the live fixtures; fk\del = branch deletion; b\redfirst2.log = the pre-change sketch_common.

| ID | Planted | Reason substring (first) | Red on pre-change code |
|---|---|---|---|
| S2-3-B2 | 6 | pitch point r 167.17 vs gear pitch radius 168.00 (off -0.83) | clean (rf) |
| S6-2-Z2 (Z) | - | - | fires: teeth not drawn up (rf) |
| S6-3-B3 | 1 | chain torque: motor_shaft_c\|drill_coupling_c not certified | clean (rf2) |
| S6-3-B4 | 2 | chain torque: core_100\|carrier not certified | clean (rf2) |
| S6-4-B5 | 1 | chain weight: drill_stub_c\|drill_bush_in_c not certified; face sense: drill_stub_c not above | clean (rf) |
| S6-5-B8 | 1 | chain stall_down: iris_stub_c\|iris_bush_out_c not certified; face sense: iris_bush_out_c not above | clean (rf) |
| S6-6-B3 | 1 | chain stall_up: stop_sleeve_c\|guide_c not certified; 1.50 apart | the plant is the pre-change spec; S6-6-Z fires on rf2 |
| S6-6-B4 | 1 | chain stall_up: anchor_bearing_c\|screw_c not certified; pair anchor_bearing_c\|screw_c absent | reason lacks (rf2: the chain never reads the pair) |
| S6-9-B5 | 1 | chain iris: motor17_shaft_c\|iris_coupling_c not certified | reason lacks (rf2) |
| S6-VERD (Z) | - | - | new harness control; S6-VERD-B shows a verdict move |
| S6-VERD-B | 1 | S6-2: fail against pass | the B is the S6-2-B2 plant; the control did not exist before |
| GROOVE-Z2 (Z) | - | - | fires: non-convex refusal and K5 polygon (rf) |
| GROOVE-B2 | 1 | groove piece differs from groove_section_polys | fires 14, reason lacks (rf) |
| GROOVE-Z3 (Z) | - | - | error: no groove_seat_side (rf) |
| GROOVE-B4 | 1 | seat side -; V seat contacts on 0 flank(s) | clean (rf) |
| GROOVE-B5 | 1 | seat side + | clean (rf) |
| GROOVE-B6 | 1 | V seat contacts on 1 flank(s) | clean (rf) |
| GROOVE-B7 | 1 | section_arc open 'top' has no drawer | error (rf) |
| GROOVE-B8 | 1 | section_poly last point, not on the top face | error (rf) |
| FACE-Z (Z) | - | - | fires: iris_bevel face_rises dz +0.00, taper on the rim rectangle (rf) |
| FACE-B | 2 | iris_bevel face_rises inward; iris_bevel taper narrows up | fires on both codes; the red evidence is FACE-Z (TP1.5c-1) |
| K5ADM-Z (Z) | - | - | fires 15 (rf) |
| K5ADM-B1 | 2 | pitch on drill_bevel: slope | clean (rf) |
| K5ADM-B2 | 1 | pin on iris_flange: centre u | reason lacks (rf) |
| K5ADM-B3 | 2 | gear rectangle is no piece of the row's section field | reason lacks (rf) |
| K5ADM-B4 | 1 | pinion outline differs from its spec vertices | reason lacks (rf) |
| LINT-B5 | 1 | core_750\|collet spec error, kind declared with a S3 certifier | clean (rf) |
| LINT-B6 | 1 | back_cap\|drill_flange load sense, upper drill_flange is not the load-side member | clean (rf) |
| LINT-B7 | 1 | support_box_c\|ring_lobe_c spec error, S6 face link without face.upper | clean (rf) |
| DUPKEY-B2 | 1 | s6_spec.yaml duplicate key features[; section (lines | clean (rf) |
| DUPKEY-B3 | 1 | params.yaml duplicate key | clean (rf) |
| S6-1-Ba, Bb, Bc, Bd; S6-2-Br, Bw; S6-3-Bh, Bq; S6-4-Bf; S6-5-Bi, Bo, Bn; S6-6-Be, Bp; S6-7-Bj, Bs; S6-9-Bk; S6-10-Bl; S6-11-Bm1, Bm2 | 1 to 9 | per tag (fork table, fk\sel2.log) | branch deletion (fk\del.log): clean, or the planted reason or count lost |
| S3-1-Bt1, Bt2, Bt3; S3-2-Bcap; S3-3-Bform | 1 each | case-flag lint per branch; cap_key required; form spec error | branch deletion (fk\del.log) |
| K7-B39, K7-B40, K4-B105, K8-Z24 (Z), K8-B129 to B131 | per manifest | multi-piece plan_poly contact; revolve annulus; stall_up literal at holding torque; not_drawn omit: cropped | pre-change sketch_common (b\redfirst2.log, b\crop_rf.py) |

Re-based existing controls whose verdict or count changed:
- S2-3-B1: planted 3 to 6 (iris pinions join the check), reason 167.49 (the pitch point now subtracts 0.83).
- S2-3-Z: the description only; it now reads clean on the live spec (it fired +0.83 before).
- S6-6-Z, S6-9-Z: now run on s6_live, since F1 and F3 are closed in the spec; S6-6-B*, S6-9-B* no longer apply spec_fixes.
- S6-5-B3: the planted rod|back_cap link carries a face block with upper, so the TP1.5c-6 lint adds no issue. Count 3.
- LINT-B3: reason "ends at frame_upper_c" (the anchor split moved the branch end).
- S6-5-Bi, S3-3-B18: reason substrings (fork).
- Sub-run (b): K2-B4, B5, K4-B4, B6, B20, B21, B25, B26, B36, B37, B39 to B42, B64, K5-B13 to B16, B21 (1 to 2), B31, B32, B36 (1 to 2), K7-B21 (4 to 9), K7-B33 (12 to 5), K8-Z3, B12, B13, B14, B17, B20, B21, B25, B26, B29 to B32 (B32 5 to 10), B55, B63, B77, B78 (6 to 8), B81 (2 to 5), B82 (4 to 9), B87 (3 to 6), B88, K9-B6, S1-5b-B1, DEPS-Z4. Each count change is caused by the 1.5 rows in the base drawing (box-ring annulus, hatch_variant, motor_shaft_c occlusion), as the sub-run report states. Each re-planted B fires on its plant, and the plant's text is absent from the faithful base.
- GROOVE-B is kept: GROOVE-B3 (K7) was not written, so the Software Engineer's pruning condition does not hold.

## 3 Runs

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp in every process. Temp entries newer than this pass under C:\Users\UR\AppData\Local\Temp named tmp*: 0 (MEASURED). The fork reported one stray file in Git Bash /tmp (C:\Users\UR\AppData\Local\Temp\x), which it deleted.

| # | Run | Selection | Result (MEASURED) |
|---|---|---|---|
| 1 | Baseline before any edit | `--only "K3-*,K4-*,K5-*,K7-*,K8-*,K9-*,DEPS-*,S6-*,GROOVE-*,S2-3-*,S3-*"` | work\pre_sel.log (early edits overlapped its tail) |
| 2 | Touched families (mine) | `--only "S6-*,S3-*,S2-*,GROOVE-*,LINT-*,DUPKEY-*,FACE-*,K5ADM-*,K2-*,K5-*,K7-*,N1-*,X1-*,SYM-*" --jobs 6` | Z 61/67, B 225/258, smoke 3/3, 237.7 s. Every S2, S3, S6, GROOVE, LINT, DUPKEY, FACE, K5ADM, K2, N1, X1 and SYM control matched. The K5 and K7 misses were the iris_bevel rectangle (closed by the section field, re-run clean: K5-Z2, Z4 to Z7) and fixture counts (sub-run) |
| 3 | Fork families | `--only "S6-*,S3-*,LINT-*" --jobs 6` | Z 17/17, B 85/87, smoke 2/2. The two misses were S6-5-B3 and LINT-B3, fixed in this pass |
| 4 | K families (sub-run) | `--only "K2-B4,K2-B5,K3-*,K4-*,K5-*,K6-B10,K6-B11,K7-*,K8-*,K9-*,DEPS-*" --jobs 6` | 222 mismatches at the start, 138 after pass 1, 44 after pass 2 (10 of the 44 match alone) |
| 5 | Full `--controls --jobs 12` (not a run of record) | 827 controls | **Z clean 182/189, B fired 602/633, smoke 5/5; 393.2 s; 4370.2 control-seconds; 38 mismatches** (work\full.log, full_results.json) |
| 6 | `--controls --fast --jobs 12` | 138 controls | **Z 66/66, B 67/67, smoke 5/5; 0 mismatches; 62.4 s** |
| 7 | `s6 --rev 0` | stub | Guards K1, K2 (731 keys, 396 leaves, 68 expr), K3, K5, X1 (92 rows), SYM, SYM-P green. K6, K7, S6-1 to S6-11 and RPT are red absent; K4, K8 and K9 are red content. Unchanged by cause |
| 8 | `--stale` | | 4 records, 93 key differences; deps 4 records, 0 exempt, 10 differences (the P4 set, unchanged) |

The 38 full-run mismatches, by cause:
- **23: the accepted S3 r9 script drawing the live spec.** These close at the S3 r10 drawing.
  - K8-Z17, Z18, Z22, B91 to B96, B112, B113, B117, B119, B122.
  - K4-Z8, B26 to B31, B36, B64.
  - Plants that no longer fire: K4-B68, B69, B83.
- **5: S3 fixture plants lost or with the wrong count:** K8-B54 (164 against 141), K8-B60, K8-B69, K8-B85, K7-B37.
- **2: S3 spec content for The Designer:** K7-Z18 and K7-B35. drill_tube|back_cap reads 0.100, and the S3 stop sleeve has no top plate.
- **1: K7-B20** (35 issues against 12). The 45-degree member plant now also hits rail, carriage and ear; it needs a re-count.
- **4: K4-Z9, K4-B35, K4-B62, K4-Z27.** All four match in a single run (work\k2 output, MEASURED). In the parallel run they read error or 15 issues. The cause is not established. This is a defect of the parallel runner and must be closed before the pre-M2 run of record.
- **3** of the sub-run's 44 (K3-B8, K8-Z21, K5-B36) match in the full run.

The pre-M2 run of record cannot be green on this tree. The 23 S3 r9-script controls need the S3 r10 drawing, or a frozen S3 r9 input as the sub-run built for S1 and S2. The sub-run measured that a frozen S3 input fails while K8 rows_s2 reads the live S2 spec.

## 4 SHA-256

First 12 characters. Before = the copy taken at the start of this pass (p5f\pre); after = live. Final column: CR count.

| File | Before | After | CR |
|---|---|---|---|
| checks_s2.py | dd55eefe8d27 | 667c5ee82082 | 403 (CRLF kept) |
| checks_s3.py | 7d982423cac1 | c4ee065b6b71 | 0 |
| checks_s6.py | 328ee0c1d611 | 3821a5fa273c | 0 |
| sketch_common.py | f5d6dedc3c9e | 711175bc5556 | 0 |
| sketch_loader.py | 798fe50f21ce | 447791912a54 | 0 |
| proposed_params.yaml | 1c1d61e8ae45 | 77c07334b035 | 0 |
| s1_spec.yaml | f3bcc5ee9b5f | d9ed33be9640 | 0 |
| s2_spec.yaml | 83c0b2bb357d | 603bc31c7b30 | 0 |
| s3_spec.yaml | d9475a46529f | 256da845fb38 | 0 |
| s6_spec.yaml | b81bdf8a4f32 | 523cd7acedf7 | 0 |
| fixtures/builders.py | 2f7b96f21cca | e86fb9e6fde3 | 0 |
| fixtures/manifest.yaml | 44f237a2eda2 | 1ee83661c08e | 0 |
| fixtures/fast.yaml | e73132ae0e97 | f419616b67a5 | 0 |
| fixtures/s3_fixtures.py | af2703c42db7 | 5532efce866b | 0 |
| fixtures/s6_fixtures.py | dae71721b958 | 82f5c301609d | 0 |
| fixtures/step14_fixtures.py | 07f7f4629537 | b690444389ac | 0 |
| fixtures/step15c_fixtures.py | 8b35e5517ae8 | 9d77e572769e | 0 |
| fixtures/step15f2_fixtures.py | 474dbcc88a22 | 7a9c4db7bea9 | 277 (CRLF as before) |
| fixtures/s6b_fixtures.py | new | 45c0cd2048da | 0 |
| fixtures/step15cf_fixtures.py | new | be4c528e2b0b | 0 |
| fixtures/deps_tree/s1_spec_r10.yaml | new | 2ee60503fb3b | 0 |
| fixtures/deps_tree/s2_spec_r11.yaml | new | 0777e4232c46 | 0 |
| fixtures/deps_tree/proposed_params_r10.yaml | new | b2488c014c25 | 0 |

- Unexpected differences: none. Every other .py, .yaml and .json under docs/sketches is byte-identical to the pass start (sha.py over the tree, MEASURED).
- Every YAML file is LF (0 CR).
- Nothing was drawn for S1 to S4, and nothing was accepted.
- wip/ was written by the runs only: controls_results.json, controls_results_partial.json and s6_checks_r0.json.

## 5 Items returned or sent to Sean

**Returned to the raiser, with the measurement**
1. **Topologist, TP1.5c-8.** K5 reads the reflected record (theta' = 90 - theta). The present test is |a . n| > |a x n| for n = X. The proposed rule, applied, read about 40 S6-FULL issues and 20 control mismatches (MEASURED). Reverted.
2. **Topologist, TP1.5c-9 (e).** The admission is the pinion outline equal to its spec vertices (six-vertex: tooth trapezoid with the back-face step). The "trapezoid + hub rectangle" form needs a spec shape change on the pinion rows, which is The Designer's. To sign or re-raise.
3. **Topologist, TP1.5c-7.** Link text "the cap hangs on the bolts", "12 x M6 in tension": the Systems Engineer signs it.

**To The Designer (values, not applied)**
4. **F2 roller stud (Systems Engineer FIX 1).** Values: `stabilizer.stud_d` 12 (M12), `stabilizer.stud_nut_height` 8, the row roller_stud_c, z from the roller underside to the stud-nut top. Today S6-7-Z runs on spec_fixes F2; the live S6-7 reads roller_c|roller_carrier_c 3.00 apart (MEASURED).
5. **S3 rows.**
   - drill_tube|back_cap C reads 0.100 (socket D152.60 over the barrel D152.4).
   - The S3 stop sleeve has no top plate (stop_sleeve_c|guide_c 1.500). The S6 plate keys now exist, so the S3 row can take the same two pieces.
   - Both K7-Z18 and K7-B35 read these.
6. **Sub-run items.**
   - Home-switch bracket extents: it lies in the band at x -43.01 to -21.00; omit: deferred to you.
   - pinion|drill_flange declared N in S1 and S2 (heel top 0.995 above the flange underside).
   - S2 drill_bevel ticks_radial radii (pinion.r_toe to the pitch circle).
7. **Designer NOTE 2.** Rewire guide_c and bracket_guide_c to jackscrew.guide_block_od at the next S6 spec edit. No drawn change.
8. **S6 struts.** The spec projection for section_full is line; K5 TP1.1-9 refuses a Line2D on a strut row (6 issues). The checks_s6 strut reader reads Line2D, so the spec and the K5 rule disagree. To you and the Topologist.

**Open in the harness (next pass)**
9. **K8 section convention 4 converse on the multi-Axes figure** (Software Engineer FIX 2, last item). It reads the Axes 1 crop as the whole band. No Z or B was written; S6-VERD lists K8 as fail.
10. **TP1.5c-9 (f) and (g).** Tick admission and race balls without a body: S6 r1 draws ticks and decides the race body. S6-11, K6 and K7 read the race body rectangle today.
11. **K7-B20 re-count, and the 5 S3 fixture plants.** Listed in section 3.
12. **The 4 parallel-only failures** (K4-Z9, B35, B62, Z27). Listed in section 3.

**To Sean:** none. No value outside a ruling was set. The applied values are the Designer's: stop_plate_thickness 5, stop_plate_bore 18 and iris_motor_shaft_length 21, all ASSUMED.

## 6 Gameplan lines to change

1. Detail 1.2 table, row S2-3 (line 295 as read today). Supersedes research/sean/cr_scratch/step1.5_loftsman_redfirst_check.md item 1 and research/sean/cr_scratch/step1.5_designer_redfirst_check.md item 1 (one rule, both texts).
Old:
```
| S2-3 | Pinion mesh: each pinion pitch point at the gear pitch radius within 0.05 mm (drawn pitch point: midpoint of the heel edge of the pinion's toothed trapezoid, drawn toe to pinion.r_heel with its hub outboard; 1.2 (c)) | Fixture from the spec | Pinion placed on the gear OD | overlay `gear.*` ASSUMED |
```
New:
```
| S2-3 | Pinion mesh: each drill and iris pinion pitch point at the gear pitch radius within 0.05 mm (drawn heel edge: midpoint of the heel edge of the pinion's toothed trapezoid, drawn toe to pinion.r_heel, the Gleason blank back face at R + a_p sin(gamma_p); pitch point = heel-edge radius - pinion.addendum sin(pinion.pitch_angle), 0.83 from the back face to the heel pitch circle; 1.2 (c); 1.5 (c) Loftsman FIX 1 expression, Designer FIX 3 geometry) | Fixture from the spec | Pinion placed on the gear OD; heel edge drawn on the pitch radius (B2) | overlay `gear.*`, `pinion.addendum` ASSUMED |
```
2. Detail 1.5, insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set" (line 376 as read today). Apply after research/sean/cr_scratch/step1.5_loftsman_redfirst_check.md item 4 (which supersedes research/sean/cr_scratch/step1.5_engineer_redfirst.md item 1) and after the Software Engineer, Topologist and Systems Engineer (c) insertions.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) fix pass (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes.md): F1 closed by the drawn stop-sleeve top plate (jackscrew.stop_plate_thickness 5, stop_plate_bore 18, Designer); F3 closed by motor17_shaft_c (pinion.iris_motor_shaft_length 21; motor-to-coupling G 6 both motors) and each motor a stator row, a shaft row and one declared rotor-to-stator link; the anchor segment is four S3 record links (weight, stall_up, lateral moment); a declared link carries no record certifier; S6 face links name face.upper (load sense; open-chain upper = load-side member) and the weight cap hangs on the 12 x M6; race contact sense by groove seat side with two V-flank contacts; groove type premise (section_arc.open underside, V end points on the top face) read by groove_section_polys; K8 face_rises / taper read the tooth-rim pieces; S6-2 tooth piece by its toe corner; K5 admits pitch lines, the cross pin (pin.through), groove pieces, gear section rectangles (S1, S3, S6 iris_bevel section field) and pinion outlines; K7 measures groove pieces as simple polygons; duplicate-key lint over params, overlay and every spec; S6-VERD records the faithful S6 per-check verdicts; RPT s6_spin (drill -6, iris +6). One B per check branch (Software Engineer FIX 1). Open: F2 roller stud values to The Designer; TP1.5c-8 returned (K5 reads the reflected record); TP1.5c-9 (f) ticks and (g) race balls at S6 r1; K8 convention-4 converse on the multi-Axes figure.
```
