## Corrections to the brief

1. **"Every new B (49 of 49) is red on the pre-change code" holds, but "one B per branch" does not.** I deleted 24 branches in one scratch tree: 21 in checks_s6.py and 3 in checks_s3.case_flag_issues. `--controls --only "S6-*,GROOVE-*,S3-1-*,S3-2-*,S3-3-*,LINT-*"` still matched 82 of 82 (Z 18/18, B 63/63, smoke 1/1; harness_sha256 50755fdb0ff9 against 09758e7d21b9 live; MEASURED). None of those 24 branches has a B (FIX 1).
2. **The faithful S6 fixture is not K-clean, and S6-FULL hides it.** S6-FULL reads "runs" while K4, K5, K6, K7 and K8 fail with content on the faithful drawing (MEASURED, P4 controls_sel3_results.json, S6-FULL per_check):
   - K5 rejects the race inserts as "cylinder axis Z in section_yz drawn as polygon, needs rectangle" (4 entries).
   - K7 rejects them as "non-convex piece in ['v_insert'] (['arc_insert']); split it in the spec".
   - K8 section convention 4 converse reads 137 entries.

   The red-first file names none of these. The race-groove piece type is admitted by S6-5 alone (FIX 2).
3. **The P4 open-family count is 202, not "about 200".** On the live tree (scratch copy, MEASURED; K8 from P4 controls_sel_results.json): K8 96, K4 63 (P4 said 62), K5 22, K7 15, K3 4, K9 1, DEPS-Z4 1.
4. **The duplicate-key lint reads the overlay only.** `Params.duplicates = duplicate_keys(self.overlay_path)`. The "six YAML files and params.yaml: 0 duplicates" in red-first item 4c is a one-off measurement. No check asserts it (FIX 3).

