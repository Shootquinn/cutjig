# Step 12.6.5 Phase B, lane B2 (Engineer)

## Corrections to the brief
None. Governing source: research/quinn/gameplan.md, 12.6.5 "Phase B stages" (matches the withdrawn brief).

## Features per part
| part | 12.6.5 production features | change |
|---|---|---|
| te_iris_flange | hex pocket line-to-line on 16 A/F (DECLARED); 45 deg lead-in cone at both pocket ends, r 9.7376 at the face to bore r 7.0, depth 2.7376 (DERIVED from lead_in 0.5 ASSUMED); 0.5 x 45 deg chamfer on the bed-face outer edge r 126, z_F 31.91 (ASSUMED); Ø4 x 8 dowel holes (6) and Ø3 cross-pin hole line-to-line | script edit |
| te_carrier_out_top | 3 x Ø20 pin holes, 3 x Ø5.5 with Ø10.4 x 90 deg countersink (hold) | none |
| te_rod, te_planet_pin_in/out, te_dowel_barrel/_ring_pin/_iris_flange, te_cross_pin, te_race_ball, te_thrust_washer, te_ptfe_washer, te_sun_bushing_upper, te_retainer_in, te_fastener_heads | bought, cut or proxy; line-to-line press fits | none |

Ø3 cross-pin hole is horizontal in print (disc on the bed, hub up): its 3 mm top span bridges; no roof feature. The cross-pin hole (z_F 18.41 to 21.41, along x on a flat) misses the lower lead-in cone, which reaches z_F 18.65 only at the hex corners (30, 90, 150 ... deg).

## Script diff summary
- build_parts/pd_te_iris_flange.py: "disc and hub" revolve profile now 9 points (bore r 7.0, two lead-in cones, bed-face edge chamfer); reference solid built from the same profile (Part.Face revolve); 3 new keys read; record gains hex_fit, hex_lead_in_45deg [0.5, 9.7376, 7.0], edge_chamfer_45deg 0.5. Feature labels unchanged (4). The existing FCStd diverges at preflight: the queue run needs STEP8_PD_REBUILD=1.
- build_parts/te_export_step.py (new): TE_EXPORT_PART=<one part> freecadcmd build_parts/te_export_step.py. Reads parts_cache/topend/<part>.json and .FCStd (read only), takes each instance's Body or proxy Part::Feature by label, folds placement into the geometry, writes output/topend/<part>.step with one Part::Feature per instance labelled with its id (step8lib.export_part pattern). Checks before write: record step field, unique ids, FCStd volume against record within 1e-3 mm3. Reload check: every id once by label, solid count and volume within 1e-4 relative. Sentinels TE_EXPORT_OK / TE_EXPORT_FAIL. All 35 records carry step "output/topend/<part>.step" and instances (read 2026-12-10).

## Free-body rows
None new. The lead-in cones and edge chamfer remove material at the pocket ends and disc rim; no print-added moment arm.

## FreeCAD queue requests
| job | env | expected minutes | expected GB |
|---|---|---|---|
| pd_te_iris_flange.py rebuild (after merge 8) | STEP8_PD_REBUILD=1 | 1 | < 1 |
| check_b2.py internal sweep + render b2_te_iris_flange | B2_PARTS=te_iris_flange | 2 | < 2 |
| te_export_step.py, 26 non-gear parts, one call each | TE_EXPORT_PART=<part> | 1 each, ~26 total | < 2 |
| te_export_step.py, 9 gear parts (records with teeth) one at a time, te_sun_shaft last | TE_EXPORT_PART=<gear> | ASSUMED 2 to 5 each: read and STEP write, no booleans | ASSUMED < 5 |

## Stage B3 queue run (slot 1, params bdb509e)
| job | sentinel | wall | peak |
|---|---|---|---|
| pd_te_iris_flange.py, STEP8_PD_REBUILD=1 | STEP8_PD_OK, TE_B2_RECORD_OK; 400207.725 mm3 (was 400412.98, -205.3), 0.5083 kg, 14 params keys | 2 s | 0.03 GB (sampled 2 s) |
| check_heads_cache.py, te_iris_flange vs 291 cache instances | B2_HEADS_CHECK: 39 bbox-near pairs, 0 over 0.01 mm3 | 20 s | 0.63 GB |
| check_b2.py render b2_te_iris_flange.png | B2_RENDER_OK | 2 s | 0.02 GB |
Logs: research/quinn/cr_scratch/step12.6.4_b2/logs/*_1265.log, exits.txt. te_export_step.py not run (stage B4).

## Stage B4 STEP export
te_export_step.py, one part per call, serial: 26 non-gear parts, then 9 gear parts with te_sun_shaft last. 35 of 35 TE_EXPORT_OK (labels, solid count, volume read back), 0 fail, 0 kills. Total 153 s; worst te_planet_in 23 s, 0.47 GB peak (31.97 MB STEP). output/topend/*.step: 35. Per-part lines: research/quinn/cr_scratch/step12.6.4_b2/logs/export/summary.txt.
