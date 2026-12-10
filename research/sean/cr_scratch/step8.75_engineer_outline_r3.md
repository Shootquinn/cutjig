## Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "release/workorder.md" | The file is `workorder.md` at the repo root; `release/` holds no such file (ls release; find hits one: `./workorder.md`). Cited as `workorder.md` (repo root) | MEASURED |
| 2 | "rail blocks" and O2's "linear blocks" | The outline uses "rail block" (HGH15CA carriage) and "wood block" only; "linear block" appears nowhere | DECLARED |
| 3 | O2 R10 and L0: "no park pin, park block, flag or gear guard" | Plan O-16 (line 450) also tests "floor anchor"; R10 and L0 text keeps "floor anchor" in R10, and the coverage row for O-16 names all five. L0 follows O2 exactly | MEASURED |
| 4 | "58 / 44 split" | `bom.md` line 108 holds a different split: 36 saddle + 42 plywood + 8 stand + 16 t_joint + 6 tower skirt = 108. No file holds 58 / 44 | MEASURED |
| 5 | Fact-Checker: outline claim "58 lines (194 file lines)" | The outline's section 12 never said 194. Before this round the file had 200 lines; now 208 (wc -l). Outline lines: 58 (coverage.py) | MEASURED |
| 6 | Fact-Checker `step8_sweep.json` dz_range | [-500, 135.16]: 135.16 is the top stop (park 130.16); TM8 states 130.16 for parking | MEASURED |

## 1. Closure table (file: `step8.75_engineer_outline.md`)

| Item | Old line | New line | Source read |
|---|---|---|---|
| O1 | CN2 "...108 nuts in all..." | CN2: 102 roll-in nuts in crossbar and stem before the stem is set and before any saddle, plywood, corner bracket or stand receiver; 6 roll-in and 96 drop-in nuts in the column slots before the tower skirts and rails; Covers and Needs column kept | `bom.md` lines 55, 108, 109; plan O-04, K-11 |
| O2 | ST4 "set down on three wood blocks ... onto the six blocks, stabilizer blocks before lift blocks"; CN3 "six blocks"; TM7; R10; L0 | TM7 defines rail block and wood block. ST4 "on the bench, feeds it up the rails from their bottom end and lowers it onto three wood blocks, one per column". CN3 "six rail blocks ... wood blocks come out when the lead screws carry the ring". R10 and L0 "no park pin, park block, flag, gear guard (R10: or floor anchor) is fitted to the finished jig". T3, FC4, Q3 row say "rail blocks" | DN 63 (p), (q); `bom.md` lines 48, 49; plan O-08, O-16 |
| O3 | FC5 "with the 0.1, 0.2 and 0.5 mm shim set" (bracket `bom.md`) | Kept, with "steel shim set" and the bracket states `bom.md` has no shim row (grep shim: 0 hits) and the writing wave adds one | `release/bom.md` grep; `params.yaml` line 663 `descent.shim_set` |
| O4 | FC2 "(58 in the crossbar, 44 in the stem)" | "(36 for the foot saddles, 42 for the plywood, 8 for the stand receiver, 16 for the corner brackets)", bracket cites line 108 | `bom.md` line 108 |
| O5 | FC8 "with the ring stopping 11.0 mm below the top guide boss at the top stop", `top_guide.stop_face_z`, C-07 | Deleted; FC8 ends at "travels 630.16 mm from the parking position to the capture end" [`guide.stroke` params line 726; plan K-17, O-21] | `params.yaml` lines 37, 726 |
| O6 | ST4 "stabilizer blocks before lift blocks"; ST5 "with the arm slid in over the cleat bolt heads before the keeper locks it" | Both deleted; "the group goes on the rails before any arm is fitted" kept in ST4 | recheck2 section 9 O6 |
| O7 | CN1 "Before any hand ..., from the first powered check ... through every load and unload, ..." | "From the first powered check of the lift stack on, before any hand goes under the drill ring or into the mesh, the drivers are locked out at the isolator and tagged and the enable lamp reads OFF" | recheck2 O7; DN 63 (q) |
| O8 | L2 "loading position" [OPEN-6]; TM8 "loading is 125 mm" | L2 "With the ring at its parking position ..."; TM8 three ring heights (start, parking, capture end), parking 130.16 above start, capture end 500 below, capture room 505.00; tag removed | `params.yaml` lines 32, 36, 37, 42, 723 |
| O9 | R1 [OPEN-A]; section 10 OPEN-A, OPEN-B | Tags removed from R1, ST4, CN3, L2; section 10 states the three answers and "Still open: none" | `workorder.md` (repo root); DN 63 (q); `params.yaml` lines 36, 42 |
| NOTE O-1 | T3 "on hand and none is bought" | "all owned (two rails ordered 2026-12-08), none left to buy" | `bom.md` lines 48, 49 |
| NOTE O-2 | FC6 omitted bearings and grease | FC6 adds 9 bearings (2 per anchor block, 1 per top guide) and grease | `bom.md` lines 59, 63 |
| NOTE O-3 | R2 "arrive on `release/topend/drilling_templates.md`" | "will be listed in the top-end release's drilling templates once that file exists"; bracket states the file is absent today | `release/topend/` listing |
| NOTE O-4 | X1 | No change (banned-code scan is a writer rule) | recheck2 |

