Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | roller_carrier "KRE32 M12 stud collar" | The primitive builds a D20 x 1 boss (`stabilizer.carrier_boss`) around a D15 H7 bore at r 92.2 (`stabilizer.stud_d`); no M12 thread, no collar solid. The M12x1.5 stud and the 22 N m nut are outside the part (feature text only). Two M4 tap-drill holes D3.3 at r 104, t +-23 | MEASURED |
| 2 | link_socket "6 instances at different positions" | Positions: azimuth 90, 210, 330 (`link.angle`) x top (z 1699.39 to 1744.39, bores open downward, inserts on the ring face up) and bot (z 1002.39 to 1047.39, bores open upward, inserts on the stabilizer face down). Bodies carry the azimuth in Body.Placement; sketches are in the link frame (s radial, t tangential); the 6 sockets are 3 mirror-free pairs, so no instance is a mirror | MEASURED |
| 3 | link_pipe "two per position" | Two per azimuth at t -20 and +20 (`link.pipe_pitch` 40), r 150 (`link.radius`), z 1012.39 to 1734.39 (`link.pipe_cut_length` 722), instance ids link_pipe_<az>_<k> | MEASURED |
| 4 | "Boolean tool shapes where a sketch cannot express" | None needed in the batch. Zero PartDesign::Boolean. `PartBuild.tool()` unused | MEASURED |
| 5 | "Hole" for all drilled features | Bores of link_socket are Pockets (D26.97 x 35, two circles); insert holes and roller_carrier holes are Hole features. Hole depth for inserts is 8 (the primitive tool spans 8 from the ring face plus 1 mm outside the part) | MEASURED |
| 6 | JSON mtimes | roller_carrier, link_pipe, link_socket JSON record mtimes identical at start and end (11:12:17 to 11:12:22 on 2026-12-09). No regeneration during the run | MEASURED |

Result: 3 parts, 15 Bodies, all green. `STEP8_FCSTD_PROBE=<probe_b3a.json> pytest tests/test_step8_fcstd_parity.py -k "roller_carrier or link_pipe or link_socket"`: 141 passed, 2354 deselected (FP-1 to FP-12 for the three parts). Probe written to D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b3a/probe_b3a.json (sentinel STEP8_FCSTD_PROBE_OK); results/probes/step8_fcstd.json untouched. Run-all: `STEP8_PD_PARTS="roller_carrier,link_pipe,link_socket" python build_parts/step8_pd_build.py`, STEP8_PD_BUILD_OK, 7.3 s wall, logs in D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b3a/logs/. No FCStd existed before (no preflight stop); every first-build line reads "no FCStd, build from params".

Parity (probe against the JSON record and the STEP instance; xor = |STEP xor FCStd| / |STEP|)

| Instance | Volume mm3 | dV vs JSON | max bbox delta mm | XOR ratio | COM delta mm | bbox-min delta mm | sketch DoF | Tip |
|---|---|---|---|---|---|---|---|---|
| roller_carrier_a | 13207.239 | +0.0001 | 0.00047 | 0 | 2.1e-11 | 1.6e-11 | 0,0,0,0 | TappedHoles |
| roller_carrier_b | 13207.239 | +0.0001 | 0.00047 | 0 | 2.5e-12 | 2.9e-13 | 0,0,0,0 | TappedHoles001 |
| roller_carrier_c | 13207.239 | +0.0001 | 0.00000 | 0 | 1.3e-12 | 2.3e-13 | 0,0,0,0 | TappedHoles002 |
| link_pipe_90_0 | 154933.711 | +0.0003 | 0.00000 | 0 | 2.3e-13 | 1.1e-13 | 0 | Pipe |
| link_pipe_90_1 | 154933.711 | +0.0003 | 0.00000 | 0 | 2.3e-13 | 1.1e-13 | 0 | Pipe001 |
| link_pipe_210_0 | 154933.711 | +0.0003 | 0.00049 | 0 | 6.6e-11 | 6.6e-11 | 0 | Pipe002 |
| link_pipe_210_1 | 154933.711 | +0.0003 | 0.00049 | 0 | 6.6e-11 | 6.6e-11 | 0 | Pipe003 |
| link_pipe_330_0 | 154933.711 | +0.0003 | 0.00049 | 0 | 8.8e-12 | 8.8e-12 | 0 | Pipe004 |
| link_pipe_330_1 | 154933.711 | +0.0003 | 0.00049 | 0 | 5.8e-12 | 5.7e-12 | 0 | Pipe005 |
| link_socket_90_top | 206480.709 | +0.0003 | 0.00000 | 0 | 6.8e-13 | 2.1e-14 | 0,0,0 | InsertHoles |
| link_socket_90_bot | 206480.709 | +0.0003 | 0.00000 | 0 | 9.1e-13 | 2.1e-14 | 0,0,0 | InsertHoles001 |
| link_socket_210_top | 206480.709 | +0.0003 | 0.00045 | 0 | 5.6e-11 | 7.7e-11 | 0,0,0 | InsertHoles002 |
| link_socket_210_bot | 206480.709 | +0.0003 | 0.00045 | 0 | 5.6e-11 | 7.7e-11 | 0,0,0 | InsertHoles003 |
| link_socket_330_top | 206480.709 | +0.0003 | 0.00045 | 0 | 2.7e-11 | 3.8e-11 | 0,0,0 | InsertHoles004 |
| link_socket_330_bot | 206480.709 | +0.0003 | 0.00045 | 0 | 2.7e-11 | 3.8e-11 | 0,0,0 | InsertHoles005 |

