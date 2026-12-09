## Find list

Release: `release/` at 9f00b2c, a draft under Sean ruling 20. One row per release row (bom.md Bought, Stock to buy, Fasteners and inserts; non-printed Built parts are fed by those rows or by the 8020 rows). Printed parts are in the tool map `print` rows. Quinn's 12.1 top-end stock follows the release rows in each group, Source `research/quinn/step12.1_feasibility.md`. Status: `on hand` (stock.on_hand, bom Owned), `find` (shed or back yard), `buy`, `buy unless found`. All ASSUMED rows carry `buy` or `buy unless found` (no lift-stack note exists; no source confirms them).

### Steel and plate

| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |
|---|---|---|---|---|---|---|
| S235 flat 110 x 35 | 1 | bar 200 long; 3 cuts of 42 | mild steel (A36, 1018, S275) flat 110 to 120 x 35 to 40, 140 long or more | cleat_block x3 cleat block | release/bom.md:70; release/cut_list.md:12 | find |
| S235 flat 70 x 20 | 1 | bar 500 long; 3 blanks of 160 | mild steel flat or plate 70 to 80 x 20, 490 long or 3 pieces 160 x 70 x 20 | descent_arm x3 descent arm (20 plate, DN 63 (l)) | release/bom.md:71; release/cut_list.md:13 | find |
| S235 flat 40 x 15 | 1 | bar 320 long; 3 cuts of 99 | mild steel flat 40 x 15 to 16, 310 long or more | descent_post x3 descent arm post | release/bom.md:72; release/cut_list.md:14 | find |
| S235 flat 40 x 12 | 1 | bar 100 long; 3 cuts of 15 | mild steel flat 40 x 12 to 15, 50 long or more | descent_pad x3 descent pad | release/bom.md:73; release/cut_list.md:15 | find |
| S235 flat 80 x 35 | 1 | bar 300 long; 3 cuts of 93 | mild steel flat 80 to 90 x 35 to 40, 285 long or more | loadcell_seat x3 load-cell seat | release/bom.md:74; release/cut_list.md:16 | find |
| S235 flat 60 x 60 | 1 | bar 300 long; 3 cuts of 85 | mild steel square 60 to 65, 265 long or more | loadcell_carrier x3 load-cell carrier | release/bom.md:75; release/cut_list.md:17 | find |
| S235 flat 30 x 12 | 1 | bar 200 long; 3 cuts of 59 | mild steel flat 30 to 32 x 12, 185 long or more | roller_carrier x3 roller carrier | release/bom.md:76; release/cut_list.md:18 | find |
| 6061 flat 50 x 25 | 1 | bar 200 long; 3 cuts of 59 | 6061, 6082 or 2024 flat 50 to 56 x 25 to 30, 185 long or more | anchor_block x3 anchor block | release/bom.md:77; release/cut_list.md:19 | find |
| 6061 flat 50 x 8 | 1 | bar 200 long; 3 cuts of 59 | 6061 or 6082 flat 50 to 56 x 8 to 10, 185 long or more | anchor_cover x3 anchor cover | release/bom.md:78; release/cut_list.md:20 | find |
| 6061 flat 60 x 50 | 1 | bar 350 long; 3 cuts of 104 | 6061 or 6082 flat 60 to 65 x 50 to 52, 320 long or more | top_guide x3 top guide | release/bom.md:79; release/cut_list.md:21 | find |
| S235 flat 25 x 3 | 1 | bar 1000 long; 6 x 110 + 3 x 90 | mild steel flat 25 x 3 to 4, total 1000 in pieces of 110 or more | spreader strips (cleat, seat clamp, ring-top washer plates; no part id) | release/bom.md:80; release/cut_list.md:22 | find |
| S235 flat 40 x 3 | 1 | bar 300 long; 6 plates 40 x 40 | mild steel flat 40 x 3 to 4, 260 long or more | washer plates under the block bolts (no part id) | release/bom.md:81; release/cut_list.md:24 | find |
| S235 flat 60 x 2 | 1 | bar 1700 long; cuts 952 and 644 | mild steel flat 60 x 2 to 3; two pieces 952 and 644 | floor strips under the bars (base.floor_strip; no part id) | release/bom.md:82; release/cut_list.md:25 | find |
| 6061-T6 plate 12 x 500 x 500 | 1 | 1 sheet; ring bbox 493.8 x 492 | 6061-T6 or 6082-T6 12 thick, 495 x 495 or more; 12.7 (1/2 in) only on Sean's word (ring stack height) | drill_ring x1 drill ring | release/bom.md:83; release/bom.md:18 | find |
| 6061-T6 plate 20 x 340 x 340 | 1 | 1 sheet; ring OD 330 | 6061-T6 or 6082-T6 20 thick, 335 x 335 or more; 19.05 (3/4 in) only on Sean's word | stabilizer_ring x1 stabilizer ring | release/bom.md:84; release/bom.md:30 | find |
| Tr14x3 RH bar | 3 | 3 x 1000 long; cut to 836.72 | none acceptable: thread set by the Dold EBFM14x3 Tr14x3 RH 7H nut (jackscrew.nut_model) | jackscrew x3 jack screw | release/bom.md:86; release/cut_list.md:29 | buy |
| Lead screw bar | 3 | Tr14x3 RH, 1000 lengths | none acceptable: same bars as Tr14x3 RH bar (duplicate release row, Findings 3); buy with machined ends if offered | jackscrew x3 jack screw | release/bom.md:52 | buy |
| Plywood 3/4 in (19.05) | 1 | 914.4 x 914.4 | plywood 18 to 19.05 thick, 914.4 square or larger (trim); thinner sheet changes only the D20 x 8 counterbore depth | plywood base (no part id) | release/bom.md:88; release/cut_list.md:30 | find |
| Bevel blank 6061-T6 (12.1 drill and iris bevels) | 2 | OD 337.15 or more; thickness not given in step12.1 | none acceptable: 6061-T6 machined plus Type III hard anodize named; printed bevels for fit mock-up only | 12.1 drill bevel (flange-integral) and iris bevel; no release id | research/quinn/step12.1_feasibility.md (Numbers for Sean: Bevels, Bevel material) | buy unless found |
| Pinion bar 4140 QT (12.1 pinions) | 6 | 16 teeth m 3.5, pitch D 56 (16 x 3.5); bar section not given in step12.1 | none acceptable: 4140 QT named for the pinions | 12.1 six pinions, configuration (A), 3 drill + 3 iris; no release id | research/quinn/step12.1_feasibility.md (Bevels, Bevel material) | buy unless found |
| Race insert ring stock, hardened steel (12.1) | 2 | V insert r 141.0 to 161.0; arc insert r 143.0 to 159.0 | none acceptable: hardened steel rings run on 52100 balls (race check 0.581) | 12.1 race inserts in the drill and iris bevels; no release id | research/quinn/step12.1_feasibility.md (Race, Insert recesses) | buy unless found |
| Hex bar 8 A/F (12.1 rod) | 1 | 8 A/F, 81.24 long | steel hex 8 A/F, 82 long or more (grade not given in step12.1) | 12.1 rod into the sun shaft socket (R15); no release id | research/quinn/step12.1_feasibility.md (Rod and sun shaft socket) | buy unless found |

