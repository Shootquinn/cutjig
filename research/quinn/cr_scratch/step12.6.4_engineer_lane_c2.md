# Step 12.6.4 lane C2: bevels and pinions, CF-PC, race printed in (The Engineer, 2026-12-10)

Parts: te_drill_flange, te_iris_bevel, te_pinion_drill (3), te_pinion_iris (3). Geometry from `build_parts/te_geo_bevel.py` and `step12.6.3_loftsman_geometry_bevel.md` with the Topologist FIXes. Frame z_F.

## Corrections to the brief

1. **Pinion hub face.** The first build put the hub face at toe tip + te_pinion.section[0] = 137.7221 + 39.61 = 177.3321 (DERIVED). That overlapped each inner bushing flange by 0.570 mm3 (MEASURED, c2 overlap sweep). Hub face is now te_pinion.shaft_r[0] + section[0] = 137.72 + 39.61 = 177.33 (DERIVED). The toe tip lies 0.0021 past shaft_r[0] (DERIVED, in air). Hub boss a 168.83 to 177.33 = 2 x te_pinion.cross_pin_r - 177.33 (DERIVED). Key proposal te_pinion.hub_z.
2. **TE-B7 on pinions needs a per-instance shell axis.** `probe_topend.count_teeth` reads the record-level `teeth` entry, and the pinions at 210 and 330 deg have other axes. The shared probe counts 16 / 0 / 0 (MEASURED, `results/topend/c2_probe.json`). Each pinion instance row carries its own `teeth` entry. Fix for the Software Engineer: in `main()`, `ins.get("teeth") or r.get("teeth", [])`. The lane check reads the instance entry and counts 16 on all six (MEASURED).
3. **Tool end caps.** The tool is built as specified: wrapped back-cone section, ruled loft, extension 1.0 at both ends and 0.5 past the tip. Each wrapped point is then slid along its ray from the pitch apex onto the plane normal to the pitch generator, at A + 1.0 (heel) and A - F - 1.0 (toe). This gives planar caps, which `makeLoft(solid)` needs; a wrapped section is not planar. Rays through the apex are unchanged, so flanks, root and tip are the same cones. Off the tooth centre line the caps lie 0.07 to 0.08 further out than the scaled back and front cones (DERIVED, q (1 - cos ψ) sin δ). Both caps lie in air.
4. **Gears at backlash.** The least flank distance at the drawn phase is 0.1161 on all six meshes, with common 0.000 mm3 (MEASURED). That equals backlash/2 x toe scale x cos α = 0.15 x 0.82386 x 0.93969 = 0.1161 (DERIVED). The least gap is at the toe, normal to the flank.
5. **Record bbox.** `Shape.BoundBox` includes the B-spline control nets: ±169.342 and z_F -10.830 (MEASURED). `optimalBoundingBox` gives ±168.268 and -10.5042 (MEASURED). The records use `BoundBox`, as the other lanes do and as Sean's FP-5/FP-6 probe reads it. TE-B13: 338.68 ≤ 360, round (MEASURED).
6. **ParamsSlice.** te_geo_bevel reads keys through `build_parts.common`, which step8pd's recorder does not see. The C2 library sets `G.common = common`, so the Body ParamsSlice holds every key read: 40 (drill flange), 41 (iris bevel), 22 (pinions) (MEASURED, build logs).
7. **Rotation records (amendment P4a).** Bevels: `rotates` true, `rotates_axis` [[0, 0, 0], [0, 0, 1]]. Pinions: `rotates` true, no `rotates_axis`; each instance has `spin_axis` [[0, 0, apex_z], u] (apex_z -32.00 drill, 59.91 iris).
8. **Cross pin clocking (orchestrator, lane B1).** The pinion hole lies on w2 (ψ 90). w2 = (sin θ, -cos θ, 0) on the drill set and (-sin θ, cos θ, 0) on the iris set (Topologist placement), so both run along ∓t, the B1 stub-hole direction. Pinion hole and stub hole axes: angle 0.000 deg and offset ≤ 1e-13 mm on all six (MEASURED, `c2_tooth_check.json` cross_pin). te_pinion.cross_pin_psi 90 and B1 te_pinion.cross_pin_dir = t describe the same axis.

## Builds (freecadcmd 1.1.4; exit code and sentinel per run)

