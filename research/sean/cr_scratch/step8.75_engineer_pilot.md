Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "Pad, Pocket, Revolution, Hole, Chamfer" in the tree | No chamfer exists in any of the six primitive parts; none added (a chamfer would change volume). Features used: Revolution, Pad, Pocket, Hole | MEASURED |
| 2 | "OCCT shapes only as tool shapes through PartDesign::Boolean" for features a sketch cannot express | Every feature of the six parts is a sketch feature. Zero Boolean tool shapes. `PartBuild.tool()` exists in the helper and is unused | MEASURED |
| 3 | "Reuse ... `params()`, `G`, `derived`" | Also reused: `lift_stack.dims/post_pts/pad_bolt_pts/build_pad/build_screw` and `frame_t.build_bars`, loaded under a private module name (the Step 7 guards `__name__ == "<module>"` in washer.py and holder.py run a build if imported by name). The primitive solids built from the same params are the preflight reference | MEASURED |
| 4 | Parity "volume and bbox within 0.1 %" | Result: volume deltas 0.00000 % to 0.00004 %; bbox deltas at most 0.0004 mm (table below). Holder: +0.583 mm3, the counterbore of the insert holes starts at the ring bottom (depth 6.0) where the primitive tool started 0.01 below it | MEASURED |
| 5 | Preflight demonstration | The edit demonstration edits the washer copy (two constraints p1_r, p2_r 86.0588 to 87.5). A params change produces the same divergence report as an FCStd edit, because the reference is rebuilt from current params (see Preflight) | MEASURED, DERIVED |
| 6 | FCStd total "exceeds 20 MB?" | Six files total 524 KB (parts_cache/step8). Junction rule not triggered | MEASURED |
| 7 | Build times (first sequential builds) | washer 0.9 s, jackscrew 1.1 s, descent_pad 1.5 s, holder 1.3 s; t_crossbar 66 s, t_stem about 70 s (412-edge section sketch, one recompute per feature). Run-all of all six, in parallel, with a foreign freecadcmd (PID 4968, 2200 CPU s, not mine) loading the CPU: 91.9 s wall | MEASURED |

Files written

- build_parts/step8pd.py (helper), build_parts/pd_washer.py, pd_descent_pad.py, pd_t_stem.py, pd_t_crossbar.py, pd_jackscrew.py, pd_holder.py, build_parts/step8_pd_build.py
- parts_cache/step8/{washer,descent_pad,t_stem,t_crossbar,jackscrew,holder}.FCStd
- results/probes/step8_fcstd.json (probe over all 34 designs: 6 FCStd found)
- Logs: D:/Unleashed Robotics/_scratch/cutjig/m875_w2_pilot/logs/ (pd_<part>.log, runall.log, probe.log, pytest.log), demo/ (divergence.log, unedited.log, edit_washer.py)
- step8lib.py, common.py, tests, params untouched.

The pattern and its reasons

1. One PartDesign::Body per instance, no App::Link inside a part FCStd.
   - Name and Label equal the JSON instance id (`jackscrew_a`). The probe finds objects by Label; `preflight_check(body=<id>)` finds them by Name; both agree.
   - Mirrored instances cannot share a Body: descent_pad_b is the SIDE_ARM mirror of a and c (its sketch points have the opposite t sign). A negative-scale Link yields a left-handed solid.
   - A Link's placement does not compose with the linked Body's placement (LLM-PLM 2.7). A shared master Body would sit visible at one instance's pose, with the others as Links; one rule for all 34 designs is simpler than "Link when identical, Body when mirrored".
   - Cost: three jackscrews carry three identical sketches (28 KB for the file). Editing one Body changes one instance; preflight is per Body, so the divergence names the instance edited. The build script is the sync path for identical instances.
2. Placement.
   - Column parts: `Body.Placement` = rotation about the jig z axis by the column azimuth (step8col.COL: a 150, b 30, c 270). Sketches and features are in the column frame (s, t, z), the same numbers the primitive code builds before `place()`. `Body.Shape` is in the jig frame; the probe measures the global shape and matches the JSON bbox.
   - Jig-frame parts (washer, holder, t_stem, t_crossbar): `Body.Placement` identity.
   - Heights and offsets: sketch `AttachmentSupport` = an Origin plane of the same Body (FlatFace), `AttachmentOffset` = `pd.off(u, v, n, spin, flip)` carries the height n, the 2D origin shift, an azimuth spin about the sketch normal (key, notches), or a flip (t_stem section faces +y).
