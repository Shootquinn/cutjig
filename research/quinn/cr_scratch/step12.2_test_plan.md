# Step 12.2 test plan: T3D-0 to T3D-5 and controls (The Software Engineer, 2026-12-05)

Suite: `research/quinn/sketch3d/test_sketch3d.py`, plain pytest, no FreeCAD. Expected values: specs, records, `evaluate_spec` in the test process; build JSON supplies measurements only. Marks `discriminator`, `green_at_12` (root `conftest.py` label rule).

## Rules the suite fixes
- Poses: load, start, capture_end, park per spec; `top_stop` = park tip + `jackscrew.top_stop_overtravel`; `park` in a row or neighbour `poses` includes `top_stop`. S4 takes the S1 tips and vars as numbers; `carrier` rows apply at all poses, `liner` rows at none.
- Source row: first in S4, S3, S6, S2, S1 with z_rule, non-annotation kind, a form (section* > plan_poly > place > depth on axis Z/none) and one or more applying poses. Gives 179 solids, 39 not modelled (35 annotations, `operator_sector`, `collet_105`, `core_seat_105`, `liner`). A solid exists exactly where its source row applies (`core_750`: S3, capture_end only).
- Expected box: `plan_x/plan_y`, else `place.x/y`, else ±max|depth|; z band in z_S. `xy_exempt` needs a `simplification` and kind gear/screw or `liftmotor_*`.
- Base parts `receiver`, `holder`, `wingnut` (nut.FCStd), `collet`: off their S1 row by > 0.05 requires a `step7_*` cross-sketch row.
- Extras: `assumed_envelope` (ASSUMED) or `rotated_copy` (`copy_of`, `screw` a/b; classed through the c row, partner `_a/_b` read as `_c`).
- Class: C if any view says C; M if a view says N with "mesh" in the source (9 pairs/pose, incl. drill_flange|pinion); N; G (largest g_min); else F. `class_by_axes` entries are views.
- Prefilter: bbox gap ≤ max(10, g_min). Deviation from Detail 12.2: g_min reaches 25.
- Verdicts: boolean error = finding. Overlap = V > 1 and t > 0.05. F: overlap. G: overlap or dist < g_min − 0.05. C: overlap or dist > 0.05. M: S2-3 pinion rows with pitch_r_3d off gear.pitch_diameter/2 by > 0.05. N: `n_table`.

## Tests
| ID | Pass criterion | Reads | Control (must fire) |
|---|---|---|---|
| T3D-0 (×5, + manifest) | Each `keys_read` key: row present, recorded = record, evaluated = `Params.get` here, ok true | `input_gate.json`, `manifest.json` | `keys_read`: gate names the key; no `solids_*.json` |
| T3D-1 (×218, + totals) | Solid at its poses or not_modelled row with reason, not both; total 218; md mirrors json; extras legal | `solids_*`, `not_modelled.*` | `drop_row`: names the id |
| T3D-2 (×5×218, + cross) | Form, source, revision, valid, moves; z, x, y within 0.01; moving shift = tip shift; cross rows = set computed here | `solids_*`, `cross_sketch.json` | `shift_band`: +1 mm z at capture_end, names the id |
| T3D-3 (×5, + report) | Every prefilter pair has a row; class, views, verdict, t = 2V/A as computed here; findings tagged; `separated_count`; findings and N pairs in `clash_report.md` | `clash_*`, `clash_report.md` | `move_part`: pair becomes a finding; `push_c`: C pair ok at baseline, finding V > 1 |
| T3D-4 (×5) | 1987.40 z_A = 2047.40 z_S = `top_tie_plate` z_min; top 2097.40; moving top 2041.25 (load, park), 2046.25 (top_stop); axis solids at x = y = 0; screw/pinion `axis_theta` = S2 theta; 0.01 | `solids_*` | values from params and specs |
| T3D-5 (×5) | STEP, FCStd exist; re-import count, volume 1e-6 rel, valid; re-import newer than STEP; STEP text solid count | `jig3d_*.step`, `reimport_*` | text count needs no FreeCAD |

Absent `out/controls/<name>/` fails MISSING. Controls run at capture_end.