| Script | Bodies | Features (labels) | Volume mm3 | Mass kg | Time | Exit, sentinel |
|---|---|---|---|---|---|---|
| `build_parts/pd_te_drill_flange.py` (also the C2 library) | te_drill_flange | blank and bore; race groove; bolt hole; teeth | 1131946.863 | 1.3583 | 337.7 s | 0, STEP8_PD_OK, TE_C2_RECORD_OK |
| `build_parts/pd_te_iris_bevel.py` | te_iris_bevel | blank and bore; race groove; dowel hole; teeth | 613042.934 | 0.7357 | 333.0 s | 0, STEP8_PD_OK, TE_C2_RECORD_OK |
| `build_parts/pd_te_pinion_drill.py` | te_pinion_drill_090 / _210 / _330 | blank and bore; torque feature cross pin hole; teeth | 67049.021 each | 0.0805 each | 52.4 s | 0, STEP8_PD_OK, TE_C2_RECORD_OK |
| `build_parts/pd_te_pinion_iris.py` | te_pinion_iris_090 / _210 / _330 | same | 67049.021 each | 0.0805 each | 40.6 s | 0, STEP8_PD_OK, TE_C2_RECORD_OK |

Exit 0 does not show success: `pd.run` catches and prints STEP8_PD_FAIL. Two early pinion runs exited 0 with STEP8_PD_FAIL (a NameError, then a tool-placement error). Each run is judged on its sentinel. Logs: `results/topend/c2_build_<part>.log`.

Masses use CF-PC 1.20 g/cm3 (ASSUMED; key proposal te_mass.cf_pc). Every Body equals its OCCT reference built from the same params (PartBuild.save: xor ≤ 1e-5, centre of mass ≤ 1e-3).

Construction:
- **Gears.** Revolution of `bevel()["half_section"]` on the XZ plane turned 16.875 deg about z_F. Groove of the V triangle, extended 1.0 past the race face into air. Hole: drill 12 x Ø6.6 through with Ø11 x 6 counterbore at PCD 221.0; iris 6 x Ø4 x 6 deep from z_F 23.91 on r 120. Then one Boolean Cut with the compound of 96 fused space solids (one space 1225.500 mm3, MEASURED).
- **Pinions.** Built in the pinion-local frame; Body.Placement = columns [w1, w2, u], translation (0, 0, apex_z).
  - Revolution of the (q, a) polygon: toe tip (27.184, 137.722) → heel tip (32.996, 167.167) → back cone to (23.033, 168.83) → hub plane → hub (15, 168.83 to 177.33) → bore (6) → front cone at a 141.253.
  - Pocket: Ø3 cross pin along w2 at a 173.08, through the Ø30 hub. It is drilled by hand at assembly, through hub and stub together, and is modelled as a named feature.
  - Boolean Cut with 16 fused spaces (one space 1458.4 mm3, MEASURED).
  - The Boolean reads the Part::Feature tool shape in Body coordinates; a tool given the Body placement cut nothing (scratch test).
  - Seam at ψ 0, a tooth centre.

## Checks (`research/quinn/cr_scratch/step12.6.4_c2_check.py` → `results/topend/c2_tooth_check.json`, C2_CHECK_OK 424.8 s)

| Check | Result | Tag |
|---|---|---|
| Solids | 8 of 8 valid, 1 solid each | MEASURED |
| Tooth count (0.2 shell; gear r 165, band z_F [-7.5, 0.5] drill / [27.41, 35.41] iris; pinion r 26 about its own axis, a [145, 165]) | 96, 96, and 16 on each of the six pinions | MEASURED |
| TE-B15 tooth samples, `geometry_samples.json` members bevel_drill, bevel_iris, pinion_<set>_<az> | 1248 of 1248 probed; max distance 7.8e-7 (limit 0.01). The shared probe run on a copy of the 4 parts gives the same: max 7.8e-7 | MEASURED |
| Mesh at the drawn phase, 6 gear–pinion pairs | common 0.000 mm3; least flank 0.1161 each | MEASURED; 0.1161 DERIVED (correction 4) |
| Race groove apexes, from the two 45 deg V cones per body | lower: cone apexes z_F -146.500 and 155.500, V apex (151.000, 4.500), key (151.000, 4.500); upper: -128.539 and 173.461, V apex (151.000, 22.4605), key 22.460512; deviation ≤ 1e-14 | MEASURED vs DERIVED keys |
| Revolve seam (meridian straight edges) | 16.875 deg only, both gears | MEASURED |
| Pinion cross-pin hole vs B1 stub hole | coaxial on all six (angle 0, offset ≤ 1e-13) | MEASURED |
| Overlap, C2 instances against each other and the 162 other parts_cache/topend instances | 1324 pairs, 0 with common > 1e-9 mm3 (after correction 1) | MEASURED |
| Shared `probe_topend.py` on a copy of the 4 parts (`results/topend/c2_probe.json`) | internal 28 pairs, 0 over; teeth 96 / 96 / 16 (090) and 0 at 210 / 330 (correction 2); n_boolean 1; labels equal the records | MEASURED |
| Sean's `probe_step8_fcstd.py` on the copy (`results/topend/c2_fcstd.json`); TE-B1, B3, B4, B5, B6, B8, B13, B15 functions on those files, C2 parts | 0 errors each; TE-B7 4 errors (correction 2) | MEASURED |

