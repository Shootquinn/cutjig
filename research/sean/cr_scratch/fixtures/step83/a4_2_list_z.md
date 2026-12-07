| # | Key | Disposition | Old | New | Status | Owner | Sean signs | Reason |
|---|---|---|---|---|---|---|---|---|
| K-1 | `column.spacing` | VOID | 548 | - | - | Quinn | | superseded by frame_upper.radius (Quinn 12.4) |

| # | File | Function | Disposition | Names | Criterion or reason | Replacement | Hold |
|---|---|---|---|---|---|---|---|
| T-1 | tests/test_x.py | test_a | RETIRE | column.spacing | part deleted (Quinn 12.4) | none: no column-spacing key on the 12.4 layout | |
| T-2 | tests/test_x.py | test_b | RETIRE | hoist | hoist deleted (R2-15e) | tests/test_x.py::test_hook | |
