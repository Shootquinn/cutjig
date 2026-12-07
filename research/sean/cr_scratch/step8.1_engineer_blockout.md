# Step 8.1 block-out re-issue r2: Engineer report

## Corrections to the brief

1. **Foot plate holes held; the Manager's draft released them.** Quinn's keys fix the eight positions per foot: along -90, -60, +60, +90 from the column centre and across +-15, in M8 (`frame_upper.foot`, `foot_bolts_a/_b/_c`, 12.4, DERIVED). The keys give no hole diameter. The two printed gussets per foot also bolt through the plate overhang (`base.foot_gusset`, positions not fixed). The positions are on the sheet (section 1.2); drilling waits for 8.5 so all the holes go in one setup.
2. **The lower rail run 762.8 assumes two blocks.** `guide.rail_length_low` 762.8 (DERIVED) uses `guide.stab_carriage_span` 122.8, the two-block span. Design Note 55 (4) puts one HGH15CA on each stabilizer carriage, so the run is 61.4 longer than one block needs. The sheet keeps 762.8 as ruled (Design Note 55 (3)). The rail count does not change: 701.4 + 701.4 = 1402.8 > 1200 (DERIVED), so the build still needs six rails. Step 8.6 sets the final trim.
3. **The tie box gets heavier.** At r 326 the flanges and webs weigh 19.46 kg (DERIVED), against `frame_upper.tie_box_mass` 16.85 (ASSUMED, r 310). Quinn's 132.8 kg jig weight uses 16.85. The box is outside W, and the extra 2.61 kg adds foot preload. Note for the 8.2 restatement.
4. **`bom_stock_allocation.md` "Allocation" is stale.** It still assigns 644 x 2, 488 x 2 and 468 x 2 to the deleted R1 frame. The check reads only the "On hand" table. The star uses 1 x 644 and 2 x 468 (DERIVED). Replace the allocation at 8.7.
5. **The check also enforces key citations.** Every row's Source cell must name its key. On the r1 sheet, rows 2, 4, 5 and 6 fail this as well as the size failures the brief expected.

## 1 Check and red-first

`docs/blockout/blockout_check.py`:
- Loads `params.yaml` + `docs/sketches/proposed_params.yaml` + Quinn's 12.3 and 12.4 overlays, with the last layer winning.
- Recomputes the derived keys it reads and fails if an overlay value is stale. The recomputed keys are `tie_plate_r_out`, `member_end_r`, `node_member_back`, `frame.members` C and A/B, `rail_length` and `rail_length_low`.
- Parses the first table under "## 1 Cut list" and checks part, qty, stock and the leading size numbers, in order, to +-0.011. Developed web length must be within +-2 and the mitre angle within +-0.011.
- Checks each row's Source cell for its key, and the banner.
- Retired parts: fails any base plate, column c foot plate (220 x 130), hexapod strut or park-pin row.
- 30-6060 rows: each must name an on-hand length from `bom_stock_allocation.md` "On hand". It checks piece count and cut + kerf 3 (ASSUMED).
- Rails: reads a `Rail supply: N x HGR15 L` line and checks it against 6 x 1200 (Design Note 55 (3), DECLARED). Runs are packed first-fit decreasing.
- Exit 1 on any failure; `--self-test` runs the fixtures.

Values computed by the check (DERIVED): column 1965.40; stub 40; inner web developed 1266.1; outer web 2038.9; member C 559.96; A/B long point 377.68, short point 343.04, mitre 30.00 deg; mitre face s 17.32 to 51.96.

**Red-first on `docs/blockout/blockout_2026-12-04.md`: FAIL, 21 failures, exit 1** (log `D:/Unleashed Robotics/_scratch/cutjig/open4/b81/red_first_old.log`):

