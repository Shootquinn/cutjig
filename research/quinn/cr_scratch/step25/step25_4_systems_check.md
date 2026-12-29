# Step 25.4 systems check: gearbox_redesign_candidates.md

Script `step25_4_recompute.py`, log `step25_4_recompute.log`. Run time 28 s. 46 comparisons, 0 differ.

## Rows
- Table A: 4 rows checked, 0 differ. Each is one of the two highest-ratio rows of its floor.
- Table A2: 10 rows checked, 0 differ. All 10 are in the recomputed passing set of 1999; short-list order reproduced.
- Table B: 19 rows checked, 0 differ. All 19 are in the recomputed passing set of 1989; row IDs and short-list order reproduced.
- Layout B CSV: 7945 rows checked, 0 differ. Row set equal to the recompute; 1989 rows flagged for the as-printed floor, equal to the recompute.
- Columns recomputed per row: ratio (exact fraction), both modules, aw, smallest tooth count, planet gap, radial margin (0.001), part count, in-phase, notes values (E, D, output-ring module, direction).

## Counts and lead statements
- Layout A, fixed 100-tooth ring: generated 985,760 and 1,467,648; passing 0 and 0; first-fail counts equal on every check.
- Rows inside the ratio window: 10,680 and 117,606. Every one fails planet clearance (A6) or the D220 bore (A9). The lead's statement holds.
- Highest ratio passing the other checks: 6.8108 (20/43/37/100, N 3); 9.1731 (16/51/39/100, N 3); 13.1951 without the sun wall check (12/60/41/100, N 3). Equal to the lead.
- Table A2: generated 30,312,120 and 46,948,608; passing 0 and 1999; first-fail counts equal. Highest ratio at the as-printed floor 9.9225 (20/43/20/83, N 3). Literature floor: ratios 15.00 to 25.61, 23 rows at 16 to 1, ring 60 to 78, smallest gear 17 or fewer (15 at 16 to 1), 1798 with three planets, 201 with four, 119 with both modules 2.0. Equal to the lead.
- Layout B: generated 132,541,593 and 192,374,784; passing 1989 and 7945; first-fail counts equal. As-printed: 23 one-rim (−64.00 to −99.00), 1966 two-rim (+15.09 to +99.97), 655 / 968 / 366 by planet count, 4 rows at 16 to 1. Literature: 43 one-rim, 7902 two-rim, 58 at 16 to 1. Equal to the lead.
- Envelope: 220.000 (18/45/9/72), 218.51 (A2-9-8), 203.947 (24/39/22/100/60, N 4), 199.065 (B00264), sun walls 8.26 and 3.26. Equal.

## Disputed A5, Layout B two-rim planet
Method: N copies of one planet body at k × 360°/N, each indexed by whole rim-a pitches on the fixed ring; residual phase to the sun and to the output ring in tooth pitches, exact fractions.
- The 25.3 form, (Z2a × Z4 − Z2b × Z3)/(N × gcd(Z2a, Z2b)) integer, is right. It agrees with placement on every row that reaches A5 at both floors: 0 disagreements. The test-plan form (Z3 − Z4)/N is the one-rim case of it.
- Sun condition (Z1 + Z3)/N integer: agrees with placement on every row.
- 20/40/20/100/80, N 3: meshes. All residuals 0. Test-plan form fails it (20/3).
- 20/40/20/100/80, N 4: meshes. All residuals 0.
- 30/36/21/100/80, N 5 (B07201): meshes. All residuals 0. Planet gap 0.412.
- 20/40/20/100/62, N 3, rejected by the test-plan form alone (38/3): meshes.
- 20/40/20/100/61, N 3, rejected by the 25.3 form alone: does not mesh. Planets 2 and 3 are 1/6 pitch off on the output ring.
- Count of rows where the two forms disagree, as-printed floor: 1032 + 582 = 1614. Literature floor: 4357 + 2619.
- Layout A stepped form, (Zs × Zpb + Zr × Zpa)/(N × gcd(Zpa, Zpb)): 0 disagreements with placement in Table A and Table A2 at both floors.

## Group B table checks
- T1 columns: pass, all three tables.
- T2 requirements with no source value: pass. Six items, once each, under Open values; no column.
- T3 no tags, no names: tags pass. Names fail on the literal wording: six author-year citations in "Efficiency in the sources" (lines 85 to 87). No vendor or company name.
- T4 no efficiency ranking, no stress: pass.
- T5 full set and rejects: pass for Table B. Fail for Table A2: its 1999 passing rows are in no CSV. Reject counts are under every table.
- T6 short list: pass. Table B and Table A2 reproduce from the sort order with the two 25.3 departures (16 to 1 rows first; a repeated ratio in a band skipped).
- T7 layout with no passing row: pass.
- T8 recompute: pass.
