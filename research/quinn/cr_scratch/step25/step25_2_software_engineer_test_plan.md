# Test plan: candidate tooth-set table (Step 25.2)

REQ = `step25_1_engineer_requirements.md`, cited by line (l.). NOTE = `gearbox_stepped_planet_wolfrom_note.md`, cited by section. S24 = `step24/step24_4_ratio_check.py`. 26 checks: 6 controls, 12 per-candidate, 8 table.

Pass rule for the table: C1 to C6 give their stated results, every row shown passes A1 to A12, T1 to T8 hold, and the 25.4 script reproduces the row set and every recomputed column inside the T8 tolerance.

## Symbols

- Layout A, stepped single stage: sun Zs, planet rim a Zpa (on the sun), rim b Zpb (on the ring), ring Zr, N planets.
- Layout B, Wolfrom: sun Z1, planet rim a Z2a (on the sun and on Z3), rim b Z2b (on Z4), fixed ring Z3, output ring Z4, N planets. One-rim planet: Z2b = Z2a.
- m = transverse module, mm. Ring mesh module m_r = 2.0 (REQ l.24). aw = centre distance, mm. Tip diameter = m(Z + 2); root diameter of an external gear = m(Z − 2.5), of a ring = m(Z + 2.5); zero profile shift (NOTE section 4 uses addendum 1 module).
- Tooth counts are integers. Ratios are exact fractions (S24 method).

## Thresholds Quinn sets

Each is one named constant at the top of the 25.3 script. The table header states the values used.

1. Print floor: smallest tooth count Zmin and smallest module m_min. No source gives a limit for CF-PC on this printer (REQ l.65). Default: the as-printed sizes, Zmin 20 and m_min 2.0 (REQ l.46, l.47). The literature set printed 9 teeth at module 1.5 in resin (REQ l.51).
2. Wolfrom profile-shift allowance, in teeth: E = Z1 + 2·Z2a − Z3, and D = abs(Z4 − Z3) for a one-rim planet. No source gives a limit. Default: 0 ≤ E ≤ 2 and 1 ≤ D ≤ 4, the values in the two worked sets (18/22/60/63: E 2, D 3; 20/29/76/80: E 2, D 4; NOTE section 2).
3. Rows shown per layout, per ratio band (T6). Default 3.

## Controls, run before any candidate

A control that does not give its stated result stops the run.

| ID | Input | Stated result | Source |
|---|---|---|---|
| C1 | 60/20/100 N 5 and 20/40/100 N 3, as Layout A with Zpa = Zpb | Ratios 2.6667 and 6.0000; both fail A1; both pass A5 (32 and 40) | NOTE section 2, section 6; S24 B1, B2, C4 |
| C2 | Same two sets, A6 | Pass: 2 × 80 × sin 36° = 94.05 against tip 44.0; 2 × 60 × sin 60° = 103.92 against tip 84.0 | NOTE section 4 (47.0 against 22 and 52.0 against 42, in modules) |
| C3 | 60/20/100 with N 7; 20/40/100 with N 5 | First fails A5 (160/7). Second fails A6: 2 × 60 × sin 36° = 70.53 against tip 84.0 | S24 C5; NOTE section 4 |
| C4 | Wolfrom 18/22/60/63 N 3 and 20/29/76/80 N 4 | Ratios 91.000 and 96.000; both pass A5; both fail A12 (fixed ring 60 and 76) | NOTE section 2, section 4, section 6 |
| C5 | Simple 9/27/63, module 1.5, N 3 | Ratio 8.000; fails A7 and A8 at the default print floor | NOTE section 2, section 6; REQ l.51 |
| C6 | Current gearbox as one row: two stages in series, 13 parts | Fails A2 (two simple stages in series is outside layouts A and B) and A11 (13 is not below 13) | REQ l.54 |

## A. Per-candidate checks

A row enters the table only when it passes all twelve. The script counts the rows each check rejects.

