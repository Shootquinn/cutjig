## Corrections to the brief

1. **T12a-21 interface diameter.** The plan reads it from the intake (MEASURED). The intake's spider diameters are the plate Ø168.0 and the shaft Ø32.0 (MEASURED). Neither seats in ID 133.35: the plate is 34.65 oversize and the shaft leaves 101.35 (DERIVED). The checked interface is the fit's new spigot, Ø133.35 f7 (DECLARED, fit H7).
2. **T12a-7 "gothic arc, intake range".** The intake gives one arc, R 6.40 (MEASURED), and it is not a gothic arc (intake correction 5). There is no range. The check compares the Loftsman's R to the intake's R and requires R > r_ball.
3. **Fit H6 sun row is stale.** `step12.1a_fit_r6.md` H6 still lists "Sun shaft seat Ø8 H7 x 15, pinned". Loftsman 5a, the orchestrator's chain (iii) integration and the Topologist ruling all use a hex 8 A/F slip joint x 17, axially free, with no pin. The handoff below uses 5a. The fit H6 row needs a one-line edit; T12a-22 reads 5a.
4. **T12a-11 body list.** The plan list leaves out pinions, hubs, column and support plates, anchor and guide blocks, and frame members. Over the listed set the least clearance is 15.91 (DERIVED). The 10.00 least (pinion heel to column or inner bushing plate) comes from `fit_r6.json` (DERIVED) and is not re-run here. Two pairs are excluded by design: back cap to drill flange (bolted) and drill bevel to iris bevel (race, face gap 3.91, DERIVED).
5. **T12a-4 gap rule.** The plan rule (radial where the z bands overlap, else axial) gives iris pinion 26.91 and NEMA 17 38.76 (DERIVED). The fit's r-z distances (33.37 and 77.26) are larger. Both pass.
6. **T12a-14 volume.** This run's signed-tetrahedron sum on the raw STL facets gives 199495.1 mm³ (MEASURED). The intake reported 199624.6. Both sit within 1 percent of N42 199461.5. `Flange.3mf` is the same mesh: identical volume, placed brim-down at z 0 to 48.45 (MEASURED). R3 is answered: no difference from N42.

Script `step12.1a_checks.py`, inputs `step12.1a_values.yaml` (one entry per value with tag and source), output `step12.1a_check_results.json`, log `step12.1a_checks.log` ending `SENTINEL step12.1a_checks done`. No STEP was read, so FreeCAD was not used. No pytest and no `check_sketch.py` run (Design Notes 24). Checks 4, 11 and 18 run under both (A) and (B).

## Results

25 rows: 23 PASS, 0 FAIL, 1 PENDING (T12a-16), 1 FLAG (T12a-17, cleared by the cap). Controls fired: 25 of 25. Rows 11, 13 and 22 rerun after the sign-off (`--only 11,13,22`, log `step12.1a_checks_rerun_11_13_22.log`); rows 4, 11, 13, 18 and 22 rerun on R8 (`--only 4,11,13,18,22`, log `step12.1a_checks_rerun_R8.log`).