### 8020

| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |
|---|---|---|---|---|---|---|
| 30-6060, 1540 whole | 3 | 30 x 60 profile, 1540 | the 4th 1540 on hand (spare); none other: ruling 17, whole members, no cut | column x3 columns a, b, c | release/cut_list.md:9; params.yaml stock.on_hand; bom_stock_allocation.md | on hand |
| 30-6060, 952 whole | 1 | 30 x 60 profile, 952 | none acceptable without Sean's word: only one 952 on hand; a 980 cut to 952 breaks ruling 17 | t_crossbar x1 base crossbar | release/cut_list.md:10; params.yaml stock.on_hand | on hand |
| 30-6060, 644 whole | 1 | 30 x 60 profile, 644 | the second 644 on hand | t_stem x1 base stem | release/cut_list.md:11; params.yaml stock.on_hand | on hand |
| Corner bracket | 2 | 80/20 8020-14089, 8 holes, 57 legs | none acceptable: DECLARED SKU (Sean 2026-12-09), hole pattern sets the 16 T-nuts | t_joint x2 T-joint bracket | release/bom.md:54; release/bom.md:33 | buy |

### PVC

| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |
|---|---|---|---|---|---|---|
| PVC pipe | 6 | PVC 3/4 in Sch 40, ASTM D1785, OD 26.67 wall 2.87; 6 cuts of 722.0 (4332 total) | 3/4 in Sch 80 (same OD 26.67) only on Sean's word; any 3/4 in Sch 40 pressure pipe | link_pipe x6 ring link pipe | release/bom.md:56; release/bom.md:23; release/cut_list.md:27 | on hand |
| PTFE sheet 1.3 | 1 | 180 x 180 | PTFE 1.0 to 1.6 thick, 175 x 175 or more (stack height moves by the thickness difference) | washer x1 core-stand PTFE washer | release/bom.md:85; release/bom.md:39 | buy unless found |
| Filament | 10 | Prusament PC Blend Carbon Fiber, 800 g spool (+1 spare) | none acceptable: CF-PC is the material of every printed part and of printed.density in print_list.md | 37 printed parts (print_list.md) | release/bom.md:64 | buy |

### Fasteners

| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |
|---|---|---|---|---|---|---|
| M8 x 110 socket head cap screw 10.9 | 12 (+2 spare) | ISO 4762, M8 x 110 | M8 x 110 to 115, 10.9 or 12.9; 8.8 not acceptable (10.9 named) | cleat block to column, 4 per column | release/bom.md:94 | buy unless found |
| M8 hex nut | 12 (+2) | ISO 4032 | M8 nylock (ISO 10511) or M8 flange nut | cleat nuts, far flank | release/bom.md:95 | buy unless found |
| M8 washer D16 x 1.6 | 12 (+2) | ISO 7089 | M8 flat washer 16 to 17 OD, 1.5 to 2 thick | under each cleat nut | release/bom.md:96 | buy unless found |
| M8 x 80 socket head cap screw 8.8 | 6 | ISO 4762 | M8 x 75 to 85, 8.8 or higher | load-cell seat clamp | release/bom.md:97 | buy unless found |
| M8 washer 24 x 2 (fender) | 6 | ISO 7093-1 | M8 fender 24 OD, 1.5 to 2.5 thick | under seat clamp heads | release/bom.md:98 | buy unless found |
| M6 x 100 socket head cap screw | 3 | ISO 4762 | M6 x 100 to 105, 8.8 or higher | keeper through the arm tongue into the cleat block | release/bom.md:99 | buy unless found |
| M6 x 16 socket head cap screw | 6 | ISO 4762 | none acceptable in another head: D11 x 6.5 counterbore fits the socket head; length 16 only | descent pad to arm post | release/bom.md:100 | buy unless found |
| M6 x 30 socket head cap screw 8.8 | 6 | ISO 4762 | M6 x 28 to 32, 8.8 or higher (8 to 12 engaged in the 14 deep tap) | arm post to arm plate | release/bom.md:101 | buy unless found |
| M6 x 55 socket head cap screw | 12 (+2) | ISO 4762 | M6 x 55 to 60 | top guide cap to tower inserts | release/bom.md:102 | buy unless found |
| M6 x 25 socket head cap screw | 6 | ISO 4762 | M6 x 25, socket or button head | tower skirt to roll-in T-nuts | release/bom.md:103 | buy unless found |
| M6 x 22 socket head cap screw | 44 (+5) | ISO 4762 | M6 x 20 to 25, socket or button head | foot saddles 36, stand flange 8 | release/bom.md:104 | buy unless found |
| M6 x 25 socket head cap screw | 42 (+5) | ISO 4762 | M6 x 25 to 30 | plywood to bottom-slot T-nuts | release/bom.md:105 | buy unless found |
| M6 x 16 socket head cap screw | 16 (+2) | ISO 4762 | M6 x 12 to 16, socket or button head | t_joint brackets, 8 holes each | release/bom.md:106 | buy unless found |
| M6 fender washer 18 OD | 86 (+9) | ISO 7093-1 class | M6 washer 18 to 20 OD | under saddle, plywood and stand heads | release/bom.md:107 | buy unless found |
| M6 roll-in T-nut, spring ball | 108 (+11) | PZRT 3030 M6 | other-brand 30-series M6 roll-in T-nut; slide-in only where fitted before a slot is covered (assembly steps 2, 3, 9) | saddles 36, plywood 42, stand 8, t_joint 16, tower skirt 6 | release/bom.md:108 | buy unless found |
| Roll-in T-nut | 108 (+12) | PZRT 3030 M6 spring-ball, 12-pack, 10 packs | as the M6 roll-in T-nut row (same nuts, duplicate release row, Findings 4) | same as the M6 roll-in T-nut row | release/bom.md:55 | buy |
| M4 drop-in T-nut, 30 series | 96 (+10) | M4 drop-in, 30 series | 30-series M4 roll-in T-nut | rails, 16 per rail on the column face | release/bom.md:109 | buy unless found |
| M4 x 16 socket head cap screw | 144 (+15) | ISO 4762 / DIN 7984 | M4 x 14 to 16, ISO 4762 or DIN 7984 low head | rails 96, tower inserts 24, block flanges 24 | release/bom.md:110 | buy unless found |
| M4 x 20 socket head cap screw | 12 (+2) | ISO 4762 | M4 x 18 to 22 (ASSUMED length) | load-cell carrier to anchor flank | release/bom.md:111 | buy unless found |
| M4 x 12 socket head cap screw | 12 (+2) | ISO 4762 | M4 x 10 to 14 (ASSUMED length) | anchor cover | release/bom.md:112 | buy unless found |
| 5 x 12 shoulder screw, M4 thread | 9 (+1) | ISO 7379, shoulder D5 x 12 | ISO 7379 D5 shoulder 12 to 14 long, M4 thread; plain screw not acceptable (nut floats on the shoulder) | Dold nut flange to drill ring | release/bom.md:113 | buy unless found |
| M3 x 36 standoff | 12 (+2) | female-female, 36 long | steel, brass or aluminium hex standoff, female-female, 36 only (sets liftmotor.coupling_length) | motor face to anchor underside | release/bom.md:114 | buy unless found |
| M3 x 8 socket head cap screw | 24 (+3) | ISO 4762 | M3 x 6 to 10 (ASSUMED length) | standoff ends | release/bom.md:115 | buy unless found |
| M2.5 x 8 screw | 6 | ISO 4762 | M2.5 x 6 to 10, any head that clears the switch | home switch on the top guide | release/bom.md:116 | buy unless found |
| M5 x 20 socket head cap screw | 12 (+2) | ISO 4762 | M5 x 20 to 25 | tie arc laps and tower wing tongues | release/bom.md:117 | buy unless found |
| M5 hex nut | 6 | ISO 4032 | M5 nylock (ISO 10511) | tie arc laps | release/bom.md:118 | buy unless found |
| M5 x 20 socket head cap screw | 12 (+2) | ISO 4762 | M5 x 18 to 22 (ring 12 + insert 8, ASSUMED) | PVC socket to drill ring | release/bom.md:119 | buy unless found |
| M5 x 30 socket head cap screw | 12 (+2) | ISO 4762 | M5 x 28 to 30 (ring 20 + insert 8, ASSUMED) | PVC socket to stabilizer ring | release/bom.md:120 | buy unless found |
| M5 x 25 socket head cap screw | 12 (+2) | ISO 4762 | M5 x 22 to 25 (ASSUMED length) | top bracket feet to drill ring | release/bom.md:121 | buy unless found |
| M5 x 30 socket head cap screw | 18 (+2) | ISO 4762 | M5 x 28 to 32 (ASSUMED length) | bottom bracket arm to stabilizer ring | release/bom.md:122 | buy unless found |
| M5 x 50 screw with nylock nut | 12 (+2) | ISO 4762 + ISO 10511 | M5 x 45 to 50 with nylock (ASSUMED length) | PVC cross pins | release/bom.md:123 | buy unless found |
| M8 threaded rod x 300 | 6 | DIN 975, cut from the 2000 rod | M8 threaded rod, any grade 4.8 or higher | tower tie-down rods | release/bom.md:124 | buy unless found |
| M8 nut + washer | 6 | ISO 4032 / ISO 7089 | M8 flange nut in place of nut and washer if it fits the D16 pocket | rod nuts in the D16 pockets | release/bom.md:125 | buy unless found |
| M6 bolt, length to suit the cell | 12 (+2) | ISO 4762 | M6 x 16 to 40 assortment; length set at the bench (cell not measured) | load cell to seat and carrier | release/bom.md:126 | buy unless found |
| M6 x 16 screw (holder to stand) | 4 | ISO 4762 | M6 x 14 to 18 (ASSUMED) | holder to stand_receiver | release/bom.md:127 | buy unless found |
| M4 heat-set insert | 24 (+3) | brass, D5.6 bore | none acceptable at another OD: printed bore D5.6 (probe) | tower rail inserts | release/bom.md:128 | buy unless found |
| M5 heat-set insert | 60 (+6) | brass, D6.4 bore | none acceptable at another OD: printed bore D6.4 (probe) | tower, link sockets, top and bottom brackets | release/bom.md:129 | buy unless found |
| M6 heat-set insert | 12 (+2) | brass, D8.0 bore | none acceptable at another OD: printed bore D8.0 (probe) | tower cap | release/bom.md:130 | buy unless found |
| wood screw #6 x 3/4 | 4 | ASME B18.6.1 | #6 to #8 x 5/8 to 3/4, or 3.5 x 16 to 19 wood screw (sheet is 19.05) | load-cell box to the plywood | release/bom.md:131 | buy unless found |
| M8 threaded rod | 1 | 2000 long; 6 cuts of 300 | M8 rod in two 1000 lengths | tower rods (6 x 300) | release/bom.md:87; release/cut_list.md:28 | find |
| Dowel pin D4 (12.1 back cap and PSRU rings) | 6 | D4; length not given in step12.1; plus 3 per PSRU ring (ring count not given) | none acceptable at another diameter: holes D4 in step12.1 | 12.1 back cap, six D4 dowels; ring anti-rotation pins; no release id | research/quinn/step12.1_feasibility.md (Back cap) | buy unless found |

