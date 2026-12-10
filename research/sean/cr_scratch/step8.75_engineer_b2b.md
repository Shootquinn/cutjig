Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "anchor_block (6), loadcell_carrier (3)" | anchor_block.json holds 6 instances: anchor_block_a/b/c (42458.064 mm3 each) and anchor_cover_a/b/c (14611.246 mm3 each). One FCStd, 6 Bodies. loadcell_carrier: 3 Bodies (64708.354 mm3 each) | MEASURED |
| 2 | "Booleans where a sketch cannot express the feature" | Zero Boolean tool shapes. Every feature is a Pad, Pocket or Hole from a sketch. `PartBuild.tool()` unused | MEASURED |
| 3 | "both moved -5 by the S-4 apply" | Block z_S 1118.99 to 1141.99, cover 1141.99 to 1148.99 (JSON bbox, `dims()["an_z"]` 1118.99 to 1148.99). Carrier z_S 1093.99 to 1141.99 per DN 63 (r). The scripts read these from `lift_stack.dims` and Quinn's boxes, no literal z | MEASURED |
| 4 | Feature text in anchor_block.json: "block 56 x 42 x 23 (z_S 1123.99 to 1146.99)", "z_S 1128.99 / 1141.99" | Stale by 5: the solids stand at 1118.99 to 1141.99; carrier taps at z_S 1123.99 / 1136.99 (`loadcell.carrier_bolt_z` + D). The geometry is right; the JSON text in `lift_stack.export` was not updated by the S-4 apply. Not touched (outside file set) | MEASURED |
| 5 | Parity tolerances (volume and bbox 0.1 %) | Result is at the floor: volume delta 0.0000 mm3 on 9 of 9 instances, XOR ratio 0.0, COM and bbox-minimum deltas at most 6.9e-11 mm (limits 1e-5 and 1e-3) | MEASURED |
| 6 | Helper to be written in step8pd_ext_b2b.py | One helper: `off_flip_x` (same as step8pd_ext_b2a.off_flip_x, which is a single-use file of another batch; copied, not imported) | MEASURED |

Files written

- build_parts/pd_anchor_block.py, build_parts/pd_loadcell_carrier.py, build_parts/step8pd_ext_b2b.py
- parts_cache/step8/anchor_block.FCStd (163,118 bytes), parts_cache/step8/loadcell_carrier.FCStd (94,609 bytes)
- Logs and probe: D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b2b/ (logs/pd_*.log, probe_b2b.json, probe.log, pytest.log)
- step8pd.py, common.py, params.yaml, tests, results/probes/step8_fcstd.json untouched.

Run-all and evidence

- `STEP8_PD_PARTS="anchor_block,loadcell_carrier" python build_parts/step8_pd_build.py` (venv python): both OK, `STEP8_PD_BUILD_OK`, 9.2 s wall; sentinels `STEP8_PD_OK anchor_block 6 bodies ... 5.4 s` and `STEP8_PD_OK loadcell_carrier 3 bodies ... 3.2 s`; both FCStd mtimes newer than the launch (A.15). No FCStd existed before, so the preflight line reads "no FCStd, build from params". The end-of-build check (feature list, Tip, valid, one solid, equality with the primitive solid) passed for all 9 Bodies.
- Probe: `STEP8_FCSTD_OUT=.../probe_b2b.json freecadcmd tests/probes/probe_step8_fcstd.py` gave `STEP8_FCSTD_PROBE_OK 34 parts, 24 FCStd found 152.6 s` (the machine was loaded by other agents).
- `STEP8_FCSTD_PROBE=.../probe_b2b.json pytest tests/test_step8_fcstd_parity.py -k "anchor_block or anchor_cover or loadcell_carrier"`: 85 passed, 2413 deselected (FP-1 to FP-12 for both parts, 9 instances).
- JSON record mtimes at start and end identical: anchor_block.json 2026-12-09 23:14:36, loadcell_carrier.json 2026-12-10 01:47:02. No rerun needed.

anchor_block (6 Bodies, Body.Placement = column azimuth a 150, b 30, c 270; sketches in the column frame, absolute s)

anchor_block_<x> feature tree (6): 
| Feature | Type | Sketch (named constraints) | Value |
|---|---|---|---|
| Block | Pad | BlockOutline on XY at z 1118.99: p0..p3 `_s`, `_t` (s 177 to 233, t -21 to 21) | length 23.0 |
| SeatPocket | Pocket | SeatCentre at z 1141.99: seat_d 26, seat_x 205, seat_y 0 | length 16.0 (7000 pair, 2 x 8) |
| ShoulderBore | Hole, through all | ShoulderCentre at z 1125.99 (seat floor): sh_d 20, sh_x 205, sh_y 0 | through |
| CoverTaps | Hole, 10 deep | CoverTapCentres at z 1141.99: c0..c3 `_d` 3.3, `_x` 205 +- 15, `_y` +- 14 | depth 10 |
| MotorTaps | Hole, 8 deep | MotorTapCentres at z 1118.99, sketch turned over (normal -z): m0..m3 `_d` 2.5, `_x` 205 +- 15.5, `_y` +- 15.5 | depth 8 |
| CarrierTaps | Hole, 14 deep | CarrierTapCentres on XZ: k0..k3 `_d` 3.3, `_x` 205 +- 23.5, `_y` z_S 1123.99 / 1136.99 | depth 14 (13 into the flank, 1 mm overshoot of the primitive tool) |

anchor_cover_<x> feature tree (3): Cover (Pad of CoverOutline at z 1141.99, length 7.0), CoverBore (Hole through all, bore_d 16 at s 205), CoverHoles (Hole through all, h0..h3 `_d` 4.5 at 205 +- 15, t +- 14).

