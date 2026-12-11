## Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "Stand bolts to 4 come from params via G; the release follows when G lands" | `base.stand_node_bolts` already holds 4 positions at generation time. The release reads 4 (M6 x 22 total 40, fender washers 82, roll-in T-nuts 104 with 16 spares). One literal "8 for the stand receiver" and one "(8)" in `gen_release.py` read the count from `N["stand"]` now | MEASURED |
| 2 | Electrics board "free area x 225 to 440, y -330 to -250" with the Designer's board "300 x 200" | The free area is 215 x 80. A 300 x 200 board does not fit. The board is stated as 215 x 80 at most (cut to the parts); a 24 V, 6 A supply plus isolator plus three drivers may not fit 215 x 80. Open item OI-4 (check the supply footprint before it is bought) | DERIVED |
| 3 | Wood blocks "one per column" (old text, test O-08 regex) | DN 63 (v) 1 puts the blocks at 210, 250 and 330 deg under the stabilizer ring annulus. They are not one per column. The release says "three wood blocks at azimuths 210, 250 and 330 deg" and does not say "one per column" | DECLARED |
| 4 | "Hands finish day 26" (FC F-5 repack: day 22) | New generator: day 23, 114.17 h. Cascading inside the day plus the added work (18 cleat holes +0.50 h, 120 min step 23 +1.00 h, anchor cover holes +0.63 h, holder taps +0.20 h, ream/tap swap +0.10 h, strip and plate rows -0.15 h) and the new order rules (match-drill after steps 2 to 5, column drilling before column prep, stand receiver print before step 8) move it to 23, not 22 | DERIVED |
| 5 | "Seat clamp snug 2 N m unsourced" (FC N-2) | `loadcell.clamp_bolt_s` source reads "clamp torque snug, 2 N m (about 1.25 kN preload)". The FC read `loadcell.clamp_strip` only. The Fasteners row now cites `loadcell.clamp_bolt_s` | MEASURED |
| 6 | "Keep a hidden phase key only if a test needs it" | None kept. The Phase column is gone from the Steps table; the day plan and the Operations table print stage names. The tests that indexed `phase` or `A\d` (T-11, T-12) were mid re-key during my first run (`ValueError: 'phase' is not in list`) and pass in the second run | MEASURED |
| 7 | Release word "enable lamp" (Designer N-10: rename "power lamp") | Not renamed. `release/release_check.py` (`check_assembly` phrase list) and tests O-15, O-17, O-21 and the plan key on "enable lamp". Rename needs the same pass in `release_check.py` and T's files | MEASURED |

Tags: MEASURED (read from a file or a run), DERIVED (arithmetic on measured values), DECLARED (params, standard or ruling).

## Findings closed

Source column: D = step8.75_designer_release.md, FC = step8.75_fact_checker_release.md, L = step8.75_loftsman_review.md, T = step8.75_topologist_review.md. Generator lines are in `release/gen_release.py`; every value below is produced by the generator.

