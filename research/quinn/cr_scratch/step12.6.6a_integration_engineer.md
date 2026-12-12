# Step 12.6.6a integration (INTEGRATION PLAN steps 1, 4, 5, 7, 8, 9): Engineer record

Logs: `research/quinn/cr_scratch/step12.6.6a_integration/logs/`. Tags: MEASURED, DERIVED, DECLARED.

## Corrections to the brief
1. Sean's jig_assembly.FCStd now holds 279 links (brief context and te_assemble docstring: 271 at 8.75.18). Joined count 279 + 263 = 542 (MEASURED).
2. Top-end link count is 263 (was 291): 12 te_nut_flange proxies, 6 te_dowel_barrel, 6 te_dowel_ring_pin, te_backcap_cup, te_backcap_plate, te_ring_spacer_lower, te_ring_spacer_mid retired (MEASURED, ledger). 29 records (MEASURED).
3. Root jig_with_topend.step is 144.7 MB (brief: about 130) (MEASURED).
4. probe_topend.py ran 6641 s at r3 (brief: about 56 min): te_psru_housing is a new gear part with 46 GearTree leaves and 19 gear pairs needed the leafwise retry (MEASURED). probe_topend_6a.py ran 10544 s (MEASURED).
5. No prior rewrite script exists in git for the root FCStd (eeba6d4 committed the file only). Method used: copy output/topend/jig_with_topend.FCStd, rewrite Document.xml XLink paths `topend_assembly.FCStd` -> `output/topend/topend_assembly.FCStd` and `../step8/jig_assembly.FCStd` -> `output/step8/jig_assembly.FCStd` (263 + 279 replacements), then open in freecadcmd and count resolving links (`root_check_export.py`).
6. The brief's s4 run also needs Sean's FCStd parity probe refreshed (results/probes/topend_fcstd.json, per-part runner): Sean added FP-7 shell fields (closed, shells, solids_positive) in 11e5b2c, so every part file older than that failed TE-B4.

## 1. Results per step
| Step | Result |
|---|---|
| 1 te_assemble | TE_ASM_OK 263 links, 0 designs missing, join_dz 1832.390 (Sean N5 1832.41, -0.020); ring underside vs z_F -88.0 plane worst 0.000000 over 5 poses (MEASURED). Run 3 times (00:58, 02:13 after the motor envelope fix, 04:09 after the record bbox fix); same numbers each run. No code change to te_assemble. |
| 4 root FCStd | 542 of 542 links resolve: 279 to output/step8/jig_assembly.FCStd, 263 to output/topend/topend_assembly.FCStd; Poses dz_moving 0 (start) (MEASURED). |
| 5 root STEP | jig_with_topend.step 144.7 MB, 542 links (MEASURED). Uncommitted, with output/topend/topend_assembly.step (132.8 MB). |
| 7 probes | see process ledger and section 4 |
| 8 tests | see section 4 |
| 9 renders | output/topend/renders/12.6.6a/joined_iso.png, joined_front.png, joined_topend_iso.png, joined_section.png, joined_section_iso.png; JOINED_RENDER_OK (section 5) |

