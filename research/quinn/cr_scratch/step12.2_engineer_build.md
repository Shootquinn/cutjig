# Step 12.2 Engineer build log and report (The Engineer, 2026-12-05)

## Run register (every FreeCAD run over 30 s, before launch)
| # | Started | Command | PID | Log | Expected finish | Result |
|---|---|---|---|---|---|---|
| 1 | 2026-12-05 18:38 | `python research/quinn/sketch3d/build_sketch3d.py --mesh <scratchpad>/mesh` (baseline, 5 poses, solids+clash+export) | driver python 22864, freecadcmd 12880 | `research/quinn/sketch3d/out/build.log`, `out/fc_stage.log` | 18:55 (est.) | sentinel 18:41:17, 152 s; superseded (tag rule) |
| 2 | 2026-12-05 18:44 | `python research/quinn/sketch3d/build_sketch3d.py --mesh <scratchpad>/mesh` (baseline rerun: nested-pair tag rule; run 1 JSON copied to scratchpad) | see log | `out/build.log`, `out/fc_stage.log` | 18:47 | sentinel 18:46:51, 145 s; superseded |
| 3 | 2026-12-05 18:48 | baseline rerun (nested rule only on overlap) + move_part, push_c | see log | `out/build.log` | 18:51 | sentinel 18:50:55, 165 s; superseded |
| 4 | 2026-12-05 18:52 | final: baseline (two-of-three-axes nesting tag) + all five controls | see log | `out/build.log`, `out/controls/*/build.log` | 18:57 | baseline sentinel 18:54:45 (166 s); controls 18:54:49 to 18:56:15; superseded by run 5 (Amendment A2) |
| 5 | 2026-12-05 18:58 | Amendment A2 rebuild: baseline + five controls (run 4 JSON copied to scratchpad run4_out) | background task | `out/build.log`, `out/controls/*/build.log` | 19:03 | baseline sentinel 19:01:35 (153 s); controls 19:01:40 to 19:02:56; final |

Run 1 JSON copied to the scratchpad before the rerun (no overwrite without a copy). FreeCAD 1.1.4 headless; PIDs in row 1. Runs 2 to 4 ran in the session's background task runner, each checked against its sentinel line and fresh mtimes.

## Build
- `research/quinn/sketch3d/build_sketch3d.py` (driver, system Python): T3D-0 gate first (stops on any difference), then `s3d_plan.py` (poses, source rows, recipes, classes, cross rows), `s3d_fc.py` under freecadcmd (solids, clash, STEP/FCStd, STEP re-import), then step7 cross rows and the manifest with the sentinel. `--control <name>` for the five controls.
- `s3d_report.py` writes `clash_report.md` (391 prose words) and `not_modelled.md` (185); `s3d_render.py` writes the PNGs from the FreeCAD tessellation (mesh box against `solids_<pose>.json`: max 0.100 mm, tessellation tolerance 1.0).

## Run times (final run 4)
Plan 4 s. Per pose: solids 2 s, clash 21 to 26 s (19,503 to 19,701 pairs, 791 to 859 booleans), export and re-import 3 s, mesh 3 s. Baseline 166 s. Controls: keys_read 4 s (stopped at the gate), drop_row 13 s, shift_band 13 s, move_part 29 s, push_c 30 s.

## pytest (`python -m pytest research/quinn/sketch3d/test_sketch3d.py`, 34 collected)
`10 failed, 24 passed in 4.74s`.
- Green: T3D-0 x5 + manifest, T3D-1 totals, T3D-2 cross-sketch, T3D-3 x5 + report, T3D-4 x5, all five controls (keys_read: base.plate_thickness 12 -> 13 stops the build; drop_row: collar; shift_band: collar +1 mm at capture_end; move_part: frame_upper_c / loadcell_c, baseline F ok at dist 2.00, moved 4.00 in -x, finding; push_c: anchor_a / coupling_sleeve_a, C ok at baseline, pushed 0.5 down, finding V > 1).
- Red, T3D-2 x5: one id, `drill_tube_stub`. Test-plan S4 mapping, evidence: the S4 row is `z_rule {z_min: head_top, z_max: crop_top}`, crop_top = spec crop z_A 330 (fixed). With the S1 tips applied at every jig pose, evaluate_spec gives z_min > z_max at load (1089.84 > 390.00 z_S), start, park and top_stop; at capture_end the band is upright and the moving-shift check fails against the inverted load band. No solid has an inverted box. The S4 crop row is a figure crop, not a part extent; the mapping "carrier rows apply at every jig pose" misreads it. Item stopped; the solid spans the sorted band and is visible in the renders as a phantom tube below the head (390 to 1090 z_S at load).
- Red, T3D-5 x5: solid count 226 vs 198 (227 vs 199 at capture_end). Re-import volume within 4e-8 relative, all valid. The 28 extra STEP solids are the bolt groups `foot_bolt_a/b/c` (8, 8, 12 bodies) and `standoffs_a/b/c` (2 each): one spec id, several disjoint bodies. One solid per id would need a multi-shell solid; tested in FreeCAD 1.1.4: isValid False, exported as BREP_WITH_VOIDS. Detail 12.2 rule 4 leaves fasteners out; the test plan's source rule (179 solids) builds them. Test-plan/Detail conflict, not fixed in the build.

## Findings (distinct pair rows over the five poses)
| Tag | C | M | N | G | F |
|---|---|---|---|---|---|
| build_artefact | 53 | 0 | 0 | 12 | 45 |
| geometry | 2 | 0 | 0 | 2 | 4 |

