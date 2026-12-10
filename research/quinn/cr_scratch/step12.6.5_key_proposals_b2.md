# Step 12.6.5 key proposals, lane B2 (Engineer)

For params merge 8. Read by build_parts/pd_te_iris_flange.py; the script stops on a missing key until the merge lands.

| key | value | unit | source | status |
|---|---|---|---|---|
| te_bevel.iris_flange_hex_lead_in | 0.5 | mm | radial reach of the 45 deg lead-in cone past the hex corner radius 9.2376 (16 / sqrt 3, DERIVED); cone radius 9.7376 at both pocket ends, depth 2.7376 to the bore | ASSUMED |
| te_bevel.iris_flange_bore_r | 7.0 | mm | revolve bore under the hex, inside the 8.0 flat radius; the hex pocket removes it; sets the cone depth | DECLARED (construction) |
| te_bevel.iris_flange_edge_chamfer | 0.5 | mm | 45 deg chamfer, bed-face (z_F 31.91) outer edge r 126, elephant-foot relief | ASSUMED |

Unchanged and stated for the merge (no new value): hex pocket fit line-to-line on te_rod 16 A/F (te_bevel.iris_flange_hex_af 16, project practice, same as the human's zero-clearance pinion ruling 2026-12-10); Ø4 dowel holes and Ø3 cross-pin hole line-to-line; te_carrier_out_top countersinks hold (te_psru.carrier_screw_hole_d 5.5, carrier_csk [10.4, 90] from the 12.6.4 b2 proposals).

## Fit list (tests/probes/topend_fits.json)

No declared gap moves. topend_fits.json has no te_iris_flange pair; te_rod / te_iris_flange stays line-to-line (contact 0 in the internal sweep, cones add clearance at the hex corners only over 2.74 mm at each pocket end).

## Gear FCStd changes

None. Lane B2 owns no gear.
