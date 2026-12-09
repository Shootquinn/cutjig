## Corrections to the brief

- The brief and the review cite ratings and counts from before the 18:03 to 18:07 builds. Live values are used: lowest SF 2.072 (review 2.043), N5 1832.41, required sigma 4.36, 43 DERIVED leaves with `expr` and ratchet 163 (as the review states; Y-03, Y-04 carry them), capture_lift_motor SF 1.183.
- Review FIX 13 is wrong and is not applied. `jackscrew.angle` is not a params key (grep of `params.yaml`: absent; the three-screw angles live in `step8col.COL`). The Echo Site Registry row 3 cites `step8col.COL` and says no leaf exists. The plan's Corrections row 7 stands.
- The review's `guide.capture_margin_min` and `guide.rail_end_margin` do not exist. `guide.capture_margin` (5) is a DN 63 (o) leaf not yet in params; `guide.rail_end_margin_min` is a NEW leaf proposed in S-04. Both are RED-expected until the build lands.
- Review FIX 1 lists K-14, P-07, P-08 as separate rows; the merges retire them, so their Baselines moved into the surviving rows (K-12, P-06).
- Review FIX 14 names S-02 for the P18 tests; S-02 merges into S-01, which carries them.
- The 8.75.7c table of corrections inside the plan uses IDs V-1 to V-11 (not R-n) so no Corrections ID collides with a requirement row.
- The step 8.75.6 id map carried 81 `review` entries and 239 stale entries tagged for 8.75.10; all are now ruled (no `review` remains).

## Closure of the 21 review FIX items

| FIX | Row(s) | Old | New |
|---|---|---|---|
| 1 | P-06 (from P-07/08), P-11, K-03, K-06, K-10, K-11, K-12 (from K-14), K-15, T-04, T-11, T-12, T-13, O-12, O-15, O-16, O-19, O-21, F-04, F-19 | PASS-invariant (predicted) | RED-expected (test absent; reads PASS when written) |
| 2 | G-30, G-31, C-13, S-12, R-15, P-13; P-11 | PASS-invariant on 2026-11-24 json | n.a. (unrun on 8.x input); P-11 requires every cited probe json newer than every STEP and params.yaml |
| 3 | G-28 to G-31, C-13, S-12, R-15; id map | 240 stale keeps | RE-POINT 189, RETIRE 48, REWRITE 1, KEEP 2; Methods name `probe_step8_stand_poses.py`; G-29 drops T1a/b/c/T3; C-13 drops the WS list |
| 4 | C-02, C-03 | every pair at least 10 | 36 named exceptions (DN 63 (n) S-1, S-2), built gaps pinned as minima; other pairs under 10 stay RED; RED-expected |
| 5 | C-05, A-11 | 165 pairs, omitted parts | 574 pairs, 18 static, 120 moving ids; 18 static ids added to `SWEEP_PARTS` as an apply item |
| 6 | R-09, R-01, A-12 | `capture_lift`, `exception: true` | `capture_lift_motor`, `status == "NAMED_EXCEPTION"`, fields as written; RED-expected |
| 7 | R-02, R-03, R-06, R-07, A-10 | 2.049/2.286/4.637, live 1852.90 | 2.072 (review: 2.043, stale), 2.312, 4.689; R-03 RED-expected, known-bad = params copy at 1852.90 |
| 8 | R-14, Y-08, Y-07 | two descendants | four descendants plus `upper.metal_stop` band 610.80 to 1832.41 plus `test_P10_stop_ownership_upper_assembly`; Y-07 `icd.stop_rating` re-pinned 1832.41 |
| 9 | S-03, S-01 | known-bad 0.1 higher | 0.1 lower; boundary cases NEW; S-03 reads 505.00 |
| 10 | S-04, S-11 | literal margins | NEW leaves `guide.capture_margin` 5 and `guide.rail_end_margin_min` 10.00; options per DN 63 (o) |
| 11 | P-12, G-22, P-03, Pinned values | tower 300.0, margin 0.0 | `tower.skirt` 17.5, `tower.height_total` 299.0, margin 1.0 DECLARED; P-06 reruns after rebuild |
| 12 | Y-03, Y-04 | 42 / 164 | 43 / 163 |
| 13 | Corrections row 7, Y-09 | `jackscrew.angle` exists | NOT APPLIED (key absent, see Corrections to the brief); Y-09 points at the Engineer's 17 Old/New block |
| 14 | G-13, G-08, K-06, S-01 | ids unstated | `test_M4`, `test_M9`, `test_B4`, P18 tests named |
| 15 | G-27 | no tolerance | C6 asserts `wall >= min_wall` with no tolerance; knife-edge stated as a measured margin (top wall minus 1.2) with minimum OPEN |
| 16 | G-25, O-06 | r 262 | lobe corners r 265.036 (arc corner 265.04); axis 262; assembly_order.md line 4 states both |
| 17 | G-05, retire list T-039, T-047, T-050 | "12.4 star" | footprint clause 952.0 x 704.0 in G-05; retire entries say "T frame" |
| 18 | Pin table, id map | review | KEEP 54, RETIRE 56, REWRITE 10; 18 Step 6 marks RETIRE |
| 19 | G-15, G-06, K-06, O-16, K-10 | absent | link length chain; axis r 205; word scan for floor anchor and steel plate; 12 standoffs and 3 locknuts in K-10 |
| 20 | 14 merges, C-12 | 171 rows | 157 rows plus R-16, K-17, O-28 = 160; C-12 has a written rubric |
| 21 | F-19 | plan_lint only | combined lint (`m875_w4_plan_revise/plan_lint.py`: 8.75.6 lint plus lint2); Baseline RED-expected |

