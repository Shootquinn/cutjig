SOURCE GATE FAILED (16 defects)

## Corrections to the brief

- The brief says the delta set is 21 first-pass defects plus the rows revision 2 lists. The revised plan has 148 rows (old 160): 5 new (C-14, C-15, F-22, F-23, F-24), 17 retired or merged, 93 changed, 50 unchanged. MEASURED.
- Params: 785 jig leaves, status 141 DECLARED / 396 ASSUMED / 39 VERIFIED / 209 DERIVED. The whole file has 1089 leaves; Quinn's `te_` block has 304, not 290. MEASURED.
- TOL 1.0 mm3 is a test constant (`tests/probes/overlap_rules.py`), not a params leaf. MEASURED.

## Defect table

| # | Location | Grade | Plan text | Source reads |
|---|---|---|---|---|
| 1 | C-03 | DIFFERS | 12 pairs at 6.00 sit at dz -40 to -91; 3 pairs at 7.50 at dz -500, -390 | `results/probes/step8_sweep.json`: dz -90 to -40; 7.50 pairs at -500, -500, -320 |
| 2 | R-01 | DIFFERS | SF 9.083 | `results/step8_ratings.json` jackscrew_bar_buckling sf 9.084 |
| 3 | R-16 | DIFFERS | SF 9.083 | same, 9.084 |
| 4 | Y-01 | DIFFERS | `te_` block 290 leaves | `params.yaml`: 304 |
| 5 | K-12 | DIFFERS | Bought table 16 rows | `release/bom.md` lines 48-64: 17 rows |
| 6 | P-11 | DIFFERS | params.yaml mtime 08:46:56 | 2026-12-10 16:30:59 (probe mtime 04:31:11 and epoch 02:35:09 are right) |
| 7 | Corrections W-5 | DIFFERS | same mtime | same |
| 8 | Pinned values line 781 (first-pass #21) | DIFFERS | tower print margin 1.0 (P-12) ASSUMED | P-12 and DN 63 (t) drop the margin |
| 9 | Pinned values line 806 | DIFFERS | TOL tagged ASSUMED | C-09 and DN 63 (t): DECLARED |
| 10 | Corrections W-10 | DIFFERS | TOL tagged ASSUMED | DECLARED |
| 11 | Plan line 240 (controls under C) | DIFFERS | C-09 tolerance 0.01 mm3 | TOL 1.0 |
| 12 | Pinned values line 791 | DIFFERS | interference 0.01 mm3 | TOL 1.0 |
| 13 | P section intro, line 313 | DIFFERS | 297.7 h against 300, json of 2026-12-09 18:07 | `results/step8_print_time.json` 297.0 h |
| 14 | C-15 | DIFFERS | foot fill 95.5 % | 14695.761 / 15380 = 95.551 %, prints 95.6 % |
| 15 | C-10 (spot sample) | DIFFERS | 3 378 zero-distance records | `step8_parts.json`: 3348 at 0.0 |
| 16 | G-04 | DIFFERS | column 1 408 786.6 mm3; t_stem 589 831.3 mm3 | probe: column_a 1 408 848.768; t_stem 589 857.274 |

## Job 1: the 21 first-pass defects

VERIFIED against the committed repo (current text matches): O-06 (row retired; Corrections B-7 matches), G-29, G-22, G-26, P-03, P-06, P-12 body (margin dropped), C-05, F-14 (34 designs), T-12 (297.0 / 20 = 14.85, day 15), Appendix B Q1, Corrections A-11, A-14, B-3, B-4, V-10, V-11, Pinned print hours, Pinned jackscrew.length (DECLARED).
Still defective: P-11 (new mtime, defect 6), Pinned tower margin (defect 8). Count 19 VERIFIED, 2 still defective.

## Job 2: revision 2 rows and pins

Every DN 63 (o) pin equals live params: anchor_z, length, bar_length 841.72, thread_start_z, anchor_bearing_z, capture_margin 5 (DECLARED), capture room 505.00, lift_rail_z, rail_overrun, collar.od, top_wall_floor 2.0, pad_coplanar_tol 0.05. Tags match the leaves. DN 63 (n) to (t) quotes match gameplan.md lines 321-327. S-04 stabilizer gap 6.14, lift end gap 10.00, rail tops 1870.55 and 1865.55, holder datums and tower print z 299.0 recompute from `step8_parts.json`. Sweep (571 pairs, 36 exceptions, 6 overlap pairs), overlap probe (2872 pairs, 1225 records) and test counts (freecad_finder 33, release_check 40, plan_lint 13, overlap 65) match. Plan lint reads 148 rows, 0 problems. `release_check.py` exits 0 (0 failures; printed share 50.7 %). Pytest: tower W5 1 passed, plan_lint/probe_import/freecad_finder 48 passed 1 skipped, holder_nut 2 passed. New rows C-14, F-22 to F-24 not individually closed.

## Job 3: outline

Graded and matching: print_list.md lines 3, 18, 21, 25, 41; 297.0 h, 110.4 h hands, day 25, printer day 15; 37 parts in 10 jobs; 50.7 % printed share (release_check); bar 841.72, capture room 505.00, drill ring 262 / 265.04 lobe corner (step8 b4 note, MEASURED 246.8987 half-width). UNVERIFIED (not completed): remaining FC2 to FC7 counts against bom.md, TM8 values 125 / 130.16, ST4 170.99, T10 1000 mm, correction row 10, and the outline's "58 lines (194 file lines)" claim (file has 200 lines). Each needs a line-by-line pass against bom.md and params.

## Job 4: 20 unchanged rows

Sample (Random(875)): C-01, C-10, G-05, G-19, K-03, K-07, K-08, K-10, O-21, P-04, P-10, P-13, R-02, R-03, R-04, S-07, S-12, T-11, T-13, Y-11. Drift in C-10 (defect 15). Matching: C-01, G-05, G-19, K-07, K-08, K-10, O-21, P-04, P-10, P-13, R-02, T-11, T-13, Y-11. K-03, R-03, R-04, S-07, S-12 test names exist; their numbers are not recomputed.

## UNVERIFIED sources (not on disk)

G-15, Y-13 (NEMA ICS 16), Y-08 (HIWIN figure), ASTM D1785; U-1 to U-8 stand.
