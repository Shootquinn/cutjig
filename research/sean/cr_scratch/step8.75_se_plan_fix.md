Corrections to the brief

| Brief says | Reading | Tag |
|---|---|---|
| H1 adds a fourth check to `tests/plan_lint.py` | `tests/plan_lint.py` is outside the FILE SET; not edited. The check is not in the repo. F-19 text is unchanged and claims no fourth check. A one-off script over the live plan (every `test_*` name in a PASS row's Method and Evidence against `def` in `tests/` and `release/release_check.py`) finds 0 misses after the R-08 edit except G-14 `test_P87_1`, `test_P87_4` (test_X_ prefixes written as families, resolve) | MEASURED |
| Plan counts PASS 58, RED 79, n.a. 11 | After H1 and H2: PASS 56, RED 81, n.a. 11 (lint cell parser, 148 rows) | MEASURED |
| H4 "C-09: add the OPEN line" | C-09 already carried "tighten toward 0.01 after the top-guide review" in its Requirement; moved to a labelled OPEN sentence in Method with +0.848 mm3 | MEASURED |
| Plan note 2 (P-11 mtime is noise) | Not a listed item; only the params mtime corrected (16:30:59). Row logic unchanged | n.a. |
| C-03 zero control "165 pairs at least 10.0" (not in the FC list) | 571 - 36 named = 535 pairs with min >= 10.0 (sweep json); corrected | MEASURED |
| `tests/test_release_check.py` line 96 literal | `_tower_total_text()` reads `groups.tower.machine_h` (41.7) and `count` (3) from `results/step8_print_time.json` | MEASURED |

Files written: `research/sean/jig_test_plan.md`, `tests/test_release_check.py`, this report. `step8.75_se_idmap.json` untouched (no row id changed; reconcile errors 0).

Closure table (item or defect, row, old, new, authority read)

| Item | Row | Old | New | Authority read |
|---|---|---|---|---|
| H1 | R-08 | PASS on `test_W9_...[foot_saddle_a]` | Baseline RED-expected (NEW test_W9 id absent); Method names `test_W9_rating_capacity_covers_the_load[foot_saddle_a]` NEW and the existing control | `tests/test_step8_parts.py` 471 (`RATINGS_DUE`), 994, 1841 |
| H1 lint half | F-19 | no check | CLOSED after the file set was widened: `test_F19_control_dangling_test_id_on_pass_row_fires` added to `tests/test_plan_lint.py` first and red against the old lint (1 failed, an assertion, 13 deselected); then the check in `tests/plan_lint.py` (every backticked `test_*` in a PASS row's Method or Evidence is a `def` under `tests/`, a name that is the prefix of a def counts, names ending `_` skipped): control green, live plan 148 rows 0 problems, `pytest tests/test_plan_lint.py` 13 passed, 1 skipped. F-19 row text still lists three checks | coordinator message; `tests/plan_lint.py` |
| H2 | G-26 | PASS-invariant, r 90.0 "not yet a case" | RED-expected (NEW r 90.0 case absent; 2 tests pass today) | `pytest tests/test_assembly.py -k holder_nut`: 2 passed |
| H3 | P-06 controls, W-1, `tests/test_release_check.py` | literal "tower hours total 41.7"; "red when the tower group moves" | computed from json; W-1 and both P-06 cells say so | `results/step8_print_time.json`; file 40 passed before and after |
| H4 | P intro | 297.7 h, json 2026-12-09 18:07 | 297.0 h, json 2026-12-10 | json total 297.0 |
| H4 | Pinned 781 | tower margin 1.0 ASSUMED | deleted with its tag | DN 63 (t); P-12 |
| H4 | G-22 | ", margin rule P-12" | deleted | P-12 body |
| H4 | line 240 | C-09 0.01 mm3 | 1.0 mm3 (`overlap_rules.TOL`, DN 63 (t)) | `tests/probes/overlap_rules.py` TOL 1.0 |
| H4 | Pinned 791 | interference 0.01 | 1.0 mm3 (DN 63 (t)); LLM-PLM 7.4 gives 0.01 | same |
| H4 | Pinned 806, W-10, C-09, C-14 | TOL ASSUMED / untagged | DECLARED (DN 63 (t), Sean 2026-12-10, until the Loftsman review) | same |
| H4 | C-09 | no OPEN line | OPEN: tighten toward 0.01 after the top-guide relief review (+0.848 mm3) | recheck section 2 |
| H4 | B-3 | margin "is ASSUMED" | "was ASSUMED and is dropped (DN 63 (t))" | P-12 |
| H5 | O-16, controls O-16 | bare "block" | "park pin, park block, flag, gear guard or floor anchor"; known-bad "park block" in a copy; zero: wood blocks, `cleat_block`, linear blocks do not fire | recheck H5 |
| H6 | O-10 | "less spares" | "equals the `bom.md` Fasteners Qty (spares are bought on top)" | `release/bom.md` Qty |
| H7 | F-23 | no id-list re-read | C-02, C-03, C-05, C-14 re-read ids and counts when `topend_assembly.step` replaces the 12.4 solids; 36 exceptions re-measured; changed pin needs a Design Note | recheck H7 |
| H8 | O-08 Source, K-17 Source, family map, Appendix A heading | G14; (GL28, G25, T7); T-06 in C4; (O-22) | outline CN3, ST4, TM7; (T2, TM4, FC8); T-06 dropped, "no row owns the PNG file check"; "(O-22, retired; the writer's scan list, outline X1)" | recheck H8 |
| FC 1 | C-03 | dz -40 to -91; 7.50 at -500, -390 | dz -90 to -40; 7.50 at -500, -500, -320 | `results/probes/step8_sweep.json` pairs (6.00: -90, -70, -50, -40; 7.50: jackscrew_a, b at -500, c at -320) |
| FC 2, 3 | R-01, R-16 | SF 9.083 | 9.084 | `results/step8_ratings.json` `jackscrew_bar_buckling.sf` 9.084 |
| FC 4 | Y-01 | `te_` 290 | 304 | `params.yaml` yaml count: te_ 304, jig 785, all 1089 |
| FC 5 | K-12 | 16 rows | 17 rows | `release/bom.md` lines 48 to 64 |
| FC 6, 7 | P-11, W-5 | params mtime 08:46:56 | 16:30:59 | file stat 2026-12-10 16:30:59 |
| FC 8 to 13 | Pinned 781, 806, W-10, line 240, Pinned 791, P intro | see H4 | see H4 | see H4 |
| FC 14 | C-15 | 95.5 % | 95.55 % (14 695.761 / 15 380) | `results/probes/step8_overlap.json` 14695.761; `tests/test_step8_overlap.py` 15380 |
| FC 15 | C-10 | 3 378 | 3 348 zero records of 76 559 | `results/probes/step8_parts.json` `min_dist` count |
| FC 16 | G-04 | 1 408 786.6; 589 831.3 | 1 408 848.8; 589 857.3 | `step8_parts.json` column_a 1408848.768, t_stem 589857.274 |
| First-pass P-11, Pinned tower margin | P-11, Pinned 781 | stale mtime; margin | closed above | same |
| Coordinator add | Appendix B Q3 | "all owned, none bought" | key: 6 rails (Owned "6 owned (4 kit + 2 ordered 2026-12-08)"), 6 blocks used 2 spare (8 owned); two rails ordered 2026-12-08, nothing left to buy; answer "2 rails ordered 2026-12-08, none left to buy" | `release/bom.md` lines 48, 49 |
| Dangling test id | R-08 | nonexistent id | see H1 | grep `tests/` |
| DN 63 (t) leftovers | P intro, tower margin, TOL | 297.7; margin; 0.01/ASSUMED | 297.0; none; 1.0 DECLARED (grep of the plan: 0 remaining) | DN 63 (t) |
| Unrecomputed rows | K-03 | not recomputed | scan scope stated: cut_list lines 9 to 11, bom lines 14, 32, 34: 0 hits; "cut to" hits are jackscrew rows. No change to the verdict | `release/cut_list.md`, `bom.md` |
| | R-03 | 1832.41 | recomputed 1832.4131 (3 x 402.61 + 63.668 x 9.81); 1832.43 at 63.67; 1852.9227 old; unchanged, recompute added | `params.yaml` `stop.rated_load` |
| | R-04 | tolerance 0.0003 | recomputed 402.589, 5.3e-5 relative; T 0.6 gives 409.412, 7.4e-5; unchanged, recompute added | `params.yaml` `liftload.f_stall_up` |
| | S-07 | count | (1 + 1) x 3 = 6 from params; bom line 49 qty 6, spares 2, Owned "8 owned"; unchanged | `params.yaml`, `bom.md` |
| | S-12 | probe file named | named tests exist in four legacy files; `probe_step8_stand_poses.py` absent (the row is NEW for it); files named in the row | `tests/` grep; `test_G1` docstring 10.01 and 4.0 |
| | C-14 | 133 pairs, 54 families | recomputed `PLACEHOLDER` 54 keys, 133 pairs; probe 266 x 200, 2872 pairs, 1225 records, 22 shadowed; sweep 368 overlap pairs, `open_overlap` empty; unchanged | `overlap_rules.py`, `step8_overlap.json`, `step8_sweep.json` |
| | F-22 | 34 FCStd, FP-1 to FP-12 | not rerun (the parity test rewrites `results/probes/step8_fcstd_controls.json`); cites the committed run g2 | brief |
| | F-23, F-24 | | F-23 `output/topend/` holds `renders/` only; F-24 counts cite runs g3, g4, not rerun | recheck section 2 |

Runs (venv python, TMP and TEMP under `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1)

| Command | Result |
|---|---|
| `pytest tests/test_release_check.py` before the H3 edit | 40 passed |
| same after | 40 passed |
| `python tests/plan_lint.py` | 148 rows, 0 problems |
| `pytest tests/test_plan_lint.py` (before H1 check) | 12 passed, 1 skipped |
| `pytest tests/test_plan_lint.py` (after H1 check and control) | 13 passed, 1 skipped |
| `python tests/reconcile_idmap.py --controls` | inventory 1260, map 1260, plan rows 148, errors 0; zero control PASS; known-bad 2, 3, 4 fire |
| `pytest tests/test_step8_parts.py -k control_rating_basis` | 1 passed |
| `pytest tests/test_assembly.py -k holder_nut` | 2 passed |
| Baseline count, lint cell parser | PASS 56, RED 81, n.a. 11 (148) |

Not run: `tests/test_step8_fcstd_parity.py` (brief). Open for the orchestrator: `tests/plan_lint.py` fourth check (H1), `bom.md` and outline items in the recheck sections 9 and 10 (outside this file set).
