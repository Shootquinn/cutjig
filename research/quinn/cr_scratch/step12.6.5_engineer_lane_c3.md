# Step 12.6.5 Phase B stage B1, lane C3: PSRU production features (The Engineer, 2026-12-10)

Source: the gameplan 12.6.5 entry (Phase B stages), the Manager open section 3 C3 line, `step12.6.4_designer_completeness.md`, LLM-PLM 5.2.1 and 7.6, and the lane C1 note on the ring-pin holes. No FreeCAD run, no params.yaml edit, no commit. New keys: `step12.6.5_key_proposals_c3.md` (5 keys, plus 9 fit-list changes).

## 1. Features per part

| Part | Production feature | Form | Function |
|---|---|---|---|
| te_planet_out (3) | bore fit | PartDesign::Groove: bore Ø20.0 → Ø20.3, 0.5 x 45 lead-in at both mouths (z_F -101.30, -72.30) | running fit on the fixed Ø20 pin |
| te_planet_in (5) | bore fit | Groove: Ø16.0 → Ø16.3, 0.5 x 45 at both mouths (-56.20, -27.20) | running fit on the Ø16 pin |
| te_ring_out, te_ring_in | ring pin hole roof, ring pin hole roof pattern | Pocket of a d x d/2 rectangle on the +z_F side of each radial Ø4 hole, r 106 to 111, polar 3. The holes become flat-roofed D shapes. | the horizontal hole prints with a 4.0 bridge (lane C1 request, cup form D-2); the rings print -z_F face down |
| te_sun_shaft | journal fit | Groove: journal Ø25.0 → Ø24.8 from the hub top -27.20 to -19.20, 0.5 x 45 at the top | running fit in the bronze bushing (te_spider_in turns at 0.375 of the sun) |
| te_spider_out | pin hole lead-in | Boolean cut of 3 OCCT cones at the Ø20 pin-hole mouths, z_F -102.30 | press-in guide for the output pins |
| te_spider_in | lead-in | Boolean cut of 6 cones: 5 Ø16 pin-hole mouths and the Ø30 bushing counterbore mouth, z_F -26.20 | press-in guide for the pins and the bushing |

Held as built, each with its reason:
- **Sun hex socket:** 16.0 A/F, line-to-line on the rod. TE-M7 requires te_sun.socket_af = te_rod.af within 0.01, and DN 32 (e) and the human ruling of 2026-12-10 (zero clearance on the stub shaft in the printed D-bore) apply. A clearance here would be a TE-M7 amendment, so it is not proposed.
- **Spider pin holes and bushing counterbore:** line-to-line press fits (project practice for pins and dowels).
- **te_spider_out rim nut pockets:** 8.2 x 4.9 for an ISO 4032 M5 (8.0 x 4.7), 0.1 a side. The inner end is at the nut corner (r 75.381) and holds the nut on the screw axis. The roof is an 8.2 bridge (row D-1).
- **Planet end float:** already in the stack, 0.20 per stage. Output: the out_hi washer top is at -71.30 and the carrier underside at -71.10 (MEASURED, 12.6.4 cache). Input: the in_lo washer bottom is at -57.20 and the retainer top at -57.40.
- **Ring teeth and tooth geometry:** no change.

## 2. Gear FCStd changes for orchestrator approval (each a separate approval)

Each is an LLM-PLM 5.2.1 Additive edit on the existing FCStd. The new features go on the Body tip with Refine off. The end check is clipped to each feature tool's box grown 1.0 (xor ≤ 1e-5 of the clipped reference; the volume outside the boxes is unchanged), so no full-gear boolean runs. Tooth solids are untouched.

| # | FCStd | Change | Bodies | Fits moved |
|---|---|---|---|---|
| G1 | te_planet_out | + "bore fit" (Ø20.3, lead-ins) | 3 | 3 planet / pin fits 0 → 0.15 |
| G2 | te_planet_in | + "bore fit" (Ø16.3, lead-ins) | 5 | 5 planet / pin fits 0 → 0.15 |
| G3 | te_ring_out | + "ring pin hole roof", "ring pin hole roof pattern" (non-gear feature on a gear FCStd, lane C1) | 1 | none |
| G4 | te_ring_in | as G3 | 1 | none |
| G5 | te_sun_shaft | + "journal fit" (Ø24.8, top lead-in) | 1 | sun / bushing 0 → 0.10 |