Tags OPEN-A, OPEN-B, OPEN-6 in outline lines: 0.

## 2. Fact-Checker Job 3 UNVERIFIED items

| Item | Outline line | Value | Source read | Grade |
|---|---|---|---|---|
| FC2 | FC2 | 102 roll-in (36 + 42 + 8 + 16); 16 M6 x 16; 42 M6 x 25; 44 M6 x 22 (36 + 8); 86 fender (36 + 42 + 8); 4 wood screws | `bom.md` lines 55, 104 to 108, 131, 106, 107 | MATCH; the 58 / 44 split was in no file (fixed, O4) |
| FC3 | FC3 | 96 M4 drop-in (16 per rail x 6); 6 M6 roll-in; 6 M6 x 25; 6 M8 rods with 6 nuts and washers; 24 M4, 6 M5, 12 M6 heat-set; 120 M4 x 16 (96 + 24); 12 M5 x 20 tie; 6 M5 nuts | `bom.md` lines 103, 109, 110, 117, 118, 124, 125, 128 to 130 | MATCH |
| FC4 | FC4 | 24, 12, 18 M5 heat-set; 9 shoulder screws; 3 track rollers at 22 N m; 12 M5 x 20; 12 + 18 M5 x 30; 12 M5 x 25; 12 M5 x 50; 24 M4 x 16 block flanges | `bom.md` lines 53, 110, 113, 119 to 123, 129 | MATCH |
| FC5 | FC5 | 6 M6 x 30; 6 M6 x 16; 12 M8 x 110 with 12 nuts and 12 D16 washers; 3 M6 x 100; 6 M8 x 80 with 6 fender 24 x 2; 12 M4 x 20; 12 M6 cell bolts | `bom.md` lines 94 to 101, 111, 126 | MATCH; shim set has no BOM row (O3) |
| FC6 | FC6 | 12 M4 x 12; 12 M3 x 36 with 24 M3 x 8; 3 couplings; 3 locknuts; 12 M6 x 55; 6 M2.5 x 8 on 3 switches; 3 lift nuts | `bom.md` lines 51, 60 to 62, 102, 112 to 116 | MATCH for counts; DEFECT: 3 lift nuts counted at FC4 and FC6; deleted from FC6, noted as placed at the Ring group stage |
| FC7 | FC7 | 4 M6 x 16 holder to stand receiver | `bom.md` line 127 | MATCH |
| TM8 | TM8 | parking 130.16 above start; capture end 500 below; capture room 505.00 | `params.yaml` lines 32 (`travel_max` 500.0), 36, 37 (`park_stroke` 630.16), 723 (`capture_margin` 5); `step8_sweep.json` dz_range [-500, 135.16] | MATCH; 125 and "loading position" removed |
| ST4 170.99 | ST4 | arms start 170.99 mm out | `parts_cache/step8/descent_post.json` instance `descent_post_c` bbox y max -170.99; `descent_pad.json` same; `assembly_order.md` line 4 | MATCH (MEASURED) |
| ST4 262, 265.04 | ST4 | lobe axis 262, corners 265.04 | `parts_cache/step8/drill_ring.json` bbox y max 262.0; hypot(262, 40) = 265.036 | MATCH |
| T10 | T10 | lead screw bar bought plain at 1000 mm | `bom.md` lines 21, 52, 86 (Tr14x3 RH bar, 1000 mm lengths) | MATCH; line 52 still reads "buy with machined ends if offered" (writing-wave list) |
| Correction row 10 | row 10 | ring-to-boss 11.0; Detail 8.6.2 reads 10.00 | `params.yaml` line 900 (35 - 12 - 12 = 11.0); gameplan line 137 ("closes the 9.0 ring-to-boss item at 10.00") | MATCH |
| Line count | section 12 | 58 outline lines | coverage.py: 58; file 208 lines now (200 before) | MATCH; "194" appears nowhere in the outline |

