## On hand

| Length_mm | Qty | Total_mm |
|---|---|---|
| 1540 | 4 | 6160 |
| 980 | 4 | 3920 |
| 952 | 1 | 952 |
| 728 | 2 | 1456 |
| 644 | 2 | 1288 |
| 488 | 2 | 976 |
| 468 | 2 | 936 |

Total on hand 15688 mm (DECLARED, step0_human_stock_80-20.md; computed here). Stock is shared with other projects.

## Allocation

| Member | Source_mm | Cut_mm | Qty | Role |
|---|---|---|---|---|
| X | 952 | 952 | 1 | crossbar through columns a and b, centre y +155.5, whole length (ruling 17) |
| S | 644 | 644 | 1 | stem along x 0 from the crossbar -y face (y +125.5) to y -518.5 under column c and the drill axis, whole length |

Allocation is from on-hand stock. Each member is one saw cut from one stock piece; Cut_mm is the cut length in whole mm (frame.members keeps 0.01; Step 8.3 Decision K-3).

## Consumption

| Source_mm | Pieces_on_hand | Pieces_used | Pieces_left | Length_used_mm | Length_left_mm |
|---|---|---|---|---|---|
| 1540 | 4 | 0 | 4 | 0 | 6160 |
| 980 | 4 | 0 | 4 | 0 | 3920 |
| 952 | 1 | 1 | 0 | 952 | 0 |
| 728 | 2 | 0 | 2 | 0 | 1456 |
| 644 | 2 | 1 | 1 | 644 | 644 |
| 488 | 2 | 0 | 2 | 0 | 976 |
| 468 | 2 | 0 | 2 | 0 | 936 |

Jig consumes 1596 mm of 15688 mm; 14092 mm remains for other projects (computed).

## Extra cuts

| Member | Source_mm | Cut_mm | Qty | Note |
|---|---|---|---|---|

None required at Step 1. Cut-to-order lengths of 30-6060 are allowed ($2.20 per cut, DECLARED) and are listed only in this table when added.