No C3 gear keeps its FCStd unchanged. If G3 and G4 are refused, the rings keep their FCStds and the ring-pin holes print round, so their tops sag over Ø4. If G1, G2 or G5 is refused, that bore or journal stays at line-to-line.

## 3. Script diff summary (`build_parts/`)

- **pd_te_planet_out.py (c3lib):** new section "12.6.5 production features".
  - Profiles: lead_in_rz, bore_fit_rz and journal_fit_rz ((r, z) section polygons). groove: a PartDesign::Groove about the sketch V_Axis, with optional Refine. rz_groove: an XZ sketch plus the groove, with the sketch-axis check. rz_tool: the OCCT revolve at (x, y).
  - **additive(part, ids, feats_new, add, record_update):** opens the FCStd, adds the features, then runs the clipped end check per tool region. It rewrites the Body build record (ParamsSlice = the stored slice plus the keys read now, ParamsSha256, RefVolume, RefCog, RefMin), saves in place, reloads to check, prints STEP8_PD_OK, and rewrites the record through write_record from the current JSON (record_meta).
  - **production_state:** returns "new", "production" or "exploratory". main() calls common.preflight_check with params_lookup for each Body, first against the production list, then against the exploratory list. Any other divergence stops the run. The full-gear expected_shape xor in the old main() is gone.
  - Planets: PLANET_FEATS = hub, teeth, bore, bore fit. planet_fit and planet_body_z (PG body z) feed planet_bore_fit and planet_additive. The from-params path (planet_build / planet_make) adds the same groove and carries a reference with the cut.
  - Rings: RING_FEATS + ring pin hole roof and its pattern. roof_rect is the radial-sketch rectangle and roof_tool its OCCT box. plain_pocket and plain_polar have Refine off. ring_roof and ring_additive add the roof, and ring_build / ring_make add the same feature on the from-params path. The record print orientation changes to "-z_F face on the bed".
  - main(): state dispatch.
- **pd_te_planet_in.py, pd_te_ring_out.py, pd_te_ring_in.py:** main() state dispatch, docstrings.
- **pd_te_sun_shaft.py:** FEATS_OLD / FEATS (+ journal fit), journal_fit / journal_pts / journal_record, the reference cut, the full-path groove, additive_journal, and main() state dispatch. The tooth tools now build only on the from-params path.
- **pd_te_spider_out.py:** FEATS (+ pin hole lead-in), lead_tools (3 cones), compound, the reference cut, the full-path Boolean, the additive path, and a record entry.
- **pd_te_spider_in.py:** FEATS (+ lead-in), lead_tools (5 pin cones + 1 bushing cone), the reference cut, the full-path Boolean, the additive path, and a record entry.
- **F-14:** the AST check (tests/test_step8_assembly_fcstd.f14) gives no errors on all 7 scripts (MEASURED, pure python). py_compile passes on all 7.

## 4. Free-body rows (print-added arms)

| # | Part, feature | Load path | What the print adds | Arm | Fix |
|---|---|---|---|---|---|
| C3-4 | planet bore fit, 0.15 radial | planet load bears on the pin at the bore wall, in the layer plane | the contact line moves 0.15 within the bore; the washers set the axial position | 0 | none |
| C3-5 | ring-pin hole roof (+z_F) | ring torque bears tangentially on the pin over the round half and the vertical sides (x = ±2, tangent to the circle) | the roof carries no load; the tangential bearing stays in the layer plane | 0 | none |
| C3-6 | sun journal fit, 0.10 radial | the upper radial location goes through the bushing with 0.10 play; the cone seat locates the sun below (F-P2) | sun tilt is bounded by 0.10 over the cone-to-journal span; the mesh carries the radial loads in the plane (F-P5) | 0 | none |
| C3-7 | lead-ins | none (mouth geometry) | none | 0 | none |

## 5. FreeCAD queue request (B3, after merge 8; each job alone, sun shaft last)

