# Buy list

The purchases for the jig and the top end, from release/bom.md (Bought rows with a Buy entry). Fasteners and small hardware are never on this list.

## To buy

| Item | SKU or standard | Qty needed | Order | Status | Note |
|---|---|---|---|---|---|
| Flexible coupling 5 to 10 | uxcell 5-to-10 flexible coupling L25 x D19, 4-pack | 3 | 1 pack of 4 | buy | motor shaft D5 to the plain Tr10x8 end D10 |
| Hardened chrome rod 12 | 12 mm x 300 case-hardened chrome rod, 2-pack | 2 | 1 pack of 2 | buy | drill pinion stub shafts, 3 cuts |
| Marine-grade plywood 20 | stabilizer ring blank 610 x 600 x 20 (cut to size) | 1 | 1 | buy | part envelope 598.7 x 587.1; jigsaw to output/plates/stabilizer_ring_template (.pdf / .svg / .dxf, 1:1) |
| 6061-T6 plate 12 | drill ring blank 505 x 465 x 12 (cut to size) | 1 | 1 | buy | part envelope 493.4 x 451.0; jigsaw to output/plates/drill_ring_template (.pdf / .svg / .dxf, 1:1) |
| Darlington array | TI ULN2803A, DIP-18 | 1 | 1 | buy | U1: common-anode drive of the 18 DM556 opto inputs; replaces the 74HCT244 |
| Power monitor | INA228 breakout (TI INA228, 85 V, 20-bit, I2C) | 1 | 1 | buy | U2: 36 V trunk power and energy, address 0x40; cross-check route |
| Current shunt | 10 mOhm 2 W four-terminal shunt | 1 | 1 | buy | S1, high side in the 36 V trunk; skip if the INA228 breakout shunt is at most 16.4 mOhm and rated at least 1 W |
| Load-cell amplifier | HX711 breakout | 1 | 1 | buy | U3: reads the beam load cell at 80 samples/s |
| Distribution block | 36 V distribution block, 1 in, 6 out | 1 | 1 | buy | DB1: S1 to fuses F1 to F6 |
| Logger | Raspberry Pi 4 Model B (40-pin header) with 5 V supply and microSD | 1 | 1 | buy | LOG1: G-code host over USB, reads U2 (I2C) and U3; one clock for markers and data |

## Bought (ordered or received)

| Item | Qty used | Note |
|---|---|---|
| Deep groove bearing, 6000-2RS 10 x 26 x 8 | 6 | one in each top guide and screw support |
| NEMA 17 motor bracket, Anndason steel NEMA 17 L-bracket | 3 | motor-centre offset 26 from the base-leg back face, slot spacing 30 (model values, final) |
| Flanged sintered bronze bushing, uxcell 12 x 16 x 15 flanged | 6 | drill pinion stub shafts (2 per box) |
| Flanged sintered bronze bushing (sun), SpinCo SAE 841 1 x 1-1/4 x 1 in, 2-pack | 1 | cut to overall 11.8 (flange 3.175 + sleeve 8.625) |
| Flexible coupling 8 to 12 (drill motors), Sinoblu 8-to-12 flexible coupling L30 x D25, 2-pack | 3 | NEMA 23 shaft D8 to the D12 drill pinion stub |
| Stepper driver, ACEIRMC DM556 (Leadshine DM556 clone): 20 to 50 VDC, 1.0 to 5.6 A peak (8 DIP steps), up to 128 microsteps, opto-isolated PUL/DIR/ENA, 5 V logic, 200 kHz | 6 | 3 drill NEMA 23, 3 iris NEMA 17; bench-test each unit before use |
| Stepstick-socket adapter, HiLetgo stepstick adapter, 6 boards + 6 six-pin cables | 2 | RAMPS X (drill) and Y (iris) sockets; cut the cable far end and land STEP, DIR, EN on the ULN2803A inputs |
| Power supply, motors, Mean Well LRS-350-36, 36 V 9.7 A | 1 | feeds the six DM556; input switch to 115 V |

## On hand (not bought)

| Item | Qty used | Note |
|---|---|---|
| Flanged sintered bronze bushing, iris, 8 x 10 x 12 flanged | 6 | iris pinion stub shafts (2 per box) |
| Flexible coupling 5 to 8 (iris motors), 5-to-8 coupler | 3 | NEMA 17 shaft D5 to the D8 iris stub |
| Hardened chrome rod 8, 8 mm case-hardened chrome rod | 1 | iris pinion stub shafts, 3 cuts |
| Lead screw, ReliaBot RZ028-1000 Tr10x8, 1000, 304 stainless, plain | 3 | used as supplied, no machining |
| Lead nut, RZ028 brass flange nut (D32 flange, D16 body, L 19) | 3 | 4 x M3 into the stabilizer ring |
| Resistor 680 ohm, 680 ohm 1/4 W | 18 | R1 to R18: one in series with each DM556 PUL+, DIR+, ENA+ from +12 V |
| Beam load cell, bar-type beam load cell, rating 50 kg (ASSUMED until the label is read) | 1 | LC1: holder reaction torque on a 50 mm arm; primary route |
| Power supply, logic, 12 V 30 A switching supply (old Creality printer) | 1 | RAMPS board and lift stepsticks |
| Linear rail, HIWIN HGR15, 1200 | 4 | 3 whole + 1 cut into 3 x 200; 2 spare |
| Rail block, HIWIN HGH15CA | 6 | 2 per column on the one rail line |
| V-wheel kit, CR-10 S5 eccentric V-wheel (POM, 2 x 625ZZ, eccentric spacer) | 3 | ride the drill-tube collar groove |
| Drill tube, outer, 6061-T6 6.000 OD x 0.125 wall | 1 | saw 790.5 |
| Drill tube, inner, 6061-T6 5.500 OD x 0.125 wall | 1 | saw 736.91 |
| PTFE sheet, PTFE 1.3 and 3.0 etched | 1 | PTFE washer, barrel sleeve, planet thrust washers |
| 30-6060 extrusion, on-hand lengths (bom_stock_allocation.md) | 8 | all whole, no cuts |
| PVC pipe, 3/4 in Sch 40, ASTM D1785 | 6 | 6 cuts of 722.0 |

## Not on this list

Fasteners, T-nuts, inserts, shaft collars, shims and washer plates: in release/bom.md (Fasteners and hardware), Quinn's stock. Shop stock (S235 strip, plywood): release/bom.md Stock.
