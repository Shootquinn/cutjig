# Step 18.3 The Systems Engineer: interfaces, load paths, limits, check_ste

Input: `report_draft_editor.md` (312 lines, Step 17 final). Line numbers are lines of that file. Designer rows F1 to F8, N1, N2 and Fact-Checker rows 1 to 11 are not repeated; rows below that touch them add a fact only.

## 1. Interface table

| Joint (report line) | Parts | Hardware or fit in the report | Design record | Agree |
|---|---|---|---|---|
| Column foot (34) | column, foot saddle, base T | printed bracket; M6 in roll-in T-nuts "to the slots" | `release/assembly_order.md:33`, `ASSEMBLY.md:40`: socket fit 0.3 clear, no bolt in the column; 8 x M6 x 22 into the bar | partial: SE-8 |
| Column top (34, 40) | column, top saddle, top bar | 0.3 mm clearance, no screw into the column | `release/assembly_order.md:31`, `ASSEMBLY.md:41` | yes |
| Top-bar corners (26, L4) | top bar, top bar | not stated | `release/assembly_order.md:32`: 2 gussets per vertex, 24 x M6 x 16 | SE-8 |
| Base T (34) | stem, crossbar | 2 printed T brackets, M6 | `release/assembly_order.md:30` (24 x M6 x 16) | yes |
| T to plywood (28) | base T, plywood sheet | "on" only | `release/assembly_order.md:87`: 42 x M6 x 25 from below | SE-8 |
| Rail to column (53) | HGR15, column | M4 in drop-in T-nuts, inboard face | `release/assembly_order.md:56-60`, `release/bom.md:115-116` | yes |
| Blocks on rails (53, L11) | HGH15CA, rail, carriage bracket | 2 per column; brackets on blocks | `release/bom.md:117, 119`, `ASSEMBLY.md:22` | yes |
| Lead nut to sled base (59) | lead nut, sled base | 4 x M3 | `release/bom.md:62, 121` | yes |
| Leadscrew to column (57, L9) | leadscrew, top guide, screw support | "attaches to the side of each column" only | `ASSEMBLY.md:29, 46, 47`; `release/assembly_order.md:104, 106, 109` | SE-3 |
| PVC pipe to plates (73, L11) | pipe, sled base, drill mounting ring | not stated since Step 17 (diff row 6) | `release/bom.md:129-132`, `ASSEMBLY.md:27` | SE-2 |
| Support box to drill mounting ring (79) | support box, drill ring | 4 x M6 | `release/topend/bom.md:55, 60` (TB-30, TB-35) | yes |
| Pinion shaft in box (79, 105) | 12 mm shaft, bushings, coupling | 2 bronze bushings; flexible coupling | `release/topend/bom.md:16, 36, 37`; `release/topend/assembly_order.md:21, 26` | yes |
| Stabilizer collar (73) | collar, outer barrel, V-wheels | "attach near the bottom end"; V-wheels in V groove | `release/bom.md:126-128, 133`: 4 x M5 x 35 clamp; `ASSEMBLY.md:26, 51` | partial: SE-5 |
| Flange to back cap (93, L14) | drill bevel flange, back cap | "bolts" | `release/topend/bom.md:56` (TB-31, 12 x M6 x 16 radial); `release/topend/assembly_order.md:18` | partial: SE-4 |
| Back cap to outer barrel (93) | back cap, outer barrel | not stated | Designer F3 | F3 |
| Ball race (111, L17) | drill bevel, iris bevel | 74 x 12.7 balls, V grooves | `release/topend/bom.md:35`; `release/topend/assembly_order.md:22` | yes |
| Iris bevel to gearbox (L2, 117) | iris bevel, sun shaft | not stated | `release/topend/bom.md:25, 26, 41, 42` (TB-18, TB-21, TB-26, TB-27); `release/topend/assembly_order.md:25` | F1 fact row |
| Ring to back cap (117) | PSRU housing, back cap | "attaches" | `release/topend/bom.md:58` (TB-33, 6 x M6) | yes |
| Output spider to inner barrel (121, 123) | spider, inner barrel | "turns the inner barrel" | `release/topend/bom.md:59` (TB-34, 6 x M6 x 12, C2) | yes |
| Iris leaves to barrels (123) | leaves, barrels | not stated | no release record; QMOD | SE-6 |
| Collet holder, sleeve, wing nut, collet (141, 143) | collet holder, clamp sleeve, collet, wing nut, PTFE washer | thread on collet holder; washer between nut and sleeve | `ASSEMBLY.md:176` (ten-member clamp loop); `report_test_plan.md:38` (names) | yes |
| Core holder to base, load-cell arm (233, 235) | collet holder, rotary mount, arm, load cell, stem | "under the core holder" | `release/assembly_order.md:111`, `release/bom.md:108, 113`: receiver saddled to the stem, no rotary mount; `release/instrumentation_plan.md:67`: rotary mount in the QMOD only | SE-1 |

