# Step 12.6.7 release generators (Wave B lane 4), The Engineer

## Result

`release/topend/gen_topend_release.py` is written. The dry run on today's cache (0 of 36 records in `parts_cache/topend/`; the other lanes are still building) writes all seven files into `release/topend/_dryrun/`, and `read_tables` parses every table. On the dry run TE-L1, L2, L3, L4, L5 and L7 pass and TE-L6 fails on three rows, all for one reason: `results/probes/topend.json` does not exist yet. A second run on synthetic records (shaped like `syn_rec`, with qty and make from the part list) gives the same result and sums 73.50 h of top-end printing.

## Generator

| Item | Value |
|---|---|
| Real run (E3) | `python release/topend/gen_topend_release.py`; needs every PARTS record, else prints `GEN_TOPEND_FAIL missing records` and exits 1; writes `release/topend/*.md` and `results/topend/print_time.json` |
| Dry run | `--dry-run`; a part with no record takes its row from the Detail 12.6 part list (Basis column `plan`); writes `release/topend/_dryrun/*.md` and `_dryrun/print_time.json` |
| Sean imports | `release_check`: read_tables, num, on_hand, allocation; `gen_release`: table, RATES, spares; `print_plan`: LINE_W, RATE, BRIM_CM3. No Sean file edited |
| Files | bom.md, cut_list.md, print_list.md, drilling_templates.md, basement_hours.md, assembly_order.md, renders.md (index of `output/topend/renders/*.png`) |
| Ids | TB bom, TC cut, TP print, TD drilling, TO operations, RT rates, TA assembly, TR renders; every table has `Id` and `Cache part` |

