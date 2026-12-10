# Step 12.6.4 lane C3: PSRU double planetary parts, exploratory build (The Engineer, 2026-12-10)

Parts: te_planet_out, te_planet_in, te_ring_out, te_ring_in, te_spider_out, te_spider_in, te_sun_shaft. PETG. Frame z_F. Geometry from `build_parts/te_geo_psru.py` psru(p); 0 FALLBACK keys. Tags: MEASURED (read off a built solid or a log), DERIVED, DECLARED, ASSUMED.

**State: 7 of 7 parts built and saved. Tooth counts, hands, surface samples, meshes and 67 fits all pass (MEASURED). s4 run: 21 passed, 9 failed. All 9 reds come from the shared probe outputs, which predate these builds, or from other lanes' files (section 5).**

## Corrections to the brief

1. **te_geo_psru's "part" field is the instance id for planets** (te_planet_out_030 and so on). The lane library maps members to registry ids by role and stage (`part_of`). No geometry effect.
2. **te_geo_psru.tie() nut pocket: fixed by the PSRU lane** before the sun build. The pocket is now nh + 0.2 = 5.2 tall, -66.45 to -61.25 (checked in te_geo and in params te_sun.tie_nut_pocket [8.2, 5.2, 4.7]). pd_te_sun_shaft.py asserts the param equals the te_geo pocket.
3. **Post overhang (fix C3-1).** Posts are Ø16 at r 80 and reach r 88. The te_spider_out disc ends at r 84 (Ø168). As built, each post runs from the spider underside -114.30 (the bed) to -71.10. Key te_psru.post_z [-114.30, -71.10] is merged. The script asserts post_z[0] equals the underside.
4. **Nut pocket inner end r 75.381, not 75.4.** With an ISO 4032 M5 nut and corners radial, the inner corner is at 80 - 8/√3 = 75.381 (DERIVED). Key te_psru.carrier_nut_pocket_r [75.381198, 89.0] is merged and asserted against the nut corner.
5. **Ring-pin hole floor is flat** at r 106. The web to the root at r 102 is 4.0. te_dowel_ring_pin bears line-to-line on the floor (fit, MEASURED).
6. **The shared probe counts teeth only from the record-level `teeth` entry** (probe_topend.py line 259). The planets sit off the z_F axis at three or five centres. Lane records carry per-instance `teeth`, as lane C2's pinion records do. Fix for the Software Engineer: `ins.get("teeth") or r.get("teeth", [])`. A scratch copy with that line is `step12.6.4_c3/probe_topend_c3.py`.
7. **TE-M4 reads the sun axis from the centre of mass.** The tie nut pocket at θ 180 moves the sun's centre of mass to x +0.0491 mm (MEASURED, c3_fits.json sun_com), over the 0.01 limit. The sun's teeth, journal and cone are coaxial with z_F. Fix for the Software Engineer: read the axis from the sun's coaxial cylindrical or conical faces.
8. **Rotation fields follow amendment P4a.** All seven records have "rotates": true and no axis fields.
9. **The planet hub radius and z come from the te_geo PG coaxial cylinders.** These equal the merged te_psru.planet_hub_out and planet_hub_in keys (DERIVED). No geometry difference.

## 1. Build

Library: `build_parts/pd_te_planet_out.py`, loaded as "c3lib" by the other six scripts. Each main() calls preflight_check before newDocument (F-14).

Helical teeth: one closed transverse outline wire per section plane, turned sense x 360 (z - z_ref) / lead, then a ruled loft through ends_z. Each tooth has:
- an involute B-spline flank (31 points)
- a radial line below r_b where r_b > root_r
- a root fillet 0.465, tangent to the flank and the root circle
- a root arc and a tip arc

External members: the tooth loft common with a face blank (tip_r + 0.5, a 0.5 x 45 chamfer cone at each end). Rings: a solid disc r 110 minus the full-outline cutter. Each Body has one PartDesign::Boolean.

### Tooth tools (scratch try_tools.py, all MEASURED)

| Member | Edges / section | Sections | Twist per segment (deg) | Limit (deg) | Fillet tangent r | Tool | Valid, solids |
|---|---|---|---|---|---|---|---|
| out planet 40 | 321 | 7 | 1.6927 | 1.7862 | 37.099 | 77553.131 mm3 | True, 1 |
| out sun 20 | 161 | 10 | -2.2569 | 2.4431 | 17.744 | 19302.330 | True, 1 |
| in sun 60 | 361 | 6 | -1.3542 | 1.4553 | 57.766 | 179361.392 | True, 1 |
| in planet 20 | 161 | 10 | 2.2569 | 2.4806 | 17.225 | 18618.733 | True, 1 |
| ring 100 cutter | 601 | 5 | 1.0156 | 1.1346 | 101.721 | 565176.809 | True, 1 |

### Part builds (run_one.ps1: one freecadcmd at a time, peak working set polled every 5 s; all MEASURED)

