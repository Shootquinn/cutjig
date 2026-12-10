DONE

# Step 8.75 consolidate (W7, Engineer)

Scratch, logs and before-copies: D:/Unleashed Robotics/_scratch/cutjig/m875_w7_consolidate/ (logs/, before/, renders/). TMP and TEMP pointed there; PYTHONDONTWRITEBYTECODE=1.

## Task 1: collet.top_wall_floor

- params.yaml `collet.top_wall_floor` 2.0 mm, DECLARED, source "Sean 2026-12-09, DN 63 (p)" (after `collet.min_wall`). `collet_family.step8_dims` reads `g("collet.top_wall_floor")`; the `TOP_WALL_FLOOR` constant is gone. tests/test_collet_rule.py reads the key (was a second literal 2.0).
- `STEP8_PARTS=collet freecadcmd build_parts/step8_build.py`: STEP8_BUILD_OK 17.0 s.
- Volumes (parts_cache/step8/collet.json) equal the b6 table to 3 decimals for all 7 sizes: 861783.165, 826029.991, 789946.954, 752454.236, 713531.612, 673151.228, 631275.584. Bbox -78.601, -78.601, 109.05, 78.601, 78.601, 221.05 unchanged. Solid total 5248.2 cm3.
- XOR: a direct old-STEP against new-STEP Boolean on the 7-solid compound ran past 10 min and was stopped. The probe (task 3) XORs the new STEP against the b6 FCStd per instance: ratio 0.0 on all 7. New STEP geometry = b6 geometry.

## Task 2: B7 proxies

- `STEP8_PARTS=step8_heads freecadcmd build_parts/step8_build.py`: STEP8_BUILD_OK 5.3 s. fastener_heads 77 instances, fastener_heads_mov 90. Every instance bbox identical to the previous JSON (0 of 167 moved): the heads read params and Quinn boxes that already carried S-4, DN 63 (r), the collets and the column, so the regeneration changed nothing.
- FCStd: new `step8pd.proxy_part(part, shapes, source)` (Part::Feature per instance, Label = id, in one App::DocumentObjectGroup, ParamsSha256 and Source on each object, reload check, sentinel STEP8_PD_OK); new build_parts/pd_fastener_heads.py and pd_fastener_heads_mov.py (shapes from `step8_heads.heads(p)`). `python build_parts/step8_pd_build.py` with STEP8_PD_PARTS=fastener_heads,fastener_heads_mov: both OK, 8.6 s and 8.9 s, 59.7 KB and 62.5 KB, STEP8_PD_BUILD_OK. No Body in either file.
- tests/test_step8_fcstd_parity.py: rule stated in the module header (PROXY_PARTS, BODY_ROWS_SKIPPED_FOR_PROXY). Proxy parts skip FP-4, FP-10, FP-11, FP-12 (no Body to read); FP-1, 2, 5, 6, 7, 9 apply; FP-3 requires Part::Feature (a Body fails). `is_proxy()` also covers `ctrl_proxy_*`. ALLOW_FEATURE = PROXY_PARTS (motor_keepout dropped: Body since B3b).
- Controls (tests/probes/make_step8_fcstd_controls.py): `ctrl_proxy_zero` (3 Part::Feature heads, passes FP-1 to 7, skipped rows return nothing), `ctrl_proxy_missing` (JSON lists h_3, FCStd has 3 heads: FP-2 fires "no object with Label 'h_3'", the 3 present heads pass). Third test: skip is by part, not by content (a Body record with no features fires FP-4/10/11 for a normal part, nothing for a proxy; a Body in a proxy part fires FP-3).
- Red first: with the FCStds absent, `pytest tests/test_step8_fcstd_parity.py -k fastener_heads` = 839 failed, 668 passed. After the build: whole file 2501 passed (3 new tests included).

## Task 3: probes, print plan, ratings, release

