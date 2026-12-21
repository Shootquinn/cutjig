# run_report_tests.py: research/quinn/cr_scratch/step19/build_source.md

Date 2026-12-21. Plan `report_test_plan.md` sha256 1fbb3da70a24a67a; build source sha256 4672f65385b4d04d; outline `report_outline.md` sha256 d879bf5983417e43.

Controls: 84 PASS, 0 FAIL, 1 NOT RUN (DOCX). Output counts.

## Summary

| ID | Group | Mode | Sev | Result | Hits | Kept |
|---|---|---|---|---|---|---|
| WD-A1 | CA | A | B | PASS | 0 | 0 |
| WD-A3 | CA | A | B | PASS | 0 | 0 |
| WD-A4 | CA | A | I | PASS | 0 | 0 |
| CA-01 | CA | A | B | FAIL | 78 | 0 |
| CS-01 | CS | X | B | PASS | 0 | 0 |
| CS-02 | CS | X | B | PASS | 0 | 0 |
| CS-05 | CS | A | B | PASS | 0 | 0 |
| CS-08 | CS | A | B | PASS | 0 | 0 |
| CS-09 | CS | A | B | PASS | 0 | 0 |
| CS-10 | CS | A | B | PASS | 0 | 0 |
| PQ-01 | PQ | A | B | PASS | 0 | 0 |
| PQ-02 | PQ | X | B | PASS | 0 | 0 |
| PQ-03 | PQ | X | B | PASS | 0 | 0 |
| PQ-05 | PQ | A | B | PASS | 0 | 0 |
| PQ-06 | PQ | A | B | PASS | 0 | 0 |
| PQ-07 | PQ | A | I | PASS | 0 | 0 |
| PQ-08 | PQ | A | B | PASS | 0 | 0 |
| PQ-10 | PQ | X | I | PASS | 0 | 0 |
| PQ-11 | PQ | X | B | CANDIDATES | 1 | 0 |
| PQ-12 | PQ | A | B | PASS | 0 | 1 |
| PQ-13 | PQ | A | I | PASS | 0 | 0 |
| PQ-15 | PQ | X | I | PASS | 0 | 0 |
| SR-01 | SR | A | B | PASS | 0 | 0 |
| SR-02 | SR | X | B | PASS | 0 | 0 |
| SR-03 | SR | X | B | PASS | 0 | 0 |
| SR-04 | SR | A | B | PASS | 0 | 0 |
| SR-05 | SR | X | B | CANDIDATES | 11 | 0 |
| SR-06 | SR | X | B | CANDIDATES | 1 | 0 |
| SR-07 | SR | A | B | PASS | 0 | 0 |
| SR-08 | SR | A | B | PASS | 0 | 0 |
| SR-09 | SR | A | B | PASS | 0 | 0 |
| SR-10 | SR | A | B | PASS | 0 | 0 |
| SR-11 | SR | A | B | PASS | 0 | 0 |
| FB-11 | FB | A | B | PASS | 0 | 0 |
| FB-12 | FB | X | I | PASS | 0 | 0 |
| CW-01 | CW | A | I | PASS | 0 | 0 |
| FB-01 | FB | A | B | NOT RUN | 0 | 0 |
| FB-02 | FB | A | B | NOT RUN | 0 | 0 |
| FB-03 | FB | A | B | NOT RUN | 0 | 0 |
| FB-04 | FB | A | B | NOT RUN | 0 | 0 |
| FB-05 | FB | A | I | NOT RUN | 0 | 0 |
| FB-06 | FB | A | I | NOT RUN | 0 | 0 |
| FB-07 | FB | A | I | NOT RUN | 0 | 0 |
| FB-08 | FB | A | B | NOT RUN | 0 | 0 |
| FB-09 | FB | X | I | NOT RUN | 0 | 0 |
| FB-10 | FB | A | I | NOT RUN | 0 | 0 |
| FB-13 | FB | A | B | NOT RUN | 0 | 0 |
| FB-14 | FB | A | I | NOT RUN | 0 | 0 |
| PQ-14 | PQ | A | B | NOT RUN | 0 | 0 |

