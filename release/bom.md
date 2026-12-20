# Bill of materials

Every part the jig uses: the parts built or printed, the bought and on-hand parts, stock, and the fasteners and small hardware.

Counts come from parts_cache/step8 records and params.yaml (Basis column). Buy rule (Quinn 2026-12-13): fasteners and small hardware are BOM rows and are never purchases; lead screws and nuts, PTFE sheet, both drill tubes, the CR-10 S5 V-wheels, NEMA 17 motors, extrusion, rails and blocks are on hand. The purchases are the rows with a number in the Buy column of the Bought table; bom_purchased.md is the same list. Electrics (drivers, supply, wiring) are not modelled and not in this BOM.

## Built parts

Part and Cache part are the model file name (output/step8/<name>.step).

| Part | Cache part | Class | Qty | Stock or SKU | Note | Why not printed | Name |
|---|---|---|---|---|---|---|---|
| cage_block | cage_block | bought | 6 | HIWIN HGH15CA (on hand) | on hand | n.a. (bought) | rail block |
| cage_bracket | cage_bracket | printed | 6 | Prusament PLA | PLA; 61.0 h planned | n.a. (printed) | carriage bracket |
| collet | collet | printed | 7 | Prusament PLA | PLA; 89.6 h planned | n.a. (printed) | collet |
| column | column | whole-8020 | 3 | 30-6060 on hand, 1540 whole | whole, no cut, no drilling | n.a. (30-6060 stock on hand) | column |
| drill_ring | drill_ring | plate-jigsaw | 1 | 6061-T6 plate 12, blank 505 x 465 x 12 | envelope 493.4 x 451.0 (MEASURED), blank 505 x 465 x 12; jigsaw to output/plates/drill_ring_template (.pdf / .svg / .dxf, 1:1); holes in drilling_templates.md | carries the top end on the link pipes; 6061 plate, envelope over the bed | drill ring |
| foot_saddle | foot_saddle | printed | 6 | Prusament PLA | PLA; 74.7 h planned | n.a. (printed) | foot saddle |
| holder | holder | printed | 1 | Prusament PLA | PLA; 28.4 h planned | n.a. (printed) | holder |
| jackscrew | jackscrew | bought | 3 | ReliaBot RZ028-1000 Tr10x8 x 1000, plain (on hand) | on hand | n.a. (bought) | lead screw |
| lift_nut | lift_nut | bought | 3 | RZ028 brass flange nut (on hand, with the screws) | on hand | n.a. (bought) | lead nut |
| liftmotor | liftmotor | bought | 6 | StepperOnline 17HS19-2004S1 (on hand) + uxcell 5-to-10 coupling L25 x D19 (Quinn's cart) | 3 motors + 3 couplings (record ids liftmotor_x, lift_coupling_x) | n.a. (bought) | lift motor + coupling |
| link_pipe | link_pipe | bought | 6 | 3/4 in Sch 40 PVC (on hand), cut 722.0 | on hand | n.a. (bought) | link pipe |
| link_socket | link_socket | printed | 6 | Prusament PLA | PLA; 10.4 h planned | n.a. (printed) | link socket |
| motor_bracket | motor_bracket | bought | 3 | Anndason steel NEMA 17 L-bracket (bought) | bought | n.a. (bought) | motor bracket |
| rail | rail | bought | 6 | HIWIN HGR15 1200 (on hand) | 3 upper 1200 whole + 3 lower 200 cut from one 1200 (cut_list.md) | n.a. (bought) | rail |
| rail_stop | rail_stop | printed | 3 | Prusament PLA | PLA; 10.4 h planned | n.a. (printed) | rail stop |
| saddle_bar | saddle_bar | printed | 2 | Prusament PLA | PLA; 0.2 h planned | n.a. (printed) | saddle bar |
| screw_support | screw_support | printed | 3 | CF-PC | CF-PC; 6.3 h planned | n.a. (printed) | screw support |
| stabilizer_ring | stabilizer_ring | plate-jigsaw | 1 | marine-grade plywood 20, blank 610 x 600 x 20 | envelope 598.7 x 587.1 (MEASURED), blank 610 x 600 x 20; jigsaw to output/plates/stabilizer_ring_template (.pdf / .svg / .dxf, 1:1); holes in drilling_templates.md | carries both carriages, the three lead nuts and the V-wheels; 6061 plate, envelope over the bed | stabilizer ring |
| stand_receiver | stand_receiver | printed | 1 | Prusament PLA | PLA; 20.7 h planned | n.a. (printed) | stand receiver |
| stand_saddle | stand_saddle | printed | 2 | Prusament PLA | PLA; 3.8 h planned | n.a. (printed) | stand saddle half |
| t_crossbar | t_crossbar | whole-8020 | 1 | 30-6060 on hand, 952 whole | whole, no cut, no drilling | n.a. (30-6060 stock on hand) | crossbar |
| t_joint | t_joint | printed | 2 | Prusament PLA | PLA; 6.9 h planned | n.a. (printed) | base T bracket |
| t_stem | t_stem | whole-8020 | 1 | 30-6060 on hand, 644 whole | whole, no cut, no drilling | n.a. (30-6060 stock on hand) | stem |
| top_bar | top_bar | whole-8020 | 3 | 30-6060 on hand, 980 whole | whole, no cut, no drilling | n.a. (30-6060 stock on hand) | top bar |
| top_guide | top_guide | printed | 3 | CF-PC | CF-PC; 4.8 h planned | n.a. (printed) | top guide |
| top_gusset | top_gusset | printed | 6 | Prusament PLA | PLA; 14.3 h planned | n.a. (printed) | top gusset |
| vwheel | vwheel | bought | 3 | CR-10 S5 eccentric V-wheel kit (on hand) | on hand | n.a. (bought) | V-wheel |
| washer | washer | sheet | 1 | PTFE sheet 1.3 (on hand) | cut OD 172.1 / ID 165.7 with tab notch from 1.3 sheet | PTFE bearing face; cut from Quinn's sheet | PTFE washer |
| wingnut | wingnut | printed | 1 | Prusament PLA | PLA; 6.6 h planned | n.a. (printed) | wingnut |

Pieces 96; printed 49; shop-made (printed + plate + sheet) 52. Printed share by part count: 49 of 52 shop-made pieces = 94.2 % printed; 49 of 96 all pieces = 51.0 %.

## Bought

| Item | SKU or standard | Qty | Spares | Owned | Status | Buy | Basis | Note |
|---|---|---|---|---|---|---|---|---|
| Deep groove bearing | 6000-2RS 10 x 26 x 8 | 6 | 4 | bought (10-pack) | bought | 0 | record (top_guide, screw_support) | one in each top guide and screw support |
| NEMA 17 motor bracket | Anndason steel NEMA 17 L-bracket | 3 | 3 | bought (6) | bought | 0 | record (motor_bracket) | motor-centre offset 26 from the base-leg back face, slot spacing 30 (model values, final) |
| Flexible coupling 5 to 10 | uxcell 5-to-10 flexible coupling L25 x D19, 4-pack | 3 | 1 | Quinn's cart | buy | 1 pack of 4 | record (liftmotor) | motor shaft D5 to the plain Tr10x8 end D10 |
| Flanged sintered bronze bushing | uxcell 12 x 16 x 15 flanged | 6 | 0 | bought | bought | 0 | gameplan F status | drill pinion stub shafts (2 per box) |
| Flanged sintered bronze bushing, iris | 8 x 10 x 12 flanged | 6 | 0 | on hand | on hand | 0 | gameplan NEXT (4) | iris pinion stub shafts (2 per box) |
| Flanged sintered bronze bushing (sun) | SpinCo SAE 841 1 x 1-1/4 x 1 in, 2-pack | 1 | 1 | bought (2-pack) | bought | 0 | record (te_sun_bushing_upper) | cut to overall 11.8 (flange 3.175 + sleeve 8.625) |
| Flexible coupling 8 to 12 (drill motors) | Sinoblu 8-to-12 flexible coupling L30 x D25, 2-pack | 3 | 1 | bought (2 x 2-pack), arrived 2026-12-19 | bought | 0 | gameplan NEXT (4) | NEMA 23 shaft D8 to the D12 drill pinion stub |
| Flexible coupling 5 to 8 (iris motors) | 5-to-8 coupler | 3 | 0 | on hand | on hand | 0 | gameplan NEXT (4) | NEMA 17 shaft D5 to the D8 iris stub |
| Hardened chrome rod 12 | 12 mm x 300 case-hardened chrome rod, 2-pack | 2 | 0 | Quinn's cart | buy | 1 pack of 2 | gameplan NEXT (4) | drill pinion stub shafts, 3 cuts |
| Hardened chrome rod 8 | 8 mm case-hardened chrome rod | 1 | 0 | on hand | on hand | 0 | gameplan NEXT (4) | iris pinion stub shafts, 3 cuts |
| Marine-grade plywood 20 | stabilizer ring blank 610 x 600 x 20 (cut to size) | 1 | 0 | Quinn's cart | buy | 1 | record (stabilizer_ring) + jig2.plates.shop blank_margin | part envelope 598.7 x 587.1; jigsaw to output/plates/stabilizer_ring_template (.pdf / .svg / .dxf, 1:1) |
| 6061-T6 plate 12 | drill ring blank 505 x 465 x 12 (cut to size) | 1 | 0 | Quinn's cart | buy | 1 | record (drill_ring) + jig2.plates.shop blank_margin | part envelope 493.4 x 451.0; jigsaw to output/plates/drill_ring_template (.pdf / .svg / .dxf, 1:1) |
| Lead screw | ReliaBot RZ028-1000 Tr10x8, 1000, 304 stainless, plain | 3 | 0 | on hand | on hand | 0 | record (jackscrew) | used as supplied, no machining |
| Lead nut | RZ028 brass flange nut (D32 flange, D16 body, L 19) | 3 | 0 | on hand (with the screws) | on hand | 0 | record (lift_nut) | 4 x M3 into the stabilizer ring |
| Lift motor | NEMA 17, 100:1 planetary gearbox | 3 | 0 | Quinn | Quinn | 0 | record (liftmotor) + gameplan "14 rulings" | 100:1 gearbox holds the sled with the power off (Quinn 2026-12-18) |
| Drill motor | STEPPERONLINE NEMA 23, 2.4 N m, 4.0 A/phase, 0.65 ohm, 8 mm shaft, 4-wire | 3 | 0 | Quinn | Quinn | 0 | TB-28 (te_motor_envelope) | drives the drill pinions through the 8-to-12 couplers |
| Stepper driver | ACEIRMC DM556 (Leadshine DM556 clone): 20 to 50 VDC, 1.0 to 5.6 A peak (8 DIP steps), up to 128 microsteps, opto-isolated PUL/DIR/ENA, 5 V logic, 200 kHz | 6 | 2 | bought, two 4-packs (2026-12-18 $45.69, arrives 2026-12-20; 2026-12-19) | bought | 0 | release/electrical.md | 3 drill NEMA 23, 3 iris NEMA 17; bench-test each unit before use |
| Stepstick-socket adapter | HiLetgo stepstick adapter, 6 boards + 6 six-pin cables | 2 | 4 | bought 2026-12-18 ($17.99), arrives 2026-12-23 | bought | 0 | release/electrical.md | RAMPS X (drill) and Y (iris) sockets; cut the cable far end and land STEP, DIR, EN on the ULN2803A inputs |
| Darlington array | TI ULN2803A, DIP-18 | 1 | 0 | Step 21 | buy | 1 | release/electrical.md (signal drive) | U1: common-anode drive of the 18 DM556 opto inputs; replaces the 74HCT244 |
| Resistor 680 ohm | 680 ohm 1/4 W | 18 | 0 | Quinn's stock (small hardware, not a purchase) | on hand | 0 | release/electrical.md (signal drive) | R1 to R18: one in series with each DM556 PUL+, DIR+, ENA+ from +12 V |
| Power monitor | INA228 breakout (TI INA228, 85 V, 20-bit, I2C) | 1 | 0 | Step 21 | buy | 1 | release/instrumentation_plan.md | U2: 36 V trunk power and energy, address 0x40; cross-check route |
| Current shunt | 10 mOhm 2 W four-terminal shunt | 1 | 0 | Step 21 | buy | 1 | release/electrical.md (36 V feed) | S1, high side in the 36 V trunk; skip if the INA228 breakout shunt is at most 16.4 mOhm and rated at least 1.6 W |
| Load-cell amplifier | HX711 breakout | 1 | 0 | Step 21 | buy | 1 | release/instrumentation_plan.md | U3: reads the beam load cell at 80 samples/s |
| Beam load cell | bar-type beam load cell, rating 50 kg (ASSUMED until the label is read) | 1 | 2 | on hand (3) | on hand | 0 | release/instrumentation_plan.md | LC1: holder reaction torque on a 50 mm arm; primary route |
| Distribution block | 36 V distribution block, 1 in, 6 out | 1 | 0 | Step 21 | buy | 1 | release/electrical.md (36 V feed) | DB1: S1 to fuses F1 to F6 |
| Logger | Raspberry Pi 4 Model B (40-pin header) with 5 V supply and microSD | 1 | 0 | Step 21 | buy | 1 | release/instrumentation_plan.md | LOG1: G-code host over USB, reads U2 (I2C) and U3; one clock for markers and data |
| Power supply, motors | Mean Well LRS-350-36, 36 V 9.7 A | 1 | 0 | bought 2026-12-19 ($36.15) | bought | 0 | release/electrical.md | feeds the six DM556; input switch to 115 V |
| Power supply, logic | 12 V 30 A switching supply (old Creality printer) | 1 | 0 | on hand | on hand | 0 | release/electrical.md | RAMPS board and lift stepsticks |
| Linear rail | HIWIN HGR15, 1200 | 4 | 2 | 6 on hand | on hand | 0 | record (rail) | 3 whole + 1 cut into 3 x 200; 2 spare |
| Rail block | HIWIN HGH15CA | 6 | 2 | 8 on hand | on hand | 0 | record (cage_block) | 2 per column on the one rail line |
| V-wheel kit | CR-10 S5 eccentric V-wheel (POM, 2 x 625ZZ, eccentric spacer) | 3 | 0 | on hand | on hand | 0 | record (vwheel) | ride the drill-tube collar groove |
| Drill tube, outer | 6061-T6 6.000 OD x 0.125 wall | 1 | 0 | on hand | on hand | 0 | te_barrel.out | saw 790.5 |
| Drill tube, inner | 6061-T6 5.500 OD x 0.125 wall | 1 | 0 | on hand | on hand | 0 | te_barrel.in | saw 736.91 |
| PTFE sheet | PTFE 1.3 and 3.0 etched | 1 | 0 | on hand | on hand | 0 | record (washer), te_barrel.sleeve | PTFE washer, barrel sleeve, planet thrust washers |
| 30-6060 extrusion | on-hand lengths (bom_stock_allocation.md) | 8 | 0 | on hand | on hand | 0 | bom_stock_allocation.md | all whole, no cuts |
| PVC pipe | 3/4 in Sch 40, ASTM D1785 | 6 | 0 | on hand | on hand | 0 | record (link_pipe) | 6 cuts of 722.0 |

## Stock

| Stock | Size | Qty | Feeds | Status |
|---|---|---|---|---|
| Marine-grade plywood 20 | 610 x 600 x 20 | 1 | stabilizer ring | buy (Bought table) |
| 6061-T6 plate 12 | 505 x 465 x 12 | 1 | drill ring | buy (Bought table) |
| S235 flat 40 x 3 | 300 | 1 | 6 washer plates 40 x 40 x 3 (carriage brackets) | shop stock; not on the buy list |
| S235 flat 60 x 2 | 952 + 644 | 1 | floor strips under the crossbar and stem (2 mm, datum A) | shop stock; not on the buy list |
| Plywood 3/4 in (19.05) | 914.4 x 914.4 | 1 | base sheet (base.plywood) | shop stock; not on the buy list |

## Fasteners and hardware

None of these is a purchase (Quinn's stock). Spares are Quinn's call.

| Item | Standard | Qty | Where | Basis |
|---|---|---|---|---|
| M6 x 16 socket head cap screw | ISO 4762 | 24 | base T brackets: 2 x 12 | DECLARED count (record); length DERIVED: bracket leg 9 MEASURED (lane 6), 7 past the slot face >= slot lip 2.2 + T-nut 4 |
| M6 x 16 socket head cap screw | ISO 4762 | 24 | top gussets: 6 x 4 | record |
| M6 x 16 socket head cap screw | ISO 4762 | 24 | rail stops: 8 per stop, heads on the leg outer faces | record |
| M6 x 16 socket head cap screw | ISO 4762 | 12 | top guides: 4 per guide, D11 counterbores | record |
| M6 x 16 socket head cap screw | ISO 4762 | 6 | screw supports: z 385 row, 2 per support in D11 counterbores | record |
| M6 x 25 socket head cap screw | ISO 4762 | 6 | screw supports: z 420 row through the motor-bracket base leg, 2 per support | DERIVED: grip 17 (flange 14 + bracket leg 3) + slot lip 2.26 = T-nut top at 19.26; M6 x 25 engages 5.74 of the 6.0 T-nut, tip 1.17 clear of the slot floor (17 + 9.17); x 20 engages 0.74, x 30 bottoms |
| M6 x 16 socket head cap screw | ISO 4762 | 6 | stand saddle halves, 3 per half, lower stem side slot | record |
| M6 washer 11 OD (small series) | ISO 7092 | 6 | under the stand saddle bolt heads (OD 11 clears the r 5 cheek-tray fillet) | record + lane 16 neighbour check |
| M6 x 22 socket head cap screw | ISO 4762 | 48 | foot saddles (3 feet into the bar top slots, 3 top C up into the top bar bottom slots), 8 per saddle in the D12 counterbores | DECLARED (Quinn's saddle STEP) |
| M6 x 25 socket head cap screw | ISO 4762 | 42 | plywood to the bar bottom slots, from below | params base.plywood_bolts |
| M6 fender washer 18 OD | ISO 7093-1 | 42 | under the plywood bolt heads | params base.plywood_bolt |
| M6 x 16 socket head cap screw | ISO 4762 | 4 | holder to stand receiver (holder tapped D5.0 x 12) | record (holder) |
| M6 roll-in T-nut, spring ball | PZRT 3030 Series Roll-in Spring M6 T Nut | 192 | frame 96 + base 96; per face in assembly_order.md | DERIVED from the bolt counts above |
| M4 drop-in T-nut, 30 series | M4 drop-in | 69 | rails: 23 per column line (3 lower + 20 upper) | DERIVED (rail holes) |
| M4 x 16 socket head cap screw | ISO 4762 | 69 | rail to drop-in T-nuts | record (rail) |
| M4 x 16 socket head cap screw | ISO 4762 | 24 | rail block to carriage bracket, 4 per block (26 x 26) | record (cage_bracket) |
| steel washer plate 40 x 40 x 3 | S235 flat 40 x 3, 4 x D4.5 on 26 x 26 | 6 | in the carriage-bracket flange pocket under the block bolts | record (cage_bracket) |
| M5 x 55 socket head cap screw | ISO 4762 | 18 | carriage brackets: through both feet and the ring tongue, 6 per column | record (cage_bracket) |
| M5 nylock nut | ISO 10511 | 18 | carriage bracket through bolts | DECLARED: nylock for through bolts in a printed part under vibration; same as the V-wheel nuts |
| M3 x 8 socket head cap screw | ISO 4762 | 12 | lead nut flange to the stabilizer ring, 4 per nut from below | record (lift_nut) |
| M3 x 6 socket head cap screw | ISO 4762 | 12 | NEMA 17 face to the motor-bracket leg, 4 per motor | record (liftmotor) |
| M4 x 8 low head cap screw + M4 washer | DIN 7984 + ISO 7089 | 9 | screw-support bearing retainers, 3 per support, from below | record (screw_support) |
| Shaft collar 10 mm | DIN 705 A 10, D20 x 10 | 6 | lead screw axial retention: one on the top guide, one under the screw support, per screw | record (jackscrew); lane 7 |
| Shim ring 10 x 16 x 1 | DIN 988 | 6 | under each collar on the 6000-2RS inner race | record (jackscrew); lane 7 |
| M5 x 45 socket head cap screw | ISO 4762 | 3 | V-wheel axles through the eccentric spacers | record (vwheel) |
| M5 washer | ISO 7089 | 6 | V-wheel bolt head and nut side | record (vwheel) |
| M5 nylock nut | ISO 10511 | 3 | V-wheel bolts, under the ring | record (vwheel) |
| M5 heat-set insert | brass, D6.4 bore | 24 | link sockets, 4 per socket | record (link_socket) |
| M5 x 25 socket head cap screw | ISO 4762 | 12 | link sockets to the stabilizer ring (20 plate), 4 per socket | DERIVED: plate 20 + 5 into the insert, 3 short of the D6.4 x 8 bore floor (lane 11 C3); recheck if Quinn's plate thickness changes |
| M5 x 16 socket head cap screw | ISO 4762 | 12 | link sockets to the drill ring (12 plate), 4 per socket | DERIVED: plate 12 + 4 into the insert, 4 short of the D6.4 x 8 bore floor (lane 11 C3); recheck if Quinn's plate thickness changes |
| M5 x 50 screw + M5 nylock | ISO 4762 + ISO 10511 | 12 | link pipe cross pins, 1 per pipe end, drilled at fit-up | record (link_socket) |
| M5 x 35 socket head cap screw + M5 nut | ISO 4762 + ISO 4032 | 4 | drill-tube collar clamp (te_barrel_collar) | record (te_barrel_collar) |
| M4 x 12 socket head cap screw | ISO 4762 | 2 | saddle bar retaining screws, 1 per bar | record (saddle_bar) |

763 pieces in 33 rows.
