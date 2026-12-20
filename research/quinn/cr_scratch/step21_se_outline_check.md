# Step 21.3 Software Engineer outline check

The Software Engineer, 2026-12-19. Outline: `step21_engineer_outline.md` (thesis plus 36 topic sentences). Suite: `step21_software_engineer_test_plan.md`, amended this pass. Inputs: `step21_engineer_integration.md`, `step21_motor_designer_measurement.md` (MD), `step21_space_resources_engineer_method.md` (SRE), `release/electrical.md`, `release/bom.md`.

## Verdict: PASS

30 of 30 IP tests map to at least one topic sentence. Arithmetic recomputed for P2.2, P2.3, P2.4, P2.5, P3.1, P3.3, P3.4, P5.1, P6.2 and P6.3. Five fixes go into the Part B plan text. IP-3 and IP-25 depend on sources and do not count against the outline.

## SC-6 ruling

Amendment accepted with two additions. New SC-6: U1 ULN2803A between the X and Y adapter STEP, DIR, EN lines and the DM556 PUL-, DIR-, ENA- inputs; R1 to R18, 680 ohm, from +12 V to each plus input; no 74HCT244 drawn. Scripted checks on `output/electrical/build_wiring_schematic.py`: "ULN2803A" 5, "680 ohm" 3, "74HCT244" 0. Result PASS. Zero control (unmodified copy) 5, 3, 0. Known-bad control (ULN2803A and "680 ohm" removed, U1 relabelled 74HCT244) 0, 0, 1, which fires. The 74HCT244 grep runs on the build script only, because `release/electrical.md` names the removed part once by design.

Principle 6 audit, carried out in the test plan:
- IP-12, IP-15 and IP-18 assumed two group shunts and are reworded to cover the single trunk shunt.
- Line-number sources in IP-17 and SC-3, 4, 5 and 7 are replaced with section anchors.
- SC-1 "buffer" becomes "signal drive (U1)".

## IP mapping

| IP | Sentences | Result |
|---|---|---|
| 1 | Thesis | maps |
| 2, 4, 5 | document-level | runs on the final text. "source TBD" appears once in the outline (line 101, the test name) and is absent from the plan sentences |
| 3 | P7.1, P7.2 | maps. Waits on the 21.2a summaries (Zhou 2017, Zhang 2022, Antoljak 2023, Liu 2019, Macpherson 2025); `context/literature/` holds none today |
| 6 | P1.1, P9.1, P9.2 | maps. Fix 4 |
| 7 | P2.4, P2.5 | 5 MPa x 0.2 x 29,500 mm^3 = 29.5 J; 40 x 1.0 x 29,500 = 1,180 J; /94 s = 0.31 and 12.6 W; /3.14 rad/s = 0.10 and 4.0 N m. Recomputes |
| 8 | P2.3 | 8.60 + 9 + 4.5 + 3.1 = 25.2 W; 2 K x 0.0039/K x 39.2 W = 0.31 W. Recomputes |
| 9 | P2.1 | maps, source named |
| 10 | P2.2 | 3 x 2.1^2 x 0.65 = 8.6 W; 3 x 2.7^2 x 1.4 = 30.6 W; peak stated. Recomputes |
| 11 | P2.6, P2.7 | maps. Fix 1 |
| 12 | P2.8 | maps (single trunk shunt, unsigned ENERGY valid) |
| 13 | P2.5, P2.9 | maps |
| 14 | P1.2, P3.1 to P3.3 | 2.0 / (0.0003 x 490) = 13.6; 0.349 / 0.306 = 1.14. Recomputes |
| 15 | P1.4, P3.4 | 9.7 A x 10 mOhm = 97 mV, inside 163.84 mV; 9.7^2 x 0.010 = 0.94 W. Recomputes |
| 16 | Thesis, P1.2, P1.3, P3.3, P7.4 | maps. Fix 2 |
| 17 | P1.3, P1.4, P9.2 | maps; `grep -c INA228 release/electrical.md` = 7 |
| 18 | P4.1, P4.2 | maps to amended IP-18 |
| 19 | P4.3 | maps. Fix 3 |
| 20 | P5.1 | 10 % of 29.5 J = 2.9 J. Recomputes |
| 21 | P3.1, P5.2, P5.3 | 4.0 N m / 0.05 m = 80 N against 490 N. Recomputes |
| 22 | P5.3, P6.1, P6.2 | maps |
| 23 | P6.2, P6.3, P6.5 | spherical shell inside r 50 between R 67.5785 and 70.7535: numerical integral 29,500 mm^3; cap area at R 67.5785 = 9,391 mm^2; 1 J/mm^3 = 1,000 MPa. Recomputes. Fix 4 |
| 24 | P6.3 to P6.5 | maps |
| 25 | P7.1 | maps. Red until the Teale (1965) primary text is read: SRE correction 1 (ScienceDirect HTTP 403). P7.1 tags Teale SECONDARY, which is correct |
| 26 | P7.2 to P7.4 | maps |
| 27 | P2.4, P7.5 | maps. Fix 4 |
| 28 | P8.1 | maps |
| 29 | P8.2 | maps |
| 30 | P9.1 | maps; the six parts are rows in `release/bom.md` (lines 69 to 74) |

## Fixes for the Part B plan text

1. **P2.7 net closing work (IP-11).** The 0.48 W comes from the MD 45 s close: 20.1 N m x (62 deg / 45 s) = 0.48 W. The outline runs a 94 s close, so 20.1 x (62 deg / 94 s) = 0.23 W (DERIVED). The roughly 10 W of circulation is set by drill speed and stays.
2. **P1.2 or P1.3, holder-missed closing work (IP-16).** At 94 s the closing-work bound is 0.23 W x 94 s = 21.7 J, against the 29.5 J smallest cut energy. That is up to 74 % at 5 MPa, k 0.2 (DERIVED; A = 20.1 N m is the 12.1b running bound). The SRE estimate is under 1 % (SRE section 1). The plan states both figures and names the electrical cross-check as the route that carries this term.
3. **P4.3 residual marker error (IP-19).** The criterion asks for the error in ms. Give host serial latency as a number in ms with its tag (ASSUMED if not measured), added to the 17.3 ms INA228 result.
4. **P7.5 core count (IP-23, IP-27).** 4 levels x 3 + 1 wear + 3 regime = 16. SRE section 5 gives 13 as the minimum for 3 levels. The plan states 13 for 3 levels and 16 for the four placeholder levels.
5. **P2.2, P2.3, P3.3, P5.1, drill current (IP-6).** `release/electrical.md` carries the drill DIP setting as OPEN. The plan tags 2.1 A as the step used for sizing and does not present it as the set value.

Signed: The Software Engineer, 2026-12-19. PASS.