### Bearings and couplings

| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |
|---|---|---|---|---|---|---|
| Linear rail | 6 | HIWIN HGR15, 1200, uncut | none acceptable: 6 owned, no cut, no spare (ruling 4) | rail x6 linear rail | release/bom.md:48; release/bom.md:28 | on hand |
| Linear block | 6 (+2 spare) | HIWIN HGH15CA | HGH15CA from the 2 kit spares; none other: block flange holes fixed | lift and stabilizer carriages, one per rail | release/bom.md:49 | on hand |
| Lift nut | 3 | Dold Mechatronik EBFM14x3 item 25465 RH, flange OD 48, PCD 38 | none acceptable: flange PCD 38 and the 3 shoulder screws drilled to it (jackscrew.nut_flange_holes) | jack screw nut, floated under the drill ring | release/bom.md:51 | buy |
| Track roller | 3 | Schaeffler KRE32-PP-A, stud M12x1.5, collar de 15 | KRE32 eccentric roller of another maker with M12x1.5 stud and D15 collar (D15 H7 reamed seat) | rollers on roller_carrier | release/bom.md:53 | buy |
| Anchor and guide bearings | 9 | ID 10 x OD 26 (ASSUMED); width not in release; 6000 series is 10 x 26 x 8 | 6000-2RS or 6000-ZZ deep groove; 7000 angular contact (same 10 x 26 x 8) | anchor_block (2 each) and top_guide (1 each) D26 seats | release/bom.md:59 | buy unless found |
| Shaft coupling | 3 | 5 mm to 8 mm flexible, 20 long (ASSUMED bores) | jaw (spider) or beam coupling, bores 5 and 8, 20 long; rigid coupling not acceptable (no misalignment allowance) | liftmotor shaft to jack screw D8 end | release/bom.md:60 | buy unless found |
| Jackscrew locknut | 3 | M10 x 0.75 | KM 0 slotted locknut (M10 x 0.75) with MB 0 tab washer | jack screw journal retention (Designer P-4) | release/bom.md:61 | buy unless found |
| Grease | 1 | KP2K-30 (DIN 51502, NLGI 2 EP) | lithium or lithium-complex NLGI 2 EP grease (jackscrew.lube_rule) | lift nuts and screws | release/bom.md:63; params.yaml jackscrew.lube_rule | buy unless found |
| Ball 52100 (12.1 race) | 74 | D12.7 (1/2 in) | none acceptable: race count, pitch circle D302 and the 0.581 check are at D12.7 52100 | 12.1 race between the drill and iris bevels; no release id | research/quinn/step12.1_feasibility.md (Race) | buy unless found |

