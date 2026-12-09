# Step 12.5 test plan: buildability review and shopping list (The Software Engineer, 2026-12-09)

Deliverable: `research/quinn/cr_scratch/step12.5_buildability.md` and `research/quinn/shopping_list_2026-12-10.md`. Checker `research/quinn/cr_scratch/step12.5_check.py`: stdlib, 59 tests, one line each, exit 1 on any failure. Expected values from `release/` at run time: 32 Built, 17 Bought, 19 Stock, 38 Fastener rows, 18 cut stocks, 10 printed parts (297.1 h), 0 welds, 61 operations, 23 assembly steps, 15 ASSUMED purchase rows.

Flags: `--build PATH --shop PATH --groups C,F,O` (one Wave 1 file), `--red`, `--selftest`.

## Required shape

Buildability H2 in order: `Find list`, `Tool and operation map`, `Motor acceptance`, `Gap list`, `Assembly-order walk`, `Findings`. Headers match by keyword.

| Section | Columns |
|---|---|
| Find list, H3 per group in order: Steel and plate; 8020; PVC; Fasteners; Bearings and couplings; Motors and electrical | Item, Qty, Size, Acceptable substitutes, Feeds, Source, Status |
| Tool and operation map | Operation, Part, Qty, Tool needed, Tool on hand, FLAG |
| H3 `Motor register` (rows D1-D3, I1-I3, L1-L3) | Motor, Set, Basis, Gearbox |
| H3 `Drill`, `Iris`, `Lift` | Field, Basis value, Accept threshold, Reject condition, Source |
| H3 `Gearbox ruling` | Set, Ruling, Deciding number |
| Gap list | Part, Released by Sean, Released by Quinn, Buy line needed, Owner, Release path |
| Assembly-order walk | Step, Parts in hand, Found or bought, Tool access, Two-person lift, Problem |
| Findings | No, Finding, Owner |

Rules:
- Item carries the release name verbatim (bom, cut list). One find row per release row; duplicate names (M6 x 25, M6 x 16, M5 x 20, M5 x 30) stay separate rows. Qty starts with the release Qty; spares may follow.
- Built parts: Feeds reads `part_id xN plain name`. Printed parts: tool-map `print` rows with Qty.
- Status: `on hand`, `find`, `buy`, `buy unless found`. Source names a `.md` or `.yaml` file; a confirmation writes `confirmed:`.
- Operation starts with the release process word (saw, jigsaw, drill, tap, mill, lathe, insert, print, weld); Part carries the `basement_hours.md` Part text. Mill, lathe, weld rows carry `FLAG`. Line: `Print hours total: 297.1 h of 300 h`.
- Owners: gap Sean, Quinn, NONE; findings Sean, Quinn, human.

Shopping list H2 in order: six groups, then `Legend`. Item line: `- [ ] 3 x <find Item> ... (sub: ...)`. Motor checks sit under H3 `Drill motor checklist`, `Iris motor checklist`, `Lift motor checklist`, checkboxes exempt from qty and `sub:`. Legend: `- CODE: definition`; `M<n>` defines a family. A code is a token with a capital and a digit, or two adjacent capitals.

## Tests

| Id | Pass |
|---|---|
| S1-S4 | H2 sections; group H3 with tables; required columns; shopping H2 and Legend |
| C1, C2 | Built non-printed: part id in Feeds; `xN` = qty |
| C3, C4 | Printed: print row; Qty |
| C5-C10 | Bought, Stock, Fasteners: presence; Qty |
| C11, C12 | Cut-list stocks named; weld rows = weld_list (0) |
| F1-F6 | Qty numeric; Size; substitute or `none acceptable` with reason; Feeds; Status; Source |
| M1-M3 | Register 9 ids; basis filled; drill 23HS30-3004S, lift 17HS19-2004S1, iris NEMA 17 |
| M4-M7 | Per set: frame, holding torque, rated current, resistance or inductance, body length, shaft diameter, flat or key; accept and reject filled; numbers in numeric fields |
| M8, M9 | Gearbox ruling word and number per set; drill 1.9, lift 0.59, lift body cites 95 |
| M10 | Shopping checklist block per set |
| O1-O5 | 61 operations mapped; tool or FLAG; mill/lathe/weld flagged; Tool on hand filled (UNKNOWN allowed); print hours line = print_list sum |
| A1, A2 | ASSUMED purchase rows buy or confirmed; bearings, coupling, locknut buy or confirmed |
| G1-G4 | Six top-end parts; owner; release path; Sean, Quinn, buy-line cells |
| W1-W6 | Steps 1-23; parts in hand; Y/N; tool access; two-person Y/N; N rows state the problem |
| N1, N2 | Owner; text |
| P1-P7 | Checkbox lines; one or more per section; `sub:`; codes defined; legend definitions; every find/buy row listed; qty first |
| X1 | Both files exist; no TBD, TODO, XXX |

## Red run

Stubs (title only), temp dir: `RED: 58 failed, 1 passed, 59 tests` (X1 passes on a stub). Default paths: `59 failed`.

## Controls

`--selftest` fixture from `release/`: `FIXTURE: 0 failed, 59 passed`.

| Control | Fires | Also fails |
|---|---|---|
| K1 Fasteners row deleted from find list | C9 | none |
| K2 register L2 basis blank | M2 | M3 |
| K3 `drill column`: no tool, no FLAG | O2 | none |
| K4 Fasteners qty + 1 | C10 | none |
| K5 shopping line without checkbox | P1 | P6 |
| K6 code `ZQ-99` on a shopping line | P4 | none |
| K7 ASSUMED bearings row set to `find` | A1 | A2 |

All seven fire.

## Problems

1. Thirteen of fifteen ASSUMED purchase rows are fastener lengths; A1 needs `buy unless found` or `confirmed:` on each.
2. Quinn's 12.1 top-end stock has no release row; G1 and P6 reach it.
3. Names are keys; a Sean rename breaks C5-C11 until the find list follows.
4. Iris has no part-number basis; M3 accepts `NEMA 17`.

Words: 895 (`wc -w`).
