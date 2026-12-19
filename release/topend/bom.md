# Bill of materials, top end (Step 12.6.7)

Counts: built and bought parts from parts_cache/topend records (Basis record, MEASURED); fasteners and pins from params.yaml te_ keys (DERIVED). Qty is the build count; spares are separate (te_race.spares 8, bushings 2, fasteners 10 % over 6 per Sean's rule, ASSUMED). Stock column: on hand, Sean-allocated or to buy. Nothing is ordered here; the buy-list walk with the human is at 12.6.8.

Sean's stock allocation (bom_stock_allocation.md): the top end draws 0 of the 15688 mm of 30-6060 on hand; his 4 allocated members (C 1540, X 952, S 644, T 980) are untouched. Sean's on-hand bought rows are subtracted from a shared pool before a top-end line is marked on hand (NEMA 17: DN 45).

## Built parts

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-01 | te_drill_flange | drill flange, 96T bevel teeth down, lower V race groove | 1 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-02 | te_iris_bevel | iris bevel, 96T teeth up, upper V race groove, dowel ledge | 1 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-03 | te_iris_flange | iris flange disc and hub, hex pocket 16 A/F | 1 | 0 | print | made | PLA | record | PLA print |
| TB-05 | te_pinion_drill | drill pinion 16T m 3.5 | 3 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-06 | te_pinion_iris | iris pinion 16T m 3.5 | 3 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-07 | te_stub_shaft | stub shaft x 93.11: 3 drill D12 with D3 cross hole, flat 1.0; 3 iris D8 case-hardened chrome, ground flat 0.67, no cross hole (Quinn 2026-12-13) | 6 | 0 | cut | made | steel | record | cut from drill: ground steel rod D12 (2 x 300 bought); iris: D8 case-hardened chrome rod (on hand) |
| TB-10 | te_support_box | support box with bushing tubes and NEMA 23 / NEMA 17 mounts | 3 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-11 | te_backcap | one-piece back cap: cup, floor and barrel skirt, printed M6 threads (12.6.6a B2; was te_backcap_cup + te_backcap_plate) | 1 | 0 | print | made | PLA | record | PLA print |
| TB-12 | te_psru_housing | PSRU housing, input and output 100T ring gears in one print (12.6.6a B1; was te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in) | 1 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-13 | te_planet_in | input planet 20T helical | 5 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-14 | te_planet_out | output planet 40T helical | 3 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-15 | te_spider_in | input spider D192 x 12, cone seat for the sun | 1 | 0 | print | made | PLA | record | PLA print |
| TB-16 | te_spider_out | output spider D168 x 12 with 3 posts D16, rim r 92, spigot into the inner barrel (12.6.6a C2) | 1 | 0 | print | made | PLA | record | PLA print |
| TB-17 | te_carrier_out_top | output carrier top ring r 30 to 92 | 1 | 0 | print | made | PLA | record | PLA print |
| TB-18 | te_sun_shaft | sun shaft with input sun 60T and output sun 20T, hex socket 16 A/F | 1 | 0 | print | made | CF-PC | record | CF-PC print |
| TB-21 | te_rod | iris rod hex 16 A/F x 81.24, D3 cross hole | 1 | 0 | cut | made | aluminium | record | cut from aluminium hex bar 16 A/F |
| TB-23 | te_thrust_washer | PTFE planet thrust washers 1.0 cut from sheet: output planets D40/20 x 3 and D28/20 x 3, input planets D30/16 x 5 and D22/16 x 5 (sun washer deleted, cone seat) | 16 | 0 | cut | made | PTFE | record | cut from PTFE sheet on hand |
| TB-24 | te_ptfe_washer | PTFE thrust washers: aft and bottom 2.0, sun upper 1.0 | 3 | 0 | cut | made | PTFE | record | cut from PTFE sheet 2.0 and 1.0 |
| TB-25 | te_retainer_in | input planet retainer D22 x 2, centre hole D4.5 | 5 | 0 | cut | made | steel | record | cut from steel plate 2.0 |

## Bought parts

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-04 | te_race_ball | steel ball 12.7 (1/2 in), grade G25 (ball 12.7 G25) | 74 | 8 | on hand | on hand | steel | record | Quinn's 100 steel balls 12.7 on hand (Amazon, Quinn 2026-12-13): 74 in the race + 8 spares = 82 used, 18 left |
| TB-08 | te_bushing | flanged sintered bronze bushings: 6 drill uxcell 12 x 16 x 15 (flange 22 x 1.5 ASSUMED); 6 iris 8 x 10 x 12 on hand (flange 14 x 1.5 ASSUMED) (drill: uxcell flanged sintered bronze 12 x 16 x 15 (cart); iris: flanged sintered bronze 8 x 10 x 12 (on hand)) | 12 | 2 | buy | to buy | bronze | record | drill 6 + 2 spares uxcell 12 x 16 x 15 in Quinn's cart; iris 6 x 8 x 10 x 12 on hand (Quinn 2026-12-13) |
| TB-09 | te_jaw_coupling | shaft couplings: 3 drill Sinoblu flexible D25 x L30, bores 12-to-8 (NEMA 23 shaft D8, bought 2026-12-19); 3 iris 5-to-8 flexible D19 x L25 ASSUMED (NEMA 17, on hand) (drill: Sinoblu 8-to-12 flexible coupling D25 x L30 (bought); iris: 5-to-8 flexible coupler (on hand)) | 6 | 0 | buy | to buy | aluminium | record | drill 3 uxcell flexible D25 x L30 in Quinn's cart (12-to-6, NEMA 23 shaft D6); iris 3 x 5-to-8 on hand |
| TB-19 | te_planet_pin_in | input planet pin ISO 2338 m6 D16 x 40, tapped M4 x 10 (ISO 2338 D16 m6 x 40) | 5 | 0 | buy | to buy | steel | record | buy-list walk at 12.6.8; nothing ordered before it |
| TB-20 | te_planet_pin_out | output planet pin ISO 8734 D20 m6 x 45 (ISO 8734 D20 m6 x 45) | 3 | 0 | buy | to buy | steel | record | buy-list walk at 12.6.8; nothing ordered before it |
| TB-22 | te_sun_bushing_upper | sun shaft upper bushing, SpinCo SAE 841 flanged 1 x 1-1/4 x 1 in, sleeve cut to 11.8 overall (Quinn, hacksaw + file), in the input spider D31.85 bore and top recess (te_sun.bushing_upper) (SpinCo SAE 841 flanged sintered bronze 1 x 1-1/4 x 1 in (2-pack)) | 1 | 0 | buy | to buy | sintered bronze | record | buy-list walk at 12.6.8; nothing ordered before it |
| TB-26 | te_dowel_iris_flange | dowel D4 x 12, iris flange to iris bevel (ISO 8734 D4 x 12) | 6 | 0 | buy | to buy | steel | record | buy-list walk at 12.6.8; nothing ordered before it |
| TB-27 | te_cross_pin | rod cross pin D3 x 28 (ISO 8734 D3 x 28) | 4 | 0 | buy | to buy | steel | record | buy-list walk at 12.6.8; nothing ordered before it |

## Proxies

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-28 | te_motor_envelope | motors: 3 NEMA 23 (drill), 3 NEMA 17 (iris); proxy carries bodies, keep-outs, lead box | 6 | 0 | on hand | on hand | none | record | NEMA 17 x 3: on hand (6 on hand per DN 45, Sean's liftmotor takes 3, 3 left); NEMA 23 x 3: on hand (Detail 12.6 part list: on hand / found) |
| TB-29 | te_fastener_heads | fastener head proxy; counts by size in the Fasteners table | 104 | 0 | on hand | on hand | none | record | M3 to M6 screws and nuts on hand (DN 32 (h)); Sean's fastener rows are his own count |

## Fasteners and pins

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-30 | te_fast | M6 x 25 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.box_bolt_l | box to ring, 4 per lobe, from under the lobe into pad nuts; DN 32 (h) |
| TB-31 | te_fast | M6 x 16 button head ISO 7380 | 12 | 2 | on hand | on hand | steel | te_flange.joint | drill flange skirt to back cap wall, radial at z_F -14, theta 15 + 30n, into printed threads; DN 32 (h) |
| TB-32 | te_fast | M6 x 16 button head ISO 7380 | 12 | 2 | on hand | on hand | steel | te_backcap.c1 | back cap skirt to outer barrel (C1), radial at z_F -207.93, through the barrel wall into printed threads; DN 32 (h) |
| TB-33 | te_fast | M6 x 16 button head ISO 7380 | 6 | 0 | on hand | on hand | steel | te_psru.housing_screw | back cap wall to PSRU housing, radial at z_F -64.9, theta 0 + 60n, into printed threads; DN 32 (h) |
| TB-34 | te_fast | M6 x 12 button head ISO 7380 | 6 | 0 | on hand | on hand | steel | te_psru.spigot_screw | inner barrel to output spider spigot (C2), radial at z_F -124, theta 30 + 60n, through the floor access ports; DN 32 (h) |
| TB-35 | te_fast | M6 hex nut ISO 4032 | 12 | 2 | on hand | on hand | steel | ring.support_box_holes | box pad pockets, 4 per lobe; DN 32 (h) |
| TB-36 | te_fast | M5 x 45 countersunk ISO 10642 | 3 | 0 | on hand | on hand | steel | te_fast.carrier_screw_l | carrier top ring to spider posts; DN 32 (h) |
| TB-37 | te_fast | M5 hex nut ISO 4032 | 15 | 2 | on hand | on hand | steel | te_psru.carrier_nut_pocket | spider post pockets 3, NEMA 23 mounts 12; DN 32 (h) |
| TB-38 | te_fast | M4 x 10 ISO 4762 | 5 | 0 | on hand | on hand | steel | te_fast.retainer_in_screw_l | input planet retainers into the tapped pin ends; DN 32 (h) |
| TB-39 | te_fast | M5 x 20 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.n23_screw | NEMA 23 to box mount, with nut (ASSUMED length); DN 32 (h) |
| TB-40 | te_fast | M3 x 10 ISO 4762 | 12 | 2 | on hand | on hand | steel | te_fast.n17_screw | NEMA 17 to box mount, into the motor flange (ASSUMED length); DN 32 (h) |
| TB-41 | te_fast | M5 x 50 ISO 4762 | 1 | 0 | on hand | on hand | steel | te_sun.tie_screw | sun +Z tie: up through the output spider counterbore and throat into the sun shaft; DN 32 (h) |
| TB-42 | te_fast | M5 nylon-insert nut DIN 985 | 1 | 0 | on hand | on hand | steel | te_sun.tie_nut | sun shaft waist side pocket, locks the tie screw to the sun; DN 32 (h) |
| TB-43 | te_pinion.cross_pin | dowel D3 x 28 ISO 8734 | 3 | 0 | buy | to buy | steel | te_pinion.cross_pin_l | drill pinion to D12 stub shaft, axial location pin (iris D8 hardened stubs: flat only, no pin; Quinn 2026-12-13); buy-list walk at 12.6.8 |

## Stock

| Id | Cache part | Item | Qty | Spares | Route | Stock | Material | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|
| TB-44 | stock:te_stub_shaft | drill: ground steel rod D12 (2 x 300 bought); iris: D8 case-hardened chrome rod (on hand) | 1 | 0 | buy | to buy | steel | DECLARED | 577 mm (6 x (93.11 + kerf 3), kerf ASSUMED); drill: 3 x 93.11 from one of the 2 x 300 D12 chrome rods in Quinn's cart (279.33 + 2 kerfs); iris: 3 x 93.11 from Quinn's on-hand D8 case-hardened chrome rod |
| TB-45 | stock:te_rod | aluminium hex bar 16 A/F | 1 | 0 | on hand | on hand | aluminium | DECLARED | 84 mm (1 x (81.24 + kerf 3), kerf ASSUMED); hex 16 A/F on hand (DN 32 (e)); not on Sean's lists |
| TB-46 | stock:te_ptfe_washer | PTFE sheet 2.0 and 1.0 | 1 | 0 | on hand | on hand | PTFE | DECLARED | sheet 2.0 and 1.0 (1.0 sheet thickness not on file, te_sun.thrust_washer_upper), discs: aft D60 x D20.5 x 2; bottom D184 x D162 x 2; sun upper D40 x D25.5 x 1; tie screw D12 x D5.5 x 1 (te_sun.tie_ptfe); PTFE on hand (DN 32 (f)); Sean's PTFE 1.3 sheet is on his buy list, separate |
| TB-47 | stock:te_retainer_in | steel plate 2.0 | 1 | 0 | buy | to buy | steel | DECLARED | plate 2, 5 discs D22, centre hole D4.5 (te_psru.retainer_in; 2 mm steel plate if none on hand); buy-list walk at 12.6.8; nothing ordered before it |

To buy: 10 lines (te_bushing, te_jaw_coupling, te_planet_pin_in, te_planet_pin_out, te_sun_bushing_upper, te_dowel_iris_flange, te_cross_pin, te_pinion.cross_pin, stock:te_stub_shaft, stock:te_retainer_in). On hand: 18 lines.
