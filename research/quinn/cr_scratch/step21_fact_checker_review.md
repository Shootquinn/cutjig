# Step 21.4 Fact-Checker review: instrumentation_plan.md and electrical.md

The Fact-Checker, 2026-12-19. Under review: `release/instrumentation_plan.md` (eecbe42) and the Power, Drill and iris groups, Instrumentation and Wire gauge sections of `release/electrical.md`.

Primary documents read this step (copies in the session scratchpad, not committed):
- TI INA228 data sheet SLYS021A, January 2021, revised May 2022, 48 pp. (ti.com).
- Leadshine *User's Manual for DM556 Fully Digital Stepping Driver*, Version 1.0, 2009, 17 pp. (cdn.shopify.com mirror).
- Avia HX711 data sheet (sparkfun mirror).
- marlinfw.org M400 and M118 pages.

Jig facts were checked against `release/bom.md`, `params.yaml`, `report_outline.md`, `research/quinn/gameplan.md`, `step12.1a_motor_designer_recheck_r6.md`, `step12.1b_motor_designer_kinematics.md` and `step21_motor/signal.json`. The arithmetic was recomputed in Python.

## Claims

| Claim | Plan location | Source cited | Verdict | Note |
|---|---|---|---|---|
| NEMA 23 2.4 N m, 4.0 A, 0.65 ohm | s1 | bom.md | VERIFIED | bom line 64 |
| 17HS19-2004S1 1.4 ohm | s1 | electrical.md | WRONG, fixed | electrical.md has no resistance. The source is MD section 1 (ASSUMED). Retagged |
| LRS-350-36, 36 V 9.7 A | s1 | electrical.md | VERIFIED | electrical.md Power |
| Iris 2.7 A pk / 1.9 RMS, OFF ON OFF | s1; electrical | DM556 manual | VERIFIED | manual p.10 table |
| Drill 2.1 A pk / 1.5 RMS, ON OFF OFF; lowest step | s1; electrical | DM556 manual | VERIFIED | manual p.10. Below 2.1 A only the all-OFF software mode, 0.5 to 5.6 A |
| "No DIP step meets the hold" | s1 | signal.json; manual | VERIFIED | Lowest step 2.1 A x 4.811 = 10.10 N m > 10 N m (manual p.10, params line 48) |
| 4.81 N m per A peak | s1; electrical | signal.json | VERIFIED | 3 x 0.7 x 0.4243 x 6 x 0.9 = 4.811 |
| 10 N m collet hold | s1 | params loads.torque_design | VERIFIED | params line 48, DECLARED |
| Closing bound A = 20.1 N m | s1 | 12.1b | VERIFIED, tag fixed | 12.1b kinematics line 8 gives it as DERIVED, not DECLARED |
| 21.7 J per 62 deg; 0.23 W at 94 s | s1, s2 | DERIVED | VERIFIED | 20.1 x 1.0821 = 21.75 J; /94 = 0.231 W |
| Each DM556 on its own pair, no daisy chain | s1; electrical | manual p.8 | VERIFIED | p.8 "DO NOT daisy-chain", repeated p.11 |
| SW4 ON: standstill = dynamic | s1; electrical | manual p.11 | VERIFIED, page fixed | The SW4 ON/OFF definition is on p.10 and the 60 % auto-reduction on p.11. Cited pp.10-11 |
| Copper 8.60 W, 30.6 W | s2 | DERIVED | VERIFIED | 3 x 2.1² x 0.65; 3 x 2.7² x 1.4 |
| DIP sets peak current | s2 | manual s7 p.10 | VERIFIED | Table columns Peak/RMS; output 0.5 to 5.6 (4.0 RMS) A, p.2 |
| Baselines 25.2, 39.1, 64.3 W, 1.79 A | s2 | INT, MD | VERIFIED | Sums recomputed; INT correction 10 |
| Variation 0.31 W; 0.72 W at 5.6 A | s2 | DERIVED | VERIFIED | 2 x 0.0039 x 39.2 = 0.306; x 91.8 = 0.716 |
| Trunk baseline 117.3 W at 5.6 A | s2 | MD s1, s4 | WRONG, fixed | 117.3 uses MD's iris 39.5 W, which INT correction 10 corrected to 39.1. 61.2 + 9 + 4.5 + 3.1 + 39.1 = 116.9 W |
| 30 rpm drill | s2 | gameplan line 257 | WRONG line, fixed | "30 drill rpm" is gameplan line 258 |
| 4.05 N m, 12.7 W, 1,196 J, 295 rad | s2 | INT item 2 | VERIFIED | 5.05 − 1.0; x 3.1416; x 94 s |
| 94 s close | s2, s8 | SRE s5 | VERIFIED as setting | Matches SRE s5 and INT correction 13. The plan carries no rock basis for it |
| 16:96 bevels; PSRU 6; 2.667 stage free | s2 | params z_pinion; MD | VERIFIED | params te_bevel z_pinion 16, z_gear 96; report_outline line 199 (2.667, 6); 12.1b manager_open D2 "input carrier runs free" |
| Drill +10.5 W | s2 | MD s3 | VERIFIED | 20.1 x 3.1416 / 6 |
| Iris −10.0 W; "returns 10.0 W" | s2 | MD s3 | WRONG, fixed | MD's −10.0 W is at its 45 s close. At 94 s, ω_sun = 3.1416 − 6 x 0.01151 = 3.073 rad/s, giving −10.3 W. 10.52 − 10.29 = 0.23 W matches the plan's own net. Three locations corrected |
| DM556 has no brake resistor (manual p.13) | s2 | manual p.13 via MD | WRONG attribution, fixed | p.13 says only "no protection against power leads reversal". Section 11 (pp.12-13) lists over-current, over-voltage (52 VDC) and phase error, and no brake resistor. Sentence restated to what the manual says |
| POWER, ENERGY unsigned; Tables 7-12 to 7-14 pp.25-26 | s2 | SLYS021A | VERIFIED | Table 7-12 CURRENT p.25; Tables 7-13 POWER and 7-14 ENERGY p.26, "Unsigned representation. Positive value." |
| Trunk floor 0.28 W at drill; 0.9 efficiency | s2 | 12.1a | VERIFIED | recheck_r6 line 3 "eta 0.90 bevel (DECLARED)" |
| Load cell 490 N, 0.03 % FS | s3 | MD s5 | UNVERIFIED | ASSUMED in the plan; label not read |
| 0.147 N, 0.0074 N m, 2.2 J, 81 N, 17 %, 550, 200 N, 41 % | s3 | DERIVED | VERIFIED | Recomputed |
| 540 µs x AVG 16, ENOB 16.3, Table 8-2 p.33 | s3 | SLYS021A | VERIFIED | p.33 row 540/16: 8.64 ms per channel, ENOB 16.3 (ADCRANGE 0). Shunt plus bus gives 17.3 ms |
| 540 µs is a valid VSHCT/VBUSCT step | s3 | SLYS021A | VERIFIED | p.23 field 4h = 540 µs |
| LSBs 19.1 µA, 61 µW, 0.98 mJ | s3 | DERIVED | VERIFIED | Eq. 5 and Eq. 6, p.31 (3.2 x and 16 x 3.2 x CURRENT_LSB) |
| Continuous mode accumulates ENERGY, p.13 | s3 | SLYS021A | VERIFIED | p.13 "energy and charge values are accumulated for each conversion cycle" |
| Noise 1.4 J; floor 29 J; 14.1 W; 45; 68 J | s3 | DERIVED | VERIFIED | Recomputed |
| ±163.84 mV; common mode −0.3 to 85 V | s3 | SLYS021A p.1 | VERIFIED | p.1 features; p.5 electrical characteristics |
| S1 97 mV, 0.94 W, 17.9 mV, 0.032 W | s3; electrical | DERIVED | VERIFIED | Recomputed |
| Breakout shunt ≤ 16.4 mΩ and ≥ 1 W | s3; electrical | DERIVED | WRONG, fixed | 16.4 mΩ = 163.84 mV / 10 A. At 9.7 A it dissipates 9.7² x 0.0164 = 1.54 W, so a 1 W rating fails at the supply limit. Changed to ≥ 1.6 W in plan, electrical.md, bom.md and gen_release.py |
| 0x40 with A0 = A1 = GND (p.1, p.3) | s4; electrical | SLYS021A | VERIFIED, page fixed | Mapping is Table 7-2 p.19 (GND GND = 1000000). p.1 gives 16 addresses; p.3 Table 5-1 gives pin functions |
| Pi pins 3, 5; GPIO5 pin 29, GPIO6 pin 31 | s4; electrical | electrical.md | VERIFIED | Raspberry Pi 40-pin header |
| HX711 RATE high 80 samples/s | s4; electrical | Avia, UNVERIFIED | VERIFIED, tag fixed | Data sheet pin 15 p.2 "0: 10Hz; 1: 80Hz"; supply 2.6 to 5.5 V covers 3.3 V |
| θ_d 0.0375 deg per 1/8 step | s4 | 12.1b | VERIFIED | 360 / 1600 / 6; 12.1b kinematics line 32 |
| M400 waits for planner moves | s4 | marlinfw.org | VERIFIED | "pause and wait in a loop until all moves in the planner are completed" |
| M118 ordering | s4 | marlinfw.org | VERIFIED | Page has no timing statement, consistent with MD |
| Host latency 10 ms; 27 ms; 1.7 J | s4 | ASSUMED / DERIVED | VERIFIED | Arithmetic |
| Calibration 2.0 to 78.5 N "spans 0 to 81 N" | s5 | this plan | WRONG, fixed | 8 x 9.81 = 78.5 N < 81 N. Restated as 97 % of the top of range |
| Iris motors 176.0 rpm at 94 s | s8 | INT corr. 6 | VERIFIED | 6 x 6 x 62 / 94 = 23.74 deg/s = 3.96 rpm |
| R1, R2, 3.175 mm | s6 | BCTJ2 STEP via SRE | VERIFIED (trace) | Difference 3.175 = params iris.leaf_thickness (line 14) |
| 7 in face radii 71.4375, 74.6125 | s6 | SRE corr. 3 | VERIFIED | params lines 15-16 source text "7 in model" |
| 100 mm bore tagged MEASURED | s6 | BCTJ2 STEP | WRONG tag, fixed | SRE s2: a = 50 mm DECLARED; only the radii are MEASURED |
| V_k(50) 29,500; A_s(50) 9,391; 1.196; 0.966/0.862/0.680 | s6 | DERIVED | VERIFIED | 29,499.7; 9,390.6; 1.1956; 0.966, 0.862, 0.680 |
| 1 J/mm³ = 1,000 MPa | s6 | DERIVED | VERIFIED | |
| Parts list status and rows | s9 | bom.md | VERIFIED | Eight rows present in bom.md Bought, statuses match |
| DM556 input 7/10/16 mA, p.2 | electrical | manual | VERIFIED | p.2 Electrical Specifications |
| Series resistor for 12 V signals, p.4 | electrical | manual | VERIFIED | p.4 P1 table |
| Pulse ≥ 2.5 µs, DIR ≥ 5 µs, s10 p.12 | electrical | manual | VERIFIED | p.12 t2, t3 |
| Microstep 1600: OFF OFF ON ON | electrical | Spec sheet p.2 | VERIFIED | Also manual p.9 |
| DM556 ≥ 20 V | electrical | manual | VERIFIED | p.2: +20 min, +36 typ, +45 max VDC |
| INA228 filter 10 ohm, 1 µF, s8.1.4 p.34 | electrical | SLYS021A | VERIFIED, page fixed | 10 ohm on p.34; 0.1 to 1 µF and the under-100 ohm limit in Figure 8-1 p.35 |
| ULN2803A pinout, 500 mA/channel | electrical | TI, UNVERIFIED | UNVERIFIED | Flagged in the file; not read |
| 9.0 mA, 55 mW | electrical | DERIVED | VERIFIED | (12 − 0.9 − 5)/680; inputs ASSUMED |
| 4800 Hz, 208 µs | electrical | MD | VERIFIED | 180 rpm x 1600 / 60 |
| Wire gauges | electrical | ASSUMED | UNVERIFIED | Tagged ASSUMED in the file |
| Reference titles and years | Refs | | VERIFIED, fixed | DM556 title corrected to the cover text. SLYS021A revision dates added. HX711 entry added |