| Id | Change | Old | New | Source |
|---|---|---|---|---|
| D BLOCK-1 | Wood blocks: height, position, order, Terms, stock row | "three wood blocks, one per column", no height | Step 15: three blocks 60 x 60 x 470 at azimuths 210, 250, 330 under the stabilizer ring annulus (r 100 to 165), ring group set on them, stabilizer ring underside 489 above the floor (minimum 482.4). Order constraint 3 and Terms carry the size. Stock to buy row "Wood 60 x 60, 3 x 470 mm, shop stock" | DN 63 (v) 1; constants `WOOD_*` (470 DECLARED, 489 = plywood 19.05 + 470 DERIVED, 482.4 MEASURED per Designer probe) |
| D BLOCK-2 | Step 23 electrics, controller | lamp and isolator "beside" the box, no mount, 60 min | Electrics board (4 wood screws, 15 mm outboard of the cell box, x 225 to 440, y -330 to -250); isolator, supply, drivers on it (12 wood screws #6 x 1/2); lamp in the cell box on the load side; motor and home-switch leads routed down each column with the load-cell lead; STEP/DIR/EN from Sean's controller; 120 min. Bought rows: Step/direction controller (owned, user's, not modelled); Stock rows: electrics board. Fasteners rows: wood screws for board and parts. Steps 24, 25 and L4, U1 name the controller | DN 63 (v) 2, 3 |
| D FIX-1 | Step 15 order, washer plates placed | rail blocks bolted, then group set down; no step places the 6 plates | Blocks set down, group lifted on, 40 x 40 x 3 plates in the 6 bracket flange pockets, rail blocks slid up and bolted (24 M4 x 16). Step 14 text names "ring-top strip" | D |
| D FIX-2 | Anchor block before step 18 | step 19 "anchor block and cover on the carrier" | Step 18: bench-bolt each anchor block to its carrier wall (12 M4 x 20), seat, cell, carrier-and-anchor unit. Step 19: cover only. Step 18 lists `anchor_block` | D |
| D FIX-3 | Day plan: match-drill after the base frame | Plywood match-drill ran before steps 2 to 4 (days 15 to 16) | Stages Base frame (steps 2 to 5), Plywood match-drill, Base on the plywood (steps 6 to 8). Step 5 renamed "Set the base bottom up and transfer the plywood marks" | D |
| D FIX-4 | Column drilling before column prep | Column drilling after Column prep started | Scheduler rule: Column drilling (with the M8 taps) before Column prep. Step 10 text says the taps were cut in the column drilling stage | D |
| D FIX-5 | Lockout reads lamp ON to OFF | "lamp reads OFF" | L1, U1, step 24, order constraint 1 and the Terms line: lamp ON, open the isolator, tag and padlock on the hasp, lamp goes OFF. L4 removes padlock and tag | D |
| D FIX-6 | Step 12 retention; BOM row | "hold each column plumb" | Ratchet strap or two spring clamps per column; Bought row "Ratchet strap or spring clamps", 3, owned | D |
| D FIX-7 | Phase codes | Phase column A0 to A8; A2/A3 both "Columns" | Phase column removed. Ten unique stage names: Lay out, Base frame, Base on the plywood, Column prep, Stand columns and tie ring, Ring group, Arms and load cells, Lift stack, Core stand, Cables and dry run. Note under Steps: 19 and 20 either order, 20 needs 16 only | D |
| D FIX-8 | Terms | missing | jig axis, columns a/b/c, cleat block, anchor block, tower cap, lift nut, wood block, washer plate, strip, controller, electrics board; mesh "(Quinn's drive top end, release/topend/)"; "four different things" sentence | D |
| D FIX-9 | "30 x 60 profile" | cut_list.md rows 11 to 13 | "60 x 60 profile" | D |
| D FIX-10 | Plywood cut count, washer-plate note | Qty 2 vs 1 cut; "3 x 40 x 40" for 6 | Qty 1; "6 plates 40 x 40 x 3 (3 top bracket, 3 bottom bracket)" | D |
| D FIX-11 | T-nut spares | 12 (Bought) and 11 (Fasteners) | one value: 16 (10 packs of 12 = 120 less 104) on both rows | D, FC N-1 |
| D FIX-12 | Rail status | "owned (2 of the 6 ordered ...)" | "owned 4, ordered 2 (ordered 2026-12-08)"; the status key allows a split | D |
| D FIX-13 | Duplicate rows | Tr14x3 and T-nut on two tables each | Note cells "bought on the Bought row, not an extra purchase" | D |
| D N-2 | Lead screw before top guide | not ordered | step 19 text | D |
| D N-3 | Heat-set inserts placement | no step | "Order and access" sentence: set in the shop before step 10 and step 14 | D |
| D N-4 | "KRE32 studs" | step 14 | "track roller studs" | D |
| D N-5 | Jobs per print row | absent | Jobs column in the Print order table, 29 in all | D |
| D N-7 | Templates carry no diameters; arm edge A clipped | labels R1, S1, A1 | labels "R1 D3.3", "S1 D5", "A1 keeper D6.6"; edge A label right-aligned (image checked) | D |
| D N-1 | Idle hands from one stage per day | days 20 to 26 at 2.2 to 5.0 h | Cascade within the day; finish day 23 stated in the header and the Day plan text | D, FC F-5 |
| FC B-1 | Roller carrier holes | S1 to S6 "tap M6 (tap drill)", "tap M6 x 6" op | S1 to S6 "ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier"; op "ream 6 x D5 H7" 6 x 4 min; Fasteners row "5 x 20 shoulder screw, M4 thread, ISO 7379, 6" (length 20 = ring thickness ASSUMED, OI-14); step 14 places them; Fasteners by stage Ring group 153 to 159 | FC B-1, `stabilizer.py` l.34, l.55 |
| FC F-2 | Cleat block drilling hours | Qty 6 | Qty 18 (6 holes x 3 blocks), +30 min | FC F-2 |
| FC F-3 | Seat hole L2 | "through the 20 leg" | "blind 21 (the 20 leg plus 1.0; Design Note 63 (s))" | FC F-3, DN 63 (s) |
| FC F-4 | Print list collet sentence | "Printing one collet size takes 242.1 h." | "The build with one collet size prints in 242.1 h (one collet is 9.2 h)." | FC F-4 |
| FC F-5 | Finish day packing | one stage per day, day 26 | cascade, day 23 (see correction 4) | FC F-5 |
| FC F-6 | Hole tables for strips and plates | none; ops row "9 strips x 4 holes D9, 6 plates x 4 holes D4.5" (60 holes) | Members and Holes for cleat strip (4 x D9), seat strip (2 x D9), ring-top strip (4 x D5.5 on the top bracket foot pattern), washer plate (4 x D4.5 on 26 x 26); ops rows 12 + 6 + 12 + 24 = 54 holes | FC F-6; `params` cleat_bolt_z, clamp_bolt_z, `step8col.TOP_FOOT_ST` |
| FC F-8 | No outside machining line | absent | weld_list.md: "no welding and no outside machining: all cutting, drilling, milling, turning and printing is done in the shop" | FC F-8 |
| FC N-1, N-6, N-9, N-10 | T-nut spares one value; M8 rod stock; anchor cover holes; hours net of print set-up | 11 / 12; "2000 mm"; absent; unsaid | 16 on both rows; "2 x 1000 mm" (3 cuts per bar); ops row 15 holes; sentence in the Day plan | FC |
| FC N-2, N-3, N-8 | Seat clamp torque, Vref, arm start | | seat clamp cites `loadcell.clamp_bolt_s`; OI-3 asks the driver datasheet to confirm Vref gives 2.0 A; "arm posts start 170.99 mm out (the arm plates 173.76 mm)" | FC |
| L F-5 | link_socket print orientation | "pipe bores along printer Z" | "insert face (the face with the four D6.4 bores) on the bed, pipe bores opening upward along printer Z" | L F-5 |
| L F-6 | Holder tapped D5.0, no insert | Fasteners "holder 4 x D5.0 tapped"; no op | Fasteners Where: "4 x M6 tapped D5.0 x 12 deep cut directly in the printed holder (no insert)"; step 21 taps by hand; ops row tap 4 x 3 min; OI-20 | L F-6 |
| T BLOCK-1 | Stand bolts | 8 | 4 (read from params) | DN 63 (v) 4; see correction 1 |

## Not applied, with reason

| Id | Reason |
|---|---|
| D FIX-14, FC F-7, F-9 | `research/sean/jig_test_plan.md` (Appendix B Q1, T-09) and the O-25 strip control are T files. New live values: hands 114.17 h, day 23, print 297.0 h |
| D N-6, FC N-7 | Quinn 12.6.7 not closed; R34 to R45 remain "working value" |
| D N-9, N-10 | N-9 is a gameplan line (DN 63 (u) OI numbers). N-10 see correction 7 |
| D N-8, FC N-4, N-5, N-11 | no change requested (N-8) or no source to settle (N-4 driver model, N-5 owned motor model, N-11 pad allowance) |
| L N-7 (reamers), N-8 (print orientation notes) | outside the two release-text items named in the brief |
| T FIX-1 to FIX-7, NOTE-1 to NOTE-3 | geometry or sweep items (G) |

## Files written

`release/gen_release.py`, `release/assembly_order.md`, `basement_hours.md`, `bom.md`, `cut_list.md`, `drilling_templates.md`, `print_list.md`, `weld_list.md`, `release/templates/drill_ring_template.png`, `stabilizer_ring_template.png`, `descent_arm_template.png`, `bom_purchased.md` (regenerated from `build_parts/bom_tools.py`; 3 lines change with the 4 stand bolts). `bom_tools.py` and `bom_stock_allocation.md` need no change (stock allocation regenerates identical).

Generator result: `GEN_OK hands 114.2 h ... hands last day 23; print end day 15; waiting days 0`. Hands 111.90 to 114.17 h. Fasteners by stage 904 to 914 (+6 carrier shoulder screws, +4 board wood screws, +12 part wood screws, -12 for 4 stand bolts: M6 x 22 -4, washers -4, T-nuts -4).

## Runs

- `release/release_check.py`: exit 0, 0 failures, 31 built parts.
- `pytest tests/test_release_check.py tests/test_release_rows.py tests/test_params_bom.py` (first run, 469 s): 29 failed, 472 passed. Second run on `test_release_check.py` and `test_release_rows.py` after my K-18 fix and T's re-key: 14 failed, 274 passed. Remaining reds, each with its cause:
  - `test_K10` and `zero_green[K10-*]` (6): the shoulder check sums every "shoulder screw" row (9 nut-flange + 6 carrier = 15) against 9 head proxies in the probe. The carrier screws have no head proxy (FC B-1: BOM follows the model). Fix: G adds 6 carrier shoulder head proxies, or T limits K-10 to the nut-flange row.
  - `test_T14`, `zero_green[T14-*]` (4), `bad_red[T14-waterjet-vendor]`: `SERVICE` flags "outside machin" in the line the brief requires ("no outside machining"). `NEG_SERVICE` lacks "no outside machining". T adds it.
  - `test_O10`: step 23 names wood screws (#6, no M size), so the "count x size" token rule fails. T exempts wood screws from `FASTENER_STEP`.
  - `test_params_bom.py::test_P7_keys_the_cad_tests_read_exist_or_are_declared_gaps`: five keys (`jackscrew.lead`, `jackscrew.mean_diameter`, `jackscrew.thread_half_angle`, `liftload.core_mass_capture`, `jackscrew.count`) read by `test_step8_parts.py` are missing from params; not a release item (G or T).

## For G

- Carrier shoulder screws: add 6 head proxies (ISO 7379 5 x 20, from below through the stabilizer ring) to `fastener_heads_mov` so K-10 can read 15 and the sweep sees them.
- `params.yaml`: `base.stand_node_bolts` source text still says "8 x M6 ... 543 N per bolt (SF 3.76)"; recompute for 4 bolts (Loftsman B-1).
- Free area for the electrics board is 215 x 80 and is a release constant (`BOARD_X`, `BOARD_Y`); a model key would let both agree.
- Template and release read `step8col.TOP_FOOT_ST` (s 198 / 214, |t| 47.35) for the ring-top strip holes; a change there moves RS1 to RS4.

## For T

- `test_release_rows.py` O-08 regex requires "one per column"; the blocks are at 210, 250, 330 deg.
- K-10, T-14 and O-10 as above. O-10 also: step 23 text carries "4 wood screws" and "12 wood screws #6 x 1/2".
- Plan Appendix B Q1 key and T-09: hands 114.17 h, print 297.0 h, finish day 23. Bom rows now include: Step/direction controller, Ratchet strap or spring clamps, Wood 60 x 60 (3 x 470), Electrics board, 5 x 20 shoulder screw (6), wood screw #6 x 1/2 (12).
- Stage names replace the Phase column; day plan labels equal the Stage cells exactly (ten stage names; shop work names: Slicer pass, Saw cuts, Small machined parts, Rings, Arms, Column drilling, Plywood match-drill, Heat-set inserts, Print set-up).
- O-25 zero control: strip copy still keeps T-nut, wood-block and lockout facts in bom.md, basement_hours.md and assembly_order.md (FC F-9); grade on Q7 only or strip every file.
- Wire, cable clips and cable length have no BOM row (the load-cell route had none before; steps 22 and 23 now route 3 motor cables and 3 switch leads too). Sean's call whether to add a row.
