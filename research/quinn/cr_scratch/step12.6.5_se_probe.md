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

### B5-3b guard issue (orchestrator ruling 2026-12-10, 19:09)

Run state: wrapper PID 32896, 16 parts ok (te_backcap_cup … te_pinion_iris; slowest te_drill_flange 159.7 s, te_iris_bevel 152.0 s, pinions 54 s); te_planet_in (PID 27004) running since 18:24:25, CPU over 6267 s at 19:10 (about 2.3 cores on average), working set 2.9 GB; per-part guard 3600 s ends near 19:24.

Correction to the premise: the wrapper does not exit on a failed part; it records it and goes on. It exits only after the last part, without writing the merged json, and the TemporaryDirectory then deletes every per-part result.

1. Wrapper r2 (applied, scratch): each part's output goes to results/probes/topend_fcstd_parts/<pid>.json when its job ends; merged json written on every run, sentinel only when no part failed, "failed" list recorded; --skip-done reuses a durable part file newer than its FCStd; --no-step runs listed parts with an empty STEP dir (record flagged step_skipped). Compiles. The r2 rerun of wrapper_control.py waits for the FreeCAD slot.
2. Current run: kept running (least loss). The 16 finished outputs were copied from %TEMP%\fcstd_pp_cqvr913b to results/probes/topend_fcstd_parts/ at 19:09, and a copy loop (5 s) picks up every later part until the temp dir goes. Nothing finished is lost; a later r2 run with --skip-done resumes from there.
3. Time on te_planet_in: STEP parity. Per instance, probe_step8_fcstd.py xor_stats runs ref.common(fc), ref.cut(fc), fc.cut(ref) on the STEP solid and the FCStd solid, which coincide face for face (the STEP is exported from the FCStd): the coincident-face boolean case that hung D12 and the ring OD in the sweep. 5 helical instances × 3 booleans. Multi-core CPU (OCC parallel booleans) fits this; Import.insert and measure() are single-threaded, and probe_topend opened and measured te_planet_in in seconds.

Proposed disposition for the gear parts (te_planet_in, te_planet_out, te_ring_in, te_ring_out, te_sun_shaft; te_drill_flange, te_iris_bevel, pinions already done), not applied:
- (a) r2 --no-step for those parts: FP-1 to FP-8, FP-10 to FP-12 from the FCStd in about a minute each.
- (b) FP-9 for them from a scratch parity script (new, research/quinn/cr_scratch/step12.6.5_probe/step_parity_invariants.py): STEP instance against FCStd instance by volume, area, CoM, bbox, face count and edge count, relative tolerance 1e-6, no boolean; written as r["step"] = {found, xor: null, invariants: {...}, method: "invariants"} into the part file.
- (c) TE-B10 amendment: an instance whose step.method is "invariants" passes FP-9 when every invariant is within tolerance; listed by part in the test so no other part can take the path. Control: a STEP solid shifted 0.1 in x fails on CoM and bbox; a STEP solid with one tooth removed fails on volume and face count; the identical solid passes.
Bounded time: five parts × (about 1 min no-step + under 1 min invariants).
| B5-3c step_parity_invariants.py control (STEP_INV_CONTROL=1) | fg | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_step_inv_control.log | 2026-12-10 19:11:17 | about 1 min |

B5-3b stopped 19:10:19 (wrapper 32896 and te_planet_in 27004 killed; 16 parts saved in results/probes/topend_fcstd_parts/). B5-3c control: test_ctrl_TE_B10_step_invariants_shift_and_tooth_fire red first (no control file, no te_b10_fp9), then STEP_INV_CONTROL_OK on te_planet_in (identical: no difference; shift 0.1: com_x, xmin, xmax +0.1; tooth tip cut: volume -27.70 mm3, area +2.17, faces +6, edges +28), then green after te_b10_fp9 and STEP_INVARIANT_PARTS (closed: te_planet_in, te_planet_out, te_ring_in, te_ring_out, te_sun_shaft) went into tests/test_topend.py.

| B5-3d run_fcstd_per_part.py r2 --skip-done --no-step te_planet_in,te_planet_out,te_ring_in,te_ring_out,te_sun_shaft | win 18744 | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_probe_fcstd_pp_r2.log | 2026-12-10 19:11:54 | 19 parts to run, 5 without STEP; about 10 to 30 min; guard 3600 s per part; 40 GB per part |

B5-3d result: 34 parts merged, no sentinel; failed: te_sun_shaft (killed by the 40 GB rule at 19:44:44, 45132 MB after 27.3 s, run without STEP). Gear parts without STEP: te_planet_in 528.0 s, te_planet_out 740.1 s, te_ring_in 333.2 s, te_ring_out 337.3 s. No part hit the 1 h guard.

| B5-3e step_parity_invariants.py te_planet_in, te_planet_out, te_ring_in, te_ring_out | fg | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_step_inv.log | 2026-12-10 19:45:22 | a few min |
| B5-3f b5_diag.py part A (spider_in / sun_shaft faces, no boolean) | fg | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_diag_a.log | 2026-12-10 19:46:41 | under 1 min |
| B5-3g b5_diag.py part B (te_sun_shaft measure steps, 40 GB kill) | bg | research/quinn/cr_scratch/step12.6.5_probe/logs/b5_diag_b.log | 2026-12-10 19:46:55 | under 2 min or the 40 GB kill |