| Run | Command | Time | Result |
|---|---|---|---|
| fcstd probe | freecadcmd tests/probes/probe_step8_fcstd.py | 825 s | 34 parts, 34 FCStd, 266 instances, 0 with xor > 1e-5; proxies 77 + 90 Part::Feature, xor 0.0 |
| parts probe | freecadcmd tests/probes/probe_step8_parts.py | 1151 s | 266 instances; vs previous: 10 volumes, 2 bboxes, 6 print_bbox, 68 min_dist records changed |
| sweep | probe_step8_sweep.py | 1958 s | SWEEP_OK 571 pairs, 6 overlap pairs, 368 overlap pairs measured; identical to the previous file (571 and 6) |
| overlap | probe_step8_overlap.py | 462 s | 266 built instances, 200 Quinn solids, 2872 pairs measured, 1225 records, 270 distinct built-Quinn pairs (was 270); 87 volumes moved: collet to core_750 12, collet to collet 15, column to foot_plate / frame_upper / loadcell_clamp(_low) 60 (column true-arc regeneration); 0 added, 0 removed |

(The four probes ran in parallel, so the times are loaded times.)

- Print plan (`freecadcmd build_parts/print_plan.py` 15 s, PRINT_GEOM_OK 37; `python build_parts/print_plan.py`): total 297.6 h to 297.0 h; collet group 64.7 h to 64.1 h (solid 5297.7 to 5248.2 cm3, extruded 1280.2 to 1268.1 cm3); solid total 17412.7 to 17363.2 cm3; extruded total 5447.8 to 5435.7 cm3; one collet size 242.1 h unchanged; every other group unchanged. Margin to the 300 h cap 2.4 h to 3.0 h.
- Printed share (release table): 37 of 73 shop-made = 50.7 %, 37 of 96 all pieces = 38.5 %, part types 10 of 24 = 41.7 %. Unchanged.
- Ratings (`python build_parts/step8_ratings.py`): rerun because the collet geometry moved; 0 differences against the previous file.
- Release: `python release/gen_release.py` GEN_OK (hands 110.4 h unchanged). Changed tables: basement_hours.md (printer 297.6 to 297.0 h), bom.md (collet 64.7 to 64.1 h), print_list.md (collet 0.946 to 0.937 kg-row values and 64.7 to 64.1 h, plan total, margin 2.4 to 3.0 h, link_socket bed footprint 110.0 x 120.3 to 50.0 x 110.0). `python release/release_check.py`: 0 failures in 7 families, 31 built parts read.

## Task 4: stale text

- tower.py: docstring "300.0 tall (skirt 18.5 + body 281.50)" to "299.0 tall (skirt 17.5 + body 281.50, tower.height_total)"; feature text "U skirt 18.5 deep, walls 14" now "%.1f" from `d["sk"]`, `d["sw"]` (reads 17.5, 14.0). tower.json regenerated, instances identical (volumes unchanged).
- anchor_block features (lift_stack.export): from `dims()`: block z_S 1118.99 to 1141.99 (was 1123.99 to 1146.99); carrier taps z_S 1123.99 / 1136.99 (was 1128.99 / 1141.99). anchor_block.json regenerated, instances identical. (`STEP8_PARTS=tower,link,lift_stack` also rewrote the other lift_stack parts; all instance records identical.)
- Tower lap insert D6.4: a source exists. params carries the same M5 heat-set insert bore at `link.socket_bolts[2]` and `printed.bracket_insert_hole` (6.4), and research/quinn/cr_scratch/step12.5_buildability.md (M5 heat-set insert row, D6.4 bore) names the tower as a user. Added `tower.lap_insert_hole` 6.4 mm, ASSUMED, with that source. tower.py (`d["lapins"]`) and pd_tower.py read it. Tower FCStd rebuilt (22.8 s, 348.7 KB, no preflight divergence); FP rows green.
- link_socket print_placement: was an empty list (identity) for all six, so the print bbox carried the position azimuth (98.3 x 120.3 x 45 at 210 and 330). Now `[[[0, 0, 1], -az]]` per instance (as top_bracket), print_bbox 50 x 110 x 45 for all six; geometry untouched. release/gen_release.py text for the link_socket row updated to match.
- loadcell_seat upper clamp bolt, 1 mm blind: not intended by the source text. The text (params clamp_bolt_s source and the part feature text) calls for the M8 clamp bolts through the seat leg, and the b2a reading is that only the lower bolt (z_S 984.99) passes through the leg; the upper (z_S 1044.99) is at shelf height. The tool runs t 29 to 51 (leg flank |t| 30 to 50 plus the 1.0 mm tool overshoot), and the shelf's outboard block starts at t 49.5, so at the shelf the overshoot ends 1.0 mm inside material. It comes from the tool overshoot, not from a drawing value. Geometry not changed; no params key covers it. Open for Sean: keep, or end the tool at t 50 (a feature change in build_seat and pd_loadcell_seat).
- report_assumptions.md regenerated with `bom_tools.gen_assumptions_md`: counts DECLARED 140 to 141, ASSUMED 397 to 398, total 783 to 785; two new rows plus seven source texts brought current (tower.skirt, tower.wing, jackscrew.length, collar.od, access.* x3, upper.metal_stop).

