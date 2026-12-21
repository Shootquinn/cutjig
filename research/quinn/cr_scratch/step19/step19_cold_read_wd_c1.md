# Step 19.7b WD-C1 score

Key: `report_test_plan.md` "Cold-read question set and answer key (WD-C1)", 7 questions. Mapping (`step19_software_engineer_final_run.md` section 6): a = known-bad (core holder, collet holder, collet, wing nut and clamp sleeve material deleted), b = report (PDF text), c = zero (`method/tdd_method.md`). Score 1, 0.5 or 0 per question against the key concept, any wording.

## Read b (report)

| # | Answer (summary) | Key concept | Score | Reason |
|---|---|---|---|---|
| 1 | Holds a rock core in a collet, lowers a drill over it, closes a four-leaf iris to cut the core, measures specific energy | Core in a collet in the core holder; linear motion system lowers sled and turning drill; iris closes to sever the core | 1 | Collet hold, drill lowering and iris sever all present |
| 2 | Wing nut on the collet holder thread drives a clamp sleeve down, compressing the slotted collet evenly around the core; PTFE washer between | Collet in the collet holder; threaded wing nut drives a clamp sleeve down to compress the collet with even pressure | 1 | Every element present |
| 3 | 90 to 105 mm, seven collets at 2.5 mm increments | 90 to 105 mm, seven collets in 2.5 mm increments | 1 | Exact |
| 4 | Sled on HIWIN HGR15 rails on the three columns; three 100-to-1 geared NEMA 17 motors turn three Tr10x8 leadscrews, lead nuts on the sled base | Sled on linear rails on three columns, one leadscrew per column, geared NEMA 17 motors | 1 | Every element present |
| 5 | Three NEMA 23 motors drive 16-tooth pinions on the 96-tooth bevel ring integral to the drill flange | Three NEMA 23 motors, pinions, 96-tooth bevel ring integral with the flange | 1 | Every element present |
| 6 | Three NEMA 17 motors, second up-facing 96-tooth bevel ring, 16-to-1 compound planetary gearbox in the back cap, output spider turns inner barrel against outer barrel | Three NEMA 17, second up-facing 96-tooth ring, compound planetary in the back cap (16 to 1), inner barrel against outer barrel closes the iris | 1 | Every element present |
| 7 | 30-6060 extrusion: three 1540 mm columns, three 980 mm top bars, base T on plywood, 3D-printed PLA brackets | 30-6060 extrusion, 3D-printed brackets, free-standing base, three columns, three top bars forming the top triangle | 1 | Base, columns, top bars and printed brackets present; "top triangle" term absent, concept carried by three top bars |

Total b: 7 of 7.

## Read a (known-bad control)

| # | Answer (summary) | Score | Reason |
|---|---|---|---|
| 1 | Lowers a drill over a core sample, closes the iris to sever the core, measures specific energy | 0.5 | Drill lowering and iris sever present; core holding in a collet absent |
| 2 | Not stated | 0 | No clamping source left in the input |
| 3 | Not stated; only a 100 mm reference core for kerf | 0 | No collet range in the input |
| 4 | Sled on HGR15 rails on three columns, three geared NEMA 17 on 1 m Tr10x8 leadscrews | 1 | Every element present |
| 5 | Three NEMA 23, 16-tooth pinions on the 96-tooth bevel ring integral with the flange | 1 | Every element present |
| 6 | Three NEMA 17, second up-facing 96-tooth ring, 16-to-1 compound planetary in the back cap, inner barrel against outer barrel | 1 | Every element present |
| 7 | 30-6060 extrusion, columns, top bars, T base, printed PLA brackets | 1 | Every element present |

Total a: 4.5 of 7. Fails questions 2 and 3 as planted.

## Read c (zero control)

All seven "Not stated"; the reader identified the input as the TDD method document. Total c: 0 of 7.

## Result

| Read | Role | Score | Criterion | Result |
|---|---|---|---|---|
| b | report | 7 of 7 | at least 6 of 7 | PASS |
| c | zero control | 0 of 7 | 0 of 7 | PASS |
| a | known-bad control | 4.5 of 7; Q2 0, Q3 0 | fails questions 2 and 3 | PASS |

WD-C1: PASS. Defects on the report read: none.

## Reader b marks (AU-04 append, not WD-C1 defects)

| # | Input b line | Mark | Draft line | Lock | Owner |
|---|---|---|---|---|---|
| 1 | 4 | "Three smaller NEMA 17 motors close the iris" reads as smaller than the lift NEMA 17s; comparison intended is to the NEMA 23s | 13 | L2 | Quinn, Step 20 list |
| 2 | 15 | "500 mm capture stroke": captured object and relation to 1 m leadscrews and 1400 mm rail not stated | 65 | L10 | Quinn, Step 20 list |
| 3 | 25 | Iris works by a rate difference between barrels; report does not state the iris motors track the drill motors during the cut | 121 | L19 | Quinn, Step 20 list |
| 4 | 94 | Table 1 row "Iris drive shaft" appears nowhere in the body | 216 | none | Editor (name the part in the drill or iris text, or Engineer confirms the row) |

SIGNED, The Software Engineer, 2026-12-21.