### Motors and electrical

| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |
|---|---|---|---|---|---|---|
| Lift motor | 3 | StepperOnline 17HS19-2004S1, NEMA 17, 0.59 N m, body 48 | any NEMA 17 passing the Motor acceptance lift table (95 rear keep-out) | liftmotor x3 lift motor | release/bom.md:50; release/bom.md:22; params.yaml liftmotor | on hand |
| Load cell | 3 | beam cell, user's | fillers when running without cells (bom note) | load cell between seat and carrier | release/bom.md:57 | on hand |
| Cell box | 1 | enclosure 80 x 50 x 40, M20 gland, D16 lamp | larger enclosure that fits beside foot c and takes an M20 gland and a D16 lamp | loadcell_box x1 load-cell box | release/bom.md:58; release/bom.md:25 | buy unless found |
| Home switch | 3 | microswitch, 2 x M2.5 holes | microswitch with 2 x M2.5 holes at the T1 spacing (s 11 and 22, drilling_templates.md) | top_guide switch tab | release/bom.md:62 | buy unless found |
| NEMA 23 stepper (drill, 12.1) | 3 | basis 23HS30-3004S, 1.9 N m holding, 48 V, no gearbox; 1 in hand | any NEMA 23 passing the Motor acceptance drill table | 12.1 drill pinions; no release id | research/quinn/gameplan.md Detail 12.5 item 2; research/quinn/cr_scratch/step12.5_manager_open.md 3c | find |
| NEMA 17 stepper (iris, 12.1) | 3 | NEMA 17, no gearbox (back-cap planetary is the reduction) | any NEMA 17 passing the Motor acceptance iris table | 12.1 iris pinions; no release id | research/quinn/gameplan.md Detail 12.5 item 2; release/bom.md:50 (DN 45: at least 6 NEMA 17) | find |

## Tool and operation map

Every saw, jigsaw, drill, tap, mill, lathe and insert operation in `release/basement_hours.md` Operations (one row per process and part), every print in `release/print_list.md`, every weld in `release/weld_list.md` (none). Tool on hand: `basement_hours.md` gives rates only, no tool inventory; every cell is UNKNOWN (Findings 1). Layout and deburr rows (scribe, punch, file) are omitted.

