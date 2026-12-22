# Step 22.5a Software Engineer: tests for the concept R production gearbox (proposal)

Script: `production/test_gearbox_R.py` (FreeCAD 1.1 `freecadcmd`). Authority for existing parts: `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.FCStd`. Global z, mm.

## 1. Run

```
set QMODEL=<model .FCStd>      default production/gearbox_R_production.FCStd
set QLOG=<log file>            default production/test_gearbox_R_log.txt
"C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" production/test_gearbox_R.py
```

- One log line per test: `Tn PASS|FAIL | title | measured numbers | seconds`. `T7 THREAD` and `T7 OVERLAP` lines list each pair with its volume.
- Last line: `SENTINEL_DONE test_gearbox_R: 9 tests run of 9, n PASS, m FAIL, t s`. Exit code 0 only for 9 of 9 PASS.
- `QONLY=T4,T5` runs a subset. `QPLANT=1` adds the planted bar (known-bad control for T7 and T8).
- Time: 464 s for the full run on concept_R with two other FreeCAD jobs on the machine. T7 takes 234 s of it, T1 81 s.

## 2. Tests

Done = the log line reads PASS. Each test FAILs with `MISSING <name>` when a solid it needs is not in the model.

| Id | Done looks like | How measured |
|---|---|---|
| T1 kinematics | Rod to inner barrel 16.00 +/- 0.005. Input carrier speed equals output sun speed. Ring teeth = sun teeth + 2 x planet teeth in both stages. | Tooth counts from a section of each gear at mid band (z 1784.19 and 1752.09; planets about their own bore axis): radius crossings of the toothed wire. The solids that carry the 60T and 20T teeth are found by section. Rigid groups come from the connection table in the script (9 rows, solid, solid, joint); a row applies when both solids are in the model and their boxes touch. Speeds: fixed-ring planetary formula per stage. |
| T2 fixed parts | 17 of 17 identical to the extract: `te_backcap`, `SOLID010`, `te_rod`, `te_iris_flange`, `SOLID004`, `SOLID007`, 5 `te_planet_in_`, 3 `te_planet_out_`, `te_spider_out`, `te_carrier_out_top`, `INNER BARREL` above z 1700. | Volume difference within 0.01 mm3 and bounding box within 0.001 mm against the extract solid of the same label. The inner barrel is clipped to z 1700 to 1720 in both files first. |
| T3 no dowel pins | 0 solids named `te_planet_pin_in`, 0 named `te_retainer_in`, 0 separate D16 cylinder solids. | Label prefix count. D16 cylinder: box 16.00 +/- 0.05 in x and y, length 5 or more, volume 80 % or more of the full cylinder. |
| T4 M6 pattern | 5 of 5 D16 posts on the planet bore axes at r 80.000; 5 of 5 tapped M6; 5 of 5 clearance holes in `te_spider_in` on the same axes. | Axes from the input planet bores. Post: outward cylinder face of `te_carrier_in_low` on the axis at planet mid height, D 16.00 +/- 0.02. Tapped M6, window 2 to 8 below the post top: a D4.90 pin has 0 mm3 in common with the part, and the band D5.2 to D6.0 is 25 % or more solid (a plain tap-drill bore reads 1.00, Quinn's modelled thread about 0.5, a clearance hole 0). Clearance: a D6.0 pin through the spider has 0 mm3 in common, and a hole face D6.0 to D7.0 is on the axis. |
| T5 hex backlash | Bore A/F minus boss A/F = 0.60 +/- 0.02. Six flat directions on each; flats within 0.005 of each other; bore and boss flats share a z range. | Vertical planar faces 18 to 23 from the drill axis: inward-facing on `te_carrier_in_low`, outward-facing on `te_sun_out`. A/F = 2 x mean distance. |
| T6 running fits | a. Input planet bore radius minus post radius equals the extract's output value (0.150) +/- 0.005, 5 of 5. b. Float under the input sun 0.20 +/- 0.01. c. Plate 1.00 +/- 0.01 above `te_carrier_out_top`. d. The 3.3 high head sweep at r 60 has 0 mm3 in common with the plate and a clearance above 0. | a. Reference read from `te_planet_out_` bores and `te_spider_out` posts in the extract at run time. b. Lowest vertex of `te_sun_in` minus the top of the PTFE disc (found by size: D60 x 1.00 below the sun). c. Box z of `te_carrier_in_low` minus box z of `te_carrier_out_top`. d. Annulus r 54.75 to 65.25 (ISO 7380 M6 head D10.5 swept about the axis at the output planet radius), from the plate top up 3.3; common volume and `distToShape` against `te_carrier_in_low`. |
| T7 overlap | 0 overlaps over 0.001 mm3 outside the declared thread pairs. | New part = a model solid not identical to an extract solid of the same label. Each new part against every model solid whose box is within 0.5 (the 22.3 method: neighbour clipped to the new part's box, then common). Thread pairs: `te_screw_m6*` with `te_carrier_in_low` or `te_sun_out`, 200 mm3 at most per pair. |
| T8 print envelope | Every new part's box side is 360 or less. Every model solid is one valid solid with one closed shell; no degenerate solid. | Box sides; `isValid`, solid and shell counts, `isClosed`. |
| T9 split | `te_sun_in`: bottom at z 1776.19 +/- 0.005, 0 face groups differing from `te_sun_shaft` above the split, volume within 1.0 mm3 of `te_sun_shaft` above the split. `te_sun_out`: nose z equal within 0.005, 0 face groups differing below z 1760.39, volume below z 1760.24 within 1.0 mm3. | Face group = surface type, start z, end z (from face vertices) with summed area, tolerance 0.01 mm2. The split-plane face is left out for `te_sun_in`. Faces within r 4.0 of the axis (tie bore thread) are left out of the groups for `te_sun_out` and stay in the volume term. Tooth count, tip and root radius are printed from the T1 section. |

## 3. Red evidence

Logs in `production/`: `test_gearbox_R_red_concept_R_log.txt`, `test_gearbox_R_zero_qmod_log.txt`, `test_gearbox_R_planted_log.txt`. All MEASURED 2026-12-21.

| Id | Red run, `models/concept_R.FCStd` | Zero control, QMOD extract as exported | Planted bar |
|---|---|---|---|
| T1 | PASS, 16.00; teeth 60/20/100 and 20/40/100; carrier 0.3750, output sun 0.3750 | FAIL, 6.00; output sun at 1.0000 (one body with the input sun) | |
| T2 | FAIL, 14 of 17; `te_iris_flange`, `SOLID004`, `SOLID007` missing; the 14 present differ by 0.0000 mm3 | PASS, 17 of 17, 0.0000 mm3 | |
| T3 | FAIL, 5 pins, 0 retainers, 5 D16 cylinders | FAIL, 5 pins, 5 retainers, 5 D16 cylinders | |
| T4 | FAIL, posts 0 of 5, tapped 0 of 5, clearance 0 of 5 (D6 pin 90.5 mm3 in the spider at each planet axis) | FAIL, MISSING `te_carrier_in_low` | |
| T5 | FAIL, 40.200 - 40.000 = 0.200 | FAIL, MISSING | |
| T6 | FAIL: a no post, 0 of 5 (reference 0.150); b 0.200 PASS; c 1.000 PASS; d 0.000 mm3, clearance 1.250 PASS | FAIL: a, b, c, d all FAIL | |
| T7 | PASS, 15 new parts, 126 pairs, 0 overlaps, 5 thread pairs at 112.312 mm3 | FAIL, no new part | FAIL, 4 overlaps: 2954.226, 800.000, 520.203, 245.210 mm3 |
| T8 | PASS, largest side 192.00; 49 solids valid | FAIL, no new part | FAIL, 400.00 over 360 |
| T9 | PASS, 0 of 20 and 0 of 23 groups differ; volume differences 0.000 mm3 | FAIL, MISSING `te_sun_in`, `te_sun_out` | |

- Red on concept_R: 5 of 9 (T2 to T6). T1, T7, T8, T9 and sub-checks T6b, T6c, T6d pass on concept_R; they are invariants of the concept, and each one fails on the zero control or the planted bar.
- T2 is the zero-difference control: the extract against itself reads 0.0000 mm3 on 17 parts.
- T9 first draft fired on concept_R: 32 of 88 face groups differed on `te_sun_out`, all tie bore thread faces that the concept's `removeSplitter` had repartitioned (volume difference 0.000). The r 4.0 exclusion followed; the rerun reads 0 of 23.

## 4. What the tests need from the model

- Labels start with the fixed names: `te_sun_in`, `te_sun_out`, `te_carrier_in_low`, `te_spider_in`; suffixes are allowed. Screw solids start with `te_screw_m6`. The PTFE disc is found by size, any label.
- `te_iris_flange`, `SOLID004` and `SOLID007` are in the model at their extract positions. concept_R leaves them out and T2 fails on that alone.
- Every `Part::Feature` in the file counts as a part. A section body or other helper left in the file is a new part to T7 and T8.

## 5. Open items

1. T2 needs the iris flange, iris bevel and drill bevel in `gearbox_R_production.FCStd`. If the Orchestrator rules that the model stays at the concept_R part list, drop the three names from `FIXED` in the script; T2 then reads 14.
2. T4 window: the M6 thread is checked 2 to 8 below the post top. A post recess in `te_spider_in` is not measured; T7 catches a post that enters the spider.
3. T6d passes with any clearance above 0. The concept reads 1.250.
4. T7 runs 234 s. It is the 22.3 method on the same pairs; no cut made.
5. Not run against `production/gearbox_R_production.FCStd` (brief: no reading of the build's drafts). First green run belongs to the Engineer or the Orchestrator.

SIGNED, The Software Engineer, 2026-12-21.

## Addendum 1, 2026-12-21: T4 thread measure (test defect)

Defect: T4 measured the M6 thread with the boolean common of a tube (D5.2 to D6.0) and the part. OCCT returns wrong volumes for that tube against a modelled thread. The concept_R red run did not show it: concept_R has plain bores.

Red first, old measure on Quinn's own tapped D20 posts of `te_spider_out` in the extract (window 2 to 8 below the post top, z 1763.79; MEASURED, `T4CTL` line):

| Post | Old measure | New measure |
|---|---|---|
| `te_planet_out_030` axis | FAIL, band 0.000 solid | PASS, minor D 4.933 over 1.00 of the window, widest hole D 6.12 |
| `te_planet_out_150` axis | PASS, band 1.000 solid | PASS, same numbers |
| `te_planet_out_270` axis | FAIL, band 0.000 solid | PASS, same numbers |
| Plain D16 post, no bore (synthetic) | | FAIL |
| D16 post with a D6.2 clearance hole (synthetic) | | FAIL |

New measure (`tapped()` in the script, faces only): hole cylinder faces on the post axis with minor diameter 4.80 to 5.16 cover 95 % or more of the window, and no hole face on the axis in the window is wider than D6.2. A plain tap-drill bore D5.0 also passes. The T4 row in section 2 and open item 2 now read with this measure. The spider D6.0 pin check is unchanged (plain cylinders).

The `T4CTL` line runs before T4 in every run. `T4CTL BROKEN` counts as a FAIL in the sentinel and the exit code.

Full run on `production/gearbox_R_production.FCStd`, log `production/test_gearbox_R_run_fix.log`: `SENTINEL_DONE test_gearbox_R: 9 tests run of 9, 9 PASS, 0 FAIL, 438.5 s`. T4: posts 5 of 5, tapped 5 of 5 (minor D 4.933, window z 1801.02 to 1807.02), clearance holes 5 of 5 (D 6.20). T5 0.600. T6a 0.150 x5, b 0.200, c 1.000, d 1.250. T7: 5 new parts, 70 pairs, 0 overlaps, 0 thread pairs (no screw solids in the model). Open item 1 is closed: the model has the iris flange, iris bevel and drill bevel (T2 17 of 17).

The concept_R and zero-control logs of section 3 predate this change; their T4 results (no posts; MISSING) do not depend on the thread measure.

SIGNED, The Software Engineer, 2026-12-21.