## 2. Code and data fixes (no test meaning change)
- `build_parts/pd_te_psru_housing.py` + `parts_cache/topend/te_psru_housing.json`: record teeth entries had no r / axis; probe_topend count_teeth raised KeyError 'axis'. New `ring_teeth()` writes r 99.75 (mid of tip 97.5 / root 102.0), z axis, band 1.5 inside each face ([-86.8, -73.8], [-54.7, -41.7]), tooth_band_z the full band, same rule as pd_te_planet_out.teeth_entry. Record patched with the same entries (housing not rebuilt: 864 s gear build, geometry unchanged).
- `build_parts/pd_te_motor_envelope.py`: the n23 D10 head reliefs stopped 0.03 short of the 28.6 square faces and left 4 enclosed voids (1 solid, 5 shells; fails Sean's FP-7 shells == solids). Each relief now opens to its body corner (box cut r0..r0+10 from the hole centre out). 226.6 mm3 removed per n23 envelope, 1 shell each (MEASURED). Material removed only, so no new interference. Rebuilt STEP8_PD_OK, TE_EXPORT_OK.
- `build_parts/pd_te_planet_out.py` + planet records: meshes_with named te_ring_in / te_ring_out (retired), so probe_topend paired 11 of 22 gear meshes and probe_topend_6a did not skip the planet-ring pairs on insertion. Now te_psru_housing.
- `build_parts/te_geo_psru.py` -> results/topend/geometry_samples(_psru).json: ring tooth samples named instance te_ring_* (TE-B15 not probed); now te_psru_housing ("part" keeps the ring builder name, the cutter source).
- `build_parts/te_6a_common.py` merge_record rewrote the instance list with geometry fields only, dropping meshes_with on te_drill_flange (probe paired 19 of 22 gears) and com / mass_kg on te_spider_out; it now carries the earlier instance extras over (com and per-instance mass_kg excepted, recomputed at top level). te_drill_flange meshes_with restored in the record.
- `build_parts/te_6a_common.py` (merge_record), `build_parts/te_b2_common.py` (write_record): record bbox from Shape.BoundBox, loose on revolved / B-spline solids (te_backcap 126.63 vs 118.0, te_psru_housing 119.06 vs 110.0; TE-A5 off 7.6 to 9.1). Now optimalBoundingBox(True, False) per R-B6-7. The 4 records rewritten by `step12.6.6a_integration/record_bbox_tight.py` (FCStd read only).
- `research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py`: part list took *.build_log.json; now filtered as te_assemble.records. `sun_record.py`: writes Sean's FP-7 shell fields.
- `tests/test_topend.py` syn_fp fixture: adds closed / shells / solids_positive good defaults (Sean's FP-7 change); test_ctrl_TE_B4_solids_fires green again with the same fire case.
- `research/quinn/cr_scratch/step12.6.6a_integration/render_joined.py`: App::Link view providers of the externally linked documents do not draw under the GUI macro (first joined_iso.png blank); renders use Part::Feature copies of the placed link shapes.

## 3. Proposed test / probe amendments (each control red first, logged)
| Id | Change | Files | Control (red first, then green) |
|---|---|---|---|
| 12.6.6a-I1 | s4 registries follow the 12.6.6a merge (topend_6a_spec.json `merged`): PARTS 35 -> 29 (te_backcap, te_psru_housing in; 8 retired out); REQ_FEATURES te_backcap ("c1 screw hole", "housing screw hole", "flange joint thread"), te_psru_housing ("output ring teeth", "input ring teeth", "anti-rotation thread"), retired entries out; TEETH te_psru_housing {ring_out: te_psru.z_ring_out, ring_in: te_psru.z_ring_in}; TOOTH_TOOLS {te_psru_housing: 2} (one Boolean per ring cutter, R-6A-1), default 1; STEP_INVARIANT_PARTS rings -> te_psru_housing. test_ctrl_TE_B7_counts_tooth_tool_booleans_only gives TOOTH_TOOLS parts a correct two-tool pair (its fire cases unchanged for every other part). | tests/test_topend.py | test_ctrl_TE_B2_B6_B7_B10_registry_follows_6a_merge: red (retired ids in PARTS), green after; a housing with one tooth Boolean fires "1 tooth-tool PartDesign::Boolean". |
| 12.6.6a-I2 | probe_topend GearTree halving must conserve volume (halves within SPLIT_VOL_REL 1e-4 of the parent), else retry at offsets +3.1 / -2.9 and the other axes, else keep the parent as a leaf. te_psru_housing: common at y = mid + 0.123 returned empty (y = 0 seam plane), 0 leaves; now 46 leaves, leaf volume 464998.90 vs 464999.96 (rel 2.3e-6) (MEASURED). | tests/probes/probe_topend.py | test_ctrl_TE_B8_geartree_conserves_volume (control file from step12.6.6a_integration/geartree_control.py): red (housing 0 leaves, rel 1.0), green after. |
| 12.6.6a-I3 | probe_topend tree_pair: when the guarded common of the near-leaf compound times out (180 s), retry leaf by leaf, each leaf against the other part clipped to the leaf box + 1 mm; None only if a leaf call fails. Cleared all 12 r2 unresolved pairs at r3 (0 unresolved). | tests/probes/probe_topend.py | test_ctrl_TE_B8_leafwise_guarded_pair_matches_whole: planet_out_030 (LEAF 20) block 0.2 into the tips: whole 5.13288 / leafwise 5.13288 mm3, least 0; 0.3 clear: 0 / 0, least 0.30311 both (MEASURED). Red (function absent), green after. |
| 12.6.6a-I4 | probe_topend_6a thread_holes grouped faces by axis line only, so radial holes at theta and theta + 180 merged (housing 3 of 6, back cap 12 of 24, spigot 3 of 6, C1 6 of 12, C2 3 of 6). Faces now group only within GROUP_MM 50 of the group's first face. | tests/probes/probe_topend_6a.py, tests/probes/make_topend6a_controls.py | test_ctrl_TE_6A4_shapes_modelled_thread_found gains an `opposite` case (two threaded holes on one line): red (1 found), green after. |
| 12.6.6a-I6 | probe_topend_6a neighbour rows: when the whole guarded pair times out, fallback_pair splits a into GearTree leaves and runs each leaf against b clipped to the leaf box grown by cap = gap_min + 1 (probe_topend.tree_pair_leafwise); least exact below cap, cap above. | tests/probes/probe_topend_6a.py; control fixture research/quinn/cr_scratch/step12.6.6a_integration/fallback_control.py -> results/probes/topend_6a_fallback_control.json | test_ctrl_TE_6A8_fallback_pair_matches_whole: red (fallback_pair absent, logs/geartree_control_red3.log), green 5.7 s fixture. Not yet exercised on the parts: needs a probe_topend_6a rerun. |
| 12.6.6a-I5 | probe_topend_6a pair_check called guarded_pair with tol -1 (common only, distance -1 -> None): every `clear` neighbour and every C2 gap read least None. Now tol CONTACT_TOL (distance first) for neighbours and C2; insertion offsets keep the common-only call (dist=False). | tests/probes/probe_topend_6a.py | test_ctrl_TE_6A8_guarded_pair_measures_distance: red (tol -1, least None), green after; dist=False asserts tol < 0. |

## 4. Probes and tests (final, 11:50)
- probe_topend r5: TOPEND_PROBE_OK, 34453 internal pairs, over 0, unresolved 0, 71 of 71 declared fits ok, 22 gear pairs (MEASURED).
- probe_topend_6a: TOPEND_6A_OK (r3 08:21, and the unplanned 11:28 run on the same code). Insertion clean with meshes skipped; threads 6 / 24 / 6, C1 12 holes, C2 6 heads (MEASURED, s6a 6A4 to 6A7 green).
- probe_top_ring: TOP_RING_CHECK_OK, fails 0, worst 10.0 to the n23 envelope at load (= g_min); 6 stacked-lap overlaps of 0.12 mm3 each, by design (bridge on tower), was 3 at 0.043 before the TR-1/TR-2 restyle (MEASURED).
- Sean's FCStd parity probe on parts_cache/topend: STEP8_FCSTD_PROBE_OK 29 parts; STEP_INV_OK on te_planet_in, te_planet_out, te_sun_shaft, te_psru_housing.
- pytest (final run, quiet): -m s4 40 passed; -m s6 28 passed; test_params_bom 213 passed; -m s6a 17 passed, 1 red: TE-6A8, 6 rows `guard timeout` (te_psru_housing with te_backcap, te_spider_out, te_carrier_out_top, te_spider_in; te_backcap | te_drill_flange; te_spider_out | te_sun_shaft). The fix (I6 fallback_pair, control green) is in the probe; topend_6a.json predates it. TE-6A8 turns green only on a probe_topend_6a rerun (about 2.7 h; not started, per orchestrator ruling).
- Controls (red first, then green): I1 registry; I2 GearTree conservation (red 0 leaves; green 46 leaves, rel 2.3e-6); I3 leafwise (red AttributeError; green into 5.13288 / 5.13288, clear 0.30311 / 0.30311); I4 opposite holes (red 1 found; green 2); I5 distance (red tol -1; green tol 1e-6, insertion tol -1); I6 fallback (red AttributeError, red3 log; green fast fixture: contact 15.0623 / 15.0623, 0.3 / 0.3, 5.0 / 5.0, far 20.0 -> cap 2.0); meshes_with / merge_record: evidence is TE-M3 red at r4 (19 of 22 gear pairs) and green at r5 (22). syn_fp fixture: test_ctrl_TE_B4_solids_fires red on Sean's new FP-7 keys, green with them.

## 5. Renders (looked at)
- joined_iso.png: full jig at start pose; top end (orange) seated on the drill ring at the tower tops, three support boxes with motors on the lobes, drill bevel ring and pinions visible; Sean's frame, towers, rails, lower collar and base below. Six loose cone parts and a small block lie on the floor to the left of the base: these are Sean's links (not top-end parts) placed off the frame in his assembly.
- joined_topend_iso.png: top end with Sean's parts within 60 mm of its box (clipped); boxes, n23/n17 motors, bevel ring, drill ring, tower tops and the lift-stack arc segments; no visible penetration.
- joined_section.png / joined_section_iso.png: half section through the jig axis at azimuth 22.5 deg: drill flange disc and bevel teeth on top, back cap shell with the 45 deg web, PSRU housing with both ring tooth bands, planets and spiders inside, sun shaft on the axis, outer barrel skirt below. Nothing visibly wrong.
- Top tie ring is not in the joined model (INTEGRATION PLAN step 3: enters when Sean integrates it).

## Process ledger
| Step | Process | PID | Log | Started | Expected finish | Result |
|---|---|---|---|---|---|---|
| 1 | freecadcmd te_assemble.py, TE_ASM_REBUILD=1 | 44512 (win) | logs/te_assemble.log | 00:58:05 | 01:01 | TE_ASM_OK 00:59:12 |
| 7 | freecadcmd tests/probes/probe_topend_6a.py | 28812 | logs/probe_6a.log | 00:59:44 | about 01:30 | TOPEND_6A_OK 03:55:30, 10544 s; s6a 5 red, 4 probe defects found (I4, I5, meshes_with ids, helical insertion), see section 3 |
| 4+5 | freecadcmd root_check_export.py, ROOT_EXPORT=1 | 43416 | logs/root_export.log | 01:00:03 | about 01:15 | ROOT_LINKS_OK 542 of 542, ROOT_STEP_OK 144.7 MB 01:01:12 |
| 7 | freecadcmd tests/probes/probe_topend.py | 39464 | logs/probe_topend.log | 01:00:08 | about 02:00 | TOPEND_PROBE_FAIL 01:01:24, KeyError 'axis' in count_teeth on te_psru_housing (record defect, fixed) |
| 7 | probe_topend.py r2 | 43916 | logs/probe_topend_r2.log | 01:03:43 | about 02:00 | stopped 02:04:50 by hand: internal sweep at 3499 s with 12 pairs unresolved (180 s guard each); te_psru_housing GearTree 0 leaves (defect, amendment I2), 4 large-part pairs timed out (amendment I3) |
| 9 | freecad.exe render_joined.py (GUI) | 22828 | logs/render_joined.log | 01:05 | 01:06 | JOINED_RENDER_OK but joined_iso.png blank (App::Link view providers of the external documents do not draw); macro changed to Part::Feature copies of the placed link shapes |
| 9 | render_joined.py r2 | see log | logs/render_joined_r2.log | 01:07 | 01:10 | JOINED_RENDER_OK, 5 PNGs |
| s4 | run_fcstd_per_part.py --skip-done --no-step (gear list) | python parent | logs/fcstd_pp.log | 01:07:50 | 01:26:46 | STEP8_FCSTD_PROBE_OK 29 parts; 22 reused part files predate Sean's FP-7 shell fields (11e5b2c) |
| s4 | run_fcstd_per_part.py --parts <22 reused> --no-step te_planet_in,te_planet_out | python parent | logs/fcstd_pp_r2.log(.inner) | 01:28:16 | 01:59:02 | STEP8_FCSTD_PROBE_OK 22 parts (planet_in 588.7 s, planet_out 928.8 s, no STEP) |
| s4 | sun_record.py (FP-7 shell fields added) | see log | logs/sun_record.log | 01:28 | 01:29 | SUN_RECORD_OK |
| s4 | step_parity_invariants.py te_planet_in, te_planet_out, te_sun_shaft, te_psru_housing; merge | fg | logs/step_inv_gears.log, logs/fcstd_pp_merge2.log | 02:00 | 02:02 | STEP_INV_OK 4 parts; STEP8_FCSTD_PROBE_OK 29 parts |
| fix | pd_te_motor_envelope.py rebuild + te_export_step.py | fg | logs/motor_envelope_build.log, motor_envelope_export.log | 02:06 | 02:07 | STEP8_PD_OK 6 Part::Feature, TE_EXPORT_OK; n23 envelopes 1 shell each |
| 1 | te_assemble.py r2 (envelope change), root rewrite, root export | fg | logs/te_assemble_r2.log, root_export_r2.log | 02:13:28 | 02:15:11 | TE_ASM_OK 263 links, join_dz 1832.390; ROOT_LINKS_OK 542 of 542; ROOT_STEP_OK 144.7 MB |
| s4 | run_fcstd_per_part.py --parts te_motor_envelope; merge | fg | logs/fcstd_pp_env.log, fcstd_pp_merge3.log | 02:16 | 02:17 | STEP8_FCSTD_PROBE_OK 29 parts |
| 7 | probe_topend.py r3 (I2, I3 in) | 45344 | logs/probe_topend_r3.log | 02:16 | about 03:15 | TOPEND_PROBE_OK 04:06:03, 34453 internal pairs, 6641 s, 0 unresolved (19 leafwise retries); s4/s6 3 red: TE-B15 ring samples named te_ring_*, TE-A5 loose record bbox on the 4 6a parts, TE-M3 11 of 22 gear pairs (planet meshes_with named te_ring_*) |
| 9 | render_joined.py r3 (after envelope fix) | see log | logs/render_joined_r3.log | 02:18 | 02:22 | JOINED_RENDER_OK, 5 PNGs (final set) |
| guard | memguard.ps1 (kills any freecadcmd over 40 GB private) | first launch 44916 died at once (detached Start-Process); relaunched as a background task 01:30 | logs/memguard.log | 01:30 | 05:30 | running |
| 7 | watch.ps1 on probe_topend_6a (90 min no TOPEND6A_STAGE / 40 GB / 4 h) | on 28812 | logs/probe_6a_watch.log | 01:30 | | running; insertion step output_carrier_sub-assembly took 62 min (152 s to 3897 s) |
| 7 | freecadcmd tests/probes/probe_top_ring.py | 25484 | logs/probe_top_ring.log | 01:04 | 01:22:58 | TOP_RING_CHECK_OK, fails 0, worst bridge_90 to te_motor_envelope_n23_90 10.0 at load (= g_min); by_design_overlap 6 stacked laps at 0.12 mm3 each (was 3 at 0.043) |
| fix | geometry samples (ring members -> te_psru_housing), planet meshes_with, record tight bbox (record_bbox_tight.py) | fg | logs/record_bbox.log | 04:05 | 04:09 | RECORD_BBOX_OK 4 parts |
| 1 | te_assemble.py r3, root rewrite, root export r3 | fg | logs/te_assemble_r3.log, root_export_r3.log | 04:09:39 | 04:12:13 | TE_ASM_OK 263 links, join_dz 1832.390; ROOT_LINKS_OK 542 of 542; ROOT_STEP_OK 144.7 MB (final) |
| 7 | probe_topend_6a.py r2 (I4, I5, meshes_with in) | 36252 | logs/probe_6a_r2.log | 04:08 | about 06:30 | killed 05:39:54 by its watchdog (90 min without a stage line, in the output carrier insertion: distance-first on every insertion pair); insertion now common-only (I5 dist=False) |
| 7 | probe_topend_6a.py r3 | 31860 | logs/probe_6a_r3.log | 05:42 | 08:21:17 | TOPEND_6A_OK 29 parts, 17 neighbour pairs, 6 insertion steps, 9639 s, peak 12.7 GB; s6a 17 passed, TE-6A8 red (5 guard timeouts) |
| ctrl | geartree_control.py red3 (I6 red) | see log | logs/geartree_control_red3.log | 08:24:49 | 11:28 | AttributeError fallback_pair (red). Its `import probe_topend_6a` ran the full probe main (env TOPEND6A_NO_MAIN not set): an unplanned full probe_topend_6a run, same probe code as r3 (I6 not in), rewrote results/probes/topend_6a.json at 11:28:01 (run_started_epoch 1797092689) |
| ctrl | geartree_control.py final | 13976 | logs/geartree_control_final.log | 11:28:32 | killed 11:40:52 | same import defect; killed per orchestrator ruling |
| ctrl | fallback_control.py (fast fixture, TOPEND6A_NO_MAIN=1) | fg | logs/fallback_control.log | 11:46:40 | 11:46:46 | FALLBACK_CONTROL_OK 5.7 s (I6 green) |
| 7 | probe_topend.py r4 | see log | logs/probe_topend_r4.log | 04:12 | 06:16:19 | TOPEND_PROBE_OK 34453 internal pairs, 7431.7 s; s4/s6 66 passed, 1 red: TE-M3 19 of 22 gear pairs (te_drill_flange record lost instance meshes_with in te_6a_common.merge_record) |
| fix | merge_record keeps earlier instance extras; te_drill_flange meshes_with restored (te_pinion_drill_090/210/330, from 6c19288) | fg | | 06:20 | 06:21 | |
| 7 | probe_topend.py r5 | 44644 | logs/probe_topend_r5.log | 06:18:51 | 08:24:52 | TOPEND_PROBE_OK 29 parts, 34453 internal pairs, 7554.8 s; over 0, unresolved 0, 71 of 71 declared fits ok, 22 gear pairs (final) |

## 6. Design-changing findings
None. All fixes are record, proxy or probe defects. Geometry changed only on te_motor_envelope (n23 relief opened to the corner, 226.6 mm3 less keep-out per motor).

## 7. Open
1. TE-6A8: rerun probe_topend_6a (about 2.7 h) to exercise I6 on the 6 timed-out rows. Needs the orchestrator's go.
2. Control scripts that import probe_topend_6a must set TOPEND6A_NO_MAIN=1 (geartree_control.py import removed; fallback_control.py sets it).
3. Six loose cone parts and a block sit on the floor beside the base in Sean's assembly (joined_iso.png); Sean's links, not ours.

## 8. Files changed (uncommitted; the orchestrator commits)
- Code: build_parts/pd_te_psru_housing.py, pd_te_motor_envelope.py, pd_te_planet_out.py, te_geo_psru.py, te_6a_common.py, te_b2_common.py; tests/probes/probe_topend.py, probe_topend_6a.py, make_topend6a_controls.py; tests/test_topend.py; research/quinn/cr_scratch/step12.6.5_probe/run_fcstd_per_part.py, sun_record.py.
- Scratch (new): research/quinn/cr_scratch/step12.6.6a_integration/{render_joined.py, root_check_export.py, record_bbox_tight.py, geartree_control.py, fallback_control.py, watch.ps1, memguard.ps1, logs/}.
- Data: parts_cache/topend/te_psru_housing.json, te_motor_envelope.FCStd/.json, te_planet_in.json, te_planet_out.json, te_backcap.json, te_drill_flange.json, te_spider_out.json; output/topend/te_motor_envelope.step, topend_assembly.FCStd, jig_with_topend.FCStd; root jig_with_topend.FCStd; results/topend/assembly_ledger.json, geometry_samples.json, geometry_samples_psru.json; results/probes/topend.json, topend_6a.json, topend_fcstd.json, topend_fcstd_parts/*.json, top_ring_check.json, topend_geartree_control.json, topend_6a_fallback_control.json; output/step8/top_ring_check.step (probe_top_ring output).
- Renders (new): output/topend/renders/12.6.6a/joined_{iso,front,topend_iso,section,section_iso}.png, joined_render_log.txt.
- Not for commit (over 100 MB): jig_with_topend.step (144.7 MB), output/topend/topend_assembly.step (132.8 MB).
