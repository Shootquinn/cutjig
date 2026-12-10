# Bill of materials, top end (Step 12.6.7)

Counts: built and bought parts from parts_cache/topend records (Basis record, MEASURED); fasteners and pins from params.yaml te_ keys (DERIVED). Qty is the build count; spares are separate (te_race.spares 8, bushings 2, fasteners 10 % over 6 per Sean's rule, ASSUMED). Stock column: on hand, Sean-allocated or to buy. Nothing is ordered here; the buy-list walk with the human is at 12.6.8.

Sean's stock allocation (bom_stock_allocation.md): the top end draws 0 of the 15688 mm of 30-6060 on hand; his 2 allocated members (X 952, S 644) are untouched. Sean's on-hand bought rows are subtracted from a shared pool before a top-end line is marked on hand (NEMA 17: DN 45).

Dry run: 36 of 36 parts from the Detail 12.6 part list (Basis plan).

## Built parts

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-01 | te_drill_flange | drill flange, 96T bevel teeth down, lower V race groove | 1 | 0 | print | made | CF-PC | plan | CF-PC print |
| TB-02 | te_iris_bevel | iris bevel, 96T teeth up, upper V race groove, dowel ledge | 1 | 0 | print | made | CF-PC | plan | CF-PC print |
| TB-03 | te_iris_flange | iris flange disc and hub, hex pocket 16 A/F | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-05 | te_pinion_drill | drill pinion 16T m 3.5 | 3 | 0 | print | made | CF-PC | plan | CF-PC print |
| TB-06 | te_pinion_iris | iris pinion 16T m 3.5 | 3 | 0 | print | made | CF-PC | plan | CF-PC print |
| TB-07 | te_stub_shaft | stub shaft D12 x 93.11, D3 cross hole | 6 | 0 | cut | made | steel | plan | cut from ground steel rod D12 h6 |
| TB-10 | te_support_box | support box with bushing tubes and NEMA 23 / NEMA 17 mounts | 3 | 0 | print | made | PETG | plan | PETG print |
| TB-11 | te_backcap_cup | back cap cup D236, 12 radial M6 nut pockets | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-12 | te_backcap_plate | back cap bottom plate, barrel socket D152.6 | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-13 | te_ring_spacer_lower | lower ring spacer | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-14 | te_ring_spacer_mid | mid ring spacer | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-15 | te_planet_in | input planet 20T helical | 5 | 0 | print | made | PETG | plan | PETG print |
| TB-16 | te_planet_out | output planet 40T helical | 3 | 0 | print | made | PETG | plan | PETG print |
| TB-17 | te_ring_in | input ring 100T helical | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-18 | te_ring_out | output ring 100T helical | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-19 | te_spider_in | input spider D192 x 12, cone seat for the sun | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-20 | te_spider_out | output spider D168 x 12 with 3 posts D16 | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-21 | te_carrier_out_top | output carrier top ring r 30 to 92 | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-22 | te_sun_shaft | sun shaft with input sun 60T and output sun 20T, hex socket 16 A/F | 1 | 0 | print | made | PETG | plan | PETG print |
| TB-25 | te_rod | iris rod hex 16 A/F x 81.24, D3 cross hole | 1 | 0 | cut | made | aluminium | plan | cut from aluminium hex bar 16 A/F |
| TB-29 | te_ptfe_washer | PTFE thrust washer 2.0: aft and bottom | 2 | 0 | cut | made | PTFE | plan | cut from PTFE sheet 2.0 |

## Bought parts

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-04 | te_race_ball | steel ball 12.7 (1/2 in), grade G25 (ball 12.7 G25) | 74 | 8 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-08 | te_bushing | flanged bronze bushing 12 x 16 x 10, flange 22 x 1.5 (flanged sintered bronze 12 x 16 x 10) | 12 | 2 | buy | to buy | bronze | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-09 | te_jaw_coupling | jaw coupling D25 x 30: 3 x bores 12-8 (NEMA 23), 3 x bores 12-5 (NEMA 17) (jaw coupling D25 x 30) | 6 | 0 | buy | to buy | Al / elastomer | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-23 | te_planet_pin_in | input planet pin ISO 2338 m6 D16 x 40, tapped M4 x 10 (ISO 2338 D16 m6 x 40) | 5 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-24 | te_planet_pin_out | output planet pin ISO 8734 D20 m6 x 45 (ISO 8734 D20 m6 x 45) | 3 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-26 | te_sun_bushing_lower | sun shaft lower bushing ID 14.8, OD 20 (sintered bronze ID 14.8 x OD 20 x 11) | 1 | 0 | buy | to buy | bronze | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-27 | te_sun_bushing_upper | sun shaft upper flanged bushing ID 25 (flanged sintered bronze ID 25) | 1 | 0 | buy | to buy | bronze | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-28 | te_thrust_washer | bronze thrust washers 1.0: sun 1, output planets 3 + 3, input planets 5 + 5 (sintered bronze thrust washer 1.0) | 17 | 2 | buy | to buy | bronze | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-30 | te_retainer_in | input planet retainer D22 x 2 (steel washer D22 x 2, ID 4.3) | 5 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-31 | te_dowel_barrel | dowel D4 x 45, barrel joint (ISO 8734 D4 x 45) | 6 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-32 | te_dowel_ring_pin | dowel D4 x 12, PSRU ring pins (ISO 8734 D4 x 12) | 6 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-33 | te_dowel_iris_flange | dowel D4 x 12, iris flange to iris bevel (ISO 8734 D4 x 12) | 6 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |
| TB-34 | te_cross_pin | rod cross pin D3 x 28 (ISO 8734 D3 x 28) | 1 | 0 | buy | to buy | steel | plan | buy-list walk at 12.6.8; nothing ordered before it |

## Proxies

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-35 | te_motor_envelope | motors: 3 NEMA 23 (drill), 3 NEMA 17 (iris); proxy carries bodies, keep-outs, lead box | 6 | 0 | on hand | on hand | none | plan | NEMA 17 x 3: on hand (6 on hand per DN 45, Sean's liftmotor takes 3, 3 left); NEMA 23 x 3: on hand (Detail 12.6 part list: on hand / found) |
| TB-36 | te_fastener_heads | fastener head proxy; counts by size in the Fasteners table | 95 | 0 | on hand | on hand | none | plan | M3 to M6 screws and nuts on hand (DN 32 (h)); Sean's fastener rows are his own count |

## Fasteners and pins

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-37 | te_fast | M6 x 25 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.box_bolt_l | box to ring, 4 per lobe, from under the lobe into pad nuts; DN 32 (h) |
| TB-38 | te_fast | M6 x 40 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.flange_bolt_l | drill flange to cup on PCD 221.0; DN 32 (h) |
| TB-39 | te_fast | M6 hex nut ISO 4032 | 24 | 3 | on hand | on hand | steel | te_fast.box_nut_count | box pad pockets 12, cup radial pockets 12; DN 32 (h) |
| TB-40 | te_fast | M5 x 45 countersunk ISO 10642 | 3 | 0 | on hand | on hand | steel | te_fast.carrier_screw_l | carrier top ring to spider posts; DN 32 (h) |
| TB-41 | te_fast | M5 hex nut ISO 4032 | 15 | 2 | on hand | on hand | steel | te_psru.carrier_nut_pocket | spider post pockets 3, NEMA 23 mounts 12; DN 32 (h) |
| TB-42 | te_fast | M4 x 10 ISO 4762 | 5 | 0 | on hand | on hand | steel | te_fast.retainer_in_screw_l | input planet retainers into the tapped pin ends; DN 32 (h) |
| TB-43 | te_fast | M5 x 20 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.n23_screw | NEMA 23 to box mount, with nut (ASSUMED length); DN 32 (h) |
| TB-44 | te_fast | M3 x 10 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.n17_screw | NEMA 17 to box mount, into the motor flange (ASSUMED length); DN 32 (h) |
| TB-45 | te_pinion.cross_pin | dowel D3 x 28 ISO 8734 | 6 | 0 | buy | to buy | steel | te_pinion.cross_pin_l | pinion to stub shaft torque pin; buy-list walk at 12.6.8 |

## Stock

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-46 | stock:te_stub_shaft | ground steel rod D12 h6 | 1 | 0 | buy | to buy | steel | DECLARED | 577 mm (6 x (93.11 + kerf 3), kerf ASSUMED); buy-list walk at 12.6.8; nothing ordered before it |
| TB-47 | stock:te_rod | aluminium hex bar 16 A/F | 1 | 0 | on hand | on hand | aluminium | DECLARED | 84 mm (1 x (81.24 + kerf 3), kerf ASSUMED); hex 16 A/F on hand (DN 32 (e)); not on Sean's lists |
| TB-48 | stock:te_ptfe_washer | PTFE sheet 2.0 | 1 | 0 | on hand | on hand | PTFE | DECLARED | sheet 2.0, two discs: aft D60 x D20.5, bottom D168 x D141 (BC; te_rod.clear_bore_d); PTFE on hand (DN 32 (f)); Sean's PTFE 1.3 sheet is on his buy list, separate |

To buy: 15 lines (te_race_ball, te_bushing, te_jaw_coupling, te_planet_pin_in, te_planet_pin_out, te_sun_bushing_lower, te_sun_bushing_upper, te_thrust_washer, te_retainer_in, te_dowel_barrel, te_dowel_ring_pin, te_dowel_iris_flange, te_cross_pin, te_pinion.cross_pin, stock:te_stub_shaft). On hand: 12 lines.
