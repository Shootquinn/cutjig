# Step 12.6.4 lane C1: back-cap parts, exploratory build (The Engineer, 2026-12-10)

Parts: te_backcap_cup, te_backcap_plate, te_ring_spacer_lower, te_ring_spacer_mid. Frame z_F. Geometry from `build_parts/te_geo_backcap.py` `backcap(p)` (profiles and feature table, Topologist SIGN 12.6.3); 0 FALLBACK keys fired. Tags: MEASURED (read off the built solid), DERIVED, DECLARED, ASSUMED.

## Corrections to the brief

1. **probe_topend.py crashes on the shared cache.** `tests/probes/probe_topend.py` line 258 calls `sh.CenterOfMass` on the Body shape. Under FreeCAD 1.1.4 a PartDesign Body whose last feature is a Pocket or PolarPattern returns a one-solid `Compound`, which has no `CenterOfMass`. The probe prints `TOPEND_PROBE_FAIL`. Bodies of this type in parts_cache/topend now: te_backcap_cup, te_backcap_plate, te_bushing, te_carrier_out_top, te_iris_flange, te_jaw_coupling, te_planet_pin_in, te_rod, te_stub_shaft, te_support_box (MEASURED). TE-B6, B7, B8, B12 and B15 cannot go green for any lane until it is fixed. Fix (Software Engineer, one line): `list((sh.Solids[0] if len(sh.Solids) == 1 else sh).CenterOfMass)`. The lane ran a patched copy in the session scratchpad (not in the repo); results in section 3.
2. **Plate barrel-dowel hole span.** The feature table gives "r 110 to 76.3 through the socket wall". The built tool runs r 119.0 to 73.0 (the dowel span, `te_backcap.dowel_barrel_hole_depth` 45 from the OD r 118, plus 1.0 tool overrun). Removed material is the same: the plate holds material only between r 76.3 and 110 at z_F -123.5 (DERIVED).
3. **Radial holes counted per hole.** A radial hole at theta and the one at theta + 180 share an axis line. The 12 cup radial holes lie on 9 lines (MEASURED); counts below are per hole, by face centroid azimuth.
4. **Lane helpers.** The scripts import `build_parts/te_b2_common.py` (lane B2) for `write_record`, `lab`, `cyl_radial`, `polar`; no new shared helper file. Lane scratch (logs, check script, check json): `research/quinn/cr_scratch/step12.6.4_c1/`.

## 1. Build

| Part | Script | freecadcmd exit | Sentinel | Body | Features (labels) | Volume mm3 | Mass kg | bbox z_F | Extents |
|---|---|---|---|---|---|---|---|---|---|
| te_backcap_cup | build_parts/pd_te_backcap_cup.py | 0 | STEP8_PD_OK, TE_B2_RECORD_OK | 1 | cup and bores; bolt hole; nut pocket; nut pocket pattern; ring pin dowel hole; ring pin dowel hole pattern; barrel dowel hole; barrel dowel hole pattern | 1299665.177 (MEASURED) | 1.6506 (DERIVED, PETG 1.27 ASSUMED) | -128.5 to 0.0 | 236.0 x 236.0 x 128.5 |
| te_backcap_plate | build_parts/pd_te_backcap_plate.py | 0 | STEP8_PD_OK, TE_B2_RECORD_OK | 1 | plate and bores; barrel dowel hole; barrel dowel hole pattern | 239495.352 (MEASURED) | 0.3042 (DERIVED) | -128.5 to -116.5 | 220.0 x 220.0 x 12.0 |
| te_ring_spacer_lower | build_parts/pd_te_ring_spacer_lower.py | 0 | STEP8_PD_OK, TE_B2_RECORD_OK | 1 | spacer ring | 132092.033 (MEASURED) | 0.1678 (DERIVED) | -116.5 to -88.3 | 220.0 x 220.0 x 28.2 |
| te_ring_spacer_mid | build_parts/pd_te_ring_spacer_mid.py | 0 | STEP8_PD_OK, TE_B2_RECORD_OK | 1 | spacer ring | 75414.246 (MEASURED) | 0.0958 (DERIVED) | -72.3 to -56.2 | 220.0 x 220.0 x 16.1 |