3. Naming. Sketches: `<Feature>Profile`, `Outline`, `HalfSection`, `Section30x60`, `BoltCentres`. Features: `Ring`, `TabNotch`, `Tube`, `Key`, `Collar`, `IndexNotch`, `ColletKeyNotch`, `InsertHoles`, `Pad`, `BoltHoles`, `Screw`, `Bar`. FreeCAD appends 001, 002 for repeats across Bodies; the feature-list checks strip trailing digits.
4. Sketch style.
   - Polygons: lines, Coincident joints, every vertex pinned by `DistanceX`/`DistanceY` from the origin, named `<prefix><i>_<axis>` (`p1_r`, `p3_z`, `h0_x`); a zero coordinate is PointOnObject on the axis. Circles: named `<name>_d`, `<name>_x`, `<name>_y`. A human edits a named constraint; the Pad/Pocket Length is the feature property.
   - Revolution profile on the XZ plane, axis `V_Axis` (jig axis) or a pinned construction line `Axis0` (jackscrew, axis at the pitch radius).
   - The 30-6060 section (`step8pd.section_face` + `PartBuild.from_face`): the face of `common.build_profile` transcribed into 412 lines and arcs with 412 Coincident joints. It is not dimensioned (degrees of freedom remain). Open for the Loftsman and Topologist: dimensioning the section is not done in the pilot.
5. Features.
   - Hole: counterbore from the sketch plane (`hole(b, sk, dia, label, depth=None, cbore=(d, depth))`; depth None = ThroughAll). Used in descent_pad (2 x D6.6, D11 x 6.5) and holder (4 x D5 bore 18 deep under a D6.6 x 6 counterbore through the collar).
   - Pocket sketches sit on the far side of the cut and cut toward -normal; the 1 mm overshoot of the primitive tool boxes is kept (`Length = t + 2`).
   - Fillets: none in these parts (5.2.3 order rule untouched).
6. Preflight (LLM-PLM 5.2.1). `PartBuild.preflight(refs)` runs before `newDocument`. With an FCStd present, each Body is compared with the primitive reference solid (same params): volume 0.1 %, bbox extents 0.1 %, feature list and count. Divergence raises `PreflightDivergence`; `pd.run` prints the report and `STEP8_PD_DIVERGED`, writes nothing. `STEP8_PD_REBUILD=1` authorizes the overwrite and prints the divergence list (the logged authorization). End of build: the Body feature list equals the declared list, Tip set, valid, one solid, then `saveAs`, sentinel `STEP8_PD_OK`.
7. Helper API (build_parts/step8pd.py): `PartBuild(part, {iid: [features]})`, `.preflight({iid: ref_solid})`, `.body(iid, placement)`, `.sketch(body, label, plane, offset)`, `.poly(sk, pts, prefix, axes)`, `.axis_line`, `.circle`, `.from_face`, `.pad`, `.pocket`, `.revolve`, `.hole`, `.tool`, `.save()`; module functions `off`, `azimuth`, `section_face`, `load_module`, `run`.
8. One more part in about 20 lines (pd_jackscrew.py, the body of `main`):
```
p = L.params(); LS = pd.load_module("lift_stack"); d = LS.dims(p)             # same derived values as the STEP path
pts = [...]                                                                    # (s, z) half-outline from d[...]
pb = pd.PartBuild("jackscrew", {f"jackscrew_{x}": ["Screw"] for x in "abc"})
pb.preflight({f"jackscrew_{x}": LS.build_screw(p, x) for x in "abc"})          # reference = the primitive solid
for x in "abc":
    b = pb.body(f"jackscrew_{x}", pd.azimuth(LS.C.COL[x]))
    sk = pb.sketch(b, "HalfSection", "XZ")
    pb.poly(sk, pts, "p", ("s", "z")); pb.axis_line(sk, (rj, z_end), (rj, zt), "ax")
    pb.revolve(b, sk, "Screw", ("Axis0",))
pb.save()
```
   Plus the header (HERE/sys.path, imports) and `pd.run(main)` as the last line. New script is picked up by `step8_pd_build.py` by filename `pd_<part>.py`.

Parity table (probe results/probes/step8_fcstd.json against parts_cache/step8/<part>.json)

| Instance | JSON volume mm3 | FCStd volume mm3 | Delta | Max bbox delta mm | isValid | solids | Body, features, Tip |
|---|---|---|---|---|---|---|---|
| washer | 2192.124 | 2192.124 | +0.000 (+0.00002 %) | 0.0002 | True | 1 | Body, 2, TabNotch |
| descent_pad_a | 5588.224 | 5588.224 | +0.000 (0.00000 %) | 0.0004 | True | 1 | Body, 2, BoltHoles |
| descent_pad_b | 5588.224 | 5588.224 | +0.000 (0.00000 %) | 0.0004 | True | 1 | Body, 2, BoltHoles001 |
| descent_pad_c | 5588.224 | 5588.224 | +0.000 (0.00000 %) | 0.0000 | True | 1 | Body, 2, BoltHoles002 |
| t_stem | 589831.286 | 589831.286 | +0.000 (0.00000 %) | 0.0000 | True | 1 | Body, 1, Bar |
| t_crossbar | 871924.510 | 871924.510 | +0.000 (0.00000 %) | 0.0000 | True | 1 | Body, 1, Bar |
| jackscrew_a | 123138.745 | 123138.745 | +0.000 (0.00000 %) | 0.0002 | True | 1 | Body, 1, Screw |
| jackscrew_b | 123138.745 | 123138.745 | +0.000 (0.00000 %) | 0.0002 | True | 1 | Body, 1, Screw001 |
| jackscrew_c | 123138.745 | 123138.745 | +0.000 (0.00000 %) | 0.0000 | True | 1 | Body, 1, Screw002 |
| holder | 1618371.369 | 1618371.952 | +0.583 (+0.00004 %) | 0.0002 | True | 1 | Body, 6, InsertHoles |

