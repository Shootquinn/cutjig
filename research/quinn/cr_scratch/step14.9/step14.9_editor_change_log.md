# Step 14.9.2 Editor change log

The Editor, 2026-12-20, editing mode. Input copy: `step14.9/report_outline_pre_editor.md`. Output: `report_outline.md` in place. 18 sentences changed; no paragraph cut; no covers comment moved; no claim, number, term or citation added or removed.

## Changed sentences

| Id | Before | After | Rule or sign |
|---|---|---|---|
| P1.1 | A collet holder and a family of collets were developed to hold cores ranging in diameter from 90 to 105 mm. | A collet holder and a family of collets were developed to hold cores from 90 to 105 mm in diameter. | R4 clarity; 6.5 order (noun after its range) |
| P1.1 | The drill is attached to a sled, which consists of custom fixturing to hold and actuate the drill and iris mechanism and is attached to a linear motion system. | The drill is attached to a sled, which consists of custom fixturing to hold and actuate the drill and iris mechanism. The sled is attached to a linear motion system. | R4 clarity; rule 19 (second "is attached" read as the fixturing's); split, order kept |
| P2.2 | The frame is a free-standing base, three 1540 mm 30-6060 extrusion columns and three 980 mm top bars that form the top triangle. | The frame is a free-standing base, three 30-6060 extrusion columns 1540 mm long and three 980 mm top bars that form the top triangle. | Rule 21, two figures stacked before one noun |
| P3.3 | ...drive the sled through brass nuts in the stabilizer ring. | ...drive the sled through brass lead nuts in the stabilizer ring. | 6.4 elegant variation; P4.2 and DL-01 say "lead nuts" |
| P3.4 | Each jackscrew hangs from a bearing in its top guide and turns on a geared NEMA 17 motor below it. | Each jackscrew hangs from a bearing in its top guide, and a geared NEMA 17 motor turns it from below. | Rule 19; "turns on a motor" read as resting on it; actor named |
| P3.6 | The 100-to-1 geared NEMA 17 lift motors hold the sled with the power off. | The lift motors have 100-to-1 gearheads and hold the sled with the power off. | Rule 20, five-word noun stack; "geared NEMA 17" already in P3.4 |
| P5.6 | The iris bevel, a second 96-tooth ring with its teeth up, turns about the flange on a ball race between the two bevels. | The iris bevel is a second 96-tooth ring with its teeth up and turns about the flange on a ball race between the two bevels. | 6.5, appositive wedged between subject and verb |
| P5.7 | The compound planetary gearbox in the back cap reduces the iris drive with a gear reduction ratio of 16 (in) to 1 (out). | The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out). | Redundancy, "reduces ... reduction"; comment C1 phrase kept verbatim |
| P5.13 | ...holds it in the drill for the lift out. | ...holds it in the drill during the lift. | Rule 21, project-sense "lift out" |
| P5.14 | Turning the inner barrel against the outer barrel opens and closes the iris at their tip ends. | The inner barrel turns against the outer barrel to open and close the iris at their tip ends. | Rule 19, gerund subject; actor first |
| P5.17 | At idle the NEMA 17 motors run in step with the drill, ... | At idle the iris motors run in step with the drill, ... | Rule 21; "the NEMA 17 motors" also names the lift motors; Appendix A term "iris motors" |
| P5.18 | To close the iris, the NEMA 17 motors slow, the sun turns against the back cap and the output spider turns the inner barrel slowly against the outer barrel. | The iris closes when the iris motors slow, the input sun turns against the back cap and the output spider turns the inner barrel slowly against the outer barrel. | 6.5 fronted purpose; rule 21 motor and sun named as in P5.16 |
| P5.19 | ...aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in wall, separated by a PTFE sleeve. | ...aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in walls and a PTFE sleeve between them. | Dangling participle; agreement |
| P5.21 | Printed tooling prepares both barrels, with drill guides for the radial screw holes and two saw cut jigs for length. | Printed drill guides locate the radial screw holes in both barrels, and two printed saw cut jigs set the barrel lengths. | Rule 19; abstract subject ("tooling prepares"); DB-03 term "saw cut jigs" kept |
| P6.2 | Seven collets, one for each 2.5 mm step from 90 to 105 mm, give the core holder its range of core sizes. | The core holder takes cores from 90 to 105 mm in diameter with seven collets, one for each 2.5 mm step. | 6.5, appositive before the verb; delayed payload |
| P6.4 | The wing nut runs on a thread so that it transfers enough compressive load to the collet to hold the core. | The wing nut runs on a thread to transfer enough compressive load to the collet to hold the core. | Cut "so that it" |
| P7.1 | The jig builds from extrusion, ..., PVC pipe and printed parts, counted in Table 1. | Table 1 counts the jig's extrusion, ..., PVC pipe and printed parts. | Dangling participle "counted in"; intransitive "builds from" |
| PB.10 | Specific energy equals the cut energy divided by the kerf volume. | Specific energy is the cut energy divided by the kerf volume. | 6.2 copula |

