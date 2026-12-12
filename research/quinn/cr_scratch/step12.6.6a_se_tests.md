# Step 12.6.6a: `-m s6a` tests, red baseline (Software Engineer, 2026-12-11)

Source: gameplan 12.6.6a entry (Tests bullet), current-step line (B2 option A, layout a00f888 accepted, B3 no merge, outer barrel top z_F -138.0, C0 M6 x 1, 12 holes), layout record `step12.6.6a_engineer_layout.md`.

## Files

| File | Content |
|---|---|
| `tests/test_topend.py` | TE-6A1 to TE-6A8 (`@te6a`: discriminator, green_at_6, `s6a`), 9 controls (`@inv6a`), fixture `shape6a`; TE-K1 to TE-K5 and their 9 ctrl_ controls removed (helpers kept, not collected) |
| `conftest.py` | marker `s6a` registered |
| `tests/probes/topend_6a_spec.json` | declared inputs: changed and merged ids, CF-PC list, C0 radii, thread counts, C1 / C2 numbers, insertion list, 17 neighbour pairs |
| `tests/probes/probe_topend_6a.py` | probe → `results/probes/topend_6a.json`, sentinel TOPEND_6A_OK (TOPEND_6A_MISSING while a changed part has no FCStd); stage lines TOPEND6A_STAGE; booleans and distances in the P4f guarded worker |
| `tests/probes/make_topend6a_controls.py` | planted shapes through the probe functions, sentinel TOPEND6A_CONTROLS_OK, run silent by the fixture |

## Tests

| Id | Checks | Reads |
|---|---|---|
| TE-6A1 | te_psru_housing and te_backcap have records; te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in, te_dowel_ring_pin, te_backcap_cup, te_backcap_plate, te_dowel_barrel have none; same in bom.md and print_list.md (Cache part) | records; release/topend tables, the generator dry run until 12.6.7 |
| TE-6A2 | record material CF-PC on te_drill_flange, te_iris_bevel, te_psru_housing, pinions, planets, sun shaft, support box; PLA on every other printed part; print_list Material agrees | records, print_list |
| TE-6A3 | each changed part: solids 1, valid, extents ≤ 360 (record and probe) | records, probe |
| TE-6A4 | threaded holes per C0 (rmin 2.46662, rmaj 3.05968, tol 0.02): housing 6, back cap 24 (C1 12 + flange joint 12), spider_out 6, drill flange 0 | probe `thread_holes`: rmin core strips grouped by axis, rmax = farthest edge point of the hole faces |
| TE-6A5 | 12 C1 holes at z_F -207.93; tip r = spot face r − 16 (M6 x 16); tip − 73.025 within [−0.3, 0] | probe `spot_face_r` |
| TE-6A6 | 6 C2 heads; envelope (bear r 69.85, dk 10.5, k 3.3, swept 360 deg) to te_backcap, te_psru_housing, te_ptfe_washer_bottom, outer barrel and PTFE sleeve stand-ins ≥ te_join.min_gap_moving (7.0), common ≤ 0.01 | probe `head_envelope` |
| TE-6A7 | layout B2 loading order (6 top-end steps): each group moves down its axis from clear of the placed set in 2 mm steps; no common > 0.01 with a placed part; meshes_with pairs skipped (helical engagement; C3 mesh check at the final pose) | probe `insertion_step` |
| TE-6A8 | 17 declared neighbours: 13 top-end pairs (contact: common ≤ 0.01; clear: least ≥ min gap) and 4 Sean pairs at start in jig_with_topend.FCStd (cup vs drill_ring and the 3 link_socket tops, ≥ te_join.min_gap_moving, cup turned in 24 steps); no all-pairs sweep | probe `neighbour_row` |

## Controls (red first)

`red_first_controls.log`: 9 failed (NameError, te_6a functions absent), then green after the functions went in.