B5-3e result: STEP_INV_OK 4 parts 72.0 s (te_planet_in 27.3 s, te_planet_out 23.7, te_ring_in 10.2, te_ring_out 10.4). Merged without FreeCAD into results/probes/topend_fcstd.json: 34 parts, no sentinel, failed [te_sun_shaft], 10 invariant instances.
te_b10_fp9 fix (my amendment, before any s4/s5 read): the bbox-minimum row compared Sean's optimalBoundingBox(True) value with the STEP BoundBox (1 mm on planet_in, 0.0031 on planet_out, method mismatch only); the bbox is now compared inside the invariants, same method both sides. Control still green.
FP-9 by invariants: 8 planet instances ok. te_ring_in and te_ring_out red: STEP volume 5.70 mm3 below the FCStd (105668.898 vs 105663.199), area −0.16 mm2, com_y 0.00121 vs 0.0000015, ymax 110.000529 vs 110.000042; face and edge counts equal. STEP (17:18) is newer than the FCStd (16:58 / 16:59), so the loss is in the export of the ring, near +y at the OD (ymax 0.0005 past r 110: the ring-pin roof additive at theta 90 is the candidate). Owner: ring build lane (C3 / C1 roof) with B4 export.

B5-3f result (no boolean): te_sun_shaft journal top face z_F −19.20, r 9.75 to 11.90, lies on te_spider_in's counterbore roof z_F −19.20, r 10.25 to 15.00: axial gap 0.0000 over r 10.25 to 11.90. The hub top z_F −27.20 sits 1.0000 below the spider underside −26.20 (upper PTFE washer between). The sun is located axially twice (PTFE below, roof above at zero gap) and turns against the spider. Coincident faces: the guard timeout class. Not a declared-fit disposition: returned to the orchestrator before the probe_topend rerun.

B5-3g result: te_sun_shaft in Sean's measure(): killed at 42662 MB; last step "feature_rec boolean hex_socket (Pocket)" at 2.3 s, i.e. base.cut(f.Shape) of the toothed body before and after the hex socket pocket (two solids sharing every tooth face). Features: shaft_and_journal (Revolution), teeth (Boolean), hex_socket, tie_screw_hole, tie_nut_pocket (Pocket), journal_fit (Groove). FP rows for te_sun_shaft cannot come from Sean's probe as written.

## B6 (rulings R-B6-1 to 4, gameplan 12.6.5)

- R-B6-3 written, not run (FreeCAD held): research/quinn/cr_scratch/step12.6.5_probe/sun_record.py. Sean's measure() and helpers copied line for line; feature_rec subtracts (base ∩ box) − (f ∩ box), box = the feature's AddSubShape bbox in the jig frame grown 1.0 mm; dv from full volumes. Writes results/probes/topend_fcstd_parts/te_sun_shaft.json with recorder set; STEP parity then by step_parity_invariants.py. Control mode: pad 20 × 20 × 10, pocket 6 × 6 × 3 from a sketch at z 5, nominal and Reversed, clipped and full records.
- Test (tests/test_topend.py): SCRATCH_RECORD_PARTS = ("te_sun_shaft",) closed; TE-B12 fires on a scratch-recorded part off the list. Control test_ctrl_TE_B10_sun_record_clipped_feature_check: red now (no control file); green needs clipped = full on dv, changed volume, along range, flags; reversed pocket fires "changed solid is not on the nominal side" with and without the Reversed flag; te_rod with a recorder fires TE-B12.
- R-B6-1 face fit: waits for the merge 9 key from C3; fit and control (red first) written when the key lands.
- Queue after the orchestrator's go: sun_record control, sun_record run, per-part --skip-done for te_ring_in / te_ring_out (a rebuilt FCStd is newer than its saved part file, so --skip-done reruns it), step_parity_invariants for te_sun_shaft, te_ring_in, te_ring_out, merge, probe_topend rerun, wrapper control, -m s4, -m s5.

### B6 run (orchestrator go, R-B6-5)

- R-B6-5: test_ctrl_TE_B10_step_invariants_shift_and_tooth_fire extended (ring deficit 1.77e-5 passes, 6e-5 fires, bbox +0.004 passes, +0.006 fires); red under the 1e-6 limits, green after INV_REL 5e-5 and INV_POS_MM 0.005 (bbox and centre of mass absolute). Shift 0.1 and tooth removed still fire.
- R-B6-1: test_ctrl_TE_B8_face_fit_gap_from_key red first (lower face 0.6 below the roof not found), green after fit_check face looks for the lower face at z_key − want. Fit 95: face te_spider_in over te_sun_shaft, z_key te_sun.clear_z_top (−19.20, the roof), want_key te_sun.journal_top_gap (0.5).