## Free-body read (LR2 section 3; bevel lane R1 to R7; DN 32 (d), no stress arithmetic)

LR2 F1, F5, F10 and F11 cover these parts, and they are built as written:
- F1: 12 x M6 on PCD 221.0, counterbores flush at z_F 12.
- F5: 6 x Ø4 on r 120, 6 deep in the ledge; the seat face z_F 23.91 is the shear plane.
- F10: the race at r 151 lies under the mesh at mean r 153.2.
- F11: pinion axis on the build Z.

R1 to R3 and R5 to R7 are unchanged by the build. Rows the built parts add:

| # | Part | Real load path | Load the print adds | Arm | Disposition |
|---|---|---|---|---|---|
| R4 (bevel lane) | both 96T rings | tangential tooth load, tooth height along the back cone | root bending across layers; the flat print is the only orientation that fits Ø336.6 | 7.71 tooth height (DERIVED, LR6) | OPEN with the orchestrator (unchanged) |
| C2-1 | te_pinion_* | mesh at mid-face a 153.20 → pinion body → Ø3 cross pin at a 173.08 → stub | The print adds no arm. The pinion prints axis-vertical (F11), so the torque crosses every layer between the tooth band and the pin as torsional shear on the layer planes. Pin bearing and tooth bending lie in the layer plane | 19.88 axial (DERIVED: pin a 173.08 - mid-face pitch a 168.00 x (A - F/2)/A 0.91193 = 153.20) | **found.** Fix proposal: torque into the pinion over the whole tooth band, with a flat on the Ø12 stub under the band and a D bore in the pinion. Each layer then takes its own share in its plane, and the cross pin keeps axial location. This changes te_stub_shaft (lane B1, a milled flat on ground bar) and te_pinion.bore. Owner: orchestrator with lane B1. Not built in this pass: a D bore on its own would overlap the round stub |
| C2-2 | te_pinion_* | pinion thrust along u (toward the heel) → solid cone body → hub face a 177.33 on the inner bushing flange | compression across layers through a solid section (q 6 to 23.03 at the hub plane); no flange or overhang | 0 print-added | none |
| C2-3 | te_drill_flange | cup wall → M6 heads on the Ø11 counterbore floors at z_F 6.0 → plate z_F 0 to 12 → tooth band → pinions | head load in compression on a 6.0 floor; plate bending stress lies radial, in the layers | 0 print-added (r 110.5 to 153 is the F1 problem FBD) | none |
| C2-4 | te_drill_flange | pilot skirt r 118 to 124, z_F -4 to 0, on the cap OD | radial location load, in the layer plane | 0 | none |
| C2-5 | te_iris_bevel | iris flange disc on the ledge z_F 23.91; 6 x Ø4 dowels, holes 17.91 to 23.91, floor 2.0 above the race face z_F 15.91 | dowels bear tangentially (in layers); the disc seat is in compression; no axial load on the 2.0 floor | 0 | none |
| C2-6 | both rings | race V flanks (45 deg) at r 151, web 5.92 / 6.85 to the root cone | compression into the solid; the V roof self-supports at 45 deg; integral, no insert | 0 | none (R1, R2) |

## Renders (`output/topend/renders/`, matplotlib tessellation)

c2_te_drill_flange.png, c2_te_iris_bevel.png, c2_te_pinion_drill.png, c2_te_pinion_iris.png, c2_mesh_drill_090.png, c2_mesh_iris_090.png, c2_race_section.png (x_F 0 section: both V grooves, the Ø12.70 ball touching all four flanks, bolt counterbore, dowel hole, root cones). Script: `research/quinn/cr_scratch/step12.6.4_c2_render.py`.

## Tests

`python -m pytest tests/test_topend.py -q -k "B1 or B3 or B4 or B5 or B6 or B7 or B8 or B12 or B13 or B15"`: 15 passed, 11 failed (the -k also selects B10, B11 and B14).