A-mode FAIL: CA-01. X-mode CANDIDATES: PQ-11, SR-05, SR-06. NOT RUN: FB-01, FB-02, FB-03, FB-04, FB-05, FB-06, FB-07, FB-08, FB-09, FB-10, FB-13, FB-14, PQ-14.

## Rows

### WD-A1 (CA, A, B): PASS


### WD-A3 (CA, A, B): PASS

- captions: Figure 1, Figure A1, Figure B1, Table 1, Table A1, Table B1; call-outs: Figure 1, Figure A1, Figure B1, Table A1, Table B1

### WD-A4 (CA, A, I): PASS

- synonym counts: all zero

### CA-01 (CA, A, B): FAIL

- Step 15 validator coverage functions on the build source: 0 id paragraphs, 0 caption comments, 0 tests covered
- The full validator (validate_outline.py) is not run on a draft: its paragraph text is the line above each id comment, which on a draft is the support sentence, not Quinn's span; its citation and EB-08 checks then misread. Its coverage matrix reads id comments only and is valid on a draft.

| Line | Pattern alternative or check | Match | Sentence |
|---|---|---|---|
| 0 | `orphan test (no paragraph covers it)` | TH-01 |  |
| 0 | `orphan test (no paragraph covers it)` | TH-02 |  |
| 0 | `orphan test (no paragraph covers it)` | TH-04 |  |
| 0 | `orphan test (no paragraph covers it)` | TH-05 |  |
| 0 | `orphan test (no paragraph covers it)` | WD-C2 |  |
| 0 | `orphan test (no paragraph covers it)` | AU-01 |  |
| 0 | `orphan test (no paragraph covers it)` | AU-03 |  |
| 0 | `orphan test (no paragraph covers it)` | WD-A2 |  |
| 0 | `orphan test (no paragraph covers it)` | WD-A3 |  |
| 0 | `orphan test (no paragraph covers it)` | CA-02 |  |
| 0 | `orphan test (no paragraph covers it)` | CS-04 |  |
| 0 | `orphan test (no paragraph covers it)` | CS-05 |  |
| 0 | `orphan test (no paragraph covers it)` | CS-08 |  |
| 0 | `orphan test (no paragraph covers it)` | FB-13 |  |
| 0 | `orphan test (no paragraph covers it)` | FR-01 |  |
| 0 | `orphan test (no paragraph covers it)` | FR-02 |  |
| 0 | `orphan test (no paragraph covers it)` | FR-03 |  |
| 0 | `orphan test (no paragraph covers it)` | LM-01 |  |
| 0 | `orphan test (no paragraph covers it)` | LM-02 |  |
| 0 | `orphan test (no paragraph covers it)` | ST-02 |  |
| 0 | `orphan test (no paragraph covers it)` | ST-03 |  |
| 0 | `orphan test (no paragraph covers it)` | DL-01 |  |
| 0 | `orphan test (no paragraph covers it)` | DL-02 |  |
| 0 | `orphan test (no paragraph covers it)` | DL-03 |  |
| 0 | `orphan test (no paragraph covers it)` | TE-01 |  |
| 0 | `orphan test (no paragraph covers it)` | TE-02 |  |
| 0 | `orphan test (no paragraph covers it)` | TE-03 |  |
| 0 | `orphan test (no paragraph covers it)` | PS-01 |  |
| 0 | `orphan test (no paragraph covers it)` | IR-01 |  |
| 0 | `orphan test (no paragraph covers it)` | DB-01 |  |
| 0 | `orphan test (no paragraph covers it)` | AN-03 |  |
| 0 | `orphan test (no paragraph covers it)` | FAB-01 |  |
| 0 | `orphan test (no paragraph covers it)` | FAB-02 |  |
| 0 | `orphan test (no paragraph covers it)` | FAB-03 |  |
| 0 | `orphan test (no paragraph covers it)` | EA-01 |  |
| 0 | `orphan test (no paragraph covers it)` | EA-02 |  |
| 0 | `orphan test (no paragraph covers it)` | EA-03 |  |
| 0 | `orphan test (no paragraph covers it)` | EA-04 |  |
| 0 | `orphan test (no paragraph covers it)` | EA-05 |  |
| 0 | `orphan test (no paragraph covers it)` | EA-06 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-01 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-02 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-03 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-05 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-06 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-07 |  |
| 0 | `orphan test (no paragraph covers it)` | EB-08 |  |
| 0 | `orphan test (no paragraph covers it)` | F-01 |  |
| 0 | `orphan test (no paragraph covers it)` | F-12 |  |
| 0 | `orphan test (no paragraph covers it)` | F-13 |  |
| 0 | `orphan test (no paragraph covers it)` | F-17 |  |
| 0 | `orphan test (no paragraph covers it)` | F-19 |  |
| 0 | `orphan test (no paragraph covers it)` | F-20 |  |
| 0 | `orphan test (no paragraph covers it)` | F-22 |  |
| 0 | `orphan test (no paragraph covers it)` | F-23 |  |
| 0 | `orphan test (no paragraph covers it)` | F-25 |  |
| 0 | `orphan test (no paragraph covers it)` | F-27 |  |
| 0 | `orphan test (no paragraph covers it)` | F-28 |  |
| 0 | `orphan test (no paragraph covers it)` | F-30 |  |
| 0 | `orphan test (no paragraph covers it)` | F-31 |  |
| 0 | `orphan test (no paragraph covers it)` | F-32 |  |
| 0 | `orphan test (no paragraph covers it)` | F-36 |  |
| 0 | `orphan test (no paragraph covers it)` | F-39 |  |
| 0 | `orphan test (no paragraph covers it)` | F-40 |  |
| 0 | `orphan test (no paragraph covers it)` | F-42 |  |
| 0 | `orphan test (no paragraph covers it)` | F-45 |  |
| 0 | `orphan test (no paragraph covers it)` | F-46 |  |
| 0 | `orphan test (no paragraph covers it)` | F-47 |  |
| 0 | `orphan test (no paragraph covers it)` | F-48 |  |
| 0 | `orphan test (no paragraph covers it)` | F-49 |  |
| 0 | `orphan test (no paragraph covers it)` | F-50 |  |
| 0 | `orphan test (no paragraph covers it)` | F-51 |  |
| 0 | `orphan test (no paragraph covers it)` | F-52 |  |
| 0 | `orphan test (no paragraph covers it)` | F-53 |  |
| 0 | `orphan test (no paragraph covers it)` | F-54 |  |
| 0 | `orphan test (no paragraph covers it)` | F-55 |  |
| 0 | `orphan test (no paragraph covers it)` | F-57 |  |
| 0 | `orphan test (no paragraph covers it)` | F-59 |  |

