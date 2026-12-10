Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "70 s to about 4 s per 30-6060 part" | Sketch plus Pad now takes about 4 s. The whole script takes 25.8 s (t_stem) and 26.3 s (t_crossbar), 36 to 39 s with five builds in parallel. cProfile of pd_t_stem main(): 8.5 s build_profile of the reference solid (fuse), 6.0 s YAML load of params.yaml, 10.1 s in `save` (9.1 s in the xor `cut` of the end-of-build check). Before: 70 s | MEASURED |
| 2 | "Revolution ReferenceAxis: fix the jackscrew axis reference" | Fixed by removing the construction line: the sketch AttachmentOffset carries the screw pitch radius (205) so the screw axis is the sketch V_Axis, a fixed name. Profile x is the distance from the axis. One edit moves the pitch radius. Reload check: `ReferenceAxis` of Screw is `V_Axis` for a, b, c | MEASURED |
| 3 | "holder: DoF stays 0" | holder TubeProfile DoF 0 after the change (p8_r unpinned, named Angle `cone_alpha` 10 deg between the V axis and the closing line P8-P0). Sketcher solved the form `Constraint("Angle", -2, 1, geo, 2, +alpha)`; the Loftsman's order (geo, 2, -2, 1, +alpha) solved to the mirrored cone (r 96.2474 at the top) and the geo-first start-point form fails (rc -1) | MEASURED |
| 4 | "FP-9 and FP-10 red first" | On the real pilot parts the FP-9 and FP-10 rows are green on the pre-fix FCStds (geometry was right; the pre-fix preflight and probe could not see a fault). Red is shown on (a) the five planted faults and the cause controls through the pre-fix `preflight_check`, (b) the real-part rows against the committed pre-fix probe file (no xor, no feature record) | MEASURED |
| 5 | "params.yaml slice hash" | The Body stores ParamsSlice (JSON of every key `common.get` read), ParamsSha256 (sha256 of that text), RefVolume, RefCog, RefMin. 26 to 57 keys per part | MEASURED |

Resume note: edits kept from the stopped agent

Judged complete and correct against the brief, kept unchanged: build_parts/common.py (`_baked`, `_slice_now`, `preflight_check` with xor, centre of mass, bbox minimum, exact feature names, cause report; `_ArcPoly`, `_corner`, `_loop`, arc-based `_rounded_square` and `_tube`, `build_profile.face`), build_parts/step8pd.py (`common.get` recorder, `direction_problems`, `pad` and `pocket` without `reverse`, Hole `Reversed = False`, `from_face` with list `addGeometry` and one Block per edge, `save` with Ref* and ParamsSha256, `_reload_check`), pd_jackscrew.py, pd_t_stem.py, pd_t_crossbar.py, tests/probes/probe_step8_fcstd.py, tests/probes/make_step8_fcstd_controls.py, tests/test_freecad_finder.py (F7 rows), tests/test_step8_fcstd_parity.py rows FP-9 to FP-12 and controls, the five pilot FCStds, output/step8/t_stem.step and t_crossbar.step, parts_cache/step8/t_stem.json and t_crossbar.json. The two probe results were regenerated in this spawn.
Redone or added in this spawn: `fp10` and `fp11` fail when the probe has no feature or sketch record (a pre-fix probe passed FP-10 vacuously); `step8pd.poly(free=)` and `PartBuild.angle_to_axis`; pd_holder.py (phase 2); a clean red run on the pre-fix code; rebuild of all six FCStds with the final code; probe, parity, finder, release and params_bom reruns.

Results

Red run (pre-fix `common.py` and `step8pd.py` from commit 465fa30 copied over the working files, restored after, md5 checked; log D:/Unleashed Robotics/_scratch/cutjig/m875_w4_preflight_fix/red2/red.log):
- Rows on the pilot parts and the controls: 17 failed, 47 passed. Failed: planted_zero (TypeError on `expected_shape`), planted_fault_fires_preflight x5 (rev, rot, notch, hole, shift), params_changed, fcstd_edited, cancelling_params_and_fcstd_edits, build_time_direction_invariant, stored_hash, F7 x6 (volume 5e-5, bbox 1e-3 absolute, prefix feature name, zero control xor, shifted reference, expected_com and expected_min).
- Real-part FP-9, FP-10, FP-11 rows against the committed pre-fix probe file (STEP8_FCSTD_PROBE=red2/old_probe.json): 30 failed (10 each).
- Planted FP-9 rows (probe xor) fire on all five faults on both code versions; xor ratios: reversed pad 2.0, rotated 180 deg 0.390, flipped notch 0.0196, deleted hole 0.0134, 0.5 mm shift 0.1017; zero controls 0.0.

