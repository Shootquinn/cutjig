# Fixture change list (Z for A4-1, A4-3, A4-4)

| # | Key | Disposition | Old | New | Status | Owner | Sean signs | Reason |
|---|---|---|---|---|---|---|---|---|
| K-1 | `column.spacing` | VOID | 548 | - | - | Quinn | | superseded by frame_upper.radius (Quinn 12.4) |
| K-2 | `upper.park_z` | CHANGE | 959.84 | 947.84 | DERIVED | Quinn | | Quinn 12.3 |

| # | File | Function | Disposition | Names | Criterion or reason | Replacement | Hold |
|---|---|---|---|---|---|---|---|
| T-1 | test_fix.py | test_spacing | REWRITE | column.spacing | reads frame_upper.radius | | pending 8.4 |
| T-2 | test_fix.py | test_hoist_line | KEEP | hoist | text only | | |
