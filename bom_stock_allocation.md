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
| C | 644 | 560 | 1 | base member C along column c's radial, through the drill axis (12.4 star) |
| A/B | 468 | 378 | 2 | base members A and B, mitred onto C at the node (12.4 star) |

Allocation is from on-hand stock. Each member is one saw cut from one stock piece; Cut_mm is the cut length in whole mm (frame.members keeps 0.01; Step 8.3 Decision K-3).

## Consumption

| Source_mm | Pieces_on_hand | Pieces_used | Pieces_left | Length_used_mm | Length_left_mm |
|---|---|---|---|---|---|
| 1540 | 4 | 0 | 4 | 0 | 6160 |
| 980 | 4 | 0 | 4 | 0 | 3920 |
| 952 | 1 | 0 | 1 | 0 | 952 |
| 728 | 2 | 0 | 2 | 0 | 1456 |
| 644 | 2 | 1 | 1 | 560 | 728 |
| 488 | 2 | 0 | 2 | 0 | 976 |
| 468 | 2 | 2 | 0 | 756 | 180 |

Jig consumes 1316 mm of 15688 mm; 14372 mm remains for other projects (computed).

## Extra cuts

| Member | Source_mm | Cut_mm | Qty | Note |
|---|---|---|---|---|

None required at Step 1. Cut-to-order lengths of 30-6060 are allowed ($2.20 per cut, DECLARED) and are listed only in this table when added.
