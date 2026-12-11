Corrections to the brief

- The brief says the Writer's report lists phrases kept for tests. The test-read forms were read from tests/release_rows_lib.py and release/release_check.py directly; the cells and sentences they read are untouched: the "N of M shop-made pieces = P %" strings in bom.md (DECLARED by release_check.py line 195), "Days waiting on prints: N" (T-12), "printer 20 h per day" in Rates (T-12), "Kerf 3 mm" (T-13), "The drivers-locked-out rule replaces the gear guards" and the "No park pin, park block, flag or gear guard is fitted" sentence (O-16), step 15 to 18 wood-block sentences (O-08), L1 and U1 (O-15), and every table row.
- The brief says "Do not run git". One read-only `git status` ran at the start of the session. No other git command ran; nothing was staged or committed.
- The brief says to count AI tells against signs_of_ai_writing.md. The release carries none of categories 2 (negative parallelism, "X rather than Y"), 3 (puffery and AI vocabulary), 6.1 (vocabulary), 8 (em dash) or 1.7 (procedural statements, the word "crush"): each scans 0 before and after. One negative-parallelism-shaped clause ("the bar is bought plain and only its ends are turned") was found by reading, not by the word scan; it is counted under category 2 below. The tells were category 1.2 to 1.5 (restated findings, usage instructions, column glosses), 5 (semicolon chains) and 6.4 (two names for one part).
- Measured value removed with its sentence: "Hands-on time is 111.9 h" (basement_hours.md). The value stays as "grand total 111.90" in the Totals table. MEASURED.

Tell counts by file (scanner: D:/Unleashed Robotics/_scratch/cutjig/m875_w14_editor/tells2.py; categories 1.3/1.4 usage instruction or signpost, 1.5 column or table framing, 1.2 restated finding, 2, 3, 1.7, 6.4, 5 semicolon chain, 8; "never interchanged" added by hand to 1.4 in assembly_order.md)

| File | Before | After |
|---|---|---|
| assembly_order.md | 7 | 0 |
| basement_hours.md | 4 | 0 |
| bom.md | 8 | 1 |
| cut_list.md | 2 | 0 |
| drilling_templates.md | 2 | 0 |
| print_list.md | 6 | 0 |
| weld_list.md | 2 | 0 |
| Total | 31 | 1 |

The remaining 1 is the bom.md line "Pieces 96; printed 37; shop-made (...) 73. Printed share ...", a run of figures that release_check.py reads; it stays.

Cuts (all in release/gen_release.py; the .md files are regenerated)

