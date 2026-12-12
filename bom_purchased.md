## Brackets

| Class | Candidate SKU | Qty | Note |
|---|---|---|---|
| full-size 30-series corner bracket, leg at least 57 mm | 8020-14089 | 2 | one T joint (stem to crossbar), 2 brackets, 8 T-nuts each; verify SKU and leg length at purchase |

Superseded: 30-4332 (legs A = B = 30 mm, below bracket_leg_min); 30-4302 retired with it. Source: bracket choice rule (full-size only, per joint). No printed bracket is part of this build.

## T-nuts

| Type | Candidate SKU | Qty | Note |
|---|---|---|---|
| M6 spring-ball roll-in | PZRT 3030 Series Roll-in Spring M6 T Nut, roll-ball elastic, 8 mm T-slot European standard, 12-pack (Amazon) | 106 | 36 saddle + 42 plywood + 6 stand saddle halves (lower side slot) + 16 t_joint + 6 tower skirt; buy 10 packs of 12 (120, 14 spare); fit in the 30 slot is declared by use (hardware.tnut_fit_30series) |

## Fasteners

| Item | Qty | Note |
|---|---|---|
| M6 x 16 socket head screw | 16 | bracket to T-nut |
| M6 x 22 socket head screw | 36 | foot saddles 36 |
| M6 x 16 socket head screw (ISO 4762) | 6 | stand saddle halves, 3 per half into roll-in T-nuts in the lower side slot of the stem |
| M6 washer ISO 7089 | 6 | one under each stand saddle bolt head |
| M4 x 12 socket head screw (ISO 4762) | 2 | saddle bar retaining screws, one per bar, run in the roof slot |
| M6 x 25 socket head screw | 42 | plywood to frame T-nuts (6 more M6 x 25 hold the tower skirts) |
| M6 fender washer | 78 | one per saddle and plywood bolt |

Counts are computed by build_parts/bom_tools.py from parts_cache/step8 and params.yaml (base.*, hardware.*, tower.skirt_bolts) and equal release/bom.md.