| ID | Check | Formula | Pass | Threshold from | Formula from |
|---|---|---|---|---|---|
| A1 | Ratio in the window | A: i = 1 + (Zr × Zpa)/(Zs × Zpb). B: i = (1 + Z3/Z1)/(1 − (Z2b × Z3)/(Z2a × Z4)) | 15 ≤ abs(i) ≤ 100. A zero denominator fails | REQ l.5 | NOTE section 2 (Willis; SRC-1 p. 62, SRC-4 p. 128) |
| A2 | Layout and stage count | A = 1 stage. B = 2 sub-transmissions on 1 carrier | Layout is A or B; stages ≤ 2 | REQ l.5, l.6, l.7 | NOTE section 7 (SRC-12 p. 37, SRC-3 p. 3) |
| A3 | Planet count | N | A: N is 3 or 4. B: N is 3, 4 or 5 | REQ l.8, l.35 (fewer than five, layout A) | NOTE section 4 (SRC-1 p. 63: ratio limit falls from 3 to 5 planets) |
| A4 | Common centre distance on one planet axis | A: aw = m_r(Zr − Zpb)/2; the sun mesh gets m_a = 2·aw/(Zs + Zpa). B: aw = m_r(Z1 + Z3)/4; E = Z1 + 2·Z2a − Z3; two-rim: m_4 = 2·aw/(Z4 − Z2b); one-rim: m_4 = m_r, D = abs(Z4 − Z3) | A: both meshes give the same aw to 0.001; m_a goes to A8. B: E inside threshold 2; one-rim D inside threshold 2; two-rim Z4 > Z2b, m_4 goes to A8 | Threshold 2 | NOTE section 4 (aw = 40 and 30 modules for the current stages); S24 B4 (Zr = Zs + 2·Zp) |
| A5 | Equal spacing of N identical planets | A: (Zs × Zpb + Zr × Zpa)/(N × gcd(Zpa, Zpb)). B: (Z1 + Z3)/N and (Z3 − Z4)/N | Each value is an integer | n/a | A: derived for a one-piece stepped planet; equals (Zs + Zr)/N at Zpa = Zpb, NOTE section 6 (SRC-5 p. 3, SRC-12 p. 38). B: NOTE section 6 (SRC-3 p. 4), section 4 (SRC-1 p. 63) |
| A6 | Clearance between neighbouring planets | gap = 2 × aw × sin(180°/N) − largest tip diameter on the planet | gap > 0 | n/a | NOTE section 4 (SRC-12 p. 38) |
| A7 | Smallest tooth count | min over sun and planet rims | ≥ Zmin | Threshold 1 | REQ l.47, l.51 |
| A8 | Smallest module | min over all meshes | ≥ m_min | Threshold 1 | REQ l.46, l.51 |
| A9 | Radial fit | A: reach = aw + m_a(Zpa + 2)/2. B: output ring root diameter = m_4(Z4 + 2.5) | A: reach ≤ 97.0 passes; 97.0 < reach ≤ 110.0 passes with rim a above the ring housing (z above 1793.19) and the row says so; above 110.0 fails. B: root diameter ≤ 203.992 | REQ l.21 (bore D220), l.23 (lip r 97.0, housing top z 1793.19), l.24 (ring root 203.992 inside the 220.00 housing) | Tip and root from Symbols |
| A10 | Axial fit | length = 16.0 × (rims or ring bands in the stack). A with rim a above the housing: 16.0 inside 1820.39 − 1793.19 = 27.20 | length ≤ 102.50; 16.0 ≤ 27.20 | REQ l.22, l.23, l.48 | n/a |
| A11 | Part count | A: N + 3. B: N + 4 (sun, N planets, two rings, carrier) | below 13 | REQ l.54 | NOTE Lead and section 1 |
| A12 | Fixed ring | A: Zr. B: Z3. Module m_r | Tooth count 100, m_r 2.0 | REQ l.24, l.30 | n/a |

A10 gives 32.0 on every row at tooth width 16.0, so it rejects nothing. It stays because it sets the free-length figure under the table (102.50 − 32.0 = 70.50).