| Operation | Part | Qty | Tool needed | Tool on hand | FLAG |
|---|---|---|---|---|---|
| saw | cleat_block | 3 | hacksaw, 110 x 35 section | UNKNOWN | |
| saw | descent_arm | 3 | hacksaw, 70 x 20 section | UNKNOWN | |
| saw | descent_post | 3 | hacksaw, 40 x 15 section | UNKNOWN | |
| saw | descent_pad | 3 | hacksaw | UNKNOWN | |
| saw | loadcell_seat | 3 | hacksaw, 80 x 35 section | UNKNOWN | |
| saw | loadcell_carrier | 3 | hacksaw, 60 x 60 section | UNKNOWN | |
| saw | anchor_block | 3 | hacksaw | UNKNOWN | |
| saw | top_guide | 3 | hacksaw, 60 x 50 section | UNKNOWN | |
| saw | anchor_cover | 3 | hacksaw | UNKNOWN | |
| saw | roller_carrier | 3 | hacksaw | UNKNOWN | |
| saw | strips and washer plates | 15 | hacksaw | UNKNOWN | |
| saw | floor strip | 2 | hacksaw | UNKNOWN | |
| saw | link_pipe | 6 | hacksaw, deburring tool for the bore | UNKNOWN | |
| saw | tower rods | 6 | hacksaw, file | UNKNOWN | |
| saw | jackscrew | 3 | hacksaw, Tr14x3 bar | UNKNOWN | |
| saw | plywood | 1 | circular saw or jigsaw with straightedge (tool not named in release) | UNKNOWN | |
| jigsaw | drill_ring | 2 | jigsaw, bi-metal metal blades for 12 6061, 2474 mm of cut; pilot drill | UNKNOWN | |
| jigsaw | stabilizer_ring | 2 | jigsaw, metal blades with 20 mm cutting depth in 6061, 1746 mm of cut; pilot drill | UNKNOWN | |
| drill | drill_ring | 48 | drill press, throat 120 or more (DERIVED: 250 - 186 / sqrt 2 for holes at r 186); D3.3, D5.5, D5.8, D6.6, D29 (bit or hole saw) | UNKNOWN | |
| drill | stabilizer_ring | 36 | drill press, throat 95 or more (DERIVED: 170 - 106.51 / sqrt 2); D5.0, D5.5, D5.8 | UNKNOWN | |
| drill | descent_arm | 9 | drill press, D6.6 | UNKNOWN | |
| drill | descent_post | 12 | drill press, D5.0, engineer's square to stand the post | UNKNOWN | |
| drill | cleat_block | 6 | drill press, D9, D6.6, D5.0 | UNKNOWN | |
| drill | descent_pad | 6 | drill press, D6.6, D11 flat-bottom counterbore 6.5 deep | UNKNOWN | |
| drill | strips and washer plates | 60 | drill press, D9, D4.5 | UNKNOWN | |
| drill | loadcell_seat | 12 | drill press, D6.8, D6.6 | UNKNOWN | |
| drill | loadcell_carrier | 18 | drill press, D4.5, D6.6 | UNKNOWN | |
| drill | anchor_block | 36 | drill press, D2.5, D3.3, D4.5 (cover), D16 clearance | UNKNOWN | |
| drill | top_guide | 18 | drill press, D6.6, D2.1 | UNKNOWN | |
| drill | roller_carrier | 9 | drill press, D14.5, D15 H7 hand reamer, D3.3 | UNKNOWN | |
| drill | column | 21 | hand drill through the clamped cleat block and seat-leg guides, D9, D6.8, step drill to D9; trestles (column 1540) | UNKNOWN | |
| drill | plywood | 42 | hand drill, D3 pilot, D6.6, D20 Forstner (8 deep from the underside); trestles | UNKNOWN | |
| tap | drill_ring | 9 | M4 tap, tap wrench | UNKNOWN | |
| tap | stabilizer_ring | 6 | M6 tap, tap wrench | UNKNOWN | |
| tap | descent_post | 12 | M6 tap (blind 12 and 14), tap wrench | UNKNOWN | |
| tap | cleat_block | 3 | M6 tap (blind 18), tap wrench | UNKNOWN | |
| tap | anchor_block | 36 | M3 and M4 taps (blind), tap wrench | UNKNOWN | |
| tap | top_guide | 6 | M2.5 tap, tap wrench | UNKNOWN | |
| tap | roller_carrier | 6 | M4 tap, tap wrench | UNKNOWN | |
| tap | column | 6 | M8 x 1.25 tap in the 7.06 cell bore, blind 20, tap wrench | UNKNOWN | |
| mill | descent_arm | 3 | milling machine: outline and tongue in 20 plate, 4.5 h | UNKNOWN | FLAG mill (DN 63 (l)) |
| mill | descent_post | 3 | milling machine: face both ends square to 96.86 | UNKNOWN | FLAG mill |
| mill | cleat_block | 3 | milling machine: face to 32.5, pocket 20.2 x 17.5 x 42 | UNKNOWN | FLAG mill |
| mill | loadcell_seat | 3 | milling machine: L from the blank | UNKNOWN | FLAG mill |
| mill | loadcell_carrier | 3 | milling machine: L-shaped carrier | UNKNOWN | FLAG mill |
| mill | anchor_block | 6 | milling machine: outline and cover; bore D20 and D26 in one set-up (boring head) | UNKNOWN | FLAG mill |
| mill | top_guide | 6 | milling machine: block; bore D18, D26, D28 in one set-up (boring head) | UNKNOWN | FLAG mill |
| lathe | jackscrew | 3 | lathe: turn both ends D8 x 11 and D10 x 30 on an 836.72 bar | UNKNOWN | FLAG lathe |
| insert | tower | 3 | soldering iron with M4, M5, M6 heat-set tips | UNKNOWN | |
| insert | link_socket | 6 | soldering iron with M5 heat-set tip | UNKNOWN | |
| insert | top_bracket, bottom_bracket | 3 | soldering iron with M5 heat-set tip | UNKNOWN | |
| print | foot_saddle | 3 | 3D printer for CF-PC (hardened nozzle, enclosure), bed 290 x 290, z 130 | UNKNOWN | |
| print | tower | 3 | 3D printer for CF-PC, 160 x 168.6, z 300 | UNKNOWN | |
| print | tie_segment | 9 | 3D printer for CF-PC, 211 x 233.9, z 12 | UNKNOWN | |
| print | top_bracket | 3 | 3D printer for CF-PC, 75.7 x 119.4, z 63 | UNKNOWN | |
| print | bottom_bracket | 3 | 3D printer for CF-PC, 230.7 x 97.2, z 135 | UNKNOWN | |
| print | link_socket | 6 | 3D printer for CF-PC, 110 x 120.3, z 45 | UNKNOWN | |
| print | stand_receiver | 1 | 3D printer for CF-PC, 196 x 196, z 200.1 | UNKNOWN | |
| print | holder | 1 | 3D printer for CF-PC, 173 x 173, z 190.8 | UNKNOWN | |
| print | wingnut | 1 | 3D printer for CF-PC, 225.5 x 225.5, z 60.2 | UNKNOWN | |
| print | collet | 7 | 3D printer for CF-PC, 157.2 x 157.2, z 112 | UNKNOWN | |

