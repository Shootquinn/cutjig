# Print list, top end (Step 12.6.7)

Source: parts_cache/topend records (volume, bbox, mass, MEASURED). Hours each = (V x f + brim 2 cm3) / 20 cm3/h per instance, Sean's print_plan rule and rate (ASSUMED): f from the shell (walls x 0.45 mm over the area; PLA 3 walls 15 % infill, CF-PC 4 walls 25 %, ASSUMED) when the area is recorded, else Sean's plan ratio 0.311 (results/step8_print_time.json extruded / solid, DERIVED). The slicer sets the real hours; the Real hours column is for them. Material per the 12.6.6a ruling A (te_mass.print_material): CF-PC on every gear, the 3 support boxes and te_psru_housing; every other print PLA. Fit: round parts to 360, others to 300 (DN 32).

## Printed parts

| Id | Cache part | Qty | Hours | Hours total | Material | Reason | Orientation | Round | Envelope | Fits | Mass kg each | Hours basis | Real hours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP-01 | te_drill_flange | 1 | 26.87 | 26.87 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | race face on the bed (HR, LR2 1), round, whole | round | 338.7 x 338.7 x 36.0 | yes | 2.068 | ratio |  |
| TP-02 | te_iris_bevel | 1 | 9.62 | 9.62 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | race face on the bed (HR, LR2 1), round, whole | round | 336.5 x 336.5 x 22.5 | yes | 0.736 | ratio |  |
| TP-03 | te_iris_flange | 1 | 6.32 | 6.32 | PLA |  | largest flat face on the bed, axis along printer Z | round | 252.0 x 252.0 x 16.0 | yes | 0.496 | ratio |  |
| TP-04 | te_pinion_drill | 3 | 1.14 | 3.42 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | largest flat face on the bed, axis along printer Z | no | 66.8 x 66.0 x 66.0 | yes | 0.242 | ratio |  |
| TP-05 | te_pinion_iris | 3 | 1.14 | 3.42 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | largest flat face on the bed, axis along printer Z | no | 66.8 x 66.0 x 66.0 | yes | 0.242 | ratio |  |
| TP-06 | te_support_box | 3 | 5.84 | 17.52 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | on the t = -36 side wall (te_box.print_orientation, te_box.print_bed_face): build Z = +t; layers are r-z planes; bore and pilot roofs toward +t | no | 160.1 x 108.0 x 103.9 | yes | 1.331 | ratio |  |
| TP-07 | te_backcap | 1 | 23.71 | 23.71 | PLA |  | aft face (z_F 0) on the bed, build Z = -z_F (te_backcap record.print_orientation) | round | 253.3 x 253.3 x 217.0 | yes | 1.885 | ratio |  |
| TP-08 | te_psru_housing | 1 | 7.33 | 7.33 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | bottom face (z_F -116.5) on the bed (build_parts/pd_te_psru_housing.py) | round | 222.1 x 220.0 x 77.3 | yes | 0.559 | ratio |  |
| TP-09 | te_planet_in | 5 | 0.45 | 2.25 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | largest flat face on the bed, axis along printer Z | round | 42.7 x 42.7 x 29.0 | yes | 0.134 | ratio |  |
| TP-10 | te_planet_out | 3 | 1.71 | 5.13 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | largest flat face on the bed, axis along printer Z | round | 82.3 x 82.3 x 29.0 | yes | 0.372 | ratio |  |
| TP-11 | te_spider_in | 1 | 5.26 | 5.26 | PLA |  | largest flat face on the bed, axis along printer Z | round | 192.0 x 192.0 x 12.0 | yes | 0.412 | ratio |  |
| TP-12 | te_spider_out | 1 | 6.33 | 6.33 | PLA |  | largest flat face on the bed, axis along printer Z | no | 199.2 x 199.2 x 61.9 | yes | 0.498 | ratio |  |
| TP-13 | te_carrier_out_top | 1 | 1.86 | 1.86 | PLA |  | largest flat face on the bed, axis along printer Z | round | 184.0 x 184.0 x 5.0 | yes | 0.141 | ratio |  |
| TP-14 | te_sun_shaft | 1 | 4.47 | 4.47 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | largest flat face on the bed, axis along printer Z | round | 124.0 x 124.0 x 85.1 | yes | 0.338 | ratio |  |
| TOTAL |  |  | 123.51 | 123.51 |  |  |  |  |  |  |  |  |  |

Sean's jig 298.3 h (results/step8_print_time.json) plus the top end 123.5 h: 421.8 h on the one printer.
