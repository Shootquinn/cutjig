# Measure sheet, step 12.7 (bench, calipers)

Fill the Reading column. Model is the value in the model today. A reading that matches the model closes the item with no rebuild. Params keys listed carry "MEASURE: ... (this sheet, Mn)" in their source until the reading is written in.

## M1. NEMA 23 drill motor (one of 3): first, it holds the coupling order

| Measure | Model | Reading |
|---|---|---|
| front shaft diameter: 6.00 or 6.35 | 6.35 (23HS30-3004S listing) | |
| shaft length from the flange face | 21.0 | |
| flange thickness | 5.0 | |
| label part number | 23HS30-3004S | |

Closes: cart line (12-to-6 or 12-to-6.35 couplings x 3), `te_box.n23_shaft`, `te_box.coupling_bores_drill`, `te_box.n23_flange_t`, `te_fast.n23_screw`.

## M2. HGR15 rail, one uncut 1200: before the rail cut

| Measure | Model | Reading |
|---|---|---|
| end 1: bar end to first hole centre, E1 | 20 | |
| end 2: bar end to first hole centre, E2 | 40 | |
| span over 5 holes (4 pitches) | 240 | |

Cut from the end with the smaller E: E+20, E+220, E+260, E+460, E+500, E+700. Closes: `guide.rail_bolt_end`, `jig2.frame.rail_hole_pitch`, release/cut_list.md.

## M3. 30-6060 slot and PZRT M6 roll-in T-nut

| Measure | Model | Reading |
|---|---|---|
| slot lip thickness (face to underside of the lip) | 2.2 | |
| slot depth, face to cavity floor | 9.17 | |
| T-nut body length x width x height | 16 x 16 x 6.0 | |
| T-nut thread length | 4 | |
| T-nut bottom chamfer | 3.5 | |

Closes: `tnut.body`, `tnut.hole`, `tnut.chamfer`, `base.plywood_bolt`; M6 lengths hold while lip + T-nut thread <= 7 (bracket M6 x 16) and <= 8 (screw support M6 x 25).

## M4. Drill tubes

| Measure | Model | Reading |
|---|---|---|
| outer tube OD | 152.40 | |
| outer tube wall | 3.175 | |
| inner tube OD | 139.70 | |
| inner tube wall | 3.175 | |

Closes: `drill.tube_od`, `drill.tube_id`, `te_barrel.out`, `te_barrel.in`; sleeve running clearance (model 0.175 radial; rebuild only under 0.1).

## M5. PTFE sheets (each sheet on hand)

| Measure | Model | Reading |
|---|---|---|
| thin sheet (thrust washers, sun and tie washers) | 1.0 | |
| washer sheet | 1.3 | |
| sheet | 2.0 | |
| etched sheet (tube sleeve) | 3.0 | |

Closes: `washer.thickness`, `te_psru.thrust_washers`, `te_sun.thrust_washer_upper`, `te_sun.tie_ptfe`, PTFE washer records.

## M6. CR-10 V-wheel and eccentric spacer (one of each)

| Measure | Model | Reading |
|---|---|---|
| wheel OD | 23.9 | |
| wheel width | 10.23 | |
| V included angle | 90 deg | |
| V depth | 2.5 | |
| V tip flat | 0.6 | |
| spacer hex across flats | 10.0 | |
| spacer height | 6.0 | |
| spacer shank D x length | 7.12 x 2.5 | |
| spacer throw (bore offset x 2) | 1.5 | |

Closes: `jig2.vwheel.profile`, `jig2.vwheel.ecc_spacer`, collar V groove (te_barrel_collar).

## M7. RZ028 brass lead nut (one of 3)

| Measure | Model | Reading |
|---|---|---|
| flange D x thickness | 32 x 4 | |
| body D | 16 | |
| overall length | 19 | |
| hole PCD / hole D | 24 / 3.5 | |

Closes: `jig2.cage.nut_dims` (listing drawing) and the ring seat D33 x 4 / D17.

## M8. On-hand 5-to-8 coupler (one of 3)

| Measure | Model | Reading |
|---|---|---|
| OD | 19.0 | |
| length | 25.0 | |
| bore depth, 5 side / 8 side | 12.5 / 12.5 | |

Closes: `te_box.coupling_d_iris`, `te_box.coupling_l_iris`, `te_box.coupling_split_iris`.

## M9. On-hand 8 x 10 x 12 flanged bushing

| Measure | Model | Reading |
|---|---|---|
| flange D x thickness | 14.0 x 1.5 | |

Closes: `te_box.bushing_flange_iris`.

## M10. 8 mm chrome rod

| Measure | Model | Reading |
|---|---|---|
| diameter | 8.00 | |

Closes: iris stub fit in the D8 pinion bore.

## M11. uxcell 12 x 16 x 15 flanged bushing (on arrival)

| Measure | Model | Reading |
|---|---|---|
| flange D x thickness | 22.0 x 1.5 | |

Closes: `te_box.bushing_flange`.

## M12. Anndason NEMA 17 bracket (on arrival)

| Measure | Model | Reading |
|---|---|---|
| plate thickness | 3.0 | |
| width | 49 | |
| base-leg slot spacing | 30 | |
| slot width x length | 6.5 x 14 | |
| motor centre to base-leg back face | 26 | |
| pilot hole D | 23 | |

Closes: `jig2.drive.motor_bracket`, pd_motor_bracket (rebuild once it arrives).