Green run (final code, this spawn):
- Pilot parity rows and controls (tests/test_step8_fcstd_parity.py, pilot filter): 134 passed.
- tests/test_freecad_finder.py: 33 passed. tests/test_release_check.py: 40 passed. tests/test_params_bom.py: 213 passed in 181 s; no test moved (profile area and volume pins are tolerance-based; the +0.0044 % does not cross one).
- Probe results/probes/step8_fcstd.json (34 s): every pilot instance xor 0.0 except holder 3.50e-07 (0.583 mm3, the counterbore starts 0.01 mm lower in the primitive; limit 1e-5); every Pad, Pocket, Hole Reversed False, Midplane False, half_space_ok and dv_sign_ok True; every sketch DoF 0; every Revolution ReferenceAxis `V_Axis`; ParamsSha256 stored in all six.

Build times (freecadcmd, per part script): washer 3.9 s, descent_pad 6.0 s, jackscrew 5.3 s, t_stem 25.8 s, t_crossbar 26.3 s, holder 5.1 s. Five parts in parallel: 38.7 s wall. Before: t_stem 70 s, t_crossbar 66 s.

Volume change from the true R 2.0 arcs (output/step8 JSON volume_mm3): t_stem 589831.286 to 589857.274 (+25.99 mm3, +0.0044 %); t_crossbar 871924.51 to 871962.927 (+38.42 mm3, +0.0044 %). No extent moved. Logged preflight divergence on t_stem (volume -4.41e-05, xor 4.406e-05 against the arc reference) authorized and rebuilt through STEP8_PD_REBUILD=1; the same for t_crossbar. After the rebuild the five parts read "match" with stored params hash and xor 0.

STEP8_PARTS=frame_t build: exports t_stem, t_crossbar, t_joint, foot_saddle (log step8_frame_t.log). t_joint and foot_saddle outputs were byte-restored from the scratch copy taken before the run (pre_frame_t/); git shows only t_stem.step and t_crossbar.step changed.

Section sketches: frozen catalogue profile, 292 edges, one Block each, DoF 0, label text on the sketch (Label2) names Pad Bar.Length and the AttachmentOffset as the edit handles.

jackscrew: regenerated now to prove the V_Axis reference through save and reload (build step `_reload_check` and FP-12). It is regenerated again after the S-4 apply (bar 841.72).

Phase 2 (holder): D-1 hand-back present (step8.75_engineer_holder_d1.md). pd_holder.py: `p8_r` pin dropped, named Angle `cone_alpha` (10 deg from `cone.alpha`) added, DoF 0. holder.FCStd rebuilt with STEP8_PD_REBUILD=1 (authorized by DN 63 (m) and Loftsman finding 5), volume 1663847.976, FP-9 xor 3.50e-07 against the D-1 STEP and JSON, FP-10 and FP-11 green. The pre-rebuild holder had no stored record ("params absent" in the preflight line).

Problems found outside the file set
- tests/test_step8_fcstd_parity.py FP-9 to FP-12 rows are parametrized over all 34 designs; the 28 designs without a PartDesign Body stay red until their conversion. The pilot filter above selects the six converted parts.
- Rows of the plan that quote tolerances (FP-5 0.1 %, FP-6 0.1 %) stay as the cheap gate; the preflight tolerance is now 1e-5 volume and 1e-3 mm.
- parts_cache/step8/holder.20261209-180228.FCBak and ignored FCBak files from D-1 remain.

Files changed

build_parts/common.py, build_parts/step8pd.py, build_parts/pd_jackscrew.py, build_parts/pd_t_stem.py, build_parts/pd_t_crossbar.py, build_parts/pd_holder.py, tests/probes/probe_step8_fcstd.py, tests/probes/make_step8_fcstd_controls.py, tests/test_step8_fcstd_parity.py, tests/test_freecad_finder.py, parts_cache/step8/{washer,descent_pad,t_stem,t_crossbar,jackscrew,holder}.FCStd, parts_cache/step8/{t_stem,t_crossbar}.json, output/step8/{t_stem,t_crossbar}.step, results/probes/step8_fcstd.json, results/probes/step8_fcstd_controls.json, research/sean/cr_scratch/step8.75_engineer_preflight_fix.md. pd_washer.py, pd_descent_pad.py and step8_pd_build.py unchanged (no `reverse` argument used).