```
FAIL [row 2] stub: source does not cite tie_box_height
FAIL [row 3] tie_flange: size 620 != 652 (position 1)
FAIL [row 4] inner_web: source does not cite tie_plate_r_in
FAIL [row 5] outer_web: size 307 != 323 (position 2)
FAIL [row 5] outer_web: size 310 != 326 (position 3)
FAIL [row 5] outer_web: size lacks 2038.89 (+-2)
FAIL [row 5] outer_web: source does not cite tie_plate_r_out
FAIL [row 6] foot_plate: qty 2 != 3
FAIL [row 6] foot_plate: size 90 != 210 (position 2)
FAIL [row 6] foot_plate: source does not cite foot_plate_x
FAIL [row 7] retired part on cut list: column c foot plate 220 x 130 (Foot plate, column c)
FAIL [row 8] retired part on cut list: base plate (Base plate)
FAIL [row 9] retired part on cut list: hexapod strut (Hexapod strut)
FAIL missing row: member_c
FAIL missing row: member_ab
FAIL missing row: floor_pad
FAIL missing row: stand_node
FAIL missing row: plywood
FAIL missing row: rail_upper
FAIL missing row: rail_lower
FAIL rail supply line missing ('Rail supply: N x HGR15 L')
RESULT: FAIL (21 failures)
```

Each expected failure fires: row 3, 5 and 6 sizes, rows 7 to 9 retired, and the base members missing. Rows 1 and 2 pass on size.

**Fixtures** (`docs/blockout/fixtures/`, self-test PASS 5/5, log `D:/Unleashed Robotics/_scratch/cutjig/open4/b81/self_test.log`):

| Fixture | Planted | Result | Unique reason substring |
|---|---|---|---|
| z_clean.md | none | pass, 0 failures | - |
| b1_flange_od620.md | tie flange OD 620 | 1 failure | `tie_flange: size 620 != 652` |
| b2_foot_210x90.md | foot plate 210 x 90 | 1 failure | `foot_plate: size 90 != 210` |
| b3_rails_from_4.md | six rail runs from four rails | 2 failures (supply 4 != ruled 6 also fires) | `rail runs need 6 rails, sheet supplies 4` |
| b4_base_plate.md | retired base plate row | 1 failure | `retired part on cut list: base plate` |

## 2 The r2 sheet

Path: `docs/blockout/blockout_2026-12-07.md`. **Cut list: 13 rows.** The 2026-12-04 sheet is unchanged (sha256 cc9ad1e8...95aaf).

Contents:
- The banner and a supersede note naming the r1 sheet.
- Source line: Quinn's 12.4 layout, the four layers and Design Note 55.
- Frame note: r 290, and z_A 0 at the star top, 81.05 above the floor.
- Rail supply line: 6 x HGR15 1200.
- Each row cites its key and carries a status tag.

Section 1.1 gives the member geometry. Section 1.2 gives the foot hole positions, with drilling held. Section 2 is the hold list, with 8.5, 8.6 or 8.7 named for each item, plus a list of retired items. Section 3 goes row by row through what to stop, re-cut or keep. Section 4 has the shop notes.

Mitre (DERIVED):
- Saw angle: 30 deg from square. The face makes 60 deg with the member axis.
- Long point: 377.68, on the edge facing column c's arm (the obtuse 120 deg corner). It meets C's side face at world (-+30, -17.32).
- Short point: 343.04, on the edge facing C's tail (the acute 60 deg corner), at (-+30, 51.96).
- Member C: 559.96, square both ends, from 164.96 past the axis to r 395.

What changed from r1, for the shop:
- **Keep:** rows 1 (columns 1965.40), 2 (stubs 40) and 4 (inner web).
- **Stop and re-cut:** row 3 (flange OD 620 to OD 652); row 5 (outer web r 310 to r 326, strip 1970 to about 2070); row 6 (foot plate 210 x 90, qty 2, to 210 x 210, qty 3).
- **Do not cut (retired):** rows 7, 8 and 9.
- **New:**
  - base member C: 559.96 from a 644
  - base members A and B: 377.68 / 343.04 from 2 x 468
  - floor pads: 3 x 210 x 60 x 2
  - stand node pad blank: 120 x 120 x 8
  - plywood: 914.4 x 914.4
  - HGR15 upper runs: 3 x 701.4
  - HGR15 lower runs: 3 x 762.8, cut when the two bought rails arrive