How the generator builds each table:
- **bom.md** has five tables: Built parts, Bought parts, Proxies, Fasteners and pins, Stock. Qty is the record count: instances for built parts, `qty` (or the instance count) for bought parts and proxies. Spares sit in their own column (balls 8, bushings 2, Sean's 10 % rule on fasteners), so TE-L2 sums count the build quantity only. Fasteners use Cache part `te_fast` or `te_pinion.cross_pin`. Stock rows use `stock:<pid>`. Those names are not PARTS ids, so their rows stay out of the per-part sums.
- **Stock column.** Each line is marked on hand, Sean-allocated or to buy.
  - 30-6060: `bom_stock_allocation.md` shows Sean's X 952 and S 644. The top end draws none of the 15688 mm on hand.
  - NEMA 17: DN 45 says at least 6 on hand. Sean's liftmotor takes 3 (read from his `release/bom.md` Bought row), which leaves 3 for the top end.
  - Marked on hand: NEMA 23 (part list), 16 A/F hex, PTFE and M3 to M6 screws and nuts (DN 32 (e), (f), (h)).
  - Everything else is to buy, with the note "buy-list walk at 12.6.8; nothing ordered before it".
- **print_list.md.** Material is PETG or CF-PC; the bevels and pinions carry the reason "DN 32 (b)".
  - Hours are worked out per instance with Sean's print_plan rule: (V f + brim) / RATE. The extruded fraction f comes from the shell when the record or probe carries `area_mm2`. Otherwise it is Sean's plan ratio 0.313 (extruded / solid from `results/step8_print_time.json`).
  - The TOTAL row equals the sum of hours x qty and the `total_h` in print_time.json.
  - One line reads "Sean's jig 297.0 h plus the top end X h: Y h on the one printer".
  - The Fits column checks 360 for round parts and 300 for the rest (DN 32).
- **drilling_templates.md.**
  - Ring holes: four rows, the existing `ring.support_box_holes` in the lobe frame at Ø6.6 for lobes 90, 210 and 330. Under the F2 choice (pad, `te_box.pad_r_out` 262) there are no new ring holes. The template says so, and Sean's drill_ring is not edited. A `te_box.ring_holes_*` key would add rows marked "Sean's ring: new hole".
  - Hand-drilled holes:

| Part | Hole | Qty | Position / method |
|---|---|---|---|
| te_rod | Ø3 cross hole | 1 | 12.00 from the top end |
| te_stub_shaft | Ø3 | 6 | through the printed pinion hub at assembly, 35.36 from the toe end |
| te_planet_pin_in | tap drill 3.3, M4 x 10 | 5 | lower end, on the axis |
| outer_barrel (R14 part) | Ø4 | 6 | through the printed cup and plate holes, stop at r 73.0 |

  - D is taken from the probe's `hole_d` when it is there.
- **assembly_order.md** has 24 steps.
  - Steps 1 to 14 build the back-cap stack on the bench in the BC order, with BC 1 (aft shim) and BC 8 and 9 (measure, grind, bottom shim) removed. Step 4 seats the sun on its spider cone, with no shim and no float measurement.
  - Steps 15 to 24 go onto the ring in the Detail 12.6.7 order: bushings, boxes, drill pinions and shafts, flange on the cup, balls, iris bevel, and the group lowered through the Ø260 bore (cup Ø236). Then the iris pinions go in radially, then the rod and the iris flange on its 6 dowels, then couplings and motors.
  - A pinch-point operating rule follows the steps: unplug the motor supply before a hand goes into a box sector, onto a bevel or onto a pinion; with the supply connected, hands stay out of r 137 to 178, z_F -11 to 39 at each lobe.
  - There are no qualification, proof or pull tests.
- **basement_hours.md.** Rates are Sean's (RATES subset) plus a PTFE disc rate of 5 min (ASSUMED). The operations cover saw, knife, drill, tap, print set-up and every assembly step.

## Dry run

| Check | Dry run (0 records, plan basis) | Synthetic records |
|---|---|---|
| read_tables | bom 5 tables (21 / 13 / 2 / 9 / 3 rows), print 19, cut 3, drilling 4 + 4, assembly 24, basement 6 + 33 | same |
| TE-L1 | PASS | PASS |
| TE-L2 | PASS (no records: qty unchecked) | PASS |
| TE-L3 | PASS | PASS |
| TE-L4 | PASS (0.00 h, no volumes) | PASS (73.50 h) |
| TE-L5 | PASS | PASS |
| TE-L6 | 3 errors: te_rod, te_stub_shaft, te_planet_pin_in D not among probed diameters [] (probe absent) | same |
| TE-L7 | PASS | PASS |

`pytest tests/test_topend.py -m s7`: 8 ctrl_ pass. All 8 TE-L tests are red with MISSING `release/topend/` (12.6.7), because the real run waits for E3.

## TE-L coverage at E3

- TE-L1, L2, L3, L4, L5, L7: the generator satisfies them once every record exists. It reads `make`, `qty`, `instances` and `material` with the same rules the tests use.
- TE-L6:
  - The ring rows pass from params.
  - The three te_ hand-drilled rows pass only if 12.6.4 models those holes so `probe_topend.py` records them in `hole_d`: Ø3.0 in te_rod, Ø3.0 in te_stub_shaft, and Ø3.3 (or Ø4.0) in te_planet_pin_in. The generator code alone cannot make these rows pass. If a build leaves a hole out, the row keeps the DECLARED diameter and TE-L6 fires.
- TE-L8: Designer Wave 2, manual. Not in my code.

## Proposals

To the 12.6.4 build lanes (no test change):
- Model the Ø3 cross hole in te_rod at z_F 19.91.
- Model the Ø3 cross hole in each te_stub_shaft at r 173.08.
- Model the M4 tap hole in te_planet_pin_in as Ø3.3 x 10 deep at the lower end.

To the Software Engineer (test plan, no edit made):
1. TE-L2 and the `te_fastener_heads` proxy.
   - TE-L2 compares the bom qty with `qty` or the instance count of the proxy record.
   - A Part::Feature proxy built on Sean's pattern may carry one instance holding many solids, so its count does not track the fastener count.
   - Proposal: the plan states that the proxy bom row carries the record's count and that fastener sizes and counts sit in rows with Cache part `te_fast`. The test stays as it is.
2. TE-L6 rows on bought parts.
   - te_planet_pin_in is bought, and its tapped hole is a basement operation.
   - If 12.6.4 models the pin as a plain cylinder, TE-L6 fires on that row.
   - Proposal: keep TE-L6 as written and bind 12.6.4 to model the tap hole (above). The alternative is to restrict the te_ row check to parts whose probe instance exists. That weakens the test, and I do not recommend it.
