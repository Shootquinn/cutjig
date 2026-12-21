# Step 19.6a The Designer: CS-01 echo audit on the build, table audit, figure audit

Input: `CoreCutterTestJig_Report.pdf` (10 pages, sha256 273b37bd...f6f9b0 per build record), `pdf_text.txt` (325 lines), `CoreCutterTestJig_Report.docx`, figure PNGs. Locations are `pdf_text.txt` line (l) and PDF page (p). Page map: p1 l1-15, p2 l16-54, p3 l55-93, p4 l94-141, p5 l142-191, p6 l192-226, p7 l227-250, p8 l251-294, p9 l295-316, p10 l317-325. Visual gate RUN (image-capable model; PNGs and PDF pages 1, 7, 9 rendered and viewed).

## 1. CS-01 echo table (A.16)

| # | Value | Authority | Locations in the build | Match |
|---|---|---|---|---|
| 1 | Collet range 90 to 105 mm | L21; `params.yaml:21` (90.0 to 105.0) | p1 l5 (L2); p4 l95 | yes, yes |
| 2 | Seven collets, 2.5 mm steps | L21; `params.yaml:21` (7 values, 2.5 steps) | p4 l96; Table 1 Collet 7 (p4 l141); Figure 1 (1 collet in the holder, 6 on the floor) | yes, yes, yes |
| 3 | Collet length 112 mm | `release/print_list.md:12` (112.0) | p4 l99 | yes |
| 4 | Capture stroke 500 mm | L10 | p2 l44 | yes |
| 5 | Outer barrel 6.0 in OD, 1/8 in wall | L20; `release/bom.md:80` (6.000 x 0.125) | p3 l90 | yes |
| 6 | Inner barrel 5.5 in OD, 1/8 in wall | L20; `release/bom.md:81` (5.500 x 0.125) | p3 l90 | yes |
| 7 | Outer barrel 790.5 mm | `release/bom.md:80`; `release/cut_list.md:16` | p3 l93; Table 1 Outer barrel (p5 l161) | yes, yes |
| 8 | Inner barrel 732.4 mm | Quinn ruling 2026-12-18 (`report_test_plan.md:24`, length from the QMOD); QMOD 732.41 (`step13_fact_check.md:38`) | p3 l93; Table 1 Inner barrel (p5 l162) | yes; Table 1 gives no length (D19-4). Brief premise "release now 732.41" is false: `release/bom.md:81` and `release/cut_list.md:17` read 736.91 (19.1b TASK 2 struck; D-N1 on the Step 20 list) |
| 9 | 96-tooth bevel rings | L15; `release/topend/bom.md:11-12` (96T) | p1 l9 (L2); p3 l68, l71, l74 | yes x4 |
| 10 | 16-tooth pinions | L16; `params.yaml:655` | p3 l70, l71 | yes, yes |
| 11 | Bevel 6 to 1 | 96/16 | p3 l72, l80 | yes, yes |
| 12 | Input stage 60T sun, 5 x 20T planets, 100T ring | L18; `release/topend/bom.md:19, 20, 25` | p3 l81 | yes |
| 13 | Output stage 20T sun, 3 x 40T planets, 100T ring | L18; `release/topend/bom.md:19, 21, 25` | p3 l81-82; Table 1 Input planet 5, Output planet 3 (p4 l135-136) | yes, yes |
| 14 | Stage ratios 2.667 and 6 | 1 + 100/60, 1 + 100/20 | p3 l84 | yes (arithmetic) |
| 15 | Gearbox 16 to 1 | L18 | p3 l80 | on the Step 20 list (F1); not raised |
| 16 | Bevel OD 336.5 mm | `release/topend/print_list.md:9-10` (336.5 x 336.5) | p3 l69 | yes |
| 17 | Ball race 74 x 12.7 mm, PCD 302 mm | `release/topend/bom.md:35` (74, 12.7); `params.yaml:751` (74 on D302) | p3 l75-77; Table 1 Steel ball 74, 12.7 mm (p5 l163) | yes, yes |
| 18 | Back cap OD 236 mm | `params.yaml:709` (D236 over the cap OD) | p3 l66 | yes |
| 19 | 50 mm arm | L37; `release/instrumentation_plan.md:113` | p8 l252, l254 (0.050 m), l266, l267; Table A1 Beam load cell (p7 l244); Table B1 Signal (p9 l298, 0.050 m), Calibration (p9 l307) | yes x7 |
| 20 | 180 N stop, 9.0 N m | L43; `release/electrical.md:52` | p8 l268, l284, l285; Figure A1 note 6 ("M410 at 180 N on LC1 (9.0 N m holder trip)") | yes x4 (180 x 0.050 = 9.0) |
| 21 | 2.2 J air-close limit | `release/instrumentation_plan.md:111, 173` | p8 l265 | yes |
| 22 | 9.7 A, 36 V supply | L31; `release/electrical.md:12` | p6 l215; p8 l272; Figure A1 PSU1 ("36 V 9.7 A") | yes x3 |
| 23 | 100-to-1 lift gearbox | L9; `release/bom.md:63` | p2 l36, l39; p6 l221; Table 1 Lift motor (p5 l154); Figure A1 Z, Z2, Z3 lift ("100:1 gearbox") | yes x5 |
| 24 | Kerf radii 67.5785, 70.7535 mm; 3.175 mm leaf | `release/instrumentation_plan.md:133, 138` | p8 l287-288; Figure B1 labels "Inner face, R 67.5785 mm", "Outer face, R 70.7535 mm" | yes x3. Figure B1 radius lines: 519.7 px and 497.4 px from the centre, ratio 1.045 against 70.7535/67.5785 = 1.047; each label leads to its own circle |
| 25 | Sled base 20 mm marine-grade plywood | L24; `release/bom.md:30` Stock column; `report_test_plan.md:24` | p2 l46; p5 l187; Table 1 Sled base (p4 l111) | yes x3. `release/bom.md:30` note still reads "6061 plate" (N2, Step 20 list) |
| 26 | Sled base 599 x 587 mm, PVC 722 mm | `release/bom.md:23, 30` (722.0; 598.7 x 587.1) | p2 l50-51; Table 1 PVC pipe 722 mm (p5 l159) | yes, yes |
| 27 | Wing nut 230.5 mm across | QMOD body `wingnut`, 230.43 mm tip to tip (`step19_engineer_qmod_release.md` section 1b) | p4 l103; Table 1 Wing nut (p5 l145), no size | yes. `release/print_list.md:24` 225.5 x 225.5 is the axis-aligned box (19.1b correction 3); `params.yaml:155` span 230 DECLARED, 0.43 mm off |
| 28 | Frame lengths 1540, 980, 952, 644 mm | `release/cut_list.md:9-12` | p2 l18, l20; p4 l97 (644); Table 1 (p4 l107-110) | yes x8 |