- Each Body equals its OCCT reference solid (revolve of the te_geo profile minus the feature-table tools): xor ≤ 1e-5, centre of mass and bbox minimum ≤ 1e-3 (PartBuild.save). Every sketch DoF 0 (FP-11). Pockets carry no Reversed or Midplane; the direction invariant holds (FP-10).
- Records: `moves: true`, `rotates: true` (DECLARED: the back cap hangs from te_drill_flange and turns with it), `frame: "z_F"`, `make: "print"`, `print_round: true`, `material: "PETG"`, features, mass_kg, volume_mm3, bbox, per-instance rows. Logs: `step12.6.4_c1/logs/pd_te_*.log`, `exits.txt`.
- Revolve seam at theta 15 deg (Topologist). Radial sketches assert normal and origin at build (theta 90 at r 119 for the ring pins, theta 30 at r 119 for the barrel dowels).

## 2. Checks (`step12.6.4_c1/check_c1.py`, freecadcmd exit 0, `check_c1.json`)

**Solids.** All four valid, 1 solid, 1 shell (MEASURED).

**Feature counts against the te_geo_backcap feature table (MEASURED on the built solid).**

| Part | Feature | Table | Built | Where |
|---|---|---|---|---|
| cup | bore D20.5 / D206 / D220 | 1 / 1 / 1 | 1 / 1 / 1 | cylinders r 10.25, 103, 110 |
| cup | bolt hole D6.6 | 12 | 12 | axes on r 110.5 (min = max), z_F -34.4 to 0.0 |
| cup | nut pocket | 12 | 12 | 12 roof planes at z_F -25.0, 12 floor planes at -30.4 |
| cup | ring pin dowel hole D4 | 6 | 6 | theta 90/210/330 at z_F -80.3 and -48.2 |
| cup | barrel dowel hole D4 | 6 | 6 | theta 30/90/150/210/270/330 at z_F -123.5 |
| plate | bore D141 / socket D152.6 | 1 / 1 | 1 / 1 | cylinders r 70.5, 76.3; OD r 110 |
| plate | barrel dowel hole D4 | 6 | 6 | theta 30 + 60n at z_F -123.5 |
| spacers | none | 0 | 0 | annulus r 103 to 110 |

