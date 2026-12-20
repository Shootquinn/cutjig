# Step 21.3 Engineer integration report, Part A

The Engineer, 2026-12-19. Part A: electrical, schematic, BOM, seed, outline. Part B (plan, IP-25 search, plain-order check) follows the Software Engineer's outline pass.

## Corrections to the brief

| # | Brief item | Correction | Source |
|---|---|---|---|
| 1 | "margin 227 on the smallest signal" (load cell) | 227 is at the MD's 33 N signal (10 MPa, planar disc, 45 s close). At the SRE smallest signal, 0.31 W at 5 MPa, k 0.2, 94 s close, the holder torque is 0.100 N m, the arm force 2.0 N, and the margin 2.0 / (0.0003 x 490) = 13.6 (DERIVED; 0.03 % FS and 490 N ASSUMED). | MD section 5; SRE range table |
| 2 | Electrical cross-check "margin 8.1" | 8.1 is at 5.8 W signal and the 5.6 A drill current. At the SRE smallest signal (0.349 W at the motor shafts, 0.9 train efficiency DECLARED) the margin is 0.49 at 5.6 A (0.72 W variation) and 1.14 at 2.1 A (0.306 W variation: 2 K x 0.0039 /K x (8.60 + 30.62) W) (DERIVED). The cross-check resolves cuts from about 10 MPa at k 0.2 upward. | MD section 4; signal.json |
| 3 | Baseline 117 W | 117.3 W holds at the 5.6 A drill step only. At 2.1 A peak, drill copper is 3 x 2.1^2 x 0.65 = 8.60 W and the drill group 25.2 W; total 64.8 W, 1.80 A (DERIVED; driver, core and friction losses ASSUMED as MD section 1). | MD section 1 |
| 4 | A3 list has no logger | IP-18 and IP-30 need one logger in the plan and in `release/bom.md`. Added: Raspberry Pi 4 Model B (LOG1), buy. It is the G-code host over USB, so the M118 lines and the INA228 and HX711 reads share one clock. | test plan IP-18, IP-30 |
| 5 | "SW1 to SW3 states" from the DM556 manual | DIP table taken from the DM556 Specification sheet p.3 (2.1 A ON OFF OFF ... 5.6 A ON ON ON), consistent with the MD's "5.6 A, SW1 to SW3 ON". All OFF is "Default/Software configured (0.5 to 5.6 A)" on that sheet. Clone table UNVERIFIED. | DM556 Specification sheet pp.2, 3 (READ) |
| 6 | Close time | MD sized a 45 s close at 60 MPa; the SRE depth limit (0.3 mm per pass) sets 94 s. The outline uses 94 s and the SRE 5 to 40 MPa placeholder range. 94 s is longer than 45 s, so the MD power cap holds. Iris motor at 94 s: relative speed 6 (bevel) x 6 (PSRU) x 62 deg / 94 s = 23.7 deg/s = 3.96 rpm, so 180 - 3.96 = 176.0 rpm against the drill motors at 180 rpm (DERIVED, same chain as the MD 171.7 rpm at 45 s). | SRE section 5; MD section 2 |
| 7 | MD kerf (planar 7854 mm^2, 3 mm) | Superseded by the SRE spherical shell: 9,391 mm^2, 29,500 mm^3 (DERIVED from MEASURED radii). | SRE correction 2 |

## 1. A1 `release/electrical.md`

- 74HCT244 text (old lines 31 to 33, 53) replaced by the ULN2803A common-anode wiring: pin table (X STEP 1B pin 1 to 1C pin 18 ... Y EN 6B pin 6 to 6C pin 13), pin 9 GND, pin 10 COM to +12 V, spares 7B, 8B to GND, R1 to R18 680 ohm 1/4 W, 9.0 mA per input (DERIVED), Marlin `MINIMUM_STEPPER_PULSE 3`, `MINIMUM_STEPPER_PRE_DIR_DELAY` / `POST_DIR_DELAY 5000`. Sources: DM556 manual section 2 p.2, p.4, section 10 p.12 (via MD). ULN2803A pinout and channel rating UNVERIFIED: ti.com returned HTTP 404 on two data-sheet URLs.
- Adapter landing line (old line 30) changed: STEP, DIR, EN to the ULN2803A inputs, X adapter GND to pin 9.
- Line 35 replaced: drill current OPEN (item 2 below); iris 2.7 A peak, SW1 OFF, SW2 ON, SW3 OFF; microstep 1/8, SW5 OFF, SW6 OFF, SW7 ON, SW8 ON (Specification sheet p.2).
- Added: 36 V feed (S1, DB1, F1 to F6, own pair per driver, star point PSU1 -V), SW4 ON on all six, S1 sizing and the breakout-shunt condition, INA228 wiring (Kelvin to S1, VBUS load side, 10 ohm + 1 uF filter, ADCRANGE 0, 0x40 with A0 = A1 = GND, I2C to Pi pins 3, 5), HX711 and load-cell wiring (GPIO5, GPIO6, RATE high), logger.
- Designer F1: endstop headers Z- (D18), X+ (D2), Y+ (D15) with `Z2_STOP_PIN X_MAX_PIN`, `Z3_STOP_PIN Y_MAX_PIN`. Designer F4: wire-gauge table (gauges ASSUMED, chassis practice; currents DERIVED from fuse and supply limits).

