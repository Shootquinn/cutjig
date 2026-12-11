Corrections to the brief

| # | Brief says | Reading | Tag |
|---|---|---|---|
| 1 | Tests read the A0 to A8 codes in T-12, the day plan and the O rows | Only `check_T12` read them (steps `phase` column against `\b[A-Z]\d [\d.]+ h` in the day plan). `check_T11` and the O checks read no code. The release's steps table already had its Phase column dropped by R mid-run | MEASURED |
| 2 | 266 assembly links | The probe read 266 links on its first run (4 with no shape, G was rebuilding) and 265 links with 0 empty on the final run; `expected_links()` reads the instance records | MEASURED |
| 3 | Q1 key: live hours and finish day | Live at the last read: 114.17 h hands, 296.9 h printer, last hand day 23 (the plan said 110.4, 297.0, day 25). R is still moving these | MEASURED |
| 4 | Q7 key gains the 470 mm blocks | Step 15 of the live assembly_order.md carries "60 x 60 x 470"; bom.md carries no wood block row yet | MEASURED |
| 5 | 7 ratings outside `RATINGS_DUE` | foot_saddle_a, tower_stall_up, loadcell_seat_clamp, tie_segment_lap, t_frame_tipping, collet_stack_L112, capture_lift_motor. `RATINGS_DUE` (10) plus these (7) equal the 17 non-underscore keys of `results/step8_ratings.json` | MEASURED |
| 6 | DN 63 (v) 4 "tipping check re-run at 4 bolts" | The `base.stand_node_bolts` source text gives SF 1.88 (1087 N per bolt on a 2045 N pull-out), under `rating.sf_min` 2.0, with no named exception. Row R-17 is red on it | DERIVED |

