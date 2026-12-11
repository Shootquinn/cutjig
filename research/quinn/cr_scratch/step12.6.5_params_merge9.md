# Step 12.6.5 params merge 9 (params Engineer, 2026-12-10)

Source: step12.6.5_key_proposals_c3.md, section "Merge 9 proposal" (lane C3). Rulings R-B6-1 and R-B6-2 in the gameplan 12.6.5 entry govern. All changes are inside the te_ block; no non-te_ key changed.

## Keys added (2)

| Key | Value | Unit | Status | Ruling |
|---|---|---|---|---|
| te_sun.journal_top_gap | 0.5 | mm | DECLARED | R-B6-1. The sun journal top moves to z_F -19.70, 0.5 below the te_spider_in counterbore roof at -19.20. The axial stop stays on the upper PTFE washer at -27.20. |
| te_psru.ring_roof_od_margin | 0.05 | mm | DECLARED | R-B6-2. The ring-pin roof box corners sit at the ring OD (te_geo_psru blank disc_r 110, not a params key) - margin = 109.95, so r_end = 109.932 (DERIVED in the script). |

## Keys changed

None. te_sun.clear_z_top stays -19.20 because it is the bushing top and spider roof, and pd_te_sun_bushing_upper and te_geo_psru read it.

## Conflicts

None. No other lane proposed these keys.

## Readers

| Key | Read by |
|---|---|
| te_sun.journal_top_gap | build_parts/pd_te_sun_shaft.py |
| te_psru.ring_roof_od_margin | build_parts/pd_te_planet_out.py (c3lib), for te_ring_in and te_ring_out |

Both keys resolve through common.get.

## Fit list

The fit-list change goes to the Software Engineer and is not edited here. te_spider_in / te_sun_shaft becomes a face fit with its gap read from te_sun.journal_top_gap.

## Checks (no FreeCAD)

`pytest tests/test_topend.py -m s2`: 16 passed.