## 2. Drill current: no DIP step meets both conditions

| Quantity | Value | Tag, source |
|---|---|---|
| Core hold | 10 N m | DECLARED, `params.yaml` loads.torque_design |
| Pull-out at the drill per A peak | 3 x 0.7 x 0.4243 x 6 x 0.9 = 4.811 N m/A | DERIVED, signal.json; 0.7 derate ASSUMED |
| Current for 10.0 N m | 2.079 A peak | DERIVED, signal.json `I_pk_for_10Nm` |
| Lowest DIP step | 2.1 A peak, SW1 ON, SW2 OFF, SW3 OFF | DM556 Specification sheet p.3 |
| Pull-out at 2.1 A | 10.10 N m, 1.0 % over the hold | DERIVED |
| Usable at the MD 0.5 margin, 2.1 A | 5.05 N m | DERIVED |
| Cut demand, SRE range, k 1.0, 40 MPa, 94 s | 4.00 N m holder + 1.0 N m train friction (ASSUMED, MD) = 5.00 N m | DERIVED |
| Cut demand, SRE k 3.0 rows, 40 MPa | 12.0 N m holder | DERIVED; above pull-out and hold |
| Cut demand, MD 60 MPa case | 10 N m holder + 1.0 = 11 N m | DERIVED; above 10.10 N m pull-out |

Result: 2.1 A meets the cut-torque condition for the SRE range at k up to 1.0 (5.00 against 5.05 N m usable) and misses the hold condition by 0.10 N m. Every higher step misses the hold by more (2.7 A: 13.0 N m). No value is set; `release/electrical.md` carries the setting as OPEN with these numbers.

Candidates for the orchestrator, none chosen: (a) the all-OFF "software configured" mode sets 0.5 to 5.6 A through the tuning port; 2.0 A gives 9.62 N m. Clone support for it is UNVERIFIED. (b) Accept 2.1 A with the 1 % excess stated, given the 0.7 derate and the 10 N m hold are both ASSUMED or design values with no measured basis. (c) Measure the collet hold torque on the jig and set the step from the measurement.

## 3. A2 schematic

`output/electrical/build_wiring_schematic.py` edited; FreeCAD 1.1.4 `freecad.exe` run, `build_log.txt` ends SCHEMATIC_OK; PNG, PDF, FCStd, SVG regenerated 2026-12-19 22:03.

- Drawn: U1 as the ULN2803A (pins 1B to 6B, 1C to 6C, 9 GND, 10 COM to the +12 V anode rail), buses now sinking PUL-, DIR-, ENA-; R1 to R18 between the +12 V rail and each PUL+, DIR+, ENA+; S1 on the trunk with U2 INA228 Kelvin leads; DB1 boxed on the x 400 rail; LOG1 Raspberry Pi, U3 HX711, LC1 load cell; USB to the Mega.
- Designer fixes: F1 header names; F2 1A, 1B, 2A, 2B on every lift lead; F3 "12 V in, 5 A pair (11 A pair unused)"; F4 gauge labels on every 36 V feed (18 AWG), drill phases (18 AWG), iris phases (22 AWG), trunk (14 AWG); F5 star point at PSU1 -V; F6 U1 redrawn.
- Runs (background launches): PID 206569 and PID 206602 produced a blank 44 kB PNG. A control run of the unedited script in the scratchpad rendered (123 kB); halves of the new section each rendered alone. Cause: the 3D view grabbed before first paint at 532 objects. Fix in the script: 20 x (updateGui, redraw, 0.1 s) before `saveImage`. Final run foreground, PNG 143 kB, read in full.

