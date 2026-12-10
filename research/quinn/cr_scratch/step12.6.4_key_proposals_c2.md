# Step 12.6.4 lane C2 key proposals (bevels and pinions)

For the params merger. The C2 scripts hold these as constants or derive them; none is in params.yaml.

| Key | Value | Unit | Status | Source | Read by |
|---|---|---|---|---|---|
| te_mass.cf_pc | 1.20 | g/cm3 | ASSUMED | catalogue CF-PC filament density; mass_kg of te_drill_flange, te_iris_bevel, te_pinion_* | `pd_te_drill_flange.py` DENSITY_CFPC |
| te_pinion.d_bore_band | [141.253, 168.83] (a; front cone at the bore to shaft_flat_r[1]) | mm | DERIVED | pinion D bore pad band; the bore starts at the front cone, 3.53 above shaft_flat_r[0] | `flat_dims()` |
| te_pinion.hub_z | [168.83, 177.33] | mm (a along the pinion axis from the pitch apex) | DERIVED | toe tip a 137.722 + te_pinion.section[0] 39.61 = hub face 177.33; hub start 2 x te_pinion.cross_pin_r - 177.33 = 168.83 (hub centred on the cross pin; te_pinion.hub_d source "r 168.83 to 177.33") | `pinion_profile()` |
| te_pinion.cross_pin_dir | w2 (psi 90), tangential at the lobe azimuth | | DECLARED | Topologist bevel FIX 4 (te_pinion.cross_pin_psi 90); equals lane B1 te_pinion.cross_pin_dir = t: w2 = (sin θ, -cos θ, 0) drill, (-sin θ, cos θ, 0) iris, both along ±t | both lanes |
| te_bevel.tooth_count_shell | gear: r 165.0, band z_F [-7.5, 0.5] drill, [27.41, 35.41] iris; pinion: r 26.0 about the pinion axis, band a [145, 165] | mm | DECLARED | TE-B7 shell for probe_topend.count_teeth: between root and face cones, below the root cone | records `teeth` |