## IP tests naming a source

IP-14 (SLYS021A), IP-15 (SLYS021A; electrical.md 9.7 A) and IP-19 (marlinfw M118, M400) name the same sources the plan cites. IP-8, IP-9, IP-10 and IP-12 name "DM556 datasheet"; the plan cites the DM556 manual V1.0. Same document family; checked against it above. IP-3, 7, 25, 26, 27 are retired.

## Quinn ruling: cores

Grep of the plan for core, rock, UCS, Teale, Zhang, Zhou, literature, simulant and concrete returns only "core loss" (motor iron loss) and "Lab UCS (supplied)", the result-table column the ruling keeps. No core property, rock data or literature UCS claim remains. Nothing deleted. `release/electrical.md` line 52 "10 N m core hold" is the jig collet design value, `params.yaml` loads.torque_design.

## Out of the reviewed files

`release/bom.md` line 65 lists the clone DM556 as "20 to 50 VDC, 1.0 to 5.6 A peak". The Leadshine manual gives +20 to +45 VDC and 0.5 to 5.6 A. The row describes the ACEIRMC clone listing. It is not edited here.

## Verdict

SIGNED. Nine corrections applied: 116.9 W, −10.3 W (three places), brake-resistor attribution, shunt rating 1.6 W, calibration span, gameplan line, iris resistance source, 100 mm tag, A tag. Five citations repaired (SW4 pages, INA228 address table, INA228 filter pages, HX711 rate, reference titles). Open UNVERIFIED items are already tagged as such in the files: load-cell rating and repeatability, ULN2803A data, DM556 internal circuit, wire gauges, host latency.