| Control | Fires on |
|---|---|
| TE-6A1 | old record left, new record missing, retired id in print_list, tables absent |
| TE-6A2 | housing PLA, back cap PETG, print_list material PETG |
| TE-6A3 | 2 solids, invalid, 361 mm extent, probe 3 solids, probe absent |
| TE-6A4 | 23 of 24 holes; rmax at rmin |
| TE-6A4 shapes | planted M6 x 1 found at rmin 2.4666 / rmax 3.0597 (21 strips); core without groove rmax 2.4666; plain D6.6 hole: none |
| TE-6A5 | tip +0.2 and −0.4; 11 holes; shape: counterbore floor at 90.0 picked over the outer face, plain block none |
| TE-6A6 | gap 6.9; stand-in not measured; shape: envelope r_out 73.338, ring gap 7.05 and 5.0 measured |
| TE-6A7 | housing hits carrier at 12 mm; step not run; shape: aligned peg clear, peg 2.5 off axis collides, meshing pair skipped |
| TE-6A8 | planted 0.2 overlap, least 0.1, pair not measured; shape: line-to-line 0, 0.2 push 20 mm3, lobe 35.8 fixed vs 3.0 turned |

FreeCAD: `make_topend6a_controls.py` only, silent (0.8 s per build).

## Red baseline (`red_baseline_s6a.log`)

`-m s6a`: 8 failed, 9 passed.

| Test | Red reason |
|---|---|
| TE-6A1 | 28: te_psru_housing, te_backcap have no record; 8 old records present; bom / print_list dry run lists the old ids |
| TE-6A2 | 28: every PETG printed part (PLA or CF-PC required) |
| TE-6A3 | no te_psru_housing / te_backcap record; probe absent |
| TE-6A4 to TE-6A8 | results/probes/topend_6a.json absent (probe runs after the build) |

## Outside s6a, seen in the same session

`-m "s4 or s5"`: 3 red, none from this change. TE-B4 and its control (Sean's FP-7 now reads a `shells` field that topend_fcstd.json from 12.6.5 does not carry) and TE-B11 (`build_parts/pd_te_backcap.py`, the Engineer's new builder in progress, has no preflight_check). Owners: TE-B4, the Software Engineer with Sean's FP-7 change (probe rerun after the build); TE-B11, the Engineer.

## 12.6.6a step 1: TE-6A2 fix

- Cause: `records()` (tests/test_topend.py) globbed every `parts_cache/topend/*.json`, so `te_backcap.build_log.json` and `te_drill_flange.build_log.json` (PartBuild stage lists) entered as part records; `te_6a2` called `.get` on a list. `tests/probes/probe_topend_clash.py records()` had the same defect.
- Fix: both readers skip stems containing a dot (part records only).
- Counts: `-m s6a -k 6A2` 1 passed (control), 1 failed (real data). s6a controls 9/9 pass. Full `-m s6a`: 9 passed, 8 failed (6A1 to 6A8, data and probe pending).
- Real-data finding, TE-6A2 (27 errors): every printed record and print_list row reads PETG. CF-PC required: te_planet_in, te_planet_out, te_sun_shaft, te_support_box. PLA required: te_carrier_out_top, te_iris_flange, te_ring_spacer_lower, te_ring_spacer_mid, te_spider_out, plus retiring te_backcap_cup/plate, te_ring_in/out, te_spider_in (clear when the params Engineer removes them). Owner: the Engineer (params material fields, bom/print_list regen).

## 12.6.6a code hits

