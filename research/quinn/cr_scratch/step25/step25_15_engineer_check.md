# Step 25.15 Engineer check: sun socket and cage output plate seat
Logs: M1 `step25_15_measure.log`, M2 `step25_15_measure2.log`, P `step25_15_step_place.log`, C `check_wolfrom_16.log` (run of 2026-12-31 23:38, complete, SUMMARY C1 PASS, C2 PASS, C3 PASS, C4 PASS, C5 PASS, C6 PASS, C7 PASS, line 157). Build log sentinel OK, 22 bodies. `export_individual.log` ALL PASS.

| T | Pass value | Measured | Result | Source |
|---|---|---|---|---|
| T1 | `wg_sun` socket 16.20 +/- 0.01 A/F | 16.2000 at z 1735.00 and z 1786.00, six apothems 8.1000 | PASS | M1 2, 3 |
| T1 | plate 1 STL, same value | 16.2000 at z 16.00, hex centre (180.000, 180.000), corners r 9.3531 | PASS | M1 12 |
| T2 | plate z 1730.39 to 1736.89, 6.50 thick | z 1730.390 to 1736.890, 6.500 | PASS | M1 4, 5 |
| T3 | counterbore D34.30, 6.00 deep | D34.3000, z 1730.890 to 1736.890, 6.000 deep | PASS | M1 7, 8 |
| T3 | floor 0.50, solid at r 0 | axis line inside the plate z 1730.390 to 1730.890, 0.5000 long | PASS | M1 9, 10 |
| T4 | post tops z 1804.99, 68.10 above the plate top | 1804.990, 68.100, all three posts | PASS | M1 14 to 16 |
| T4 | post ends in the recesses as before | recess floor z 1804.99, D18.0; common 0.0000 (line to line); gap 0.0000 | PASS | C 49; M1 14 to 17 |
| T5 | hub end to floor 0.20 | 0.2000 (z 1731.090 to 1730.890) | PASS | M1 21, 22 |
| T5 | hub OD to counterbore 0.15 radial | 0.1500 (r 17.0000 in r 17.1500) | PASS | M1 25, 27 |
| T5 | plate underside to flange plate top 0.30 | 0.3000 | PASS | M1 23, 26 |
| T5 | plate top to rim B undersides 0.30 | 0.3000 | PASS | M1 24 |
| T5 | hub engagement; sun tilt | 5.800 (z 1731.090 to 1736.890); 3.65 deg at two-point contact (5.80 sin t + 34.0 cos t = 34.3); 2.96 deg from 0.30 / 5.80 | data | M1 28 |
| T6 | neighbours: common 0, gaps as declared | 0 fail; table below | PASS | M1, M2, C |
| T7 | root STEP: 22 solids; T1 to T3 on read-back | 22 solids; sun and plate volumes equal to the FCStd; 16.2000 A/F; plate z 1730.390 to 1736.890; D34.3000 x 6.000; axis floor 0.5000 | PASS | M2 19 to 29 |
| T8 | STL: 1 shell, height 74.60, floor face on z 0 | 1 shell, z 0.0000 to 74.6000, section z 0.25 one loop r 76.000 (no hole) | PASS | M2 30 |
| T8 | STEP: 1 solid, height 74.60 | 1 solid, 1 shell, valid, 74.6000; lowest face one D152 disk, 18145.8 mm2, no hole | PASS | M2 31 |
| T8 | STEP: lowest face on z 0 | lowest face at z 1730.390, x -76.0 to 76.0 (model position) | FAIL | M2 31; P 1 |
| T9 | Quinn's words against the part | 1 difference | data | below |

