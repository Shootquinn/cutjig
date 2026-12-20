# Drilling templates

The holes in every shop-made metal, sheet or wood part. The columns, top bars, crossbar and stem take no holes (every mount is on T-nuts). The rails are cut only (cut_list.md). The two 6061 plates are jigsaw-cut and drilled from 1:1 templates in output/plates/ (pdf and svg print at 100 %, dxf for CAD).

## Members

| Member | Qty | Datum | Method | Template | Stock |
|---|---|---|---|---|---|
| plywood | 1 | sheet corner (-457.2, -527.2) world; holes in world x, y (jig axis origin) | Set the assembled T base on the sheet, mark through the bottom slots, drill D6.6 through, counterbore D20 x 8 from the underside. | none (mark from the base) | base.plywood_bolts |
| stabilizer_ring | 1 | ring centre on the jig axis; column azimuths a 150, b 30, c 270; column frame s radial, t tangential (+t counterclockwise from above); template viewed from the ring top | Glue the 1:1 template to the blank (check the 100 mm bar), centre-punch every cross, drill the D20 relief holes (R1) and the holes on the drill press, jigsaw outline, bore and windows tangent to the relief holes, file, deburr; N1 recesses from the underside last. | output/plates/stabilizer_ring_template (.pdf / .svg / .dxf, 1:1) | marine-grade plywood 20, blank 610 x 600 x 20 |
| drill_ring | 1 | ring centre on the jig axis; lobes at 90 / 210 / 330; template viewed from the ring top | Glue the 1:1 template to the blank (check the 100 mm bar), centre-punch every cross, drill the holes on the drill press, jigsaw outline and bore (inside corners r 20), file, deburr. | output/plates/drill_ring_template (.pdf / .svg / .dxf, 1:1) | 6061-T6 plate 12, blank 505 x 465 x 12 |
| te_barrel_out | 1 | top end (marked), tube axis | 12 x D6.4 radial on one circle 69.93 below the top end, 30 deg pitch; D4.2 pilot through the printed `DRILL GUIDE r2.step` (stop lip on the top end), opened to D6.4; clock to the back-cap C1 lobes at assembly. | DRILL GUIDE r2 (print) | top-end record |
| te_barrel_in | 1 | top end (marked), tube axis | 6 x D6.4 radial on one circle 9 below the top end, 60 deg pitch, first at 30 deg (5.8 ligament to the end); D4.2 pilot through the printed `INNER DRILL GUIDE.step` (stop lip on the top end), opened to D6.4. | INNER DRILL GUIDE (print) | top-end record |
| washer_plate | 6 | plate centre | 4 x D4.5 on 26 x 26 (rail block pattern), drill press. | none | S235 40 x 40 x 3 |

## Holes

| Member | Hole | Position | Diameter mm | Count | Depth |
|---|---|---|---|---|---|
| plywood | P1 | x -419.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P2 | x -419.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P3 | x -359.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P4 | x -359.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P5 | x -299.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P6 | x -299.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P7 | x -239.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P8 | x -239.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P9 | x -179.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P10 | x -179.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P11 | x -119.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P12 | x -119.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P13 | x 119.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P14 | x 119.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P15 | x 179.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P16 | x 179.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P17 | x 239.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P18 | x 239.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P19 | x 299.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P20 | x 299.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P21 | x 359.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P22 | x 359.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P23 | x 419.33, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P24 | x 419.33, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P25 | x -15, y -461 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P26 | x 15, y -461 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P27 | x -15, y -401 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P28 | x 15, y -401 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P29 | x -15, y -341 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P30 | x 15, y -341 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P31 | x -15, y -281 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P32 | x 15, y -281 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P33 | x -15, y -221 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P34 | x 15, y -221 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P35 | x -15, y -161 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P36 | x 15, y -161 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P37 | x -15, y -60 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P38 | x 15, y -60 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P39 | x -15, y 60 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P40 | x 15, y 60 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P41 | x -100, y 170.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| plywood | P42 | x 100, y 140.5 | 6.6 | 1 | through, D20 x 8 counterbore underside |
| stabilizer_ring | N1 | per column at the screw axis s 311, t 70: nut recess from below | 33.0 | 3 | blind 4 from the underside |
| stabilizer_ring | N2 | nut pass hole on the screw axis | 17.0 | 3 | through |
| stabilizer_ring | N3 | nut screws, PCD 24 about the screw axis, 45 deg off the radial (4 per column) | 2.5 | 12 | tap M3 through |
| stabilizer_ring | B1 | carriage bracket bolts, s 170 / 200 / 230, t -40 / +10 (6 per column) | 5.5 | 18 | through (M5) |
| stabilizer_ring | R1 | relief holes at every inside corner of the outline and the 3 windows (crosses with a D20 circle on the template) | 20.0 | 27 | through, before the jigsaw cut |
| stabilizer_ring | V1 | V-wheel spacer shank, r 108 at the column azimuths, t +0.75 | 7.2 | 3 | through |
| stabilizer_ring | L1 | link socket bolts at r 150, 90 / 210 / 330 (4 per socket pattern) | 5.8 | 12 | through (M5) |
| drill_ring | L1 | link socket bolts at r 150, 90 / 210 / 330 (4 per socket pattern) | 5.8 | 12 | through (M5) |
| drill_ring | S1 | top-end support box bolts, ring.support_box_holes (4 per lobe) | 6.6 | 12 | through (M6) |
| te_barrel_out | C1 | 69.93 below the top end, 30 deg pitch | 6.4 | 12 | radial through the wall |
| te_barrel_in | C2 | 9 below the top end, 60 deg pitch from 30 deg | 6.4 | 6 | radial through the wall |
| washer_plate | WP1 | 4 on 26 x 26 about the plate centre | 4.5 | 24 | through 3 |