Values 28, locations 66. Mismatch 0. Missing echo 1 (value 8, Table 1).

## 2. Table audit

| Table | Check | Result |
|---|---|---|
| Table 1 | Class names against the Section 7 sentence (p5 l189-191: whole extrusions, plates that a jigsaw cuts, cut sheet, printed parts, supplied parts) | PASS. Column values: Whole extrusion 4, Plate that a jigsaw cuts 2, Cut sheet 5, Printed part 29, Supplied part 35 (75 rows, as `step19_engineer_qmod_release.md`) (p4 l107 to p5 l185). Same five names in singular, same order. |
| Table 1 | No fastener | PASS. No screw, bolt, T-nut, pin or dowel row. Washer rows (PTFE washer, Planet washer, Gearbox washer) are PTFE bearing faces cut from sheet; Lead nut is the leadscrew nut; Wing nut is the printed clamp drive. Resistors are in Table A1 only. |
| Table 1 | Header repeat across the page break | PASS (p5 l142). |
| Table A1 | X and Y for the driver groups | PASS. Driver, DM556 row: drill drivers on X, iris drivers on Y (p7 l231-233); Stepstick adapter row: X or Y socket (p7 l236); Lift driver row: Z, E0, E1 (p7 l234-235). Agrees with body p6 l195-197 and Figure A1 (X and Y adapters, Z/E0/E1 stepsticks). |
| Table B1 | Rows against the caption (signal, baseline, calibration, hardware) | PASS. Rows Signal, Baseline, Calibration, Hardware in caption order (p9 l297-315). |
| Table B1 | Columns against the caption (core holder reaction torque, 36 V trunk power) | FINDING D19-5. Headers "Load cell" and "36 V trunk". |

## 3. Figure audit

Visual gate RUN.

| Figure | Caption (locked) | Labels in the image | Quantities | Result |
|---|---|---|---|---|
| 1 (p1) | Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled. | Core holder (purple clamp sleeve), Frame (top bar), Linear motion system (orange top guide), Sled (green sled base), Drill (red drill bevel). Five of five, each leader dot on a body of its group. | None drawn. 7 collets shown (1 in the holder, 6 on the floor) agrees with p4 l96. | PASS. The top end shows one support box with its motors; the image renders the QMOD groups as exported. Minor layout: D19-6. |
| A1 (p7) | Motor wiring schematic. | Title block "Core cutter test jig: motor wiring". | PSU1 36 V 9.7 A, fuses 5 A x3 and 3 A x3, R1-R18 680 ohm, 1/8 microstep, 2.1 A and 2.7 A peak, 180 N and 9.0 N m: all agree with p6 and p8. LC1 "50 kg (ASSUMED)". | FAIL: D19-2 (print legibility), D19-3 (internal paths and status tag in the image). |
| B1 (p9) | Section through the iris leaves showing the spherical-shell kerf. | "Leaf"; "Inner face, R 67.5785 mm"; "Outer face, R 70.7535 mm". No "Kerf" label. | Radii measured (BCTJ2); radius lines scale correctly (row 24). | FAIL: D19-1. The kerf is the band between the two dashed circles and carries no label. |

