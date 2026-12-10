# Step 12.6.4 lane C3: PSRU double planetary parts, exploratory build (The Engineer, 2026-12-10)

Parts: te_planet_out, te_planet_in, te_ring_out, te_ring_in, te_spider_out, te_spider_in, te_sun_shaft. PETG. Frame z_F. Geometry from `build_parts/te_geo_psru.py` psru(p) (Loftsman r2, Topologist SIGN WITH EDITS); 0 FALLBACK keys. Tags: MEASURED (read off a built solid or a log), DERIVED, DECLARED, ASSUMED.

**State: 2 of 7 parts built (spiders). The five gear parts are scripted and their tooth tools build valid, but the Body builds were stopped by Claude Code's low-memory reaper before they saved. Rerun on the orchestrator's word, one at a time (section 1).**

## Corrections to the brief

1. **te_geo_psru "part" field is the instance id for planets** (te_planet_out_030 and so on). The lane library maps members to registry ids by role and stage (`part_of`). No geometry effect.
2. **te_geo_psru.tie() is stale against the merged keys.** It draws the waist nut pocket 4.9 tall around tie_nut_z (-66.40 to -61.50, ISO 4032). params (key merge 4) holds tie_nut_z -63.95 and tie_nut DIN 985 [8.0, 5.0]: pocket -66.45 to -61.25 (DERIVED). pd_te_sun_shaft.py reads the keys. Owner of the te_geo fix: PSRU lane.
3. **Post overhang (fix C3-1).** Posts D16 at r 80 reach r 88; the te_spider_out disc ends at r 84 (D168). A post started on the disc top prints its outer 4 mm in air. Built: each post runs from the spider underside -114.30 (bed) to -71.10. Nut pockets open at the post OD. Key proposal te_psru.post_z [-114.30, -71.10].
4. **Nut pocket inner end r 75.381, not 75.4.** ISO 4032 M5 corner, corners radial: 80 - 8/√3 = 75.381 (DERIVED). 75.4 leaves 0.019 radial interference with the nut corner.
5. **Ring-pin hole floor: flat** at r 106 (Topologist r2 NOTE 4 asks 12.6.4 to state it). Web 4.0 to root r 102; te_dowel_ring_pin bears line-to-line on the floor.
6. **Shared probe still counts teeth from the record-level `teeth` entry only** (probe_topend.py line 259). Planets sit off the z_F axis at three or five centres, so one record-level shell cannot count all instances. Lane records carry per-instance `teeth` (as lane C2 does for pinions). Fix for the Software Engineer: `ins.get("teeth") or r.get("teeth", [])`. Scratch copy with that line: `step12.6.4_c3/probe_topend_c3.py`.
7. **TE-M4 reads the sun axis from its centre of mass.** The tie nut pocket at θ 180 moves the sun's centre of mass off z_F. Estimate (DERIVED, before build): about 0.05 mm, over the 0.01 limit. Fix for the Software Engineer: read the axis from the sun's coaxial cylindrical faces. To be measured when te_sun_shaft builds.
8. **Rotation fields per amendment P4a:** "rotates": true on all seven parts. There are no axis fields; z_F is the default, and planets are swept about z_F.

## 1. Build

Library: `build_parts/pd_te_planet_out.py` (loaded as "c3lib" by the other six scripts, the lane C2 pattern; no new shared helper file). Each script's main() calls preflight_check before newDocument (F-14 checked on all seven: 0 errors, MEASURED).

Helical teeth: one closed transverse outline wire per section plane, turned sense x 360 (z - z_ref) / lead, ruled loft through ends_z. Each tooth has an involute B-spline (31 points), a radial line below r_b where r_b > root_r, a root fillet 0.465 tangent to flank and root circle, a root arc and a tip arc. The seam is at the tooth-0 tip-land midpoint (ring cutter: root-land midpoint at phase + 180 / z).
- External members: common with a face blank of r tip_r + 0.5, with a 0.5 x 45 chamfer cone per end, each revolved with its seam at that end's tooth-0 centre.
- Rings: solid disc r 110 minus the full-outline cutter.
- One PartDesign::Boolean per Body.

### Tooth tools (scratch try_tools.py, freecadcmd, all MEASURED)

| Member | Edges / section | Sections | Twist per segment (deg) | Limit (deg) | Fillet tangent r | Tool | Valid, solids |
|---|---|---|---|---|---|---|---|
| out planet 40 | 321 | 7 | 1.6927 | 1.7862 | 37.099 | 77553.131 mm3 | True, 1 |
| out sun 20 | 161 | 10 | -2.2569 | 2.4431 | 17.744 | 19302.330 | True, 1 |
| in sun 60 | 361 | 6 | -1.3542 | 1.4553 | 57.766 | 179361.392 | True, 1 |
| in planet 20 | 161 | 10 | 2.2569 | 2.4806 | 17.225 | 18618.733 | True, 1 |
| ring 100 cutter | 601 | 5 | 1.0156 | 1.1346 | 101.721 | 565176.809 | True, 1 |