| Job | PID | Log | Start | Expected finish |
|---|---|---|---|---|
| B6-1 sun_record.py control | fg | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_sun_record_control.log | 2026-12-10 20:20:31 | under 1 min |
| B6-2 sun_record.py te_sun_shaft | win 22328 | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_sun_record.log | 2026-12-10 20:20:44 | a few min; 40 GB kill |
| B6-3 run_fcstd_per_part.py --skip-done --no-step (gear list), rebuilt rings | win 31736 | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_probe_fcstd_pp_r3.log | 2026-12-10 20:21:16 | about 12 min (rings 333 s each); 40 GB kill |
B6-3 result: te_ring_in 339.4 s, te_ring_out 331.7 s (no STEP); 33 reused (te_sun_shaft from sun_record.py); STEP8_FCSTD_PROBE_OK 35 parts.
| B6-4 step_parity_invariants.py te_sun_shaft, te_ring_in, te_ring_out | fg | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_step_inv.log | 2026-12-10 20:32:43 | about 1 min |
B6-4 result: STEP_INV_OK 3 parts 36.4 s; remerged STEP8_FCSTD_PROBE_OK 35 parts; FP-9 by property comparison ok on all 11 gear-list instances under R-B6-5.
| B6-5 probe_topend.py (95 fits, fresh assembly) | win 4424 | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_probe_topend.log | 2026-12-10 20:33:30 | about 56 min; stops: 30 min no TOPEND_STAGE, 40 GB, 4 h |
| B6-6 wrapper_control.py (r2 wrapper) | fg | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_wrapper_control.log | 2026-12-10 21:30:01 | under 1 min |
B6-5 result: TOPEND_PROBE_OK 35 parts, 42195 pairs, 3386.0 s; peak working set seen 5564 MB; stages internal_sweep 82.1, holes 1676.6, mesh_relations 1740.3, race 3187.1, assembly 3265.0 (assembly exists). over empty, unresolved empty; 95 fits all ok (te_spider_in over te_sun_shaft face gap 0.5000).
B6-6 result: WRAPPER_CONTROL_OK, 2 parts, 8 instances, 0 differences.
| B6-7 pytest -m s4 | pytest | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_pytest_s4.log | 2026-12-10 21:30:09 | under 2 min |
| B6-8 pytest -m s5 | pytest | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_pytest_s5.log | 2026-12-10 21:30:29 | under 1 min |
B6-7 result: -m s4 35 passed, 1 failed. B6-8 result: -m s5 8 passed, 1 failed.

| Test | Reason | Owner |
|---|---|---|
| TE-B7 tooth_count_one_tool | te_ring_in, te_ring_out: 2 PartDesign::Boolean, rule is one. Features: disc, teeth, ring pin hole, ring pin hole pattern, ring pin hole roof; the second Boolean is the roof (B3 additive, clipped in B6), not a tooth tool. Tooth counts pass | Lane C3 (roof as a Boolean) or test amendment (below) |
| TE-B9 volume_and_bbox | FP-6 only, 56 rows: record JSON bbox looser than the FCStd optimal bbox on BSpline gear faces: te_planet_in, te_ring_in, te_ring_out z ±1.000 (= tool_ext, the tooth-surface span past each face); te_drill_flange, te_iris_bevel 1.074 radial, 0.326 z; te_pinion_drill / iris 0.46 to 0.94; te_planet_out. FP-5 volume rows all pass | Builder record bbox (C3 lib pd_te_planet_out.py record(): Shape.BoundBox; bevel lane pd_te_drill_flange.py and the pinion builder): record the bbox with optimalBoundingBox(True, False) |

Proposed amendment (not applied), TE-B7: count only Booleans labelled as tooth tools (label contains "teeth"), the roof Boolean declared by label. Control: a ring with "teeth" plus a second "teeth 2" Boolean fires; "teeth" plus "ring pin hole roof" passes.

### R-B6-6 / R-B6-7

- R-B6-6 applied: TE-B7 counts PartDesign::Boolean features labelled as tooth tools ("teeth" in the label), pairing probe_topend feature_labels with Sean's feature_types by Body Group order (tooth_booleans; te_b7 takes the Sean probe). Control test_ctrl_TE_B7_counts_tooth_tool_booleans_only red first (te_b7 had no Sean-probe argument), then green: teeth + ring pin hole roof passes; a second "teeth" Boolean fires; no tooth Boolean fires; misaligned labels and types fire. test_TE_B7_tooth_count_one_tool green on the B6 data (pure Python, no rerun).
- R-B6-7: no test change; waiting for C3's record-only bbox refresh before -m s4 / -m s5.
| B6-9 pytest -m s4 (after R-B6-6, R-B6-7) | pytest | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_pytest_s4_r2.log | 2026-12-10 21:34:39 | under 2 min |
| B6-10 pytest -m s5 | pytest | research/quinn/cr_scratch/step12.6.5_probe/logs/b6_pytest_s5_r2.log | 2026-12-10 21:35:25 | under 1 min |
B6-9 result: -m s4 37 passed, 0 failed (45.49 s). B6-10 result: -m s5 9 passed, 0 failed (1.11 s). TE-B7 green under R-B6-6; TE-B9 green on C3's refreshed record bboxes (R-B6-7).
