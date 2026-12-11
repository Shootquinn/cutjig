# Print list

This file lists the 37 printed parts with print orientation, mass, hours and print order. Load the printer queue from the Print order table, and write the real hours beside the plan as each job finishes.

The plan is 297.0 h against the 300 h cap. It comes from the model volume at a working print rate of 20 cm3/h, and the slicer pass replaces it with real hours. Mass is the solid CF-PC mass at 1250 kg/m3, so filament use is lower. Hours each are the planned machine hours of the part group divided by its count. The Part column holds the file name of the part's model, and the last column gives its plain name.

## Printed parts

| Part | Qty | Orientation | Bbox x | Bbox y | Bbox z | Mass kg each | Hours each | Hours total | Real hours (record) | Plain name |
|---|---|---|---|---|---|---|---|---|---|---|
| bottom_bracket | 3 | flange face on the bed, the column radial direction along printer Z (turned about Z by minus the column azimuth, then +90 deg about Y); arm and web in the layer plane | 230.7 | 97.2 | 135.0 | 0.159 | 3.70 | 11.1 |  | bottom bracket |
| collet | 7 | large end on the bed, axis along printer Z | 157.2 | 157.2 | 112.0 | 0.937 | 9.16 | 64.1 |  | collet |
| foot_saddle | 3 | lying on the across-bar side (a, b: turned +90 deg about X; c: turned +90 deg about Y), supports under the socket; the socket walls bend in the layer plane | 290.0 | 290.0 | 130.0 | 0.961 | 22.10 | 66.3 |  | foot saddle |
| holder | 1 | flange face on the bed (turned over, Rx 180) | 181.3 | 181.3 | 190.8 | 2.080 | 17.40 | 17.4 |  | holder |
| link_socket | 6 | rotated back by the position azimuth (footprint square to the bed), pipe bores along printer Z | 50.0 | 110.0 | 45.0 | 0.258 | 3.12 | 18.7 |  | link socket |
| stand_receiver | 1 | flange face on the bed, axis along printer Z | 196.0 | 196.0 | 200.1 | 1.506 | 25.50 | 25.5 |  | stand receiver |
| tie_segment | 9 | flat on the bed, 12 thick along Z | 211.0 | 233.9 | 12.0 | 0.152 | 3.14 | 28.3 |  | tie arc |
| top_bracket | 3 | flange face on the bed, the column radial direction along printer Z (turned about Z by minus the column azimuth, then +90 deg about Y) | 75.7 | 119.4 | 63.0 | 0.149 | 3.63 | 10.9 |  | top bracket |
| tower | 3 | upright on its base flange, axis along printer Z; guide cap flat | 160.0 | 168.6 | 299.0 | 1.451 | 13.90 | 41.7 |  | tower |
| wingnut | 1 | skirt bottom on the bed | 225.5 | 225.5 | 60.2 | 0.482 | 13.00 | 13.0 |  | wingnut |

The plan total is 297.0 h of the 300 h cap, a margin of 3.0 h. Printing one collet size only takes 242.1 h. Filament use is about 7.4 kg (extruded, support and brim volume at 1.25 g/cm3).

## Print order

Run a slicer pass on the foot saddle, tower and collet before the first print, so the supports and hours are real. Record the real hours in the right column and compare the running total with 297.0. Print one collet size first and the other six on demand.

| Order | Job | Planned h | Cumulative h | Real h (record) | Note |
|---|---|---|---|---|---|
| 0 | Slicer pass: foot saddle, tower, collet (no print) | 0 | 0 |  | set the real hours per part here |
| 1 | 3 foot saddles | 66.3 | 66.3 |  | needed first: base and columns stand in them |
| 2 | 3 towers | 41.7 | 108.0 |  | carry rail tops, tie arcs and top guides |
| 3 | 9 tie arcs | 28.3 | 136.3 |  | 9 arcs, 2 or 3 per print job |
| 4 | 3 top brackets and 3 bottom brackets | 22.0 | 158.3 |  | for the ring group |
| 5 | 6 link sockets | 18.7 | 177.0 |  | for the ring group; the sockets join the two rings |
| 6 | 1 stand receiver | 25.5 | 202.5 |  | for the core stand |
| 7 | 1 holder | 17.4 | 219.9 |  | for the core stand |
| 8 | 1 wingnut | 13.0 | 232.9 |  | for the core stand |
| 9 | 1 collet (first size, 100 mm) | 9.2 | 242.1 |  | one size first; fit-check the stand with it |
| 10 | 6 collets (90, 92.5, 95, 97.5, 102.5 and 105 mm) on demand | 54.9 | 297.0 |  | printed only when a core of that size is on the bench |

Cumulative with all seven collets 297.0 h; with one collet size 242.1 h.

## Printed share

Printed share by part count: 37 of 73 shop-made pieces = 50.7 % printed; 37 of 96 all pieces = 38.5 % (the whole 30-6060 pieces and bought parts count in the second figure only). The same figures appear in bom.md.
