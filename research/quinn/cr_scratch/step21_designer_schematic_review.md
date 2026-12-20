# Step 21.4 Designer review: wiring schematic

Sheet as rebuilt 2026-12-19 21:5x (build log SCHEMATIC_OK). Image gate RUN: PNG read in full, PDF rasterised at 200 dpi (drill driver region) and read.

## Changes made at this review (SC-2, SC-9)

- `release/electrical.md`: mains L, N, PE to both supplies (line 17); fuse ratings F1 to F3 5 A, F4 to F6 3 A (line 18); PUL-, DIR-, ENA- to adapter GND (line 31); 74HCT244 DIP-20 pinout, VCC and GND source, 1OE/2OE and unused 1A4/2A4 to GND (line 33).
- `build_wiring_schematic.py`: every `text()` call at 1.8 mm or above; DM556 minus inputs drawn in terminal order (PUL+, PUL-, DIR+, DIR-, ENA+, ENA-) with stubs to X GND / Y GND net labels; Y adapter 5 V (n/c) and GND pins drawn; buffer pin numbers on all used pins; buffer and adapter rows moved into the gap between drivers so no feed shares a row with a driver tap (the 2Y3 feed ran 1 mm from the I2 PUL+ tap); endstop, common-ground and lift-lead labels moved off wires.

## SC checks

| ID | Result | Seen |
|---|---|---|
| SC-1 | PASS | All source connections drawn |
| SC-2 | PASS | The four drawn classes now in electrical.md lines 17, 18, 31, 33 |
| SC-3 | PASS | 36 V 9.7 A, 12 V 30 A, Input switch: 115 V |
| SC-4 | PASS | F1 to F6, one per DM556 +V |
| SC-5 | PASS | PSU1 -V, PSU2 -V, RAMPS GND on the x 89 bus |
| SC-6 | PASS | U1 74HCT244 between both adapters and the PUL/DIR/ENA buses |
| SC-7 | PASS | X drill, Y iris, Z/E0/E1 lift |
| SC-8 | PASS | Title block: Source: release/electrical.md |
| SC-9 | PASS | grep: 0 calls below 1.8 mm; PDF pin names sharp at 200 dpi; PNG "M1" reads M1 |
| SC-10 | NOT RUN | release/instrumentation_plan.md absent |
| SC-11 | PASS | PDF and PNG 2026-12-19, title block 2026-12-19 |

## Wire-from-the-sheet test

Landable without electrical.md: DM556 PUL+/PUL-, DIR+/DIR-, ENA+/ENA-, A+/A-/B+/B-, +V/GND on all six; fuse per +V lead with rating; supply terminals L, N, PE, +V, -V; buffer pins by number; adapter pins; motor phase pairs on the DM556 side.

Not landable:
1. Endstops Z2 and Z3 land on "Z2" and "Z3", which are not RAMPS header names.
2. Lift motor leads: four green lines per stepstick, no 1A/1B/2A/2B labels (the builder computes the labels in the loop and never draws them).
3. RAMPS power input: one "12 V in" pair drawn; RAMPS 1.4 has a 5 A pair and an 11 A pair.
4. Wire gauge: no run carries a gauge; the source gives none.

## Signifiers and mapping

Drill and iris groups read as two stacks of three with a gap between them; colour coding holds (red 36 V, orange 12 V/5 V, black ground, blue signal, green phase, brown mains). Junction dots at every tap; crossings without dots are plain crossings. The 36 V GND rail and the 12 V GND both meet the x 89 bus; the physical star point (PSU1 -V terminal) is not named.

## Source defect drawn faithfully

D-1 (blocks wiring the buffer as drawn). Each 74HCT244 output drives three DM556 opto inputs at 10 to 15 mA each: 30 to 45 mA per output, above the 74HCT244 absolute maximum of 35 mA per output (NXP 74HCT244 datasheet, from memory, page not read; output-high is specified at 6 mA). The 18 inputs total 180 to 270 mA from the Mega 5 V rail through the adapter, which the Mega's linear regulator drops from 12 V at about 1.3 to 1.9 W. Owner: The Motor Designer, electrical.md line 32. Remedy options: one buffer output per driver input (18 lines, three 74HCT244), or common-anode wiring (PUL+, DIR+, ENA+ to a separate 5 V supply) with one NPN or logic MOSFET per line sinking the three minus inputs.

## Fixes

| # | What | Where on the sheet |
|---|---|---|
| F1 | Name the endstop headers: Zmin to Z- (D18); Z2 and Z3 to the headers set by Z2_STOP_PIN / Z3_STOP_PIN (Marlin Configuration_adv.h defaults X_MAX_PIN, D2, and Y_MAX_PIN, D15, from memory); add the same to electrical.md | RAMPS top edge, labels "Z2", "Z3" |
| F2 | Draw 1A, 1B, 2A, 2B on each lift lead | Below the three lift stepsticks |
| F3 | Label "12 V in (5 A pair)"; 11 A pair unused | RAMPS left edge, y 150 |
| F4 | Add wire gauge per run to electrical.md, then label the 36 V feeds and NEMA 23 phases | 36 V taps, M1 to M3 leads |
| F5 | Name the star point at PSU1 -V | Common-ground note |
| F6 | Redraw U1 when D-1 is resolved | U1 block and buses |

## Verdict

PASS WITH FIXES. SC-2 and SC-9 closed. D-1 is a source fault that must be resolved in electrical.md before the buffer is wired; F1 to F5 are sheet and source text.