| Where | Cut or change | Principle |
|---|---|---|
| bom.md opening | "Order from it, and lay the parts out against it at the start of the build." | 1.3 and 1.4: instruction to the reader about the file; assembly step 1 already says to lay out against bom.md |
| bom.md Basis gloss | "Spares are 10 % on fasteners (a working value)" removed; the 10 % rule and OI-5 stay under Fasteners and inserts | 1.2: stated twice |
| bom.md Built parts | "The last column is the plain name." | 1.5: the column header reads Name |
| bom.md Open items | "Every working value above, with what closes it and when." | 1.5: caption restating the table header |
| bom.md Why not printed, lead screw | "the bar is bought plain and only its ends are turned" to "carries the thread and the bearing journals" | 1.2 (bar bought plain stands in the Note and Bought cells) and 2 (invents the alternative of turning the whole bar) |
| bom.md Stock to buy, lead screw bar | Note "bar bought plain" blanked | 1.2: third statement of the same fact |
| bom.md Rail block row | "2 kit blocks spare" to "2 spare" | 6.4 and term guard: "kit blocks" is a third use of "block" beside rail block and wood block; the Spares column carries the 2 |
| bom.md wood screw row | "load-cell box" to "cell box" | 6.4: one name for the part (cell box everywhere else) |
| cut_list.md | "Use it at the saw."; "The Part column holds ... and the Name column gives its plain name." to "Part is the model file name where the part has a model." | 1.3 and 1.5 |
| print_list.md | "Load the printer queue from the Print order table, and write the real hours beside the plan as each job finishes." | 1.4: the table header "Real h (record)" says it; the Print order paragraph says the same |
| print_list.md | "The plan total is 297.0 h of the 300 h cap, a margin of 3.0 h." (margin moved into the first paragraph); "only" cut from "only takes 242.1 h" | 1.2: the cap and the plan were stated in the paragraph above |
| print_list.md | "Cumulative with all seven collets 297.0 h; with one collet size 242.1 h." | 1.5: closing sentence restating the last cumulative cells and the 242.1 given above |
| print_list.md | "The same figures appear in bom.md." | 1.2 |
| print_list.md, drilling_templates.md, basement_hours.md, assembly_order.md | Part, Member and plain-name column glosses shortened to one clause | 1.5 |
| weld_list.md | "This file confirms that before any joint is cut or ordered for welding:"; the closing "No welds." | 1.3 and 1.2: "The build has no welds." opens the file |
| drilling_templates.md | "Use them at the drill press, the mill and the lathe," | 1.3 |
| assembly_order.md | "Read the three order constraints first, then work down the Steps table." | 1.4: coaches the reader |
| assembly_order.md | "The two are never interchanged." (after the wood block and rail block definitions) | 1.4: comment on the file's own vocabulary; the two definitions differ |
| assembly_order.md | "The mesh is the place where the bevel gear ... meshes with" to "is where ... meets" | 6.4 and wordiness |
| assembly_order.md Order and access | one 5-clause semicolon chain split into five sentences | 5 and the Writer-vs-Editor sentence-independence rule |
| assembly_order.md Load and unload | "So the drivers are locked out and the enable lamp reads OFF before any hand reaches ..." | 1.2: constraint 1, L1 and U1 state it |
| assembly_order.md L1 | "The lead screws hold the ring; no pin, block or flag is fitted." | 1.2: the table intro states it |
| assembly_order.md Fasteners by stage | "Totals per stage;" | 1.5 |
| basement_hours.md | "Use it to plan the month:"; "Every operation has minutes."; "Hands-on time is 111.9 h. The printer plan is 297.0 h (242.1 h with one collet size)."; the closing "Hands finish on day 26; the printer ... one collet size on day 13." | 1.3, 1.5, 1.2: the Totals table carries the hours; the opening paragraph now carries days 26, 15 and 13 once; the closing line keeps only "Days waiting on prints: 0." for T-12 |

Writer additions kept: the Order constraints, Terms (wood block against rail block, mesh, drivers, lockout), Order and access content, the How to read the Basis column gloss, the "How to read the positions" section, the Name columns, the Stage column, the repeated "The ring group stays on the three wood blocks" in steps 16 to 18 (order constraint, DN 63 (q)).

Term and code checks
- Wood blocks and rail blocks: 4 uses of "wood block" in assembly_order.md steps and constraints, 2 in basement_hours.md, all for the three base blocks; every "rail block" is the HGH15CA carriage. No swap.
- No fixture or special tool: the scan for fixture, special tool, jig plate and gauge block returns 0 in all 7 files.
- Appendix A classes (DN and ruling numbers, step and gate codes, params keys, persona names, pose letters, z_S, S and P codes): 0 matches in all 7 files (scanner banned.py in the same folder, hole-label rows excluded).
- "crush": 0.

Runs (after the last regeneration)
- python release/gen_release.py: GEN_OK, hands 111.9 h, hands last day 26, print end day 15, waiting days 0. Numbers identical to the pre-edit release.
- python release/release_check.py: exit 0, 0 failures.
- pytest tests/test_release_check.py tests/test_release_rows.py tests/test_params_bom.py: 456 passed in 293.45 s.
- Working copies and logs: D:/Unleashed Robotics/_scratch/cutjig/m875_w14_editor/ (before/ holds the pre-edit release and gen_release.py).
