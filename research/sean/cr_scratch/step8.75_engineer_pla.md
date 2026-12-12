# Step 8.75 Engineer: Sean-side printed parts CF-PC to PLA (DN 63 (ab))

Verdict: all 12 Sean-side printed part types are Prusament PLA. No CF-PC part stays on Sean's side. No geometry changed, no fix needed.

## Material keys (`params.yaml`, new `printed_pla` block after `printed`)
Source: Prusament PLA technical datasheet v1.1, 27-07-2022, https://www.prusa3d.com/file/808277/prusament-pla-technical-data-sheet.pdf

| Key | Value | Sheet row | Status |
|---|---|---|---|
| E_xy | 2300 MPa | Tensile Modulus, Horizontal 2.3 +- 0.1 GPa, ISO 527-1 | DECLARED |
| E_z | 1300.4 MPa | no Z modulus on the sheet; E_xy x 1470 / 2600 (CF-PC Z/XY ratio 0.565) | ASSUMED |
| yield_xy | 51 MPa | Tensile Yield Strength, Horizontal 51 +- 3 | DECLARED |
| yield_z | 17 MPa | Interlayer Adhesion 17 +- 3 (the sheet's across-layer strength; the CF-PC ratio would give 22.7) | DECLARED |
| density | 1240 kg/m3 | Density 1.24 g/cm3, ISO 1183 | DECLARED |
| hdt | 55 C | HDT (1.80 MPa) 55 C, ISO 75 | DECLARED |
| creep_factor, load_duration_factor | 1.0 | Sean, DN 63 (aa): no long-term creep factor | DECLARED |
| material_grade | Prusament PLA | | DECLARED |
| k_rot_* (5) | 0.961 x the CF-PC values | CF-PC derivation at E 1300.4 and factor 1.0 (with `expr`) | DERIVED |

HDT margin: 55 C against design temperature 30 C = 25 C.
The v1.0 (2018) sheet on the Shopify CDN has an unreadable font; v1.1 from prusa3d.com is the source.
CF-PC `printed.*` keys unchanged (Quinn's gears). `top_bracket.k_blades` 7423.86 to 7136.00 N/mm and `guide.stiffness_ring_frame` 0.1738 to 0.1735 N/um (requirement 0.143, met) now read `printed_pla`. Form and source texts of the Sean-side printed keys say PLA.

## Ratings (old SF, new SF; `results/step8_ratings.json`)
| Rating | Old SF | New SF |
|---|---|---|
| stand_path_n5 | 3.82 | 3.247 |
| core_axial_n5 | 4.59 | 4.59 |
| saddle_hold_x | 2.057 | 2.331 |
| saddle_hold_y | 2.568 | 2.91 |
| saddle_torque | 51.437 | 58.295 |
| descent_pad_post_arm | 4.689 | 4.689 |
| descent_cleat_joint | 2.312 | 2.312 |
| column_foot | 2.072 | 2.337 |
| foot_saddle_a | 2.072 | 2.337 |
| top_guide_stall_up | 4.252 | 4.518 |
| tower_stall_up | 5.462 | 5.804 |
| loadcell_seat_clamp | 9.437 | 9.437 |
| bottom_bracket_one_block | 5.128 | 5.128 |
| link_pvc_buckling | 3.239 | 3.239 |
| tie_segment_lap | 4.168 | 5.904 |
| t_frame_tipping | 3.874 | 3.874 |
| collet_stack_L112 | 6.51 | 7.38 |
| capture_lift_motor | 1.183 | 1.183 |
| jackscrew_bar_buckling | 9.084 | 9.084 |
| jackscrew_bar_critical_speed | 5.15 | 5.15 |
No row fell under `rating.sf_min` 2.0. Rows that moved: the creep factor 0.8 is gone (up) and PLA yield differs from CF-PC (xy 51 against 45, z 17 against 20; stand_path_n5 falls 3.82 to 3.247 on the lower Z yield). Lowest rated SF 2.331 (saddle_hold_x). Named exception `capture_lift_motor` 1.183 unchanged (not a printed-material row).

## Print hours
`build_parts/print_plan.py` rerun: total 298.3 h (cap 300), identical to before. Perimeters, infill, solid zones and the 20 cm3/h rate are material-independent in the model and stay as they were.

## Release
Filament: 7.37 kg at 1240 kg/m3; BOM line `Prusament PLA, 1000 g spool` x 8 + 1 spare (was 10 x 800 g PC Blend). Spool size source: https://www.prusa3d.com/product/prusament-pla-prusa-orange-1kg/. Printed rows in `release/bom.md` read Prusament PLA; `release/print_list.md` names the PLA mass at 1240 kg/m3.
`release_check.py`: 0 failures only with Quinn's `top_ring_*` parts out of `parts_cache/step8` and `output/step8` (they were hidden during the run and put back). With them present it reports 7 failures (C1, C3, C6 for top_ring_bridge, top_ring_tower, top_ring_check). The same 7 fail on HEAD before any change here.

## TDD
`tests/test_step8_pla.py` (11 tests): 10 fail on HEAD, 1 invariant (CF-PC keys stay). Plan rows Y-30, R-20, K-22 added; K-15, R-19 and the pinned-values row updated; `tests/plan_lint.py` 0 problems. DN 63 (ab) written to `research/sean/gameplan.md`.

## Files changed
params.yaml; build_parts: step8_ratings.py, step8lib.py (placeholder 1240), step8_build.py, frame_t.py, link.py, ring_brackets.py, receiver.py, stand_saddle.py, tie_ring.py, tower.py, print_plan.py, pd_bottom_bracket.py, pd_link_socket.py, pd_saddle_bar.py, pd_stand_receiver.py, pd_stand_saddle.py, pd_tie_segment.py, pd_top_bracket.py, pd_tower.py (make and docstring text); parts_cache/step8/*.json (make text, 12 files); results/step8_ratings.json; release/gen_release.py, release_check.py, bom.md, print_list.md; report_assumptions.md; tests/test_step8_pla.py (new), test_step8_saddle.py, test_step8_parts.py, release_rows_lib.py, probes/probe_step8_parts.py; research/sean/jig_test_plan.md, gameplan.md.

## Gate
The gate command: 5534 passed, 107 failed (HEAD copy: 105 failed, 5525 passed). Every failure on HEAD is also red here: the P22 pair, F16, and 100 failures on Quinn's `top_ring_*` parts (FP7 to FP12, C1, C3, C6, F09, AO1, SY3). Two new reds appeared and were handled:
- `test_bad_red[K15-9-spools]`: the control planted 9 spools, which hold 9 kg at the new 1 kg size; control now plants 7 spools (`tests/test_release_rows.py`). Passes.
- `test_OV3_probe_not_stale`: moving Quinn's `top_ring_*` STEP files out and back for the release regen gave them new modification times, so `results/probes/step8_overlap.json` reads older. Rerunning the probe makes OV3 pass and OV1 fail on `top_ring_tower_X` (a Quinn-part overlap); the rerun was reverted, so OV3 stays red until Sean or Quinn decides on the top ring. A fresh checkout has equal times and passes OV3.
`results/p2_counts.json` was rewritten by the P2 test (jig-scope leaf counts, +14).
