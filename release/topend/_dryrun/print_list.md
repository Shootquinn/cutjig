# Print list, top end (Step 12.6.7)

Source: parts_cache/topend records (volume, bbox, mass, MEASURED). Hours each = (V x f + brim 2 cm3) / 20 cm3/h per instance, Sean's print_plan rule and rate (ASSUMED): f from the shell (walls x 0.45 mm over the area; PETG 3 walls 15 % infill, CF-PC 4 walls 25 %, ASSUMED) when the area is recorded, else Sean's plan ratio 0.313 (results/step8_print_time.json extruded / solid, DERIVED). The slicer sets the real hours; the Real hours column is for them. Bevels and pinions CF-PC (DN 32 (b)); every other print PETG. Fit: round parts to 360, others to 300 (DN 32).

## Printed parts

| Id | Cache part | Qty | Hours | Hours total | Material | Reason | Orientation | Round | Envelope | Fits | Mass kg each | Hours basis | Real hours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP-01 | te_drill_flange | 1 | 0.00 | 0.00 | CF-PC | bevel gear, CF-PC (DN 32 (b)) | race face on the bed (HR, LR2 1), round, whole |  |  |  |  | no record |  |
| TP-02 | te_iris_bevel | 1 | 0.00 | 0.00 | CF-PC | bevel gear, CF-PC (DN 32 (b)) | race face on the bed (HR, LR2 1), round, whole |  |  |  |  | no record |  |
| TP-03 | te_iris_flange | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-04 | te_pinion_drill | 3 | 0.00 | 0.00 | CF-PC | bevel gear, CF-PC (DN 32 (b)) | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-05 | te_pinion_iris | 3 | 0.00 | 0.00 | CF-PC | bevel gear, CF-PC (DN 32 (b)) | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-06 | te_support_box | 3 | 0.00 | 0.00 | PETG |  | on a side wall: build Z tangential, mesh and thrust loads in the layer plane (te_box.print_orientation) |  |  |  |  | no record |  |
| TP-07 | te_backcap_cup | 1 | 0.00 | 0.00 | PETG |  | aft face on the bed, build Z = -z_F (12.6.3 back-cap note) |  |  |  |  | no record |  |
| TP-08 | te_backcap_plate | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-09 | te_ring_spacer_lower | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-10 | te_ring_spacer_mid | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-11 | te_planet_in | 5 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-12 | te_planet_out | 3 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-13 | te_ring_in | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-14 | te_ring_out | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-15 | te_spider_in | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-16 | te_spider_out | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-17 | te_carrier_out_top | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TP-18 | te_sun_shaft | 1 | 0.00 | 0.00 | PETG |  | largest flat face on the bed, axis along printer Z |  |  |  |  | no record |  |
| TOTAL |  |  | 0.00 | 0.00 |  |  |  |  |  |  |  |  |  |

Sean's jig 297.0 h (results/step8_print_time.json) plus the top end 0.0 h: 297.0 h on the one printer.