Welds: none (`release/weld_list.md`, empty Welds table). Machines needed beyond hand tools and a drill press: milling machine (7 parts, 21.75 h), lathe (jackscrew, 2.00 h), 3D printer with a bed of 290 x 290 and z 300 (foot_saddle, tower).

Print hours total: 297.1 h of 300 h (release/print_list.md; margin 2.9 h; one collet size 241.6 h).

## Assembly-order walk

Steps from `release/assembly_order.md`. Found or bought: Y when every part of the step has a find or buy row with a stated size; N when a part is ASSUMED, unreleased or has no bom.md row. Masses from `release/print_list.md`; the release gives no mass for 8020 members, rings or steel parts.

| Step | Parts in hand | Found or bought | Tool access | Two-person lift | Problem |
|---|---|---|---|---|---|
| 1 | all parts against bom.md and print_list.md; markers | Y | floor space for 96 pieces | N | |
| 2 | t_crossbar (952), 58 roll-in T-nuts | Y | both bar ends open | N (mass not in release) | |
| 3 | t_stem (644), 44 roll-in T-nuts | Y | free end y -518.5 open | N (mass not in release) | |
| 4 | t_stem, t_crossbar, 2 corner brackets 8020-14089, 16 M6 x 16 | Y | 5 mm hex key; tape for the 3-4-5 | N | |
| 5 | base T, plywood 914.4 square, 2 floor strips 60 x 2 | Y | trestles; hand drill, D3, D6.6, D20 Forstner; base bottom up | Y (base T turned over onto trestles with the sheet; mass not in release) | |
| 6 | base, plywood, 42 M6 x 25, 42 fender washers | Y | from below the sheet on trestles; 5 mm hex key | Y (base plus sheet; mass not in release) | |
| 7 | 3 foot_saddle (0.961 kg each), 36 M6 x 22, 36 fender washers | Y | 5 mm hex key | N (0.961 kg) | |
| 8 | stand_receiver (1.506 kg), 8 M6 x 22, cell box, 4 wood screws | Y | 5 mm hex key, screwdriver | N (1.506 kg) | |
| 9 | 3 columns 1540, 96 M4 drop-in T-nuts, 6 roll-in T-nuts | Y | trestles; top ends open | N (mass not in release) | |
| 10 | 3 tower (1.468 kg each), 6 M6 x 25, 6 M8 rods x 300, 6 M8 nut + washer; inserts fitted | Y | 13 mm socket into the D16 pockets; M8 taps in the column (tap column, phase S5) needed first | N (1.468 kg) | Day plan runs S5 (column drill and tap) on days 17 and 19 and A2 on days 18 and 19; the M8 taps must precede step 10 per column (basement_hours.md Day plan) |
| 11 | 6 rails HGR15 1200, 120 M4 x 16 | Y | 3 mm hex key along the inboard face | N (mass not in release) | |
| 12 | 3 dressed columns (column, tower, 2 rails) | Y | hold plumb in the saddles | Y (each column held plumb until the tie ring is on) | |
| 13 | 9 tie_segment (0.152 kg each), 12 M5 x 20, 6 M5 nuts | Y | step ladder at the tower tops; 4 mm hex key, 8 mm spanner | Y (columns held while the arcs go on) | |
| 14 | drill_ring, stabilizer_ring, 3 roller_carrier, 3 KRE32 rollers, 3 Dold nuts, 9 shoulder screws, 3 top_bracket, 3 bottom_bracket, 6 link_socket, 6 PVC pipes, 12 M5 x 50 + nylock, 54 M5 screws, washer plates | N | trestles; torque wrench 22 N m for the M12x1.5 roller nuts | Y (ring group; mass not in release) | roller_carrier to stabilizer_ring: ring holes S1 to S6 tapped M6 "roller carrier", carrier hole table lists D15 and Q1 2 x M4 only; no matching clearance hole and no fastener row in bom.md |
| 15 | ring group, 6 HGH15CA blocks | Y | bottom ends of all three rails reachable with the columns standing | Y (ring group fed onto three columns at once; mass not in release) | |
| 16 | 3 descent_post, 3 descent_arm, 6 M6 x 30 | Y | bench; torque wrench 8 N m (ASSUMED value) | N (mass not in release) | |
| 17 | 3 cleat_block, 12 M8 x 110, 12 M8 nuts, 12 washers D16, 3 strips 25 x 3 x 110, 3 M6 x 100 | Y | 6 mm hex key on the block face, 13 mm spanner on the far flank | N (mass not in release) | |
| 18 | 3 loadcell_seat, 3 loadcell_carrier, 6 M8 x 80, 6 fender 24 x 2, 3 strips 25 x 3 x 90, 12 M4 x 20; cells after | N | 6 mm and 3 mm hex keys | N (mass not in release) | M6 cell bolt length not set (bom.md:126 ASSUMED, cell not measured); buy an M6 x 16 to 40 assortment |
| 19 | 3 anchor_block + anchor_cover, 3 lift motors, 12 M3 x 36 standoffs, 24 M3 x 8, 3 couplings, 3 jackscrew, 9 bearings, 3 M10 x 0.75 locknuts, 3 top_guide, 12 M6 x 55, 12 M4 x 12, 3 home switches, 6 M2.5 x 8 | N | coupling set screws through the 36 standoff gap (1.5 to 2.5 mm hex key); jack screw fed up through the ring nut | N (mass not in release) | bearings, couplings and locknuts ASSUMED (bom.md:59 to 61); no lift-stack note; buy unless found at the bom.md sizes; fit proven only at this step |
| 20 | 3 descent_pad, 6 M6 x 16, shim set 0.1 / 0.2 / 0.5 | N | straightedge across the pad faces, feeler gauge, 5 mm hex key | N (mass not in release) | shim set has no bom.md row |
| 21 | holder (2.023 kg), collet d 100 (0.946 kg), PTFE washer, wingnut (0.482 kg), 4 M6 x 16 | Y | 5 mm hex key; tommy bar for the wingnut | N (2.023 kg) | |
| 22 | cell box, 3 cell leads + 1 supply, M20 gland, strain relief, clips every 150 mm | N | base T-slot side faces open | N | slot clips, strain relief and supply cable have no bom.md row |
| 23 | complete jig, drivers, isolator, enable lamp | N | isolator and lamp reachable from the operator position | N | isolator (load step L1) and drivers have no bom.md row; drivers out of 12.5 scope |