pytest (`tests/test_step8_fcstd_parity.py -k "washer or descent_pad or t_stem or t_crossbar or jackscrew or holder or FP8 or control"`, venv): `76 passed, 1337 deselected in 2.63s` (FP-1, FP-2 for 6 parts; FP-3 to FP-7 for 10 instances; FP-8; 13 controls). Probe: `STEP8_FCSTD_PROBE_OK 34 parts, 6 FCStd found 6.4 s`. The other 28 designs stay red (FP-1 FCStd MISSING).

Preflight divergence demonstration (copy at D:/Unleashed Robotics/_scratch/cutjig/m875_w2_pilot/demo/washer.FCStd; repo file untouched)

1. Edit on the copy (edit_washer.py): sketch RingProfile, constraints `p1_r` and `p2_r` 86.0588 to 87.5, recompute, save. Copy volume 3205.749.
2. `STEP8_PD_DIR=<demo> freecadcmd build_parts/pd_washer.py` printed:
```
STEP8_PD_DIVERGED
PREFLIGHT DIVERGENCE (LLM-PLM 5.2.1: the FCStd wins; the script did not write):
  - volume 3205.75 vs expected 2192.12
  - bbox X extent 175 vs expected 172.118
  - bbox Y extent 175 vs expected 172.118
  body washer, FCStd mtime 1796852712.7668183
  Sync params from the FCStd, or set STEP8_PD_REBUILD=1 to authorize an overwrite (logged).
STEP8_PD_FAIL
```
   No `STEP8_PD_OK`; the copy is not rewritten.
3. Unedited copy, same command: `PREFLIGHT washer/washer: match (volume 2192.124, 2 features)` then `STEP8_PD_OK washer 1 bodies washer:2192.124 15.4 KB 0.6 s` (log demo/unedited.log).
4. Run-all over the six existing FCStds printed `match` for all 10 Bodies, then rebuilt (logs/pd_<part>.log).
5. Limit: the reference is rebuilt from current params, so a params change on an unedited FCStd prints the same divergence. The report cannot tell the two causes apart; the remedy text names both. Feature-name checks use the declared list; a renamed feature passes if the base name matches.

Run-all command

```
cd "D:/Unleashed Robotics/cutjig"
TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" PYTHONDONTWRITEBYTECODE=1 \
STEP8_PD_LOG_DIR="D:/Unleashed Robotics/_scratch/cutjig/m875_w2_pilot/logs" STEP8_PD_PARTS="washer,descent_pad,t_stem,t_crossbar,jackscrew,holder" \
"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" build_parts/step8_pd_build.py
```
Plain python (not freecadcmd). One `freecadcmd build_parts/pd_<part>.py` per part, `STEP8_PD_JOBS` parallel (default 6), freecadcmd from `common.freecadcmd_path()`. Per part OK = log line `STEP8_PD_OK <part>` and FCStd mtime after launch; final `STEP8_PD_BUILD_OK`. Result: all six OK, 524.1 KB, 91.9 s wall; the bars (85 and 92 s) dominate. Then the probe: `freecadcmd tests/probes/probe_step8_fcstd.py`.

Geometry that could not be a sketch feature (Boolean tool shapes)

None among the six. Features that needed a deliberate form:
- Washer notch, holder index notch, collet-key notch: Pocket from a spun rectangle sketch (offset spin = azimuth), 1 mm overshoot as in the primitive tool.
- Holder key: Pad of a spun rectangle (starts 1 mm inside the tube wall).
- Holder collar: Pad of a two-circle annulus.
- 30-6060 section: sketch transcription of the primitive face (arcs and lines); not dimensioned.
- Thread, helix, taper-by-sweep: none in these parts. Expect Boolean tools in B6 (wingnut thread, collet slits are patterns) and B5 (stand_receiver thread).

Sizes and times

| File | KB |
|---|---|
| washer.FCStd | 15.4 |
| jackscrew.FCStd | 27.9 |
| descent_pad.FCStd | 43.8 |
| holder.FCStd | 59.3 |
| t_stem.FCStd | 184.0 |
| t_crossbar.FCStd | 193.7 |
| total | 524.1 |

Sizes from run-all. Per-part times: see Corrections row 7. The two 30-6060 bars are the long builds because each recompute re-solves the 412-edge sketch; later batches with the same section (column, rail, 8 members) should expect about 70 s each, or dimension the section once and reuse the result.

Open items for the cross-review (8.75.9)

- Section sketch of the 30-6060: coincident-only, not dimensioned.
- Holder insert holes: one Hole feature with four circle centres at named coordinates; a PolarPattern would carry the count and radius as parameters. Not tried.
- jackscrew a, b, c and descent_pad a, c are identical designs in separate Bodies (rule above).
- Holder collar.od is 152.4 (current). D-1 (181.3176) is a later edit of `pd_holder.py` inputs; params feed both paths.