## 2. Load-path chains

**Cut torque.** Drill motor, coupling (TB-09), 12 mm stub shaft with D3 cross pin (TB-07, TB-43), 16T pinion, 96T drill bevel flange (TB-01), 12 x M6 (TB-31), back cap (TB-11), 12 x M6 (TB-32), outer barrel, iris leaves, core, collet, collet holder, [rotary mount, 50 mm arm, load cell], base. Iris branch: iris pinion, iris bevel (TB-02), 6 dowels (TB-26), iris flange (TB-03), cross pin (TB-27), hex rod (TB-21), sun shaft (TB-18), 3 output planets, output spider (TB-16), 6 x M6 (TB-34), inner barrel, leaves. Closing reaction: output ring in the PSRU housing (TB-12), 6 x M6 (TB-33), back cap, outer barrel. In the text: pinions to bevel (103, 105), flange to back cap (91), gearbox in the back cap (115, 117), spider to inner barrel (121, 123), core holder and load cell (135 to 143, 233). Missing: back cap to outer barrel (F3), iris bevel to sun shaft (F1), leaves to barrels (SE-6), core holder rotation and load-cell reaction to the base (F7, SE-1).

**Appendix B.** Lines 233, 245 and 259 agree with `release/instrumentation_plan.md:13, 43-51`: the closing work reacts from the output ring through the back cap into the outer barrel and never passes through the core, so the load cell misses it and the trunk carries it. This holds only if the collet holder turns against the arm (SE-1).

**Sled weight.** Drill, bevel ring on the pinions (77, 79), support boxes, 4 x M6 each, drill mounting ring, link sockets (4 x M5 x 16, cross pin), PVC pipes, link sockets (4 x M5 x 25), sled base, 4 x M3 per lead nut, leadscrew in tension, shim and collar on the 6000-2RS of the top guide, 4 x M6 x 16, column, foot saddle, base T, plywood (`ASSEMBLY.md:56`). Collar share: collar clamp, V-wheels, sled base. In the text: 77 to 79 ends at the drill mounting ring; 59 starts at the lead nut. Missing: pipe joints (SE-2), leadscrew to column (SE-3).

## 3. Limits table

| Limit | Report line | Record | Agree |
|---|---|---|---|
| Drill 2.1 A, iris 2.7 A | 175 | `release/electrical.md:52-53` (peak) | value yes; "peak" lost at Step 17: SE-7 |
| 1/8 step, 1,600 steps/turn | 175 | `release/electrical.md:55` | yes |
| 36 V, 9.7 A, 349 W; 255 W | 197, 199, 259 | `release/electrical.md:12` | yes |
| 20 V minimum | 199 | `release/electrical.md:15` | yes |
| Fuses 5 A, 3 A | 199 | `release/electrical.md:21` | yes |
| Lift 3 A under 5 A | 205 | `release/electrical.md:14` | yes |
| 48 mA, 9.0 mA, 55 mW | 187, 191, 193 | `release/electrical.md:34, 35` | yes |
| 97 mV in 163.84 mV | 259 | `release/electrical.md:17, 76` | yes |
| 80 samples/s | 239 | `release/electrical.md:79` | yes |
| Stroke 500 mm | 65 | `ASSEMBLY.md:70` | yes |
| Bottom stop at rail stop | 67 | `ASSEMBLY.md:50`; `release/assembly_order.md:78` | yes |
| Power-off hold | 57 | `release/bom.md:63`, `release/electrical.md:63` yes; `ASSEMBLY.md:58, 71`, `release/assembly_order.md:78, 109` no | SE-9 |
| 0.08 mm per motor turn | 59 | `release/bom.md:61, 63` (Tr10x8, 100:1) | yes |
| Collets 90 to 105, 7 at 2.5, -1.5 / +1.0 | 135, 137 | `params.yaml:21`; `ASSEMBLY.md:87, 88` | yes |
| Trip 9.0 N m = 180 N x 0.050 m | 253, 269, 271 | `release/electrical.md:52`; `release/instrumentation_plan.md:11, 107` | yes, both sections |
| 81 N top, 78.5 N = 97 % | 253 | `release/instrumentation_plan.md:67, 113` | yes |
| 2.2 J air-close limit, 30 rpm | 247 | `release/instrumentation_plan.md:111, 161` | yes |
| 360 mm build cube | 160 | largest prints 336.5 (`release/topend/print_list.md:9`), 240.0 (`release/print_list.md:13`) | yes |

