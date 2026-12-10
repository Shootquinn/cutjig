# Step 12.6.5 key proposals, lane C2 (bevels and pinions)

For params merge 8. After the merge, `build_parts/pd_te_drill_flange.py` (the C2 library) reads all three keys and stops with a KeyError if one is absent.

| key | value | unit | status | source |
|---|---|---|---|---|
| te_bevel.bed_chamfer | 0.5 | mm | ASSUMED | 45 deg chamfer on the rod bore edge (r 10.25) of the te_drill_flange race face z_F 12 (the bed face): elephant-foot relief that keeps the Ø20.5 rod clearance bore open at the first layers (G1, orchestrator approved). Rim chamfer (G2) and te_iris_bevel (G3) rejected: te_drill_flange is the only reader (step12.6.5_engineer_lane_c2.md) |
| te_pinion.bore_lead_in | 0.5 | mm | ASSUMED | 45 deg chamfer on the round Ø12 bore at the hub face a 177.33 (the bed face; the stub enters the pinion here). The line-to-line D-bore fit is unchanged: bore_d 12.0, bore_across_flat 11.0 (step12.6.5_engineer_lane_c2.md) |
| te_pinion.cross_pin_route | bench, through hub and stub | — | DECLARED | the same row as step12.6.5_key_proposals_b1.md (agreed with lane B1): Ø3 hole drilled through the pinion hub and the stub together at subassembly, before the stub goes into the box. Drill press, D flat down on parallels, toes flush, printed Ø3 hub hole as the guide. Written into the pinion records (record.cross_pin.route) |

The D-flat lead-in depth needs no new key: it is te_pinion.shaft_flat_depth (1.0, DERIVED), a 45 deg cone from the flat (q 5.0) to the bore wall (q 6.0) at the flat entry a 168.83.

## Fit list (`tests/probes/topend_fits.json`), for the Software Engineer

No declared gap moves. The chamfers and lead-ins remove edge material only; every fitted diameter and the across-flat stay as declared.

- Notes on the 6 `cyl` fits te_stub_shaft_{drill,iris}_{90,210,330} in te_pinion_{drill,iris}_{090,210,330}: "round bore" is stale. The bore is a D bore (Ø12 round plus the flat at 5.0 from the axis over a 141.253 to 168.83). Proposed note: "steel D12 stub in the printed CF-PC pinion D bore, line-to-line on Ø12 and on the 11.0 across-flat, pinned D3 (ruling 2026-12-10)".
- Proposed new fits, 6 rows, kind `flat` (or whichever seat-face kind the fit checker uses for planar fits). The stub flat plane mates the pinion flat plane at 5.000 from the axis, want 0.0. Keys: te_pinion.bore_across_flat - te_pinion.bore_d / 2 on the pinion; te_pinion.shaft_d / 2 - te_pinion.shaft_flat_depth on the stub. Measured in 12.6.4: common 0, least distance ≤ 4.2e-14 on all six (results/topend/c2_tooth_check.json).