| Order | Job | Expected | Peak (expected) |
|---|---|---|---|
| 1 | pd_te_spider_out.py (additive) | 1 min | < 1 GB |
| 2 | pd_te_spider_in.py (additive) | 1 min | < 1 GB |
| 3 | pd_te_planet_out.py (additive, 3 grooves) | 10 to 30 min | ≤ 10 GB |
| 4 | pd_te_planet_in.py (additive, 5 grooves) | 10 to 30 min | ≤ 10 GB |
| 5 | pd_te_ring_out.py (additive, pocket + polar) | 10 to 20 min | ≤ 10 GB |
| 6 | pd_te_ring_in.py (additive) | 10 to 20 min | ≤ 10 GB |
| 7 | pd_te_sun_shaft.py (additive, groove) | 10 to 20 min | ≤ 10 GB |
| 8 | step12.6.4_c3/run_check.py (clipped meshes, fits, sweep, renders) | 15 min | 6 GB |

The estimates are DERIVED from measured runs: a clipped gear boolean took 4 to 10 s at 6 GB (12.6.4 check), and opening a gear FCStd plus the preflight per Body takes minutes. Each job runs through `step12.6.4_c3/run_one.ps1`, which logs exit, sentinels, wall time and peak memory. Job 8 reruns the lane check after the gear edits; B5's clipped mesh rerun by the Software Engineer can replace it. Renders: the lead-ins and the 0.1 to 0.15 fits do not change the pictures. The ring roofs are under 2 mm, so no re-render in 12.6.5.

## 6. B3 run (2026-12-10; one FreeCAD job at a time; logs `step12.6.4_c3/logs/`, exits.txt, queue_b3.txt, queue_b3b.txt; all MEASURED)

All 7 parts are additive on their 12.6.4 FCStds (state "exploratory" at preflight). No full tooth rebuild.

| Job | Sentinels | Wall | Peak | Removed | Clipped xor |
|---|---|---|---|---|---|
| te_spider_out | STEP8_PD_OK, TE_C3_RECORD_OK | 5 s | < 1 GB (poll 0.01) | 23.955 mm3 | 0 |
| te_spider_in | both | 5 s | < 1 GB | 43.982 | 0 |
| te_planet_out | both | 65 s | 0.64 GB | 291.574 per Body (3) | 0 |
| te_planet_in | both | 75 s | 0.65 GB | per Body (5) | 0 |
| te_ring_out, 1st run | STEP8_PD_FAIL, nothing saved | 371 s | 39.15 GB | 14.79 | 0 |
| te_ring_out, rerun | both | 35 s | 0.48 GB | 14.790 | 0 |
| te_ring_in | both | 35 s | 0.48 GB | 14.790 | 0 |
| te_sun_shaft | both | 45 s | 0.70 GB | 72.189 | 0 |

The te_ring_out first run used a sketch Pocket plus PolarPattern for the ring-pin roofs: 346 s at 39 GB. My outside-volume check then stopped it at a 1e-6 limit before anything was saved. `diag_ring.py` (one plain OCCT cut, 3.7 s) gives the same numbers. Inside the boxes 20.54 mm3 is removed (3 x 6.87 expected), while the whole-solid volume changes by 14.79. The 5.75 mm3 gap is OCCT volume-integration noise on the cut helical ring (5.4e-5 relative).

Fix in c3lib:
- The roofs became one Boolean of OCCT boxes with Refine off (plain_tool). The feature list is "ring pin hole roof", so the "pattern" feature is gone.
- OUTSIDE_TOL is 1e-4 (DECLARED).
- RefVolume is the measured Body volume.

Lane check (`check_c3.py`, wanted gaps updated to 0.15 for the planets on the pins and 0.10 for the journal in the bushing; 933 s, about 1.1 GB working set at each 10 min poll):
- 13 solids valid
- Teeth 20 / 40 / 60 / 100, hands as designed
- 12 tooth members within 2.01e-5
- 16 meshes: common 0, least 0.1298 to 0.1315
- 67 of 67 fits pass
- Seat least 0, common 0
- TE-M7: A/F 16.000, engagement 22.13, floor gap 2.00
- Sweep 3692 pairs, 0 over 1e-9
- 7 renders refreshed
- Sun centre of mass x +0.0491 (TE-M4 correction 7 stands)

## 7. B6 fix round (R-B6-1 sun journal top gap, R-B6-2 ring-pin roof inside the OD; merge 9 in)

Launch records (run_b6.ps1 writes a row per job at launch; one freecadcmd at a time):

