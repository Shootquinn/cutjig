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