Scratch build from expected boxes: T3D-0/1/2 read zero, a 1 mm shift fires, suite 9 s. Cross-sketch: 4,962 comparisons, largest delta 0.000; only `step7_*` rows expected.

## Output interface (under `research/quinn/sketch3d/out/`; mm, mm², mm³, deg, z in z_S)
| File | Fields |
|---|---|
| `manifest.json` | `head_sha` (40 hex), `inputs` {repo-relative path: sha256} for params.yaml, docs/sketches/proposed_params.yaml, 5 specs, 5 records; `unique_id_count` 218; `poses` [load, start, capture_end, park, top_stop]; `freecad_version` "1.1.x"; `base_parts` {id: {file (repo-relative), transform 4×4}}; `sentinel` "SKETCH3D BUILD COMPLETE" |
| `input_gate.json` | `rows` [{sketch, key, recorded, evaluated, ok}], `ok` |
| `solids_<pose>.json` | `pose`, `tip_z_S`, `solids` [{id, source_sketch (s1..s6 or "step7"), revision (r16.. or null), form (section, plan_poly, place_radial, place_round, depth, base_part, assumed_envelope, rotated_copy), bbox [xmin, ymin, zmin, xmax, ymax, zmax] from optimalBoundingBox, volume, is_valid, axis_theta (deg or null), moves, opt: simplification, xy_exempt, status, copy_of, screw}] |
| `not_modelled.json` | `rows` [{id, reason}] |
| `cross_sketch.json` | `rows` [{id, specs [source, comparison], pose, field (z_min, z_max, place_x, place_y, plan_x, plan_y, step7_*), delta (comparison − source)}] |
| `clash_<pose>.json` | `pose`, `separated_count`, `rows` [{pair [a, b] sorted, class, views [[view, class]] sorted, volume, area, penetration_t, dist, verdict (ok, finding, n_table), tag (geometry, build_artefact, null), boolean_error (null or text), location [x, y, z], pitch_r_3d (M rows with an S2-3 pinion)}] |
| `reimport_<pose>.json` | `solid_count`, `total_volume`, `all_valid` (written by a FreeCAD re-import of `jig3d_<pose>.step`) |
| `jig3d_<pose>.step`, `.FCStd` | per pose |
| `controls/<name>/` | `control.json` {control, target}; targets: keys_read {key}, drop_row {id}, shift_band {id, pose, dz 1.0}, move_part {pair, pose}, push_c {pair, pose}; plus the build files of that run |
| `../clash_report.md`, `../not_modelled.md` | as Detail 12.2 |

## Red run (no `out/`)
`1337 failed in 9.01s`. All 1337 failures start "MISSING"; no collection or import error.

Problems: (1) `sketch_loader.Params` lets params.yaml win over the overlay; Detail 12.2 says overlay wins. Shadowed keys fail K2, so values agree today. (2) The S4 mapping and `core_750` at capture_end only follow mechanically from rules 1 and 6; a different ruling changes the suite before the build.

SIGNED, The Software Engineer, 2026-12-05. Collected 1337, red 1337 (all MISSING).

## Amendment A1 (orchestrator, 2026-12-05, human ruling: at most 500 tests)
Per-id parametrization removed: T3D-1 coverage (218) folds into `test_t3d1_totals` (`t3d1_failures` already checks every id); T3D-2 fidelity is one test per pose over all ids (`t3d2_failures`; the message lists each failing id). Assertions, tolerances, controls and output interface unchanged. Collected 34 (was 1337).

## Amendment A2 (orchestrator ruling, 2026-12-05, on the Engineer's two stops)
1. `drill_tube_stub` is an S4 figure crop (fixed cut line at z_A 330), not a part extent: not modelled. Its band inverts at four poses under the S1 tip mapping.
2. `foot_bolt_a/b/c` and `standoffs_a/b/c` are fasteners: not modelled per Detail 12.2 rule 4, which governs over the plan's source rule. T3D-5 stays one solid per id.
Coded as `EXCLUDE` in `test_sketch3d.py`; `source()` returns None for these ids, so T3D-1 expects a `not_modelled` row with a reason.