| Item | Change | Result |
|---|---|---|
| 1 `build_parts/te_assemble.py` read_records | Skips stems containing a dot (`*.build_log.json`), same filter as tests/test_topend.py records(). The part list is the glob of parts_cache/topend, so it now matches the 29 live records: te_backcap, te_drill_flange, te_spider_out, te_psru_housing in; no retired record exists. No hardcoded part ids in te_assemble (PROXIES clean). te_ring_out.FCStd / te_ring_in.FCStd have no .json and are not loaded. | Control `test_ctrl_te_assemble_reads_part_records_only` (s6a): red on HEAD te_assemble (build_log entered), green after. |
| 2 `tests/probes/probe_topend.py` | Records reader skips build logs; `stack` ids now te_backcap, te_psru_housing; PSRU `ring_axis` read from te_psru_housing by axis_xy (both rings are in the housing). `tests/test_topend.py`: STACK and te_m6 rewritten: te_backcap z [te_backcap.skirt_bot_z, 0], te_psru_housing bottom on te_backcap.floor_z[1]; syn te_backcap gets skirt_bot_z, floor_z. | `test_ctrl_TE_M6_plate_13_fires`: red against the old te_m6 (stack extent 217.0 vs te_backcap.length 128.5), green after; fires on housing 1 mm off the floor, skirt 1 mm short, retired member. TE-M4/M6 real data need a probe_topend rerun. |
| 2 `tests/probes/probe_topend_6a.py` | Same build-log filter on its records reader (no retired ids in it). | Not run (per order). |
| 3 `release/topend/gen_topend_release.py` | records() build-log filter; fasteners: 12 M6 x 40 flange bolts and 24 nuts out; ISO 7380 M6 button heads in: 12 x 16 te_flange.joint, 12 x 16 te_backcap.c1, 6 x 16 te_psru.housing_screw, 6 x 12 te_psru.spigot_screw (lengths DECLARED from the layout, constant M6_BUTTON); M6 nuts 12 (box only). Drilling: barrel-dowel row replaced by outer_barrel C1 holes (12 x D6.4, z_F -207.93, D4.2 pilot through the DRILL GUIDE template) and inner_barrel C2 holes (6 x D6.6, z_F -124.0). Assembly A rewritten to the layout B2 loading order (barrels, floor PTFE, output stage with sun, C2 screws, housing + 6 screws, input stage, aft PTFE, flange lid + 12 screws); 24 steps to 19. Basement ops: dowel drilling out, C1 and C2 drilling in. PTFE disc text read from te_backcap.ptfe_*_d. | `--dry-run` GEN_TOPEND_OK, records 29 of 30, 123.51 h; release/topend/_dryrun regenerated. No retired id in any cache-part column. |
| 4 `tests/probes/probe_topend_clash.py` 21, 396 | "fingerprints" / "fingerprint" reworded to "hashes" / "input hash" (docstrings only). | test_params_bom 213 passed. |
| 5 Sean's gen_release.py KeyError 'top_ring_bridge' | Cause: release_check.built_parts() globs all parts_cache/step8/*.json; our top_ring_bridge and top_ring_tower records (module build_parts/pd_top_ring.py, material printed) enter his print list, and results/step8_print_time.json (written by his build_parts/print_plan.py PLAN) has no group for them; the next stop would be ORIENT[stem] (gen_release.py 120), also his file. No full fix on our side without moving the records out of parts_cache/step8 (off-limits this pass). Our generator now drops pd_top_ring records from RC.built_parts in-process before importing gen_release, so our release runs. | Sean's one-line fix (gen_release.py line ~108): `if m.get("material") != "printed" or m.get("module") == "build_parts/pd_top_ring.py": continue`. Full integration instead: print_plan.py PLAN groups and ORIENT entries for top_ring_bridge, top_ring_tower. |
| 6 te_geo_backcap.py | Live callers of the cup/plate/spacer builders: only the retired builders pd_te_backcap_cup.py, pd_te_backcap_plate.py, pd_te_ring_spacer_lower.py, pd_te_ring_spacer_mid.py, and te_geometry.backcap() (no caller). te_geometry.write_samples() reads geometry_samples_backcap.json from disk, does not call it. tests/test_topend.py reads no backcap samples. | Nothing live. |

Open for others:
- params: te_backcap.bolt_n, dowel_barrel_d/z/hole_depth, te_fast.flange_bolt_l are now unused by the generator; te_fast.box_nut_count 24 ("12 box + 12 flange") is stale (12). te_backcap.ptfe_bottom_d still 152.6 / 168 (layout C2: 162 / 184); the cut text follows params. M6 button lengths have no params key. (params Engineer)
- release/topend/_dryrun/renders.md lists retired-part PNGs in output/topend/renders (b2_te_dowel_barrel, b2_te_dowel_ring_pin, c1_te_backcap_cup, c1_te_ring_spacer_lower/mid). (Engineer, output/)
- tests/test_topend.py still names retired ids in 12.6.4/12.6.5 tables (PARTS list line 74, feature map line 86, TE-M expectations, STEP_INVARIANT_PARTS te_ring_in/out, RESUME_PARTS te_dowel_barrel/te_backcap_plate); outside s2/s6a, untouched.

Tests (silent): `tests/test_params_bom.py` 213 passed. `tests/test_topend.py -m "s2 or s6a"` 28 passed, 6 failed: TE-6A3 to TE-6A8, results/probes/topend_6a.json absent (probe after the rebuilds). TE-6A1, TE-6A2 green.
