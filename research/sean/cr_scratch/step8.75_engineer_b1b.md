Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "column (3), rail (6)" green on FP-1 to FP-10 | Rail: green. Column: FP-9 (XOR against STEP) is red on the repo `output/step8/column.step` (ratio 4.411e-05 > 1e-05, FCStd minus STEP 62.14 mm3 per instance). Cause: column.step and parts_cache/step8/column.json predate the true R 2.0 arcs of `common.build_profile` (column.step 2026-12-09 11:12; common.py 21:25; t_stem and t_crossbar were regenerated at 21:21, column was not). Regenerated reference (`STEP8_OUT_DEV` scratch, `STEP8_PARTS=frame_upper`): column volume 1408848.768 each, equals the FCStd; with `STEP8_FCSTD_STEP` pointing at it, 87 passed (column and rail, all rows). No tolerance moved. Remedy outside my file set: `STEP8_PARTS=frame_upper` build into output/step8 and parts_cache/step8 (column.json, column.step change; rail.json and rail.step regenerate byte-equal in content) | MEASURED |
| 2 | "column volume from JSON" | JSON 1408786.624; FCStd 1408848.768; delta +62.14 mm3 (+0.0044 %), FP-5 within 0.1 % | MEASURED |
| 3 | "Hole" for the rail's 20 catalogue holes | One Hole (counterbored circle) plus one PartDesign::LinearPattern (20 occurrences, Length 19 x 60 = 1140). The pattern carries count and pitch; the probe's feature list shows 2 (Pad, Hole); the pattern is in the tree as `HoleRow` (Tip) | MEASURED |
| 4 | "seat and cleat holes" | Two Hole features per column: `SeatHoles` (2 circles, D9.0) and `CleatHoles` (4 circles, D9.0), both ThroughAll along t from a sketch 1 mm outside the profile (n = +31 on the XZ plane, normal -t, drills +t). The primitive tool starts at t -31 and is 62 long, same cut | MEASURED |
| 5 | JSON records' mtimes | Start and end identical: column.json 1796832732, rail.json 1796876077 (epoch s). No rerun needed | MEASURED |
| 6 | "lift rails moved +5 by S-4" | `dims()` reads `guide.lift_rail_z[0]` 589.5 + D 81.05 = 670.55; lift bbox zmin 670.55, stab zmin 665.55 in the FCStd (matches JSON) | MEASURED |

Run-all

`STEP8_PD_PARTS="column,rail" python build_parts/step8_pd_build.py` (venv python): `OK rail 15.8 s 166.8 KB`, `OK column 112.0 s 590.0 KB`, `STEP8_PD_BUILD_OK`, 756.8 KB, 112.0 s wall. Fresh FCStd mtimes (column 01:53, rail 01:52, Dec 10) after launch. Scripts alone (dry build into scratch): column 97.2 s (`STEP8_PD_OK column 3 bodies ... params ea0d3e9b4796 (38 keys)`), rail 9.7 s (`params ff08918517d8 (17 keys)`). Preflight lines: "no FCStd, build from params" on both (first build). Logs under D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b1b/logs/.

Probe and pytest

- Probe: `STEP8_FCSTD_OUT=D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b1b/probe_b1b.json freecadcmd tests/probes/probe_step8_fcstd.py` (STEP8_FCSTD_PROBE_OK, 31 FCStd found).
- Repo STEP: `STEP8_FCSTD_PROBE=probe_b1b.json pytest tests/test_step8_fcstd_parity.py -k "column or rail"` = `3 failed, 84 passed` (the three failures are FP-9 column_a, b, c, row 1 above).
- Regenerated STEP (`STEP8_FCSTD_STEP=D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b1b/ref/step8`, probe_b1b_refstep.json): `87 passed, 2411 deselected`.
- results/probes/step8_fcstd.json not written.

column (3 Bodies: column_a, column_b, column_c)

Features (3 each, Tip CleatHoles): Pad `Stock`; Hole `SeatHoles`; Hole `CleatHoles`. Body.Placement = column azimuth (a 150, b 30, c 270). No Boolean tool shapes.

Sketches (all DoF 0):
- `Section30x60` (XY, AttachmentOffset (R 311.0, 0, D 81.05)): frozen 30-6060 catalogue profile transcribed by `from_face` (292 edges, true arcs, one Block each); edit handles Pad `Stock`.Length 1540 and the AttachmentOffset. Label2 text names them.
- `SeatBoltCentres` (XZ, offset n +31): circles `seat0`, `seat1`, each `seat<i>_d` 9.0, `seat<i>_x` 311.0, `seat<i>_y` z_S 984.99 / 1044.99.
- `CleatBoltCentres` (XZ, offset n +31): circles `cleat0` to `cleat3`, `cleat<i>_d` 9.0, `_x` 311.0, `_y` 1106.0 / 1146.0 / 1176.0 / 1196.0.

Parity (probe against the regenerated STEP; against the repo STEP only XOR differs, row 1):