Defects found and fixed in this pass: the FC2 58 / 44 split (O4), the FC6 duplicate of the lift nuts, the T3 "on hand" against the BOM's two ordered rails (O-1). Defects found, not fixed (release text): none in the outline beyond the writing-wave list.

## 3. Coverage and zero control

Run: `D:/Unleashed Robotics/_scratch/cutjig/m875_w10_outline_fix/cov.log` (script `D:/Unleashed Robotics/_scratch/cutjig/m875_w8_outline/coverage.py`, on the outline file).

- Outline lines 58; live plan rows 36 (O 12, T 11, K 13); in scope 34; mapped 34 of 34; questions mapped 7 of 7; mapped rows not live 0; referenced line ids absent 0; uncovered rows 0.
- Line problems 0; tag marking an open item 0; the 32 plain part names appear in ST and FC lines.
- Zero control: Q1 to Q7 each UNCOVERED when their line is deleted (R5, T5, T3, R4 + T10, CN2, L1, CN3); O-08 (CN3, ST4, TM7), O-15 (CN1, L0 to L4, TM6, U1, U2), K-17 (FC8, T2, TM4), T-05 (ST2, T7) each UNCOVERED. 10 of 58 line deletions strand a row.

## 4. Writing-wave list (carried from recheck2 section 10, plus new)

1. `print_list.md` lines 3 and 25: "297.6" to 297.0; line 45 printed-share sentence 37 of 73 = 50.7 %.
2. `bom.md`: add rows for the 24 V DC supply (3 x 2.0 A), 2-pole DC isolator with lockout hasp and lockout tag (Bought, model or standard, buy count); three step-stick drivers on hand, Vref 0.75 V, buy 0.
3. `bom.md` line 52: "buy with machined ends if offered" to "bar bought plain, ends turned in the shop".
4. `bom.md`: status on every Bought row, an Open items table and a "Why not printed" cell (K-12, K-13, R-13). Lift motor "on hand (DN 45...)" and home switch "on hand or buy" need an owned status.
5. NEW: `bom.md` has no shim stock row; add one for the 0.1, 0.2 and 0.5 mm steel shim set (FC5; params `descent.shim_set`).
6. `assembly_order.md` line 41 (L2): "Ring at park (+125)" to the parking position (130.16 above start); add the wood-block rest to steps 15 to 18; add the lamp mount and wiring step, the Covers and Needs column, fastener totals; wire the lead screws and drivers.
7. `assembly_order.md` line 29 (step 20): "straightedge across the three, then feeler" is a special tool under DN 63 (q); the shim step reads "shim until the three pad faces lie in one plane within 0.05 mm".
8. `assembly_order.md` line 3, L1 line 36 and all six files: phase codes, Design Note and ruling numbers, params keys, status words, persona names, `z_S`, pose letters, "(Step 8.7.2)" titles (outline section 11).
9. `basement_hours.md`: phase codes A0 to A6, S1 to S6, P0, P1; the hours row per step follows the eight stages.
10. `weld_list.md`, `cut_list.md`: "rulings 11, 17", "Designer".
11. `bom_purchased.md`, `bom_stock_allocation.md` (repo root): regenerate with `build_parts/bom_tools.py` (K-07, K-08).
12. `drilling_templates.md` column and ring hole rows: regenerate and diff after the anchor drop and carrier raise.
13. `release/topend/drilling_templates.md` does not exist; R2 reads "once that file exists".
14. R1 wording from `workorder.md` (repo root), no SBIR term.
15. NEW: Appendix B Q3 key reads "all owned, none bought"; the BOM reads "6 owned (4 kit + 2 ordered 2026-12-08)". T3 says two rails ordered; the plan owner aligns the key.
16. NEW: the 9 bearings (ASSUMED, `bom.md` line 59) and grease sit in FC6; the writer confirms the bearing sizes against the top-end note.
17. NEW: T-nut split source is `bom.md` line 108; the writer puts the 36 + 42 + 8 + 16 + 6 split in the Fasteners row.

## 5. Counts

Closure rows: 9 items (O1 to O9) and 4 notes closed; FC grading rows 12: 11 MATCH, 1 defect fixed (FC6 lift nuts) plus the 58 / 44 split fixed under O4; correction rows added to the outline: 4 (15 to 18); outline 58 lines, 208 file lines; blocked: none.