## 4. check_ste

Command: `python -X utf8 scripts/check_ste.py report_draft_editor.md --step 18 --project ste_project.json --report research/quinn/cr_scratch/step18/step18_systems_check_ste_report_draft_editor.md`. Exit 0. FLAG rows outside locked text: 0. Locked-span flags: 27. Project words: 231. Squawk file: 0 report rows; 2 rows for terms in the SE-3 fix.

## 5. Revision coherence (diff rows, Step 15 copy to Step 17)

Same claim, reordered or split: rows 1, 2, 4, 5, 7, 8, 9, 11, 12, 14, 16, 17, 18, 19, 21, 22, 23, 24, 28, 29. Changed claims: row 6 cut the pipe-joint sentence (SE-2); row 15 dropped "maximum", so 2.1 A no longer reads as the peak setting (SE-7); row 10 states a new gearbox architecture (F1); row 25 adds a cause that agrees with `release/instrumentation_plan.md:13`; row 26 narrows "gives" to "gives an estimate of", in line with `release/instrumentation_plan.md:115`; rows 3, 13, 20, 27 cut text that a locked span or another line still carries (L6; 99 for 336.5; L33; L43 and 253).

## 6. Findings

| # | line | sentence | finding | source | proposed fix | owner |
|---|---|---|---|---|---|---|
| SE-1 (major) | 233, 235 | "A beam load cell on a 50 mm arm under the core holder measures the cut torque..." | The load-cell route needs the collet holder to turn. Release records saddle the collet holder (stand receiver) to the stem with 3 x M6 x 16 per half and list no rotary mount, arm or load-cell bracket in the BOM or print list. Only the instrumentation plan places a rotary mount, in the QMOD. Designer F5 ("attaches to the 644 mm extrusion") and F7 ("turns on a rotary mount") must name one chain. | `release/assembly_order.md:111`; `release/bom.md:31, 32, 108, 113`; `release/print_list.md:10-24`; `release/instrumentation_plan.md:67` | Orchestrator reads the QMOD core holder group for the rotary mount, arm and load-cell attachment. If present, F5 and F7 merge as: "The collet holder turns on a rotary mount on the 644 mm extrusion of the base T." | Orchestrator |
| SE-2 (major) | 73 | sled base and pipe sentence | Step 17 cut "Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring." The drill weight path at 79 now stops at the drill mounting ring with no member to the sled base. | diff row 6; `release/bom.md:129-132`; `ASSEMBLY.md:27`; `step17_approved_numbers.md:54` | Restore after "722 mm long": "Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring." (STE pass) | Editor |
| SE-3 (major) | 59 | lead nut, leadscrew, 0.08 mm | No member carries the sled weight from the leadscrews to the columns. Each leadscrew hangs in tension from a collar on the ball bearing of a top guide, 4 x M6 into the column. | `ASSEMBLY.md:29, 30, 46, 56`; `release/assembly_order.md:106, 109` | Add: "A printed top guide with a ball bearing attaches near the top of each column with four M6 screws. A shaft collar on each leadscrew is on the ball bearing of its top guide. Thus, the weight of the sled goes from each lead nut through its leadscrew and top guide to its column." Squawks: top guide, shaft collar. | Editor |
| SE-4 (minor) | 93 | "The back cap is one printed PLA part..." | L14 says the flange bolts to the back cap; no hardware. | `release/topend/bom.md:56` (TB-31) | Add: "The flange of the drill bevel attaches to the wall of the back cap with 12 M6 screws." (STE pass) | Editor |
| SE-5 (minor) | 73 | "The stabilizer collar has two printed PLA parts that attach near the bottom end of the outer barrel." | L12 puts part of the drill weight on the collar; its joint to the barrel has no hardware. | `release/bom.md:133` (4 x M5 x 35 with nuts) | Add: "Four M5 screws attach the two parts of the stabilizer collar to the outer barrel." (STE pass) | Editor |
| SE-6 (minor) | 123 | "The iris has four leaves." | The report never places the iris on the drill, so the torque path from the barrels to the core has no member. No release record carries the leaf joint. | `params.yaml:13`; `release/instrumentation_plan.md:138` (BCTJ2 STEP) | Orchestrator confirms from the QMOD; Editor adds "The iris is at the bottom end of the barrels." (STE pass) | Orchestrator |
| SE-7 (minor) | 175 | "The drill drivers are set to 2.1 A, and the iris drivers are set to 2.7 A." | Step 15 said "maximum current"; the DIP setting is peak (RMS 1.5 A and 1.9 A). | diff row 15; `release/electrical.md:52, 53` | "The maximum current is 2.1 A for the drill drivers and 2.7 A for the iris drivers." (STE pass) | Editor |
| SE-8 (minor) | 28, 34 | base T on plywood; frame brackets | Top-bar corner joints and the T-to-plywood joint have no hardware. Line 34 implies screws into each column; the foot saddle has none. | `release/assembly_order.md:32, 33, 87`; `ASSEMBLY.md:40` | Add to 34: "Two printed plates attach the ends of the top bars to each other at each corner of the top triangle. The bracket at the bottom of each column has no screw into the column." Add to 28: "M6 screws from below attach the plywood sheet to the T." (STE pass) | Editor |
| SE-9 (NONCONFORMANCE) | 57 (L9) | "...hold the sled when the power is off." | Report matches the 100:1 gearbox records. `ASSEMBLY.md` and the release assembly order still say the Tr10x8 back-drives and the moving group descends onto the rail stops on power loss. | `release/bom.md:63`; `release/electrical.md:63`; `ASSEMBLY.md:58, 71`; `release/assembly_order.md:78, 109` | Release fix with N1, N2 at 19.1; report text stands. | Orchestrator |
| F1 fact | 115, 117 | Designer F1 | Fact F1 lacks: the iris bevel drives the sun shaft through 6 D4 dowels, the iris flange, a D3 cross pin and a 16 A/F hex rod; both suns are one part (TB-18). The input spider (TB-15) has no fastener to the output stage, inner barrel or rod; it carries the upper sun bushing (TB-22). The only spider joined to the inner barrel is the output spider (TB-34). | `release/topend/bom.md:22, 25, 26, 40, 41, 42, 59`; `release/topend/assembly_order.md:15, 25` | Attach to the Step 20 list entry. | Orchestrator |
| N2 fact | 71, 154 | Designer N2 | `ASSEMBLY.md:24` also gives the sled base as "6061-T6 plate 20 ... 5.72 kg"; `ASSEMBLY.md:56` moving mass 44.472 kg includes it. | `ASSEMBLY.md:24, 56` | Add to the 19.1 N2 FIX row. | Orchestrator |

## 7. Verdict

SIGN WITH EDITS. Editor: SE-2, SE-3, SE-4, SE-5, SE-7, SE-8. Orchestrator: SE-1 and SE-6 (QMOD reads), SE-9 (release fix), two fact additions to F1 and N2. Appendix B stands as written if the QMOD shows the rotary mount (SE-1); if it does not, the load-cell route has no reaction member and Appendix B goes back to Quinn.

SIGNED, The Systems Engineer, 2026-12-21.