### CS-01 (CS, X, B): PASS

- locations per value: collet range 2, capture stroke 1, barrel sizes 3, gearbox tooth counts 12, 16 to 1 reduction 1, 50 mm arm 7

| Value | Design | Line | Text | Key | Match | Locked |
|---|---|---|---|---|---|---|
| collet range | 90 to 105 mm | 7 | 90 to 105 mm | 90-105 | yes |  |
| collet range | 90 to 105 mm | 55 | 90 to 105 mm | 90-105 | yes |  |
| capture stroke | 500 mm | 29 | 500 mm capture stroke | 500 | yes |  |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 51 | 6.0” | 6 | yes |  |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 51 | 5.5” | 5.5 | yes |  |
| barrel sizes | outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls | 51 | 1/8” | 1/8 | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 7 | 96-tooth bevel | 96 bevel | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 41 | 96-tooth ring | 96 ring | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 43 | 16-tooth pinion | 16 pinion | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 43 | 16-tooth pinion | 16 pinion | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 43 | 96-tooth ring | 96 ring | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 45 | 96-tooth ring | 96 ring | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 47 | 60-tooth sun | 60 sun | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 47 | 20-tooth planet | 20 planet | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 47 | 100-tooth ring | 100 ring | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 47 | 20-tooth sun | 20 sun | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 47 | 40-tooth planet | 40 planet | yes |  |
| gearbox tooth counts | input 60-tooth sun, 20-tooth planets, 100-tooth ring; output 20-tooth sun, 40-tooth planets, 100-tooth ring; 96-tooth bevel rings; 16-tooth pinions | 47 | 100-tooth ring | 100 ring | yes |  |
| 16 to 1 reduction | 16 (in) to 1 (out) | 47 | gear reduction ratio of 16 | 16 | yes |  |
| 50 mm arm | 50 mm | 180 | 50 mm arm | 50 | yes |  |
| 50 mm arm | 50 mm | 188 | 50 mm arm | 50 | yes |  |
| 50 mm arm | 50 mm | 188 | 0.050 m arm | 50 | yes |  |
| 50 mm arm | 50 mm | 194 | 50 mm arm | 50 | yes |  |
| 50 mm arm | 50 mm | 194 | 50 mm arm | 50 | yes |  |
| 50 mm arm | 50 mm | 210 | 0.050 m arm | 50 | yes |  |
| 50 mm arm | 50 mm | 212 | 50 mm arm | 50 | yes |  |

