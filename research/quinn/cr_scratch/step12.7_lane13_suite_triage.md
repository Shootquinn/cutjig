# Step 12.7 lane 13: full-suite triage (Engineer, 2026-12-13)

Runs: `python -m pytest tests -n 12` with FreeCAD blocked (a pytest plugin makes `common.freecadcmd_path()` raise in both module objects, `build_parts.common` and the top-level `common` that test_collet_rule imports). No FreeCAD ran, no commits, no clash sweep. Top-end files untouched.

## Counts

| File | Before | After | Note |
|---|---|---|---|
| test_step8_fcstd_parity.py | 572 F | 516 F | 486 stale probe (FreeCAD queue Q1), 30 controls built under freecadcmd at test time (Q2); FP-9 rows gone |
| test_exports.py | 30 F | retired | |
| test_collet_family.py | 20 F | 0 | |
| test_freecad_finder.py | 10 F | 0 | |
| test_plan_keys.py | 8 F | retired | |
| test_topend.py | 7 F + 12 E | 5 F + 12 E | TE-P1 fixed by a params status; rest after lane 10; 12 E need FreeCAD at test time |
| test_thread_clamp.py | 4 F | 0 | |
| test_step8_assembly_overlap.py | 2 F | retired | |
| test_step7_fix_controls.py | 2 F | retired | |
| test_step8_symmetry.py | 1 F | retired | |
| test_step8_overlap.py | 1 F | retired | |
| test_process_repo.py | 1 F | 0 | |
| test_plan_lint.py | 1 F | 0 | |
| test_collet_rule.py | 28 E | 28 E | FreeCAD at test time (probe on output/step8/collet.step); passed in lane 12's run |
| **Total** | **659 F, 40 E, 1704 passed** | **521 F, 40 E, 1416 passed, 14 skipped** | |

Lane 12's 624 (FreeCAD available) = this run's 659 less the 35 parity controls that build under FreeCAD.

`python release/release_check.py`: 0 failures in 0 of 7 families (30 built parts). `python tests/plan_lint.py`: 169 rows, 0 problems.

## (a) Retired (git mv to tests/superseded/, or cut from a live file)

Whole files:
- test_exports.py: Step 4/10 exports of the five Step 3 parts (receiver, holder, nut, washer, footring), Step 5 collets and X1 re-measure; Step 10 superseded 2026-12-11; jig_test_plan id map RETIRE for 44 of 47 ids (T-151 to T-153).
- test_step7_fix_controls.py: Step 7 pose probes of the receiver-plate base (spigot hole, plate key stop pin, 644 footprint, WS4 guard, probe_poses guard); seat plate deleted DN 28; test_step7_assembly already retired; id map T-050.
- test_step8_overlap.py: overlap and sweep against Quinn's 12.2 layout solids, OV-2 load-cell carrier pairs; load cells removed 2026-12-13, all-pairs sweeps cancelled (memory no-clash-sweeps, Detail 12.7 check budget).
- test_step8_assembly_overlap.py: all-pairs Shape.common over every assembly link (probe holds 279 links of the pre-12.7 assembly, records hold 102); same rulings.
- test_step8_symmetry.py: leg-copy probe of the pre-12.7 assembly; SY-2 descent pads, SY-4 seat/carrier/arm sign tables, all retired parts.
- test_plan_keys.py: 8.75 cold-read answer keys (O-24, O-25, T-09, T-11) pinned to Sean's 8.7 release (3 x 1540 columns, numbered day plan, wood blocks at 210/250/330, lockout L1); the lane 9 12.7 release replaced those tables.