**Mates among the four (MEASURED).** 6 pairs; common volume 0.000 mm3 on every pair. Contacts at distance 0.000: cup/plate, cup/lower spacer, cup/mid spacer, plate/lower spacer. z mates: cup rim / plate bottom 0.000; plate top / lower spacer bottom 0.000. Radial mates: plate, lower spacer, mid spacer OD r 110.000 = cup bore r 110 (line-to-line). Spacer faces against the held PSRU ring bands: lower spacer top / output ring bottom -88.3: 0.000; output ring top -72.3 / mid spacer bottom: 0.000; mid spacer top / input ring bottom -56.2: 0.000 (DERIVED from the held values; the ring bodies are the PSRU lane's).

**Against built neighbours (MEASURED, information).** Common 0.000 mm3 against te_dowel_barrel x 6 (contact 0.000 in cup and plate), te_dowel_ring_pin x 6 (contact 0.000 in the cup), te_fastener_heads te_nut_flange_00 to _11 (contact 0.000: nuts seated on the pocket roofs), te_ptfe_washer_bottom (contact 0.000 on the plate top), te_ptfe_washer_aft (0.200 to the aft wall, the running gap ruled by the Topologist).

**Print envelope.** Round parts: cup 236.0 x 236.0 x 128.5, plate 220.0 x 220.0 x 12.0, spacers 220.0 x 220.0; all ≤ 360, x = y (MEASURED).

## 3. Free-body read against LR2 section 3 and the back-cap lane rows

| # | Part | Load path as built | What the print adds | Arm, cross-layer | Status |
|---|---|---|---|---|---|
| LR2 F1 / lane B1 | cup ↔ te_drill_flange | hang load → cup wall → 12 M6 nuts bearing up on the pocket roofs z_F -25.0 → bolts on PCD 221.0 → flange | roof prints on solid layers below it (aft face on the bed, build Z = -z_F); the bridged face is the pocket floor -30.4, unloaded | 0: bolt axes on r 110.5 (MEASURED), wall r 103 to 118 | as built; no inserts |
| lane B2 | cup nut-pocket inner web | none (wrench torque on the slot flats, in the layer plane) | web 1.611 to the D206 bore (DERIVED, geo lane) | none | as built |
| lane B3 | cup side wall | axial tension down the tube | nothing | along the part axis | as built |
| lane B4 | cup aft wall | sun +Z thrust → aft PTFE → aft wall → flange underside | aft wall backed by the flange over its face | 0 | as built |
| LR2 F7 / lane B7 | plate, cup ↔ barrel dowels | barrel → 6 D4 dowels at z_F -123.5 → plate socket wall and cup wall | horizontal holes, round, no teardrop | 0: all interfaces line-to-line (MEASURED 0.000) | as built |
| lane B5 | plate floor ledge | bottom PTFE r 76.3 to 84 over the socket wall only | ledge r 70.5 to 76.3 carries nothing | 0 | as built (bottom PTFE contact on the plate top MEASURED 0.000) |
| lane B9 | plate in the cup | spacer and ring -Z load → plate → 6 dowels | plate bending in the layer plane (prints flat) | none added | as built |
| LR2 F8 / lane B6, B8 | spacers, ring pins | ring axial thrust through the spacers in compression; ring torque through radial D4 pins, tangential in the layer plane | none | 0: spacers and rings line-to-line at r 110 and on z | as built |
| **C1-1 (new)** | cup → te_drill_flange, torque | ring reaction torque (BC) → ring pins → cup lower wall → upper wall → 12 bolt shanks in D6.6 holes and the D236 pilot recess (z_F -4 to 0) → flange | bolt-shank bearing on the vertical D6.6 hole walls and the pilot fit on the cup OD: both tangential, in the layer plane of a cup printed on its aft face | 0: ring pins r 110 to 118, bolts r 110.5, pilot r 118, one wall section | row added; no fix needed (no feature added, no cross-layer path) |

No tab, boss, ear, clip or hinge on the four parts. Out of scope (M8): drilling loads, stiffness, iris torque, socket tilt, barrel clearance.

## 4. Renders

`output/topend/renders/c1_te_backcap_cup.png`, `c1_te_backcap_plate.png`, `c1_te_ring_spacer_lower.png`, `c1_te_ring_spacer_mid.png` (isometric, facet shaded; cup viewed from below so the rim, bore and radial holes show).

## 5. Tests

Run: `python -m pytest tests/test_topend.py -q -k "B1 or B3 or B4 or B5 or B6 or B7 or B8 or B12 or B13"` → 11 failed, 15 passed (the -k also selects B10, B11, B14, B15 by substring).

| Test | Result | Owner of the red |
|---|---|---|
| TE-B3 record fields | PASS (all records in the cache, mine included) | |
| TE-B13 print envelope | PASS | |
| TE-B1, B4, B5, B10 | MISSING results/probes/topend_fcstd.json | shared probe run (probe_step8_fcstd.py on parts_cache/topend) |
| TE-B6, B7, B8, B12, B15 | MISSING results/probes/topend.json | shared probe run, blocked by correction 1 (probe_topend.py crash) |
| TE-B11 | pd_te_fastener_heads.py no preflight_check; te_assemble.py no document; no ParamsSlice probed | lanes B2 and B3; shared probe run. No C1 script named |
| TE-B14 | MISSING designer completeness | Designer |
| 15 ctrl_ functions | PASS | |

Lane pre-run on the four C1 parts (probe_step8_fcstd.py into the scratchpad: `STEP8_FCSTD_PROBE_OK 4`; patched probe_topend copy: `TOPEND_PROBE_OK 4 parts, 6 internal pairs`), checked with the test functions: TE-B1 0, B3 0, B4 0, B5 0, B6 0 (feature labels match the records; REQ "bore", "bolt hole", "nut pocket", "dowel hole" present on the cup), B8 0 (6 pairs, 0 over 0.01 mm3), B12 0, B13 0 errors. B7 and B15 name no C1 part. No red is the lane's.

Key proposals: `step12.6.4_key_proposals_c1.md` (te_backcap.seam_deg 15.0, te_backcap.tool_overrun 1.0, te_mass.petg 1.27).
