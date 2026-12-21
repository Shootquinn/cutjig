# Step 18.1 The Designer: communication review, CS-01 echo table, visual-element audit

Input: `report_draft_editor.md` (312 lines, Step 17 final), diff `step18_diff_copy_to_editor.md` (29 text rows). Line numbers are lines of `report_draft_editor.md`. Visual gate NOT RUN: no render exists until 19.4.

## 1. Section verdicts

| Section | Verdict | Line | Note |
|---|---|---|---|
| 1 Thesis Statement | PASS | 13, 15 | Parts, materials, drives and the measurand are named; Figure 1 call-out present. |
| 2 Frame | PASS | 28 to 40 | Base, columns, top triangle, brackets and the lift-off fit are located. |
| 3 Linear Motion System | PASS | 53, 59 | Rail, screw, nut and motor are located; lead and step resolution given. No source gives a purpose for the 200 mm rail piece. |
| 4 Sled | FINDING | 79 | F4: weight path omits the stabilizer collar that L12 names. |
| 5 Drill | FINDING | 93, 115, 117 | F1: 16-to-1 ratio against the release ratio of 6. F3: back cap position on the drill is not given. |
| 6 Core Holder | FINDING | 137, 143 | F5: no location for the core holder in the jig. F2: wing nut size against the print list. |
| 7 Bill of Materials | FINDING | 149, 156 | F6: Table 1 has no call-out; "class" is not defined. |
| Appendix A Electronics | PASS | 169 to 217 | Driver groups, signal drive, supplies and ground are complete; Figure A1 and Table A1 called out at 169. |
| Appendix B Energy Measurement | FINDING | 235, 241 | F7: core holder rotation not stated. F8: line 241 repeats line 235. |
| References | PASS | 299 to 311 | Four entries; each is cited in the body (160, 187, 239, 257). |

## 2. CS-01 echo table (A.16)

| Value | Authoritative source | Derived locations | Match |
|---|---|---|---|
| Collet range 90 to 105 mm | L21, line 135 | 13 (L2) | yes |
| Seven collets, 2.5 mm steps | L21, line 135 | none; `params.yaml:21` lists 7 diameters 90.0 to 105.0 | yes |
| Collet length 112 mm | `release/print_list.md:12` (112.0) | 137 | yes |
| Capture stroke 500 mm | L10, line 65 | none | yes |
| Outer barrel 6.0 in OD, 1/8 in wall | L20, line 127 | `release/bom.md:80` 6.000 x 0.125 | yes |
| Inner barrel 5.5 in OD, 1/8 in wall | L20, line 127 | `release/bom.md:81` 5.500 x 0.125 | yes |
| Outer barrel length 790.5 mm | `release/bom.md:80`, `release/cut_list.md:16` | 129 | yes |
| Inner barrel length 732.4 mm | Quinn ruling 2026-12-18, inner barrel length from the QMOD (`report_test_plan.md:24`); QMOD 732.41 (`step13_fact_check.md:38`) | 129 | yes against the ruling; `release/bom.md:81` and `release/cut_list.md:17` carry 736.91: NONCONFORMANCE N1 |
| 96-tooth bevel rings | L15, line 97 | 13, 105, 109 (L17); `release/topend/bom.md:11-12` 96T | yes |
| 16-tooth pinions | L16, line 103 | 105; `params.yaml:655` | yes |
| Bevel 6 to 1 | 105 (96/16) | 115 (L18) | yes |
| Input stage 60T sun, 5 x 20T planets, 100T ring | L18, line 115 | `release/topend/bom.md:19, 20, 25` | yes |
| Output stage 20T sun, 3 x 40T planets, 100T ring | L18, line 115 | `release/topend/bom.md:19, 21, 25` | yes |
| Stage ratios 2.667 and 6 | 117 (1 + 100/60, 1 + 100/20) | none | yes (arithmetic) |
| Gearbox 16 to 1 | L18, line 115 | 117 (2.667 x 6) | NO against `release/instrumentation_plan.md:43` (ratio 6, input carrier free): F1 |
| Bevel OD 336.5 mm | 99 | `release/topend/print_list.md:9-10` (336.5 x 336.5) | yes |
| Ball race 74 x 12.7 mm, PCD 302 mm | 111 | `release/topend/bom.md:35`; `params.yaml:751` | yes |
| Back cap OD 236 mm | 93 | `params.yaml:709` (D236 over the cap OD) | yes |
| 50 mm arm | L37, line 233 | 235 (0.050 m), 251 (L40), 253; `release/instrumentation_plan.md:113` | yes |
| 180 N stop, 9.0 N m | L43, line 269 | 253, 271; `release/electrical.md:52` | yes (180 x 0.050 = 9.0) |
| 2.2 J air-close limit | 247 | `release/instrumentation_plan.md:111, 173` | yes |
| 9.7 A, 36 V supply | L31, line 197 | 199, 259; `release/electrical.md:12` | yes |
| 100-to-1 lift gearbox | L9, line 57 | 59, 209 (L33); `release/bom.md:63` | yes |
| Kerf radii 67.5785, 70.7535 mm; 3.175 mm leaf | 277 | `release/instrumentation_plan.md:133, 138` | yes |
| Sled base 20 mm marine-grade plywood | L24, line 154 | 71 (L11); `release/bom.md:30` Stock column | yes; `release/bom.md:30` also says "6061 plate": NONCONFORMANCE N2 |
| Sled base 599 x 587 mm, PVC 722 mm | 73 | `release/bom.md:23, 30` (598.7 x 587.1, 722.0) | yes |
| Wing nut 230 mm across | 143 | `release/print_list.md:24` bbox 225.5 x 225.5; `params.yaml:155` span 230 | NO against the print list: F2 |
| Frame lengths 1540, 980, 952, 644 mm | 28 | `release/cut_list.md:9-12` | yes |