## Tells found, by category

| Category | Count | Where |
|---|---|---|
| 1 Performative epistemics, 1.7 procedural words | 0 | |
| 2 Negative parallelism (all forms) | 0 | |
| 3 Puffery, dangling -ing | 0 puffery; 2 dangling participle | P5.19, P7.1 |
| 6.2 Copula avoidance | 1 | PB.10 |
| 6.4 Elegant variation | 2 | P3.3 brass nuts vs lead nuts; P5.17, P5.18 "NEMA 17 motors" for the iris motors |
| 6.5 Plain order (appositive, gerund subject, fronted clause, noun stack) | 8 | P1.1 (x2), P2.2, P3.4, P3.6, P5.6, P5.14, P5.18, P6.2 |
| 8.1 Dashes as punctuation | 0 | |
| Trick sentences (CLAUDE.md forms 1 to 8) | 0 | |
| Redundancy after the merge | 2 | P5.7 "reduces ... reduction"; P6.4 "so that it" |

## check_plain_order.py

`scripts/check_plain_order.py report_outline.md --step 14.9`: FLAG 3, all PASSIVE, all in Quinn's thesis P1.1 ("were developed", "is attached" twice). Kept under R4: his content and voice; the passives are grammatical. Residue for the Writer. COLON 0, SEMI 0, PERSON 0. Report: `step14.9/step14.9_editor_check_plain_order.md`.

## Checks

- `validate_outline.py report_test_plan.md report_outline.md`: exit 0, RESULT PASS; detector hits []; P-OLDNAME []; P-INTCITE []; kept with disposition unchanged (P1.1, PB.1, PB.3, PB.7 P-TORQUE; PB.7 P-STALE).
- `tally_report_tests.py report_test_plan.md`: Suite checks PASS (0 problems).
- `citation_watch.py report_outline.md`: citations 5 in 5 paragraphs, 1 per sentence; flags 0.

## Quinn's thesis: possible fact errors (not changed)

1. "a second bevel ring, which transmits torque to a compound planetary gearbox attached to the inner drill barrel." The gearbox sits in the back cap, which is screwed to the outer barrel (P5.8, P5.20); the output spider is the part joined to the inner barrel. "Attached to the inner drill barrel" holds only for the output spider.
2. "built from 30-6060 aluminum extrusion and 3D printed parts." The jig also uses aluminum plate (drill ring), marine-grade plywood (stabilizer ring), aluminum barrel tube and PVC link pipe (P7.1, P7.2). An omission, not a wrong number.

## Words in a project sense (rule 21, marked for the Writer)

"capture stroke" (P4.1), "aft face" (P5.2), "spider" (P5.11, P5.18, P5.20), "air close" (PB.3, PB.6), "leaf pass" (PB.9), "trunk energy" (PB.5, PB.6), "collet hold" (PB.7).
