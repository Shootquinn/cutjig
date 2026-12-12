# Bill of materials

This file lists every part the build uses: the parts made in the shop, the parts bought or already owned, the stock to buy and the fasteners.

## How to read the Basis column

Counts of built parts come from the model. Fastener counts come from the screw heads in the model and from the bolt callouts of the design. Lengths that the design does not give are working values, each with a row in the Open items table. Spares are 0 on rails and 2 on rail blocks (HGH15CA); fasteners follow the rule under Fasteners and inserts.

Status on every Bought row: owned (in the shop now), ordered (paid, not yet arrived), buy (not yet ordered) or user's (supplied by the user of the jig, such as the load cells). A row that is part owned and part ordered reads 'owned 4, ordered 2'. A row marked 'bought on the Bought row' in another table is the same purchase, not a second one. The Basis cell says where a value comes from:

- DECLARED: set by the design (a standard, a part number or a decision).
- DERIVED: worked out from the model.
- ASSUMED: a working value; confirm at the bench. Each one names its row in the Open items table.
- MEASURED: read from the model or a file when the table was written.
- user's: supplied by the user and not bought here.

## Built parts

Part and Cache part hold the model file name (output/step8/<name>.step); the anchor cover shares the anchor block's model file.

| Part | Cache part | Class | Qty | Stock or SKU | Note | Why not printed | Name |
|---|---|---|---|---|---|---|---|
| anchor_block | anchor_block | machined | 3 | 6061 flat 50 x 25 | blank = envelope 56 x 42 x 23 plus saw kerf (working rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | carries the lift screw stall force of 402.61 N through its bearing seat; a printed seat fails | anchor block |
| anchor_cover | anchor_block | machined | 3 | 6061 flat 50 x 8 | cover 56 x 42 x 7, blank cut 59 long | holds the bearing seat of the anchor block closed under the same 402.61 N stall force | anchor cover |
| bottom_bracket | bottom_bracket | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 10.7 h planned | n.a. (printed) | bottom bracket |
| cleat_block | cleat_block | sawn-drilled | 3 | S235 flat 110 x 35 | cut 42 long from the bar, mill to 110 x 42 x 32.5; keeper hole and pocket 20.2 x 17.5 | bolted through the column wall, carries the arm load of 1832.41 N | cleat block |
| collet | collet | printed | 7 | CF-PC (Prusament PC Blend Carbon Fiber) | 64.1 h planned | n.a. (printed) | collet |
| column | column | whole-8020 | 3 | 30-6060 on hand, 1540 whole | no cut | n.a. (30-6060 stock on hand) | column |
| descent_arm | descent_arm | machined | 3 | S235 flat 70 x 20 | plate 20 only: blank = outline envelope 156 x 66 x 20 plus saw kerf; mill the outline and the tongue; 3 D6.6 holes (keeper, 2 post bolts); the post is a separate part | the load at the pad, 1832.41 N, fails a printed arm | arm |
| descent_pad | descent_pad | sawn-drilled | 3 | S235 flat 40 x 12 | 40 x 15 x 12; 2 x D6.6 with D11 x 6.5 counterbore | the ring lands on it at the rated load at every capture; it is the wear face | descent pad |
| descent_post | descent_post | sawn-drilled | 3 | S235 flat 40 x 15 | 40 x 15 x 96.86: saw 99 from the bar, face both ends square to 96.86 on the mill; 2 x D5.0 tap 14 deep in the bottom, 2 x D5.0 tap 12 deep in the top | carries the pad load as a tip moment of 29.92 N m on tapped threads | arm post |
| drill_ring | drill_ring | plate-jigsaw | 1 | 6061-T6 plate 12 x 500 x 500 | annular plate cut with a jigsaw and the drill press | carries the drill and the stall force of 402.61 N per screw on tapped threads; the diameter is over the 300 mm bed | drill ring |
| foot_saddle | foot_saddle | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 66.3 h planned | n.a. (printed) | foot saddle |
| holder | holder | printed | 1 | CF-PC (Prusament PC Blend Carbon Fiber) | 17.4 h planned | n.a. (printed) | holder |
| jackscrew | jackscrew | turned-bar | 3 | Tr14x3 RH bar, 1000 mm lengths | bar bought plain, cut to 841.72, ends turned in the shop on the lathe (8 mm diameter x 11 long, 10 mm diameter x 30 long) | carries the thread and the bearing journals | lead screw |
| liftmotor | liftmotor | bought | 3 | StepperOnline 17HS19-2004S1 (NEMA 17) | on hand | n.a. (bought) | lift motor |
| link_pipe | link_pipe | bought | 6 | 3/4 in Sch 40 PVC, ASTM D1785, cut 722.0 | on hand; hacksaw cut | n.a. (bought) | link pipe |
| link_socket | link_socket | printed | 6 | CF-PC (Prusament PC Blend Carbon Fiber) | 18.7 h planned | n.a. (printed) | link socket |
| loadcell_box | loadcell_box | bought | 1 | enclosure 80 x 50 x 40 with M20 gland and 16 mm lamp | 4 wood screws to the plywood | n.a. (bought) | cell box |
| loadcell_carrier | loadcell_carrier | machined | 3 | S235 flat 60 x 50 | blank = envelope 82 x 59 x 48 plus saw kerf (working rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | carries one third of the 1832.41 N through the load cell; a printed carrier fails | load-cell carrier |
| loadcell_seat | loadcell_seat | machined | 3 | S235 flat 80 x 35 | blank = envelope 90 x 75 x 32 plus saw kerf (working rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | carries one third of the 1832.41 N through the load cell; a printed seat fails | load-cell seat |
| rail | rail | bought | 6 | HIWIN HGR15, 1200 mm, uncut | two per column; no cut, no spare | n.a. (bought) | rail |
| roller_carrier | roller_carrier | machined | 3 | S235 flat 30 x 12 | blank = envelope 56 x 28 x 11 plus saw kerf (working rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | the track roller stud bearing fails in a printed part | roller carrier |
| saddle_bar | saddle_bar | printed | 2 | CF-PC (Prusament PC Blend Carbon Fiber) | 0.8 h planned | n.a. (printed) | saddle bar |
| stabilizer_ring | stabilizer_ring | plate-jigsaw | 1 | 6061-T6 plate 20 x 340 x 340 | annular plate cut with a jigsaw and the drill press | carries the track roller studs and the link pipes; the diameter is over the 300 mm bed | stabilizer ring |
| stand_receiver | stand_receiver | printed | 1 | CF-PC (Prusament PC Blend Carbon Fiber) | 25.4 h planned | n.a. (printed) | stand receiver |
| stand_saddle | stand_saddle | printed | 2 | CF-PC (Prusament PC Blend Carbon Fiber) | 5.3 h planned | n.a. (printed) | stand saddle half |
| t_crossbar | t_crossbar | whole-8020 | 1 | 30-6060 on hand, 952 whole | no cut | n.a. (30-6060 stock on hand) | crossbar |
| t_joint | t_joint | bought | 2 | 80/20 8020-14089 corner bracket | 16 M6 T-nuts | n.a. (bought) | corner bracket |
| t_stem | t_stem | whole-8020 | 1 | 30-6060 on hand, 644 whole | no cut | n.a. (30-6060 stock on hand) | stem |
| tie_segment | tie_segment | printed | 9 | CF-PC (Prusament PC Blend Carbon Fiber) | 24.0 h planned | n.a. (printed) | tie arc |
| top_bracket | top_bracket | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 10.9 h planned | n.a. (printed) | top bracket |
| top_guide | top_guide | machined | 3 | 6061 flat 60 x 50 | blank = envelope 101 x 51 x 47 plus saw kerf (working rule: smallest standard flat bar over the two smaller dims; see Open items, blank sizes) | takes the stall force of 402.61 N at the nut stop face; a printed guide fails | top guide |
| tower | tower | printed | 3 | CF-PC (Prusament PC Blend Carbon Fiber) | 41.7 h planned | n.a. (printed) | tower |
| washer | washer | sheet | 1 | PTFE sheet 1.3 mm, 180 x 180 | cut outer diameter 172.1, bore as in drilling_templates.md; knife or circle cutter | PTFE sheet; the printer prints CF-PC only | PTFE washer |
| wingnut | wingnut | printed | 1 | CF-PC (Prusament PC Blend Carbon Fiber) | 13.0 h planned | n.a. (printed) | wingnut |

Pieces 100; printed 41; shop-made (printed + sawn, drilled, machined, plate, turned, sheet) 77. Printed share by part count: 41 of 77 shop-made pieces = 53.2 %; 41 of 100 all pieces = 41.0 %.

## Bought

| Item | SKU or standard | Qty | Spares | Owned | Status | Buy | Basis | Note |
|---|---|---|---|---|---|---|---|---|
| Linear rail | HIWIN HGR15, 1200 mm, uncut | 6 | 0 | 6 owned (4 kit + 2 ordered 2026-12-08) | owned 4, ordered 2 (ordered 2026-12-08) | 0 | DECLARED | two per column on the inboard face; no cut, no spare |
| Rail block | HIWIN HGH15CA | 6 | 2 | 8 owned (4 kit blocks x 2 kits) | owned | 0 | DECLARED | one per carriage, 6 used, 2 spare, none bought |
| Lift motor | StepperOnline 17HS19-2004S1, NEMA 17 | 3 | 0 | on hand (at least 6 NEMA 17) | owned | 0 | DECLARED | one per column |
| Step-stick driver | step-stick motor driver, Vref 0.75 V (Sean's own; model named at the bench) | 3 | 0 | on hand | owned | 0 | user's, ASSUMED model (OI-3) | one per lift motor; screwed to the electrics board; the drivers are not bought |
| Step/direction controller | Sean's own STEP/DIR controller (not modelled; model named at the bench) | 1 | 0 | on hand | owned | 0 | user's, not modelled | sends STEP, DIR and EN to the three drivers and reads the three home switches; used in assembly steps 24 and 25 |
| Power supply | 24 V DC supply sized for 3 x 2.0 A = 6.0 A | 1 | 0 | buy | buy | 1 | DECLARED | feeds the three drivers through the isolator; screwed to the electrics board; Sean and Quinn choose it, not modelled |
| Isolator | 2-pole DC isolator rated for 24 V DC and at least 6.0 A, with a lockout hasp | 1 | 0 | buy | buy | 1 | DECLARED | cuts both supply poles; screwed to the electrics board; the padlock and the lockout tag hang on the hasp |
| Wire, cable and connectors | motor, home-switch, load-cell and 24 V wiring with connectors | 1 | 0 | on hand | owned | 0 | DECLARED (owned) | one set; wired at assembly step 23; not modelled |
| Padlock | padlock that fits the isolator hasp | 1 | 0 | on hand | owned | 0 | DECLARED (owned) | locks the isolator open while the drivers are locked out |
| Lockout tag | lockout tag for the isolator hasp | 1 | 0 | buy | buy | 1 | DECLARED | hung on the isolator hasp while the drivers are locked out |
| Lift nut | Dold Mechatronik EBFM14x3 item 25465 RH, gunmetal flange nut DIN 103 | 3 | 0 | buy | buy | 3 | DECLARED | lubricate with the KP2K-30 grease below |
| Lead screw bar | Tr14x3 RH, 1000 mm lengths | 3 | 0 | buy | buy | 3 | DECLARED | bar bought plain, cut to 841.72 mm, ends turned in the shop |
| Track roller | Schaeffler KRE32-PP-A, stud M12x1.5, collar de 15 | 3 | 0 | buy | buy | 3 | DECLARED | the M12x1.5 nut comes with the roller; tighten it to 22 N m |
| Ratchet strap or spring clamps | ordinary shop item | 3 | 0 | on hand | owned | 0 | DECLARED (owned) | hold each column plumb in its saddle until the tie ring is on (assembly step 12) |
| Corner bracket | 80/20 8020-14089 | 2 | 0 | buy | buy | 2 | DECLARED | 8 holes, 57 mm legs |
| Roll-in T-nut | PZRT 3030 M6 spring-ball, 12-pack | 106 | 14 | buy 10 packs | buy | 10 packs of 12 | DECLARED, fit by use | see Fasteners for the split |
| PVC pipe | 3/4 in Sch 40, ASTM D1785, OD 26.67 wall 2.87 | 6 | 0 | on hand | owned | 0 | DECLARED | 6 cuts of 722.0 = 4332 mm |
| Load cell | beam cell, user's (cells, electronics and signal processing are the user's) | 3 | 0 | 3 owned (the user's) | user's | 0 | user's | one under each anchor; fillers if running without cells |
| Cell box | enclosure 80 x 50 x 40, M20 gland, 16 mm enable lamp | 1 | 0 | buy | buy | 1 | DECLARED | 3 cell leads and 1 supply lead enter through the gland; the lamp is wired at assembly step 23; screwed to the plywood beside the electrics board |
| Anchor and guide bearings | ID 10 x OD 26 deep groove or angular contact (26 mm seats in the anchor block and top guide) | 9 | 0 | buy | buy | 9 | ASSUMED (OI-1) | 2 per anchor block and 1 per top guide, from the 20, 26 and 18 mm bores |
| Shaft coupling | 5 mm to 8 mm flexible, 20 long | 3 | 0 | buy | buy | 3 | ASSUMED (OI-2) | joins each lift motor shaft to its lead screw |
| Jackscrew locknut | M10 x 0.75 | 3 | 0 | buy | buy | 3 | DECLARED | one per lead screw |
| Home switch | microswitch, 2 x M2.5 | 3 | 0 | on hand | owned | 0 | DECLARED (owned) | mounts on the top guide with 2 M2.5 screws |
| Grease | KP2K-30 (DIN 51502, NLGI 2 EP) | 1 | 0 | buy | buy | 1 | DECLARED | for the lift nuts and lead screws |
| Steel shim set | steel shim stock 0.1, 0.2 and 0.5 mm | 1 | 0 | buy | buy | 1 | DECLARED | goes under the three descent pads, set coplanar to 0.05 mm |
| Filament | Prusament PC Blend Carbon Fiber, 800 g spool | 10 | 1 | buy | buy | 11 | DERIVED | 7.5 kg from the print plan; 10 spools = 8.0 kg, one more for reprints |

## Stock to buy

| Stock | Size | Qty | Feeds | Note |
|---|---|---|---|---|
| S235 flat 110 x 35 | 200 mm | 1 | cleat block | 3 cuts of 42 + kerf |
| S235 flat 70 x 20 | 500 mm | 1 | arm | 3 plate blanks of 160 + kerf |
| S235 flat 40 x 15 | 320 mm | 1 | arm post | 3 posts, cut 99 + kerf, faced to 96.86 |
| S235 flat 40 x 12 | 100 mm | 1 | descent pad | 3 cuts of 15 |
| S235 flat 80 x 35 | 300 mm | 1 | load-cell seat | 3 cuts of 93 |
| S235 flat 60 x 50 | 300 mm | 1 | load-cell carrier | 3 cuts of 85 |
| S235 flat 30 x 12 | 200 mm | 1 | roller carrier | 3 cuts of 59 |
| 6061 flat 50 x 25 | 200 mm | 1 | anchor block | 3 cuts of 59 |
| 6061 flat 50 x 8 | 200 mm | 1 | anchor cover | 3 cuts of 59 |
| 6061 flat 60 x 50 | 350 mm | 1 | top guide | 3 cuts of 104 |
| S235 flat 25 x 3 | 1000 mm | 1 | spreader strips | 3 x 110 (cleat), 3 x 90 (seat clamp), 3 x 110 (ring-top strips under the top bracket screws) |
| S235 flat 40 x 3 | 300 mm | 1 | washer plates | 6 plates 40 x 40 x 3 in the bracket flange pockets under the rail block bolts |
| S235 flat 60 x 2 | 1700 mm | 1 | floor strips | 952 and 644 under the bars |
| 6061-T6 plate 12 x 500 x 500 | 1 sheet | 1 | drill ring | ring outline 493.8 x 492 |
| 6061-T6 plate 20 x 340 x 340 | 1 sheet | 1 | stabilizer ring | ring OD 330 |
| PTFE sheet 1.3 | 180 x 180 | 1 | PTFE washer |  |
| Tr14x3 RH bar | 3 x 1000 mm | 3 | lead screw | bought on the Bought row (Lead screw bar), not an extra purchase |
| M8 threaded rod | 2 x 1000 mm | 2 | tower rods | 6 cuts of 300, 3 per bar (DIN 975 is sold in 1000 mm lengths) |
| Plywood 3/4 in (19.05) | 914.4 x 914.4 | 1 | plywood base | 3 ft x 3 ft panel; trim if bought larger |
| Wood 60 x 60 | 3 x 470 mm | 3 | wood blocks | shop stock (scrap lumber or on hand), not bought; cut 470 and trim in place (assembly step 15) |
| Electrics board, 12 mm plywood or MDF | 220 x 220 mm at most | 1 | electrics board | shop stock (on hand), not bought; cut to the parts on it (open item OI-4) |

Blank sizes follow the rule: smallest standard flat bar over the two smaller dimensions, cut = longest dimension + 3 mm (a working value, OI-5).

## Fasteners and inserts

| Item | Standard | Qty | Spares | Where | Basis |
|---|---|---|---|---|---|
| M8 x 110 socket head cap screw 10.9 | ISO 4762 | 12 | 2 | cleat block to column, 4 per column | 12 screw heads counted in the model; length leaves 6.1 mm past the nut |
| M8 hex nut | ISO 4032 | 12 | 2 | cleat nuts on the far flank | 12 nuts counted in the model |
| M8 washer D16 x 1.6 | ISO 7089 | 12 | 2 | under each cleat nut | one per bolt |
| M8 x 80 socket head cap screw 8.8 | ISO 4762 | 6 | 0 | load-cell seat clamp, 2 per column, snug 2 N m | 6 screw heads counted in the model |
| M8 washer 24 x 2 (fender) | ISO 7093-1 | 6 | 0 | under the seat clamp heads on the strip | ASSUMED thickness 2.5 mm in the model, standard 2 mm (OI-7) |
| M6 x 100 socket head cap screw | ISO 4762 | 3 | 0 | keeper through the arm tongue into the cleat block | set by the cleat block design |
| M6 x 16 socket head cap screw | ISO 4762 | 6 | 0 | descent pad to arm post, 2 per pad | 6 screw heads counted in the model |
| M6 x 30 socket head cap screw 8.8 | ISO 4762 | 6 | 0 | arm post to arm plate, 2 per post from under the plate into the post bottom taps (10 engaged in the 14 deep tap) | 6 screw heads counted in the model |
| M6 x 55 socket head cap screw | ISO 4762 | 12 | 2 | top guide cap to tower inserts, 4 per column | set by the tower design |
| M6 x 25 socket head cap screw | ISO 4762 | 6 | 0 | tower skirt to roll-in T-nuts, 2 per tower | set by the tower design |
| M6 x 22 socket head cap screw | ISO 4762 | 36 | 4 | foot saddles 36 | 12 per saddle, set by the base design |
| M6 x 16 socket head cap screw | ISO 4762 | 6 | 0 | stand saddle halves, 3 per half into roll-in T-nuts in the lower side slot of the stem | 6 screw heads counted in the model |
| M6 washer 12 OD x 1.6 | ISO 7089 | 6 | 0 | under each stand saddle bolt head | one per bolt; washer and head are one proxy in the model |
| M4 x 12 socket head cap screw | ISO 4762 | 2 | 0 | saddle bar retaining screws, 1 per bar through the roof slot | 2 screw heads counted in the model; the screw taps itself once into the bar bore D3.3 and stays in |
| M6 x 25 socket head cap screw | ISO 4762 | 42 | 5 | plywood to bottom-slot T-nuts from below | 42 holes in the plywood, set by the base design |
| M6 x 16 socket head cap screw | ISO 4762 | 16 | 2 | corner brackets, 8 holes each | 8 holes per bracket, 2 brackets |
| M6 fender washer 18 OD | ISO 7093-1 class | 78 | 8 | under saddle (36) and plywood (42) heads | one per bolt |
| M6 roll-in T-nut, spring ball | PZRT 3030 M6 | 106 | 14 | 36 saddle + 42 plywood + 6 stand saddle halves + 16 corner bracket + 6 tower skirt | sum of the five counts; T-nuts go in before any part covers a slot; bought on the Bought row, not an extra purchase |
| M4 drop-in T-nut, 30 series | M4 drop-in, 30 series slot | 96 | 10 | rails: 16 per rail on the column face | 6 rails x 16 holes over the column |
| M4 x 16 socket head cap screw | ISO 4762 / DIN 7984 | 144 | 15 | rails 96 + 24 into tower inserts, rail block flanges 24 | rail and rail block hole counts from the design; tower insert depth ASSUMED (OI-8) |
| M4 x 20 socket head cap screw | ISO 4762 | 12 | 2 | load-cell carrier to anchor flank, 4 per column | ASSUMED length: wall 12 + 8 thread (OI-9) |
| M4 x 12 socket head cap screw | ISO 4762 | 12 | 2 | anchor cover, 4 per column | ASSUMED length (OI-10) |
| 5 x 12 shoulder screw, M4 thread | ISO 7379 | 9 | 1 | lift nut flange to drill ring, 3 per column | 38 mm bolt circle; 9 screw heads counted in the model; shoulder length ASSUMED from the 12 mm nut flange thickness (OI-11) |
| M3 x 36 standoff | DIN 7984 class, female-female | 12 | 2 | motor face to anchor underside, 4 per column | 36 mm, the coupling length |
| M3 x 8 socket head cap screw | ISO 4762 | 24 | 3 | standoff ends, motor and anchor side | ASSUMED length (OI-12) |
| M2.5 x 8 screw | ISO 4762 | 6 | 0 | home switch on the top guide, 2 per column | tapped 2.1 mm in the top guide |
| M5 x 20 socket head cap screw | ISO 4762 | 12 | 2 | tie arc laps, 6 laps (nut under lower tongue) and 6 tower wing tongues | the model has 18 holes of 5.5 mm and 6 of 6.4 mm |
| M5 hex nut | ISO 4032 | 6 | 0 | tie arc laps | one per lap |
| M5 x 20 socket head cap screw | ISO 4762 | 12 | 2 | link socket to drill ring, 4 per socket | 12 of the 24 screw heads counted in the model; length ASSUMED: ring 12 + insert 8 (OI-13) |
| 5 x 20 shoulder screw, M4 thread | ISO 7379 | 6 | 0 | roller carrier to stabilizer ring, 2 per carrier, from below through the D5 H7 ring holes | 6 holes D5 H7 in the stabilizer ring and 6 M4 taps in the roller carriers in the model; 6 screw heads counted in the model; shoulder length 20 ASSUMED from the 20 mm ring thickness (OI-14) |
| M5 x 30 socket head cap screw | ISO 4762 | 12 | 2 | link socket to stabilizer ring, 4 per socket | length ASSUMED: ring 20 + insert 8 (OI-15) |
| M5 x 25 socket head cap screw | ISO 4762 | 12 | 2 | top bracket feet to drill ring, 4 per column, on the ring-top strips | 12 screw heads counted in the model; length ASSUMED (OI-16) |
| M5 x 30 socket head cap screw | ISO 4762 | 18 | 2 | bottom bracket arm to stabilizer ring from below, 6 per column | 18 screw heads counted in the model; length ASSUMED (OI-17) |
| M5 x 50 screw with nylock nut | ISO 4762 + ISO 10511 | 12 | 2 | link pipe cross pins, 1 per pipe end | one cross pin per pipe end; length ASSUMED (pipe 26.67 + 2 socket walls) (OI-18) |
| M8 threaded rod x 300 | DIN 975 | 6 | 0 | tower tie-down rods, 2 per tower, M8 tapped 20 deep in the column cell bores | set by the tower design |
| M8 nut + washer | ISO 4032 / ISO 7089 | 6 | 0 | rod nuts in the D16 pockets | one per rod |
| M6 bolt, length to suit the cell | ISO 4762 | 12 | 2 | load cell to seat 6 and carrier 6 | ASSUMED: the load cell is the user's; length fixed at the bench (OI-19) |
| M6 x 16 screw (holder to stand) | ISO 4762 | 4 | 0 | holder to stand receiver, 4 x M6 tapped D5.0 x 12 deep cut directly in the printed holder (no insert) | ASSUMED length (OI-20) |
| M4 heat-set insert | brass, D5.6 bore | 24 | 3 | tower rail inserts, 8 per tower | 24 holes of 5.6 mm in the model |
| M5 heat-set insert | brass, D6.4 bore | 60 | 6 | tower 6, link sockets 24, top bracket 12, bottom bracket 18 | 60 holes of 6.4 mm in the model |
| M6 heat-set insert | brass, D8.0 bore | 12 | 2 | tower cap, 4 per tower | 12 holes of 8.0 mm in the model |
| wood screw #6 x 3/4 | ASME B18.6.1 | 4 | 0 | cell box to the plywood | cell box mounting |
| wood screw #6 x 3/4 | ASME B18.6.1 | 4 | 0 | electrics board to the plywood, 4 corners, 17 mm outboard of the cell box | board mounting; the plywood is 19.05 thick |
| wood screw #6 x 1/2 | ASME B18.6.1 | 12 | 2 | isolator 2, 24 V supply 4 and the 3 drivers 6 (2 each) to the electrics board | ASSUMED count: the mounting holes of the owned parts are counted at the bench (OI-21) |

Spares are 10 % of any count above 6 (a working value, OI-6); the roll-in T-nuts take the remainder of their packs (14), as on the Bought row.

## Open items

| Open item | Value | Where | What closes it | When |
|---|---|---|---|---|
| OI-1 | Anchor and guide bearing bore and seat sizes (ID 10 x OD 26) | Bought: Anchor and guide bearings | Confirm the bearing size against the lift-stack note in the top-end release before ordering | before the bearings are ordered |
| OI-2 | Shaft coupling bore sizes (motor shaft 5 mm, screw end D8) | Bought: Shaft coupling | Measure the motor shaft in hand and the turned screw end; order the coupling bores to match | before the couplings are ordered |
| OI-3 | Step-stick driver model and Vref setting | Bought: step-stick drivers | Name the driver model at the bench, set Vref 0.75 V with a meter and confirm from the driver datasheet that this Vref gives the motor rated current of 2.0 A (the stall force 402.61 N assumes it) before the first powered check | assembly step 23 |
| OI-4 | Electrics board and power supply: Sean and Quinn choose and lay them out; the block reserved for them is 220 x 220 mm (x 227 to 447, y -390 to -170) | Bought: Power supply, Isolator; Stock to buy: electrics board | Sean and Quinn pick the supply, isolator and board and check their footprints against the reserved block | before the supply is bought |
| OI-5 | Blank sizes in Stock to buy | Stock to buy | Check each blank against the supplier's bar sizes (rule: smallest standard flat bar over the two smaller dimensions, cut = longest dimension + 3 mm) | before the stock is ordered |
| OI-6 | Fastener spares of 10 % | Fasteners and inserts | Confirm the spares count when the packs are chosen | when the fasteners are ordered |
| OI-7 | M8 washer 24 x 2 (fender) length or value | Fasteners: under the seat clamp heads on the strip | Measure the fender washer in hand (standard 2 mm; the model uses 2.5 mm) and confirm the seat clamp stack | at fit-up |
| OI-8 | M4 x 16 socket head cap screw length or value | Fasteners: rails 96 + 24 into tower inserts, rail block flanges 24 | Measure the tower insert depth after heat-setting and confirm the 16 mm screw leaves the thread engaged | at fit-up |
| OI-9 | M4 x 20 socket head cap screw length or value | Fasteners: load-cell carrier to anchor flank, 4 per column | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-10 | M4 x 12 socket head cap screw length or value | Fasteners: anchor cover, 4 per column | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-11 | 5 x 12 shoulder screw, M4 thread length or value | Fasteners: lift nut flange to drill ring, 3 per column | Measure the lift nut flange thickness in hand and confirm the shoulder length before ordering | at fit-up |
| OI-12 | M3 x 8 socket head cap screw length or value | Fasteners: standoff ends, motor and anchor side | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-13 | M5 x 20 socket head cap screw length or value | Fasteners: link socket to drill ring, 4 per socket | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-14 | 5 x 20 shoulder screw, M4 thread length or value | Fasteners: roller carrier to stabilizer ring, 2 per carrier, from below through the D5 H7 ring holes | Measure the roller carrier tap depth in hand and confirm the 20 mm shoulder (the stabilizer ring thickness) before ordering | at fit-up |
| OI-15 | M5 x 30 socket head cap screw length or value | Fasteners: link socket to stabilizer ring, 4 per socket | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-16 | M5 x 25 socket head cap screw length or value | Fasteners: top bracket feet to drill ring, 4 per column, on the ring-top strips | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-17 | M5 x 30 socket head cap screw length or value | Fasteners: bottom bracket arm to stabilizer ring from below, 6 per column | Measure the stack named in Where at the bench when the part is fitted and buy the next standard length | at fit-up |
| OI-18 | M5 x 50 screw with nylock nut length or value | Fasteners: link pipe cross pins, 1 per pipe end | Measure the pipe end plus the two socket walls at the bench and buy the next standard length | at fit-up |
| OI-19 | M6 bolt, length to suit the cell length or value | Fasteners: load cell to seat 6 and carrier 6 | Cut the bolt to the load cell in hand at the bench (seat 6 and carrier 6) | at fit-up |
| OI-20 | M6 x 16 screw (holder to stand) length or value | Fasteners: holder to stand receiver, 4 x M6 tapped D5.0 x 12 deep cut directly in the printed holder (no insert) | Measure the engaged tap depth in the printed holder after tapping and confirm the 16 mm screw bottoms in the 12 deep tap | at fit-up |
| OI-21 | wood screw #6 x 1/2 length or value | Fasteners: isolator 2, 24 V supply 4 and the 3 drivers 6 (2 each) to the electrics board | Count the mounting holes of the owned isolator, supply and drivers at the bench and buy screws to match | at fit-up |