T8 STEP fail: `export_individual.FCMacro` moves the shape to the bed, but the three STEP files read back at model position. The output flange and cage top plate STEP files are also not turned over (P 2, 3). The file at commit bb3ab53 has the same fault (P 4). The STL files are on the bed. No print file is changed.
- Fix 1 (follow-up): `export_individual.FCMacro` writes each STEP from the placed shape. Rerun: each STEP reads back 1 solid, z min 0.000, box within 0.005 of its STL box; STL shells 1 and volume -0.0042 / -0.0144 / -0.0072 % as before; ALL PASS (`export_individual.log`).
- Fix 2 (follow-up): `check_wolfrom_16.py` line 170 reads the hub gap from the shapes (counterbore r 17.1500 minus hub r 17.0000): 0.150 (`step25_15_gap_line.log`). The full check was not rerun.
- Fix 3 (Designer gate D1 to D3): `sun_counterbore_section.png` rewritten by `step25_15_section.FCMacro`: the 0 deg post labelled "post (cage output plate)", "rim B" on both rim B halves, dash-dot centreline "axis" at r 0, view from r -20 (floor and far hub shown across r 0), each leader starts after its text or under its baseline. Root section image unchanged (Orchestrator, D4).

T6 neighbour pairs (common mm3 / smallest gap):
- Cage output plate: sun 0 / 0.150 (C 46, M1 29); flange 0 / 0.300 (C 51, M1 30); output ring 0 / 2.068 radial at the tooth tips (C 50, 93); rim A 000, 120, 240: 0 / 0.150 each, post in the prong bore (C 18, 27, 36; M2 3 to 5); rim B 000, 120, 240: 0 / 0.150 each (C 19, 28, 37; M2 6 to 8); housing 0 / 27.000 (M2 2); cage top plate 0 / 0.000, line to line (C 49, M1 14); cage screws a, b, c: 119.7449 each, M6 thread fit (C 59, 61, 63).
- Sun: flange 0 / 39.013 (C 48, M2 18); rim A 000, 120, 240: 0 / 0.136 flank (C 6, 9, 12; M2 9 to 11); rim B 000, 120, 240: 0 / 21.068, 21.068, 21.103 (C 24, 33, 42; M2 12 to 14); housing 0 / 86.000 (M2 15); cage top plate 0 / 0.300 (C 47, M2 17); output ring 0 / 61.068 (M2 16).
- The plate to output ring gap on the body surfaces stopped at over 5 min (M1 31). C 93 gives the value from the bounding box.
- C 95 gives 1.000 for the sun hub gap in the plate. `check_wolfrom_16.py` line 163 holds it as the constant 18.0 - 17.0. The built gap is 0.150 (M1 25).

## T9: Quinn's words against the built part
- "only change this carrier with the posts": build log PART lines against commit bb3ab53 differ only at `wg_cage_output_plate` (vol 152176.1 to 161812.2, z min 1730.890 to 1730.390). None.
- "posts 0.5 mm longer, then move the whole thing down, then thicken up the base plate ... by 0.5 mm": plate underside z 1730.89 to 1730.39, plate top z 1736.89 and post tops z 1804.99 at the same position, post length above the plate 68.10 as before. Print height 74.1 to 74.6. None.
- "a 0.5 mm surface to hold the sun up, if it needs the help": floor 0.50 thick. The sun hub end is 0.20 above the floor, so the sun does not touch the floor in the model. Difference: 0.20 axial gap.
- "the bore ... acting as an impromptu bushing": D34.3 on the D34 hub, 0.15 radial (was D36, 1.00 radial), 5.80 engagement. None.
- "create the 0.5 mm floor to the now counterbore the sun nestles into": counterbore 6.00 deep over a 0.50 floor. None.
- "no hex cut in it": floor solid at r 0 over its 0.50 thickness. None.

## Files written
- `research/quinn/cr_scratch/step25/step25_15_measure.py`, `.log`; `step25_15_measure2.py`, `.log`; `step25_15_step_place.py`, `.log`; `step25_15_section.FCMacro`, `.log`
- `wolfrom_prints/sun_counterbore_section.png` (plane y 0 through the axis and the 0 deg post; four gaps labelled)
- Root `wolfrom_gearbox_16to1_section.png`, `_iso.png`, `_planet_fork.png` by `render_wolfrom_16.FCMacro`. This macro also writes colours into the root FCStd and removes its FCBak.
- `step25_5b_engineer_build_record.md` (title, `wg_sun` and `wg_cage_output_plate` rows, Sun and rod, Checks); `wolfrom_prints/README.md` (cage output plate 74.6, floor on the bed)