| Check | Result | Measured | Threshold | Control fired | Row |
|---|---|---|---|---|---|
| T12a-1 | PASS | 0 shared functions and 0 shared lines over 7 intake scripts; 12 tooth counts equal | 0; equal | yes (orch script against itself: 34 shared) | intake |
| T12a-2 | PASS | Output: 100 = 20 + 80; 40; r 59.999 against 60.000; 120.000°; L/R/R. Input: 100 = 60 + 40; 32; r 79.998 against 80.000; 72.000°; L/R/R. Combined 2.2500 | exact; 0.05; 0.1° | yes (planet 60: 140 ≠ 100, r 80 ≠ 60) | H7 |
| T12a-3 | PASS | OD 337.151 both bevels | ≤ 340 | yes (342) | H1, H2 |
| T12a-4 (A) | PASS | (i) drill toe 19.72, iris pinion 26.91, NEMA 23 139.83, NEMA 17 38.76; (ii) least 30.42 (screw to drill bevel); screw r 205 | ≥ 10 | yes (first-pass toe -8.20) | H1, H2, H4 |
| T12a-4 (B) | PASS | (i) 19.72, 26.91, NEMA 23 66.83, NEMA 17 38.76; (ii) 30.42 | ≥ 10 | yes (-8.20) | H1, H2, H4 |
| T12a-5 | PASS | tan Γ error 0.0035%; apexes -31.999 / 59.909 on the pinion axes; d - mZ 0.000; one m | 0.5%; 0.5; 0.01 | yes (angles swapped: 97.2%) | H1 to H3 |
| T12a-6 | PASS | pinion pitch point r 168.006 against 168.000 | ≤ 0.05 | yes (0.106) | H3 |
| T12a-7 | PASS | chord gap +0.117 per pitch, 8.68 total; V 45.0°; arc 90.0°; ball centre 13.480; arc R 6.40 = intake; conformity 1.0079 | g > 0; 0.5° | yes (75 balls: -0.054) | H5 |
| T12a-8 | PASS | n.Z drill -0.986, iris +0.986 | < 0; > 0 | yes (-0.986) | H1, H2 |
| T12a-9 | PASS | drill +1, iris -1 at θ 0, 45, 90, 210, 330 | Loftsman table | yes (+1) | H1 to H3 |
| T12a-10 | PASS | thrust drill +1, iris -1, product -1, race in compression | > 0; < 0 | yes (+1) | H5 |
| T12a-11 (A) | PASS | least 10.00, drill and iris pinion heel r 168.83 to inner bushing plate r 178.83, all 3 stations; next 10.26 (bevels to plate), 10.84 (nut housing to anchor, capture_end); 5055 pair-poses | ≥ 9.95 | yes (0.00) | H4 |
| T12a-11 (B) | PASS | least 10.00, pinion heel to column plate r 178.83, all 3 stations; next 10.26, 10.84; 3627 pair-poses | ≥ 9.95 | yes (0.00) | H4 |
| T12a-12 | PASS | T 10.62 N m; τ 105.6 MPa (SF 3.58); cross-pin net section 155.0 MPa | ≤ 189.0 | yes (845) | H6 |
| T12a-13 | PASS | OD margin 16.0 against 16.0; core 100.100 ±0.01 (STEP faces); length 128.5 - 128.1 = 0.40, at tolerance 0.39 (R8) | ≥ 2 wall; dL - core_tol ≥ 0 | yes (-26.0) | H7 |
| T12a-14 | PASS | STL +0.017% volume, extents 0.001, brim/tube/bore 162.88/107.30/97.30; 3MF the same | 0.5; 1%; 0.5 | yes (+6.12%) | H8 |
| T12a-15 | PASS | 180 rpm, 4800 Hz: 0.617 / 1.330 = 0.464 | ≤ 0.5 | yes (600 rpm: 0.968) | H9 |
| T12a-16 | PENDING 12.1b | pull-out 0.413 N m at 180 rpm; no running load stated | ≤ 0.5 | yes (1350 rpm: 1.01) | H10 |
| T12a-17 | FLAG; cleared | 34.2 N m at holding; 10.00 at 1.24 A | FLAG > 10 | yes (24 FLAG; 3 no flag) | H11 |
| T12a-18 (A) | PASS | closed, all class C, named; drill mesh true, iris false, bearing false; inner bushing 226.8 N, 1.89 MPa, PV 0.214; NEMA 23 0 N | flags; 14 MPa, PV 1.75, 75 N | yes (race removed opens (iii); iris mesh true) | H12 |
| T12a-18 (B) | PASS | closed; drill false, iris false, bearing true; NEMA 23 36.5 N at 20 mm; bearing 330.5 N | flags; 75 N; 2000 N | yes | H12 |
| T12a-19 | PASS | ω_d.Z = ω_i.Z = +30.0000 rpm; mismatch 0 | ≤ 1e-4 | yes (Zg 97: 1.03e-2) | H10 |
| T12a-20 | PASS | 146.050 against 146.050; core clearance 14.175 | 0.05; > 0 | yes (3.175) | R7 |
| T12a-21 | PASS | f7/H11 clearance 0.043 to 0.333; bonded plus dowels consistent | consistent | yes (140 "slip": interference) | R7 |
| T12a-22 | PASS | rod z_F 31.91 to -34.19 (R8 map), 66.10 against model 65.97, diff 0.135; engagement 15 in a 17 socket; walls 2.00, 2.00, 2.00; fit H6 and Loftsman 5a texts agree (mismatch False) | 0.5; ≥ 15; ≥ 2 | yes (1.00) | H6 |

All "measured" values are DERIVED from values-file inputs, except T12a-14, which is MEASURED from the meshes.

