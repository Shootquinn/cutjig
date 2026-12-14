# Print list

The printed parts of the jig (parts_cache/step8 records), with material, print orientation, size, mass and hours.

Hours are an estimate: solid model volume x 0.0171 h/cm3, the ratio of the 8.7 plan (298.3 h for 17470.8 cm3, 20 cm3/h). The slicer replaces them. Mass is the record mass where the record gives one, otherwise solid volume x density (PLA 1240 kg/m3, CF-PC 1.2 g/cm3). Bbox is the model-frame box of the most square-on instance, largest first: an upper bound on the print size. PLA unless the Material column says CF-PC.

## Printed parts

| Part | Qty | Material | Orientation | Bbox x | Bbox y | Bbox z | Mass kg each | Hours each | Hours total | Plain name |
|---|---|---|---|---|---|---|---|---|---|---|
| cage_bracket | 6 | PLA | foot on the bed (lower bracket flipped) | 198.5 | 103.0 | 90.0 | 0.739 | 10.17 | 61.02 | carriage bracket |
| collet | 7 | PLA | large end on the bed, axis vertical | 157.2 | 157.2 | 112.0 | 0.930 | 12.80 | 89.60 | collet |
| foot_saddle | 6 | PLA | upright, socket up, plate on the bed (Quinn's 3mf); B = A mirrored in the slicer; the 3 top saddles are C, printed the same way | 240.0 | 130.0 | 130.0 | 0.904 | 12.45 | 74.70 | foot saddle |
| holder | 1 | PLA | flange face on the bed (turned over) | 190.8 | 181.3 | 181.3 | 2.063 | 28.41 | 28.41 | holder |
| link_socket | 6 | PLA | ring face on the bed, bores vertical (top sockets flipped) | 104.0 | 50.0 | 45.0 | 0.125 | 1.73 | 10.38 | link socket |
| rail_stop | 3 | PLA | bottom face on the bed, rail pocket vertical | 109.0 | 80.0 | 48.1 | 0.251 | 3.45 | 10.35 | rail stop |
| saddle_bar | 2 | PLA | lying on a y face; minus bar = mirror print | 33.5 | 28.0 | 23.0 | 0.0081 | 0.11 | 0.22 | saddle bar |
| screw_support | 3 | CF-PC | column-face side (t 30, flat) on the bed, bore horizontal | 98.4 | 64.0 | 60.0 | 0.147 | 2.08 | 6.24 | screw support |
| stand_receiver | 1 | PLA | flange face on the bed, axis vertical | 196.5 | 196.0 | 196.0 | 1.504 | 20.71 | 20.71 | stand receiver |
| stand_saddle | 2 | PLA | cheek inner face on the bed, bar channel vertical; minus half = mirror print | 90.9 | 85.5 | 82.5 | 0.139 | 1.91 | 3.82 | stand saddle half |
| t_joint | 2 | PLA | as Quinn prints his bracket (8020_bracket_v2_good) | 136.0 | 136.0 | 59.8 | 0.252 | 3.47 | 6.94 | base T bracket |
| top_guide | 3 | CF-PC | underside (stop face) on the bed, bore vertical | 62.0 | 60.0 | 37.0 | 0.112 | 1.59 | 4.77 | top guide |
| top_gusset | 6 | PLA | flat, 8 thick along Z | 208.7 | 139.8 | 8.0 | 0.173 | 2.39 | 14.34 | top gusset |
| wingnut | 1 | PLA | skirt bottom on the bed | 225.5 | 225.5 | 56.0 | 0.478 | 6.58 | 6.58 | wingnut |

All 49 pieces: 338.1 h. The build prints one collet size first (12.80 h); the other 6 collets are printed on demand, so the build set is 261.3 h against the 300 h cap.

CF-PC parts: top_guide x 3 and screw_support x 3 (reprints for the Tr10x8 drive, lane 7). Everything else is PLA. Quinn's own prints (foot saddles, corner brackets) print from his files; the records carry his geometry unchanged.

## Top-end prints in this build

| Part | Qty | Material | Orientation | Note |
|---|---|---|---|---|
| te_barrel_collar | 2 | PLA | each half standing, bottom face on the bed (196 x 98 x 43) | drill-tube V-groove collar (lane 5); listed with the top end in release/topend/print_list.md |

## Printed share

Printed share by part count: 49 of 52 shop-made pieces = 94.2 % printed; 49 of 96 all pieces = 51.0 % (whole 30-6060 pieces and bought parts count in the second figure only).
