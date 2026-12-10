RETURN (17 open)

## Corrections to the brief

Tags: MEASURED (read or run 2026-12-10 at this check), DERIVED (arithmetic on those), DECLARED (ruling).

| # | Brief or report says | Reading | Tag |
|---|---|---|---|
| 1 | Plan at 148 rows after commit f148d9f; baselines as in `step8.75_se_plan_revision2.md` (PASS 57, RED 80, n.a. 11) | Plan carries DN 63 (t) edits (a30663f, mtime 16:56 against the report's 16:31). Count read by script over six-cell rows: 148 rows, PASS 58, RED 79, n.a. 11 (P-12 moved to PASS: margin dropped). Families Y 13, G 31, C 15, S 9, R 13, P 9, K 13, T 11, O 12, F 22 | MEASURED |
| 2 | `print_list.md` lines 3 and 25 read 297.6 | Confirmed. Line 21, line 39, line 41, `basement_hours.md` lines 145 and 147 and `step8_print_time.json` read 297.0 h (margin 3.0 h, one collet size 242.1) | MEASURED |
| 3 | `bom.md` has none of the four DN 63 (p) electrics; line 52 carries "buy with machined ends if offered" | Confirmed (grep isolator, lockout, supply, driver: 0 hits; line 52 read) | MEASURED |
| 4 | Plan P section opens "297.7 h planned against 300, json of 2026-12-09 18:07" (plan line 313) | Stale against its own P-06 (297.0). Open item H4 | MEASURED |
| 5 | Brief: row verdict table over O, T, K rows | Live: O 12, T 11, K 13 (K-07 and K-08 read `bom_stock_allocation.md` and `bom_purchased.md`, not release text): 34 in outline scope, 36 live | MEASURED |
| 6 | Outline OPEN-6: nobody has said whether the loader means +125 or +130.16 | Answered in files (section 3, OPEN-6) | MEASURED |
| 7 | Outline FC1 and plan O-10: Fasteners count "less spares" | `bom.md` Qty is the used count; spares are extra (plywood bolts Qty 42 = `base.plywood_bolts` 42, spares 5; K-11 packs cover qty + spares). Every FC2 to FC8 total equals Qty, not Qty less spares. Open item H6 | MEASURED |

## 1. Plan: items A to G of `step8.75_se_plan_recheck.md` and notes 1 to 4

| Item | Verdict | Row and line read |
|---|---|---|
| A (Baseline form) | CLOSED for Y-01, G-01, G-23, S-01, R-01, R-10, T-08, O-14 | Each Baseline reads `RED-expected (NEW <piece> absent; the existing tests pass today)`. R-01 Requirement lists 17 ids (14 named, `capture_lift_motor`, `jackscrew_bar_buckling`, `jackscrew_bar_critical_speed`); RATINGS_DUE holds 10 (read: tests/test_step8_parts.py line 471; `pytest -k W9 --collect-only` lists exactly those 10); the 7 without a test match the plan list. |
| A (F-19) | CLOSED | `tests/plan_lint.py` line 88 and 107: PASS-invariant on a NEW-method row is a problem with no dependence on the word "predicted"; `test_F19_control_pass_on_new_method_fires` runs with and without the word. Lint on the live plan: 148 rows, 0 problems |
| A, class repeat | OPEN (H1, H2) | R-08 reads PASS on a test id that does not exist. G-26 reads PASS and lists a control "not yet a case in the test" |
| B | CLOSED | S-11 names S4, R5 and R16 tests plus NEW assertions for `thread_start_z` 1072.94 and `anchor_bearing_z` 1052.94 (grep tests: 0 hits); margin test sits in S-03 with 504.90 / 504.95 cases; S-06 has no lateral-gap clause; C-05 zero control states the sweep has no `rail_*` static |
| C | CLOSED | Y-03: half-digit tolerance, 19 reds (16 unresolved names, 3 residuals), zero control `link.pipe_cut_length` 722.0, known-bad 1 mm planted. Rerun of the w4 evaluator on live params: 51 `expr` leaves, 31 within 0.005, 16 unresolved names, 4 residuals at 0.005 (3 at the half digit: `frame_upper.member_length_rail`, `loadcell.s_out`, `stockmap.arm_length`). R-14 carries 0.05 for 282.5 (recompute 282.536) |
| D | CLOSED | G-26 datum names and controls r 80, r 82.6, gap 2.0, area 1000, ABSENT; C-03 and C-05 read `exception {by, family, gap_mm}`, 571 pairs, 36 named; P-06 297.0 / 17.40 / 242.1; P-11 hash first, mtime second; G-22 and P-12 read 299.0. Residual stale text is H4 |
| E | OPEN (H3) | `_over_cap_text()` computes the cap text from the json (line 56). `tests/test_release_check.py` line 96 still pins the literal "tower hours total 41.7". P controls table says so |
| F | CLOSED | O-28 merged into O-08 (Merges table row `O-08 / O-28`); O-17 and O-13 cite K-17; K-17 owns the four electrics |
| G | CLOSED | `tests/plan_lint.py` (126 lines), `tests/reconcile_idmap.py` (56 lines), `tests/test_plan_lint.py` exist; F-19 and the Id map name them |
| Note 1 (G-26 r 90.0) | CLOSED as text, OPEN as Baseline form (H2) | Row says r 90.0 "fires on the predicate (called 2026-12-10; not yet a case in the test)" |
| Note 2 (C-03 pins after the anchor drop) | CLOSED | C-03: sweep reran after DN 63 (o) and the carrier raise, 36 pins held |
| Note 3 (K-06 and O-16 both scan "floor anchor") | CLOSED, no change | one grep; O-16 has a second defect (H5) |
| Note 4 (row counts) | SUPERSEDED | 148 rows, PASS 58, RED 79, n.a. 11 |

## 2. Plan: DN 63 (q) retirements, new rows, DN 63 (t) edits

| Item | Verdict | Reading |
|---|---|---|
| 16 retirements (O-02, 05, 06, 07, 09, 11, 12, 18, 19, 20, 22, 23, 26, 27, T-06, T-07) | PASS | Each has a reason in "Retired at the 8.75.14 revision"; no ID reused; none of the 16 sits in a section table; reconcile errors 0 (no inventory id maps to a retired row). Kept: O-01, 04, 08, 10, 13, 14, 15, 16, 17, 21, 24, 25. Residue of the retirements is H8 |
| C-14 | PASS | 133 family pairs over 54 families, TOL 1.0; zero (probe and sweep as built) and four known-bad controls named; `pytest tests/test_step8_overlap.py` 65 passed |
| C-15 | PASS | carrier on cell top, foot fill 14 695.8 / 15 380 = 95.5 % (arithmetic holds); `test_S5_carrier...` and `test_W3_envelope...[loadcell_carrier]` 4 passed; OV2 (6 nodes) inside the 65 |
| F-22 | PASS | FP-1 to FP-12 with the proxy rule; control subset of the parity and assembly files 58 passed (full 2501 not rerun) |
| F-23 | PASS as RED-expected | `output/topend/` holds `renders/` only; `test_P0_jig_scope_drops_only_te_sections` 1 passed; `tests/test_topend.py` TE-P1, TE-P2 exist. The row does not say how C-02, C-03, C-05 and C-14 re-read their id lists when the sweep switches to `topend_assembly.step` (H7) |
| F-24 | PASS as n.a. | 78 legacy reds stated with the brief's 83; the 61 and 17 are runs g3 and g4, not rerun (703 s and 1336 s) |
| DN 63 (t): S-04 constant, P-12 fit-only, C-09 TOL 1.0, T-06 and T-07 retired, R-01 seven new ids | PASS in the rows; stale text elsewhere (H4) | P-12 PASS: `-k "W5 and tower"` passed in run b |
| Simplicity | NOTE | C-09 and C-14 pass at 1.0 mm3 while the known top-guide relief overlap is +0.848 mm3; no plan row tracks the tightening Sean tied to the Loftsman review. One OPEN line in C-09 (as G-27 carries one) |

## 3. PASS baselines rerun (2026-12-10)

Env: TMP and TEMP `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1, venv python. Logs `D:/Unleashed Robotics/_scratch/cutjig/m875_w9_recheck_se/s_a.log` to `s_i.log`.

| Run | Command (pytest, repo root) | Result | Rows |
|---|---|---|---|
| a | `tests/test_params_bom.py -k "P10_icd_frozen or P6_icd or coaxiality or P2_status_counts or P7_every_assumed or P12 or P13"` | 44 passed | Y-02, Y-07, Y-08 |
| b | `tests/test_step8_parts.py -k "R16 or R5_rail or S4_capture or R1_six or control_rail_set or control_block_margin or W5 and tower or control_rating"` | 9 passed | R-16, S-06, S-04 controls, P-12 |
| c | `tests/test_step8_parts.py -k "W9 and (column_foot or cleat or foot_saddle) or P87_5 or B3_cleat_joint or control_rating_basis"` | 5 passed (the `foot_saddle` selector matches no W9 id: R-08, H1) | R-06, R-07 |
| d | `tests/test_step8_overlap.py` | 65 passed | C-09, C-14, C-15 |
| e | `tests/test_release_check.py`; `python release/release_check.py` | 40 passed; "0 failures in 0 of 7 families; 31 built parts read" | P-01, P-03, K-01, K-04, K-09, T-01, T-02, T-03, T-05, T-09, O-01 |
| f | `tests/test_freecad_finder.py tests/test_probe_import.py tests/test_collet_rule.py` | 77 passed (196.7 s) | F-01, F-02, F-03, F-21, G-27 |
| g | `tests/test_assembly.py -k holder_nut` | 2 passed (35.9 s) | G-26 |
| h | `tests/test_params_bom.py -k "O3_ordered_stop_set or control_stopset or P6d or P18_start_z or W10 or P20 or P22 or P19"` | 14 passed | C-07, C-08, Y-13 (part), F-20 (part) |
| i | `tests/test_step8_assembly_fcstd.py tests/test_step8_fcstd_parity.py -k "ctrl or control"` | 58 passed | C-11, F-09, F-11, F-22 controls |
| lint | `python tests/plan_lint.py`; `pytest tests/test_plan_lint.py` | 148 rows, 0 problems; 12 passed, 1 skipped | F-19 |
| reconcile | `python tests/reconcile_idmap.py --controls` | inventory 1260, map 1260, plan rows 148, errors 0; zero control PASS; known-bad 1 to 4 each fire | Id map |
| id check | script: every `test_*` name in a PASS row's Method and Evidence against `def` in `tests/` and `release/release_check.py` | 149 names, 51 PASS rows; one real miss: R-08 `test_W9_...[foot_saddle_a]`; the other 6 flagged names are `test_X_` prefixes written as families (Y-12, G-08, G-13, G-14, G-27, R-06) and resolve | R-08 |

Rows rerun: 33 distinct PASS rows green (Y-02, Y-07, Y-08, R-06, R-07, R-16, S-06, P-01, P-03, P-12, K-01, K-04, K-09, T-01, T-02, T-03, T-05, T-09, O-01, C-07, C-08, C-09, C-11, C-14, C-15, F-01, F-02, F-03, F-09, F-11, F-21, F-22, G-26, G-27 as named). One row fails its own baseline (R-08).

## 4. Open plan items (exact change)

| # | Rows | Exact change |
|---|---|---|
| H1 | R-08, F-19 | R-08 Baseline: `RED-expected (NEW test_W9 id for foot_saddle_a absent: R-01 extends RATINGS_DUE; test_control_rating_basis_must_state_the_credit passes today)`. R-08 Method: `AUTO NEW test_W9_rating_capacity_covers_the_load[foot_saddle_a]; AUTO test_control_rating_basis_must_state_the_credit`. F-19: add a fourth check to `tests/plan_lint.py` (about 12 lines): every non-pattern `test_*` name in a PASS row's Method must be a `def` in `tests/` or `release/release_check.py`; zero control the live plan after this change; known-bad a copy where R-08 keeps the old Method. Counts after: PASS 57, RED 80 |
| H2 | G-26 | Baseline: `RED-expected (NEW r 90.0 case absent from the predicate control; the 2 tests pass today)`, or delete the r 90.0 clause. Counts after both: PASS 56, RED 81, n.a. 11 |
| H3 | P-06 controls table, `tests/test_release_check.py` line 96 | Compute the tower total from `results/step8_print_time.json` as `_over_cap_text()` does; table cell reads "hours each 5.00 x qty 3 against the live tower total". Delete W-1's "red when the tower group moves" |
| H4 | P header (line 313), Pinned values lines 781, 791, 806, G-22, C-09, controls line 240 | P header: "297.0 h planned against 300, json of 2026-12-10". Pinned line 781: delete "tower print margin 1.0 (P-12)" and its ASSUMED tag (DN 63 (t)). G-22: delete ", margin rule P-12". Controls line 240: "C-09 tolerance 1.0 mm3 (`overlap_rules.TOL`, DN 63 (t))". Pinned line 791: "interference 1.0 mm3 (DN 63 (t)); LLM-PLM 7.4 gives 0.01". One tag for the tolerance in C-09, C-14, W-10 and Pinned line 806: DECLARED (DN 63 (t), Sean 2026-12-10) until the Loftsman review. C-09: add the OPEN line "tighten toward 0.01 mm3 after the top-guide relief review (+0.848 mm3)" |
| H5 | O-16, O-08 | O-16 Requirement and known-bad: "park pin, park block, flag, gear guard or floor anchor". A bare "block" grep fires on the wood blocks O-08 requires, on `cleat_block` and on the linear blocks. Known-bad: "park block" added to `bom.md` in a copy |
| H6 | O-10 | Requirement: "equals the `bom.md` Fasteners Qty (spares are bought on top)". Delete "less spares" |
| H7 | F-23 (or C-05) | Add: "when `topend_assembly.step` replaces the 12.4 solids, C-02, C-03, C-05 and C-14 re-read their id lists and counts (`hood_23c`, `motor17`, `motor23` and their pairs leave or change); the 36 named exceptions are re-measured; a changed pin needs a Design Note". C-05 and C-03 name `hood_23c` today |
| H8 | O-08 Source, K-17 Source, T family map (line 394), Appendix A | O-08 Source: replace "`step8.75_engineer_outline.md` G14" with "outline CN3, ST4, TM7". K-17 Source: replace "(GL28, G25, T7)" with "(T2, TM4, FC8)". Family map: drop "T-06" from the C4 list (C4 still checks template PNGs; no row owns that check; say so or delete the check). Appendix A heading: "(O-22, retired; the writer's scan list, outline X1)" |

## 5. Plan notes (no change required)

1. F-19 known-bad "the file as reviewed (26 problems)": the test skips when `step8.75_se_plan_orig.md` is absent (it is absent in the repo). The three `tmp_path` controls carry it. Delete the skipped test and the clause.
2. P-11's second condition (mtime) is noise on a git working tree (W-5). Probe records the sha256 of each STEP it read; hash alone decides.
3. O-08 (steps 15 to 18), O-21 (step 23 follows 19, 20, 22) and Appendix B Q5, Q7 pin step numbers of the file that the writing wave replaces. The tests key on phrases and Kind, not numbers.
4. K-07 and K-08 need an owner outside the release rewrite (`build_parts/bom_tools.py` regenerates both files).

## 6. Outline: the 15 gaps of `step8.75_se_outline_validation.md`

| Gap | Verdict | Outline line |
|---|---|---|
| O-02 floor strips | CLOSED | row retired (DN 63 (q)) |
| O-04 ledger | CLOSED | CN2 commits Covers and Needs and "before the stem is set" (defect in the count: O1) |
| O-06 265.04 | CLOSED | row retired; ST4 states 262, 265.04 and 170.99 |
| O-08 hold | CLOSED | CN3, ST4, TM7; stop-sleeve text gone (grep sleeve: 0 hits) |
| O-10 counts | CLOSED | FC1 to FC8: every `bom.md` Fasteners row appears (heat-set 24 / 60 / 12 in FC3 and FC4, M5 counts and 24 M4 x 16 in FC4, 4 M6 x 16 in FC7, 86 fender in FC2); totals checked against Qty |
| O-11 cell per step | CLOSED | row retired |
| O-13 tools and electrics | CLOSED | T2, TM4; tool half retired |
| O-14 phrases | CLOSED | "before the stem is set" CN2; "locked out" CN1, L1, TM6; "enable lamp" TM5; "coplanar" TM9; "box beside foot c" ST2; "bottom end" TM10 |
| O-17 lamp and electrics | CLOSED | ST8, TM5, T2, FC8 |
| O-23 glossary | CLOSED | row retired; TM1 to TM10 |
| O-24 Q3 | CLOSED | T3 |
| O-25 third reader | CLOSED | X2 |
| O-26 stage lines | CLOSED | row retired; ST1 to ST8 |
| O-28 | CLOSED | merged into O-08 |
| K-17 | CLOSED | T2, TM4, FC8 |

15 of 15 closed. The model or standard for the supply, isolator and tag is a writing-wave value (section 9), not an outline question.

## 7. Outline: row verdict table (live O, T, K rows against the outline and Appendix B)

| Row | Verdict | Line, or the defect |
|---|---|---|
| O-01 | PASS | ST1 to ST8, FC lines; the 31 built parts each appear by plain name (checked part by part against `parts_cache/step8`) |
| O-04 | FIX | CN2 (O1) |
| O-08 | FIX | CN3, ST4, TM7, Q7 (O2) |
| O-10 | FIX | FC1 to FC8 (O3, O4, H6) |
| O-13 | PASS | T2, TM4 |
| O-14 | PASS | six phrases placed (section 6) |
| O-15 | FIX | L1 to L4, U1, U2 pass; CN1 reads self-contradictory (O7) |
| O-16 | FIX | R10, L0 say "no ... block ... is fitted" next to CN3's wood blocks (O2, H5) |
| O-17 | PASS | ST8, TM5, T2 |
| O-21 | PASS | ST8, FC8 (clause to cut: O5) |
| O-24 | PASS | X2; Appendix B Q1 to Q7 each map to a line (Q1 R5, Q2 T5, Q3 T3, Q4 R4 and T10, Q5 CN2, Q6 L1, Q7 CN3) |
| O-25 | PASS | X2 |
| T-01 | PASS | R9, T1 |
| T-02, T-03, T-04 | PASS | T7 |
| T-05 | PASS | ST2, T7 (42 plywood holes) |
| T-08 | PASS | R4, T8 |
| T-09 | PASS | T9 (110.4 h, `basement_hours.md` line 147) |
| T-11 | PASS | R5, T9 (day 25, line 185) |
| T-12 | PASS | R5, R6, T6, T9 (297.0 h, day 15) |
| T-13 | PASS | T5 |
| T-14 | PASS | R4, T10 (fires on `bom.md` line 52 until the writing wave fixes it) |
| K-01, K-03 | PASS | T5 |
| K-04 | PASS | T3 (wording: O-NOTE 1) |
| K-06 | PASS | T1 |
| K-09 | PASS | T1 |
| K-10 | FIX | FC2 to FC6 (O3, O4, H6) |
| K-11 | FIX | CN2 states 108 nuts in crossbar and stem slots; 6 go into column slots (O1) |
| K-12, K-13 | PASS | R8, T4 |
| K-15 | PASS | T1 |
| K-17 | PASS | T2, TM4, FC8 |
| K-07, K-08 | not outline | test other files; owner in plan note 4 |

Tally: 36 live; 34 in scope: PASS 27, FIX 7 (O-04, O-08, O-10, O-15, O-16, K-10, K-11); 2 not outline. Appendix B: 7 of 7 mapped; the key for Q3 reads "all owned, none bought", the BOM reads "6 owned (4 kit + 2 ordered 2026-12-08)".

## 8. Outline: DN 63 (q) scope, PENDING, open tags

| Check | Result |
|---|---|
| Order constraints limited to safety sequence, T-nuts before brackets, wood blocks | CN1 to CN3 are those three. Other order statements sit in stage reasons: ST4 "stabilizer blocks before lift blocks" and "the group goes on the rails before any arm" (O-05 and O-06 retired), ST5 "arm slid in over the cleat bolt heads before the keeper locks it" (O-05 retired). The first is kept because the brief asked for both lobe radii; the other two are step wording. O6 |
| Fixture or special tool anywhere | None. No trestle, tommy bar, torque wrench, straightedge, feeler set, template or fixture (grep: 0 hits). R3 lists ordinary shop items. The shim set in FC5 has no BOM row (O3) |
| PENDING tags | 0 (the word appears only in the correction line and the check list) |

| Tag | Real open question? | Answer and file | Change |
|---|---|---|---|
| OPEN-A (R1 product wording) | No | `workorder.md` is one paragraph (Manager open C-4). R1 carries no SBIR term; no kept plan row tests R1; Sean wrote the source | Delete the tag and its section 10 bullet; the writer words R1 |
| OPEN-B (wood-block height; built on or carried to) | No | DN 63 (q): "no assembly fixture, prop design or special tool"; Appendix B Q7 and O-08 ask for "three wood blocks, one per column, until the lead screws engage" and no number. "Carried to": the release feeds the group up the rails from the bottom end (`assembly_order.md` step 15, outline ST4), so it is built on the bench and set down on the blocks | Delete the tag; ST4 and CN3 per O2 |
| OPEN-6 (loading +125 or parking +130.16) | No | `params.yaml` line 36 `upper.park_z` (install rule: collar top + core length - `bore_feed`, park tip z_S 1034.05) and line 42 `upper.bore_feed` ("core top inside the drill bore at park"); plan C-08; the release's L2 reads "Ring at park". The core is fed into the bore at park (130.16 above start). The +125 is Quinn's load-pose label and no release step uses it | Delete the tag; L2 "With the ring at its parking position ..."; drop "loading position" and "loading is 125 mm" from TM8 |

## 9. Open outline items (exact change)

| # | Lines | Exact change |
|---|---|---|
| O1 | CN2 | Replace with: "The T-nuts go into each slot before the part that covers it: 102 roll-in nuts in the crossbar and stem before the stem is set and before any saddle, plywood, corner bracket or stand receiver, and 6 roll-in and 96 drop-in nuts in the column slots before the tower skirts and rails; the step table carries a Covers and Needs column that lists each slot line, the step that fills it and the steps that cover it [`bom.md` roll-in T-nut 108, M4 drop-in T-nut 96; plan O-04, K-11]" |
| O2 | ST4, CN3, R10, L0, TM7, Q7 | Name the two kinds: TM7 "A linear block is a HIWIN HGH15CA carriage; a wood block is a cut block of wood that carries the ring group while the lead screws are not engaged, one per column". ST4: "builds the ring group on the bench, feeds it up the rails from their bottom end, and lowers it onto three wood blocks, one per column" (delete "built on the three wood blocks" and "onto the six blocks"). CN3: "From the moment the six linear blocks are on the rails until the lead screws engage, the ring group rests on three wood blocks ... and the wood blocks come out when the lead screws carry the ring". R10 and L0: "no park pin, park block, flag or gear guard is fitted to the finished jig" |
| O3 | FC5 | Delete "with the 0.1, 0.2 and 0.5 mm shim set" (`bom.md` has no shim row: grep shim: 0 hits) or add a BOM row for the shim stock at the writing wave. The bracket cites `bom.md` for a part the BOM lacks |
| O4 | FC2 | Delete "(58 in the crossbar, 44 in the stem)": no table carries the split (`bom.md` has the total 108 and the sources 36 + 42 + 8 + 16 + 6) |
| O5 | FC8 | Delete "with the ring stopping 11.0 mm below the top guide boss at the top stop" and the C-07 bracket: the dry run ends at the capture end, and C-07 is a clearance row with no release text |
| O6 | ST4, ST5 | Delete "stabilizer blocks before lift blocks" and "with the arm slid in over the cleat bolt heads before the keeper locks it" (retired rows' step wording). Keep "the group goes on the rails before any arm is fitted" |
| O7 | CN1 | Replace with: "From the first powered check of the lift stack on, before any hand goes under the drill ring or into the mesh, the drivers are locked out at the isolator and tagged and the enable lamp reads OFF" |
| O8 | L2, TM8, section 10 OPEN-6 | As section 8, OPEN-6 |
| O9 | R1, section 10 OPEN-A, OPEN-B | As section 8; the "Still open" list becomes empty |

NOTE O-1 (T3): "on hand and none is bought" against the BOM's "2 ordered 2026-12-08": write "all owned (two rails ordered 2026-12-08), none left to buy".
NOTE O-2 (FC6): the 9 anchor and guide bearings and the grease sit in no stage line; add them if the writer treats FC1 to FC8 as the full place list.
NOTE O-3 (R2): `release/topend/drilling_templates.md` does not exist (folder holds `_dryrun`, `gen_topend_release.py`, `renders`); the sentence reads as future ("arrive on").
NOTE O-4 (X1, section 11): the banned-code scan has no plan row since O-22 and O-23 retired; it stays a writer rule.

## 10. Known release-text staleness for the writing wave (listed, not fixed)

| File and line | Stale text | Value |
|---|---|---|
| `print_list.md` line 3 | "plan 297.6 h" | 297.0 h (line 21) |
| `print_list.md` line 25 | "compare the running total with 297.6" | 297.0 |
| `print_list.md` line 45 | "Printed share: See the line printed by `python release/release_check.py`" | the sentence with 37 of 73 = 50.7 % (plan P-10, RED) |
| `bom.md` | none of the four electrics | rows: 24 V DC supply sized 3 x 2.0 A, 2-pole DC isolator with lockout hasp, lockout tag (Bought, model or standard, buy count); three step-stick drivers on hand, Vref 0.75 V, buy 0 (K-17) |
| `bom.md` line 52 | "buy with machined ends if offered" | "bar bought plain, ends turned in the shop" (T-14) |
| `bom.md` | no status on Bought rows; no Open items table; no "Why not printed" cell | K-12, K-13, R-13 |
| `bom.md` Bought | Shim stock named nowhere (if FC5 keeps it) | O3 |
| `assembly_order.md` line 41 (L2) | "Ring at park (+125)" | parking position (130.16 above start) |
| `assembly_order.md` | no wood-block rest in steps 15 to 18; no lamp mount or wiring step; no Covers and Needs column; fastener "each" or "per" without totals; the lead screws and drivers are never wired | O-08, O-17, O-04, O-10, O-13 (also finding F21 of the gameplan header) |
| `assembly_order.md` line 3 and L1, line 36 | codes A0 to A6, "Design Note 55", params key `upper.park_lock`, "DERIVED", "MEASURED", "z_S", "pose R", "pose K" | outline section 11 |
| `*.md` titles (6 files, `basement_hours.md` included) | "(Step 8.7.2)" | delete |
| `basement_hours.md` | phase codes A0 to A6, S1 to S6, P0, P1; the hours row per step must follow the eight new stages (C7) | R7, T9 |
| `bom.md` | 6 "DN" and 6 "ruling" mentions, 34 params keys, persona names | outline section 11 |
| `weld_list.md`, `cut_list.md` | "rulings 11, 17", "Designer" | delete |
| `bom_purchased.md`, `bom_stock_allocation.md` (repo root, not release) | brackets 8, T-nuts 115, M6 x 16 106; Allocation lists X and S only; "Jig consumes 1596 mm" | K-07, K-08 (regenerate with `build_parts/bom_tools.py`) |
| `bom.md` Bought: lift motor "on hand (DN 45...)", Home switch "on hand or buy" | owned status not decided | K-12 |
| `drilling_templates.md` column and ring hole rows | move after the anchor drop and carrier raise only if the regeneration was before them (release mtime 02:57 against `params.yaml` 16:30) | regenerate and diff |

## 11. Counts

| Item | Count |
|---|---|
| Plan items A to G | 7 of 7 read: B, C, F, G closed; A closed with a class repeat (H1, H2); D closed with residue (H4); E open (H3) |
| Plan notes 1 to 4 | 3 closed, 1 superseded |
| Plan open items | 8 (H1 to H8) |
| Outline gaps closed | 15 of 15 |
| Outline open items | 9 (O1 to O9); NOTE 4 |
| Open tags | 3 (OPEN-A, OPEN-B, OPEN-6): 0 real open questions, all three deleted by O2, O8, O9 |
| Total open | 17 |
| Plan rows | 148: PASS 58, RED 79, n.a. 11; after H1 and H2: PASS 56, RED 81, n.a. 11 |
| PASS rows rerun | 33; 1 failed its baseline (R-08) |
| Tests run | runs a to i (314 passed), `test_plan_lint.py` 12 passed and 1 skipped, carrier and P0 selections 5 passed; reconcile and release_check exit 0; 0 failed |
| Outline lines | 58 (checked 58) |
| Outline row verdicts | 34 in scope: PASS 27, FIX 7 |
| Not rerun | F-24 runs g3 and g4; F-22 full 2501; run g1 beyond the sample |
| Blocked | none |

Files: logs and the id-check script output in `D:/Unleashed Robotics/_scratch/cutjig/m875_w9_recheck_se/` (`lint.log`, `recon.log`, `pl.log`, `s_a.log` to `s_i.log`, `idcheck.log`). Not edited: plan, outline, params.yaml, release, tests, gameplan, accumulator, CLAUDE.md.

RETURN (17 open)