## Amendment A3 (The Software Engineer, 2026-12-05, on `step12.2_orch_rulings_A3.md`)
Coded in `test_sketch3d.py`; test count unchanged (34). Rule lines above that these replace: "A solid exists exactly where its source row applies (`core_750`: S3, capture_end only)" and "`park` in a row or neighbour `poses` includes `top_stop`" (rows only now).
- A3-1 `source_at(id, pose)`: an id is present at a pose if any usable row applies there; geometry, form, source sketch and revision at that pose come from the first usable applying row in S4, S3, S6, S2, S1. T3D-1 poses, T3D-2 boxes and labels, cross-sketch source and T3D-4 use it. `core_750`: S1 at load and start, S3 at capture_end, absent at park and top_stop.
- A3-2 `EXCLUDE` adds `core_100`, `carrier` (S4 figure parts), `flange_bolts`, `nut_screws_a/b/c` (fasteners), `race` (balls). T3D-1 also fails a `rotated_copy` whose `copy_of` is not modelled.
- A3-3 A neighbour entry with `stop_overtravel: true` (only S6 `nut_housing_c` / `stop_sleeve_c`) applies at top_stop only. Neighbour entries listing park are not carried to top_stop. At top_stop the flagged entries are the only views of their pair and of its `_a`, `_b` counterparts: `nut_housing_{a,b,c}` / `stop_sleeve_{a,b,c}` class C, views `[[s6, C]]`. At park the G entries give G 5.
- A3-4 A `build_artefact` tag needs one of three things: a boolean error; a pair member with a `simplification` or form `assumed_envelope` (a rotated copy takes its c row's form and simplification); or bbox nesting on xy, xz or yz (tol 0.05) where the outer solid's form is place_round, place_radial, plan_poly or depth. A base_part or section outer with no declared `simplification` gives tag `geometry`.
- A3-5 `VIEW_DISAGREE` holds back_cap / drill_tube with expected dist `(drill.barrel_socket_d - drill.tube_od) / 2` = 0.100. The C pair with no overlap and dist within 0.05 of that value gets verdict `ok`, tag `view_disagreement`. The `view_disagreement` tag on any other pair fails. `test_t3d3_report` requires the pair in the `## Pairs whose views disagree` table of `clash_report.md`.

Run against the pre-A3 build (`out/`, commit 415af2b): 13 failed, 21 passed.
- T3D-1 totals: 6 ids. `carrier`, `core_100`, `flange_bolts`, `nut_screws_c` and `race` have solids although excluded. `core_750` is at [capture_end] where the rule gives [load, start, capture_end].
- T3D-2 (×5): the same excluded ids appear as "solid at pose, rule 6 says absent". At load and start, `core_750` reports no solid.
- T3D-3 (×5): back_cap / drill_tube has verdict finding and tag geometry where the rule gives ok and view_disagreement. 15 build_artefact rows have no stand-in outer solid. Four base_part pairs: holder, collet, core_seat and wingnut with receiver. collet / holder, collar / holder, collet / core_seat and washer / wingnut. Section outers with no simplification: stabilizer_ring with roller_a, b, c and roller_stud_c, and drill_flange / v_insert. Two race rows go once race is excluded. At park the nut_housing_c / stop_sleeve_c class is C where the rule gives G. At top_stop nut_housing_a, b / stop_sleeve_a, b are G where the rule gives C, and the c views are 4 where the rule gives `[[s6, C]]`.
- T3D-3 report: no view_disagreement row.
- Control move_part: the pair fires (verdict finding, baseline ok). Its consistency assert fails on the A3-4 tags of the pre-A3 control build. keys_read, drop_row, shift_band and push_c pass.
No crash, collection error or MISSING.

RE-SIGNED, The Software Engineer, 2026-12-05. Collected 34, red 13 (all A3 reasons above), green 21.

## Amendment A4 (orchestrator, 2026-12-05)
Rows with `ends` (hangers, built per B1 as Ø48.3 cylinders between the end points, ends cut on the row z band) are exempt from the T3D-2 x/y extent check; the z band check stays. A horizontal cut through the 15.8 deg strut is an ellipse, so the plan strip box is the wrong expectation (Engineer evidence in `step12.2_engineer_build.md`).
