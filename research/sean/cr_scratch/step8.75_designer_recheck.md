SIGNED

# Step 8.75 Designer re-check of release/

Read: release/assembly_order.md, bom.md, cut_list.md, basement_hours.md (Day plan, Totals), print_list.md, weld_list.md, drilling_templates.md, templates/descent_arm_template.png; step8.75_engineer_revision_rel.md, step8.75_engineer_consolidate2.md; DN 63 (q), (v) to (x).

## Verdicts

| Id | Verdict | Evidence in the current release |
|---|---|---|
| BLOCK-1 wood blocks | CLOSED | Step 15, order constraint 3, Terms and bom Stock row all give 3 blocks 60 x 60 x 470 at 210, 250, 330 deg, ring underside 489, minimum 482.4. Set blocks, lift group on, then rail blocks. Steps 16 to 18 repeat "stays on the wood blocks"; step 19 takes them out. Matches DN 63 (v) 1. |
| BLOCK-2 step 23 electrics | CLOSED | Board, 4 wood screws, 17 mm outboard of the cell box, inside the DN 63 (x) block x 227 to 447, y -390 to -170. Supply, isolator, drivers, lamp, motor cables, home switches and Sean's controller (STEP/DIR/EN) are all placed and routed. 120 min. bom rows: controller, wire, supply, isolator, padlock, tag, board, wood screws, OI-3, OI-4. Electrics are not in the 3D model, as DN 63 (x) says. |
| FIX-1 step 15 order, washer plates | CLOSED | Order is blocks, group, plates in 6 flange pockets, rail blocks (24 M4 x 16). Step 14 says "ring-top strip". |
| FIX-2 anchor block order | CLOSED | Step 18 bolts anchor blocks to carriers on the bench (12 M4 x 20); step 19 places the cover only. |
| FIX-3 match-drill after base frame | CLOSED | Day plan: Base frame days 15 to 16, Plywood match-drill days 16 to 17, Base on the plywood day 17. |
| FIX-4 column drilling before column prep | CLOSED | Column drilling days 17 to 18, Column prep from day 18; step 10 cites the M8 taps. |
| FIX-5 lamp ON then OFF | CLOSED | Constraint 1, Terms, steps 24, L1, U1 all read ON, open isolator, tag and padlock, lamp goes OFF. |
| FIX-6 column retention | CLOSED | Step 12 strap or clamps; bom Bought row, owned. |
| FIX-7 phase codes | CLOSED | Phase column removed; ten unique stage names match the day plan; 19/20 either-order note present. |
| FIX-8 terms | CLOSED | jig axis, columns a/b/c, cleat block, anchor block, tower cap, lift nut, wood block, washer plate, strip, controller, electrics board, mesh pointer, "four different things" sentence all present. |
| FIX-9 profile name | CLOSED | cut_list reads "60 x 60 profile". |
| FIX-10 plywood qty, plate note | CLOSED | Qty 1; "6 plates 40 x 40 x 3". |
| FIX-11 T-nut spares | CLOSED | 16 on Bought and Fasteners rows (10 packs of 12 = 120 less 104). |
| FIX-12 rail status | CLOSED | "owned 4, ordered 2"; key allows the split. |
| FIX-13 duplicate rows | CLOSED | "bought on the Bought row, not an extra purchase" on Tr14x3 and T-nut rows. |
| FIX-14 test plan values | CLOSED | jig_test_plan.md T-09 reads live 114.17 h; Q1 reads live from Totals and Day plan. |
| N-10 "enable lamp" wording | OPEN, non-gating | Release still says "enable lamp" in 9 places in assembly_order.md and 1 in bom.md; Engineer correction 7 deferred the rename to release_check.py and tests O-15, O-17, O-21. The Terms line defines it as lit while the drivers are powered, and every procedural use states the ON/OFF transition, so the build and the lockout are unambiguous. Fix when the manager_close item 10 pass runs: rename to "power lamp" in gen_release.py (assembly_order, bom Cell box row), release_check.py `check_assembly` phrase list, tests O-15, O-17, O-21 and the plan key, in one pass; regenerate. |

DN 63 (q) scope holds: no fixture or special tool named; two people handle heavy pieces; the three order constraints (lockout and lamp, T-nuts before covers, wood blocks) are present. Other prior notes: N-1 (cascade, day 23), N-2, N-3, N-4, N-5 (Jobs column), N-7 (diameters in labels; arm edge A label no longer clipped) are closed.

Cross-checks run by hand: fasteners by stage sum 114 + 168 + 282 + 18 + 159 + 87 + 66 + 4 + 16 = 914; roll-in T-nuts 58 + 40 = 98 plus 6 = 104; day plan last day 23 matches the header and Totals; hands 114.17.

## Notes

- N-6 stays open outside this step: drilling_templates.md still labels R34 to R45 "working value" until Quinn 12.6.7 closes.
- DN 63 (u) in the gameplan says OI-3 and OI-4 closed; bom.md carries OI-3 (driver Vref check) and OI-4 (electrics block footprints) as open. The gameplan line needs the item names ("home switches", "padlock") instead of the OI numbers.
- Wire, cable and clips have one BOM row (owned); no length is stated. Sean's call.
- Consolidate2 question 1 (electrics board rectangle) is settled by DN 63 (x): the 220 x 220 block.
- Step 16 post torque "8 N m (a working value)" is unmarked in the Fasteners table; harmless, at-bench value.
