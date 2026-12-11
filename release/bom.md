# Bill of materials (Step 8.7.2)

Counts: built parts from parts_cache/step8 (MEASURED); fasteners counted from the head proxies in results/probes/step8_parts.json and from params.yaml callouts (DERIVED); lengths not in params are ASSUMED and marked, each with a row in the Open items table. Spares on fasteners 10 % (ASSUMED), rails 0 and HGH15CA blocks 2 as ruled.
Status on every Bought row: owned (in the shop now), ordered (paid, not yet arrived), buy (not yet ordered) or user's (the load cells). Basis: DECLARED (set by a standard or a ruling), DERIVED (worked out from the model) or ASSUMED (a working value, named in the Open items table).

## Built parts

| Part | Cache part | Class | Qty | Stock or SKU | Note | Why not printed |
|---|---|---|---|---|---|---|
| anchor_block | anchor_block | machined | 3 | 6061 flat 50 x 25 | blank = envelope 56 x 42 x 23 plus saw kerf (ASSUMED rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | carries the lift screw stall-up force of 402.61 N through its bearing seat; a printed seat fails |
| anchor_cover | anchor_block | machined | 3 | 6061 flat 50 x 8 | cover 56 x 42 x 7, blank cut 59 long | holds the bearing seat of the anchor block closed under the same 402.61 N |
| bottom_bracket | bottom_bracket | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 11.1 h planned | n.a. (printed) |
| cleat_block | cleat_block | sawn-drilled | 3 | S235 flat 110 x 35 | cut 42 long from the bar, mill to 110 x 42 x 32.5; keeper hole and pocket 20.2 x 17.5 | bolted through the column wall, carries the arm load of 1832.41 N |
| collet | collet | printed | 7 | CF-PC (Prusament PC Blend Carbon Fiber) | 64.1 h planned | n.a. (printed) |
| column | column | whole-8020 | 3 | 30-6060 on hand, 1540 whole | no cut (ruling 17) | n.a. (30-6060 stock on hand) |
| descent_arm | descent_arm | machined | 3 | S235 flat 70 x 20 | PLATE 20 only (DN 63 (l)): blank = outline envelope 156 x 66 x 20 plus saw kerf; mill the outline and the tongue; 3 D6.6 holes (keeper, 2 post bolts); the post is a separate part | the load at the pad, 1832.41 N, fails a printed arm |
| descent_pad | descent_pad | sawn-drilled | 3 | S235 flat 40 x 12 | 40 x 15 x 12; 2 x D6.6 with D11 x 6.5 counterbore | the ring lands on it at the rated load at every capture; it is the wear face |
| descent_post | descent_post | sawn-drilled | 3 | S235 flat 40 x 15 | 40 x 15 x 96.86 (descent.post_stock): saw 99 from the bar, face both ends square to 96.86 on the mill; 2 x D5.0 tap 14 deep in the bottom, 2 x D5.0 tap 12 deep in the top | carries the pad load as a tip moment of 29.92 N m on tapped threads |
| drill_ring | drill_ring | plate-jigsaw | 1 | 6061-T6 plate 12 x 500 x 500 | annular plate cut with a jigsaw and drill press (Sean 2026-12-09) | carries the drill and the stall-up force of 402.61 N per screw on tapped threads; the diameter is over the 300 mm bed |
| foot_saddle | foot_saddle | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 66.3 h planned | n.a. (printed) |
| holder | holder | printed | 1 | CF-PC (Prusament PC Blend Carbon Fiber) | 17.4 h planned | n.a. (printed) |
| jackscrew | jackscrew | turned-bar | 3 | Tr14x3 RH bar, 1000 mm lengths | bar bought plain, cut to 841.72, ends turned in the shop on the lathe (D8 x 11, D10 x 30) | thread and bearing journals; the bar is bought plain and only its ends are turned |
| liftmotor | liftmotor | bought | 3 | StepperOnline 17HS19-2004S1 (NEMA 17) | on hand (DN 45) | n.a. (bought) |
| link_pipe | link_pipe | bought | 6 | 3/4 in Sch 40 PVC, ASTM D1785, cut 722.0 | on hand; hacksaw cut | n.a. (bought) |
| link_socket | link_socket | printed | 6 | CF-PC (Prusament PC Blend Carbon Fiber) | 18.7 h planned | n.a. (printed) |
| loadcell_box | loadcell_box | bought | 1 | enclosure 80 x 50 x 40 with M20 gland and D16 lamp | 4 wood screws to the plywood | n.a. (bought) |
| loadcell_carrier | loadcell_carrier | machined | 3 | S235 flat 60 x 50 | blank = envelope 82 x 59 x 48 plus saw kerf (ASSUMED rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | carries one third of the 1832.41 N through the load cell; a printed carrier fails |
| loadcell_seat | loadcell_seat | machined | 3 | S235 flat 80 x 35 | blank = envelope 90 x 75 x 32 plus saw kerf (ASSUMED rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | carries one third of the 1832.41 N through the load cell; a printed seat fails |
| rail | rail | bought | 6 | HIWIN HGR15, 1200 mm, uncut | ruling 4 | n.a. (bought) |
| roller_carrier | roller_carrier | machined | 3 | S235 flat 30 x 12 | blank = envelope 56 x 28 x 11 plus saw kerf (ASSUMED rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | the track roller stud bearing fails in a printed part |
| stabilizer_ring | stabilizer_ring | plate-jigsaw | 1 | 6061-T6 plate 20 x 340 x 340 | annular plate cut with a jigsaw and drill press (Sean 2026-12-09) | carries the track roller studs and the link pipes; the diameter is over the 300 mm bed |
| stand_receiver | stand_receiver | printed | 1 | CF-PC (Prusament PC Blend Carbon Fiber) | 25.5 h planned | n.a. (printed) |
| t_crossbar | t_crossbar | whole-8020 | 1 | 30-6060 on hand, 952 whole | no cut (ruling 17) | n.a. (30-6060 stock on hand) |
| t_joint | t_joint | bought | 2 | 80/20 8020-14089 corner bracket (DECLARED, Sean 2026-12-09) | 16 M6 T-nuts | n.a. (bought) |
| t_stem | t_stem | whole-8020 | 1 | 30-6060 on hand, 644 whole | no cut (ruling 17) | n.a. (30-6060 stock on hand) |
| tie_segment | tie_segment | printed | 9 | CF-PC (Prusament PC Blend Carbon Fiber) | 28.3 h planned | n.a. (printed) |
| top_bracket | top_bracket | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 10.9 h planned | n.a. (printed) |
| top_guide | top_guide | machined | 3 | 6061 flat 60 x 50 | blank = envelope 101 x 51 x 47 plus saw kerf (ASSUMED rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | takes the stall-up force of 402.61 N at the nut stop face; a printed guide fails |
| tower | tower | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 41.7 h planned | n.a. (printed) |
| washer | washer | sheet | 1 | PTFE sheet 1.3 mm, 180 x 180 | cut OD 172.1, bore from the probe; knife or circle cutter | PTFE sheet; the printer prints CF-PC only |
| wingnut | wingnut | printed | 1 | CF-PC (Prusament PC Blend Carbon Fiber) | 13.0 h planned | n.a. (printed) |

Pieces 96; printed 37; shop-made (printed + sawn, drilled, machined, plate, turned, sheet) 73. Printed share by part count: 37 of 73 shop-made pieces = 50.7 %; 37 of 96 all pieces = 38.5 %.

## Bought

| Item | SKU or standard | Qty | Spares | Owned | Status | Buy | Basis | Note |
|---|---|---|---|---|---|---|---|---|
| Linear rail | HIWIN HGR15, 1200 mm, uncut | 6 | 0 | 6 owned (4 kit + 2 ordered 2026-12-08) | owned (2 of the 6 ordered 2026-12-08) | 0 | DECLARED | two per column on the inboard face; no cut, no spare (ruling 4) |
| Linear block | HIWIN HGH15CA | 6 | 2 | 8 owned (4 kit blocks x 2 kits) | owned | 0 | DECLARED | one per carriage, 6 used, 2 kit blocks spare, none bought (ruling 6) |
| Lift motor | StepperOnline 17HS19-2004S1, NEMA 17 | 3 | 0 | on hand (at least 6 NEMA 17) | owned | 0 | DECLARED | liftmotor.model |
| Step-stick driver | step-stick motor driver, Vref 0.75 V (Sean's own; model named at the bench) | 3 | 0 | on hand | owned | 0 | user's, ASSUMED model (OI-5) | one per lift motor; the drivers are not bought |
| Power supply | 24 V DC supply sized for 3 x 2.0 A = 6.0 A | 1 | 0 | buy | buy | 1 | DECLARED | feeds the three drivers through the isolator |
| Isolator | 2-pole DC isolator rated for 24 V DC and at least 6.0 A, with a lockout hasp | 1 | 0 | buy | buy | 1 | DECLARED, padlock open (OI-4) | cuts both supply poles; the lockout tag hangs on the hasp |
| Lockout tag | lockout tag for the isolator hasp | 1 | 0 | buy | buy | 1 | DECLARED | hung on the isolator hasp while the drivers are locked out |
| Lift nut | Dold Mechatronik EBFM14x3 item 25465 RH, gunmetal flange nut DIN 103 | 3 | 0 | buy | buy | 3 | DECLARED | jackscrew.nut_model; grease KP2K-30 |
| Lead screw bar | Tr14x3 RH, 1000 mm lengths | 3 | 0 | buy | buy | 3 | DECLARED | bar bought plain, ends turned in the shop; cut to 841.72 (jackscrew.bar_length) |
| Track roller | Schaeffler KRE32-PP-A, stud M12x1.5, collar de 15 | 3 | 0 | buy | buy | 3 | DECLARED | stabilizer.stud_d; M12x1.5 nut 22 N m comes with the roller |
| Corner bracket | 80/20 8020-14089 | 2 | 0 | buy | buy | 2 | DECLARED | base.t_joint (Sean 2026-12-09); 8 holes, 57 mm legs |
| Roll-in T-nut | PZRT 3030 M6 spring-ball, 12-pack | 108 | 12 | buy 10 packs | buy | 10 packs of 12 | DECLARED, fit by use | see Fasteners for the split |
| PVC pipe | 3/4 in Sch 40, ASTM D1785, OD 26.67 wall 2.87 | 6 | 0 | on hand | owned | 0 | DECLARED | 6 cuts of 722.0 = 4332 mm |
| Load cell | beam cell, user's (cells, electronics and signal processing are the user's, DN 48) | 3 | 0 | 3 owned (the user's) | user's | 0 | user's | one under each anchor; fillers if running without cells |
| Cell box | enclosure 80 x 50 x 40, M20 gland, D16 enable lamp | 1 | 0 | buy | buy | 1 | DECLARED | loadcell.box, loadcell.cable_entry (3 cell leads + 1 supply lead); the lamp is wired at assembly step 23 |
| Anchor and guide bearings | ID 10 x OD 26 deep groove or angular contact (D26 seats in anchor_block and top_guide) | 9 | 0 | buy | buy | 9 | ASSUMED (OI-1) | 2 per anchor + 1 per guide, from the D20 / D26 / D18 bores |
| Shaft coupling | 5 mm to 8 mm flexible, 20 long | 3 | 0 | buy | buy | 3 | ASSUMED (OI-2) | liftmotor.coupling_length |
| Jackscrew locknut | M10 x 0.75 | 3 | 0 | buy | buy | 3 | DECLARED | Designer P-4 |
| Home switch | microswitch, 2 x M2.5 | 3 | 0 | buy | buy | 3 | ASSUMED (OI-3) | Quinn's switch; top_guide.switch_tab |
| Grease | KP2K-30 (DIN 51502, NLGI 2 EP) | 1 | 0 | buy | buy | 1 | DECLARED | jackscrew.lube_rule |
| Steel shim set | steel shim stock 0.1, 0.2 and 0.5 mm | 1 | 0 | buy | buy | 1 | DECLARED | descent.shim_set; goes under the three descent pads, set coplanar to 0.05 mm |
| Filament | Prusament PC Blend Carbon Fiber, 800 g spool | 10 | 1 | buy | buy | 11 | DERIVED | 7.4 kg from the print plan; 10 spools = 8.0 kg, one more for reprints |

## Stock to buy

| Stock | Size | Qty | Feeds | Note |
|---|---|---|---|---|
| S235 flat 110 x 35 | 200 mm | 1 | cleat_block | 3 cuts of 42 + kerf |
| S235 flat 70 x 20 | 500 mm | 1 | descent_arm | 3 plate blanks of 160 + kerf |
| S235 flat 40 x 15 | 320 mm | 1 | descent_post | 3 posts, cut 99 + kerf, faced to 96.86 |
| S235 flat 40 x 12 | 100 mm | 1 | descent_pad | 3 cuts of 15 |
| S235 flat 80 x 35 | 300 mm | 1 | loadcell_seat | 3 cuts of 93 |
| S235 flat 60 x 50 | 300 mm | 1 | loadcell_carrier | 3 cuts of 85 |
| S235 flat 30 x 12 | 200 mm | 1 | roller_carrier | 3 cuts of 59 |
| 6061 flat 50 x 25 | 200 mm | 1 | anchor_block | 3 cuts of 59 |
| 6061 flat 50 x 8 | 200 mm | 1 | anchor_cover | 3 cuts of 59 |
| 6061 flat 60 x 50 | 350 mm | 1 | top_guide | 3 cuts of 104 |
| S235 flat 25 x 3 | 1000 mm | 1 | spreader strips | 3 x 110 (cleat), 3 x 90 (seat clamp), 3 x 110 (ring-top washer plates) |
| S235 flat 40 x 3 | 300 mm | 1 | washer plates | 6 plates 40 x 40 x 3 under the block bolts |
| S235 flat 60 x 2 | 1700 mm | 1 | floor strips | 952 and 644 under the bars (base.floor_strip) |
| 6061-T6 plate 12 x 500 x 500 | 1 sheet | 1 | drill_ring | ring bbox 493.8 x 492 |
| 6061-T6 plate 20 x 340 x 340 | 1 sheet | 1 | stabilizer_ring | ring OD 330 |
| PTFE sheet 1.3 | 180 x 180 | 1 | washer |  |
| Tr14x3 RH bar | 3 x 1000 mm | 3 | jackscrew | bar bought plain |
| M8 threaded rod | 2000 mm | 1 | tower rods | 6 cuts of 300 |
| Plywood 3/4 in (19.05) | 914.4 x 914.4 | 1 | plywood base | 3 ft x 3 ft panel; trim if bought larger |

Blank sizes follow the rule: smallest standard flat bar over the two smaller dimensions, cut = longest dimension + 3 mm (ASSUMED, OI-6).

## Fasteners and inserts

| Item | Standard | Qty | Spares | Where | Basis |
|---|---|---|---|---|---|
| M8 x 110 socket head cap screw 10.9 | ISO 4762 | 12 | 2 | cleat block to column, 4 per column | 12 head proxies (step8_heads.py); length descent.cleat_bolts, 6.1 mm past the nut DERIVED |
| M8 hex nut | ISO 4032 | 12 | 2 | cleat nuts on the far flank | 12 nut proxies |
| M8 washer D16 x 1.6 | ISO 7089 | 12 | 2 | under each cleat nut | one per bolt |
| M8 x 80 socket head cap screw 8.8 | ISO 4762 | 6 | 0 | load-cell seat clamp, 2 per column, snug 2 N m | loadcell.clamp_strip text; 6 head proxies |
| M8 washer 24 x 2 (fender) | ISO 7093-1 | 6 | 0 | under the seat clamp heads on the strip | ASSUMED thickness 2.5 in params, standard 2 (OI-8) |
| M6 x 100 socket head cap screw | ISO 4762 | 3 | 0 | keeper through the arm tongue into the cleat block | descent.cleat_block (Designer FIX 3) |
| M6 x 16 socket head cap screw | ISO 4762 | 6 | 0 | descent pad to arm post, 2 per pad | descent.pad_bolts, 6 head proxies |
| M6 x 30 socket head cap screw 8.8 | ISO 4762 | 6 | 0 | arm post to arm plate, 2 per post from under the plate into the post bottom taps (10 engaged in the 14 deep tap) | descent.post_bolts, 6 head proxies |
| M6 x 55 socket head cap screw | ISO 4762 | 12 | 2 | top guide cap to tower inserts, 4 per column | tower.cap_bolts |
| M6 x 25 socket head cap screw | ISO 4762 | 6 | 0 | tower skirt to roll-in T-nuts, 2 per tower | tower.skirt_bolts |
| M6 x 22 socket head cap screw | ISO 4762 | 44 | 5 | foot saddles 36, stand flange 8 | base.t_foot_bolts 12 per saddle; base.stand_node_bolts 8 |
| M6 x 25 socket head cap screw | ISO 4762 | 42 | 5 | plywood to bottom-slot T-nuts from below | base.plywood_bolts 42 |
| M6 x 16 socket head cap screw | ISO 4762 | 16 | 2 | t_joint brackets, 8 holes each | hardware.tnuts_per_bracket 8, 2 brackets |
| M6 fender washer 18 OD | ISO 7093-1 class | 86 | 9 | under saddle (36) and plywood (42) and stand (8) heads | one per bolt |
| M6 roll-in T-nut, spring ball | PZRT 3030 M6 | 108 | 11 | 36 saddle + 42 plywood + 8 stand + 16 t_joint + 6 tower skirt | DERIVED sum; T-nuts go in before any part covers a slot |
| M4 drop-in T-nut, 30 series | M4 drop-in (DECLARED as a purchase, guide.rail_bolt_end) | 96 | 10 | rails: 16 per rail on the column face | 6 rails x 16 holes over the column, DERIVED |
| M4 x 16 socket head cap screw | ISO 4762 / DIN 7984 | 144 | 15 | rails 96 + 24 into tower inserts, block flanges 24 | guide.rail_bolt_end, guide.block_bolt_hole; tower insert depth ASSUMED (OI-9) |
| M4 x 20 socket head cap screw | ISO 4762 | 12 | 2 | load-cell carrier to anchor flank, 4 per column | ASSUMED length: wall 12 + 8 thread (OI-10) |
| M4 x 12 socket head cap screw | ISO 4762 | 12 | 2 | anchor cover, 4 per column | ASSUMED length (OI-11) |
| 5 x 12 shoulder screw, M4 thread | ISO 7379 | 9 | 1 | Dold nut flange to drill ring, 3 per column | ring.nut_screw_pcd 38; 9 head proxies; shoulder length ASSUMED from nut_flange_thickness 12 (OI-12) |
| M3 x 36 standoff | DIN 7984 class, female-female | 12 | 2 | motor face to anchor underside, 4 per column | liftmotor.coupling_length 36 |
| M3 x 8 socket head cap screw | ISO 4762 | 24 | 3 | standoff ends, motor and anchor side | ASSUMED length (OI-13) |
| M2.5 x 8 screw | ISO 4762 | 6 | 0 | home switch on the top guide, 2 per column | top_guide.switch_tab; tapped D2.1 |
| M5 x 20 socket head cap screw | ISO 4762 | 12 | 2 | tie arc laps, 6 laps (nut under lower tongue) and 6 tower wing tongues | frame_upper.tie_lap; probe 18 x D5.5 + 6 x D6.4 |
| M5 hex nut | ISO 4032 | 6 | 0 | tie arc laps | one per lap |
| M5 x 20 socket head cap screw | ISO 4762 | 12 | 2 | PVC socket to drill ring, 4 per socket | link.socket_bolts; 12 of 24 head proxies; length ring 12 + insert 8 ASSUMED (OI-14) |
| M5 x 30 socket head cap screw | ISO 4762 | 12 | 2 | PVC socket to stabilizer ring, 4 per socket | ring 20 + insert 8 ASSUMED (OI-15) |
| M5 x 25 socket head cap screw | ISO 4762 | 12 | 2 | top bracket feet to drill ring, 4 per column, on washer plates | top_bracket.form; 12 head proxies; length ASSUMED (OI-16) |
| M5 x 30 socket head cap screw | ISO 4762 | 18 | 2 | bottom bracket arm to stabilizer ring from below, 6 per column | 18 head proxies; length ASSUMED (OI-17) |
| M5 x 50 screw with nylock nut | ISO 4762 + ISO 10511 | 12 | 2 | PVC cross pins, 1 per pipe end | link.form: M5 cross pin per pipe; length ASSUMED (pipe 26.67 + 2 socket walls) (OI-18) |
| M8 threaded rod x 300 | DIN 975 | 6 | 0 | tower tie-down rods, 2 per tower, M8 tapped 20 deep in the column cell bores | tower.rod |
| M8 nut + washer | ISO 4032 / ISO 7089 | 6 | 0 | rod nuts in the D16 pockets | one per rod |
| M6 bolt, length to suit the cell | ISO 4762 | 12 | 2 | load cell to seat 6 and carrier 6 | ASSUMED: cell on hand is the user's (DN 48); length fixed at the bench (OI-19) |
| M6 x 16 screw (holder to stand) | ISO 4762 | 4 | 0 | holder 4 x D5.0 tapped | ASSUMED (OI-20) |
| M4 heat-set insert | brass, D5.6 bore | 24 | 3 | tower rail inserts, 8 per tower | probe: 24 x D5.6 |
| M5 heat-set insert | brass, D6.4 bore | 60 | 6 | tower 6, link sockets 24, top bracket 12, bottom bracket 18 | probe: 60 x D6.4 |
| M6 heat-set insert | brass, D8.0 bore | 12 | 2 | tower cap, 4 per tower | probe: 12 x D8.0 |
| wood screw #6 x 3/4 | ASME B18.6.1 | 4 | 0 | load-cell box to the plywood | loadcell_box make |

Spares are 10 % of any count above 6 (ASSUMED, OI-7).

## Open items

Every ASSUMED value above, with what closes it.

| Open item | Value | Where | What closes it | When |
|---|---|---|---|---|
| OI-1 | Anchor and guide bearing bore and seat sizes (ID 10 x OD 26) | Bought: Anchor and guide bearings | Confirm the bearing size against the top-end release's lift-stack note before ordering | before the bearings are ordered |
| OI-2 | Shaft coupling bore sizes (motor shaft 5 mm, screw end D8) | Bought: Shaft coupling | Measure the motor shaft in hand and the turned screw end; order the coupling bores to match | before the couplings are ordered |
| OI-3 | Home switch: owned or bought | Bought: Home switch | Sean states whether switches are in the shop; buy 3 if not | before the order is placed |
| OI-4 | Padlock for the isolator hasp | Bought: 2-pole DC isolator | Sean states whether a padlock is owned; the hasp takes the padlock and the tag hangs on the hasp | before the order is placed |
| OI-5 | Step-stick driver model and Vref setting | Bought: step-stick drivers | Name the driver model at the bench and set Vref 0.75 V with a meter before the first powered check | assembly step 23 |
| OI-6 | Blank sizes in Stock to buy | Stock to buy | Check each blank against the supplier's bar sizes (rule: smallest standard flat bar over the two smaller dimensions, cut = longest dimension + 3 mm) | before the stock is ordered |
| OI-7 | Fastener spares of 10 % | Fasteners and inserts | Confirm the spares count when the packs are chosen | when the fasteners are ordered |
| OI-8 | M8 washer 24 x 2 (fender) length or value | Fasteners: under the seat clamp heads on the strip | Measure the fender washer in hand (standard 2 mm; the model uses 2.5 mm) and confirm the seat clamp stack | at fit-up |
| OI-9 | M4 x 16 socket head cap screw length or value | Fasteners: rails 96 + 24 into tower inserts, block flanges 24 | Measure the tower insert depth after heat-setting and confirm the 16 mm screw leaves the thread engaged | at fit-up |
| OI-10 | M4 x 20 socket head cap screw length or value | Fasteners: load-cell carrier to anchor flank, 4 per column | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-11 | M4 x 12 socket head cap screw length or value | Fasteners: anchor cover, 4 per column | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-12 | 5 x 12 shoulder screw, M4 thread length or value | Fasteners: Dold nut flange to drill ring, 3 per column | Measure the Dold nut flange thickness in hand and confirm the shoulder length before ordering | at fit-up |
| OI-13 | M3 x 8 socket head cap screw length or value | Fasteners: standoff ends, motor and anchor side | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-14 | M5 x 20 socket head cap screw length or value | Fasteners: PVC socket to drill ring, 4 per socket | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-15 | M5 x 30 socket head cap screw length or value | Fasteners: PVC socket to stabilizer ring, 4 per socket | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-16 | M5 x 25 socket head cap screw length or value | Fasteners: top bracket feet to drill ring, 4 per column, on washer plates | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-17 | M5 x 30 socket head cap screw length or value | Fasteners: bottom bracket arm to stabilizer ring from below, 6 per column | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-18 | M5 x 50 screw with nylock nut length or value | Fasteners: PVC cross pins, 1 per pipe end | Measure the pipe end plus the two socket walls at the bench and buy the next standard length | at fit-up |
| OI-19 | M6 bolt, length to suit the cell length or value | Fasteners: load cell to seat 6 and carrier 6 | Cut the bolt to the load cell in hand at the bench (seat 6 and carrier 6) | at fit-up |
| OI-20 | M6 x 16 screw (holder to stand) length or value | Fasteners: holder 4 x D5.0 tapped | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
