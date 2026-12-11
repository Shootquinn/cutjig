# Step 12.6.5 Phase A: Software Engineer probe sequence

The Software Engineer, 2026-12-10. Order and stop rules: `step12.6.5_manager_open.md` section 2. FreeCAD: `C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe`. Newest `parts_cache/topend/*.FCStd`: te_fastener_heads.FCStd 2026-12-10 12:56:10.

## Launch records

| Job | PID | Log | Start | Expected finish |
|---|---|---|---|---|
| 1a make_topend_controls.py | 31110 (win 28048) | research/quinn/cr_scratch/step12.6.5_probe/logs/controls.log | 2026-12-10 14:30:36 | about 1 min |
| 1b pytest -k ctrl_ (builds its own shape controls) | pytest | research/quinn/cr_scratch/step12.6.5_probe/logs/controls_pytest.log | 2026-12-10 14:30:55 | about 1 min |
| 2 probe_topend.py (90 fits, guard 180 s) | win 21472 | research/quinn/cr_scratch/step12.6.5_probe/logs/probe_topend.log | 2026-12-10 14:31:41 | 1 to 2.5 h |
| 3 probe_step8_fcstd.py (cache parts_cache/topend, step output/topend, out results/probes/topend_fcstd.json) | win 19752 | research/quinn/cr_scratch/step12.6.5_probe/logs/probe_fcstd.log | 2026-12-10 15:36:02 | about 10 to 30 min; no cap; stops at 40 GB or 15 min zero CPU; checkpoint at 3 h |

## Run 10: probe_topend.py result

TOPEND_PROBE_OK, 35 parts, 42195 internal pairs, 3796.2 s wall. Peak working set seen 5338 MB. run_started_epoch 1796941898.8 is later than the newest FCStd (1796936170.9). Stages: internal_sweep 78.0 s, holes 2343.5, tooth_surface 2343.6, mesh_relations 2401.9, race 3733.4, assembly 3796.2. internal.over empty. Fits 90, all within the stated gap. internal.unresolved, 4 pairs at the 180 s guard, all the sun shaft through a non-meshing bore: te_backcap_cup|te_sun_shaft, te_ring_in|te_sun_shaft, te_ring_out|te_sun_shaft, te_ring_spacer_mid|te_sun_shaft. assembly: output/topend/topend_assembly.FCStd exists False.

## mesh_c3 source table (16 rows)

Source for all rows: results/topend/c3_fits.json meshes, mtime 2026-12-10 07:47:01. Part FCStds: te_planet_out 04:26:01, te_planet_in 05:05:08, te_ring_out 05:31:26, te_ring_in 05:57:25, te_sun_shaft 06:57:47. Source is later than both part FCStds on every row.

| # | Pair | Overlap mm3 | Least flank mm | Fresh |
|---|---|---|---|---|
| 1 | te_planet_out_030\|te_sun_shaft | 0.0 | 0.1312 | yes |
| 2 | te_planet_out_030\|te_ring_out | 0.0 | 0.1299 | yes |
| 3 | te_planet_out_150\|te_sun_shaft | 0.0 | 0.1312 | yes |
| 4 | te_planet_out_150\|te_ring_out | 0.0 | 0.1299 | yes |
| 5 | te_planet_out_270\|te_sun_shaft | 0.0 | 0.1312 | yes |
| 6 | te_planet_out_270\|te_ring_out | 0.0 | 0.1299 | yes |
| 7 | te_planet_in_018\|te_sun_shaft | 0.0 | 0.1315 | yes |
| 8 | te_planet_in_018\|te_ring_in | 0.0 | 0.1298 | yes |
| 9 | te_planet_in_090\|te_sun_shaft | 0.0 | 0.1315 | yes |
| 10 | te_planet_in_090\|te_ring_in | 0.0 | 0.1298 | yes |
| 11 | te_planet_in_162\|te_sun_shaft | 0.0 | 0.1315 | yes |
| 12 | te_planet_in_162\|te_ring_in | 0.0 | 0.1298 | yes |
| 13 | te_planet_in_234\|te_sun_shaft | 0.0 | 0.1315 | yes |
| 14 | te_planet_in_234\|te_ring_in | 0.0 | 0.1298 | yes |
| 15 | te_planet_in_306\|te_sun_shaft | 0.0 | 0.1315 | yes |
| 16 | te_planet_in_306\|te_ring_in | 0.0 | 0.1298 | yes |