Twist signs match the hands (sun L negative, planets and rings R positive). Each fillet tangent radius lies outside the TE-B15 sample radii: out planet samples from 37.451, in sun from 58.086, ring to 101.335 (DERIVED from te_geo samples).

### Part builds

| Part | Script | Result | Evidence |
|---|---|---|---|
| te_spider_out | pd_te_spider_out.py | exit 0, STEP8_PD_OK, TE_C3_RECORD_OK | 1 Body. Features: disc and seat bore, post, pin hole, screw hole, nut pocket. Volume 271847.350 mm3, 0.3452 kg. bbox x ±84, y -84 to 88, z -114.30 to -71.10. print_round false (168 x 172, ≤ 300). Equals its OCCT reference (save check). |
| te_spider_in | pd_te_spider_in.py | exit 0, both sentinels | 1 Body. Features: disc and bore, pin hole. 331989.964 mm3, 0.4216 kg, Ø192 x 12, print_round true. |
| te_ring_out | pd_te_ring_out.py | killed (low memory) before save | Body built: volume 105683.688 mm3 against reference 105683.719 (log). Process reached 8 GB working set; about 45 min in pb.save. No FCStd written. |
| te_planet_out | pd_te_planet_out.py | killed (low memory) | 2 of 3 Bodies built, each equal to its reference (103743.584 mm3). Process at 21 GB. No FCStd written. |
| te_planet_in, te_ring_in, te_sun_shaft | scripts written | not started (queued behind the killed runs) | tools valid (table above) |

All logs and exits are in `step12.6.4_c3/logs/`. Records follow amendment P4a and carry `meshes_with`, per-instance `teeth`, and `seat_on: te_spider_out` (sun). Each record gives mass from te_mass.density PETG 1.27 (ASSUMED).

**Rerun (on the word):** run `sh research/quinn/cr_scratch/step12.6.4_c3/run_builds.sh <part>` one part at a time, never two in parallel, with no other lane's FreeCAD job running. Observed peaks: about 7 GB per planet Body (Boolean fuse of a 2000-face tool with Refine on the following pocket) and 8 GB for a ring. Expected run times: planets about 15 min per Body, ring 45+ min, sun similar or longer. Order: te_planet_out, te_planet_in, te_ring_out, te_ring_in, te_sun_shaft (sun last; tie_nut_z -63.95 confirmed merged in params).

## 2. Checks (`step12.6.4_c3/check_c3.py` → results/topend/c3_fits.json, c3_tooth_check.json)

- **Solids (MEASURED):** both spiders valid, 1 solid, 1 shell (46 and 16 faces).
- **Fits on the built spiders (MEASURED; common, least distance):**

| Pair | Common mm3 | Least | Want |
|---|---|---|---|
| te_spider_out posts / te_carrier_out_top | 0.000 | 0.000 | 0 |
| te_spider_out / 3 out_lo thrust washers | 0.000 | 0.000 | 0 |
| te_spider_out / 3 te_nut_carrier proxies (B2, -109.65 to -104.95) | 0.000 | 0.000 | 0 |
| te_spider_out / te_ptfe_washer_bottom | 0.000 | 0.200 | 0.20 running gap |
| te_spider_in / 5 in_hi thrust washers | 0.000 | 0.000 | 0 |
| te_spider_in / te_sun_bushing_upper | 0.000 | 0.000 | 0 |
| te_spider_in / te_ptfe_washer_sun_upper, te_ptfe_washer_aft | 0.000 | 0.000 | 0 |
| te_carrier_out_top / 3 output pins | 0.000 | 0.000 | 0 |

- **Sweep:** spiders against every other cached instance, 443 pairs: 0 pairs over 1e-9 mm3 (MEASURED). This covers the output pins in the D20 blind holes (floor -111.10 = pin bottom) and the input pins in the D16 holes (top -17.40 = pin top).
- **Not yet measured:** tooth surface samples, tooth counts and hands, meshes at the drawn phase, planet bores, ring bands, ring pins, the seat cone, and rod engagement (TE-M7). The check script covers all of them (it runs the TE-B15 distance per sample, the count_teeth shell per instance, and a hand read from the tooth twist across the band) and runs once the five gear parts save.
- **Hardware gaps (owner B2, te_fastener_heads):** no tie screw head (ISO 4762 M5 x 50, z_F -113.30 to -108.30), no tie PTFE washer (-108.30 to -107.30) and no DIN 985 tie nut (-66.45 to -61.45). The carrier nuts now sit at -109.65 to -104.95, 0.10 below the pocket roof. The KP draws them on the roof, -109.55 to -104.85.

## 3. Free-body read (LR2 section 3; PSRU lane rows F-P1 to F-P8; DN 32 (d), no stress arithmetic)