Recorded per row with no pass line: output direction (sign of i); in-phase meshing, all tooth counts multiples of N (NOTE section 6, SRC-7 p. 16); planet type (one-rim, two-rim). A one-rim planet needs no alignment between rims (NOTE section 6, SRC-1 p. 64).

## B. Table checks

| ID | Check | Pass |
|---|---|---|
| T1 | Columns | Exactly these, in this order: row ID; layout and planet type; N; tooth counts; ratio (signed, 4 decimals); module of each mesh; aw; smallest tooth count; planet gap; radial margin (A: 110.0 − reach; B: 203.992 − root diameter); part count; in-phase (yes or no); notes |
| T2 | Requirement with no source value | REQ l.60 to l.64 and l.67 (closing torque, closing angle, efficiency floor and back-drive, backlash, duty, output ring position) get no column and no number. Each is stated once in one list under the table. A gap that differs between rows is stated once in that row's notes cell. No row has a placeholder value or an estimate for a gap |
| T3 | No tags, no names | No row has a provenance tag (DERIVED, MEASURED, SOURCED or similar) and the table has no tag legend. No vendor, company or person name |
| T4 | No efficiency ranking, no stress | No efficiency column and no sort by efficiency: the note gives a loss formula for a simple stage only (NOTE section 3, SRC-4 pp. 131-132, allowance 1.15 to 1.30) and none for the stepped stage or the Wolfrom set. The sourced Wolfrom values (0.71 at 91 to 1; 0.90 to 0.97 at 96 to 1, mesh loss only; 0.10 to 0.20 printed resin) are stated once under the table. No stress, torque-capacity or life figure for a printed part |
| T5 | Full set and rejects | Every passing row is in a CSV beside the table with the T1 columns. Under the table, per layout: rows generated, rows rejected by each of A1 to A12, rows passing |
| T6 | Short list | The table shows, per layout and per ratio band 15 to 20, 20 to 30, 30 to 50, 50 to 75, 75 to 100, the first rows up to threshold 3 in this order: one-rim first; N ascending; smallest tooth count descending; smallest module descending; tooth counts ascending. Every shown row is in the CSV |
| T7 | Layout with no passing row | The table has one line for that layout: the check that rejects the most rows, and the highest-ratio row that passes A2 to A12 with its ratio |
| T8 | Recompute by the 25.4 script | From the generator bounds and the three thresholds alone, the second script reproduces: the set of passing rows (same tooth counts and N), ratio (equal as exact fractions), each module, aw, planet gap and radial margin (to 0.001 mm), part count, in-phase flag, and the T5 counts (exact). A5 is recomputed by a second method: place one planet body at 0°, then test that the same body meshes both rims at every k × 360°/N. Any row where the A5 formula and the placement test disagree is listed, and the placement test rules |

Generator bounds, stated in the table header: Zs or Z1 from Zmin to 80; planet rims from Zmin to 120; Z4 from 60 to 130.

## Trial run of the checks

Scratch enumeration, Layout A, 100-tooth ring at module 2.0, N 3 or 4, checks A3 to A12:

| Print floor | Highest ratio that passes | Tooth set |
|---|---|---|
| Zmin 20, m_min 2.0 | 6.81 | 20/43/37/100, N 3, reach 108.0 |
| Zmin 9, m_min 1.5 | 13.20 | 12/60/41/100, N 3, m_a 1.639, reach 109.8 |

No Layout A row reaches 15 to 1 at either print floor. The limit is A9 with A6: the ratio needs rim a larger than rim b, and rim a then passes the D220 bore or the next planet. T7 covers this result. A 16 to 1 stepped stage needs a ring other than the fixed 100-tooth ring, a smaller module than 1.5, or a larger bore.

Layout B, same run, N 3 to 5: 1536 rows pass at Zmin 20, m_min 2.0 (23 one-rim, ratios 64 to 99, output reversed, Z4 96 or 97); 7171 at Zmin 9, m_min 1.5. Two-rim rows start at 15.07 to 1. Trial bounds: Zs to 60, Zpb to 90, Z2b to 59; the counts change at the generator bounds above.