### CS-02 (CS, X, B): PASS


### CS-05 (CS, A, B): PASS

- 18 counted mentions (NEMA 17, NEMA 23, stepper motors, DM556 drivers)

### CS-08 (CS, A, B): PASS

- extrusion: thesis '30-6060 aluminum extrusion' found in body /30\-6060/
- collet range: thesis 'from 90 to 105 mm' found in body /\b90 to 105 mm/
- lift motors: thesis 'geared NEMA 17' found in body /geared NEMA 17\b/
- leadscrew length: thesis '1-meter-long leadscrews' found in body /\b1 m leadscrew/\b1-meter/\b1000 mm leadscrew/
- drill motors: thesis 'NEMA 23 motors turn the drill' found in body /NEMA 23\b[^.]*\bdrill/
- bevel teeth: thesis '96-tooth bevel ring' found in body /\b96-tooth/
- iris motors: thesis 'smaller NEMA 17 motors close the iris' found in body /NEMA 17\b[^.]*\biris/

### CS-09 (CS, A, B): PASS

- scope: reader text incl. locked spans, headings, captions and comments; DOCX and PDF at Step 19

### CS-10 (CS, A, B): PASS

- scope: reader text incl. locked spans, headings, captions and comments; DOCX and PDF at Step 19

### PQ-01 (PQ, A, B): PASS


### PQ-02 (PQ, X, B): PASS


### PQ-03 (PQ, X, B): PASS


### PQ-05 (PQ, A, B): PASS


### PQ-06 (PQ, A, B): PASS


### PQ-07 (PQ, A, I): PASS


### PQ-08 (PQ, A, B): PASS

- scope: build source; DOCX text at Step 19

### PQ-10 (PQ, X, I): PASS


### PQ-11 (PQ, X, B): CANDIDATES

- check_plain_order.py --controls exit 0
- report research/quinn/cr_scratch/step19/step19_software_engineer_check_plain_order_build_source.md: FLAG 6 outside locked text, 0 locked; disposition of each FLAG row is checked in the writer and editor logs

| Line | Pattern alternative or check | Match | Sentence |
|---|---|---|---|
| 0 | `FLAG rows to disposition` | 6 | step19_software_engineer_check_plain_order_build_source.md |