## Task 5: full suite

Total tests 5289 (parity file 2501 includes the 3 new). A single `pytest tests` run was started first; test_assembly alone ran over 30 min, so the folder was run as parallel file groups (same tests, same venv) and the results added:

| Group | Result |
|---|---|
| params_bom, release_check, step8_parts, step8_overlap, step8_fcstd_parity, step8_assembly_fcstd (final run) | 4764 passed |
| test_collet_family, test_collet_rule | 115 passed, 22 failed |
| test_thread_clamp, test_step6_parts | 70 passed, 8 failed |
| test_step7_assembly, test_step7_fix_controls, test_exports, test_freecad_finder, test_probe_import | 123 passed, 33 failed |
| test_assembly | 134 passed, 20 failed |
| Total | 5206 passed, 83 failed |

Fixed (stale data or literal changed by the landed state):
- test_params_bom P7 x3, P10, P7 keys (5 + 1): report_assumptions.md regenerated for the two new keys; test_collet_rule path literals no longer look like params keys.
- release_check C1_bom and test_step8_overlap OV3: both read every `output/step8/*.step`; the assembly STEP the assemble script writes there is not a part design. Both now skip `jig_assembly`.
- test_release_check hours_over_cap: pinned "305.9" = old plan total 297.6 with the tower row at 50 h; the total is now 297.0. The expected text is computed from results/step8_print_time.json.
- test_step8_assembly_fcstd C-11 wingnut (link bbox z 241.95 vs JSON 246.139): the assembly probe used the plain BoundBox, which includes the thread BSpline control points (4.189 mm). The probe now uses `optimalBoundingBox(False, False)`, the same measure as step8_lib.export_part. Tolerance 0.01 unchanged.
- test_step8_assembly_fcstd F-09 motor_keepout: PROXIES listed motor_keepout, a Body since B3b. Removed from the tuple in the test and in step8_assemble.py. Assembly tests 2 failed to 1659 passed.
- test_collet_family C11 x7: the Step 5 result JSONs (parts_cache/collet_*_result.json, Nov 24) held the chamfer of an older rule. Regenerated with `freecadcmd build_parts/collet_family.py` (7 sizes, 95 s each) and `CJ_D="97.0,93.7"` (off-grid), then `freecadcmd tests/probes/probe_collet.py` (842 s). C11 now passes. The regeneration exposed nine tests that read the old data as green and now fail (C4, C5 x7, C9b): the Step 5 generator now cuts 6 slits where the test expects 12 ("slit count 6 vs 12", ray across a slit finds no void), and its own C5 check prints CHECK_FAIL for every size. This is the Step 5 `build_collet` under the current params and FreeCAD 1.1.4, not the Step 8 collet. The old result and probe JSONs are in scratch `before/parts_cache` and `before/probes`; the old FCStd files in parts_cache were overwritten (restore from the repository if the old data is wanted). Net in this file: 20 failed before, 22 after.