Stale pairs: 0.

## Run 3: probe_step8_fcstd.py result

Stopped by the 40 GB rule at 16:26:20 (working set 42164 MB), wall 50 min 18 s, CPU about 6800 s. No STEP8_FCSTD_PROBE_OK. 30 of 35 FCStds opened (sorted order); the stop came in the 30th, te_spider_out. Working set by liveness: 10.2 GB at 15:36, 18.2 at 15:46, 21.7 at 15:56, 19.1 at 16:06, 25.1 at 16:16. results/probes/topend_fcstd.json is the 02:03:57 file from before the part rebuilds.

## pytest -m s4 (29 passed, 5 failed)

| Test | Reason | Owner |
|---|---|---|
| TE-B1 fcstd_and_body | FP-2/3/4 object ABSENT, 235 errors; reads the stale topend_fcstd.json | Software Engineer (Sean probe run) |
| TE-B4 solid_health | FP-7/11/12 ABSENT, 234; same stale json | Software Engineer (Sean probe run) |
| TE-B5 feature_direction | FP-10 ABSENT, 78; same stale json | Software Engineer (Sean probe run) |
| TE-B8 internal_sweep | 4 guard-timeout pairs unresolved: te_backcap_cup, te_ring_in, te_ring_out, te_ring_spacer_mid each with te_sun_shaft | Software Engineer (sweep guard) |
| TE-B12 probe_fresh | FP-8, 18 FCStds newer than topend_fcstd.json | Software Engineer (Sean probe run) |

TE-B6, TE-B7, TE-B15 pass. Lane C1's one-solid Compound crash claim is refuted on today's code: open_bodies takes Solids[0] (probe_topend.py line 564, A-B2-4), run 10 loaded all 35 parts, and probe_topend.py line 258 sits inside fit_check.

## pytest -m s5 (3 passed, 3 failed)

| Test | Reason | Owner |
|---|---|---|
| TE-B9 volume_and_bbox | FP-5/6 ABSENT, 174; stale topend_fcstd.json | Software Engineer (Sean probe run) |
| TE-B10 step_parity | FP-9 STEP MISSING, 291; expected, no STEP in output/topend | Assembly lane 12.6.6 |
| TE-B11 preflight | (a) te_backcap.bolt_hole_z_bottom, nut_pocket, nut_pocket_r_in changed since build in te_backcap_cup, te_backcap_plate, te_ring_spacer_lower, te_ring_spacer_mid; te_box.n23_nut_seat in te_support_box_90/210/330 | Part-build lanes (rebuild after params merge 8) |
| | (b) te_assemble.py F-14 "main() never creates a document": f14 resolves one helper level; main → build_topend → new_doc → newDocument is two levels | Software Engineer (test defect) |

## Proposed amendments (not applied)

