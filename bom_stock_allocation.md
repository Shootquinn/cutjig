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
| C | 1540 | 1540 | 3 | columns a, b and c, whole length; parts_cache/step8 column |
| X | 952 | 952 | 1 | crossbar through columns a and b, centre y +155.5, whole length |
| S | 644 | 644 | 1 | stem along x 0 from the crossbar -y face (y +125.5) to y -518.5 under column c and the drill axis, whole length |
| T | 980 | 980 | 3 | top triangle bars top_bar_a/b/c across the column tops, whole length, square factory ends (Detail 12.7) |

Every member is a whole piece from stock on hand; no saw cut.

## Consumption

| Source_mm | Pieces_on_hand | Pieces_used | Pieces_left | Length_used_mm | Length_left_mm |
|---|---|---|---|---|---|
| 1540 | 4 | 3 | 1 | 4620 | 1540 |
| 980 | 4 | 3 | 1 | 2940 | 980 |
| 952 | 1 | 1 | 0 | 952 | 0 |
| 728 | 2 | 0 | 2 | 0 | 1456 |
| 644 | 2 | 1 | 1 | 644 | 644 |
| 488 | 2 | 0 | 2 | 0 | 976 |
| 468 | 2 | 0 | 2 | 0 | 936 |

Jig consumes 9156 mm of 15688 mm; 6532 mm remains for other projects (computed).

## Extra cuts

| Member | Source_mm | Cut_mm | Qty | Note |
|---|---|---|---|---|

None. Every 30-6060 member is a whole piece from stock on hand.

## Rails

| Item | On hand | Used | Left | Note |
|---|---|---|---|---|
| HIWIN HGR15 1200 | 6 | 4 | 2 | 3 whole (upper pieces) + 1 cut into 3 x 200 (lower pieces) |
| HIWIN HGH15CA | 8 | 6 | 2 | 2 per column |