| SC | Result | Evidence |
|---|---|---|
| SC-1 | PASS | every `release/electrical.md` connection drawn, including S1, DB1, U2, U3, LC1, LOG1, R1 to R18 (PNG read) |
| SC-2 | PASS | every drawn connection is in `release/electrical.md` (Power, Drill and iris groups, Lift group, Instrumentation, Wire gauge) |
| SC-3 | PASS | grep: "36 V 9.7 A" 1, "12 V 30 A" 2, "Input switch: 115 V" 1 |
| SC-4 | PASS | fuse labels F1 to F6: 6 |
| SC-5 | PASS | PSU1 -V, PSU2 -V, RAMPS GND on the x 89 bus; star point named |
| SC-6 | FAIL (test conflict) | grep "74HCT244" = 0. The part is removed by the MD ruling and Designer D-1. Proposed amendment for The Software Engineer: "ULN2803A between the X and Y adapters and the DM556 minus inputs; 680 ohm resistor on each plus input" (grep "ULN2803A" = 5). Test plan not edited. |
| SC-7 | PASS | X socket, Y socket, Z/E0/E1 lift labels present |
| SC-8 | PASS | "Source: release/electrical.md" 1 |
| SC-9 | PASS | grep: 0 `text()` calls below 1.8 mm; PNG labels legible at full read |
| SC-10 | PASS (provisional) | feed change stated in `release/electrical.md`; S1 and U2 drawn high side ahead of DB1 and the fuses. Re-run when the plan exists (Part B). |
| SC-11 | PASS | PDF and PNG 2026-12-19, title block 2026-12-19 |

## 4. A3 BOM

