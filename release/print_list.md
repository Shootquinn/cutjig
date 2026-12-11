# Print list (Step 8.7.2)

Source: results/step8_print_time.json (plan 297.0 h, MEASURED model volume at the ASSUMED 20 cm3/h rate, cap 300 h), results/probes/step8_parts.json (mass, print bbox, MEASURED).
Mass is the solid CF-PC mass at printed.density 1250 kg/m3 (ASSUMED); filament use is lower. Hours are the planned machine hours per group divided by the count (DERIVED); the last column is for the real hours.

## Printed parts

| Part | Qty | Orientation | Bbox x | Bbox y | Bbox z | Mass kg each | Hours each | Hours total | Real hours (record) |
|---|---|---|---|---|---|---|---|---|---|
| bottom_bracket | 3 | flange face on the bed, column radial s along printer Z (Rz -theta, Ry +90); arm and web in the layer plane | 230.7 | 97.2 | 135.0 | 0.159 | 3.70 | 11.1 |  |
| collet | 7 | large end on the bed, axis along printer Z | 157.2 | 157.2 | 112.0 | 0.937 | 9.16 | 64.1 |  |
| foot_saddle | 3 | lying on the across-bar side (a, b: Rx +90; c: Ry +90), supports under the socket; socket walls bend in the layer plane | 290.0 | 290.0 | 130.0 | 0.961 | 22.10 | 66.3 |  |
| holder | 1 | flange face on the bed (turned over, Rx 180) | 181.3 | 181.3 | 190.8 | 2.080 | 17.40 | 17.4 |  |
| link_socket | 6 | rotated back by the position azimuth (footprint square to the bed), pipe bores along printer Z | 50.0 | 110.0 | 45.0 | 0.258 | 3.12 | 18.7 |  |
| stand_receiver | 1 | flange face on the bed, axis along printer Z | 196.0 | 196.0 | 200.1 | 1.506 | 25.50 | 25.5 |  |
| tie_segment | 9 | flat on the bed, 12 thick along Z | 211.0 | 233.9 | 12.0 | 0.152 | 3.14 | 28.3 |  |
| top_bracket | 3 | flange face on the bed, column radial s along printer Z (Rz -theta, Ry +90) | 75.7 | 119.4 | 63.0 | 0.149 | 3.63 | 10.9 |  |
| tower | 3 | upright on its base flange, axis along printer Z; guide cap flat | 160.0 | 168.6 | 299.0 | 1.451 | 13.90 | 41.7 |  |
| wingnut | 1 | skirt bottom on the bed | 225.5 | 225.5 | 60.2 | 0.482 | 13.00 | 13.0 |  |

Plan total 297.0 h of the 300 h cap (MEASURED model, ASSUMED rate); margin 3.0 h. One collet size only: 242.1 h. Filament about 7.4 kg (DERIVED: extruded + support + brim volume x 1.25 g/cm3).

## Print order

FIX 6 (Designer 8.6.5): before the first print run a slicer pass on foot_saddle, tower and collet (real supports, real hours); record the real hours in the right column and compare the running total with 297.0. Print one collet size first, the other six on demand.

| Order | Job | Planned h | Cumulative h | Real h (record) | Note |
|---|---|---|---|---|---|
| 0 | Slicer pass: foot_saddle, tower, collet (no print) | 0 | 0 |  | set the real hours per part here |
| 1 | foot_saddle x3 | 66.3 | 66.3 |  | needed first: base and columns stand in them |
| 2 | tower x3 | 41.7 | 108.0 |  | carry rail tops, tie arcs and top guides |
| 3 | tie_segment x9 | 28.3 | 136.3 |  | 9 arcs, 2 or 3 per plate |
| 4 | top_bracket x3, bottom_bracket x3 | 22.0 | 158.3 |  | ring group |
| 5 | link_socket x6 | 18.7 | 177.0 |  | ring links |
| 6 | stand_receiver x1 | 25.5 | 202.5 |  | core stand |
| 7 | holder x1 | 17.4 | 219.9 |  | core stand |
| 8 | wingnut x1 | 13.0 | 232.9 |  | core stand |
| 9 | collet x1 (first size, d 100) | 9.2 | 242.1 |  | one size first; fit-check the stand with it |
| 10 | collet x6 (d 90, 92.5, 95, 97.5, 102.5, 105) on demand | 54.9 | 297.0 |  | printed only when a core of that size is on the bench |

Cumulative with all seven collets 297.0 h; with one collet size 242.1 h.

## Printed share

Printed share by part count: 37 of 73 shop-made pieces = 50.7 % printed; 37 of 96 all pieces = 38.5 % (the whole 30-6060 pieces and bought parts count in the second figure only). Same sentence as bom.md.
