# Report outline validation (Step 14)

Date 2026-12-18. Outline: `report_outline.md`, 12 sections plus byline, 62 paragraphs. Contract: `report_test_plan.md`, 149 tests after the Quinn rulings of 2026-12-18 (CS-03 deleted; FB-13 Sean Keppler; F-43 QMOD 732.41; F-25 marine-grade plywood, 20 mm, no mass; FAB-02 plywood stabilizer ring). Tally rerun: 149 tests, suite checks PASS. Script: `research/quinn/cr_scratch/step14/validate_outline.py` (run output `validate_outline_out.txt`, exit 0).

## Result

| Class | Tests | Pass | Fail |
|---|---|---|---|
| Covered by an outline paragraph (82 section, 19 whole-document) | 101 | 101 | 0 |
| Whole-document tests run at Step 14 (CA-01 matrix, WD-C1 cold read, PQ-15 topic-sentence punctuation) | 3 | 3 | 0 |
| Post-draft only (prose, DOCX or PDF required) | 45 | not run | |

## 1. Coverage matrix

Every section test maps to at least one paragraph; every whole-document test maps to a paragraph or is post-draft only; every paragraph covers at least one test. Orphan tests 0, orphan paragraphs 0, unknown IDs 0. Full matrix in the run output.

Controls: zero (full matrix) 0 orphans PASS; known-bad, P8.3 deleted, F-11 orphaned PASS; known-bad, planted paragraph with no test, orphaned PASS.

Post-draft only: AU-02, AU-04, WD-A1, WD-A4, CA-03, CS-01, CS-02, CS-06, PQ-01 to PQ-14, SR-01 to SR-04, SR-06 to SR-11, FB-01 to FB-12, FB-14. Pre-run on the topic sentences with the plan's detector patterns: P-BANNED, P-NEGPAR, P-PROC, P-PUFF, P-ING, P-COPULA, P-DASH, P-HEDGE, P-SOFT, P-CORE, P-GEARBOX, P-TORQUE, P-TEST, P-EMAIL, P-PRIVATE, P-PROCESS, P-KEY, P-STALE, P-HISTORY and the WD-A4 synonym list read 0 hits.

## 2. Numbers carry their fact tests

Every topic sentence holding a digit or a count word cites the test that carries it, and the cited status equals the plan's status. Problems 0. Designations (NEMA 17, NEMA 23, HGR15, HGH15CA, Tr10x8, 30-6060, M6, CF-PC, Table N, Figure N) are not counted as numbers. Controls: number with no fact test fires PASS; status mismatch fires PASS.

## 3. Read-through (WD-C1)

Fresh-context reader given the 61 concatenated topic sentences (`step14/cold_read_input.txt`, byline excluded) and the eight questions: 8 of 8. Question 7 answer names the columns, top bars, extrusion and printed joints, omits the Carlos's elbows and the base; scored against the concept. Zero control (style.md): 0 of 8 PASS. Known-bad control (stand, collet and wing nut sentences deleted, `step14/cold_read_knownbad.txt`): questions 2 and 3 NOT ANSWERED PASS.

Sentences the reader read twice, routed to the Writer at Step 16: P3.2, P3.3, P5.1, P1.7.

## 4. Architecture

Abbreviations. PSRU expands at P1.2 and in the section 7 heading. Every other all-caps token in the topic sentences is on the WD-A1 allowed list. Software Engineer fix 2026-12-18: XL (Prusa XL, product name) added to the allowed list; P-ABBR now joins a hyphen only before a capital or digit, so V-wheel and V-ridge read 0. Controls: XL, V-wheel, V-ridge, CF-PC read 0 PASS; planted ICD fires PASS. Body text tokens to expand or add to the list at Step 15: T6 (6061-T6), RZ028 (ReliaBot lead screw), 2RS (6000-2RS bearing).

Figures and tables.

| Item | Body claim | Source | Tests |
|---|---|---|---|
| Figure 1, whole jig | P1.2 | CUT JIG - QMOD SCREENGRAB 12-16-26.png | CA-02, WD-A2, WD-A3 |
| Figure 2, clamp free-body diagram | P10.2 | FreeCAD render, macro named at Step 15 | AN-02, WD-A2 |
| Table 1, requirements | P10.1 | AN-01 sources | AN-01, CA-05 |
| Table 2, bill of materials by class | P11.1 | release/bom.md, release/topend/bom.md | FAB-01, CA-05 |

