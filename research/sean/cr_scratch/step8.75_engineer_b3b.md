Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | motor_keepout "say if the record marks it as a proxy" | Record: make "keep-out prism (not a part)", material "none". Built as a Body with one Pad. tests/test_step8_fcstd_parity.py ALLOW_FEATURE admits a Part::Feature for it; a Body passes FP-3 as well | MEASURED |
| 2 | top_guide "Boolean tool shapes where a sketch cannot express" | None. Zero PartDesign::Boolean in all three parts. `PartBuild.tool()` unused | MEASURED |
| 3 | top_guide is a cap with holes | The primitive ends with `env_clip`: an intersection with an axis-aligned WORLD box (Quinn's four layout boxes, 0.02 margin inside). In the column frame the walls are skewed half-spaces. Cutting walls: a xmin, ymin; b xmin, ymax; c xmax, ymin, ymax. Removed volume: a 4579.77, b 4579.77, c 142.97 mm3. Built as one Pocket per cutting wall (`SawCut_<wall>`) | MEASURED |
| 4 | clip scope | Five of the seven walls remove a 0.02 mm sliver only (the margin `m = 0.02` of env_clip): a xmin, b ymax, c xmax / ymin / ymax. On c the three slivers are full-face (about 95 mm3 total) and are reproduced; they do not look intended. Reported, not changed | MEASURED |
| 5 | Parity "XOR <= 1e-5" for top_guide | XOR ratio 4.2e-6 (4.1e-6 on c): the FCStd holds +0.848 mm3 more than the STEP. Cause: the primitive D28 relief tool starts 0.01 below the D26 seat top and cuts a 0.01 thick annulus r 13 to 14 (pi x (14^2 - 13^2) x 0.01 = 0.848 mm3, the same overshoot artifact as holder). The Pocket BearingRelief starts at the seat top. Volume delta +0.00042 %. Tolerance not loosened | MEASURED, DERIVED |
| 6 | JSON mtimes | top_guide.json 2026-12-09 14:01:21; liftmotor.json 23:14:37.32; motor_keepout.json 23:14:37.57. Identical at start and end. No rerun needed | MEASURED |
| 7 | "Hole" for the stepped bearing bore | D18 through is a Hole; the D26 seat and D28 relief are Pockets (a Hole carries one counterbore, the stack has two diameters above the through bore) | MEASURED |

Result: 3 parts, 9 Bodies, all green. `STEP8_FCSTD_PROBE=D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b3b/probe_b3b.json pytest tests/test_step8_fcstd_parity.py -k "top_guide or liftmotor or motor_keepout"`: 87 passed, 2411 deselected (FP-1 to FP-12). Probe sentinel STEP8_FCSTD_PROBE_OK, 34 parts, 28 FCStd found, 175.1 s (other agents' FCStd present). results/probes/step8_fcstd.json untouched. Run-all: `STEP8_PD_PARTS="top_guide,liftmotor,motor_keepout" python build_parts/step8_pd_build.py`, STEP8_PD_BUILD_OK, 12.1 s wall; logs D:/Unleashed Robotics/_scratch/cutjig/m875_w6_b3b/logs/. No FCStd existed before (no preflight stop): "no FCStd, build from params".

Parity (xor = |STEP xor FCStd| / |STEP|; COM and bbox-min deltas against the STEP instance, all well inside 1e-3 mm)

| Instance | Volume mm3 | dV vs JSON | XOR ratio | COM delta mm | bbox-min delta mm | sketch DoF | Tip |
|---|---|---|---|---|---|---|---|
| top_guide_a | 201846.241 | +0.848 (+0.00042 %) | 4.20e-06 | 1.2e-04 | 2e-12 | 0 x 8 | SawCut_ymin |
| top_guide_b | 201846.241 | +0.848 | 4.20e-06 | 1.2e-04 | 1e-11 | 0 x 8 | SawCut_ymax |
| top_guide_c | 206283.045 | +0.848 | 4.11e-06 | 1.2e-04 | 2e-14 | 0 x 9 | SawCut_ymax001 |
| liftmotor_a | 85453.797 | 0.000 | 0 | 5e-11 | 4e-11 | 0 x 4 | MountHoles |
| liftmotor_b | 85453.797 | 0.000 | 0 | 1e-11 | 1e-11 | 0 x 4 | MountHoles001 |
| liftmotor_c | 85453.797 | 0.000 | 0 | 1e-13 | 1e-13 | 0 x 4 | MountHoles002 |
| motor_keepout_a | 169982.550 | 0.000 | 0 | 6e-11 | 5e-11 | 0 | Envelope |
| motor_keepout_b | 169982.550 | 0.000 | 0 | 4e-11 | 4e-11 | 0 | Envelope001 |
| motor_keepout_c | 169982.550 | 0.000 | 0 | 1e-13 | 1e-13 | 0 | Envelope002 |

Bbox: every instance equals the STEP bbox minimum to 1e-10 or less; extents agree to the 3-decimal JSON rounding. isValid True, one solid each. Every Pad, Pocket, Hole: Reversed False, Midplane False, half_space_ok and dv_sign_ok True. Hand-checked: top_guide_a bbox x min -258.333, y min 77.520 (the saw cut), top_guide_c bbox y -280.98 to -180.02 (slivers).

Per part

top_guide (build_parts/pd_top_guide.py, 3 Bodies, Body.Placement = column azimuth 150, 30, 270, sketches in the column frame)
- Features: Pad Block (sketch BlockOutline, 6 vertices, s 180 to 281, t -20.8 to 25 for s < 226 and to 30 beyond; sketch at z_S 1902.55, Length 47.16 = guide top 1949.71 less the stop face); Hole BearingBore (BoreCentre, D18 = jackscrew.stop_plate_bore, through all, from the cap top); Pocket BearingSeat (SeatCircle D26 = guide_bearing_od, sketch at the seat top z 1933.55, Length 8 = guide_bearing_width, mid-plane 1929.55); Pocket BearingRelief (ReliefCircle D28, sketch at the cap top, Length 16.16 to the seat top); Hole CapBolts (CapBoltCentres, 4 x D6.6, through all); Hole SwitchTaps (SwitchTapCentres on the XZ plane at t = -20.8, 2 x D2.1 at s 191 / 202, z 1913.16, Depth 8 toward +t); Pocket SawCut_<wall> (one per cutting wall).
- Sketch handles: BlockOutline p0..p5 `_s`, `_t`; BoreCentre `bore_d/_x/_y` (x = 205 screw axis); SeatCircle `seat_d`; ReliefCircle `relief_d`; CapBoltCentres `cap0..cap3` `_d/_x/_y` (s 255 / 276, t -+15); SwitchTapCentres `tap0`, `tap1`; SawCut sketches `<wall>0..3_w/_n` (rectangle on the wall, n = distance from the screw axis to the wall, spun by the wall angle; the label text says edit the four n values together).
- Boolean tool shapes: none. Build 12.1 s run-all (7.8 s alone). FCStd 169.2 KB (165.3 KB reported by run-all). 36 params keys in ParamsSlice.
- The primitive's literals (s 180 / 226 / 281, |t| 20.8 / 30, tap z 1908.0 and s 191 / 202, margin 0.02) are constants in pd_top_guide.py with a comment; the primitive reads them as literals too.

liftmotor (build_parts/pd_liftmotor.py, 3 Bodies, Body.Placement = column azimuth)
- Features: Pad Body (sketch BodyOutline, octagon: 42.3 square with four 4.0 corner chamfers, 8 vertices, sketch at z_S 1034.99, Length 48 = liftmotor.length); Pad Pilot (PilotCircle D22, Length 2); Pad Shaft (ShaftCircle D5, Length 24, sketch on the motor face); Hole MountHoles (MountCentres, 4 x D2.5 on the 31.0 square, Depth 4.5 from the face).
- Sketch handles: BodyOutline p0..p7 `_s`, `_t`; `pilot_d/_x/_y`; `shaft_d/_x/_y`; `m3_0..m3_3` `_d/_x/_y`. Chamfer 4.0 is the difference of vertex pairs (named p-coordinates). Declared NEMA 17 17HS19-2004S1 frame drawn as stock; body length 48 is the DECLARED catalogue maximum.
- Boolean tool shapes: none. Build 7.9 s run-all. FCStd 75.7 KB (77547 bytes). 28 params keys.

motor_keepout (build_parts/pd_motor_keepout.py, 3 Bodies, Body.Placement = column azimuth)
- Features: Pad Envelope (EnvelopeOutline, 4 vertices, 42.3 square on the screw axis, sketch at z_S 987.99 = face 1082.99 less 95, Length 95 = liftmotor.rear_keepout).
- Sketch handles: EnvelopeOutline p0..p3 `_s`, `_t`. Proxy (probe solid, not a part): Body with one Pad.
- Boolean tool shapes: none. Build 5.2 s run-all. FCStd 24.0 KB (24615 bytes). 29 params keys.

Sizes and times: top_guide 169.2 KB, liftmotor 75.7 KB, motor_keepout 24.0 KB (total 265.0 KB per run-all); run-all 12.1 s wall, three in parallel.

Helper candidates for step8pd (build_parts/step8pd_ext_b3b.py)
- `saw_walls(col_deg, axis_st, bb_world, outline_st)`: returns the world walls of an axis-aligned clip box that remove material from a column-frame prism, with the sketch spin and the wall distance from the axis.
- `saw_cut(pb, pd, body, name, axis_st, spin, dist, z_top, depth)`: Pocket `SawCut_<name>` from a pinned, named rectangle in a spun sketch. Candidate for step8pd if another part is clipped to a world box (the layout-envelope clip is also used on other lift-stack parts through `env_clip`).
- Nothing else missing: `pb.circle` serves holes, pockets and annuli; `pb.poly` serves octagon, L outline and rotated rectangles.

What the primitive built that a sketch could not express: nothing. The world-box clip is a sketch feature once drawn on a spun sketch (see correction 3).

Problems found outside the file set
- lift_stack.env_clip margin m = 0.02 leaves 0.02 mm slivers on five faces of top_guide (correction 4); the intent is the two large cuts (a ymin, b xmin). The sliver faces make step files carry five extra faces at 0.02 mm offsets.
- The primitive D28 relief tool overlaps the seat by 0.01 mm (correction 5, +0.848 mm3 in the FCStd). If the XOR budget tightens below 4.2e-6, the primitive overshoot goes (lift_stack.py `zb + bw / 2 - 0.01`).
- top_guide switch-tap sketch assumes SIDE_SWITCH is -1 on every column (asserted in pd_top_guide.py); a +1 column needs a flipped sketch.
- The probe over all 34 parts took 175 s with other agents' FCStd present; the three B3b parts take about 6 s of it.

Files written: build_parts/pd_top_guide.py, build_parts/pd_liftmotor.py, build_parts/pd_motor_keepout.py, build_parts/step8pd_ext_b3b.py, parts_cache/step8/top_guide.FCStd, parts_cache/step8/liftmotor.FCStd, parts_cache/step8/motor_keepout.FCStd, research/sean/cr_scratch/step8.75_engineer_b3b.md. step8pd.py, common.py, params.yaml, tests and the JSON records untouched.