Every sketch vertex and circle centre pinned and named; DoF 0 on all 15 sketches per column triple (probe: 0 on every sketch). Carrier taps: the XZ sketch normal is -t and Hole cuts toward -normal, so the sketch sits at the lower-t end of the tool: for column b and c (SIDE_CARRIER -1) it is the flank (t -22), for column a (+1) it is the inner end (t 8) and the hole is drilled outward; same convention as pd_loadcell_seat and pd_cleat_block. Depth and diameter are the Hole properties.

| Instance | JSON vol | FCStd vol | dV | XOR ratio | COM delta mm | bbox-min delta mm | bbox (JSON vs FCStd) |
|---|---|---|---|---|---|---|---|
| anchor_block_a | 42458.064 | 42458.064 | 0.0000 | 0.0 | 6.9e-11 | 6.8e-11 | equal to 3 decimals |
| anchor_block_b | 42458.064 | 42458.064 | 0.0000 | 0.0 | 1.0e-11 | 1.2e-11 | equal |
| anchor_block_c | 42458.064 | 42458.064 | 0.0000 | 0.0 | 1.4e-12 | 3.9e-14 | equal |
| anchor_cover_a | 14611.246 | 14611.246 | 0.0000 | 0.0 | 6.2e-11 | 6.8e-11 | equal |
| anchor_cover_b | 14611.246 | 14611.246 | 0.0000 | 0.0 | 9.1e-12 | 1.2e-11 | equal |
| anchor_cover_c | 14611.246 | 14611.246 | 0.0000 | 0.0 | 2.3e-13 | 3.9e-14 | equal |

FP-1 to FP-10 green on all six (valid True, 1 solid, Body with Tip = last feature, every Pad/Pocket/Hole Reversed False, half_space_ok and dv_sign_ok True, DoF 0). Build 5.4 s; file 163,118 bytes (159.3 KB).

loadcell_carrier (3 Bodies, Body.Placement = column azimuth; SIDE_CARRIER a +1, b -1, c -1; cell_shift per column)

| Feature | Type | Sketch (named constraints) | Value |
|---|---|---|---|
| Web | Pad | WebProfile on YZ at s 177 (normal +s): 6-vertex stepped (t, z) profile p0..p5: pad |t| 21 to 23 at z 1118.99 to 1141.99, web |t| 23 to 33 at z 1093.99 to 1141.99 | length 56.0 (s 177 to 233) |
| Foot | Pad | FootProfile on YZ at s 174: rectangle f0..f3, |t| 23 to 62 + cell_shift (to 103 for a, b, c as built), z 1093.99 to 1103.99 | length 52.0 (s 174 to 226) |
| BoltHoles | Hole, 14 deep | BoltCentres on XZ: b0..b3 `_d` 4.5, `_x` 205 +- 23.5, `_y` z_S 1123.99 / 1136.99 | depth 14 (|t| 20 to 34, through pad and web) |
| CellHoles | Hole, through all | CellHoleCentres on XY at z 1103.99: e0, e1 `_d` 6.6, `_x` 202 / 215, `_y` +- (47 + cell_shift) | through the foot |

Web and foot are two Pads because their s ranges differ (177 to 233 against 174 to 226). DoF 0 on all 12 sketches.

| Instance | JSON vol | FCStd vol | dV | XOR ratio | COM delta mm | bbox-min delta mm | bbox |
|---|---|---|---|---|---|---|---|
| loadcell_carrier_a | 64708.354 | 64708.354 | 0.0000 | 0.0 | 6.8e-11 | 6.7e-11 | equal to 3 decimals |
| loadcell_carrier_b | 64708.354 | 64708.354 | 0.0000 | 0.0 | 9.2e-12 | 1.7e-11 | equal |
| loadcell_carrier_c | 64708.354 | 64708.354 | 0.0000 | 0.0 | 1.4e-12 | 8.0e-13 | equal |

FP-1 to FP-10 green on all three. Build 3.2 s; file 94,609 bytes (92.4 KB).

Boolean tool shapes: none. Anything the primitive built that a sketch could not express: nothing. The primitive's 1 mm tool overshoots are either kept as Hole depth (carrier taps 14 = 13 + 1; carrier bolt holes 14 = 20 to 34) or dropped where the tool ends outside the stock (M3 and cover M4 taps start at the stock face; seat D26 and cover bores through all), with equal results (XOR 0.0). The D20 shoulder bore of the primitive runs to the seat floor + 0.01; here a through-all Hole from the seat floor, same solid.

Helper candidates for step8pd
- `off_flip_x(u, v, n)` (step8pd_ext_b2b.py, identical to step8pd_ext_b2a.off_flip_x): AttachmentOffset for a sketch turned over about its x axis; used for the M3 taps drilled up from the block underside. Two batches now use it: fold into step8pd.
- A "drill from the lower-t end" convention for XZ-plane holes is repeated in seat, cleat_block, anchor_block and carrier (`t_start = lower end`, n = -t_start): a helper `xz_hole_offset(t0, t1)` returning the offset and the depth would remove four copies.

Notes outside the file set
- parts_cache/step8/anchor_block.json `features` text is 5 mm stale (see Corrections 4); the generator is `lift_stack.export` (lines 288 to 293).
- results/probes/step8_fcstd.json (the repo probe) does not yet contain these two parts; the other agents' run and the default probe file are theirs. FP-8 (probe not stale) reads the repo probe file and goes red against the new FCStd mtimes until it is rerun.