Rows that differ from the Manager's draft (section 4):
- Row 6: the Manager's draft released 8 x M8 clearance holes. The r2 sheet gives the positions and holds the drilling to 8.5 (Correction 1).
- Row 8: the r2 sheet names which edge takes the long point and gives the world points.
- Rows 12 and 13: the r2 sheet adds the rough-cut rule (keep the factory end, trim at 8.6).
- Every other size, qty and stock matches the draft.

## 3 Runs

Environment: TMP and TEMP set to D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, Python 3.12.10, PyYAML 6.0.4. No git, no `--controls`.

`python docs/blockout/blockout_check.py docs/blockout/blockout_2026-12-07.md` (exit 0; log `D:/Unleashed Robotics/_scratch/cutjig/open4/b81/r2_run.log`):

```
blockout_check: docs/blockout/blockout_2026-12-07.md
  layers: params.yaml, docs\sketches\proposed_params.yaml, research\quinn\sketch3d\proposed_overlay_12.3.yaml, research\quinn\sketch3d\proposed_overlay_12.4.yaml
  expected: column 1965.40; stub 40.00; web dev in 1266.1 out 2038.9; member C 559.96; A/B long 377.68 short 343.04 mitre 30.00 deg (mitre face s 17.32 to 51.96)
  rows parsed 13; rail runs 6; 30-6060 pieces {'644': 1, '468': 2}
  RESULT: PASS (0 failures)
```

`python docs/blockout/blockout_check.py --self-test`: `self-test: PASS (5/5)`, exit 0.
`python docs/blockout/blockout_check.py docs/blockout/blockout_2026-12-04.md`: `RESULT: FAIL (21 failures)`, exit 1.

Not done: the Loftsman's hand check of sizes and stock fit (8.1 roster) and Sean's release.

## 4 Gameplan lines to change

1. Steps table, row 8.1 (line 177), status cell.

Old:
```
| blockout_check.py red on the 2026-12-04 sheet, Z new sheet, B planted r 310, 210 x 90, 6 runs from 4 rails | Not started |
```
New:
```
| blockout_check.py red on the 2026-12-04 sheet, Z new sheet, B planted r 310, 210 x 90, 6 runs from 4 rails | Draft 2026-12-07 (research/sean/cr_scratch/step8.1_engineer_blockout.md): docs/blockout/blockout_2026-12-07.md, 13 rows, blockout_check.py pass; red-first 21 failures on the 2026-12-04 sheet; self-test 5/5; foot plate holes held to 8.5; Loftsman hand check and Sean release open |
```

2. Progress Log, new row after line 907.

Old:
```
| 8.0 | 2026-12-07 | STOP RP-0 answered (Design Note 55): all ten recommended options; block-out rows 3, 5, 6 on hold and park-pin block row retired (Decision 7); re-plan gameplan lines 1 to 12 applied. Next: 8.1 block-out re-issue r2, with the W restatement and a draft Quinn batch 7. |
```
New:
```
| 8.0 | 2026-12-07 | STOP RP-0 answered (Design Note 55): all ten recommended options; block-out rows 3, 5, 6 on hold and park-pin block row retired (Decision 7); re-plan gameplan lines 1 to 12 applied. Next: 8.1 block-out re-issue r2, with the W restatement and a draft Quinn batch 7. |
| 8.1 | 2026-12-07 | Engineer draft: docs/blockout/blockout_check.py (red-first 21 failures on blockout_2026-12-04.md; fixtures Z, B1 to B4 in docs/blockout/fixtures/, self-test 5/5); docs/blockout/blockout_2026-12-07.md r2, 13 rows, check pass. Foot plate holes held to 8.5 (no diameter in Quinn's keys; gusset holes not fixed). Lower rail run 762.8 carries the two-block span (one block ruled); length kept as ruled. Tie box 19.46 kg at r 326 against 16.85 (8.2 input). Next: Loftsman hand check, Sean release. |
```
