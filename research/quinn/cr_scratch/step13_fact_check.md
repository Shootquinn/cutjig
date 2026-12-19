# Step 13 Fact-Checker: report_test_plan.md source check

Date 2026-12-18. Scope: the 44 FACT rows and 38 SEC rows (82 tests), plus the thesis statement and the cold-read answer key. Sources read: research/quinn/gameplan.md, params.yaml, release/bom.md, release/topend/bom.md, research/sean/gameplan.md, and `CUT JIG - QMOD.step` (extracted from step_zips/ to a scratch folder, product tree read from the STEP text, geometry read in FreeCAD 1.1.4 with Import.insert, global placements).

## Corrections made in report_test_plan.md (10 tests, 3 plan notes)

| Test | Finding | Correction |
|---|---|---|
| WD-A1 | gameplan.md:582 is WD-C2; WD-A1 is line 583 | Source to gameplan.md:583 |
| F-20 | release/bom.md:24 is link_socket; the motor L-bracket is line 25 | Source to release/bom.md:22, 25 |
| F-31 | The 90 degree V groove is params.yaml:755 (groove_angle); 756 is lower_depth | Source to params.yaml:750-751, 754-755 |
| F-29 | QMOD bevel OD (optimal bounding box, both bevels) 336.54 mm; params 336.64 | Value 336.5 mm, QMOD cited first (Q-R3) |
| F-33 | QMOD te_backcap: OD 236.0, overall 222.0 mm with the barrel skirt; 128.5 is the cup (params.yaml:838) | Criterion names the 128.5 cup and the 222.0 overall part; sources add release/topend/bom.md:18, QMOD te_backcap |
| F-25 | QMOD stabilizer ring volume 2.605e6 mm3 = 7.03 kg at 2.70 g/cm3 (params.yaml:569 density); the 5.724 kg is the repo model (2.120e6 mm3). Envelope 598.66 x 587.12 matches release/bom.md:30 | Mass 7.03 kg from the QMOD; 5.724 kg does not appear; renamed "Stabilizer ring" |
| DL-01 | QMOD SLED holds the stabilizer ring as an unnamed body | Lists the stabilizer ring and its role; sources add the SLED body and params.yaml:1098, 1101, 1109 |
| FR-02 | gameplan.md:1276 names the Carlos elbows only; "printed corner brackets" has no source line. QMOD FRAME joints are foot saddles (feet and inverted tops), two t_joints, Carlos | Criterion names those parts; sources add gameplan.md:542, 547 and QMOD FRAME |
| FR-03 | gameplan.md:547: the top bars come off for install and service because the stabilizer ring is wider than the top-triangle opening; the top end and drill lift out through the top triangle. The sled lifting out is not in the source | Criterion follows line 547 |
| PS-01 | "two-stage helical" is gameplan.md:1231-1235; line 1241 carries the ring-gear rotation only | Source adds 1231-1235 |

Plan notes: the QMOD note and the iris design note now carry the readings below; the term list adds "stabilizer ring" (synonyms that fail: lower ring, bottom ring, V-wheel ring). Tally rerun: 150 tests, suite checks PASS.

## Flagged item 1: stabilizer ring

The gameplan uses "stabilizer ring" for the lower sled plate: gameplan.md:88 (R2: drill ring top, stabilizer ring bottom), 537 (both carriages hang from it; the drill ring rides the link pipes above it), 541 (V-wheels on it), 547 (wider than the top-triangle opening). params.yaml:1098, 1101, 1109 and release/bom.md:30 give it the rail-block brackets, the three lead nuts and the V-wheels, 6061-T6 plate 20.

QMOD: no product carries the name. SLED holds one unnamed body (FreeCAD label SOLID001) that matches it: 20.0 thick, z 982.39 to 1002.39, envelope 598.66 x 587.12, lift nuts at z 982.4 to 1001.4 inside it, upper cage brackets standing on z 1002.4, lower cage brackets hanging to z 982.4, bottom link sockets on z 1002.4, V-wheels across z 974.6 to 1024.6. The drill_ring (12 thick, z 1744.39 to 1756.39, 2.386 kg at 2.70) sits on the link-pipe tops. Link pipe length in the QMOD is 722.0.

## Flagged item 2: iris throat against the collets

- Ruling: gameplan.md:1281 Q-R8(b), 101.5 for the 100 mm core. Left as written.
- Collet records: params.yaml:21 family 90.0 to 105.0 in 2.5 steps; all seven collets are in the QMOD (collet_090p0 to collet_105p0, 112.0 long). params.yaml:68 sizes the family envelope against the retired throat: collets.envelope_max 106.585 = 108.585 (params.yaml:12) - 1.0 - 1.0.
- QMOD, exported pose: the IRIS WORKINGS group (103 bodies) leaves a clear bore of 100.16 mm on the drill axis. The smallest radii are four bodies IRIS WORKINGS002 to 005 at r 50.08 (z 907.5 to 933.8), then the IRIS WORKINGS001 ring at r 51.85 (103.70), then the four leaves at r 57.33 (114.66). Inner barrel ID 133.35; PTFE sleeve ID 140.05.
- Result: the 102.5 and 105.0 collets hold cores larger than the 101.5 ruling and larger than the QMOD's 100.16 clear bore in its exported pose. The 100 mm core is 0.16 under the QMOD bore. CS-03 already fails any sentence that passes a core above 101.5 through the iris.

## Unresolved (for Quinn)

1. Iris throat: the ruled 101.5 sits below the 102.5 and 105.0 collets, and the QMOD iris pose gives 100.16. The ruling governs the report; whether the two largest collets stay in the family with this throat is Quinn's call.
2. F-43 inner barrel length: the QMOD INNER BARREL spans z 980.48 to 1712.89, 732.41 long. gameplan.md:569 (12.8 rebuild, Quinn ruling 2026-12-15, final) gives a 736.91 saw length after the top moved from z_F -119.5 to -115.0, which is the 4.5 difference. The QMOD carries the pre-12.8 barrel top. Q-R3 (QMOD authority) and the later 12.8 ruling disagree; F-43 left at 736.91 pending Quinn.
3. F-25 mass: 7.03 kg from the QMOD body against 5.724 kg in the repo model and release masses (params.yaml:569, 577 moving mass 42.561). Corrected to the QMOD under Q-R3; the moving-mass figure in params is not in the plan.

## Detector notes (outside the source check)

- P-CORE `\b(500|750|1000) mm (core|long)` fires on "1000 mm long" for the jackscrews (F-19). The Writer says "1000 mm lead screws", or the pattern narrows to `mm (core|long core)`.
- P-STALE `Sch(edule)? 40 pipe` fires on "Schedule 40 pipe" for the link pipes (F-27); "Schedule 40 PVC" passes.

## Rows checked with no change

All other FACT and SEC rows match their cited lines. QMOD object names cited by F-01, F-10, F-12 to F-15, F-18, F-20, F-22, F-26, F-27, F-30, FR-01, LM-01, LM-02, ST-02, ST-04, PS-03, IR-03 and DB-01 are present. The QMOD rail_low_a, t_crossbar and stand body are unnamed bodies (FreeCAD labels SOLID, SOLID003, SOLID002). QMOD values that agree with the plan: columns 1540, top bars 980, rails 200 and 1200, jackscrews 1000, collets 112 long, wing nut two wings at r 115.2 (230.4 tip to tip), back cap OD 236.0, drill ring 12 thick, stabilizer ring 20 thick.