Tooling notes: new probe `tests/probes/probe_step8_assembly_overlap.py` (freecadcmd, 190 s, BRep round trip strips element maps; mapped shapes did not finish in 6 minutes). Output `results/probes/step8_assembly_overlap.json` (new file, not G's). Plain `STEP8_RATINGS` env override added to `tests/test_step8_parts.py` for red-first runs on a ratings copy.

Rows, tests, red message, result

| Item | Row | Test id | Red message (first run) | Result at close |
|---|---|---|---|---|
| 1 | T-12 | `test_release_rows.py::test_bad_red[T12-stage-renamed]`, `[T12-codefree-tower-late]`; `test_zero_green[T11-codefree-zero]`, `[T11-codefree-day-5-overfull]` | codes removed: "day plan allocates 0.0 h, the Operations table totals 111.9 h"; stage renamed: expected 1 x "stage 'Pillars' has no entry in the day plan", got 0 (`red_item1.log`, 6 failed) | green: 26 of 26 T11/T12 controls, live T-11 and T-12 PASS with and without codes |
| 1 | T-11, T-12 | `check_T11`/`check_T12` read the work column by the header prefix "Sean's work" and match stage names (trailing code optional); a steps-table stage with no day-plan entry fails | | green |
| 3 | R-01, R-08, R-09 | `test_step8_parts.py::test_W9b_rating_outside_gate_recomputes_from_params[7 ids]`, `test_W9b_every_rating_is_in_the_gate_or_in_the_outside_set`, 38 controls (zero live record, capacity 1.99 x load, load 1 % off recompute, stored sf off, capacity over least element, 6 named-exception field plants, foot_saddle_a vs column_foot, missing entry) | `STEP8_RATINGS` on a planted copy (capacity x0.5, load x1.02): 7 of 7 fail, e.g. "rating tower_stall_up: load 410.66 against the recompute 402.6100 (tol 0.01)" (`red_item3.log`) | 45 W9b tests green on the live record |
| 4 | T-09, T-11, Appendix B Q1 | `test_plan_keys.py::test_O24_q1_key_equals_the_live_release`, `test_plan_rows_quote_no_stale_release_figure[T-09,T-11]` | "Q1 key does not state the live hands total 114.2 h; ... last hand day 23"; "T-09 quotes ['110.40']"; "T-11 quotes ['over 25 days']" (`red_item4_plan_keys.log`) | Q1, T-09, T-11 green after the plan edit |
| 4 | O-24 Q7 | `test_O24_q7_key_names_the_wood_blocks_and_their_length` | "bom.md states no wood block length" | RED until R adds the bom.md wood block row (plan key already says 470) |
| 4 | O-25 | `test_O25_full_strip_leaves_no_fact_in_any_release_file` (zero), `test_O25_strip_of_assembly_order_alone_leaves_facts_elsewhere_and_fires` (known-bad), `test_O25_value_copy_changes_1540_in_every_file`, `test_O25_zero_live_release_carries_the_q5_to_q7_facts`; `strip_copy` and `value_copy` build the reader B and C copies | | green |
| 4 | K-18 electrics board | `test_release_rows.py::test_K18`, 6 controls `K18-*` | live: "FAIL K-18: bom.md has no electrics board row" (`red_item4_checks_live.log`) | RED on live (R adds the bom.md row and wood-screw row); controls green |
| 4 | K-19 stand bolts 4 | `test_K19`, 5 controls `K19-*` | live: "FAIL K-19: 'M6 fender washer 18 OD': the stand count reads 8, base.stand_node_bolts has 4" | RED on live (washer row text `stand (8)`); controls green |
| 4 | O-29 wood blocks 470 | `test_O29`, 5 controls `O29-*` (rest height 19.05 + 470 = 489.05 within 0.5 of 489, at or above the capture-end underside 482.39) | live: "FAIL O-29: bom.md has no wood block row" | RED on live; controls green |
| 4 | G-33 stand flange holes | `test_step8_parts.py::test_G33_stand_receiver_flange_holes_are_the_four_inner_positions`, `test_control_G33_stand_holes` | "stand_receiver: 8 holes of D6.6, base.stand_node_bolts has 4 (+4 more)" | RED until G rebuilds and re-probes `step8_parts.json` |
| 4 | R-17 stand bolt tipping | `test_R17_stand_bolt_tipping_reaches_sf_min_or_is_a_named_exception`, `test_control_R17_stand_tipping_exception_and_pull_out` | "cross-stem tipping 1087 N per bolt on a pull-out of 2045 N is SF 1.88, under rating.sf_min 2.0; no NAMED_EXCEPTION accepted by Sean" | RED on the model value (needs Sean's ruling or a fourth bolt line) |
| 2 | C-16 assembly overlap | `tests/test_step8_assembly_overlap.py`: `test_AO1..AO4`, 6 controls (one link moved 1 mm fires for every explained link, planted 5 mm3 pair, band +-0.5 %, missing and empty link, stale probe) | "collet_100p0 / holder: 20754.178 mm3 solid overlap, not an explained pair; washer / wingnut: 1.327 mm3" | AO2 RED on those two pairs; AO1, AO3, AO4 and 6 controls green. `EXPLAINED` holds liftmotor_a, b, c against motor_keepout_a, b, c at 84261.563 mm3 (the motor inside its keep-out prism) |

Plan: `research/sean/jig_test_plan.md` 154 rows (148 plus K-18, K-19, O-29, C-16, G-33, R-17), `python tests/plan_lint.py`: 0 problems; `tests/test_plan_lint.py` green. Edited rows: T-09, T-11, T-12 (+ T controls line), O-24, O-25, R-01, R-08, R-09 (R-01, R-08, R-09 move to PASS-invariant on `test_W9b`), Appendix B Q1 (114.17; 296.9; day 23) and Q7 (470).

Run at close: test_release_rows 17 failures, all outside the rows above except K-18, K-19-class text: test_K10 (shoulder 9 counted from the model, bom.md qty 15), test_T14 (weld_list.md sentence "no outside machining" read as an outside-service request), test_O10 (step 23 places fasteners with no count x size) and their zero_green and bad_red companions; these are release content (R). Everything else in test_release_rows, test_release_check, test_plan_lint, test_plan_keys (8 of 9), test_step8_assembly_overlap (9 of 10), test_step8_parts W9, W9b, R16 controls green.

For G
- `collet_100p0` against `holder` common volume 20754.178 mm3 (start pose): the Loftsman F-4 pair; fix or name it with a reason and a volume in `tests/probes/assembly_overlap_rules.py` (T lists it if you rule it explained).
- `washer` against `wingnut` 1.327 mm3 (sliver over TOL 1.0).
- Control run with 1 mm moves: collet/holder also overlaps stand_receiver by 21.986 mm3 when the collet moves 1 mm (contact today, 0).
- Rebuild and re-probe: `results/probes/step8_parts.json` still holds 8 D6.6 holes on stand_receiver (G-33 red); `output/step8/jig_assembly.FCStd` changes need `freecadcmd tests/probes/probe_step8_assembly_overlap.py` afterwards (AO4 fires on a stale probe).
- Tie lever literals 1621.05, 1125.53, 81.05 in `build_parts/step8_ratings.py` (tie_segment_lap) have no params leaf; T-nut pull-out 2045 N has no leaf (only in the `base.stand_node_bolts` source text). T reads both from the text and a literal.
- R-17: stand bolts at 4 give SF 1.88 under 2.0; Sean rules a named exception (a `stand_bolt_tipping` entry with status NAMED_EXCEPTION and acceptance) or the base changes.

For R
- bom.md: wood block row (item names "Wood block", qty 3, a size cell "60 x 60 x 470", Owned "buy") and electrics board row (qty 1, "a x b" size at most 215 x 80, a wood-screw row in Fasteners whose text names the electrics board; the step that mounts it is in place). `test_K18`, `test_O29`, `test_O24_q7...` turn green on those.
- bom.md washer row text `stand (8)` to `stand (4)` (K-19); M6 x 22 and washer quantities already 40 and 82.
- K-10 shoulder screw qty 15 against 9 counted; T-14 weld_list.md "no outside machining" sentence trips the outside-service regex (reword, or tell T to widen the allowance); O-10 step 23 needs "N M6 x 22"-style counts for the wood screws (12 wood screws #6 x 1/2 is stated; the check reads a size token).
- Day plan header still reads "(phase, hours)": the tests accept either header. Steps table: the test reads the `Stage` column and every stage must appear as a day-plan entry name.
- Step 15 wording: `_range` in the lib anchors on "onto the rails" and the first later step naming "jackscrew|lead screw". The live step 15 keeps "up onto the rails"; a rewording that drops the phrase turns O-08 and O-29 red.
- Plan P rows quote 297.0 h; the release now reads 296.9 h (`jig_test_plan.md` lines 62, 105, 316, 323, 336, 800 are P-section text for the P owner).
- Q1 key re-keys itself from `basement_hours.md`; `test_O24_q1_key_equals_the_live_release` fails when the totals move again and the plan Q1 row needs the new figures.
