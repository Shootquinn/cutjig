# Step 21 test plan: instrumentation plan (IP) and wiring schematic (SC)

The Software Engineer, sub-step 21.1, 2026-12-19. Authority: gameplan Detail 21; `step21_manager_open.md`.

## Thesis

The 36 V supply power of the drill and iris DM556 groups, logged against an air-close baseline run before and after each core and bracketed by Marlin event markers, measures the energy the iris spends severing a 100 mm precast core, provided the cut signal clears the group baseline variation by a stated margin (to be sized at 21.2, owner: The Motor Designer). The cut torque reaches both groups through the 16:96 bevels (`params.yaml` line 655, z_pinion 16) and the PSRU stages of 2.667 and 6 (`report_outline.md` line 199). Cut energy divided by severed area or kerf volume gives a specific energy to plot against core UCS; Teale (1965) found minimum specific energy in drilling close to compressive strength (source TBD at 21.2, owner: The Space Resources Engineer). Hardware is DECLARED in `release/electrical.md` lines 7 to 22 and `release/bom.md` lines 65 to 68.

## Conventions

- Scope W = whole document; section scopes as the group headings. A = automated (grep or `test`), M = manual.
- Source status: DECLARED (repo file), TBD (written "source TBD at 21.2, owner: [persona]"; the test stays red until filled).
- Seed = result on `research/quinn/daq_specific_energy.md` (red baseline, run 2026-12-19). INV = passes on the seed (invariant).
- Controls (Principle 9) on scripted checks only, recorded in the Controls table. Manual checks carry none.
- Size: 30 IP + 11 SC = 41 tests.

## IP group W: whole document

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-1 | Plan file exists | `test -f release/instrumentation_plan.md` returns 0 | command output | A | Detail 21 Deliverables 1 (DECLARED) | FAIL (absent) |
| IP-2 | Every numeric input tagged | Tag count (MEASURED, DERIVED, DECLARED, ASSUMED) > 0 by grep, and every number used in a calculation carries one tag (reader pass) | grep count; reader list of untagged numbers = empty | A+M | Detail 21 (DECLARED) | FAIL (0 tags) |
| IP-3 (RETIRED 2026-12-19) | Literature summaries | Every primary source the plan cites has a file in `context/literature/` | `ls context/literature` against the plan reference list | A | Detail 21 Done when (DECLARED) | FAIL (Teale cited, no summary) |
| IP-4 | Plain-order report disposed | `check_plain_order.py` report for the final plan text exists in cr_scratch; every FLAG row is fixed or kept with a one-line reason. A FLAG count above zero passes | report file; disposition list | A+M | tdd_method.md Prompt 1 REQUIRED (DECLARED) | FAIL (no report) |
| IP-5 | No open sources | `grep -ci "source TBD"` on the plan = 0 | grep count | A | gameplan line 20 lit_review: yes (DECLARED) | PASS, INV (seed never used the convention; live from 21.2) |
| IP-6 | Agrees with release files | No motor, driver, supply, socket or ratio in the plan contradicts `release/electrical.md`, `release/bom.md` or `params.yaml` | reader list of mismatches = empty | M | files named (DECLARED) | FAIL ("Pi or ESP32" and LabJack open; INA228 absent from bom and electrical) |