| # | Part, feature | Load path as built | What the print adds | Arm, cross-layer | Fix |
|---|---|---|---|---|---|
| F-P1 / LR2 F4 | te_spider_out posts, te_carrier_out_top | The pin-top share of the planet load goes into the ring, then back to the spider through 3 posts D16. M5 x 45 runs from the flush head (-66.10) through the ring and the full post into the nut in the pocket at -107.30. The nut bears up on the pocket roof (roof normal -Z). | Racking bends the post from its root. The screw preload holds the post layers in compression; the steel screw carries the tension. | Arm removed from the print | as built (C3-1 posts to the bed: printability, no load change) |
| C3-1 (new) | te_spider_out post outer 4 mm (r 84 to 88) | carrier clamp | Before the fix, the post base over air needs supports or sags. | n/a (print) | posts run from the underside -114.30 |
| F-P2 | female seat cone | The -Z sun load and the tie preload go onto the 45° cone; the radial part becomes hoop in the spider lip | Hoop lies in the layer plane (spider prints flat) | 0 | none |
| C3-2 (new) | te_spider_out throat web (z_F -107.30 to -105.30, r 3 to 6.5) | Tie head up through the PTFE onto the web underside; the web carries the load into the counterbore wall r 6.5 and up to the cone contact r 10 to 12.5 | Short ledge, span 2.25 to 3.5 from the counterbore wall, 2.0 thick: bending lies in the layer plane, the ledge is bridged over the D13 counterbore at -107.30 | in plane, no cross-layer tension | none |
| F-P3 | te_sun_shaft axial | -Z: male cone onto the spider. +Z: hub top -27.20 on the upper PTFE onto te_spider_in. Tie preload: nut on the pocket floor -66.45, down through the waist and output hub to the cone. | compression across the layers (axis-vertical print) in both senses | 0 | none |
| C3-3 (new) | te_sun_shaft tie nut pocket (θ 180, x -27 to +4.7, 5.2 tall) | Rod torque from the socket down the D52 waist past the pocket level to the output teeth | the pocket cuts the section at -66.45 to -61.25; the torque stays about z, as in F-P4; no arm added | none added | none |
| F-P4 / LR2 F6 | hex socket 16 A/F, -51.33 to -27.20 | rod torque on the flats (in plane), torsion down the waist | none added | 0 | none |
| F-P5, F-P8 | sun teeth, planets | 3 / 5 planets balance the sun loads. The planet bore rides on the pin in plane; the helical couple becomes a radial pair on the pin. | none | 0 | none |
| F-P6 | te_spider_out pin holes D20, blind 8.8, floor 3.2 | pins straddled from spider to ring; output planet -Z through the out_lo washer onto the spider top | bearing in plane; washer load is compression | 0 | none |
| F-P7 / LR2 F9 | te_spider_in pin holes D16, blind 8.8 from the underside, top skin 3.2 | input pins cantilevered, drag only; planet +Z through the in_hi washer onto the spider underside; sun +Z through the PTFE onto the spider and the aft PTFE | bore bearing in plane; compression | 15.5, drag only (LR2 F9) | none |
| LR2 F8 | te_ring_out, te_ring_in | Axial ±209.2 N through the spacers and cup shoulder in compression. Torque through 3 radial D4 pins in flat-floored holes, r 106 to 110. | pin bearing tangential, in the layer plane (rings print flat) | 0 | none |

No missing printed load feature found on the seven parts. Fix C3-1 is a print fix.

## 4. Renders

`output/topend/renders/c3_te_spider_out.png` and `c3_te_spider_in.png` (MEASURED: C3_RENDER_OK 2 PNG). The gear renders come from check_c3.py after the builds.

## 5. Tests

`python -m pytest tests/test_topend.py -q -m s4`: **20 passed, 10 failed** (MEASURED, 6.7 s).

| Red | Mine / waiting |
|---|---|
| TE-B2: te_planet_in, te_planet_out, te_ring_in, te_ring_out, te_sun_shaft absent | **mine**: builds killed by the memory reaper; rerun on the word |
| TE-B7, B15: PSRU members not probed | **mine** (not built), plus shared probe correction 6 for planet counts |
| TE-B1, B4, B5, B6, B8, B12 | shared probe outputs (results/probes/topend*.json) are stale or missing for the current cache; first errors name other lanes' parts. No error names a spider. |
| TE-B14 | Designer completeness file absent |
| TE-M4 (s6) | expected red from correction 7 until the probe reads the sun axis from geometry |

## Files

- build_parts/pd_te_{planet_out (library), planet_in, ring_out, ring_in, spider_out, spider_in, sun_shaft}.py
- parts_cache/topend/te_spider_out.FCStd/.json, te_spider_in.FCStd/.json
- results/topend/c3_fits.json, c3_tooth_check.json (spiders only so far)
- output/topend/renders/c3_te_spider_out.png, c3_te_spider_in.png
- research/quinn/cr_scratch/step12.6.4_key_proposals_c3.md
- research/quinn/cr_scratch/step12.6.4_c3/ (run_builds.sh, try_tools.py, check_c3.py, probe_topend_c3.py, logs/)
