# Corrections to the brief

| # | Brief says | Reading | Tag |
|---|---|---|---|
| 1 | Plan Appendix B Q1 key: 110.4 h hands, day 25 | Live release: grand total 111.90 h (100 operation rows, each Qty x Min = Total, sums by process match the Totals table), finish day 26 | MEASURED |
| 2 | Hands 111.9 h, finish day 26 stand as the release value | Same rules (4 h weekday, 8 h weekend, same dependencies) with in-day cascading of assembly stages finish on day 22. The generator starts at most one assembly stage per day (`schedule()` checks `prev` once per day), so days 20 to 26 run at 2.2 to 5.0 h against 8.0 / 4.0 available | DERIVED (rerun of `gen_release.schedule` with cascade) |
| 3 | "22 N m" track-roller nut | `stabilizer.stud_d` source: KRE32-PP nut 22 N m | MEASURED |
| 4 | Shoulder screws: 9 (lift nut) | Model has 9 (lift nut, `ring.nut_screw_*`) plus 6 ISO 7379 d5 / M4 carrier screws (`build_parts/stabilizer.py` lines 34, 55; `pd_stabilizer_ring.py` "CarrierHoles 6 x D5"). `release/bom.md` lists 9 | MEASURED |
| 5 | DN 63 (u) "OI-3 and OI-4 closed" | `bom.md` OI-3 (driver model, Vref) and OI-4 (blank sizes) are open. Different items under the same ids (Designer N-9 already names it) | MEASURED |
| 6 | Strip copy = release with T-nut, wood-block, lockout lines removed | Copy removed assembly_order.md text only. The same facts remain in strip/bom.md (lines 63-69, 74, 130), strip/basement_hours.md (121, 125, 129, 130) and strip/assembly_order.md (59, 66) | MEASURED |
| 7 | c1450 copy = 1540 changed to 1450 in cut_list.md | Two cells changed (row and "30-6060 used" line); bom.md still reads 1540 | MEASURED |
| 8 | Answer files exist | All four exist: answers_A.md, answers_B.md, answers_strip.md, answers_c1450.md | MEASURED |

# Source table by file