## 3. Visual-element audit

Figure 1 caption (line 19, L3) names the core holder, frame, linear motion system, sled and drill. Sections 6, 2, 3, 4 and 5 define each item, and the comment at line 21 promises a schematic of the whole jig. Coherent. Body call-out at line 13. PASS.

Table 1 caption (line 149, L23): "by class with counts, no fasteners." No body sentence calls out Table 1, and Section 7 text (154 to 160) names materials, not classes. `release/bom.md` Class column has five classes: printed, plate-jigsaw, whole-8020, sheet, bought. Counts are not checkable until the table is built at Step 19. F6.

## 4. Cold-read fixes (17.7)

All 20 fixed marks hold in the final text: rows 2, 3, 4, 12, 13, 14, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 32 of `step17_editor_cold_fix_log.md` checked at lines 28, 40, 53, 111, 117, 162 (cut), 175, 193, 199, 211, 235, 241, 253, 259, 265, 271, 277. No regression. Fix row 25 introduced a repeat (F8).

## 5. Findings

| # | line | sentence | finding | source | proposed fix | owner |
|---|---|---|---|---|---|---|
| F1 (major) | 115 (L18), 117 | "...gives the iris drive a gear reduction ratio of 16 (in) to 1 (out)..."; "Thus, the input stage gives 2.667 to 1, and the output stage gives 6 to 1." | Release files give an iris ratio of 6: the iris rod drives the sun shaft, both suns are on one shaft, and the input carrier is free, so the 2.667 stage carries no torque. The plan's close of 62 deg relative at 4 rpm motor difference over 94 s works only at ratio 6. Line 117 chains the stages. QMOD not opened in this review. | `release/instrumentation_plan.md:43, 162`; `release/topend/bom.md:25` (one sun shaft, 60T and 20T); `step12.1b_manager_open.md:286` (R9: iris ratio 6, input carrier free) | Orchestrator checks the QMOD sun shaft and input carrier. If ratio 6 holds, Quinn corrects L18; line 117 becomes "The iris drive turns the sun shaft, the ring attaches to the back cap, and the output carrier gives 6 to 1. The input carrier turns free." | Orchestrator (L18); Editor (117 after the ruling) |
| F2 (major) | 143 | "The wing nut is 230 mm across." | Print bounding box of the wing nut is 225.5 x 225.5 mm; a 230 mm span does not fit in it. | `release/print_list.md:24`; `params.yaml:155` (span 230, DECLARED) | "The wing nut is 225.5 mm across." after the Orchestrator confirms the print record | Editor |
| F3 (major) | 93 | "The back cap is one printed PLA part with an outer diameter of 236 mm." | Back cap position on the drill is not given (cold mark 10 on L14). The reader cannot tell that it turns with the outer barrel, which L19 needs. | `release/topend/bom.md:57` (TB-32, back cap skirt to outer barrel, 12 x M6); `params.yaml:896` (outer barrel top on the back-cap lip) | Add: "Twelve M6 screws attach the back cap to the top of the outer barrel. Thus, the back cap turns with the outer barrel." | Editor |
| F4 (minor) | 79 | "Thus, the drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring." | Says all the weight; L12 says most, with some on the stabilizer collar (cold mark 8). | L12, line 77 | "Thus, most of the drill weight goes from..." | Editor |
| F5 (major) | 137 | Section 6, no location sentence | The report never says where the core holder is in the jig. | `release/assembly_order.md:111` (stand receiver on the stem); `report_test_plan.md:38` (stand receiver = collet holder) | Add at the start of line 137: "The collet holder attaches to the 644 mm extrusion of the base T." | Editor |
| F6 (major) | 156 | Section 7 support line | Table 1 has no call-out; "class" in the caption is not defined. | L23, line 149; `release/bom.md` Class column | Add: "Table 1 lists the parts in five classes: printed parts, plates cut with a jigsaw, whole extrusions, cut sheet and bought parts." | Editor |
| F7 (minor) | 235 | "The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm." | The core holder must turn for the arm to load the cell; no sentence says so (cold mark 24 on L37). | `release/instrumentation_plan.md:67` (holder rotary mount under the sample holder) | Add before it: "The core holder turns on a rotary mount, and its 50 mm arm applies the reaction force to the load cell." | Editor |
| F8 (minor) | 241 | "The G-code goes from the logger to the Arduino Mega through Universal Serial Bus (USB)." | Repeats "The logger sends the G-code to Marlin." at line 235; only USB is new. | lines 235, 241 | "The logger connects to the Arduino Mega through Universal Serial Bus (USB)." | Editor |
| N1 (NONCONFORMANCE) | 129 | "...the inner barrel is 732.4 mm long." | Report matches Quinn's QMOD ruling; release BOM and cut list still give the pre-ruling 736.91 saw length. Authority set contradicts itself. | `report_test_plan.md:24`; `step13_fact_check.md:38`; `release/bom.md:81`; `release/cut_list.md:17` | Orchestrator rules the release saw length; report text stands. | Orchestrator |
| N2 (NONCONFORMANCE) | 71, 154 | sled base material | `release/bom.md:30` Stock column says marine-grade plywood 20; the same row's note says "6061 plate". | `release/bom.md:30`; `report_test_plan.md:24` (Quinn: marine-grade plywood, 20 mm) | Orchestrator corrects the bom.md note; report text stands. | Orchestrator |

## 6. Squawk rows

| word | POS | gloss | reason |
|---|---|---|---|
| rotary mount | n | Bearing mount under the core holder that lets the holder turn against the load-cell arm | Part name (STE Rule 1.5), F7; `release/instrumentation_plan.md:67`; no approved word names it |

## 7. Verdict

FAIL. A.16: N1 and N2 block close. F1 names a locked false fact with its sources and needs a QMOD check and Quinn's ruling. After F1, N1 and N2 are ruled, the report text is PASS WITH FIXES on F2 to F8.

Counts: Orchestrator 1 major (F1), 2 nonconformances (N1, N2); Editor 4 major (F2, F3, F5, F6), 3 minor (F4, F7, F8).

SIGNED, The Designer, 2026-12-21.
