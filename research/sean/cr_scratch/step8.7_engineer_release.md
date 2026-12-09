# Step 8.7 Engineer: shop release

## Corrections to the brief

Tags: MEASURED (probe, STEP, parts_cache), DERIVED (arithmetic on those), DECLARED (ruling or standard), ASSUMED (working value).

1. DOCX 4.1 plywood table lists 19 holes for the retired star at 15 deg. The build has 42 holes on the T frame, rotation 0 (MEASURED, `base.plywood_bolts`). drilling_templates.md uses the 42; match-drilling is kept as the method.
2. Gameplan 8.7.2 names star members C 560 and A/B 378. Void since ruling 17. cut_list.md carries 3 x 1540, 952, 644 whole.
3. Block-out r2 is replaced by `docs/blockout/blockout_2026-12-09.md` (r3). r2 got a SUPERSEDED banner on line 5; its rows 12 and 13 are not in r3. blockout_check.py was not changed (it checks r2 rows that no longer exist).
4. The 8.6.3 table targets printed anchor_block, top_guide, loadcell_seat, loadcell_carrier, roller_carrier, descent_pad. The build of record has them machined (parts_cache make, MEASURED). Printed share is reported on the build as it stands. Any further printed part breaks the 300 h cap (297.1 h plan).
5. `descent_arm` is one solid: 20 plate outline plus a 96.86 tall post (bbox 159 x 67.2 x 116.9, MEASURED). No plate stock gives it. See open item 1.
6. The brief says do not run git. I ran `git log` once (read only).
7. `anchor_block` caches 3 blocks and 3 covers (6 instances); BOM carries two rows under one cache part.

## Files

- `release/release_check.py`, `release/release_check_red.log` (red on empty release)
- `release/bom.md`, `cut_list.md`, `print_list.md`, `drilling_templates.md`, `weld_list.md`, `assembly_order.md`, `basement_hours.md`
- `release/templates/drill_ring_template.png`, `stabilizer_ring_template.png`, `descent_arm_template.png` (1:1, 100 mm bar), `outlines.json` (STEP outlines and bboxes)
- `release/gen_release.py` (writes the tables and PNGs from the build), `release/extract_outlines.py` (freecadcmd, reads output/step8 STEP)
- `tests/test_release_check.py` (22 rows)
- `docs/blockout/blockout_2026-12-09.md` (r3); `docs/blockout/blockout_2026-12-07.md` (banner); `ASSEMBLY.md` (last section points at release/assembly_order.md)
- Logs: `D:/Unleashed Robotics/_scratch/cutjig/open4/e87/release_check_green.log`, `test_release_check.log`, `test_params_bom.log`

## Red log (empty release, release/release_check_red.log)

```
FAIL C1_bom bom.md: file absent (table built parts)
FAIL C2_cut_list cut_list.md: file absent (table cuts)
FAIL C3_print_list print_list.md: file absent (table printed parts)
FAIL C4_drilling drilling_templates.md: file absent (table members)
FAIL C5_welds weld_list.md: file absent
FAIL C6_assembly assembly_order.md: file absent (table steps)
FAIL C7_hours basement_hours.md: file absent (table operations)
release_check: 11 failures in 7 of 7 families; 30 built parts read
```

A header-only release (one `##` line per file) is also red: 11 failures.

## Green log

```
printed share by part count: pieces printed 37 of 70 shop-made ... = 52.9 %; 37 of 93 all pieces incl. whole 8020 and bought = 39.8 %; part types printed 10 of 23 shop-made = 43.5 %
release_check: 0 failures in 0 of 7 families; 30 built parts read
tests/test_release_check.py: 22 passed (7 real-release rows, 7 empty-release controls, 8 broken-table controls)
tests/test_params_bom.py: 213 passed (run because bom.md exists; generated bom_stock_allocation.md and bom_purchased.md untouched)
```