### PQ-12 (PQ, A, B): PASS

- 51 matched of 51 outline / 51 paragraphs; flags PUNCT 1

Kept (disposition):

| Line | Pattern | Match | Sentence | Reason |
|---|---|---|---|---|
| 123 | `PUNCT` |  | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ | References entry: Quinn's locked entry copied verbatim (standing ruling); PQ-12 amended at Step 16.2 |

### PQ-13 (PQ, A, I): PASS

- no spans

### PQ-15 (PQ, X, I): PASS

- outline copy line 123: PUNCT on a References entry (not a topic sentence)
- one-claim check is a reader mark (X)

### SR-01 (SR, A, B): PASS

- scope: P-HEDGE on reader text plus a heading and bold-block-title check on every heading

### SR-02 (SR, X, B): PASS


### SR-03 (SR, X, B): PASS


### SR-04 (SR, A, B): PASS


### SR-05 (SR, X, B): CANDIDATES


| Line | Pattern alternative or check | Match | Sentence |
|---|---|---|---|
| 7 | `\btorque\b` | torque | The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. |
| 49 | `\btorque\b` | torque | The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| 188 | `\btorque\b` | torque | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| 188 | `\btorque\b` | torque | A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| 188 | `\btorque\b` | torque | The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. |
| 188 | `\btorque\b` | torque | The logger integrates the reaction torque between the two markers. |
| 192 | `\btorque\b` | torque | In an air close the iris closes with no core in the drill, and the core holder torque reads zero. |
| 200 | `\btorque\b` | torque | The logger stops all motors when the core holder torque reaches 9.0 N m. |
| 200 | `N\s?m\b` | N m | The logger stops all motors when the core holder torque reaches 9.0 N m. |
| 206 | `\btorque\b` | torque | Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).* |
| 210 | `\btorque\b` | torque | / Signal / The load-cell force multiplied by the 0.050 m arm gives the reaction torque of the core holder. / The INA228 measures the 36 V trunk power through the shunt. / |

### SR-06 (SR, X, B): CANDIDATES


| Line | Pattern alternative or check | Match | Sentence |
|---|---|---|---|
| 202 | `\bmeasured\b` | measured | The logger calculates the kerf volume of each sample from the measured radius of its core. |

### SR-07 (SR, A, B): PASS

- scope: build source only (every line); DOCX core/app properties, PDF text and metadata at Step 19

### SR-08 (SR, A, B): PASS

- scope: build source only (every line); DOCX and PDF targets at Step 19

### SR-09 (SR, A, B): PASS


### SR-10 (SR, A, B): PASS


### SR-11 (SR, A, B): PASS

- tally_report_tests.py exit 0: Suite checks: PASS (0 problems)

### FB-11 (FB, A, B): PASS

- references 4 (Avia Semiconductor, Leadshine, Prusa Research, Texas Instruments); citations 8

### FB-12 (FB, X, I): PASS

- entries: Avia Semiconductor; Leadshine; Prusa Research; Texas Instruments. APA 7 entry form is a reader check; hanging indent and double spacing are DOCX checks (Step 19)

### CW-01 (CW, A, I): PASS

- citation_watch.py --controls exit 0
- CW-02 record: citations 8; paragraphs with citations 7; flags 0

### FB-01 (FB, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-02 (FB, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-03 (FB, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-04 (FB, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-05 (FB, A, I): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-06 (FB, A, I): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-07 (FB, A, I): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-08 (FB, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-09 (FB, X, I): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-10 (FB, A, I): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-13 (FB, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### FB-14 (FB, A, I): NOT RUN

- needs the DOCX or PDF (Step 19 build)

### PQ-14 (PQ, A, B): NOT RUN

- needs the DOCX or PDF (Step 19 build)

## Controls