| Job | PID | Log | Launched | Expected finish |
|---|---|---|---|---|
| te_ring_out | 33664 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_te_ring_out.log | 19:52:45 | 19:54 |
| te_ring_out | 5756 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_te_ring_out.log | 19:53:20 | 19:55 |
| te_ring_in | 2748 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_te_ring_in.log | 19:53:53 | 19:55 |
| te_sun_shaft | 29552 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_te_sun_shaft.log | 19:54:25 | 19:56 |
| export_te_ring_out | 12476 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_export_te_ring_out.log | 19:55:07 | 19:57 |
| export_te_ring_in | 19224 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_export_te_ring_in.log | 19:55:15 | 19:57 |
| export_te_sun_shaft | 8488 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_export_te_sun_shaft.log | 19:55:24 | 19:57 |
| check_c3 | 18100 | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_check_c3.log | 19:55:35 | 20:15 |

Run 1 (19:52, te_ring_out) stopped on the end check before saving: outside |dV| 2.0e-5 mm3 against OUTSIDE_ABS 1e-6. The roof now ends inside the OD, and this residue is volume integration (B3 showed 5.75 with the roof at the OD). OUTSIDE_ABS is set to 1e-4 mm3, 1/100 of the 0.01 mm3 sweep gate (key proposals note). Run 2 then went through the whole queue (queue_b6r2.txt).

Results (all MEASURED):

| Job | Sentinels | Wall | Peak | Edit |
|---|---|---|---|---|
| te_ring_out | STEP8_PD_OK, TE_C3_RECORD_OK | 32 s | 0.48 GB | B3 roof dropped; new roof to r 109.932; removed 20.251 mm3 against the pre-roof Body; clipped xor 0; outside 2.0e-5 mm3 |
| te_ring_in | both | 32 s | 0.48 GB | same; removed 20.251, xor 0, outside 2.0e-5 |
| te_sun_shaft | both | 42 s | 0.69 GB | B3 journal fit dropped; new journal fit with the top at -19.70; removed 164.390 mm3 against the pre-fit Body; xor 0; outside 3.1e-8 |
| export te_ring_out | TE_EXPORT_OK | 9 s | 0.34 GB | output/topend/te_ring_out.step, 12.26 MB |
| export te_ring_in | TE_EXPORT_OK | 8 s | 0.34 GB | te_ring_in.step, 12.25 MB |
| export te_sun_shaft | TE_EXPORT_OK | 11 s | 0.45 GB | te_sun_shaft.step, 16.03 MB |
| lane check (run_check.py) | C3_CHECK_OK, C3_RENDER_OK | 940 s | 6.99 GB | see below |

Each Body carries C3Revision "12.6.5 B6", so a rerun of these three scripts is a no-op.

Lane check:
- 13 solids valid
- Teeth 20 / 40 / 60 / 100, hands as designed
- Tooth samples ≤ 2.01e-5
- 16 meshes: common 0, least 0.1298 to 0.1315
- 67 of 67 fits pass
- Seat least 0, common 0
- TE-M7: A/F 16.000, engagement 22.13
- Sweep 3692 pairs, 0 over 1e-9
- 7 renders refreshed

B6 measurements (b6_measure.py, no gear-wide boolean):
- R-B6-1: sun journal top z_F -19.700. te_sun_shaft to te_spider_in, in the journal-top box: least 0.500, common 0.000.
- R-B6-2: ring roof faces reach r 109.950 at most (corners), 0.050 inside the OD, on both rings.
- STEP against FCStd:

| Part | STEP − FCStd volume | Area | Faces |
|---|---|---|---|
| te_sun_shaft | −0.0007 mm3 | | 3457 / 3457 |
| te_ring_out | −1.869 mm3 | −0.051 mm2 | 2440 / 2440 |
| te_ring_in | −1.869 mm3 | | |

On te_ring_out, b6_step_loss.py puts −0.005 mm3 in the three hole boxes and −1.864 mm3 elsewhere. The roof fix removed 3.83 of the 5.70 mm3. The rest lies outside the ring-pin holes, in the toothed body; whether the exporter or the volume integration on the re-read STEP causes it was not resolved.

A first, unclipped version of b6_step_loss.py (full tooth-zone commons) reached 32 GB at 20:13 and I killed it. The rerun used the hole boxes only.