1. TE-B11 F-14: te_b11 runs f14 with the document-creating set closed transitively over module functions (build_topend via new_doc). Control: main(){preflight_check(); build()} with build→helper→App.newDocument passes; main(){build(); preflight_check()} fires "after the first document creation".
2. Sean probe 40 GB: a scratch wrapper runs probe_step8_fcstd.py once per part (STEP8_FCSTD_CACHE pointed at a one-part temp dir holding that part's .json and .FCStd) and merges parts{} into results/probes/topend_fcstd.json with run_started_epoch of the first job. No edit to the probe. Control: wrapper output on te_rod plus te_cross_pin equals a single run on a two-part cache, key for key.

## Amendments 12.6.5 (coordinator rulings on Phase A; signed, Software Engineer)

| Id | Change | Files | Control | Result |
|---|---|---|---|---|
| A | TE-B11 F-14 uses f14_closed: Sean's F-14 with the document-creating set closed transitively over module functions (te_assemble.py main → build_topend → new_doc → App.newDocument) | tests/test_topend.py (f14_closed, te_b11) | test_ctrl_TE_B11_f14_closed_follows_helper_chain: two-level chain after preflight passes; before preflight fires "after the first document creation"; Sean's f14 still misses the two-level chain; one level agrees; no creation fires; te_assemble.py passes | pass; TE-B11 now red only on the params-slice rows (item 4, cleared by B3) |
| B | Per-part runner for Sean's probe; probe unedited; one freecadcmd per part from a one-part temp cache (hard link of the FCStd), merged into results/probes/topend_fcstd.json, sentinel only when every part printed STEP8_FCSTD_PROBE_OK | research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py | `--parts te_rod,te_cross_pin` against one probe run on a two-part cache, key for key (mtime, run_started_epoch aside) | written, compiles; control and full run at stage B5 |
| B8-bore | New fit kind `bore`: bore diameter from a params expression (keys, key[i], + - * /), shaft radius bounded by its bbox corner about axis_xy (0, 0); ok when bore r − shaft r > tol; no boolean. 4 fits: te_sun_shaft in te_backcap_cup (2 × te_backcap.upper_wall_r[0] = 206), te_ring_in and te_ring_out (internal tip m_t z − 2 m_n (1 − x) = 196.28), te_ring_spacer_mid (2 × te_backcap.spacer_r[0] = 206). Current params: gaps 15.32, 10.46, 10.46, 15.32 against the sun shaft corner bound 87.68 (bbox ±62.0) | tests/probes/probe_topend.py (params_expr, fit_check bore, declared_fits), tests/probes/topend_fits.json (94 fits) | test_ctrl_TE_B8_bore_fit_shaft_larger_than_bore_fails: clear shaft passes; shaft larger than the bore fails with negative gap; TE-B8 fires on it | pass |
| B8-C3 | want_key: a fit's stated gap is a params value × want_scale, read at probe time. 8 planet-on-pin clip fits 0 → 0.15 (te_psru.planet_bore_clear 0.3 × 0.5); te_sun_shaft in te_sun_bushing_upper 0 → 0.10 (te_sun.journal_clear 0.2 × 0.5) | tests/probes/probe_topend.py (declared_fits), tests/probes/topend_fits.json | same control: a 0.15 gap passes at key 0.3, fails at key 0 | pass; geometry checked at B5 |

Note: the first control run used `-k ctrl_TE_B8`, which selects test_ctrl_TE_B8_declared_fit_by_geometry; its shape_ctrl fixture launched make_topend_controls.py under freecadcmd once (about 18 s, controls only, no part FCStd). The later runs were pure pytest.

## B5

Newest parts_cache/topend FCStd: 2026-12-10 16:59:52. STEPs in output/topend: 35.

### B5 launch records

| Job | PID | Log | Start | Expected finish |
|---|---|---|---|---|
| B5-1a make_topend_controls.py | bg | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_controls.log | 2026-12-10 17:19:31 | about 1 min |
| B5-1b pytest -k ctrl_ | pytest | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_controls_pytest.log | after 1a | about 1 min |
| B5-2 probe_topend.py (94 fits) | win 7660 | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_probe_topend.log | 2026-12-10 17:20:34 | about 1 to 1.5 h (run 10: 63 min); stops: 30 min no TOPEND_STAGE, 40 GB, 4 h |

B5-1 result: TOPEND_CONTROLS_OK 16.6 s; `-k ctrl_` 72 passed, 63 deselected, 38.27 s. results/topend/c3_fits.json mtime 2026-12-10 17:15:13.

B5-2 result: TOPEND_PROBE_OK, 35 parts, 42195 pairs, 3349.2 s wall, peak working set seen 5435 MB. Stages: internal_sweep 82.3 s, holes 1854.0, tooth_surface 1854.1, mesh_relations 1916.7, race 3282.2, assembly 3349.2. run_started_epoch later than every FCStd. internal.over empty. Fits 94, all ok (bore gaps 15.32 / 10.46 / 10.46 / 15.32; 8 planet-on-pin 0.15; sun journal 0.10). internal.unresolved 1: te_spider_in|te_sun_shaft (guard, at 1844.5 s), new since run 10. psru sun_axis [0, 0] in and out.

| B5-3a wrapper_control.py (te_rod + te_cross_pin) | bg | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_wrapper_control.log | 2026-12-10 18:16:53 | a few min |

B5-3a result: WRAPPER_CONTROL_OK: te_rod + te_cross_pin, 2 parts, 8 instances, 0 differences against the single two-part run (STEP xor present: te_rod ratio 0.0).

| B5-3b run_fcstd_per_part.py, all parts, STEP8_FCSTD_STEP=output/topend | bg (one freecadcmd per part) | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_probe_fcstd_pp.log | 2026-12-10 18:17:11 | 30 to 90 min; any part killed at 40 GB and named |
