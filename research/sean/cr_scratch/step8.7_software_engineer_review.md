# Step 8.7.1 review: release_check.py and tests/test_release_check.py (fb07efc)

## Corrections to the brief
- None to the commit or file names. `release_check.py` already takes `--dir RELEASE_DIR` (and `run_all(rel)`), so no edit to it was needed. Copies hold only release/*.md; the check still reads parts_cache, output/step8, params.yaml, results/ and bom_stock_allocation.md from the real root (MEASURED).
- Baseline: the real release gives 0 failures in 7 families, 30 built parts read; `pytest tests/test_release_check.py` 22 passed (MEASURED). Red log: 11 failures, 7 of 7 families (MEASURED).
- Mutation copies: D:/Unleashed Robotics/_scratch/cutjig/open4/s87/m/ ; driver mut.py, mut2.py there. release/ untouched.

## Mutation table (each run: `release_check.py --dir <copy>`)
| Family | Mutation | Red | Line |
|---|---|---|---|
| C1 | drop tower row from Built parts | yes | built part tower has no BOM row |
| C1 | tower qty 3 to 2 | yes | built part tower counted 2, the build has 3 instances |
| C1 | HGR15 spares 0 to 1 | yes | HGR15 rails must be qty 6, spares 0 |
| C2 | add HIWIN HGR15 rail row | yes | row 'rail' is a rail row; rails are uncut |
| C2 | 1540 member qty 3 to 5 (4 on hand) | yes | 8020 length 1540 used 5, on hand 4 |
| C2 | t_crossbar cut 900 from 952 | yes | cuts 8020 (900 from 952); ruling 17 whole only |
| C2 | t_crossbar source 1200 (not on hand) | yes | source 1200 is not an 8020 length on hand (+ allocation X missing) |
| C3 | tower bbox z 301 | yes | tower bbox [160, 168.6, 301] exceeds 300 (+ probe mismatch line) |
| C3 | collet bbox x 301 | yes | collet bbox [301, ...] exceeds 300 |
| C3 | tower hours total 42 to 50 (sum 305.1) | yes | hours total 305.1 exceeds the 300 h cap (+ differs from print_time.json) |
| C3 | drop wingnut row | yes | printed part wingnut is not on the print list |
| C3 | holder orientation blank / mass blank | yes / yes | holder has no orientation / holder has no mass |
| C4 | drop drill_ring Members row | yes | drilled member drill_ring has no template row |
| C4 | drop plywood hole P1 | yes | plywood hole rows 41, base.plywood_bolts has 42 |
| C4 | drop cleat_block hole rows B1..B4 | yes | cleat_block has no hole rows; STEP holes D5, D6.6, D9 missing |
| C5 | weld row with empty reason | yes | weld 'W1' has no reason |
| C5 | weld row with a reason (control) | no, correct | passes by design (8.7.1: each weld needs a reason) |
| C6 | remove tower from every step's Parts | yes | part tower has no assembly-order step |
| C6 | remove the word coplanar | yes | required text 'coplanar' is absent |
| C7 | blank minutes on cleat_block saw row | yes | operation ... (cleat_block) has no minutes or count (+2 total lines) |
| C7 | grand total +5 h | yes | grand total 124.88 differs from the operations sum 119.88 h |
Every mutation that breaks a rule is red in the right family with the right line (MEASURED). No false red on the weld-with-reason control.

## Holes found (mutation stays green, MEASURED)
| Mutation | Red |
|---|---|
| tower Hours each 14.00 to 5.00 (total 42.0 kept) | no |
| tower mass 1.468 to 0.001 kg | no |
| BOM printed-share text changed to 12 of 70 = 17.1 % | no |

## BOM tie-out
Parts (BOM Qty vs len(parts_cache/step8/<stem>.json instances); STEP present for all):
| Part | BOM | cache | STEP | Tie |
|---|---|---|---|---|
| tower | 3 | 3 | yes | yes |
| collet | 7 | 7 | yes | yes |
| link_socket | 6 | 6 | yes | yes |
| tie_segment | 9 | 9 | yes | yes |
| anchor_block + anchor_cover | 3 + 3 | 6 (one cache record) | yes | yes |
Fasteners (BOM Qty vs probe head proxies in fastener_heads*.json, or params.yaml):
| Line | BOM | Source | Tie |
|---|---|---|---|
| M8 x 110 cleat bolt (and M8 nut) | 12 (12) | head_cleat 12, nut_cleat 12; descent.cleat_bolts count 4 x 3 columns | yes |
| M8 x 80 seat clamp | 6 | head_seat 6 | yes |
| M6 x 25 plywood | 42 | params base.plywood_bolts 42 holes | yes |
| M5 x 30 bottom bracket to stabilizer ring | 18 | head_stabbracket 18 | yes |
| M5 x 25 top bracket to drill ring | 12 | head_topbracket 12 | yes |
Also tied: M6 x 22 44 = 36 (base.t_foot_bolts 12 x 3) + 8 (stand_node_bolts 8 holes); shoulder screw 9 = head_nutscrew 9; M6 x 16 pad 6 = head_pad 6. Not tied (ASSUMED in the BOM): keeper M6 x 100 qty 3 (one per column, no proxy); M5 x 20 tie/tower 12 (probe 18 + 6, head_tower is 9).

## Test file notes
- test_broken_table_is_red asserts only that the family list is non-empty, not the failure text, so a wrong-line red passes.
- Controls missing against the 8.7.1 list: BOM row dropped, 8020 over stock on hand, print hours over 300, drill member row dropped, blank minutes with the real rows. `cut_8020` sets cut 1500 from 1540, which tests ruling 17, not stock overrun. `bbox_over_300` carries a dead (old, new) tuple handled by a special branch.

## Verdict: FIX (minor; the check is sound on every family listed in 8.7.1)
1. check_print_list: add `abs(hours total - hours each x qty) <= 0.1` per row, and compare mass to the probe or the volume mass (tower 0.001 kg and each-hours 5.00 pass).
2. printed_share is only printed; compare the share text in bom.md (37 of 70, 52.9 %) to the computed line, or state that it is output only.
3. Tests: assert a key phrase of the expected FAIL line in each control; add controls for the five missing mutations above.
4. Remove the dead tuple fields in the bbox/plywood/step/weld controls of CONTROLS.

## Gameplan lines to change
none
