# check_plain_order.py: release/instrumentation_plan.md

FLAG total: 3. Locked-span flags: 0.

| Rule | Count |
|---|---|
| FRONTED | 0 |
| PASSIVE | 2 |
| POINTER | 0 |
| RIDDLE | 0 |
| NEGATED | 0 |
| CLEFT | 0 |
| CHAIN | 1 |
| THIS | 0 |
| COLON | 0 |
| SEMI | 0 |
| LEFT | 0 |
| PERSON | 0 |

## FLAG rows

| Line | Rule | Match | Sentence |
|---|---|---|---|
| 9 | CHAIN | with, with | The jig turns the drill with three NEMA 23 motors and closes the iris with three NEMA 17 motors on six DM556 drivers fed from one LRS-350-36 supply, as declared in `release/electrical.md` and `release/bom.md`. |
| 61 | PASSIVE | are unsigned | The INA228 POWER and ENERGY registers are unsigned (SLYS021A Tables 7-12 to 7-14, pp.25-26, via MD correction 4). |
| 94 | PASSIVE | is UNVERIFIED | Marlin first-block start delay is UNVERIFIED (MD marker timing). |

## Locked-span flags

| Span | Line | Rule | Match | Sentence |
|---|---|---|---|---|

## Disposition (final text, rerun 2026-12-19)

First run: 13 FLAG (CHAIN 2, THIS 2, SEMI 1, LEFT 3, PASSIVE 4, COLON 1). Fixed 10: THIS x2, SEMI, COLON, LEFT x3, CHAIN (line 125), PASSIVE (photographed, rejected). Final run: 3 FLAG, kept.

| Line | Rule | Kept, reason |
|---|---|---|
| 9 | CHAIN | Outline topic sentence in plain order. The two "with" phrases name the motors for each axis. |
| 61 | PASSIVE | "unsigned" is a predicate adjective naming the register format, not a participle. |
| 94 | PASSIVE | "UNVERIFIED" is a status tag, not a participle. |