| Red | C2 part named | Cause | Owner |
|---|---|---|---|
| TE-B1, B4, B5, B6 | yes (ABSENT / not probed) | shared `results/probes/topend_fcstd.json` and `topend.json` predate the C2 FCStds. On the lane copies these functions give 0 errors for C2 | shared probe run |
| TE-B7 | yes | as above; after the shared rerun the 210 and 330 pinions read 0 until `count_teeth` uses the instance `teeth` entry (correction 2) | Software Engineer (probe), shared probe run |
| TE-B8 | no C2 overlap | pair count from the stale shared probe | shared probe run |
| TE-B12 | yes (stale) | the C2 FCStds are newer than the shared probes | shared probe run |
| TE-B15 | yes (not probed) | stale shared probe; 1248 / 1248 within 7.8e-7 on the lane copy | shared probe run |
| TE-B10 | no | STEP export (12.6.5) | 12.6.5 |
| TE-B11 | no | te_assemble.py F-14 | lane 3 |
| TE-B14 | no | Designer completeness file absent | Designer |

C2 failures that remain after the shared probe rerun: TE-B7 on 4 pinions, until the one-line probe fix lands.

## Files

- `build_parts/pd_te_drill_flange.py` (part script and C2 library: space tool, gear and pinion builders, records); `pd_te_iris_bevel.py`, `pd_te_pinion_drill.py`, `pd_te_pinion_iris.py`. F-14 passes on all four.
- `parts_cache/topend/te_drill_flange|te_iris_bevel|te_pinion_drill|te_pinion_iris .FCStd/.json`
- `results/topend/c2_tooth_check.json`, `c2_probe.json`, `c2_fcstd.json`, `c2_*.log`
- `research/quinn/cr_scratch/step12.6.4_c2_check.py`, `step12.6.4_c2_render.py`, `step12.6.4_key_proposals_c2.md`

## Rebuild: C2-1 D bore (key merge 5; lane B1 stub flat facing +z_F)

- **Keys read:** te_pinion.bore_across_flat 11.0, shaft_flat_r [137.72, 168.83] and cross_pin_dir t (DERIVED / DECLARED, params).
- **New feature "torque feature D bore flat":** a Pad, the Ø12 bore segment beyond the plane q 5.0 (DERIVED: 11.0 - 6.0).
  - Band: a 141.253 to 168.83. The pinion bore starts where the front cone meets it, at a 141.253 (DERIVED), which is above the 137.72 key: a pad from 137.72 would leave a 3.53 long sliver of segment in air, below the toe cone. The stub flat runs 137.72 to 168.83 (lane B1), so the 137.72 to 141.25 stretch of flat lies outside the pinion.
  - Flat normal +z_F on all six, matching the B1 stubs: ψ 0 on the drill set (w1 = +z_F) and ψ 180 on the iris set. Both are 90 deg from the cross-pin axis w2 (t).
- **Cross pin:** label "cross pin hole", axial location only. Torque now enters the pinion through the flat over the tooth band (C2-1 closed).
- **Seam:** the revolve seam moves to the tooth centre opposite the flat: ψ 180 on the drill set, ψ 0 on the iris set. The flat spans ψ ±33.56 about its normal (DERIVED, acos(5/6)), so it clears the seam by 146.4 deg and the pin by 56.4 deg (DERIVED).
- **Builds** (STEP8_PD_REBUILD=1, exit 0, STEP8_PD_OK, TE_C2_RECORD_OK): Bodies 67173.197 (drill) and 67173.165 (iris) mm3 (MEASURED); 24 keys in the slice.
  - The drill and iris pinion Bodies differ by 0.032 mm3 (MEASURED); only the seam position differs.
  - Records: rotates true, `spin_axis` per instance (P4a); features: blank and bore, torque feature D bore flat, cross pin hole, teeth.
- **Recheck** (`c2_tooth_check.json`):

| Check | Result |
|---|---|
| Solids | 8 of 8 valid, 1 solid each |
| Teeth | 96 / 96 / 16 x 6 |
| TE-B15 samples | 1248 of 1248, max 7.8e-7 |
| Pinion flat vs stub flat | coplanar: normals opposite (pinion -z_F into the bore, stub +z_F), both 5.000 from the axis. Pinion flat a 141.253 to 168.83, stub flat 137.72 to 168.83. Common 0.000 mm3; least distance ≤ 4.2e-14 (line-to-line contact) on all six |
| Cross pin vs stub hole | coaxial on all six |
| Overlap with the 162 other instances (rebuilt stubs and bushings included) | 1324 pairs, 0 with common > 1e-9 mm3 |
| Mesh | common 0.000 mm3; least flank 0.1161 on all six (gear clipped to the pinion box + 3) |

On the drill set, full-gear `distToShape` returns a spurious 0.0 at a gear toe vertex 69 to 268 mm from each pinion (MEASURED, scratch run). The clipped gear gives 0.1161. The shared probe's `gear_pairs.least_flank` uses the full-gear call and will read 0 on the drill set. Fix for the Software Engineer: clip the gear to the pinion's bounding box enlarged by 3 before `distToShape`.