## 1 Items

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p5\` holds:
- `live\`: a byte copy of docs/sketches with params.yaml.
- `del_all\`: the branch-deletion tree, built by `scripts\mkdel.py`, which applies every deletion text exactly once.
- `work\`: logs and results.

TMP and TEMP were `D:/Unleashed Robotics/_scratch/cutjig/tmp` in every process. Nothing under docs/sketches was written. There are 0 `tmp*` entries under C:\Users\UR\AppData\Local\Temp newer than this pass (MEASURED).

| # | Item | Verdict | Measurement |
|---|---|---|---|
| 1 | New controls match on the live code | PASS | `--only "S6-*,GROOVE-*,S3-1-*,S3-2-*,S3-3-*,DUPKEY-*,K8AZ-*,LINT-*,N1-*"`, 88 controls: Z 21/21, B 66/66, smoke 1/1. Wall 48.7 s, 436.7 control-seconds at 12 jobs (MEASURED, work\sel.log). |
| 2 | Red on pre-change code, 49 new Bs | PASS | p4\redfirst_pre_results.json: B 44/44 mismatch, smoke 1/1 mismatch, Z 2/16 match (DUPKEY-Z, N1-Z; both are Zs on code that did not change) (MEASURED). LINT-B1 to B4 are red on the P2f2 backup and N1-B by spec-neighbour deletion (read). The S6-x Bs are red by reason only: the pre-change reader was a stub that fails with "reader not written". That meets SW-2. FIX 1 supplies branch deletion. |
| 3 | B per branch, S6-x and re-based S3 | **FIX 1** | 24 branches have no B (Correction 1; list in FIX 1). |
| 4 | Stub reds by cause | PASS | `s6 --rev 0` on the scratch copy: guards K1, K2, K3, K5, X1, SYM, SYM-P are green. K6, K7, S6-1 to S6-11 and RPT are red absent, each naming its first missing row as in red-first section 3. K4, K8 and K9 are red content (MEASURED, work\s6r0.log). `--baseline` falls back to "content" for K4 and K9, which is correct. |
| 5 | Harness delta since my step 0 check | PASS with FIX 2, 3, 5 | check_sketch.py has 40 lines changed since p0sb\live, all P0F FIX 4 and FIX 5 (closed at P0S re-check). P4 changed sketch_loader (duplicate_keys), sketch_common (K2 report, `_key_index` arithmetic, `groove_section_polys`) and builders (K2-B4/B5, K6-B10/B11 from live values). The .py files went from CRLF to LF (no content effect). |
| 6 | K8AZ (`_key_index` arithmetic) | PASS | A non-matching expr goes to `check_stack.eval_expr`. K8AZ-B fires at 259.00 against 270.00. Pre-change it raises AttributeError (error), so it is red. |
| 7 | Duplicate-key lint | **FIX 3** | Correction 4. DUPKEY-B (overlay) fires 3/3 (MEASURED). duplicate_keys returns [] on params.yaml, proposed_params.yaml and s1 to s4, s6 specs (MEASURED). |
| 8 | Race-groove piece type | **FIX 2** | The geometry holds: V notch ends at z 1125.34 = v_insert z_max; the arc cuts the underside (centre 1126.77, R 6.40, underside 1129.25) (MEASURED, evaluate_spec at capture_end). K5 and K7 reject the piece (Correction 2). |
| 9 | S6 records in the fixtures | PASS, NOTE 1 | `_records_mem` reads fixtures/record_tree byte copies with keys_read refreshed to live values. They are held in memory, and no fixture reads the mutable accepted records (the 1.4 DEPS class is closed for S6). S6-5-B7 plants staleness on the refreshed copy. |
| 10 | S3 re-base: S3-1 case-flag lint | **FIX 1** (t1 to t3) | 4 branches, 1 B (S3-1-B3). |
| 11 | S3 re-base: S3-2 cap_key | PASS, NOTE 2 | B3 (absent) and B4 (equal to holding) each cover one branch and error on the pre-change code. |
| 12 | S3 re-base: S3-3 local segment | PASS, **FIX 4** | local_segment_issues is covered by S3-3-B18. The cross_record branch (S1/S2 record certifiers: stale, pair absent, states) lost its Bs with the retired B2, B3, B7, B8. It is now reached only when a spec omits `form`. |
| 13 | Fast tier | PASS | 131 entries. FAST-Z holds (every family has a Z and a B, plus smoke). 54.5 s at 12 jobs (P4, MEASURED). The S6 picks are not least-time picks, because no full run has S6 times yet. Re-pick from the pre-M2 run of record. |
| 14 | Builders live values (K2-B4/B5, K6-B10/B11) | **FIX 5** | The plants now take their values from live keys, but the K2-B4/B5 reasons still carry absolute live values ("1875.5", "= 1925.50", "1940.5", "= 1935.50"). The next edit to jackscrew.length or member_length_rail breaks them again. |
| 15 | P4 item 5, open families | **FIX 6, FIX 7** | Classification in section 2. |
| 16 | Runtime | NOTE 3 | The 67 new controls are 238.1 control-seconds in my run (S6-FULL 17.2 s, the largest), about +20 s wall at 12 jobs (DERIVED). The 297.5 s wall accepted at STOP S6-W was for 701 controls. The pre-M2 run of record measures 764. |

**FIX 1. Twenty-four branches without a B.**
- Each branch below gets a B planted on the faithful fixture and shown red by deleting that branch. The deletion texts are in `p5\scripts\mkdel.py` (tags a to w and t1 to t3).
- Where a branch is unreachable on any legal spec, delete it instead.
- Tags:
  - S6-1: (a) no pilot-lip piece; (b) bolt centre off pcd/2; (c) no bolt head on the flange top; (d) thread end not below the cap face.
  - S6-2: (r) no tooth face; (w) drill teeth not down. B2 covers only the iris "up" disjunct.
  - Chain evaluator:
    - (e) stack_stop_cert gap or plan-axis off. B1 covers only "absent from the park stack".
    - (f) `_node_issue`, strut top or bottom node off its face.
    - (g) record pair absent.
    - (h) no accepted record.
    - (i) S3-3 verdict not pass.
    - (o) face link with no face z.
    - (q) unknown certifier head.
  - S6-5: (n) ball centre inside the seat piece.
  - S6-6: (p) top_tie_plate absent from the park stack.
  - S6-7: (j) adjacent roller gap < 90; (s) fewer than 2 rollers.
  - S6-9: (k) pin not through the rod.
  - S6-10: (l) DOF not covered.
  - S6-11: (m1, m2) strut top and bottom nodes.
  - S3-1 case_flag_issues: (t1) s3_1 without a tension segment; (t2) both flags without compression and tension; (t3) tension segment with s3_1 unset.

**FIX 2. The race-groove piece type is admitted by S6-5 alone.**
- Rule scope: a new piece type is read by every check that reads pieces.
- Changes:
  - K5: a row with `section_poly` or `section_arc` is drawn as a polygon from `groove_section_polys`, compared vertex for vertex.
  - K7: a C or G test on a groove piece uses the non-convex polygon distance (`checks_s6._pt_poly_dist` with `_in_poly`, already written). It no longer reads the piece as "non-convex, split it in the spec".
- Controls: GROOVE-Z2 (K5 and K7 clean on v_insert, arc_insert, race and drill_flange at capture_end); GROOVE-B2 (K5, groove polygon replaced by its rectangle); GROOVE-B3 (K7, ball circle 1 into the V flank). Each is red on the current code.
- Same pass: the K8 section-convention-4 converse on a multi-Axes figure (STUB_CAUSE text "harness item 1.5 (c)") reads the section crop for rows drawn in section_full only. Show it with Z and B on the S6 fixture.
- S6-FULL records its expected per-check verdict set (K4 and K9 fixture shortcuts listed by name) so that a K change on the faithful drawing is a mismatch. Then classify the remaining K4, K6 and K7 entries on S6-FULL as fixture shortcut or spec content: iris_flange K6 off 8.00; drill_flange|flange_bolts overlap 144 mm2; stabilizer_ring|roller G overlap 804 mm2 in the inset. S6 r1 draws into all of these.

**FIX 3. Duplicate-key lint over every YAML file the harness loads.**
- `duplicate_keys` runs on params.yaml, the overlay and each spec `load_spec` reads. K2 names each as "<file> duplicate key ...".
- Controls: DUPKEY-B2 (a second `section:` key on the v_insert row of a byte copy of s6_spec.yaml) and DUPKEY-B3 (params.yaml). Each is clean on the current code (red).

**FIX 4. Delete the S3-3 cross_record branch.**
- Design Note 37 B1 makes S3-3 a local segment, and S3-3 reads no record. Delete the S1/S2 record-certifier reader in `checks_s3.s3_3`, plus `checks_s3._records` if nothing else reads it.
- A spec without `form: local_segment` becomes a spec error with its own B. S3-3-B18 then plants 1, not 2.
- Remove the empty records directory the S3-3 fixtures create: 13 "temp left by S3-3-*" entries per run (MEASURED, work\sel.log).

**FIX 5. No absolute live values in B reasons.**
- K2-B4 reasons: "jackscrew.top_guide_z", "50.00 apart"; K2-B5: "member_length_rail", "5.00 apart".
- The same rule applies to every reason text re-based under FIX 7 (K4, K5, K7 reasons with pre-1.5 numbers such as "cut 300", "L_t 1150", "85.84", "mark at z 342.00").

**FIX 6. DEPS-Z4 reads live state.**
- It runs the accepted s2_plan.py on the live S2 spec and fires "deps certifiers [] against ...". This is the class I missed at 1.4 (DEPS fixtures on mutable inputs).
- Freeze its spec input beside the frozen record (deps_frozen_fixtures). It must hold before S2 r12 exists.

**FIX 7. P4 item 5: 202 mismatches, work for the fix pass.**

Section 2 sets out the classes. Order of work:
1. Spec content.
2. The K8 multi-piece gear reader.
3. Builders drawers.
4. Re-plants.
5. Reasons.

Then a selected run of the seven families. Zero mismatches before the pre-M2 run of record.

**NOTE 1.** s6_fixtures.py carries dead code (`_new_tmp`, `_cleanup_tmp`, `_records_dir`, `import tempfile`, the atexit hook). Its module docstring says "temporary records directory". Records are in memory. Delete both.
**NOTE 2.** S3-2 skips the cap assertion when the spec loses `cap_key`. Make `cap_key` required while a stall_up case exists, and give that branch a B in the FIX 1 pass.
**NOTE 3.** The B reason match reads `_summ`, which keeps 6 issues. With a noisy base drawing, the planted text falls behind "... N more". That is why 53 of the open K4, K5 and K7 rows read "reason lacks". They clear once the base is clean. The count test still catches each one.
**NOTE 4.** The groove geometry in s6_spec carries r literals 143.5 / 151.0 / 158.5 beside `race.ball_circle_d / 2` (151.0). A key change is caught by S6-5 (ball seat), not by K1. Write the r values as expressions in race.* keys.
**NOTE 5.** spec_fixes (F1 to F3) is applied in the S6-6, S6-7 and S6-9 Z fixtures. Delete it when the Designer and the Systems Engineer close F1 to F3. Those three Zs run on the live spec at the pre-M2 run of record.

## 2 Open families (P4 item 5)

Runs:
- K4, K5, K7, K3, K9, DEPS: `--only "K4-*,K5-*,K7-*,K3-*,K9-*,DEPS-*" --jobs 12`, 336 controls: Z 63/82, B 167/254. Wall 253.4 s, 2667.2 control-seconds (MEASURED, work\kfam_results.json).
- K8: from P4 controls_sel_results.json (283 controls, after the `_key_index` fix).
- Classifier: `p5\scripts\cls.py`.

| Family | Mismatches | Live-spec content in the base drawing | Fixture re-base (retired rows, builders drawers) | Reason text | Live-record / script |
|---|---|---|---|---|---|
| K8 | 96 | 59: S3 not_drawn 'home-switch bracket' with no rows or x band; S3 not_drawn rails / tie plate naming tie_post_c and top_tie_plate inside the section band; iris_bevel / drill_bevel taper, face_rises and mirror read on piece 0 of a multi-piece row (harness reader, FIX 7 step 2); ring\|support_box_c hatch '//' at gap 0 | 37: 21 S1 builders 1.5 rows drawn without geometry ("centroid z 0.0 vs 0.0", "no four-vertex tapered piece"); 13 errors (StopIteration 8, KeyError drill_top_block 4, IndexError 1); K8-Z3, B12 on retired gear / bearing; K8-B19 S2 plan screws | (secondary: clears with the base) | 0 |
| K4 | 63 | 33 (base noise): S1, S2, S3 `figure_note` lacks the 1.5 not_drawn parts (NEMA 17 a and b, descent-stop pad and post, home-switch bracket, rollers and hexapod, race group); labels unplaceable on descent_stop, drill_head | 20: KeyError drill_top_block 16, StopIteration 1, ValueError 1; K4-B68, B69 read clean (plant on a retired or moved row) | 10 with pre-1.5 numbers (cut 300, L_t 1150, 85.84, 283.21, nut_z 1020.84; their planted text also sits behind the base noise) | 0 |
| K5 | 22 | 10: S1 builders plan drawer draws back_cap and drill_flange as rectangles (needs circle); the planted reason falls behind the noise | 9: KeyError 6, StopIteration 3 | 3: K5-B31, B32, B36 absolute mark z (342.00 / 341.00 / 340.00 against 1050.50 live) | 0 |
| K7 | 15 | 12: S1 / S2 base reads 66 to 69 issues (1.5 rows without geometry) | 3: KeyError 1, StopIteration 2 (K7-B21, B33, B36) | (secondary) | 0 |
| K3 | 4 | 0 | 4: KeyError drill_top_block (Z2, B8, Z3, B9) | 0 | 0 |
| K9 | 1 | 0 | 1: StopIteration (K9-B6) | 0 | 0 |
| DEPS | 1 | 0 | 0 | 0 | 1: DEPS-Z4 (FIX 6) |
| **Total** | **202** | **114** | **74** | **13** | **1** |

Work, in order:
1. **Spec content.** The Engineer, with the Designer for the S3 not_drawn conventions and hatch variant:
   - S3: home-switch bracket rows or x band.
   - S3: a stated convention for the not_drawn rails and tie plate in the band.
   - S1, S2, S3: figure_note lists the 1.5 not_drawn parts.
   - S3: hatch_variant on ring or support_box_c.

   These are S1 r11, S2 r12 and S3 r10 drawing defects in their own right.
2. **Harness.** K8 taper, face_rises and mirror read every piece of a multi-piece gear row (the bevel ledge pieces), with a Z and a B red on the current code.
3. **Fixtures.**
   - builders S1 and S2 drawers draw the 1.5 rows: bevels from the tooth-corner keys, drill_flange, back_cap round in plan.
   - Each retired-row plant (drill_top_block, gear, bearing, guide_*, motor_mount) moves to its successor row (back_cap, drill_flange, drill_bevel, rails, carriages).
   - Each re-planted B is shown red by its plant (fires on the re-planted fixture, clean on the faithful one).
4. **Reasons.** Rewrite to key names and deltas (FIX 5).
5. **DEPS-Z4.** FIX 6.
6. **Run.** `--only "K3-*,K4-*,K5-*,K7-*,K8-*,K9-*,DEPS-*"` plus `--fast`: 0 mismatches before the pre-M2 run of record.

## 3 Pruning (my ruling)

- **GROOVE-B** calls the same fixture (`s6_5_b6`) and the same reader (`ball_seat_issue`) as S6-5-B6. Retire GROOVE-B when GROOVE-B2 and B3 (FIX 2) land. The GROOVE family keeps its B in the piece-type admission.
- **S6-11-B2** reuses the S6-5-B2 fixture for a different check. Keep it.
- No other control is pruned.

## 4 Signatures

| Rule | Signature |
|---|---|
| S6-1 to S6-11 control set (one B per branch, red-first) | NOT SIGNED: FIX 1 (21 S6 branches without a B), FIX 2 |
| Race-groove section-piece type (section_poly, section_arc) | NOT SIGNED: FIX 2 (K5, K7, and S6-FULL's expected verdicts) |
| S3-1 re-base and case-flag lint | NOT SIGNED: FIX 1 t1 to t3 |
| S3-2 cap_key | SIGNED (NOTE 2 rides with the FIX 1 pass) |
| S3-3 local segment (Design Note 37 B1) | SIGNED on the local branch; FIX 4 deletes the dead cross_record branch |
| Stub reds by cause (STUB_EXPECT, STUB_CAUSE, SYM-P guard) | SIGNED |
| Overlay duplicate-key lint (K2) | NOT SIGNED: FIX 3 (overlay only) |
| K8 arithmetic azimuth (K8AZ) | SIGNED |
| Fast tier (131) | SIGNED; least-time picks re-done from the pre-M2 run of record |
| P4 item 5 classification and work | FIX 7 (section 2), FIX 6 |

## 5 Gameplan lines to change

1. Detail 1.5, insertion after the Cross-review line of detail 1.5 (line 378 as read today).
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) Software Engineer check (research/sean/cr_scratch/step1.5_software_engineer_redfirst_check.md): 7 FIX. 24 check branches carry no B (82 of 82 controls match with all 24 deleted); the race-groove piece type is admitted by K5 and K7 and S6-FULL records its expected per-check verdicts; the duplicate-key lint covers params, overlay and every spec; the S3-3 cross_record branch is deleted; B reasons carry no absolute live value; DEPS-Z4 reads frozen inputs; the 202 open K3, K4, K5, K7, K8, K9 and DEPS mismatches (114 live-spec content in the base drawing, 74 fixture re-base, 13 reason text, 1 live script) reach 0 before the pre-M2 run of record. GROOVE-B retires when the GROOVE admission Bs land.
```
