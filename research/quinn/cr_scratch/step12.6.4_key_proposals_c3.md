# Step 12.6.4 lane C3: key proposals (The Engineer, 2026-12-10)

Parts: te_planet_out, te_planet_in, te_ring_out, te_ring_in, te_spider_out, te_spider_in, te_sun_shaft. Scripts read these values as stated; params.yaml is not edited by the lane.

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_psru.post_z | [-114.30, -71.10] (was [-102.30, -71.10]) | mm | Posts D16 at r 80 reach r 88; the te_spider_out disc ends at r 84 (D168). A post started on the disc top prints its outer 4 mm in air at the first post layer. Each post runs from the spider underside (bed) to the carrier ring underside; the nut pocket opens at the post OD. Lane C3 fix C3-1. Built that way now (pd_te_spider_out.py reads post_z[1] and starts the pad at spider_out_z[0]) | DECLARED |
| te_psru.carrier_nut_pocket_r | [75.381, 89.0] | mm | Pocket inner end at the ISO 4032 M5 corner, post_r - s / sqrt 3 = 80 - 4.619 (DERIVED; corners radial, te_fastener_heads clocking); the 12.6.3 text "from r 75.4" leaves 0.019 radial interference with the nut corner. Outer end 89.0 = 1.0 past the post OD r 88 (tool overrun, DECLARED) | DERIVED / DECLARED |
| te_psru.ring_pin_floor | "flat" | | Ring-pin holes D4 from r 110 to a flat floor at r 106: web 4.0 to the root r 102; te_dowel_ring_pin (r 106 to 118) bears line-to-line on the floor (Topologist r2 NOTE 4: 12.6.4 states which) | DECLARED |
| te_psru.planet_hub_out | [29.40, -101.30, -88.30] | mm | Output planet hub radius and z_F band below the teeth: PG coax_cyl_r[1] 29.4, body z[0] + step_to_zF | MEASURED |
| te_psru.planet_hub_in | [15.52, -40.20, -27.20] | mm | Input planet hub radius and z_F band above the teeth: PG coax_cyl_r[1] 15.52, body z[1] + step_to_zF | MEASURED |
| te_sun.tie_nut_pocket | [8.2, 5.2, 4.7] | mm | Waist pocket width (DIN 985 s 8 + 0.2), height (h 5.0 + 0.2), closed end past the axis (x +4.7; corner r 4.619). Floor = tie_nut_z - h / 2 = -66.45, roof -61.25. te_geo_psru.tie() still draws 4.9 tall (ISO 4032 m 4.7): stale against the merged tie_nut / tie_nut_z keys; the build reads the keys | DECLARED |
| te_psru.tool_overrun | 1.0 | mm | Cut tools (bores, pockets, ring-pin holes) run 1.0 past the face they open through; no tangent or coincident exit face | DECLARED |