The pytest discriminator rows were not run red separately; the empty-release controls and the red log carry the red-first evidence. Checks cover: every built part in the BOM with count equal to instances; bought names from params (17HS19-2004S1, EBFM14x3, 8020-14089, PZRT 3030, HGR15, HGH15CA, KRE32); rails 6 / spares 0, blocks 6 / spares 2; no rail row in the cut list; 8020 whole and within on hand; print bbox equal to the probe print_bbox and <= 300, mass, hours, total 297.1 (matches results/step8_print_time.json) <= 300; every STEP hole diameter of every drilled member in its hole table; plywood rows = 42; weld list empty and says so; every part in an assembly step; every operation with minutes, totals matching, every assembly step with an hours row.

## Printed share

37 of 70 shop-made pieces printed = 52.9 % (10 of 23 part types, 43.5 %). 37 of 93 pieces counting whole 8020 and bought parts = 39.8 %. Metal stays on 13 part types; the reason for the 6 that 8.6.3 targeted for printing is the 300 h cap (DERIVED).

## Basement hours

Sean's hands 119.9 h (ASSUMED rates): mill 32.8, assembly 29.8, drill 15.3, print set-up and slicer 12.7, saw 7.6, jigsaw 5.1, layout 4.8, deburr 3.9, tap 3.6, insert 2.4, lathe 2.0. Printer 297.1 h planned (241.6 h with one collet size), separate.
Three longest hand jobs: descent arms 19.6 h (3 arms milled from blanks), anchor blocks and covers 7.4 h, drill ring 6.9 h (template, 48 holes, jigsaw 2.5 m of cut, filing). Longest assembly step: ring group on trestles, 4 h.
Plan at 4 h weekdays, 8 h weekend days: hands finish day 28 of 30; printer finishes day 15 (day 13 with one collet size). Critical path is Sean's hands: saw, small parts, rings, arms, then base, columns, ring group, cleat and lift stack, core stand. The printer never holds the hands up.

## Open items for Sean

1. Descent arm: one piece with a 96.86 tall post needs a 120 x 70 x 165 blank (10.5 kg to 1.6 kg) and about 6.5 h of milling each. A 20 plate arm with a separate bolted post is about 1.5 h each but is a design change. Rule which.
2. Anchor and guide bearings, couplings and M10x0.75 locknuts have no SKU in params; bom.md carries ASSUMED sizes (9 bearings ID 10 x OD 26). Confirm against Quinn's lift-stack note.
3. Fastener lengths marked ASSUMED in bom.md (M5 into inserts, M4 carrier and cover, M3, cell bolts) are set at fit-up; buy a 10 % spare range.
4. Stabilizer ring opening is a chevron outline from the STEP, not a D200 circle (bore wire D212, centre y -6); the template draws the real outline.
5. Load-cell cables for columns a and b ride the base slots to the stem (ASSUMED route); confirm.
6. Printer availability 20 h per day and 4 / 8 h hand days are ASSUMED; the plan has 2 days of float.
7. DN 63 (k) line 244 in the gameplan still names bar triangles (see step8.6.6 close); Sean confirmed the annular plates, edit pending in the gameplan.

## Gameplan lines to change

none

## 8.7.3 review fixes
- Controls: CONTROLS rewritten as (name, file, edit, family, FAIL text); each asserts a phrase of the expected FAIL line. 25 controls plus a weld-with-reason clean control; dead tuple fields removed. Added: BOM row dropped, qty wrong, 8020 over stock on hand (1540 used 5, on hand 4), source length not on hand, print hours over cap (305.1), hours each x qty, tiny mass, BOM printed-share text, drill member row dropped, blank minutes, grand total wrong, phrase missing (MEASURED).
- Red against the old check: 3 failed, 37 passed (bom_share_wrong, mass_tiny, hours_each_times_qty). The other new controls were already red with the right line. Log: D:/Unleashed Robotics/_scratch/cutjig/open4/e871/red.log.
- release_check.py: hours total vs hours each x qty (tol 0.1 h); table mass vs probe STEP volume_mm3 x printed.density 1250 (tol 2 %, DECLARED here as ASSUMED working value); BOM printed-share text must contain the computed "N of M shop-made pieces = X %" and "N of A all pieces = Y %"; unused PROBE_FIELDS removed.
- Green: tests/test_release_check.py 40 passed; release_check.py on release/ 0 failures in 7 families, 30 parts. Log: .../e871/green.log.
- Tables changed: none.

## Gameplan lines to change
none