| Instance | Volume FCStd | JSON volume | bbox (xmin, ymin, zmin, xmax, ymax, zmax) | XOR ratio | COM vs STEP | bbox-min vs STEP | valid / solids | Body, Tip | Reversed / half-space |
|---|---|---|---|---|---|---|---|---|---|
| column_a | 1408848.768 | 1408786.624 (+0.0044 %) | -309.583, 115.251, 81.05, -229.085, 195.749, 1621.05 (JSON -309.582, 115.252: 1.0e-3) | 0.0 | 0 (1e-12 level) | 0 (1e-12 level) | True / 1 | Body, CleatHoles | False / ok |
| column_b | 1408848.768 | 1408786.624 | 229.085 to 309.583 (mirror of a) | 0.0 | same | same | True / 1 | Body, CleatHoles | False / ok |
| column_c | 1408848.768 | 1408786.624 | -30, -341, 81.05, 30, -281, 1621.05 (JSON identical) | 0.0 | same | same | True / 1 | Body, CleatHoles | False / ok |

Against the stale repo STEP: XOR 4.411e-05 (FCStd minus STEP 62.14 mm3, STEP minus FCStd 0), COM and bbox-min differ by 1e-5 to 1e-3 mm (arc area).

rail (6 Bodies: rail_lift_a, b, c; rail_stab_a, b, c)

Features (3 each, Tip HoleRow): Pad `Bar`; Hole `Holes` (D4.5 through, counterbore D7.5 x 5.3 from the inboard carriage face); LinearPattern `HoleRow` (20 occurrences over 1140, along +z). Body.Placement = column azimuth. No Boolean tool shapes. Lift and stab are separate Bodies (own sketches; lift 5 higher).

Sketches (all DoF 0):
- `BarProfile` (YZ, n = s0 = R - 30 - 15 = 266.0): rectangle p0..p3, names `p<i>_t`, `p<i>_z`; t = tc -/+ 7.5 (lift tc -15, stab +15), z = 670.55 to 1870.55 (lift) or 665.55 to 1865.55 (stab). Pad `Bar`.Length 15.
- `HoleCentre` (YZ turned over, n = 266.0: normal -s, sketch x = -t, so the hole runs +s from the carriage face): one circle `h`, `h_d` 4.5, `h_x` = -tc, `h_y` = first hole z (rail z0 + 20). Hole `Holes` Diameter 4.5, counterbore diameter 7.5, depth 5.3. LinearPattern direction = V_Axis of this sketch (up z), Length 1140, Occurrences 20.

Parity (probe, repo STEP; identical against the regenerated STEP):

| Instance | Volume FCStd | JSON volume | bbox | XOR ratio | COM, bbox-min vs STEP | valid / solids | Body, Tip |
|---|---|---|---|---|---|---|---|
| rail_lift_a | 262231.627 | 262231.627 (0.0 %) | -239.603, 139.495, 670.55, -219.113, 159.986, 1870.55 (equal to JSON to 1e-3) | 0.0 | 1e-12 level | True / 1 | Body, HoleRow |
| rail_lift_b, rail_lift_c | 262231.627 | same | JSON bboxes, lift zmin 670.55 | 0.0 | same | True / 1 | Body, HoleRow |
| rail_stab_a, b, c | 262231.627 | same | JSON bboxes, stab zmin 665.55 | 0.0 | same | True / 1 | Body, HoleRow |

Boolean tool shapes

None. Every feature of both parts is a sketch feature (Pad, Hole, pattern). `PartBuild.tool()` unused.

Sizes and times

| File | Size | Script alone | In run-all |
|---|---|---|---|
| parts_cache/step8/column.FCStd | 604130 B (590.0 KB) | 97.2 s | 112.0 s |
| parts_cache/step8/rail.FCStd | 170787 B (166.8 KB) | 9.7 s | 15.8 s |

The column build is 3 x the 30-6060 section (292-edge Block sketch, one recompute per feature): about 32 s per Body. The 6 Hole recomputes against the section dominate over the Pad.

Helper candidates for step8pd

- `step8pd_ext_b1b.linear(body, feature, length, count, label, axis_name, sketch)`: PartDesign::LinearPattern of a Hole or Pad. Works on a Hole with counterbore (rail: 20 occurrences, XOR 0.0). Direction = a named sketch axis (`V_Axis`), so the pattern survives save and reload as a name. Sibling of `PartBuild.polar`.

Anything the primitive built that a sketch could not express

None.

Findings outside my file set

- output/step8/column.step and parts_cache/step8/column.json are stale (pre-arc profile); regenerate with `STEP8_PARTS=frame_upper step8_build.py`, as was done for t_stem and t_crossbar. FP-9 for column stays red until then. Same stale-profile risk applies to any other part that uses `common.build_profile` (rail does not; the 8 tower and tie members were not checked).
- The probe takes 154 s on the full cache now (31 FCStd).

Files written

build_parts/pd_column.py, build_parts/pd_rail.py, build_parts/step8pd_ext_b1b.py, parts_cache/step8/column.FCStd, parts_cache/step8/rail.FCStd, research/sean/cr_scratch/step8.75_engineer_b1b.md. Scratch: D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b1b/ (logs, ref/, probe_b1b.json, probe_b1b_refstep.json).