## Findings

| No | Finding | Owner |
|---|---|---|
| 1 | No tool inventory exists in the repo; basement_hours.md gives rates only. Every Tool on hand cell is UNKNOWN. State on hand: hacksaw, jigsaw with 20 mm metal blades, drill press with throat 120 or more, D29 bit or hole saw, D20 Forstner, D15 H7 reamer, taps M2.5 to M8 x 1.25, torque wrench to 22 N m, heat-set iron, 3D printer | human |
| 2 | 7 mill operations (21.75 h) and 1 lathe operation (2.00 h) carry FLAG; no mill or lathe is confirmed on hand. Jack screw ends: bom.md:52 allows buying the bar with machined ends | Sean |
| 3 | Lead screw bar (bom.md:52, 3) and Tr14x3 RH bar (bom.md:86, 3) are the same 3 bars listed twice; buy 3 | Sean |
| 4 | Roll-in T-nut (bom.md:55, 108, 10 packs) and M6 roll-in T-nut, spring ball (bom.md:108, 108) are the same nuts listed twice; buy 10 packs (120) | Sean |
| 5 | Anchor and guide bearings, shaft couplings and M10 x 0.75 locknuts are ASSUMED; no lift-stack note exists. On the buy list at bom.md sizes (6000 series 10 x 26 x 8; jaw coupling 5 to 8; KM 0). Confirm the bearing width before the D26 seats are bored | Sean |
| 6 | roller_carrier to stabilizer_ring: ring S1 to S6 tapped M6 for the roller carrier; carrier hole table has no matching clearance hole; no fastener row | Sean |
| 7 | drill_ring carries 12 x D6.6 "support box, working value" holes; no support box and no fastener row is released (12.1 S2 effect: iris pinion support boxes at the ring) | Quinn |
| 8 | anchor_cover has a saw operation only; its N1-pattern holes (D4.5) have no drill operation in basement_hours.md | Sean |
| 9 | Day plan: S5 column drill and tap (days 17, 19) straddles A2 (days 18, 19); step 10 needs the column M8 taps first | Sean |
| 10 | Shim set 0.1 / 0.2 / 0.5 (step 20), cable clips, strain relief and supply cable (step 22) and the driver isolator (L1) have no bom.md row | Sean |
| 11 | 12.1 top-end stock has no release rows; step12.1 gives no bevel blank thickness, pinion bar section, insert ring section, dowel length or PSRU ring count. Rows above are buy unless found with the sizes 12.1 gives | Quinn |
| 12 | Back cap (OD 236 x 128.5, printed CF-PC per step12.1 PSRU) is not in print_list.md; the print plan has 2.9 h margin of 300 h, so any top-end print exceeds the budget | Quinn |
| 13 | NEMA 17 count: bom.md:50 cites DN 45 "at least 6"; 3 lift + 3 iris uses all 6 with no spare. Count and read nameplates in the shed | human |
| 14 | Printer bed: foot_saddle needs 290 x 290 and tower needs z 300; CF-PC needs a hardened nozzle. Printer not identified in the release | human |
| 15 | 12.7 (1/2 in) and 19.05 (3/4 in) plate are the likely US finds for the 12 and 20 rings; either changes ring stack heights and needs Sean's word before cutting | Sean |

Words outside table cells: 293 (script: lines not starting with `|`, `wc -w`).
