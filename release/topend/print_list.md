# Print list, top end (Step 12.6.7)

Source: parts_cache/topend records (volume and bbox MEASURED; mass = solid-model volume x density, DERIVED: a print at 15 or 25 % infill weighs less, so weigh against the slicer's estimate). Hours each = (V x f + brim 2 cm3) / 20 cm3/h per instance, Sean's print_plan rule and rate (ASSUMED): f from the shell (walls x 0.45 mm over the area; PLA 3 walls 15 % infill, CF-PC 4 walls 25 %, ASSUMED) when the area is recorded, else Sean's plan ratio 0.311 (results/step8_print_time.json extruded / solid, DERIVED). The slicer sets the real hours; the Real hours column is for them. Material per the 12.6.6a ruling A (te_mass.print_material): CF-PC on every gear, the 3 support boxes and te_psru_housing; every other print PLA. Fit: round parts to 360, others to 300 (DN 32).

## Printed parts

| Id | Cache part | Qty | Hours | Hours total | Material | Reason | Orientation | Support | Round | Envelope | Fits | Solid-model mass kg each (DERIVED; printed mass follows slicer infill) | Hours basis | Real hours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP-01 | te_drill_flange | 1 | 17.46 | 17.46 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | race face on the bed, round part, full bed (HR) | none: pocket cells open upward, race face on the bed | round | 336.5 x 336.5 x 36.0 | yes | 1.341 | ratio |  |
| TP-02 | te_iris_bevel | 1 | 9.62 | 9.62 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | race face on the bed, round part, full bed (HR) | none: race face on the bed | round | 336.5 x 336.5 x 22.5 | yes | 0.736 | ratio |  |
| TP-03 | te_iris_flange | 1 | 6.32 | 6.32 | PLA |  | disc on the bed, hub up | none | round | 252.0 x 252.0 x 16.0 | yes | 0.496 | ratio |  |
| TP-04 | te_pinion_drill | 3 | 1.14 | 3.42 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | axis vertical, hub face on the bed (LR2 F11) | none | no | 66.8 x 66.0 x 66.0 | yes | 0.242 | ratio |  |
| TP-05 | te_pinion_iris | 3 | 1.14 | 3.42 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | axis vertical, hub face on the bed (LR2 F11) | none | no | 66.8 x 66.0 x 66.0 | yes | 0.242 | ratio |  |
| TP-06 | te_support_box | 3 | 5.84 | 17.52 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | on the t = -36 side wall (te_box.print_orientation, te_box.print_bed_face): build Z = +t; layers are r-z planes; bore and pilot roofs toward +t | none: horizontal bores D16 and pilots D38.1 / D22 carry 45 deg print roofs with a flat bridge at the bore top, roofs toward +t (te_box.roof_form, te_box.print_bed_face) | no | 160.1 x 108.0 x 103.9 | yes | 1.331 | ratio |  |
| TP-07 | te_backcap | 1 | 27.71 | 27.71 | PLA |  | skirt foot (z_F -217) on the bed, build Z = z_F + 217 | none: 45 deg web under the floor; the 3.1 lip ledge prints without support | round | 236.0 x 236.0 x 217.0 | yes | 2.204 | ratio |  |
| TP-08 | te_psru_housing | 1 | 7.32 | 7.32 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | bottom face (z_F -116.5) on the bed | none; 100 % part fan on the ledge layers: mid-band underside z_F -71.0 (r 97 to 103) and the tooth-band starts z_F -88.3 and -56.2 (12.6.6a HS-2) | round | 220.0 x 220.0 x 76.3 | yes | 0.558 | ratio |  |
| TP-09 | te_planet_in | 5 | 0.45 | 2.25 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | axis vertical, tooth face (z_F -56.20) on the bed | none | round | 42.7 x 42.7 x 29.0 | yes | 0.134 | ratio |  |
| TP-10 | te_planet_out | 3 | 1.71 | 5.13 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | axis vertical, hub face on the bed | none | round | 82.3 x 82.3 x 29.0 | yes | 0.372 | ratio |  |
| TP-11 | te_spider_in | 1 | 5.26 | 5.26 | PLA |  | flat, top face z_F -14.20 on the bed (pin holes and counterbore open upward) | none | round | 192.0 x 192.0 x 12.0 | yes | 0.412 | ratio |  |
| TP-12 | te_spider_out | 1 | 6.34 | 6.34 | PLA |  | spigot foot (z_F -133) on the bed, posts up; support under the full disc underside, r 6.5 to 56 and r 66.6 to 92, with support interface layers on the PTFE washer seat (rim underside r 83.5 to 92) and the barrel-top seat (r 66.675 to 69.85) | support under the full disc underside, r 6.5 to 56 and r 66.6 to 92, with support interface layers on the PTFE washer seat (rim underside r 83.5 to 92) and the barrel-top seat (r 66.675 to 69.85) | no | 184.0 x 184.0 x 61.9 | yes | 0.498 | ratio |  |
| TP-13 | te_carrier_out_top | 1 | 1.86 | 1.86 | PLA |  | flat | none | round | 184.0 x 184.0 x 5.0 | yes | 0.141 | ratio |  |
| TP-14 | te_sun_shaft | 1 | 4.47 | 4.47 | CF-PC | gear or support box, CF-PC (12.6.6a A; te_mass.print_material) | axis vertical, nose (z_F -104.80) on the bed; the male cone widens upward at 45 deg | none | round | 124.0 x 124.0 x 85.1 | yes | 0.338 | ratio |  |

Top end subtotal 118.10 h.

## Top tie ring

Quinn's top tie ring (ruling 22; build_parts/pd_top_ring.py), records in parts_cache/step8 read as they stand at generation: 3 tower pieces and 3 bridge pieces, printed on Quinn's side, integrated into Sean's jig assembly by Sean. Same hours rule; envelope and bed face from the record print_placement (plate top on the bed, part flipped); mass = volume x te_mass.density (DERIVED). Counted in TOTAL (12.6.7 ruling D1).

| Id | Cache part | Qty | Hours | Hours total | Material | Reason | Orientation | Support | Round | Envelope | Fits | Solid-model mass kg each (DERIVED; printed mass follows slicer infill) | Hours basis | Real hours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP-15 | top_ring_bridge | 3 | 6.19 | 18.57 | PLA |  | bed face: plate top (part flipped); spin on the bed deg: top_ring_bridge_90 135, top_ring_bridge_210 15, top_ring_bridge_330 75 (record print_placement) | none (12.6.6a TR-3) | no | 283.5 x 283.5 x 42.0 | yes | 0.486 | ratio |  |
| TP-16 | top_ring_tower | 3 | 7.05 | 21.15 | PLA |  | bed face: plate top (part flipped); spin on the bed deg: top_ring_tower_a 165, top_ring_tower_b 15, top_ring_tower_c 45 (record print_placement) | none (12.6.6a TR-3) | no | 282.8 x 282.8 x 52.0 | yes | 0.555 | ratio |  |

Top tie ring subtotal 39.72 h.

## Total

| Id | Cache part | Qty | Hours | Hours total | Note |
|---|---|---|---|---|---|
| TOTAL |  |  | 157.82 | 157.82 | top end 118.10 h + top tie ring 39.72 h |

Sean's jig 298.3 h (results/step8_print_time.json) plus the top end and top tie ring 157.8 h: 456.1 h on the one printer. Sean's release cap is 300 h for his jig alone (release/release_check.py HOURS_CAP); his 298.3 h is under it; the top-end and top tie ring hours are outside its scope.