`release/gen_release.py` Bought table: eight rows added after the supply rows (ULN2803A, buy; 680 ohm 1/4 W x 18, Quinn's stock, small hardware, Buy 0; INA228 breakout, buy; 10 mOhm 2 W four-terminal shunt, buy, skip if the breakout shunt is at most 16.4 mOhm and at least 1 W; HX711, buy; beam load cell, on hand (3), rating 50 kg ASSUMED; distribution block, buy; Raspberry Pi logger, buy). Stepstick-adapter note changed to the ULN2803A landing. `GEN_RELEASE_OK parts 29 printed 14 tnuts M6 192 M4 69 fasteners 763 build print h 261.3`; `python release/release_check.py` exit 0.

- `release_check.py` RETIRED list carried "load cell" and "loadcell" from the jig-column load cells removed 2026-12-13; the new row tripped it. Narrowed to "loadcell", "load cell seat", "load cell group" with a comment that the Step 21 holder beam load cell is live.
- The regeneration also rewrote two lines from upstream source changes already on disk: `release/drilling_templates.md` stabilizer ring stock now "marine-grade plywood 20" (matching the BOM), and `report_assumptions.md` drops "confirm on arrival" from `guide.block_length_listing`. No hand edits.

## 5. A4 seed

`research/quinn/daq_specific_energy.md`: two-line header (superseded by `release/instrumentation_plan.md` on 2026-12-19; kept as the red baseline for the Step 21 test plan), then "## Red baseline (superseded)" over the old body, unedited (diff: 5 lines added, 0 changed).

## 6. A5 outline

`research/quinn/cr_scratch/step21_engineer_outline.md`: thesis plus 36 topic sentences in 9 sections; 30 of 30 IP tests mapped (coverage table at the end).

## 7. Open items for Part B and the orchestrator

1. Drill current OPEN (section 2). The outline uses the 2.1 A step for baseline and variation figures; a different setting changes P2.2, P2.3, P3.3 and P5.1.
2. IP-3 will fail as things stand: `context/literature/` holds no summary for Zhou 2017, Zhang 2022, Antoljak 2023, Liu 2019 or Macpherson 2025 (21.2a not run). The plan cites them as primary sources.
3. SC-6 amendment (section 3) for The Software Engineer.
4. Params, for the orchestrator: SRE correction 3, `iris.face_radius_core` 71.4375 and `face_radius_rock` 74.6125 are the 7 in model; BCTJ2 values 67.5785 and 70.7535 mm (MEASURED).
5. The holder rotary mount under the core holder lives in Quinn's Fusion model (MD section 5); the plan points to it and adds no geometry.

# Part B (2026-12-19)

## Corrections to the brief, Part B

| # | Brief item | Correction | Source |
|---|---|---|---|
| 8 | B1 contents "specific energy against UCS with sources and transfer limits" | Retired. Quinn ruling 2026-12-19 (via coordinator): each sample arrives with a lab-tested UCS; the plan carries no core content, no literature, no expected-energy bands, no test matrix or core counts. UCS appears once, as a supplied column of the result table (sample ID, lab UCS, cut energy, kerf volume, specific energy). Signal and resolution sized from the jig: motor, load cell, INA228, air-close baseline. | coordinator messages, 2026-12-19 |
| 9 | B2 "plan states the relation as SECONDARY via Zhou [1]" | Superseded twice: coordinator barred citing Teale, then the Quinn ruling cut the relation and all rock-mechanics sources. The plan cites no literature. | coordinator messages |
| 10 | Outline P2.3 iris baseline 39.5 W | MD section 1 table sums 30.6 + 6.0 + 2.1 + 0.4 = 39.1 W, not 39.5 W. Trunk baseline at 2.1 A is 25.2 + 39.1 = 64.3 W, 1.79 A (INT correction 3 said 64.8 W). Plan uses 39.1 and 64.3. | MD section 1 (DERIVED) |
| 11 | SE fix 2 (closing work 74 % of 29.5 J) | 29.5 J came from the UCS placeholder range, now retired. Plan states the closing-work bound 21.7 J per close (A·1.082 rad, independent of close time) and names the electrical cross-check as its carrier. SRE under-1 % estimate dropped with the literature. | SE check fix 2; Quinn ruling |
| 12 | Air-close limit 2.9 J (10 % of 29.5 J) | Replaced by the load-cell energy floor, 0.147 N x 0.05 m x 295 rad = 2.2 J per close (DERIVED), and 0.31 W trunk. | section 3, 5 of the plan |
| 13 | Close time 94 s | Kept as the test setting, source SRE section 5 (0.3 mm per leaf pass, 4 passes/rev). The regime block (56 s, 28 s) is cut with the test matrix. | SRE section 5 |

## B1 `release/instrumentation_plan.md`

Nine sections plus references. Jig-sized figures (all DERIVED):

| Quantity | Holder route | Trunk route |
|---|---|---|
| Floor | 0.0074 N m, 0.023 W, 2.2 J per 94 s close | 0.31 W variation, 29 J per close (0.28 W at the drill) |
| Full scale at 2.1 A | 4.05 N m (5.05 usable − 1.0 friction), 81 N on the arm, 12.7 W, 1,196 J | 14.1 W at the shafts |
| Full-scale / floor | 550 | 45 |
| INA228 noise floor | | 14.6 mW, 1.4 J per close |
| At 5.6 A drill step | | 0.72 W, 68 J per close |

Drill current stays OPEN: 2.1 A peak gives 10.1 N m pull-out against the 10 N m hold, 0.1 N m (1 %) over; no DIP step meets the hold. The plan sizes at 2.1 A and states it is not the set value.

SE fixes: 1 applied (0.23 W at 94 s). 2 applied as correction 11. 3 applied: host serial latency 10 ms ASSUMED, residual 27 ms, inside the 1 s padding. 4 retired (core counts cut by the Quinn ruling). 5 applied (2.1 A tagged sizing value, OPEN).

## B2 IP-25, Teale (1965)

No readable copy found.

| Source tried | Result |
|---|---|
| ScienceDirect DOI 10.1016/0148-9062(65)90022-7 | HTTP 403 (SRE correction 1) |
| Scribd upload 504960348 | one-page stub (SRE correction 1) |
| Semantic Scholar API | isOpenAccess false, openAccessPdf CLOSED |
| OSTI search | no Teale record; biblio 6731625 is Rabia 1982, no full text |
| archive.org advanced search | numFound 0 |
| SciSpace (typeset.io) paper page | empty page |
| Google Scholar all versions | bot verification page, no results |
| Web search for author-posted or institutional PDFs | none found |

Not cited in the plan (coordinator instruction, then Quinn ruling).

## B3 plain order

`research/quinn/cr_scratch/step21_engineer_check_plain_order_instrumentation_plan.md`: first run 13 FLAG, final run 3 FLAG kept with reasons (CHAIN line 9, PASSIVE lines 61, 94). COLON, SEMI, PUNCT, PERSON rows: 0.

## IP results

| IP | Result | Evidence |
|---|---|---|
| 1 | PASS | `test -f release/instrumentation_plan.md` 0 |
| 2 | PASS | tag grep 41 lines; reader pass: every calculation input tagged or sourced to MD, SRE, INT or `params.yaml` |
| 3 | RETIRED by Quinn ruling 2026-12-19 | plan cites no literature; component documentation only |
| 4 | PASS | report exists; 3 FLAG kept with reasons |
| 5 | PASS | `grep -ci "source TBD"` 0 |
| 6 | PASS | motors, drivers, supply, DIP steps, shunt, logger match `release/electrical.md`, `release/bom.md`, `params.yaml` (plan section 1, 9); drill current OPEN in both |
| 7 | RETIRED by Quinn ruling 2026-12-19 | expected cut energy from a UCS range cut; plan section 2 gives the jig's measurable range 0.023 to 12.7 W, up to 1,196 J |
| 8 | PASS | section 2 table: drill 25.2 W, iris 39.1 W, variation 0.31 W with basis |
| 9 | PASS | section 2 P_in equation, MD section 1, DM556 manual section 7 |
| 10 | PASS | 3 x 2.1² x 0.65 = 8.60 W; 3 x 2.7² x 1.4 = 30.6 W; peak stated |
| 11 | PASS | section 2 equations and sign table; iris back-driven, absorbing −10.0 W; net 0.23 W |
| 12 | PASS | section 2: returns to bulk capacitor, single trunk shunt, unsigned ENERGY valid |
| 13 | PASS, reworded basis | smallest resolvable signal 0.023 W (holder) and 0.28 W (trunk), iris delta circulation; "lowest UCS" basis retired by Quinn ruling |
| 14 | PASS | INA228 14.6 mW, 17.3 ms (SLYS021A Table 8-2 p.33); full-scale/floor 550 holder, 45 trunk; floors 2.2 J and 29 J |
| 15 | PASS | 9.7 A, 10 mΩ, 97 mV inside ±163.84 mV, 0.94 W |
| 16 | PASS | section 1: holder primary, floor 2.2 J against 29 J; trunk cross-check for closing work |
| 17 | PASS | section 1 feed paragraph; `grep -c INA228 release/electrical.md` 7 |
| 18 | PASS with note | Pi, 0x40, 58 Hz and 80 samples/s, column table, one file per sample by sample ID; UCS sits in the result table (section 7), not the file name, per the Quinn ruling |
| 19 | PASS | M400/M118 sequence, residual 27 ms (10 ms ASSUMED + 17.3 ms) |
| 20 | PASS | 2.2 J holder, 0.31 W trunk |
| 21 | PASS | 50 mm arm, 490 N against 81 N, HX711 80 samples/s, 30 rpm, k_e and T_el equations |
| 22 | PASS | section 6 equations, symbols with units, limits at the markers ± 1 s, calibration equation section 5 |
| 23 | PASS | V_k(50) 29,500 mm³, A_s(50) 9,391 mm², 1 J/mm³ = 1,000 MPa, r_f ratios 0.966, 0.862, 0.680 recomputed (python) |
| 24 | PASS | volume primary; kerf 3.175 mm MEASURED = `iris.leaf_thickness`; fracture case section 6 |
| 25 | RETIRED by Quinn ruling 2026-12-19 | Teale relation cut; search record in B2 (no readable copy) |
| 26 | RETIRED by Quinn ruling 2026-12-19 | transfer limits cut with the literature |
| 27 | RETIRED by Quinn ruling 2026-12-19 | UCS range and test matrix cut; UCS is a supplied per-sample value |
| 28 | PASS | section 8 steps 1 to 7, 30 rpm, 94 s, markers on each close |
| 29 | PASS | section 8 rejection list |
| 30 | PASS | section 9 table, eight parts with qty and status, all rows in `release/bom.md` |

IP: 25 PASS, 5 RETIRED (IP-3, 7, 25, 26, 27), 0 FAIL.

## SC results (rerun on the 22:03 build)

SC-1 to SC-5, SC-7, SC-8, SC-9, SC-11 PASS (Part A evidence, files unchanged since). SC-6 PASS under the amended criterion: ULN2803A 5, "680 ohm" 3, 74HCT244 0. SC-10 PASS: the plan states the feed change; S1 and U2 INA228 drawn high side ahead of DB1 (`grep -c INA228` on the build script 2). SC: 11 of 11 PASS.

## For the Software Engineer and the orchestrator

1. Test-plan amendments at close: IP-3, IP-7, IP-25, IP-26, IP-27 retired by Quinn ruling 2026-12-19; IP-13 basis "lowest UCS" to "smallest resolvable signal"; IP-18 "file per core with core ID and UCS" to "file per sample by sample ID, UCS in the result table".
2. Params: SRE correction 3 (`iris.face_radius_core` 71.4375 and `face_radius_rock` 74.6125 are the 7 in model; BCTJ2 67.5785 and 70.7535 mm MEASURED).
3. MD section 1 iris baseline arithmetic, 39.1 W (correction 10).
4. Drill current OPEN for Wave 2: 2.1 A gives 10.1 N m against the 10 N m hold; candidates in Part A item 2.