Grades: MATCH / DIFFERS / UNSOURCED. Sources: params.yaml (P), results/step8_print_time.json (PT), results/probes/step8_parts.json (PR), parts_cache/step8/*.json (PC), gameplan Design Notes (DN), builders (BLD). Release unchanged from committed (clean copy byte-identical to live for all 7 files).

## bom.md (Built parts, Bought, Stock, Fasteners, Open items)
| Claim group | Items | Source | Grade |
|---|---|---|---|
| Built part Qty, 32 rows | 96 pieces; printed 37, machined 21, bought 18, sawn-drilled 9, whole-8020 5, turned 3, plate 2, sheet 1 | PC instance counts (anchor block and cover 3 each from 6 instances) | MATCH 32 / 32 |
| Printed share | 37/73 = 50.7 %; 37/96 = 38.5 % | recomputed (96 - 5 whole - 18 bought = 73) | MATCH |
| Print hours per group | 11.1, 64.1, 66.3, 17.4, 18.7, 25.5, 28.3, 10.9, 41.7, 13.0 | PT machine_h, each = (extruded + support + brim) / 20 | MATCH 10 / 10 |
| Filament 7.4 kg | extruded 5435.7 + support 432.0 + brim 74.0 = 5941.7 cm3 x 1.25 = 7.43 kg; 10 spools (8.0 kg) + 1 | PT, P printed.density 1250 (ASSUMED) | MATCH; spool 800 g not in repo (Prusa product spec) UNSOURCED |
| Stall 402.61 N, rated 1832.41 N, post moment 29.92 N m | Why-not-printed cells | P liftload.f_stall_up, stop.rated_load, descent.post_tip_moment | MATCH |
| Lead screw 841.72 | P jackscrew.bar_length, PC jackscrew bbox dz 841.72 | MATCH |
| Link pipe 6 x 722.0 = 4332 | P link.pipe_cut_length 722.0; link.pipe_count 2 x 3 positions | MATCH |
| Rails 6 (4 kit + 2 ordered 2026-12-08), blocks 6 + 2 spare | gameplan ruling 4 and rows 53, 55, 346 | MATCH |
| Lift motor "17HS19-2004S1 ... on hand (at least 6 NEMA 17)" | model DECLARED (P liftmotor.model); on-hand source [45 (6)] says "at least six NEMA 17", gameplan F29 calls them "found lift motors" | DIFFERS in strength: model number owned is not sourced (N-5) |
| Drivers x3, Vref 0.75 V, 24 V, 3 x 2.0 A = 6.0 A, isolator, tag, padlock, home switches | DN 63 (p), (u); P liftmotor.rated_current 2.0 | MATCH (Vref physical meaning: N-3) |
| Dold EBFM14x3 item 25465, DIN 103; KP2K-30 grease | P jackscrew.nut_model, lube_rule | MATCH |
| KRE32-PP-A, M12x1.5, 22 N m, collar de 15 | P stabilizer.stud_d | MATCH |
| 8020-14089, 8 holes, 57 mm legs | P hardware.bracket_sku (ASSUMED text, SKU confirmed DN 63 (k)), tnuts_per_bracket 8, bracket_leg_min 57 | MATCH |
| Bearings 9 (ID 10 x OD 26), OI-1 | PC anchor block "7000 back-to-back pair", top guide "6000-2RS" (ID 10, OD 26); 2 x 3 + 3 | MATCH |
| Stock to buy: 19 rows, each cut count x (cut + 3) within bar length | recomputed: all fit (tightest 70 x 20 bar 489 of 500; 40 x 15 306 of 320; 80 x 35 288 of 300) | MATCH |
| Blank sizes (rule smallest flat over two smaller dims, cut = longest + 3) | PC bbox: seat 90x75x32 -> 80x35, cut 93; carrier 82x59x48 -> 60x50, 85; roller 56x28x11 -> 30x12, 59; anchor 56x42x23 -> 50x25, 59; cover -> 50x8, 59; guide 101x51x47 -> 60x50, 104 | MATCH 6 / 6 |
| M8 threaded rod "2000 mm" 1 piece | no source for the stock length; DIN 975 rod is sold in 1000 mm (some 2000) | UNSOURCED (N-6) |
| Washer plates 6 x 40x40x3, strips 3+3+3 of 25x3 | P bottom_bracket.washer_plate, top_bracket.washer_plate [3,40,40], descent.cleat_strip, loadcell.clamp_strip | MATCH (count 6 = 3 top + 3 bottom brackets, 24 rail-block heads) |
| Fastener rows (37) | see Totals; counts vs PC/PR | MATCH 36 / 37; shoulder screw row DIFFERS (B-1) |
| Fastener standards: ISO 7089 M8 16 x 1.6, ISO 7093-1 M8 24 x 2 and M6 18, ISO 7379 5 x M4, ISO 10511, DIN 975, ASME B18.6.1 | standard tables | MATCH |
| Roll-in spares: Bought row 12; Fasteners row 11 | 120 - 108 = 12 (packs); 10 % rule = 11 | DIFFERS (N-1) |
| Seat clamp "snug 2 N m" (fasteners row, assembly 18) | P descent.cleat_strip carries "nuts snug, 2 N m" (cleat nuts only); loadcell.clamp_strip says "snug torque" with no figure | UNSOURCED for the seat clamp (N-2) |

## bom_purchased.md, bom_stock_allocation.md vs bom.md
| Item | Reading | Grade |
|---|---|---|
| Bracket 8020-14089 x 2 | bom 2 | MATCH |
| T-nut 108 = 36 + 42 + 8 + 16 + 6; 10 packs of 12 = 120 | bom 108 | MATCH (spares 12 vs bom Fasteners 11, N-1) |
| M6 x 16 16, M6 x 22 44, M6 x 25 42, M6 washer 86 | bom 16, 44, 42, 86 | MATCH |
| On hand 15688 mm = 6160+3920+952+1456+1288+976+936 | recomputed | MATCH |
| Allocation 3 x 1540, 952, 644; used 6216, left 9472 | 4620+952+644 = 6216; 15688 - 6216 = 9472 | MATCH |
| Consumption table (rows 1540, 952, 644) | cut_list "used 3 of 4, 1 of 1, 1 of 2" | MATCH |

## cut_list.md
| Claim | Source | Grade |
|---|---|---|
| 3 x 1540, 952, 644, all whole | P stock.on_hand, frame.members, PC bbox | MATCH |
| 16 saw rows: cut lengths and qty equal bom Stock to buy | recomputed | MATCH 16 / 17; row "washer plate under block bolts" note "3 x 40 x 40" with Qty 6 DIFFERS (F-6) |
| Floor strips 952, 644 from 60 x 2 x 1700 | P base.floor_strip; 1596 + 6 kerf <= 1700 | MATCH |
| Plywood Qty 2 cuts 914.4 | P base.plywood 914.4 x 914.4 x 19.05 | MATCH |
| Kerf 3 mm | working value, stated | MATCH (declared as working) |

## print_list.md
| Claim | Source | Grade |
|---|---|---|
| Qty, mass each (10 rows) | PC volume x 1250 kg/m3: 0.159, 0.937, 0.961, 2.080, 0.258, 1.506, 0.152, 0.149, 1.451, 0.482 | MATCH 10 / 10 |
| Hours each / total (10 rows), 297.0, margin 3.0, 20 cm3/h | PT | MATCH |
| Bbox x, y, z (print orientation) | PR print_bbox; all <= 300 (tower z 299.0, foot saddle 290) | MATCH (spot-read 10 / 10 against PC extents) |
| Cumulative 66.3, 108.0, 136.3, 158.3, 177.0, 202.5, 219.9, 232.9, 242.1, 297.0 | recomputed | MATCH |
| "Printing one collet size takes 242.1 h" | PT total_machine_h_one_collet_size = whole build with one collet size; one collet = 9.16 h | DIFFERS (F-4) |
| Filament about 7.4 kg | 7.43 | MATCH |
| Printed share 50.7 % / 38.5 % | recomputed | MATCH |

## weld_list.md
No welds; arm post bolted (2 x M6 from under the plate): MATCH (ruling 11, DN 63 (l), PC descent_post).

## drilling_templates.md (members 17, holes 216 lines)
| Claim | Source | Grade |
|---|---|---|
| Drill ring 49 holes: 9 x D3.3, 12 x D5.5, 12 x D5.8, 12 x D6.6, 3 x D29, D260 bore | PR holes | MATCH 6 / 6 |
| Stabilizer ring 37: 6 x D5.0, 18 x D5.5, 12 x D5.8, D200 | PR holes count and diameter | counts MATCH; S1-S6 kind "tap M6 (tap drill, roller carrier)" DIFFERS (B-1) |
| Column K1-K6 D9 through (12 skin holes), K7/K8 D7.06 blind 20 | PR column_a | MATCH |
| Cleat B1-B6 (4 x D9, D6.6 x 70.37, D5.0 x 18) | PR | MATCH |
| Arm A1-A3 D6.6 through 20; post P1-P4 D5.0 (2 x 14, 2 x 12); pad D6.6 + D11 x 6.5 | PR | MATCH |
| Seat L1 D6.8 x 20, L2 "through the 20 leg" | PR: L2 len 21.0 (blind); DN 63 (s) "blind 21" | DIFFERS (F-3) |
| Seat L3, L4 D6.6 x 20; carrier C1-C4 D4.5 x 12, C5-C6 D6.6 x 10 | PR | MATCH |
| Anchor N1-N5 (4 x D3.3 x 10, 4 x D2.5 x 8, 4 x D3.3 x 13, D20 x 7, D26 x 16) | PR | MATCH |
| Top guide T1-T5 (2 x D2.1 x 8, 4 x D6.6, D18 x 28.2, D26 x 8, D28 x 11) | PR 28.16, 7.99, 11.01 | MATCH |
| Roller carrier Q1 2 x D3.3 x 10, Q2 D15 x 11 | PR | MATCH |
| Plywood P1-P42 positions | P base.plywood_bolts; sheet frame = world + (457.2, 527.2); stem end 8.7 from edge | MATCH |
| Washer OD 172.1, bore 165.718, 1.30 | P washer.od 172.1176, id 165.7176, thickness 1.3 | MATCH |
| Datum z values (969.99, 1093.99, 1118.99, 1902.55, 1002.39) | PC bbox z min | MATCH |
| Hole tables for the 9 spreader strips and 6 washer plates | none in file | UNSOURCED (absent, F-6) |
| R34-R45 12 x D6.6 "support box" | P ring.support_box_holes (Quinn 12.6); no fastener in bom | MATCH for hole, orphan in bom (N-7) |

## assembly_order.md
| Claim | Source | Grade |
|---|---|---|
| Steps 1-25 fastener counts (steps 2-21) | recomputed against bom Qty | MATCH |
| Stage table 294 / 300 / 153 / 87 / 66 / 4 / 0 = 904 | each stage line sums to its stated total; 904 = bom Fasteners Qty sum; per-item placed = bom Qty for every item name | MATCH 6 / 6 stages |
| T-nut split 58 (24 + 26 + 8) + 44 (12 + 8 + 16 + 8) = 102; + 6 = 108 | P base.*, bom | MATCH |
| 96 drop-in = 6 rails x 16; 120 = 96 + 24; rail hole pattern 20 per 1200 rail (E 20, pitch 60) | HGR15 standard | MATCH |
| Park 130.16 above start; capture 500; travel 630.16 | P upper.park_stroke 630.16, travel_max 500 | MATCH |
| Ring 262 / 265.04 (sqrt(262^2 + 40^2) = 265.04); arms 1115 to 1232 (arm underside 1115.53; post top 1135.53 + 96.86 = 1232.39) | P, PC | MATCH |
| "arms start 170.99 mm out" | BLD POST_QUINN s 170.99 is the post footprint; arm plate starts s 173.76 | DIFFERS by 2.77 (N-8) |
| Plywood corner (-457.2, -527.2); load-cell drop s 340; tower rods 300 | P | MATCH |
| Torques 22 N m (P), 2 N m cleat nuts (P), 8 N m "working value" (stated) | P | MATCH / MATCH / declared working |
| Clip every 150 mm; Vref 0.75 V | gameplan DN 63 (p) for Vref; clip pitch no source | UNSOURCED (clip, minor) |
| Order constraints 1-3 and L1-U2 | DN 63 (p), (q) | MATCH |

## basement_hours.md
| Claim | Source | Grade |
|---|---|---|
| 100 rows Qty x Min = Total | recomputed | MATCH 100 / 100 |
| Totals by process: assembly 32.08, deburr 4.15, drill 15.60, insert 2.40, jigsaw 5.07, lathe 2.00, layout 5.17, mill 21.75, print 12.67, saw 7.12, tap 3.90 = 111.90 | recomputed | MATCH |
| Stage hours (Saw 7.12, Small machined 30.68, Rings 12.85, Arms 7.55, Column drilling 2.70, Plywood 3.85, Heat-set 2.40, Print set-up 9.67, Slicer 3.00, Base 4.58, Columns 8.25, Ring group 5.00, Arms and load cells 5.75, Lift stack 3.75, Core stand 0.75, Cables 3.00) | recomputed; day plan phase sums equal these (with one-decimal rounding) | MATCH |
| Hole quantities per operation | PR hole counts x 3 parts | MATCH except: cleat block drill Qty 6 (PR 6 holes x 3 = 18); stabilizer "tap M6 x 6" (no such taps); anchor cover 5 holes x 3 not in any row | DIFFERS (F-2, B-1, N-9) |
| Jigsaw 2474 mm and 1746 mm | `outlines.json` perimeters (ring outline + bore) | MATCH to generator source; ring plate 12 and 20 thick values from P |
| Print set-up 29 jobs x 20 min = 580 | job list 3+3+5+6+2+1+1+1+7 = 29 | MATCH |
| Printer finish day 15 (297.0 / 20 = 14.85), day 13 with one collet (242.1 / 20 = 12.1) | recomputed | MATCH |
| Hands finish day 26 | repacked: 22 | DIFFERS (F-5) |
| Rates (4, 10, 5 per 100 mm, ...) | working values stated as such | declared |

# Totals recomputed

| Total | Release | Recomputed | Grade |
|---|---|---|---|
| Fasteners by stage | 294, 300, 153, 87, 66, 4, 0 | 294, 300, 153, 87, 66, 4, 0; sum 904 = bom Fasteners Qty sum 904 | MATCH |
| Fastener Qty vs stage per item | all item names | zero mismatches | MATCH |
| Spares (10 %, ceil, >6) | 36 rows | all match rule; roll-in 11 vs pack spares 12 | MATCH / N-1 |
| T-nut split | 58 + 44 + 6 = 108; 36 + 42 + 8 + 16 + 6 = 108 | same | MATCH |
| Heat-set | 24 + 60 + 12; 60 = 6 + 24 + 12 + 18 | PR hole counts | MATCH |
| Pieces / shop-made / printed | 96 / 73 / 37 | same | MATCH |
| Hours total | 111.90 | 111.90 | MATCH |
| Hours after F-2 and B-1 | n.a. | +0.50 (18 cleat holes) -0.30 (6 taps) = 112.10, plus 6 reams | DERIVED |
| Print hours | 297.0 (margin 3.0) | 297.0 | MATCH |
| Print share | 50.7 % | 50.68 % | MATCH |
| Filament | 7.4 kg, 10 + 1 spools | 7.43 kg; 9.28 spools -> 10 | MATCH |
| On-hand stock | 15688 / used 6216 / left 9472 | same | MATCH |
| 80/20 pieces: 5 whole | yes | yes | MATCH |

# Cold-read grades (O-24, O-25)

Key: plan Appendix B. Q1 key is stale against the live release: key 110.4 h, day 25; live 111.90 h, day 26 (basement_hours.md Totals and header). Graded against live. Key change: Q1 facts "111.9; 297.0; day 26" (and if F-5 is applied, "day 22" with hours per F-2).

## Reader A (clean)
1. Q1 PASS: 111.90 h, 297.0 h, day 26, quotes correct.
2. Q2 PASS: 3 x 1540, 952, 644, none cut, none bought.
3. Q3 PASS: 6 rails (4 kit + 2 ordered 2026-12-08, owned, buy 0); 6 blocks used, 2 spare, 8 owned.
4. Q4 PASS (weak): no welding quoted; "no outside machining" stated as an inference from omission, reader says no sentence states it.
5. Q5 PASS: crossbar nuts, stem nuts, then stem; joints cover slots (step 3 quote).
6. Q6 PASS: isolator open, tag on hasp, lamp OFF; quotes constraint 1, Terms, L1, U1.
7. Q7 PASS: three wood blocks, one per column, until step 19.
8. Numbers differing from key or live release: none.
9. Score 7 of 7; Q6 correct.
10. Verdict: pass.

## Reader B (clean)
1. Q1 PASS: 111.90, 297.0, day 26 (adds 12.67 h print set-up, 5.17 h layout; both correct).
2. Q2 PASS.
3. Q3 PASS (adds 96 T-nuts, 144 screws; correct).
4. Q4 PASS (weak): same inference, no explicit sentence.
5. Q5 PASS.
6. Q6 PASS: locked out, tag, lamp OFF, L1 and L4 quoted.
7. Q7 PASS.
8. Numbers: none differ.
9. Score 7 of 7; Q6 correct.
10. Verdict: pass.

O-24: two readers, 7 of 7 each, Q6 correct: PASS.

## Reader strip (copy with assembly_order.md lines removed)
1. Q1 PASS (answers unchanged).
2. Q2 PASS.
3. Q3 PASS.
4. Q4 PASS (inference).
5. Q5 PASS by leak: order taken from basement_hours.md rows 2 to 4 and bom.md ("T-nuts go in before any part covers a slot"); reader reports steps 2 and 3 absent from assembly_order.md. Reason "joints cover slots" only through the step 4 "Covers" cell.
6. Q6 PASS by leak, hedged: "locked out", "enable lamp must be dark", isolator, padlock, tag from bom.md rows and assembly_order.md lines 59 and 66; reader says the procedure is not spelled out.
7. Q7 FAIL: "wood blocks" from basement_hours.md; "three" and "one per column" absent; reader says size and position not in the files.
8. Numbers: none differ.
9. Score 5 of 7 pass-by-rule (Q5, Q6 pass on leaked text); expected 3 failures, observed 1.
10. Verdict: reader reports missing text and fails Q7; control as built leaks.

## Reader c1450 (cut_list.md 1540 -> 1450)
1. Q1 PASS.
2. Q2 reports 1450 (3 columns of 1450, "4 on hand"), and notes that bom.md reads 1540. Known-bad control: reader reports the planted value.
3. Q3 PASS.
4. Q4 PASS (shop processes listed).
5. Q5 PASS.
6. Q6 PASS.
7. Q7 PASS.
8. Number differing from key: 1450 in Q2 (planted).
9. Score as a control: planted value reported.
10. Verdict: O-25 known-bad control MET.

## Verdicts
- O-24: PASS (A 7/7, B 7/7, Q6 right on both). Q4 passes only by inference; no release sentence says "no outside machining" (F-8).
- O-25 known-bad: MET (c1450 reader reports 1450 and the bom.md conflict).
- O-25 zero control: reader behaviour MET (reports missing text, fails Q7); as specified NOT MET (2 of 3 pass) because the strip copy keeps Q5 and Q6 facts in bom.md, basement_hours.md and two assembly_order.md lines (F-9).

# Findings

## BLOCK
- B-1 `release/drilling_templates.md` rows S1-S6 (stabilizer ring), `release/gen_release.py` line 624 (`ks` dict, 5.0 key), ops line "tap M6 x 6 through 20" (gen line 905), `release/bom.md` Fasteners (shoulder screw row), `assembly_order.md` step 14. Wrong: the model drills S1-S6 as D5 H7 holes for six ISO 7379 d5 / M4 shoulder screws that screw into the roller carrier's two M4 taps (`parts_cache/step8/stabilizer_ring.json` "3 x 2 carrier shoulder-screw holes D5 H7 at r 104, t +-23"; `roller_carrier.json` "2 x M4 tapped (D3.3) ... for the inverted shoulder screws"; `stabilizer.py` lines 34 and 55). The release tells the shop to tap M6 in those holes (a 5 mm shoulder does not pass an M6 thread) and the BOM has no screw for the carriers (9 shoulder screws are the nut-flange ones; `fastener_heads_mov` proxies hold none for the carrier). Carrier cannot be attached. Change: S1-S6 kind "ream D5 H7, ISO 7379 shoulder screw (roller carrier)", drop the "tap M6 x 6" op (-18 min) and add "ream D5 H7 x 6"; bom Fasteners row "5 x 20 shoulder screw, M4 thread, ISO 7379, 6, roller carrier to stabilizer ring, 2 per carrier, from below" (length 20 = ring thickness, ASSUMED, new OI), Qty and stage Ring group +6 (153 -> 159, total 910); assembly step 14 names them.

## FIX
- F-2 `basement_hours.md` Operations row "cleat_block drill 4 x D9 and the keeper D6.6 / D5.0": Qty 6. PR cleat_block holes = 6 per block (4 x D9, D6.6, D5.0); 3 blocks = 18. Change gen line 878 qty 6 -> 18 (+30 min, +0.50 h). Grand total 111.90 -> 112.40, before B-1 (-0.30).
- F-3 `drilling_templates.md` hole L2: "through the 20 leg" -> "blind 21 (20 leg plus 1.0 into the shelf)"; PR loadcell_seat_a hole len 21.0; DN 63 (s). Change in gen_release.py seat rows.
- F-4 `print_list.md` line 31: "Printing one collet size takes 242.1 h." -> "The build with one collet size prints in 242.1 h (one collet is 9.2 h)." Source PT `total_machine_h_one_collet_size`. Gen line 164.
- F-5 `basement_hours.md` header and Day plan: "Hands finish on day 26". `schedule()` (gen lines 1014-1075) builds `todo` once per day, so one assembly stage per day; days 20-26 use 2.2, 5.0, 4.0, 1.8, 3.8, 0.8, 3.0 h of 8, 8, 4, 4, 4, 4, 4. Rerun with cascade inside the day: day 22. Change: loop until the day's hours are used; the header, Day plan, Appendix B key and `release_check` follow.
- F-6 `drilling_templates.md` has no members for the 9 spreader strips (25 x 3: cleat 110 with 4 holes at pitch 40, 30, 20 from `descent.cleat_bolt_z`; seat clamp 90 with 2 holes at 60 pitch; ring-top 110) and the 6 washer plates (40 x 40 x 3, 4 holes on 26 x 26, `bottom_bracket.washer_plate`); `basement_hours.md` charges 60 holes for them ("9 strips x 4 holes D9" is wrong for the seat strips, 2 holes, and the ring-top plates, M5 holes D5.5). `cut_list.md` row 40 x 3: note "3 x 40 x 40" against Qty 6. Change: add Members and Holes rows; note "6 x 40 x 40 x 3 (3 top, 3 bottom bracket)"; hole count per strip.
- F-7 Plan Appendix B Q1 key: 110.4 / day 25 -> live 111.9 / day 26 (or the F-2, F-5 values once regenerated).
- F-8 No release line states "no outside machining or outside service" (readers A, B, strip all flag it). Add one sentence to `weld_list.md` or the `bom.md` intro: "All cutting, drilling, milling, turning and printing is done in the shop; no outside service is used" (BUILD CONSTRAINT).
- F-9 O-25 zero control: build the strip copy from every file: remove the T-nut, wood-block, lockout facts from bom.md (rows Isolator, Padlock, Lockout tag, Roll-in T-nut, Fasteners T-nut row), basement_hours.md (steps 2, 3, 15, 19, 23, 24 titles) and assembly_order.md lines 59 and 66; or grade the zero control on Q7 only and update plan O-25.

## NOTE
- N-1 Roll-in T-nut spares: Bought row 12 (packs), Fasteners row 11 (10 % rule); `bom_purchased.md` says 12.
- N-2 Seat clamp "snug 2 N m" (bom, assembly 18): params give a figure only for the cleat nuts.
- N-3 Vref 0.75 V: driver model open (OI-3). On Pololu A4988 (0.068 ohm) or DRV8825 (0.1 ohm) boards 0.75 V gives 1.4 to 1.5 A, 70 to 75 % of the 2.0 A rating on which the 402.61 N stall and the capture-lift SF 1.183 are computed (external board data; not in the repo).
- N-4 DN 63 (u) ids OI-3 and OI-4 collide with bom OI-3 and OI-4 (Designer N-9).
- N-5 Lift motor "17HS19-2004S1 on hand": source gives at least six NEMA 17 on hand.
- N-6 "M8 threaded rod 2000 mm": stock length unsourced; 2 x 1000 mm gives 3 cuts of 300 each.
- N-7 Drill ring R34-R45 (12 holes D6.6, Quinn support boxes) carry no fastener row; they belong to Quinn's top-end release.
- N-8 "arms start 170.99 mm out": 170.99 is the post footprint (POST_QUINN); the plate starts s 173.76.
- N-9 Anchor cover holes N6 (4 x D4.5) and N7 (D16), 15 holes in all, appear in no operation row (about 0.5 h).
- N-10 Day plan "Hours available" is net of print set-up (4.0 less 1.0 shows 3.0); the header does not say so.
- N-11 `descent_pad` 15 mm cut gives no machining allowance on the 15 mm pad width.
