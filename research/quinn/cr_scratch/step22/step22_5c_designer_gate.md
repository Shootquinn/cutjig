# Step 22.5c Designer gate: production build of concept R

Model: `production/gearbox_R_production.FCStd` (42 solids). Numbers are section vertices and face radii read from the model solids. Images read: `production/gearbox_R_half_section.png`, `production/input_carrier_exploded.png`.

## Verdict

PASS. Each of the four new parts prints as drawn in the stated orientation. The cage goes together by hand in the stated order. One optional geometry item (H1). No new image: the two Engineer images show every feature below.

## Finding

| ID | Part | Feature | Number from the model | Fix | Rank |
|---|---|---|---|---|---|
| H1 | `te_carrier_in_low` | Hex bore corners | Bore corner at r 23.44 = 20.30 / cos 30: a sharp internal corner. Boss corner at r 22.86 (r 1.5 round). Corner gap 0.58, flat gap 0.30 | Round the six bore corners r 1.5. Bore corner moves to r 23.21, corner gap 0.35 | Optional; does not hold the gate |

## Engineer's additions

| Item | Number from the model | Ruling |
|---|---|---|
| PTFE locating ring, plate top | r 30.25 to 32.00 at the base, r 30.25 to 31.40 at the top, 0.60 high. Disc r 30.00 x 1.00: 0.25 radial gap. Ring top 0.60 under `te_sun_in`. Disc axial float 0.20, less than the 0.60 wall | Keep. With no ring the disc can move out 28 mm to the planet tips at r 58. Prints with the plate, no support |
| Support 1, `te_sun_out` shoulder | Boss r 20.00 at the flats, r 22.86 at the corners; waist r 26.00. Ledge 3.14 to 6.00 wide, 7.70 above the bed | Accept. The ledge is a static seat; the plate, posts and spider move together, so seat roughness shifts the whole cage inside the 1.00 gap below it. A 45 deg cone in its place leaves 1.7 of hex. Nose down puts the 20T teeth on supports |
| Support 2, `te_spider_in` bushing recess | Recess r 20.75 x 3.20 deep in the top face (z 1814.99 to 1818.19); bore r 15.85. Ring 4.90 wide, 3.20 above the bed | Accept. The other orientation puts five D16 x 2.50 post recesses on the bed, each a bridge with a D6.2 hole in it |

## Checks with no finding

| Check | Number from the model |
|---|---|
| `te_carrier_in_low` print, underside down | Groove r 53.50 to 66.50 x 3.60, mouth chamfers 0.40, roof 4.10 thick; bridge 13.0. Posts, ring and root undercuts open upward. No support |
| Wall around the M6 thread in a post | Post r 8.00, thread major r 3.06: wall 4.94. Quinn's own D16 cage post at r 80 in `te_spider_out` has the same thread and the same wall |
| Thread position | z 1780.19 to 1808.69. Thread end 5.20 above the plate face; the post root is a solid D16 section |
| Post root | Half-round undercut r 0.50, r 8.00 to 9.00, 0.50 deep. Lower washer seat r 9.00 to 11.00 |
| Post to rim, post to groove | Undercut r 89.0 to rim chamfer r 93.5: 4.5. Groove mouth r 66.9 to undercut r 71.0: 4.1 |
| Lead chamfers | Post top 0.50 x 45 deg; hex bore 0.50 at both ends; hex boss top 0.50. Flats engaged 6.70 |
| `te_spider_in` screw seat | D6.20 hole, 90 deg countersink to D12.60 at the top face, 3.20 deep; plain hole 6.30 long below it. Countersink edge r 86.30 to rim r 95.50: 9.2 |
| Post recess | r 8.000 x 2.50 on post r 8.000, post top on the recess roof. Same numbers as Quinn's `te_carrier_out_top` |
| Upper washer seat | Spider underside flat from r 8.00 to r 15.00 about each post |
| Head clearance | Flush heads to the drill bevel at r 80: 6.20. Nearest point of the bevel to the spider: 2.20 at r 20.75 |
| Tool access | Five M6 from above on the bench, before the cage goes in. Back cap bore r 110.0 around the spider rim r 96.0: 14.0 for fingers |
| `te_sun_in` print, split face down | Flat face r 0 to 57.42 on the bed; socket floor 4.87 thick; every step narrows toward the journal. No support |
| Pattern | Integral posts, M6 in the posts, 2.50 recesses, D6.2 holes, 90 deg countersinks: as Quinn's output carrier |

SIGNED, The Designer, 2026-12-21.