Bbox deltas of 0.0004 to 0.0005 mm are the 3-decimal rounding of the JSON bbox; against the STEP instance the bbox minimum delta is 1e-10 or less. Every Pad, Pocket, Hole: Reversed False, Midplane False, half_space_ok and dv_sign_ok True. Tip names carry FreeCAD's numeric suffix across Bodies (checks strip it).

Per part

roller_carrier (build_parts/pd_roller_carrier.py, 3 Bodies, Body.Placement = column azimuth a 150, b 30, c 270, sketches in the column frame)
- Features: Pad Chevron (sketch ChevronOutline, 5 vertices, Length 10 = `stabilizer.carrier_thickness`); Pad Boss (sketch BossCircle, D20, Length 1); Hole StudBore (sketch StudCentre, D15, through all, sketch plane on the boss top z 1013.39); Hole TappedHoles (sketch TapCentres, 2 x D3.3, through all, from z 1012.39).
- Sketch handles: ChevronOutline p0..p4 `_s`, `_t` (r 82, 107.3, apex 110.3, half width 28); BossCircle `boss_d`, `boss_x`, `boss_y`; StudCentre `stud_d`, `stud_x`, `stud_y` (92.2, 0); TapCentres `m4_0_d/_x/_y`, `m4_1_d/_x/_y` (104, -+23). Sketch AttachmentOffset carries z 1002.39, 1012.39, 1013.39.
- Boolean tool shapes: none. Build 6.4 s in run-all (2.4 s inside the script). FCStd 68.0 KB (69681 bytes). 19 params keys in ParamsSlice.

link_pipe (build_parts/pd_link_pipe.py, 6 Bodies, Body.Placement = link azimuth 90, 210, 330)
- Features: Pad Pipe (sketch PipeSection, two circles, Length 722). Hollow cylinder as an annulus sketch, no separate bore feature.
- Sketch handles: `od_d` 26.67, `id_d` 20.93 (wall 2.87 = (OD - ID) / 2), `od_x`/`id_x` 150 (r), `od_y`/`id_y` -+20 (t); Pad Pipe.Length 722; AttachmentOffset z 1012.39.
- Boolean tool shapes: none. Build 5.1 s run-all. FCStd 42.4 KB. Quirk: the primitive builds the inner cylinder 1 mm beyond each end; the Pad needs no overshoot, equal volume.

link_socket (build_parts/pd_link_socket.py, 6 Bodies, Body.Placement = link azimuth, sketches in the link frame)
- Features: Pad Block (sketch BlockOutline, s 125 to 175, t +-55, Length 45 = `link.socket_height`); Pocket Bores (sketch BoreCircles, 2 x D26.97 at (150, -+20), Length 35 = `link.socket_depth`); Hole InsertHoles (sketch InsertCentres, 4 x D6.4 at (137.5, -+44), (146.5, -+44), blind depth 8).
- Sketch planes: bot socket: Block at z 1002.39, Bores sketch at z 1047.39 (top face, cuts down), InsertCentres at z 1010.39 (8 above the stabilizer face, cuts down to 1002.39). top socket: Block at z 1699.39, Bores sketch at z 1734.39 (35 above the bottom face), InsertCentres at z 1744.39 (ring face, cuts down 8). All sketch normals +z; no flipped sketches, no Reversed.
- Sketch handles: BlockOutline p0..p3 `_s`, `_t`; BoreCircles `bore0_d`, `bore1_d` (and `_x`, `_y`); InsertCentres `ins0..ins3` `_d`, `_x`, `_y`; Pocket Bores.Length 35; Hole InsertHoles Depth 8.
- Boolean tool shapes: none. Build 7.2 s run-all (3.4 s inside the script). FCStd 107.7 KB. 9 params keys.

Sizes and times: roller_carrier 68.0 KB, link_pipe 42.4 KB, link_socket 107.7 KB, total 218.1 KB; run-all 7.3 s wall with all three in parallel. No FreeCAD process of another agent loaded the CPU during the run (not checked beyond wall time).

Helper candidates for step8pd: none needed; build_parts/step8pd_ext_b3a.py not created. Observed use of existing helpers: `pb.circle` serves Hole centres and annuli, `pb.hole(depth=)` serves blind insert holes without counterbore. Candidate (convenience only): `pb.hole(..., bore=True)` is not required.

What the primitive built that a sketch could not express: nothing. All three parts are sketch plus Pad, Pocket, Hole. Two of them mirror a plane of cut direction: the top socket's bore opens downward and the bot socket's opens upward; both are expressed by placing the Pocket sketch on the face the pocket cuts down from (z0 + 35 for top), keeping every sketch normal +z.

Problems found outside the file set
- link_socket.json carries `print_placement` with empty lists for all six instances (no print orientation recorded); a printed part without a placement entry may fail a print-plan row. Not touched.
- The brief's FP-1 to FP-10 text omits FP-11 (sketch DoF) and FP-12 (Revolution axis); the test file has both. All pass for the batch (FP-12 vacuous: no Revolution).

Files written: build_parts/pd_roller_carrier.py, build_parts/pd_link_pipe.py, build_parts/pd_link_socket.py, parts_cache/step8/roller_carrier.FCStd, parts_cache/step8/link_pipe.FCStd, parts_cache/step8/link_socket.FCStd, research/sean/cr_scratch/step8.75_engineer_b3a.md. params.yaml, step8pd.py, common.py, tests and the JSON records untouched.