**Findings (no failures):**
- T12a-13: the length margin 0.30 (DERIVED) sits inside the intake core tolerance ±1 (DERIVED). The worst case is -0.70. The core length is measured before the cap is drawn (12.1b).
- T12a-15: this is the as-written pass at full current. Under R4 the running load is the cutter torque, limited to 3.15 N m at the 1.24 A cap (DERIVED). No cutter torque is on file.
- T12a-17: the capped stall is 9.995 N m (DERIVED), at the threshold. The DM542T DIP floor, 1.00 A, gives 8.06 N m (RECHK).
- T12a-22: the bore walls are 2.00 against a 2.00 minimum, a zero margin. The hex corners Ø9.24 (DERIVED) pass the Ø12 bores with 1.38 at assembly only.

## Handoff table draft (for the orchestrator)

| Row | Value | Tag | Source |
|---|---|---|---|
| H1 drill bevel | 96 T, m 3.5, OD 337.15 (T12a-3; Gleason 336.64), Γ 80.538°, b 30, teeth down; mounting face z_F 0.00 on the cap aft face, back face 12.00, apex -32.00 | DECLARED (Z, m, b, face); DERIVED | LOFT r6 s2, s3 |
| H2 iris bevel | REC mirrored, teeth up; underside 15.91, apex 59.91, OD 337.15; iris flange disc OD 252, z_F 23.91 to 31.91 | DERIVED | LOFT r6 s2, s3; FIT r6 H6 |
| H3 pinions | 16 T, m 3.5, OD 65.99, i 6; axes horizontal, a = -e_r, at z_F -32.00 (drill, below) and 59.91 (iris, above); toe r 137.72 | DECLARED; DERIVED | LOFT r6 s2 |
| H4 layout | NEMA 23 ×3 and NEMA 17 ×3 at θ 90/210/330; faces r 184.83 (B) or 257.83 (A); z_F -60.6 to -3.4 and 38.76 to 81.06; Tr12 screws r 205 at θ 30/150/270; nut housings Ø50; least 10.00 | DECLARED; DERIVED | FIT r6 H4, gate |
| H5 race | Ø302, 74 × 12.7 full complement, gap 0.117 per pitch; 90° V on the drill back (45° contact); R 6.40 arc on the iris underside (90°, conformity 1.008); axial compression | DECLARED; MEASURED (form); DERIVED | LOFT r6 s4; intake s3 |
| H6 rod | Ø8 4140, 66.11 long (R8 map; LOFT 65.97), z_F 31.91 to -34.20; pinned in the iris flange (Ø3 dowel); hex 8 A/F × 15 axially free in a sun-shaft socket 8 A/F × 17; Ø12 bores, gap 2.0 | DECLARED; DERIVED | LOFT r6 s5, 5a; FIT r6 H6 |
| H7 back cap | 236 OD × 128.5, z_F -128.5 to 0; walls 12; axial gaps 2.2; core 100.10 ±0.01; margin 0.40; float 0.20 each end, sun float shimmed ≤ 0.05; washers 1.0 (z_F -102.30 to -101.30) and PTFE 2.0 (-14.20 to -12.20, -116.5 to -114.5) | DECLARED; MEASURED; DERIVED | R8; core_length_r6.json; FIT r6 H7; TOPO ruling |
| H8 flange | 12 × M6 SHCS through Ø6.3 on PCD 142.01 into blind M6 in the cap wall; pilot Ø236 H7 × 4; N42 brim OD 162.88 and bore 97.3 do not carry; Flange.stl and .3mf = N42 | DECLARED; MEASURED | LOFT r6 s6; T12a-14 |
| H9 speed | drill 30 rpm; NEMA 23 180 rpm, 4800 Hz at 1/8, 48 V; gearbox 1 | DECLARED; DERIVED | MOTOR; RECHK |
| H10 iris | rod 10.62 N m hold, 7.43 running (η 1); NEMA 17 at -180 rpm, same STEP train with DIR inverted; inner barrel ×6 or ×2.25 CONDITIONAL (12.1b) | DERIVED | RECHK H10 |
| H11 drill torque | 34.2 N m at holding: FLAG. NEMA 23 cap 1.24 A peak gives 10.0; cutter torque ≤ 3.15 | DERIVED | RECHK H11; T12a-17 |
| H12 weight path | (A): drill mesh in chain, bushings carry the pinion. (B): `bearing.*` under the cap, no mesh. Iris mesh out of both. Lift stall: FAULT through the iris mesh, 933 N | DERIVED | FIT r6 gate; T12a-18 |
| Barrels | outer 152.40 / 146.05 Al; inner 139.70 / 133.35; PTFE sleeve 1/8 wall; core clearance 14.175 | DECLARED; DERIVED | R7 |
| Joints | outer barrel socket Ø152.60 H9 × 10, bonded plus 6 × Ø4 dowels at z_F -123.5; spider spigot Ø133.35 f7 in ID H11, clearance 0.043 to 0.333, bonded plus 6 × Ø4 dowels | DECLARED; DERIVED | FIT r6 H7; T12a-21 |
| Config (A) | ring underside z_F -88 (tip + 840.5); support box per azimuth; inner/outer bushing 227.0 / 114.7 N; NEMA 23 shaft 0 N; W 48.43 kg (39.78 CF-PC) | DECLARED; DERIVED; limits ASSUMED | FIT r6 gate (A) |
| Config (B) | ring underside z_F -159.5 (tip + 769); `bearing.*` 152.4 × 200 × 25, seat z_F -153.5; NEMA 23 36.6 N at 20 mm; bearing 330.5 N against 2000; W 46.65 kg (37.99) | DECLARED; DERIVED; ratings ASSUMED | FIT r6 gate (B) |