NOTE 1 to NOTE 10 are carried: 1 (A3b REWRITE, G-30), 2 (V-row), 3 (G-29, S-12 RED), 4 (K-06 word scan), 5 (K-10), 6 (boundary cases in R-01, S-01, S-03), 7 (no test), 8 (F-05, 6 of 34), 9 (G-31 HD5), 10 (none).

## Closure of the fact-check defects

| Defect | Row | Old | New |
|---|---|---|---|
| WRONG LOCATION | Y-01 | LLM-PLM 2.8 | params.yaml header lines 1-2 |
| WRONG LOCATION | Y-02 | DN 58 K-2 | status-count text located in params header and Y-02 counts |
| DIFFERS | Y-03, Y-04 | 42, 164 | 43, 163 |
| INFERENCE | Y-11 | stated as the P-1 rule | marked as the plan's inference; Detail 8.75 P-1 compares FCStd to JSON |
| DIFFERS | Y-13 | 14 ids | 10 named, 12 collected; merged G-21 ids counted |
| WRONG LOCATION | G-01 | 33 parts | 34 designs (Manager open P-1b); 34 JSON, 34 STEP, 266 instances |
| WRONG LOCATION | G-16 | DN 63 (a), (i) | params `frame_upper.tie_form`, `tie_segments`, `tie_lap` |
| DIFFERS | G-22 | 300.0 | 299.0, DN 63 (n) S-3, RED-expected |
| DIFFERS | G-26 | collar 152.4, DERIVED | pin 181.3176 ASSUMED (leaf status), DN 63 (m) D-1, RED where the leaf differs |
| DIFFERS | C-02 | all pairs at least 10 | named exceptions 7.50 and 8.00 |
| DIFFERS | C-03 | 165 pairs, least 10.0 | 574 pairs, least 6.00; Designer quote moved to section 3.1 |
| DIFFERS | C-05 | sweep omits parts | sweep includes them |
| NO SUCH SOURCE | C-06 | `descent.pad_coplanar_tol` | ASSUMED, OPEN, source text shim_set and work order row 27 |
| MISQUOTED | C-07 | 11.0 against 10.00 quote | 11.0 from `top_guide.stop_face_z`; Detail 8.6.2 10.00 noted; question to Sean |
| NO SUCH SOURCE | C-08 | `drill.bore_ceiling_above_tip` | source text of the leaves that carry it; ASSUMED |
| DIFFERS | R-02 | 2.049 | 2.072, quote repaired |
| MISQUOTED | R-03 | old params text | live source text; 1832.41 with `expr` |
| WRONG LOCATION | R-05 (merged into R-01) | Detail 8.6.3 tower row, DN 63 (d) | DN 63 (f), no tower row |
| DIFFERS | R-06, R-07, R-08, R-10 | 2.049/2.286, 4.637, 55.6, 4.41 | 2.072/2.312, 4.689, 55.0, 4.36 |
| DIFFERS | R-09 | `capture_lift`, `exception: true` | `capture_lift_motor`, NAMED_EXCEPTION, SF 1.183 |
| DIFFERS | R-11 (merged into R-01) | 3.778 | 3.820 |
| DIFFERS | R-14 | 2 descendants | 4 descendants plus band text |
| DIFFERS | P-12 | margin 0.0 OPEN | 299.0, margin 1.0 DECLARED |
| DIFFERS | K-12 | 10 untagged | 9 untagged; load cell "user's" accepted |
| DIFFERS | O-11 | step 5 only | steps 1 and 5 |
| DIFFERS | O-26 | outline absent | outline exists 17:45; quote repaired |
| DIFFERS | F-15 | file absent | file exists, 69 entries |
| WRONG LOCATION | F-17 | Detail 8.75 P-3 | Manager open P-3 |
| DIFFERS (pin status) | Pinned table | cone.alpha DECLARED, collar.od DERIVED, coaxiality DERIVED, density DECLARED, shim_set DECLARED | each equals the params leaf status (ASSUMED) |
| Registry | Registry rows 9, 11, 15; face z_S | link.cut_length VOID, N5 1852.90, thread 172.86 | `link.pipe_cut_length` 812, N5 1832.41, 178.4976; face z_S 1087.99 marked with no authority key |
| UNVERIFIED | [U-1] test bodies | kept | verify by opening each test body and quoting its limit |
| UNVERIFIED | [U-2]/[U-3] ASSEMBLY.md rows, standards | kept | verify by reading ASSEMBLY.md line 65 on; placing each standard under `reference/` and opening the cited figure |
| UNVERIFIED | [U-4] vendor sheets | kept | verify by placing each sheet under `reference/` and quoting the hole pattern and SKU |