Left red (cause, none introduced by this run's geometry):
- test_collet_family 22: C2 volume x7 ("slits alternating" volume 42578 against 27403 expected: half the slits), C4, C5 x7, C9a, C9b, C10b x2, C2 control, C_rule arithmetic, C13 caddy (112.0 vs the params height). Step 5 generator as above.
- test_assembly 20: 17 are "ABSENT FEATURE: pose measure ..." (results/probes/pose_*.json, Nov 24, Step 7 jig model, no such measures); A3a x3 and A3b / A2b are in that group; P6b frame 644 x 608 against icd.footprint 952 x 704 (the star frame was retired at 8.6.2).
- test_step7_assembly G1 frame_footprint_y (608 against 704) and test_step7_fix_controls P6b (644 against 952): same retired frame. common_guard.json older than probe_common_guard.py.
- test_exports 30: MISSING output/step/*.step, output/stl/*.stl, independent/x1_remeasure.py, results/rebuild_record.json. Step 5 to 6 export artifacts are not in the repository (output/ holds step8 only).
- test_thread_clamp 4: T2 receiver thread crest 149.58 against 178.50 (thread dimensions changed since Step 3), T9 short_register stop 1.826 against 1.762, T7 `common.holding_torque` does not exist (T2/T3 control thresholds follow T2).
- test_step6_parts 4: NT4/NT5 glyph span 9.04 against nut.arrow_length 7.4, ST1 stop pad face at stop.height_z absent (no such face in the Step 6 stop).
Fixing these needs the Step 3 to 7 generators and probes brought to the Step 8 design (or the tests retired); not done.

## Task 6: assembly

- `freecadcmd build_parts/step8_assemble.py --pass --allow-missing`: STEP8_ASM_OK 266 links of 266 instances, 0 missing, poses load 125.00, start 0.00, capture_end -500.00, park 130.16, top_stop 135.16. Full-run time 34.6 s (36 s wall). Written: output/step8/jig_assembly.FCStd (83.6 KB), output/step8/jig_assembly.step (10.9 MB, 266 links), results/step8_assembly_ledger.json (256 KB).
- Probe `freecadcmd tests/probes/probe_step8_assembly.py`: 38.8 s (rerun after the bbox fix 66 s under load), results/probes/step8_assembly.json.
- Render `STEP8_ASM_MODE=render STEP8_ASM_RENDER_DIR=<scratch>/renders freecadcmd build_parts/step8_assemble.py`: STEP8_ASM_RENDER_OK 20 PNG, 923 s wall while four pytest groups ran on the machine (the unloaded time is not measured). PNGs: D:/Unleashed Robotics/_scratch/cutjig/m875_w7_consolidate/renders/.
- tests/test_step8_assembly_fcstd.py: 1659 passed after the two fixes above (first run 2 failed, 1657 passed, 5.9 s).

## Files changed

Code: params.yaml; build_parts/collet_family.py, step8pd.py, pd_fastener_heads.py (new), pd_fastener_heads_mov.py (new), tower.py, pd_tower.py, lift_stack.py, link.py, step8_assemble.py; release/gen_release.py, release/release_check.py.
Tests: tests/test_step8_fcstd_parity.py, tests/probes/make_step8_fcstd_controls.py, tests/probes/probe_step8_assembly.py, tests/test_step8_assembly_fcstd.py, tests/test_collet_rule.py, tests/test_release_check.py, tests/test_step8_overlap.py.
Generated: report_assumptions.md; release/basement_hours.md, bom.md, print_list.md; results/probes/step8_fcstd.json, step8_parts.json, step8_sweep.json, step8_overlap.json, step8_assembly.json, collet_*.json; results/step8_print_geom.json, step8_print_time.json, step8_assembly_ledger.json; output/step8 STEP files (collet, fastener_heads, fastener_heads_mov, tower, link_pipe, link_socket and the lift_stack parts) and jig_assembly.FCStd/.step; parts_cache/step8 JSON of the same parts; parts_cache/step8/fastener_heads.FCStd, fastener_heads_mov.FCStd, tower.FCStd; parts_cache/collet_* (Step 5 regeneration).