## IP group A: measurement physics and signal size

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-7 (RETIRED 2026-12-19) | Cut power and energy | Expected cut mechanical power (W) and energy (J) for the 100 mm core at the low and high end of the UCS range in scope, each input tagged; UCS values tagged ASSUMED | table in plan | M | cutting-force basis: source TBD at 21.2, owner: The Motor Designer | FAIL (no numbers) |
| IP-8 | Group baseline and variation | Baseline supply power per group (drill, iris) in W at test speed, and expected run-to-run variation in W with its basis | numbers in plan | M | DM556 datasheet: source TBD at 21.2, owner: The Motor Designer | FAIL (21 W per motor copper loss only; no group figure, no variation) |
| IP-9 | Load response of DM556 supply power | States whether supply power rises with shaft load under constant-current chopping, the mechanism (back-EMF power drawn through the bridge at fixed phase current), and the source | sentence + citation | M | source TBD at 21.2, owner: The Motor Designer | FAIL (mechanism asserted, no source) |
| IP-10 | Copper-loss arithmetic | Every copper-loss figure equals phases x I_rms^2 x R, with the DM556 DIP setting stated as peak or RMS | recomputation | M | DM556 current table: source TBD at 21.2, owner: The Motor Designer; 0.65 ohm `release/bom.md` (DECLARED) | FAIL (21 W = 2 x 4.0^2 x 0.65 treats 4.0 A as RMS; the DM556 DIP table sets peak) |
| IP-11 | Torque split and signs | Cut torque split between drill and iris groups through 16:96 and PSRU 2.667 and 6, with the sign of each group's power during closing; a back-driven group named as absorbing | equation + sign table | M | `params.yaml` 655, `report_outline.md` 199 (DECLARED); PSRU kinematics `report_outline.md` sections 7, 8 (DECLARED) | FAIL (both groups "loaded"; no split, no sign) |
| IP-12 | Summing a back-driven group | States what a DM556 does with absorbed power (returns to bus or dissipates) and how the shunt configuration (one trunk shunt or group shunts) treats it | sentence + source | M | source TBD at 21.2, owner: The Motor Designer | FAIL (straight sum, no sign handling) |
| IP-13 | Smallest cut signal | Smallest cut-power delta (W) per group at the lowest UCS, stated as a number | number in plan | M | derived from IP-7 and IP-11 (DERIVED) | FAIL |

## IP group B: sensing hardware and feed wiring

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-14 | Resolution and sample rate margin | Power LSB and the effective rate at the chosen conversion time and averaging, against IP-13; margin stated as a number (signal / (LSB or noise)) | number + datasheet page | M | TI INA228 datasheet: source TBD at 21.2, owner: The Motor Designer | FAIL (20-bit, 1 kHz stated; no margin, no source) |
| IP-15 | Shunt sizing | Peak feed current through each shunt (trunk or group), shunt value, shunt voltage inside the INA228 input range, shunt dissipation | numbers in plan | M | INA228 datasheet (TBD as IP-14); LRS-350-36 9.7 A `release/electrical.md` line 10 (DECLARED) | FAIL ("2 to 5 milliohm, 10 A", unchecked) |
| IP-16 | Reaction-torque alternative | Direct reaction-torque measurement at the core holder with an on-hand beam load cell compared with the electrical route; ruled electrical, reaction torque or both, with the reason | ruling sentence | M | Detail 21 21.2 (DECLARED); load cells on hand (DECLARED, spawn prompt) | FAIL (load cell used only as a calibration arm) |
| IP-17 | 36 V feed topology | Feed change stated, or "none": terminal assignment, shunt side (high or low), fuse position relative to shunt; and `release/electrical.md` carries it (grep INA228 > 0 when a change is stated) | plan text; grep count | A+M | `release/electrical.md` Power section (DECLARED) | FAIL (separate feeds named, positions absent; electrical.md INA228 count 0) |

## IP group C: logging and event marking

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-18 | Logger | One logger named; an I2C address stated for each power monitor, distinct when more than one; achievable read rate for each channel; record columns (time, V, I, P and energy for each monitored feed, load-cell force when the holder route is kept, marker) and one file per core with core ID and UCS | plan text | M | INA228 address table (TBD as IP-14) | FAIL ("Pi or ESP32"; no addresses, no record format) |
| IP-19 | Marker timing | States how an M118 line aligns to the start and end of motion (Marlin queues motion in the planner; M400 waits for moves to finish) and the residual timing error in ms | sentence + source | M | Marlin G-code docs M118, M400: source TBD at 21.2, owner: The Motor Designer | FAIL (M118 only; no alignment) |