| Part | Bodies | Exit, sentinels | Time | Peak memory | Volume per Body mm3 | Record mass kg | print_round |
|---|---|---|---|---|---|---|---|
| te_planet_out | 3 | 0, STEP8_PD_OK, TE_C3_RECORD_OK | 4432 s | 27.48 GB | 103743.584 | 0.3953 (3) | true |
| te_planet_in | 5 | 0, both | 2345 s | 15.55 GB | 22625.254 | 0.1437 (5) | true |
| te_ring_out | 1 | 0, both | 1573 s | 39.52 GB | 105683.688 | 0.1342 | true |
| te_ring_in | 1 | 0, both | 1558 s | 39.51 GB | 105683.688 | 0.1342 | true |
| te_sun_shaft | 1 | 0, both | 3613 s | 44.53 GB | 281480.833 | 0.3575 | true |
| te_spider_out (rebuild for the post_z / carrier_nut_pocket_r read) | 1 | 0, both | 5 s | 0.01 GB | 271847.350 | 0.3452 | false (168 x 172) |
| te_spider_in | 1 | 0, both | 2 s | n/a | 331989.964 | 0.4216 | true |

Each Body equals its OCCT reference (the save check). Mass is from te_mass.density PETG 1.27 (ASSUMED). The first planet and ring runs were killed by the Claude Code low-memory reaper when two ran in parallel; peaks of up to 44.5 GB rule out parallel gear builds on this machine. Logs and exits are in `step12.6.4_c3/logs/` (exits.txt).

## 2. Checks (`step12.6.4_c3/check_c3.py`, wrapper run_check.py → results/topend/c3_tooth_check.json, c3_fits.json; 878 s in one freecadcmd job)

Per the orchestrator's ruling, each mesh pair is clipped to the planet bounding box grown by 3 mm before the boolean, with the sun or ring cut to the same box. The overlap test and the least flank gap both use that clip. That brought the mesh stage from about 500 s per pair to 7-10 s per pair. Fits use the intersection of both bounding boxes grown by max(3, wanted gap + 2); the sweep uses the same intersection grown by 1. Stage results are written as each stage ends to `step12.6.4_c3/logs/c3_stage_results.json`, keyed to the cache mtimes.

- **Solids:** 13 instances valid, 1 solid and 1 shell each (MEASURED).
- **Tooth counts and hands** (probe count_teeth shell at the mid radius per instance, twist across the band; MEASURED):

| Member | Teeth | Hand built | Twist over band (deg) |
|---|---|---|---|
| te_planet_out_030, 150, 270 | 40 each | R | +6.7708 |
| te_planet_in_018, 090, 162, 234, 306 | 20 each | R | +13.5416 |
| te_ring_out, te_ring_in | 100 each | R | +2.7083 |
| te_sun_shaft output teeth | 20 | L | -13.5416 |
| te_sun_shaft input teeth | 60 | L | -4.5139 |

- **Tooth surface samples (TE-B15 method):** 12 members, 18 samples each. The largest distance is 2.01e-5 mm (output planets; input planets 8.3e-6; suns and rings ≤ 5e-7). All are within 0.01 (MEASURED).
- **Meshes at the drawn phase:** 16 pairs, all with 0.000 mm3 common. Least flank gaps (MEASURED):
  - output planets / sun 0.1312
  - output planets / te_ring_out 0.1299
  - input planets / sun 0.1315
  - input planets / te_ring_in 0.1298

  te_psru.backlash is 0.3 circular (0.15 per member). Measured normal to the flank, that comes out at about 0.13 (DERIVED).
- **Fits:** 67 of 67 pass (MEASURED; 0.000 mm3 common each, least gap at the wanted value):
  - planet bores on the pins (Ø20, 3; Ø16, 5)
  - planet faces on the lo and hi thrust washers (16)
  - pins in the spider blind holes (8) and the carrier ring (3)
  - posts under te_carrier_out_top
  - spider washers (8), bushing, upper / aft PTFE
  - bottom PTFE running gap 0.200
  - rings on the lower and mid spacers and in the cup bore and shoulder
  - ring pins in the flat-floored holes (6)
  - carrier nuts in the spider pockets (3)
  - sun waist to the carrier bore 4.000
  - **Sun on its spider cone:** male cone on the female cone, common 0.000, least 0.000.
- **TE-M7 rod engagement:** the sun hex socket has 6 flat faces, A/F 16.000, from z_F -51.33 to -27.20. The te_rod hex runs from -49.33. Engagement is 22.13, with a floor gap of 2.00 below the rod end. Rod in socket: common 0, least 0 (MEASURED).
- **Sweep:** my 13 instances against every cached instance, 2951 pairs: 0 pairs over 1e-9 mm3 (MEASURED).
- **Centres of mass:** the rings are at x 0, y -2e-5 (three pin holes); planets at their pin centres; spiders on the axis; sun at x +0.0491 (correction 7).
- **Hardware gaps (owner B2, te_fastener_heads):** there is no tie screw head (ISO 4762 M5 x 50, z_F -113.30 to -108.30), no tie PTFE washer (-108.30 to -107.30), and no DIN 985 tie nut (-66.45 to -61.45).

## 3. Free-body read (LR2 section 3; PSRU lane rows F-P1 to F-P8; DN 32 (d), no stress arithmetic)