| Detector | Control | Case | Result | Observed |
|---|---|---|---|---|
| P-BANNED (PQ-01) | zero | zero.md reads 0 | PASS | 0 hits |
| P-BANNED (PQ-01) | known-bad | bad_tells.md fires every alternative (8) | PASS | 8 of 8 fired |
| P-PUFF (PQ-05) | zero | zero.md reads 0 | PASS | 0 hits |
| P-PUFF (PQ-05) | known-bad | bad_tells.md fires every alternative (17) | PASS | 17 of 17 fired |
| P-ING (PQ-06) | zero | zero.md reads 0 | PASS | 0 hits |
| P-ING (PQ-06) | known-bad | bad_tells.md fires every alternative (9) | PASS | 9 of 9 fired |
| P-COPULA (PQ-07) | zero | zero.md reads 0 | PASS | 0 hits |
| P-COPULA (PQ-07) | known-bad | bad_tells.md fires every alternative (5) | PASS | 5 of 5 fired |
| P-DASH (PQ-08) | zero | zero.md reads 0 | PASS | 0 hits |
| P-DASH (PQ-08) | known-bad | bad_tells.md fires every alternative (4) | PASS | 4 of 4 fired |
| P-DASH (PQ-08) | zero | dash_table_zero.md: three tables, delimiter rows only, read 0 (19.3c) | PASS | 0 hits |
| P-DASH (PQ-08) | known-bad | dash_table_bad.md: em dash in a table cell and prose -- fire, delimiter row reads 0 (19.3c) | PASS | 3 hits: [(7, '—'), (10, '--'), (10, '--')] |
| P-NEGPAR (PQ-02) | zero | zero.md reads 0 | PASS | 0 hits |
| P-NEGPAR (PQ-02) | known-bad | bad_negpar.md: both sentences fire | PASS | 2 hits on 2 lines: rather than, not just |
| P-NEGPAR (PQ-02) | paraphrase | para_negpar.md: live-Y contrast dispositioned KEEP, 0 candidates | PASS | candidates 0, kept 1 |
| P-PROC (PQ-03) | zero | zero.md reads 0 | PASS | 0 hits |
| P-PROC (PQ-03) | known-bad | bad_proc.md: both sentences fire | PASS | ensur, preserv |
| Trick sentences (PQ-04, manual) | zero | trick_zero.md: 8 items for the reader (reader marks: 0) | PASS | 8 items |
| Trick sentences (PQ-04, manual) | known-bad | trick_bad.md: 8 items for the reader (reader marks: 8) | PASS | 8 items |
| Trick sentences (PQ-04, manual) | paraphrase | trick_para.md: 1 items for the reader (reader marks: 0) | PASS | 1 items |
| P-HEDGE, P-SOFT (SR-01, SR-02) | zero | zero.md: SR-01 PASS, P-SOFT 0 | PASS | SR-01 PASS, P-SOFT 0 |
| P-HEDGE, P-SOFT (SR-01, SR-02) | known-bad | bad_hedge.md: Limitations heading, 'Core retention was not tested.', 'may' fire | PASS | SR-01 2 hits (was not, Limitation), P-SOFT may |
| P-HEDGE, P-SOFT (SR-01, SR-02) | paraphrase | para_hedge.md: top triangle sentence passes | PASS | SR-01 PASS, P-SOFT 0 |
| P-CORE (SR-03) | zero | zero.md (holds the seven-collet sentence) reads 0 | PASS | 0 hits |
| P-CORE (SR-03) | known-bad | bad_core.md fires | PASS | Mines, 12 cores, ± |
| P-CORE (SR-03) | paraphrase | para_core.md passes | PASS | 0 hits |
| P-GEARBOX (SR-04) | zero | zero.md reads 0 | PASS | 0 hits |
| P-GEARBOX (SR-04) | known-bad | bad_gearbox.md fires | PASS | planet retention, investigat |
| P-GEARBOX (SR-04) | paraphrase | para_gearbox.md passes | PASS | 0 hits |
| P-TORQUE (SR-05) | zero | zero.md reads 0 | PASS | 0 hits |
| P-TORQUE (SR-05) | known-bad | bad_torque.md fires | PASS | N m |
| P-TORQUE (SR-05) | paraphrase | para_torque.md passes | PASS | 0 hits |
| P-TEST (SR-06) | zero | zero.md reads 0 | PASS | 0 hits |
| P-TEST (SR-06) | known-bad | bad_test.md fires | PASS | passed, hold test, passed |
| P-STALE (CS-02) | zero | zero.md reads 0 | PASS | 0 hits |
| P-STALE (CS-02) | known-bad | bad_stale.md fires | PASS | 108.585 |
| P-EMAIL (SR-07) | zero | zero.md (every line) reads 0 | PASS | 0 hits |
| P-EMAIL (SR-07) | known-bad | bad_email.md fires | PASS | jig.builder@example.com |
| P-PRIVATE (SR-08) | zero | zero.md (every line) reads 0 | PASS | 0 hits |
| P-PRIVATE (SR-08) | known-bad | bad_email.md fires | PASS | C:\Users, OneDrive, 555-555-0100 |
| P-EMAIL, P-PRIVATE (SR-07, SR-08) | DOCX | DOCX built from zero.md / DOCX with an address in core properties | NOT RUN | Step 19 build |
| P-PROCESS (SR-09) | zero | zero.md reads 0 | PASS | 0 hits |
| P-PROCESS (SR-09) | known-bad | bad_process.md fires | PASS | agent, Step 16 |
| P-PROCESS (SR-09) | paraphrase | para_key.md ('The input spider') passes | PASS | 0 hits |
| P-KEY (SR-10) | zero | zero.md reads 0 | PASS | 0 hits |
| P-KEY (SR-10) | known-bad | bad_process.md fires | PASS | te_spider_in, jig2.drive |
| P-KEY (SR-10) | paraphrase | para_key.md ('The input spider') passes | PASS | 0 hits |
| P-OLDNAME (CS-09) | zero | oldname_zero.md reads 0 | PASS | 0 hits |
| P-OLDNAME (CS-09) | known-bad | oldname_bad.md: each of 5 planted lines fires | PASS | 5 lines: PSRU, Christmas, propeller speed, xmas, the stand |
| P-OLDNAME (CS-09) | paraphrase | oldname_para.md (verb 'stand') reads 0 | PASS | 0 hits |
| P-INTCITE (CS-10) | zero | intcite_zero.md reads 0 | PASS | 0 hits |
| P-INTCITE (CS-10) | known-bad | intcite_bad.md: each of 2 planted lines fires | PASS | 2 lines: params.yaml, release/, bom.md |
| P-CITE and external citation check (FB-11) | zero | zero_cite.md: three APA citations (one group author, one n.d.) with entries, each external row cited: 0 problems | PASS | 0 problems |
| External citation check (FB-11) | known-bad | bad_cite_ext.md: F-54 sentence with its citation removed fires | PASS | References entry never cited; external FACT row F-54 without its APA citation (Avia Semiconductor) in paragraph PX.1 |
| P-CITE (FB-11) | known-bad | bad_cite.md: citation with no entry and '(Morley 2026)' both fire | PASS | citation with no References entry: (Smith, 2020); malformed citation (P-CITE no match): (Morley 2026); References entry never cited: Leadshine |
| P-ABBR (WD-A1) | zero | zero_abbr.md: defined ICD, Prusa XL, V-wheel, V-ridge read 0 | PASS | 0 hits |
| P-ABBR (WD-A1) | known-bad | bad_abbr.md: undefined ICD fires | PASS | ICD |
| P-ABBR (WD-A1) | paraphrase | figure and table labels (Figure A1, Table B1) read 0 | PASS | 0 hits |
| P-ABBR (WD-A1) | zero | designation_abbr.md: designations M3, M4, T6, E0, E1, PSU2, HIWIN read 0 (17.4b) | PASS | 0 hits |
| P-ABBR (WD-A1) | known-bad | designation_abbr_bad.md: E0, E1, PSU2 read 0, undefined USB fires (17.4b) | PASS | USB |
| Echo-site audit (CS-01) | zero | zero.md with echo_values.json: 0 mismatches, values located | PASS | 0 mismatches, 2 locations |
| Echo-site audit (CS-01) | known-bad | bad_echo.md: 85 to 105 against 90 to 105 fires | PASS | 85 to 105 mm |
| check_plain_order.py (PQ-11) | zero, known-bad, paraphrase | check_plain_order.py --controls exit 0 | PASS | exit 0 |
| check_outline_openers.py (PQ-12) | zero, known-bad, paraphrase | check_outline_openers.py --controls exit 0 | PASS | exit 0 |
| lockspans.py (PQ-13) | zero, known-bad, paraphrase | lockspans.py --controls exit 0 | PASS | exit 0 |
| citation_watch.py (CW-01) | zero, known-bad | citation_watch.py --controls exit 0 | PASS | exit 0 |
| tally_report_tests.py (SR-11) | zero, known-bad | tally_report_tests.py --controls exit 0 | PASS | exit 0 |
| PQ-12 amendment (check_outline_openers.py) | zero | pq12_ref.md: PUNCT on a References entry only: PASS | PASS | PASS, hits 0, kept 1 |
| PQ-12 amendment (check_outline_openers.py) | known-bad | pq12_body.md: PUNCT on a body paragraph: FAIL | PASS | FAIL, hits 1, kept 0 |
| PQ-13 span identity | zero | lockspans_zero.md against itself: 0 differ | PASS | PASS |
| PQ-13 span identity | known-bad | one word changed inside L1: DIFFERS fires | PASS | FAIL |
| Coverage matrix (CA-01) | zero | report_outline.md: full matrix, no orphans | PASS | orphan tests [], orphan paragraphs [], unknown [] |
| Coverage matrix (CA-01) | known-bad | delete P5.18: F-42 orphaned | PASS | orphans ['DB-01', 'F-42'] |
| Coverage matrix (CA-01) | known-bad | delete the Table 1 caption comment: FAB-01 orphaned | PASS | orphans ['FAB-01'] |
| Coverage matrix (CA-01) | known-bad | planted paragraph with no test: orphaned | PASS | ['PX'] |
| Call-outs (WD-A3) | zero | Figure 1 called, Table 1 not called: PASS | PASS | PASS |
| Call-outs (WD-A3) | known-bad | Figure 2 missing, Figure 1 uncalled, Table 1 called: 3 hits | PASS | call-out to a figure or table that does not exist, Table 1 called out, figure or table never called out in the text |
| Term list (WD-A4) | zero | terms only: 0 | PASS | 0 hits |
| Term list (WD-A4) | known-bad | wingnut, the holder, jackscrews, carriage: 4 hits | PASS | the holder, wingnut, jackscrews, carriage |
| Motor counts (CS-05) | zero | design counts: 0 | PASS | 0 hits |
| Motor counts (CS-05) | known-bad | four NEMA 23, eight stepper motors: 2 hits | PASS | 4 NEMA 23, 8 stepper motors |
| Thesis to body (CS-08) | zero | plan thesis, body with every value: 0 | PASS | 0 hits |
| Thesis to body (CS-08) | known-bad | body with 85 to 105 and 90-tooth: 2 hits | PASS | from 90 to 105 mm, 96-tooth bevel ring |
| Reference order (FB-12) | zero | alphabetical entries: 0 | PASS | 0 hits |
| Reference order (FB-12) | known-bad | swapped entries: 1 hit | PASS | 1 hits |
