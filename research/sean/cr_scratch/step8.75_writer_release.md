Corrections to the brief

- The brief says part ids stay only in key columns the tests or the shop match. The tests read more than the Part column: bom.md Built parts "Part" and "Cache part" (cell index 0/1 prefixes, Qty at index 3), print_list.md Part, drilling_templates.md Member (Members and Holes), assembly_order.md Parts, and the basement_hours.md day plan work and printer cells. The plain name is therefore an added last column (Built parts, print list, cut list, drilling Members), never a replacement. DECLARED (tests/test_release_check.py controls index the cells).
- The brief says to remove phase codes A0-A8/S1-S6/P0/P1. T-12 and the day plan read A-codes. They stay in the assembly Phase column and in the day plan work cells as "stage name + code" (for example "Columns A2 4.0 h"); S/P codes are gone everywhere. Recommend the Software Engineer re-key T-12 on stage names, after which the A-codes can go. DERIVED from the tests.
- The brief says to keep Basis/status cells. They stay verbatim in form (DECLARED, DERIVED, ASSUMED, MEASURED, user's); the gloss at the top of bom.md defines each in plain words. The status words are the only status vocabulary left in the release.

Numbers (unchanged, MEASURED from the regenerated files)
- Print plan 297.0 h (margin 3.0 h), hands 111.9 h, hands finish day 26, printer done day 15, 0 waiting days, 37 printed of 73 shop-made pieces (50.7 %), 108 T-nuts (102 + 6 roll-in, 96 drop-in is a separate count in the Fasteners table). The generator's numeric code was not touched.

Appendix A scan (counts over release/*.md; tests-read cells and hole labels excluded)
| File | Before | After |
|---|---|---|
| assembly_order.md | 76 | 0 |
| basement_hours.md | 258 | 0 |
| bom.md | 181 | 0 |
| cut_list.md | 15 | 0 |
| drilling_templates.md | 218 | 0 |
| print_list.md | 31 | 0 |
| weld_list.md | 8 | 0 |
| Total | 787 | 0 |
Raw counts with nothing excluded: 787 before, 462 after; the 462 are part ids in key columns, A-codes in the Phase/day-plan cells, hole-label rows and Basis words.

Per file
- bom.md: opens with a purpose paragraph; the "How to read the Basis column" gloss gives the four plain readings plus ASSUMED/user's. Built parts gains a plain Name last column. Notes lose params keys, DN, rulings and persona names ("working rule", "working value" in place of "ASSUMED" in prose). Bought rows keep Basis/status and the OI pointers; "Linear block" is now "Rail block"; "PVC socket" is "link socket"; "Dold nut" is "lift nut". Open items intro reads "Every working value above, with what closes it and when." Engineer fact needed: none.
- cut_list.md: purpose, Name column after Part, plain stock notes, "Kerf 3 mm" kept (test-read). Part column keeps "column a, b, c", "t_crossbar", "t_stem".
- print_list.md: purpose and plan paragraph, Plain name last column, plain Print order with PLAIN_JOB names, orientation wording "turned about X/Y/Z". FIX/Designer/DN text removed. Kept: the "Slicer pass" row text and Part column ids.
- weld_list.md: purpose; "No welds." kept.
- drilling_templates.md: purpose, a "How to read the positions" section defining s, t, z, D-sizes and hole labels, Name last column in Members. Trestles, DOCX, z_S, Designer text removed. Hole labels and Member ids kept.
- assembly_order.md: purpose, the three order constraints numbered up front (lockout and lamp off; T-nuts before covering; ring group on three wood blocks until the lead screws carry it), Terms section (ring group, wood block vs rail block, mesh, drivers, supply, isolator, lockout tag, enable lamp, start/parking/capture positions, outboard, bottom end, column frame), step text rewritten one claim per sentence; a "Stage" column added. No fixture or special tool appears (the straightedge sentence is gone). Wood blocks and rail blocks are never interchanged. Kept for tests: Phase codes A0-A8; Parts ids.
- basement_hours.md: purpose, Rates header "Rate (working value)", Operations last column "Stage or shop work" with names, assembly rows titled by step, day plan with stage names (A-codes after assembly stages), "longest jobs" in plain names. The slicer-pass operation text uses "foot saddle".

Engineer facts needed: none. Not edited: tests, CLAUDE.md, gameplan.md, accumulator.md, research/quinn.