Pose rows: 540 findings, 0 boolean errors, 533 N-table rows. M class: 9 pairs per pose, all ok (pitch_r_3d at the pinion back face matches gear.pitch_diameter / 2 within 0.05). Cross-sketch: 0 rows between specs; 80 step7 rows (receiver x/y -20.0 each side and z_max +12.0; holder x/y +4.16, z_max +6.0; wing nut y -19.86; collet x/y -0.30).

Geometry findings:
1. back_cap / hanger_330_30, _210_270, _330_270, _210_150 (all poses, F): V 3,803.7 mm3, t 2.075 at z_S 1840, r about 99 to 118. The hanger plan_poly is extruded over its full z band up to ring_bottom; the back cap (r 118) reaches down to drill_top 1819.84.
2. back_cap / drill_tube (all poses, C): open 0.100 at (76, 0, 1820).
3. nut_housing_c / stop_sleeve_c (park, C): open 5.000.
4. nut_housing_a / stop_sleeve_a and _b / _b (top_stop, G g_min 5): dist 0.000 (touching). With 3, the screw c views declare contact at park and the a/b views a 5 gap at top_stop; the 3D geometry has the gap at park and contact at top_stop. Rule 6 copies park neighbour entries to top_stop, so the class assignment at these two poses needs review.

Build-artefact findings are dominated by nested parts in forms without bores (bearings in anchor blocks, nuts in housings, bushings and stubs in support boxes, the spigot in the base plate, whose hole is an annotation row) and by stand-ins (ring as a depth disc r lobe_r_out, gear blanks, lift-motor boxes).

## Deviations from Detail 12.2
1. Parameter precedence (R2): `sketch_loader.Params` lets params.yaml win over the overlay; Detail 12.2 says the overlay wins. Loader unchanged; T3D-0 is green on the recorded keys_read values.
2. Prefilter grows by max(10, g_min) for G pairs (R1).
3. S4 rows with `section_true` revolve the true section (S4 drawn piece); a plain `section` alone gave core_seat r 50.0 against its depth band 50.5.
4. Base parts: Step 7 models translated in z only, model z_min onto the S1 r16 row z_min (dz: receiver +112.000, holder +109.090, wing nut +157.090, collet +100.000; `out/manifest.json`); collet file collet_100p0 from core.diameter_nominal.
5. Pinions: all six use the S6 pinion_c / iris_pinion_c vertices (pinion_section_pieces upper pieces revolved about the radial axis, D12 bore kept). xy_exempt on pinions and lift motors.
6. ASSUMED envelopes: extents are Engineer stand-ins from drill keys (iris: annulus r 54.29 to 66.68 over tip to head_top; spider joint: disc r 66.68 from drill_top to the barrel socket floor). No source for either.
7. Tags: build_artefact also covers rule 2 (d) depth cylinders and overlaps where one solid's box lies inside the other's across two of three axes (a part in a bore or pocket the form does not cut). The classification only; no geometry changed.
8. Controls run reduced stages: drop_row and shift_band solids at all poses, move_part and push_c solids and clash at capture_end, keys_read gate only.
9. Renders: matplotlib from the FreeCAD tessellation (no GUI in freecadcmd). Section plane x = 0 holds the drill axis and screw c (theta 270), pose load.
10. Output volume: out/ 56 MB (plan.json 4.9 MB per run directory, five STEP/FCStd pairs).

## Amendment A2 rebuild (run 5, final)
Rulings applied in `s3d_plan.py` EXCLUDE: drill_tube_stub "S4 figure crop (cut line at z_A 330), not a part extent"; foot_bolt_a/b/c "fastener (Detail 12.2 rule 4)"; standoffs_c "fastener, M3 hex standoffs (Detail 12.2 rule 4)" (its screw a and b rotated copies are not built). Run 4 outputs (JSON, reports, no plan.json) copied to the scratchpad before out/ was cleared. Control plans now written to %TEMP%, not out/controls/; out/ 30 MB (five STEP 3.4 MB each, FCStd, baseline plan.json), controls 2.9 MB.

- Solids per pose 191 (capture_end 192); not modelled 44; STEP re-import counts equal (191/192), volume and validity pass.
- Times: baseline 153 s (clash 20 to 24 s per pose, 735 to 790 booleans of 18,145 to 18,336 pairs); controls 4, 12, 13, 25, 24 s.
- pytest: `34 passed in 4.67s` (34 collected). Controls unchanged in target (move_part frame_upper_c / loadcell_c; push_c anchor_a / coupling_sleeve_a) and all fire.
- Findings (distinct rows): build_artefact C 52, G 12, F 34; geometry C 2, G 2, F 4. Pose rows: 498 findings, 0 boolean errors, 517 N-table rows. Cross-sketch: 80 step7 rows, 0 between specs.
- Geometry findings unchanged from run 4: back_cap / hanger_330_30, _210_270, _330_270, _210_150 (F, 3,803.7 mm3, t 2.075, z_S 1840, all poses); back_cap / drill_tube (C open 0.100); nut_housing_c / stop_sleeve_c (park, C open 5.000) and nut_housing_a, _b / stop_sleeve_a, _b (top_stop, G 5, dist 0.000), marked in clash_report.md "for cross-review (possible rule 6 neighbour carry-over)".
- ASSUMED envelopes listed in clash_report.md and not_modelled.md with their keys (iris: iris.throat_open_radius, drill.inner_barrel_id, drill.head_length; spider joint: drill.inner_barrel_id, drill.length, drill.barrel_socket_floor_above_tip).
- The run-4 sections above (T3D-2 and T3D-5 red) are superseded by this section.