## Software Engineer sign-off

**FIX (3). Not signed.**

Rerun 2026-11-29: 25 rows, 23 PASS, 0 FAIL, 1 PENDING, 1 FLAG, controls 25 of 25 (MEASURED). JSON and log match the filed copies line for line.

All 22 planned checks are present; criteria and thresholds match the plan; every control fires. Values trace to signed files with tags, except one stale entry (FIX 3). MOTOR catalog values carry into RECHK ("basis unchanged"). The 75 N, 14 MPa, PV 1.75 and 2000 N limits are filed ASSUMED by the fit; no fix.

**T12a-11 ruling.** The 10.00 (DERIVED, `fit_r6.json`) is pinion heel crown r 168.83 to the column plate (DECL, B) or inner bushing plate (A) at r 178.83 (DECLARED). The check misses it. My plan body list omits pinions, column and bushing plates, hubs, ring, anchor and guide blocks, arms and frame members; six to eight fit pairs (DERIVED) sit between 10.00 and 15.91. The check passes as written and tests the wrong set.

**T12a-13 ruling.** 0.30 ≥ 0 passes as written. The criterion is defective. The ±1 (DERIVED) is the intake's 1 mm face sampling. The two 2.0 PTFE washers (DECLARED) clamp the stack, so at core +1 the cap is 0.70 short (DERIVED). The core is STEP geometry and reads to better than 0.05.

**FIX list**

1. T12a-11: `step12.1a_checks.py` l.156-185 (`layout`) and l.433-462 (`t11`). Add the bodies of `fit_r6.py` `ring_bodies` and `fixed_bodies`: pinions (`lay["pins"]`), column or inner bushing plate, outer bushing plate, motor plate, couplings, hubs, ring, anchor, arm anchor, guide block, frame members. Put their dimensions in `step12.1a_values.yaml` `motors_layout` with FIT tags. Exclude the fit's `SAME_ASSY` pairs and each pinion against its own bevel. Expected least 10.00 (DERIVED). Amend plan l.38 to the same list. Rerun T12a-11.
2. T12a-13: the intake re-reads the output and input spider plate faces from the PSRU STEP to 0.05 or better (DECLARED). Update `cap.core` and `cap.core_tol` (yaml l.125-126). Checks l.495: `ok = dOD >= need and dL - V("cap.core_tol") >= 0`. Plan l.40 pass column: "≥ 0 at core + tolerance". Rerun T12a-13.
3. T12a-22: yaml l.115 `fit_H6_sun_joint_text` becomes "Sun shaft hex socket 8 A/F x 17, axially free slip joint, no pin" (corrected fit H6 row). The mismatch note then reads False. Rerun T12a-22.

Margins at the limit pass as written: T12a-22 walls 2.00 against 2.00 (DERIVED); T12a-13 OD 16.0 against 16.0 (DERIVED); T12a-17 9.995 against 10 (DERIVED). For T12a-17, RECHK sets the nearest DIP step below 1.24 A, which is 1.00 A and 8.06 N m (DERIVED).

## Engineer reply to sign-off