| # | Part, feature | Load path as built | What the print adds | Arm, cross-layer | Fix |
|---|---|---|---|---|---|
| F-P1 / LR2 F4 | te_spider_out posts, te_carrier_out_top | The pin-top share of the planet load goes through the carrier ring and back to the spider through 3 Ø16 posts. M5 x 45 runs through the full post into the nut in its pocket. The nut bears up on the pocket roof. | Racking bends the post from its root. Screw preload holds the post layers in compression; the steel screw carries the tension. | arm removed from the print | as built (C3-1) |
| C3-1 | te_spider_out post outer 4 mm (r 84 to 88) | carrier clamp | Before the fix, the post base sat over air. | n/a (print) | posts run from the underside -114.30 |
| F-P2 | female seat cone | The -Z sun load and the tie preload bear on the 45° cone; the radial component becomes hoop in the spider lip. | hoop in the layer plane | 0 | none |
| C3-2 | te_spider_out throat web (-107.30 to -105.30, r 3 to 6.5) | Tie head up through the PTFE onto the web underside, into the counterbore wall and the cone contact | short ledge; bending in the layer plane; bridged over the Ø13 counterbore | in plane | none |
| F-P3 | te_sun_shaft axial | -Z: male cone onto the spider. +Z: hub top -27.20 on the upper PTFE onto te_spider_in. Tie preload: nut on the pocket floor -66.45 down to the cone. | compression across the layers (axis-vertical print) | 0 | none |
| C3-3 | te_sun_shaft tie nut pocket (θ 180, 5.2 tall) | rod torque down the Ø52 waist past the pocket to the output teeth | section cut at -66.45 to -61.25; torque stays about z | none added | none |
| F-P4 / LR2 F6 | hex socket 16 A/F, -51.33 to -27.20 | rod torque on the flats (in plane), torsion down the waist | none added | 0 | none |
| F-P5, F-P8 | sun teeth, planets | 3 / 5 planets balance the sun loads; each planet bore rides on its pin in plane; the helical couple becomes a radial pair on the pin | none | 0 | none |
| F-P6 | te_spider_out pin holes Ø20, blind 8.8 | pins straddled from the spider to the carrier ring; the output planet bears -Z on the out_lo washer onto the spider top | bearing in plane; compression | 0 | none |
| F-P7 / LR2 F9 | te_spider_in pin holes Ø16, blind 8.8 from the underside | input pins cantilevered, drag only; planet +Z on the in_hi washer; sun +Z through the PTFE | bearing in plane; compression | 15.5, drag only | none |
| LR2 F8 | te_ring_out, te_ring_in | axial load through the spacers and the cup shoulder in compression; torque through 3 radial Ø4 pins in flat-floored holes | pin bearing tangential, in the layer plane | 0 | none |

No printed part on the seven is missing a load feature. Fix C3-1 is a print fix.

## 4. Renders

`output/topend/renders/c3_te_planet_out.png`, `c3_te_planet_in.png`, `c3_te_ring_out.png`, `c3_te_ring_in.png`, `c3_te_spider_out.png`, `c3_te_spider_in.png`, `c3_te_sun_shaft.png` (MEASURED: C3_RENDER_OK 7 PNG).

## 5. Tests

`python -m pytest tests/test_topend.py -q -m s4`: **21 passed, 9 failed** (MEASURED, 4.9 s). TE-B2 is now green (all five gear parts are present).

The shared probe outputs results/probes/topend.json and topend_fcstd.json are dated 02:03, before every C3 gear build. Lane rules bar me from writing them.

| Red | Owner |
|---|---|
| TE-B1, B4, B5 | others: the first errors name te_drill_flange, te_iris_bevel and te_pinion_* (FCStd missing under parts_cache/step8 or object absent in the stale probe) |
| TE-B6 | others: te_stub_shaft "Flat" label missing in the probe; te_drill_flange and te_iris_bevel not probed |
| TE-B7, B15 | stale probe: C2 bevels and pinions plus my five gear parts "not probed"; probe rerun needed (with correction 6 for the planet counts). c3_tooth_check.json carries the same checks, all passing. |
| TE-B8 | stale probe: 22578 pairs swept, 27261 required |
| TE-B12 | stale probe: other parts' FCStd newer than the probe |
| TE-B14 | Designer completeness file absent |
| TE-M4 (s6) | expected red per correction 7 until the probe reads the sun axis from geometry |

## Files

- build_parts/pd_te_{planet_out (library), planet_in, ring_out, ring_in, spider_out, spider_in, sun_shaft}.py
- parts_cache/topend/te_{planet_out, planet_in, ring_out, ring_in, spider_out, spider_in, sun_shaft}.FCStd and .json
- results/topend/c3_fits.json, c3_tooth_check.json
- output/topend/renders/c3_*.png (7)
- research/quinn/cr_scratch/step12.6.4_key_proposals_c3.md (all keys merged)
- research/quinn/cr_scratch/step12.6.4_c3/: run_one.ps1, run_check.py, check_c3.py, try_tools.py, probe_topend_c3.py, run_builds.sh (old), logs/ (exits.txt, c3_stage_results.json, build and check logs)