## 5. Limitations

Document Structure lists none (Q-R8). The outline holds no limitation, caveat or scope paragraph. Each section ends on a design fact (CA-04); the last paragraph, P12.2, names the eight subsystems of P1.2 (TH-03, RES-01).

## Scripted checks on the outline

- `check_outline_openers.py report_outline.md report_outline.md --identical`: 62 of 62 matched, 0 flags, PUNCT 0. Controls exit 0.
- `check_plain_order.py report_outline.md --step 14`: FLAG 0 after one CHAIN fix in P9.2. Report `research/quinn/cr_scratch/step14_engineer_check_plain_order_report_outline.md`. Controls exit 0.

## Matrix

| Test | Scope | Paragraphs |
|---|---|---|
| TH-01 | WD | P1.1, P1.3, P1.4, P1.5, P1.6, P1.7 |
| TH-02 | WD | P1.1 |
| TH-03 | WD | P1.2, P12.2 |
| TH-04 | WD | P2.1, P3.1, P4.1, P5.1, P6.1, P7.1, P8.1, P9.1 |
| TH-05 | WD | P1.1 |
| WD-C1 | WD | Step 14 cold read, 8 of 8 (Step 19 rerun) |
| WD-C2 | WD | P1.1, P1.2, P1.3, P1.4 |
| AU-01 | WD | P1.1, P2.1, P3.1, P4.1, P5.1, P6.1, P7.1, P8.1, P9.1 |
| AU-02 | WD | post-draft |
| AU-03 | WD | P1.2, P7.1 |
| AU-04 | WD | post-draft |
| WD-A1 | WD | post-draft |
| WD-A2 | WD | P1.2, P10.2 |
| WD-A3 | WD | P1.2, P11.1 |
| WD-A4 | WD | post-draft |
| CA-01 | WD | this matrix |
| CA-02 | WD | P1.2 |
| CA-03 | WD | post-draft |
| CA-04 | WD | P12.2 |
| CA-05 | WD | P10.1, P11.1 |
| CS-01 | WD | post-draft |
| CS-02 | WD | post-draft |
| CS-04 | WD | P3.4 |
| CS-05 | WD | P1.6, P1.7, P4.4, P6.4 |
| CS-06 | WD | post-draft |
| CS-07 | WD | P2.5 |
| CS-08 | WD | P1.3 |
| PQ-01 | WD | post-draft |
| PQ-02 | WD | post-draft |
| PQ-03 | WD | post-draft |
| PQ-04 | WD | post-draft |
| PQ-05 | WD | post-draft |
| PQ-06 | WD | post-draft |
| PQ-07 | WD | post-draft |
| PQ-08 | WD | post-draft |
| PQ-09 | WD | post-draft |
| PQ-10 | WD | post-draft |
| PQ-11 | WD | post-draft |
| PQ-12 | WD | post-draft |
| PQ-13 | WD | post-draft |
| PQ-14 | WD | post-draft |
| PQ-15 | WD | all 62 topic sentences, PUNCT 0 (rerun on prose) |
| SR-01 | WD | post-draft |
| SR-02 | WD | post-draft |
| SR-03 | WD | post-draft |
| SR-04 | WD | post-draft |
| SR-05 | WD | P2.4 |
| SR-06 | WD | post-draft |
| SR-07 | WD | post-draft |
| SR-08 | WD | post-draft |
| SR-09 | WD | post-draft |
| SR-10 | WD | post-draft |
| SR-11 | WD | post-draft |
| FB-01 | WD | post-draft |
| FB-02 | WD | post-draft |
| FB-03 | WD | post-draft |
| FB-04 | WD | post-draft |
| FB-05 | WD | post-draft |
| FB-06 | WD | post-draft |
| FB-07 | WD | post-draft |
| FB-08 | WD | post-draft |
| FB-09 | WD | post-draft |
| FB-10 | WD | post-draft |
| FB-11 | WD | post-draft |
| FB-12 | WD | post-draft |
| FB-13 | WD | P0.1 |
| FB-14 | WD | post-draft |
| SUM-01 | SEC:SUM | P1.1 |
| SUM-02 | SEC:SUM | P1.2 |
| SUM-03 | SEC:SUM | P1.8 |
| FR-01 | SEC:FR | P3.1, P3.2 |
| FR-02 | SEC:FR | P3.3, P3.4 |
| FR-03 | SEC:FR | P3.5 |
| LM-01 | SEC:LM | P4.1, P4.2 |
| LM-02 | SEC:LM | P4.3, P4.4 |
| LM-03 | SEC:LM | P4.5 |
| ST-01 | SEC:ST | P2.1 |
| ST-02 | SEC:ST | P2.3 |
| ST-03 | SEC:ST | P2.2 |
| ST-04 | SEC:ST | P2.5 |
| DL-01 | SEC:DL | P5.1, P5.2, P5.3 |
| DL-02 | SEC:DL | P5.4, P6.5 |
| DL-03 | SEC:DL | P5.5 |
| TE-01 | SEC:TE | P6.1, P6.2, P6.3 |
| TE-02 | SEC:TE | P6.4 |
| TE-03 | SEC:TE | P6.6 |
| PS-01 | SEC:PS | P7.1, P7.2 |
| PS-02 | SEC:PS | P7.5 |
| PS-03 | SEC:PS | P7.3, P7.4, P7.6 |
| IR-01 | SEC:IR | P8.1, P8.2 |
| IR-02 | SEC:IR | P8.5, P8.6 |
| IR-03 | SEC:IR | P8.4 |
| DB-01 | SEC:DB | P9.1, P9.2, P9.3 |
| DB-02 | SEC:DB | P9.3 |
| DB-03 | SEC:DB | P9.4 |
| AN-01 | SEC:AN | P10.1 |
| AN-02 | SEC:AN | P10.2 |
| AN-03 | SEC:AN | P10.4, P10.5 |
| AN-04 | SEC:AN | P10.2, P10.3, P10.4, P10.5 |
| FAB-01 | SEC:FAB | P11.1 |
| FAB-02 | SEC:FAB | P11.2 |
| FAB-03 | SEC:FAB | P11.3 |
| RES-01 | SEC:RES | P12.1, P12.2 |
| RES-02 | SEC:RES | P12.2 |
| RES-03 | SEC:RES | P12.1 |
| F-01 | SEC:ST | P2.2 |
| F-02 | SEC:ST | P2.2 |
| F-03 | SEC:ST | P2.3 |
| F-04 | SEC:AN | P10.3 |
| F-05 | SEC:ST | P2.2 |
| F-06 | SEC:ST | P2.4 |
| F-07 | SEC:ST | P2.3 |
| F-08 | SEC:ST | P2.4 |
| F-09 | SEC:ST | P2.1 |
| F-10 | SEC:ST | P2.5 |
| F-11 | SEC:IR | P8.3 |
| F-12 | SEC:FR | P3.2 |
| F-13 | SEC:FR | P3.2 |
| F-14 | SEC:FR | P3.4 |
| F-15 | SEC:FR | P3.3 |
| F-16 | SEC:FR | P3.2 |
| F-17 | SEC:LM | P4.2 |
| F-18 | SEC:LM | P4.2 |
| F-19 | SEC:LM | P4.3 |
| F-20 | SEC:LM | P4.4 |
| F-21 | SEC:LM | P4.4 |
| F-22 | SEC:LM | P4.6 |
| F-23 | SEC:DL | P5.1 |
| F-24 | SEC:DL | P5.3 |
| F-25 | SEC:DL | P5.2, P11.2 |
| F-26 | SEC:DL | P5.5 |
| F-27 | SEC:DL | P5.3 |
| F-28 | SEC:TE | P6.3, P6.4, P10.4 |
| F-29 | SEC:TE | P6.3, P6.6 |
| F-30 | SEC:TE | P6.4, P8.4 |
| F-31 | SEC:TE | P6.6 |
| F-32 | SEC:TE | P6.5 |
| F-33 | SEC:TE | P6.2 |
| F-34 | SEC:PS | P7.3 |
| F-35 | SEC:PS | P7.4 |
| F-36 | SEC:AN | P10.5 |
| F-37 | SEC:PS | P7.2 |
| F-38 | SEC:PS | P7.5 |
| F-39 | SEC:PS | P7.6, P11.2 |
| F-40 | SEC:IR | P8.2, P8.4, P8.6 |
| F-41 | SEC:IR | P8.4 |
| F-42 | SEC:DB | P9.2 |
| F-43 | SEC:DB | P9.4 |
| F-44 | SEC:DB | P9.4 |
