# 12.7 lane 9: jig release tables regenerated (Engineer, 2026-12-13)

## Corrections to the brief
1. **Collars and shims.** The DIN 705 A 10 collars (6) and DIN 988 10 x 16 x 1 shims (6) are new hardware per lane 7, not on hand. They are filed with the fasteners and hardware, so they are not purchases. Quinn should confirm he has them.
2. **te_bushing record.** The record's purchase text still reads 12 x 16 x 10. The buy row uses uxcell 12 x 16 x 15 x 12 per the F status. The te_* lane owns that record.
3. **Shop stock outside the brief's buy list.** These are listed as shop stock in bom.md Stock, not as purchases:
   - S235 flat 40 x 3 for the 6 washer plates (40 x 40 x 3) in the carriage brackets.
   - 2 mm x 60 floor strips, 952 + 644, under the bars (datum A includes them).
   - 3/4 in plywood sheet, 914.4 square.
4. **Plywood bolts.** params `base.plywood_bolts` still holds 42 bolts. The pattern of 12 under each foot dates from the stand-in saddles. It is kept as the source of truth: 42 x M6 x 25 and 42 bottom-slot T-nuts.
5. **Ring group access (DERIVED).** The stabilizer-ring envelope (599 x 587) is wider than the space inside the top triangle: bar inner faces at r 281, inscribed D562. The ring group goes in before the top bars, or one top bar comes off (12 bracket screws + 4 gusset screws). Relevant to Quinn's plate design-out.
6. **Rail blocks.** The rail stops close the bottom rail end and the top bars close the top end. The 6 HGH15CA blocks must go onto the rails from the top before the top bars go on. This is frame sequence step 7.
7. **Print hours.** All 52 pieces come to 323.6 h, which is over the 300 h cap; the 7 collets account for 89.6 h of it. The build set with one collet size is 246.8 h. The check applies the cap to the build set.
   - Hours are ASSUMED: solid volume x 0.0171 h/cm3, the ratio from the 8.7 plan.
8. **Bracket screws.** The screw length for Quinn's printed brackets is ASSUMED M6 x 16. No leg thickness is recorded.
9. **Anndason brackets.** The model needs 3; the cart has 6. The 6000-2RS need is 6, from a 10-pack.

## Files
- `release/gen_release.py`: rewritten.
  - Reads only parts_cache/step8 records, the needed parts_cache/topend records (barrels, collar, bushings, jaw couplings) and params.yaml. results/step8_print_time.json supplies only the hours ratio.
  - No probe and no FreeCAD.
  - Writes the 7 release tables plus root `bom_purchased.md` and `bom_stock_allocation.md`.
  - Sentinel GEN_RELEASE_OK.
- `release/release_check.py`: rules updated.
  - 30-6060 members whole; the only rail cut is 3 x 200 from one 1200.
  - No fastener or on-hand item marked as a purchase in bom.md or bom_purchased.md.
  - Retired names absent from the BOM, the buy list and the assembly order.
  - HGR15 used 4, HGH15CA 6.
  - Every listed buy present.
  - assembly_order.md opens with the frame build and carries its 6 tables plus the T-nut table.
  - Print mass and box come from the records; the stale probe is not read.
  - Mass rule: record volume x density (PLA 1240, CF-PC 1.2).
  - Hours cap applies to the build set.
  - The API (FAMILIES, run_all, read_tables) is unchanged.
- `tests/test_release_check.py`: 28 controls re-pointed to the new rows (they named tower, cleat_block and other retired rows).
- `tests/test_release_plan.py`: the R13 control row changed from anchor_block to stabilizer_ring.
- Not touched: release/topend/, te_* files, FreeCAD parts.
  - The jig bom.md Lift motor row keeps "at least 6 NEMA 17" because gen_topend_release.py reads that pool.

## Buy list (bom_purchased.md)
| Item | Need | Order |
|---|---|---|
| 6000-2RS 10 x 26 x 8 | 6 | 10-pack (in cart) |
| Anndason steel NEMA 17 bracket | 3 | 6 (in cart) |
| Flexible coupling 5-to-10, D20 x 25 | 3 | 3 |
| uxcell flanged bronze 12 x 16 x 15 | 12 | 12 (in cart) |
| SpinCo SAE 841 1 x 1-1/4 x 1 flanged (sun) | 1 | 2-pack |
| Jaw coupling D25 x 30 (3 x 12-8, 3 x 12-5) | 6 | 6 |
| 6061-T6 plate 20 (stabilizer ring) | 1 | Quinn to size |
| 6061-T6 plate 12 (drill ring) | 1 | Quinn to size |

On hand, not bought:
- Tr10x8 screws and nuts.
- 17HS19 motors.
- HGR15 rails: 4 of 6 used.
- HGH15CA blocks: 6 of 8 used.
- CR-10 V-wheels.
- Both drill tubes.
- PTFE sheet.
- 30-6060: 8 pieces.
- PVC pipe.

Fasteners and hardware: 34 rows, 859 pieces, none of them purchases.

## Frame build counts (assembly_order.md)
- **M6 roll-in T-nuts: 240 in all.**
  - Per column: +t face 18 (9 per slot) and -t face 10.
  - Per top bar: bottom face 16 and top face 4.
  - Base: crossbar top 16, crossbar -y face 12, crossbar bottom 26, stem top 8, stem sides 9 each, stem bottom 16.
  - Positions are in mm from the column foot, from the bar ends, and from the crossbar's -x end.
- **Rails: 23 M4 drop-in T-nuts per column, 69 in all.**
  - Lower holes at 180 / 240 / 300 from the column foot.
  - Upper holes at 360 to 1500, pitch 60.
- **Brackets and screws:**
  - Base T: 2 brackets, 24 x M6 x 16.
  - Column tops: 6 brackets, 72 x M6 x 16.
  - Gussets: 6, 24 x M6 x 16.
  - Foot saddles: 3, 24 x M6 x 22.
  - Rail stops: 3, 24 x M6 x 16.

## Results
- `python release/gen_release.py`: GEN_RELEASE_OK (parts 30, printed 15).
- `python release/release_check.py`: **0 failures in 7 families**.
  - Planted controls fire: on-hand item bought, fastener bought, retired Tr14x3, 8020 shortened, rail cut 300, print qty, missing assembly part, plywood hole dropped. An empty release is red in all 7 families.
- `pytest tests/test_step8_assembly_fcstd.py`: **676 passed**.
- `pytest tests/test_release_check.py tests/test_release_plan.py`: 49 passed.
- **Stale suite, not changed: `tests/test_step8_pla.py` K22, 3 tests red.**
  - They assert a PLA-only print list, a "| Filament" BOM row and a `tower` part. The CF-PC top guides and screw supports (Quinn's build philosophy) contradict the first.
  - `test_control_K22_parts_zero_and_known_bad` already failed before this lane (KeyError 'tower').
  - Candidate for tests/superseded.
- **Stale exporter:** build_parts/bom_tools.py `gen_stock_md` / `gen_purchased_md` would overwrite the root BOM files with Sean-era content if run. gen_release.py is now their writer.