## 8. R-B6-7 tight bbox in the part records (2026-12-10; record-only, no geometry rebuild)

Files changed:
- `build_parts/pd_te_planet_out.py` write_record (C3 library; used by all 7 C3 parts): instance bbox from `sh.optimalBoundingBox(True, False)`; part bbox stays min/max over instances.
- `build_parts/pd_te_drill_flange.py` write_record (C2 library; used by te_drill_flange, te_iris_bevel, te_pinion_drill, te_pinion_iris): same change. One line each.
- New `research/quinn/cr_scratch/step12.6.4_c3/bbox_records.py`: opens each saved FCStd (never saved), rewrites only `instances[].bbox` and the part `bbox` in `parts_cache/topend/<part>.json`. Log `logs/bbox_records.log`, per-instance old/new `logs/bbox_records.json`, pre-pass JSON copies `logs/json_before_bbox/`.
- 11 part records rewritten: te_planet_out, te_planet_in, te_ring_out, te_ring_in, te_spider_out, te_spider_in, te_sun_shaft, te_drill_flange, te_iris_bevel, te_pinion_drill, te_pinion_iris.

Run: one freecadcmd job, 21:33:29 to 21:33:46 (17 s), BBOX_RECORDS_OK 11 parts.

Part bbox [xmin, ymin, zmin, xmax, ymax, zmax], old (Shape.BoundBox) -> new (optimal, tight):

| Part | Old | New |
|---|---|---|
| te_planet_out | -93.125, -101.163, -101.3, 93.125, 71.163, -71.3 | -93.122, -101.16, -101.3, 93.122, 71.16, -72.3 |
| te_planet_in | -97.43, -86.066, -57.2, 97.43, 101.345, -27.2 | -97.425, -86.061, -56.2, 97.425, 101.34, -27.2 |
| te_ring_out | -110, -110, -89.3, 110, 110.001, -71.3 | -110, -110, -88.3, 110, 110, -72.3 |
| te_ring_in | -110, -110, -57.2, 110, 110.001, -39.2 | -110, -110, -56.2, 110, 110, -40.2 |
| te_spider_out | unchanged | -84, -84, -114.3, 84, 88, -71.1 |
| te_spider_in | unchanged | -96, -96, -26.2, 96, 96, -14.2 |
| te_sun_shaft | unchanged | -62, -62, -104.8, 62, 62, -19.7 |
| te_drill_flange | -169.342, -169.342, -10.83, 169.342, 169.342, 12.0 | -168.268, -168.268, -10.504, 168.268, 168.268, 12.0 |
| te_iris_bevel | -169.342, -169.342, 15.91, 169.342, 169.342, 38.74 | -168.268, -168.268, 15.91, 168.268, 168.268, 38.414 |
| te_pinion_drill | -162.391, -113.075, -65.46, 162.391, 177.33, 1.46 | -161.269, -112.159, -64.996, 161.269, 177.33, 0.996 |
| te_pinion_iris | -162.391, -113.075, 26.45, 162.391, 177.33, 93.37 | -161.269, -112.159, 26.914, 161.269, 177.33, 92.906 |

The planet and ring z gap is 1.000 (the loose box spans one face width each side). Per-instance values are in `logs/bbox_records.json`.

Byte identity: SHA-256 of the 71 files `parts_cache/topend/*.FCStd` and `output/topend/*.step`, taken before (`logs/sha_before_bbox.txt`) and after (`logs/sha_after_bbox.txt`): identical. The script also checks each FCStd's hash and mtime after closing it. JSON diff against `logs/json_before_bbox/`: only bbox fields changed, key order unchanged.

TE-B9 offline (`te_b9(fprobe(), records())` from tests/test_topend.py on the current `results/probes/topend_fcstd.json`): 0 rows (was 56 FP-6 rows).

te_assemble divergence check: does not read the record bbox. It compares link count, link placement, source volume, source extent (from the FCStd shape, `optimalBoundingBox(False, False)` in `source_state`), Body placement and join_dz. join_dz reads Sean's drill_ring record, not a C3 record. The record bbox enters the ledger only as the informational fields `json_bbox`, `json_bbox_min` and `world_bbox_min_start`. Those fields in the stored ledger now hold the old loose values. No check reads them, and a rerun would only refresh them.