## IP group D: baseline and calibration

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-20 | Air-close bracket | Air close before and after each core at the same drill speed and iris rate; acceptance limit on the difference between the two air runs, as a number | plan text | M | IP-8 variation (DERIVED) | FAIL (bracket present, no limit) |
| IP-21 | Calibration | If the electrical route is kept: arm length, load-cell capacity against expected force, readout part, speeds, and the equation from electrical delta to shaft torque. If ruled out by IP-16: stated so | plan text | M | load cells on hand (DECLARED); capacity TBD at 21.2, owner: The Motor Designer | FAIL (no arm, capacity, readout or equation) |

## IP group E: reduction and units

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-22 | Reduction equations | E_cut, specific energy per area and per volume written as equations; every symbol defined with unit; integration limits tied to the IP-19 markers; calibration step written as an equation | equations | M | method (author's territory) | FAIL (calibration in words; limits "closing stroke") |
| IP-23 | Unit and area arithmetic | Every area, volume and unit conversion recomputes (e.g. pi x 100^2 / 4 = 7854 mm^2; 1 J/mm^3 = 1000 MPa) | recomputation | M | arithmetic (DERIVED) | PASS, INV |
| IP-24 | Cut area and kerf | Primary metric named (area or volume); kerf width from a params key or measurement; cut area method when the core fractures before the blades meet (fracture-face measurement stated) | plan text | M | source TBD at 21.2, owner: The Space Resources Engineer | FAIL (full disc area assumed; no fracture case) |

## IP group F: specific energy against UCS

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-25 (RETIRED 2026-12-19) | Teale relation | Relation stated as found, with full citation and page from the primary text, and the test conditions (drilling methods, rocks) | citation + summary file | M | Teale 1965: source TBD at 21.2, owner: The Space Resources Engineer | FAIL (name and year only) |
| IP-26 (RETIRED 2026-12-19) | Transfer to iris severing | States which parts of the drilling relation transfer to iris severing and which do not (failure mode, confinement, fracture before blade closure), each with a primary source | plan text + citations | M | source TBD at 21.2, owner: The Space Resources Engineer | FAIL (transfer assumed) |
| IP-27 (RETIRED 2026-12-19) | UCS range and matrix | UCS placeholder range tagged ASSUMED with its basis; cores per UCS level; cores defined by the other team | table | M | source TBD at 21.2, owner: The Space Resources Engineer | FAIL |

## IP group G: per-core run procedure

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-28 | Run sequence | Numbered steps: warm-up, air close, core close, air close, with a start and end marker on each close; drill speed and iris rate as numbers or params keys | numbered list | M | Detail 21 (DECLARED) | FAIL (sequence in prose; no speeds, no warm-up) |
| IP-29 | Run rejection | Rejection rules: missed steps or stall, air-run difference over the IP-20 limit, missing marker | list | M | IP-20 (DERIVED) | FAIL |

## IP group H: parts list

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Seed |
|---|---|---|---|---|---|---|
| IP-30 | Parts list | Every sensing or logging part named in the plan appears with qty and status (on hand, buy); no fasteners; buy items added to `release/bom.md` | table vs text | M | `release/bom.md` (DECLARED) | FAIL (no status; load-cell readout absent; logger undecided) |

IP count: 30 rows (IP-1 to IP-30). Seed: 28 FAIL, 2 PASS (IP-5, IP-23, both INV).

## SC group: wiring schematic

Run on `output/electrical/wiring_schematic.{pdf,png}` and `build_wiring_schematic.py` as present 2026-12-19 21:34 (build log SCHEMATIC_OK). The PDF holds text as vector outlines, so scripted SC checks grep the build script. Visual checks need an image-capable reviewer (The Designer, 21.4).

| ID | Tested | Pass criterion | Evidence | A/M | Source (status) | Run |
|---|---|---|---|---|---|---|
| SC-1 | Source to drawing | Every connection in `release/electrical.md` is drawn: 12 V to RAMPS; 36 V to six DM556; common ground; X and Y adapters through the signal drive (U1) to three DM556 each; Z, E0, E1 stepsticks to lift motors; three endstops; motor phases | checklist vs PNG | M | `release/electrical.md` (DECLARED) | PASS |
| SC-2 | Drawing to source | Every drawn connection is in `release/electrical.md` | checklist vs PNG | M | `release/electrical.md` (DECLARED) | FAIL: fuse ratings 5 A drill and 3 A iris; PUL-, DIR-, ENA- to adapter GND (note 5); buffer VCC from adapter 5 V and 1OE, 2OE to GND; mains L, N, PE to both supplies. None in electrical.md. Fix: add the lines to electrical.md or remove them from the drawing |
| SC-3 | Supply ratings and input switch | "36 V 9.7 A", "12 V 30 A" and "Input switch: 115 V" present | grep of build script; PNG | A | `release/electrical.md` Power table (DECLARED) | PASS |
| SC-4 | Fuse per DM556 pair | Six fuse labels, one on each DM556 +V feed | grep count = 6; PNG | A | `release/electrical.md` Power section, fuse line (DECLARED) | PASS (F1 to F6) |
| SC-5 | Common ground | 36 V -V, 12 V -V and RAMPS GND on one node | PNG | M | `release/electrical.md` Power section, common-ground line (DECLARED) | PASS |
| SC-6 | Signal drive (amended 2026-12-19) | U1 ULN2803A between the X and Y adapter STEP, DIR, EN lines and the DM556 PUL-, DIR-, ENA- inputs; R1 to R18, 680 ohm, from +12 V to each PUL+, DIR+, ENA+; no 74HCT244 drawn | build script: grep "ULN2803A" > 0, "680 ohm" > 0, "74HCT244" = 0; PNG trace | A+M | `release/electrical.md` Drill and iris groups section, ULN2803A table (DECLARED); `step21_motor_designer_measurement.md` Signal drive fix | PASS (2026-12-19 22:03 build: ULN2803A 5, 680 ohm 3, 74HCT244 0; PNG trace by the Designer at 21.4). Original 74HCT244 run PASS, superseded |
| SC-7 | Socket map | X drill, Y iris, Z/E0/E1 lift | grep socket labels; PNG | A+M | `release/electrical.md` Socket map table (DECLARED) | PASS |
| SC-8 | Title block source | Title block names `release/electrical.md` | grep "Source: release/electrical.md" | A | Detail 21 (a) (DECLARED) | PASS |
| SC-9 | Legible when printed | Printed at A3: every label readable; scripted: no `text()` call below 1.8 mm font height | A3 print or 100 % PDF view; grep count = 0 | A+M | ISO 3098-0 minimum character height: source TBD at 21.2, owner: The Designer | FAIL: 24 labels at 1.3 to 1.7 mm (pin names, socket boxes, notes); PNG glyphs smear at 4200 px ("M1" reads "M'") |
| SC-10 | Feed change drawn | If IP-17 states a change, INA228 shunts appear on the drawing in the stated positions; if "none", SC-10 passes | PNG; grep INA228 | A+M | IP-17 | NOT RUN (plan absent) |
| SC-11 | Both files current | PDF and PNG exist and carry the same date as the title block | `test -f` x2; PNG | A+M | Detail 21 (a) (DECLARED) | PASS |

SC count: 11. Run: 8 PASS, 2 FAIL (SC-2, SC-9), 1 NOT RUN (SC-10).

## Controls (scripted checks)

Fixtures in the session scratchpad; commands are one-line greps.

| Check | Command | Zero control (clean fixture) | Known-bad control (planted defect) |
|---|---|---|---|
| IP-1, SC-11 | `test -f FILE` | existing file: 0 | absent path: 1 |
| IP-2 | `grep -cE '\b(MEASURED\|DERIVED\|DECLARED\|ASSUMED)\b'` | tagged line: 1 (pass) | untagged line: 0 (fires) |
| IP-3 | `ls context/literature \| grep -ci SOURCE` | to run at 21.2a on the first summary | `teale` today: 0 (fires) |
| IP-4 | `test -f cr_scratch/step21_engineer_check_plain_order_instrumentation_plan.md` | to run at 21.3 | absent today: fires |
| IP-5 | `grep -ci 'source TBD'` | cited line: 0 | "Source TBD at 21.2" line: 1 (fires) |
| IP-17, SC-10 | `grep -c INA228 release/electrical.md` | to run when the change lands | today 0 (fires when a change is stated) |
| SC-3, 4, 7, 8 | grep of six strings + fuse count = 6 in the build script | unmodified copy: 0 missing | copy with 115 V note, 9.7 A, source line, Y socket and F6 removed: 5 missing (fires) |
| SC-6 (amended) | `grep -c` ULN2803A, "680 ohm", 74HCT244 in the build script | unmodified copy 2026-12-19 22:03: 5, 3, 0 (pass) | copy with ULN2803A and "680 ohm" removed and U1 relabelled 74HCT244: 0, 0, 1 (fires) |
| SC-9 | grep `text()` font sizes < 1.8 | `text("a", 0, 0, 2.0)`: 0 | `text("a", 0, 0, 1.4)`: 1 (fires) |

## Notes for Wave 1 and the schematic agent

- IP-10: the seed's 21 W per NEMA 23 uses 4.0 A as RMS. If the DM556 is set to 4.0 A peak, RMS is about 2.83 A and copper loss about 10.4 W per motor. The Motor Designer resolves it from the DM556 current table.
- IP-19: M118 runs from the command queue ahead of buffered moves; without M400 the marker leads the motion. Timing error goes in the plan.
- SC-2 and SC-9 are the schematic's open items: four connection classes drawn but absent from `release/electrical.md`, and 24 labels under 1.8 mm.

## Amendments, 2026-12-19 (outline pass, 21.3)

- SC-6 rewritten for the ULN2803A common-anode signal drive (Motor Designer ruling, Signal drive fix; `release/electrical.md` Drill and iris groups). The Engineer's proposed wording is accepted with two additions: the 74HCT244 = 0 check on the build script, and the 680 ohm resistor grep. The 74HCT244 grep runs on the build script only; `release/electrical.md` names the removed part once by design.
- Principle 6 audit for the move from two group shunts to one trunk shunt: IP-12, IP-15 and IP-18 reworded to cover either configuration. Criteria are otherwise unchanged.
- Principle 6 audit for the electrical.md rewrite: line-number sources in IP-17, SC-3, SC-4, SC-5 and SC-7 replaced with section anchors. SC-1 "buffer" changed to "signal drive (U1)".
- IP-10 note: the 10.4 W figure assumed a 4.0 A peak step. The DM556 table has none (Motor Designer correction 1); the test criterion stands.
- IP-3 and IP-25: unchanged. IP-3 runs when the 21.2a summaries land. IP-25 stays red until the Teale (1965) primary text is read (SRE correction 1, HTTP 403).

Signed: The Software Engineer, 2026-12-19; amendments signed 2026-12-19.

## Amendment, 2026-12-19 (Quinn ruling, recorded at Manager close)

- IP-3, IP-7, IP-25, IP-26 and IP-27 retired. Quinn: cores are not our business; each sample arrives with a lab-tested UCS. The plan carries no core content, no literature and no expected-energy band; UCS is a supplied column of the result table. IP-3 has no cited literature to summarise.
- Final run at revision commit 2689993: IP 25 PASS, 5 RETIRED; SC 11 of 11 PASS (SC-6 as amended).
