# Step 25.3 record: candidate tooth sets

Script `step25_3_candidates.py`, log `step25_3_candidates.log`, CSV `step25_3_candidates_layout_b.csv` (7945 rows; 1989 marked as passing the as-printed floor). Deliverable `gearbox_redesign_candidates.md` (root). Run time 40 to 90 s.

## Checks run
- Controls C1 to C6: all give their stated results.
- Per row: A1 to A12, plus S1 (sun root diameter 24.5 or more, ruling of 2026-12-28).
- Table checks T1 to T7 applied to the deliverable. T8 belongs to the 25.4 script.

## Reject counts, first failing check (as-printed floor / literature floor)
- Layout A, fixed ring. Generated 985,760 / 1,467,648. A1 975,080 / 1,350,042; A5 6763 / 81,372; A6 2584 / 24,991; A8 1331 / 6568; A9 2 / 4675; others 0. Passing 0 / 0.
- Layout A, rows inside the ratio window: 10,680 / 117,606; every one fails A6 or A9.
- Trial figures confirmed: 6.8108 (20/43/37/100, N 3) and 13.1951 (12/60/41/100, N 3). With S1 the literature-floor figure is 9.1731 (16/51/39/100).
- Table A2 (ring 60 to 100, sun-mesh module 1.5 to 2.0, A12 not applied). Generated 30,312,120 / 46,948,608. Module window 30,287,438 / 43,912,776; A1 24,672 / 2,602,032; A5 6 / 304,449; A6 3 / 75,124; A9 1 / 46,455; S1 0 / 5773. Passing 0 / 1999.
- Layout B. Generated 132,541,593 / 192,374,784. A4 (E) 131,164,761 / 189,798,336; A1 1,219,653 / 2,244,165; A4 (D, Z4 > Z2b) 7302 / 11,661; A5 132,324 / 288,058; A6 6021 / 16,070; A8 6978 / 1318; A9 2565 / 6632; S1 0 / 599. Passing 1989 / 7945.

## Departures from the test plan
- A5, Layout B, two-rim planet. The test-plan form (Z3 − Z4)/N holds for a one-rim planet only. The script uses (Z2a × Z4 − Z2b × Z3)/(N × gcd(Z2a, Z2b)), the placement condition for one planet body at every k × 360°/N; it equals (Z4 − Z3)/N at Z2b = Z2a. Effect at the as-printed floor: 1032 passing rows the test-plan form rejects, 582 rows it passes that fail placement. B01311 (20/40/20/100/80, N 3, 16 to 1) is one of the 1032. T8 states that the placement test rules.
- Counting order. Layout B counts the A4 E test first, by block, and Table A2 counts the module window first; the remaining checks run in the order A1 to A12, S1. Full enumeration is 132 to 192 million rows per floor.
- Layout A rim b is generated below Zr (a rim of 100 teeth or more has no centre distance in the ring).
- Layout A has no upper limit on the sun-mesh module in the test plan; Table A2 uses the ruling's 2.0.
- Short list: exact 16 to 1 rows first (up to four), then T6. A row whose ratio repeats one already shown in its band is skipped. Table B has 19 rows against the brief's 12; T6 at 3 rows per band sets the count.
- Planet count in Layout B: test plan A3 allows 3 to 5, the brief's ruling says 3 or 4. The script follows A3. N 5 rows: 366 / 1760; one is in Table B (B07201).

## Checks not run
- None of A1 to A12. A2 and A10 reject nothing by construction; A7 rejects nothing because the generator starts at Zmin.
- T8 (recompute by a second script): Step 25.4.
