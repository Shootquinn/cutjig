# check_plain_order.py: release/instrumentation_plan.md

FLAG total: 5. Locked-span flags: 0.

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
| COLON | 2 |
| SEMI | 0 |
| LEFT | 0 |
| PERSON | 0 |

## FLAG rows

| Line | Rule | Match | Sentence |
|---|---|---|---|
| 9 | CHAIN | with, with | The jig turns the drill with three NEMA 23 motors and closes the iris with three NEMA 17 motors on six DM556 drivers fed from one LRS-350-36 supply, as declared in `release/electrical.md` and `release/bom.md`. |
| 61 | COLON | 1 clauses after colon | The DM556 manual lists no brake resistor among its protection functions (section 11, pp.12-13: over-current, over-voltage at 52 VDC, phase error) and states no protection against power-lead reversal (p.13); internal circuit UNVERIFIED. |
| 61 | PASSIVE | are unsigned | The INA228 POWER and ENERGY registers are unsigned (SLYS021A Tables 7-12 to 7-14, pp.25-26, via MD correction 4). |
| 73 | COLON | 2 clauses after colon | The breakout's own shunt serves as S1 when it is at most 16.4 mΩ and rated at least 1.6 W: 16.4 mΩ is 163.84 mV / 10 A, and 9.7² x 0.0164 = 1.54 W (DERIVED, `release/electrical.md` 36 V feed). |
| 95 | PASSIVE | is UNVERIFIED | Marlin first-block start delay is UNVERIFIED (MD marker timing). |

## Locked-span flags

| Span | Line | Rule | Match | Sentence |
|---|---|---|---|---|

## Disposition (Step 21 revision, A.4 step 6)

| Line | Rule | Kept, reason |
|---|---|---|
| 9 | CHAIN | Outline topic sentence in plain order. The two "with" phrases name the motors for each axis. |
| 61 | COLON | Fact-Checker's sentence; the colon sits inside a page citation listing the manual's protection functions. |
| 61 | PASSIVE | "unsigned" is a predicate adjective naming the register format. |
| 73 | COLON | Fact-Checker's sentence; the colon introduces the two derivations of the shunt limits. |
| 95 | PASSIVE | "UNVERIFIED" is a status tag. |
