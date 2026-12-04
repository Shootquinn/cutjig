## Corrections to the brief

1. None to the item. The brief puts the row at s6_spec.yaml l.148, and it is there (MEASURED).
2. TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before my runs and 2 after (MEASURED). I made one read-only `python -B -c` read of wip/s6_checks_r6.json with TMP, TEMP and PYTHONDONTWRITEBYTECODE set. Runs of check_sketch.py: 0. Processes stopped: 0. Scratch D:\Unleashed Robotics\_scratch\cutjig\open2\r5r_lof\ holds only the brief.

## Verdict

**SIGNED.**

- **CLOSED:** LF2RX-2a.
- **OPEN:** none.
- **New findings from the fix pass:** none.

## 1 LF2RX-2a, s6_spec.yaml l.148 stock text: CLOSED

The control is text plus hand arithmetic. No key, gate or check reads this text.

**Spec (MEASURED).** l.148, row s6_members_stock, reads "a, b, c 1965.40 long each on the foot plates (top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness), 5896.20 of column tube (41.47 kg, columns only; fixed frame, outside W) from one 6 m length (103.80 left before kerfs)". The rest of the row is unchanged. The source field reads "frame_upper.top_tie_z, base.plate_thickness, frame_upper.foot_plate_thickness, member_material; params stock.on_hand".

**Keys (MEASURED).**
- frame_upper.top_tie_z 1987.4 (proposed_params.yaml l.333).
- base.plate_thickness 12 (params.yaml l.503).
- frame_upper.foot_plate_thickness 10 (proposed_params.yaml l.364).

**Hand values (DERIVED).**

| Quantity | Hand | Spec text |
|---|---|---|
| Each column, 1987.40 - 12 - 10 | 1965.40 | 1965.40 |
| Three columns, 3 x 1965.40 | 5896.20 (<= 6000) | 5896.20 |
| Tube area, 60² - 52² | 896 mm² | |
| Mass per metre, 896 x 7.85e-6 x 1000 | 7.0336 kg/m | |
| Column mass, 7.0336 x 5.8962 | 41.472 kg | 41.47 |
| Left before kerfs, 6000 - 5896.20 | 103.80 | 103.80 |

The spec text matches the hand values. 41.47 also matches the S1 r15 mass item 41.472.

**Record (MEASURED).**
- wip/s6_checks_r6.json: 28 / 28 pass. reported_items s6_members_stock carries the new text and source.
- deps.spec sha256 fbe0281b982b, the same as the live s6_spec.yaml.
- The wip/s6_summary_r6.md row at l.95 reports the drawn value "1965.40 long each". The spec-text row at l.121 prints the corrected text. The two rows agree.

**Residuals (MEASURED).** I grepped docs/sketches/*.yaml, *.py, wip/s6_summary_r6.md and wip/s6_checks_r6.json for "5938", "61.80 left", "41.8 kg" and "1975.40 and c". There are no hits.

Three key lists still name frame_upper.member_length or member_length_rail: the column c section at l.2061 and the a, b rows at l.2183 and l.2231. Those rows draw the tube walls, and the z_rule values come from those keys. They are drawing keys, not the stock text. No change is due.

## 2 New findings

None. The fix pass changed only l.148 of s6_spec.yaml in this sheet's scope. The S3 r13 re-run (Correction 1 of rfinal) moved deps and the timestamp only. That re-run is outside my item.

## Gameplan lines to change

none