## 4. Findings

| # | Page / line | Finding | Source | Fix | Owner |
|---|---|---|---|---|---|
| D19-1 (major, blocks close) | p9, Figure B1 | The caption names the spherical-shell kerf. No label in the image names it; the two dashed circles carry the leaf-face radii only. A.12.5: a panel whose caption names an item the panel does not label blocks close. | Brief TASK 3; `release/instrumentation_plan.md:133` (kerf = shell between R 67.5785 and R 70.7535 mm); `figures/figure_labels.md` (8 labels, no kerf) | Add the label "Kerf" with a leader to the band between the two dashed circles, inside the 50 mm core radius of the drill axis; light hatch on that band. Re-run check_ste on `figure_labels.md` ("kerf" is a body word, p8 l286). Rebuild DOCX and PDF. | Engineer |
| D19-2 (major) | p7, Figure A1 | The 4200 x 2970 px landscape sheet prints 6.5 in wide on a portrait page. The PDF embeds it as a 1950 x 1379 px image; pin names, notes and the title block print at about 2 pt and cannot be read. The PDF also embeds Figure 1 as a 1290 x 1451 JPEG and Figure B1 as a 1650 x 1375 JPEG; the DOCX holds the full PNGs (`word/media/image1-3.png`, 280,379, 144,693, 192,958 bytes). | Rendered p7; pypdf image list; build record Open item 1 | Put Figure A1 on its own page turned 90 degrees (about 9 in long side) with its caption; export the PDF with lossless images and no downsampling (LibreOffice `ReduceImageResolution=false`, `UseLosslessCompression=true`). | Engineer |
| D19-3 (major) | p7, Figure A1 | The image carries internal file paths and a status tag: "Source: release/electrical.md", "Parts: release/bom.md (Bought)", "Drawn in FreeCAD (Draft/TechDraw): output/electrical/build_wiring_schematic.py", "Notes (release/electrical.md):", and "(ASSUMED)" under LC1. The build grep table (`release/` 0) covers text only. | `output/electrical/wiring_schematic.png` title block and notes; build record Grep table | Make a report copy of the sheet without the source, parts and drawn-in lines, without the path in the notes header, and without "(ASSUMED)". Step 21 sheet unchanged. | Engineer |
| D19-4 (minor) | p5 l162, Table 1 | Inner barrel row gives no length; the Outer barrel row gives 790.5 mm and the body gives 732.4 mm (p3 l93). | `report_test_plan.md:24` (Quinn: inner barrel length from the QMOD); `step19_engineer_qmod_release.md` correction 6 | Material cell: "6061-T6 aluminum tube, 732.4 mm". | Editor |
| D19-5 (minor) | p9 l297, Table B1 | Column headers "Load cell" and "36 V trunk"; the caption names "core holder reaction torque" and "36 V trunk power". | L46 caption; body p8 l254 ("reaction torque"), p8 l271 ("36 V trunk") | Headers "Core holder reaction torque" and "36 V trunk power"; check_ste on the table. | Editor |
| D19-6 (minor) | p1, Figure 1 | The PNG has an empty band over the top 17 % of its height (above the top triangle). At 4.3 in the labels print about 6 pt. | `figures/figure1_jig.png` (2400 x 2700) | Crop the empty band and widen the figure to 5.5 in. | Engineer |

## 5. Verdict

FAIL. D19-1 blocks close (A.12.5 visual-element rule). D19-2 and D19-3 make Figure A1 unreadable in print and put internal paths in the report. CS-01 echo audit: 28 values, 66 locations, 0 mismatches, 1 missing echo (D19-4). Tables: Table 1 and Table A1 PASS; Table B1 rows PASS, headers D19-5. After the Engineer closes D19-1 to D19-3 and D19-6 and the Editor closes D19-4 and D19-5, the build is PASS.

Counts: Engineer 3 major (D19-1, D19-2, D19-3), 1 minor (D19-6); Editor 2 minor (D19-4, D19-5).

SIGNED, The Designer, 2026-12-21.