DN 63 (m), (n), (o) values are pinned at the new values with the DN cited and RED-expected where params has not moved: capture 505.00, `jackscrew.anchor_z` 1037.94, `bar_length` 841.72, `guide.capture_margin` 5, `guide.lift_rail_z` [589.5, 1789.5], `tower.rail_overrun` 249.5, lift-block rail-end gap 10.00. D-1, S-3 and S-5 values read live params.

## Merge map (old to new)

S-02 to S-01; S-05 to S-04; R-05, R-11, R-12 to R-01; P-02, P-05 to P-01; P-07, P-08 to P-06; K-02 to K-01; K-14 to K-12; T-10 to T-09; O-03 to O-01; G-21 to Y-13; K-05 to S-07; K-16 to R-13; S-08 to G-22; F-10 to C-11; F-13 to Y-10 (the last five are from the 8.75.6 merges, kept in the Merges table). No ID is reused.

## New rows

R-16 (841.72 bar: Euler buckling, rotating critical speed, DERIVED, RED). K-17 (OPEN-2: isolator, lockout tag, three drivers, supply as bought parts with standard or model declared). O-28 (OPEN-1: ring group rests on the stop sleeves, steps 15 to 18). Count: 160 rows (limit 190).

## Questions for Sean

1. G-27: accept a 1.2 mm top wall with zero margin on six collet sizes, or set the rule to wall minus 1.4?
2. C-06: add `descent.pad_coplanar_tol` 0.05 as a params leaf, or change the value?
3. K-17: which isolator, driver and supply models or standards?
4. C-07: Detail 8.6.2 says ring-to-boss 10.00; params and the sweep say 11.0; which stands?
5. G-32: confirm the `access.*` requirement.
6. To Quinn: anchor stack 5 mm lower, cover top 1148.99; nothing else of his changes.

## Lint and reconcile

- Plan lint (F-19, combined): `rows 160 problems 0` (before the C-13 fix it read 1: PASS-invariant on a stale input; C-13 now n.a.).
- reconcile.py --controls: inventory 1260, map 1260, plan rows 160, errors 0. Zero control PASS; known-bad 1 to 4 each fire (missing id, retire without reason, plan_row G-99, duplicate id).
- Id map dispositions: keep 744, retire 499, rewrite 17, review 0. Rulings: 240 stale (189/48/1/2), 120 pins (54/56/10), 18 marks retire.