Cut from live files:
- test_thread_clamp.py: T1a, T1b, T1c, T2, T3, T2/T3 control, T9 probe, T9 register (thread.json / thread_mesh.json / tilt.json of the Step 3 receiver, nut, holder; id map T-155 RETIRE); T7 holding torque (Step 8 holding-torque check, superseded 2026-12-11).
- test_collet_family.py: C2 per size and the C2 reference control and C10b (L 32 build, id map T-147); C13 caddy (T-148); C11 (rule chamfer without the DN 63 (p) top-wall floor, on the L 32 result JSON; built collets held by test_collet_rule CR-1 to CR-5).
- test_process_repo.py: F-16 case and control (Sean's 8.75 Manager close READY gate; Detail 12.7 ownership: nothing waits on Sean, the check budget replaces the 8.75 loop).
- test_step8_fcstd_parity.py: FP-9 case and the 5 planted FP-9 xor controls (Detail 12.7 check budget: "No FP-9, STEP parity, ... xor checks"); the zero control keeps its FP-10/11 and preflight asserts.

## (b) Regenerated

None. Every stale artifact in the red set is a freecadcmd probe.

## (c) Record fixed

- params.yaml `jig2.cage.nut_dims` status MEASURED to DECLARED (listing-drawing value; validate_params accepts MEASURED only on te_ keys). Clears TE-P1 and its control. Value unchanged, no slice affected.
- research/sean/jig_test_plan.md: 227 paths `tests/test_X.py` to `tests/superseded/test_X.py` for the 15 retired suites (the 2026-12-13 cleanup's 9 plus this lane's 6); rows F-16 and F-22 name their retired cases. Clears test_plan_lint F-19.

## (d) Test fixed

- test_freecad_finder.py: `common._FC_CANDIDATES` expands the real %LOCALAPPDATA% at import, so the real FreeCAD 1.1 under LOCALAPPDATA/Programs answered every fake-tree case (F1, F3 x 8, F5). The `tree` fixture and F3_every_root_scanned point the candidates under tmp_path.
- test_collet_family.py C rule arithmetic: chamfer table from jig_test_plan G-27 (DN 63 (m), L 112: 10.50, 10.403, 9.153, 7.903, 6.653, 5.403, 4.153), caddy line dropped (T-148); id map T-150 REWRITE.
- test_collet_family.py C9a control: planted relief hole 4.0 to 1.5 mm (4 mm reads 0.00436 at slit_length 105, under the 0.01 allowable); id map T-150.
- tests/probes/probe_step8_fcstd.py: `STEP8_FCSTD_NO_STEP=1` skips the STEP load and xor. Unset, the probe is unchanged (TE-B10 reads the xor from the topend run).

## Top-end failures for after lane 10 (not touched)

- TE-B9: te_spider_in volume +1.43 %, te_sun_bushing_upper volume -70 % and bbox (records not rewritten after lane 8's rebuild).
- TE-B12: probe older than te_spider_in, te_sun_bushing_upper, te_thrust_washer FCStd.
- TE-B11: 84 slice divergences (te_box.coupling_bores_drill/iris, te_box.n23_shaft) on the bushing and box parts.
- TE-A5: te_sun_bushing_upper link bbox off the record by 5.637.
- TE-L3: te_thrust_washer in neither print_list nor cut_list (PTFE, cut part).
- 12 ctrl_ errors: build under freecadcmd at test time.

## FreeCAD queue (after lane 10, one at a time)

| # | Run | Clears | Budget |
|---|---|---|---|
| Q1 | `STEP8_FCSTD_NO_STEP=1 freecadcmd tests/probes/probe_step8_fcstd.py` (read-only, all 30 parts_cache/step8 records) | 486 parity cases: FP-1/FP-2 on the 10 new 12.7 parts (cage_block, cage_bracket, frame_bracket, lift_nut, motor_bracket, rail_stop, screw_support, top_bar, top_gusset, vwheel), FP-8, FP-3 to FP-7, FP-10 to FP-12 on rebuilt parts | open docs + per-feature half-space booleans; no STEP xor. Any FP-5/6/7/10/11/12 left after it is a builder defect for that part |
| Q2 | the full pytest with FreeCAD available | 30 parity controls (make_step8_fcstd_controls.py), 28 test_collet_rule meas, 12 test_topend ctrl_ | the suite's own freecadcmd calls |
| Q3 | lane 12 R-1 step8_heads.py (M6 x 25 at z 420, DIN 705 collars, DIN 988 shims), then Q1 again | fastener_heads record back in the live set | build |
| Q4 | collet family regen, build_parts/collet_family.py x 9 + probe_collet (gameplan line 1214: later, not blocking) | the Step 5 parts_cache/collet_*.FCStd still carry the L 32 build; the passing C1 to C14 cases read those | build |

If Q1 finds no builder defect, the suite after Q1 and Q2 holds the 5 top-end reds (lane 10's closeout) and nothing else.

## Notes

- test_thread_clamp F4 still asserts `drill.kerf_standoff` status ASSUMED (lane 12's open item).
- The 12.7 release carries no lockout line (old plan Q6); release_check REQUIRED_PHRASES has "power loss" only.