**FIX 1, T12a-11: PASS (A) and (B).** `fit_bodies()` in `step12.1a_checks.py` carries the `fit_r6.py` `ring_bodies`, `fixed_bodies` and `axi_bodies` sets, bevels as r-z profiles; dimensions in `motors_layout` with FIT tags. Fit `SAME_ASSY` pairs and each pinion against its own bevel are excluded. Least 10.00 (DERIVED): drill and iris pinion heel r 168.83 to inner bushing plate (A) or column plate (B) r 178.83 (DECLARED), all three stations. Next 10.26 and 10.84 (DERIVED). The eight least pair types equal `fit_r6.json` to 0.01 in both configurations. 5055 (A) and 3627 (B) pair-poses. Control 0.00 (DERIVED), fired.

**FIX 2, T12a-13: FAIL.** `step12.1a_intake/core_length_r6.py` (FreeCAD 1.1.4, BREP from the PSRU STEP) reads output spider plate face z -13.7651 and input spider plate face z 86.3349 (MEASURED), both planar, spread 0.000 (MEASURED). Core 100.100 (MEASURED), tolerance 0.01 (DECLARED), 0.40 over the intake 99.7 (DERIVED). Stack 12 + 2 + 100.10 + 2 + 12 = 128.10 (DECLARED walls and washers; DERIVED sum). dL -0.10; at tolerance -0.11 (DERIVED). Smallest change: back cap length 128 to 128.11 (DERIVED), +0.11. Gate l.495 as ruled. Fit file unchanged; handoff H7 (core 99.7 ±1, margin 0.30) is stale.

**FIX 3, T12a-22: PASS.** `rod.fit_H6_sun_joint_text` is the corrected fit H6 row: hex socket 8 A/F x 17 (DECLARED), axially free slip joint, no pin, floor z_F -36.06, corner wall 7.78 (DERIVED). Mismatch False. Length 65.97 against 65.97, engagement 15 in 17, walls 2.00 (DERIVED).

File after rerun: 25 rows, 22 PASS, 1 FAIL, 1 PENDING, 1 FLAG; controls 25 of 25 (MEASURED). `--only 11,13,22` replaces only those rows in the JSON; log `step12.1a_checks_rerun_11_13_22.log`.

**R8 (2026-11-29), rows 4, 11, 13, 18, 22 rerun; all PASS, controls 8 of 8 (MEASURED).** Inputs: cap 128.5, z_F -128.5 to 0 (DECLARED, R8); tip to cap face 928.5 (DECLARED); ring (B) z_F -159.5 to -147.5, (A) anchor 975.5, top guide 1875.5, rod top 1922.5 (DERIVED); cap map offset -100.5349 (DERIVED). T12a-13: 128.5 - 128.10 = 0.40, worst 0.39 (DERIVED). T12a-22: rod 66.10 against model 65.97, diff 0.135 (DERIVED). T12a-4, 11, 18: least and loads unchanged at 0.01 (DERIVED). T12a-20, 21: inputs unchanged, not rerun. File: 25 rows, 23 PASS, 0 FAIL, 1 PENDING, 1 FLAG.

## Software Engineer final sign-off

**SIGNED.**

Rerun `--only 4,11,13,18,22`: 8 rows, 8 PASS, controls 8 of 8; file 25 rows, 23 PASS, 0 FAIL, 1 PENDING, 1 FLAG (MEASURED). Log equals `step12.1a_checks_rerun_R8.log`; JSON result rows equal the filed copy (`rerun.reason` text restored to "R8 back cap 128.5").

FIX 1: `fit_bodies()` and `SAME_ASSY` (checks l.253-329); least 10.00 pinion to column plate, 5055 (A) and 3627 (B) pair-poses (MEASURED). Closed.
FIX 2: gate l.667 `dL - core_tol >= 0`; core 100.100 ±0.01 (yaml l.140-141, MEASURED/DECLARED); 128.5 - 128.10 = 0.40, worst 0.39 (DERIVED). Closed.
FIX 3: yaml l.129 slip joint, no pin, floor z_F -36.20 = 81.335 - 17 - 100.5349 (DERIVED); mismatch False. Closed.

**T12a-22 basis ruling.** The comparator is the R8 model, `fit_r6.json` rod_len 66.11 (DERIVED from sun top 81.335 MEASURED); the rounded intake 81.34 gives 66.10, diff 0.01 against 0.5, accepted. Yaml l.126 `length_model` 65.97 (LOFT r6, pre-R8) is stale: carry to the handoff as 66.11, src `fit_r6.json`; the result is PASS on either basis (0.01, 0.135).
