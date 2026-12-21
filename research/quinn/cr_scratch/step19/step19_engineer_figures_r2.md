# Step 19.8a The Engineer: figure fixes and pipe-socket read

Date 2026-12-21. Brief `step19/step19_prompt_engineer_figures_r2.md`. Values MEASURED unless tagged. No DOCX or PDF rebuild; `report_draft_final.md`, the DOCX and the PDF not touched. Step 21 files (`output/electrical/`, `release/`) not touched.

## Rows

| Row | Before | After | Evidence |
|---|---|---|---|
| D19-1 (Figure B1) | Labels: Leaf; Inner face, R 67.5785 mm; Outer face, R 70.7535 mm. No kerf label. PNG 2400 x 2000, 192,958 bytes, sha256 90b6...0564 | Label "Kerf", leader to the mid radius of the shell (R 69.166 mm, 135 deg from the +x axis, DERIVED (67.5785 + 70.7535) / 2) in the open sector above the leaves. Light red fill on the annulus R 67.5785 to 70.7535 mm in the section plane (transparency 40). PNG 2400 x 2000, 201,128 bytes, pixel variance 1787.7, sha256 fce1542a53f09678d98b657ffc8fd13df60a03f9dd9cb61877973d8f0800d33f | `figures/figureB1_iris_section.FCMacro` (FreeCAD GUI, saveImage); `figures/figureB1_log.txt` "LABELS Inner face, R 67.5785 mm \| Outer face, R 70.7535 mm \| Kerf \| Leaf", sentinel `FIGURE_B1_OK 6.4 s`. Two runs: first leader landed on the top-left leaf corner (150 deg), moved to 135 deg |
| D19-6 (Figure 1) | 2400 x 2700, content rows 486 to 2489 (top 18 % white), 280,379 bytes | Cropped to the content box plus 80 px: box (105, 406, 2165, 2570), 2060 x 2164, 258,260 bytes, pixel variance 3622.3, sha256 5ca5cb7b266708c8ed034815028bd257a347ece6af27305a0f647ef2f39fcb6e. No re-render; labels and leaders unchanged | `figures/crop_figure1.py` (PIL, idempotent; run after each `figure1_jig.FCMacro` run), stdout `CROP_FIGURE1_OK`. Placement for 19.8: 5.5 in wide (Designer D19-6), 5.78 in tall (DERIVED) |
| D19-2, D19-3, WD-A2 (Figure A1) | One 4200 x 2970 sheet (420 x 297 mm, text 1.8 to 3.5 mm) at 6.5 in: 1.8 mm text prints at 0.71 mm, about 2 pt (DERIVED 1.8 x 165.1 / 420). Title block "Source: release/electrical.md", "Parts: release/bom.md (Bought)", "Drawn in FreeCAD (Draft/TechDraw): output/electrical/build_wiring_schematic.py"; notes header "Notes (release/electrical.md):"; LC1 "(ASSUMED)" | Split into two figures, each on its own portrait page. Figure A1a: mains, PSU1, PSU2, common ground, RAMPS 1.4 with endstops and lift stepsticks, lift motors, X and Y stepstick adapters, LOG1, U3, LC1, legend. Figure A1b: U1, R1 to R18, D1 to D3 and I1 to I3 with M1 to M6, F1 to F6, S1, U2, DB1, instructions 1 to 8. No sheet frame, no title block, no file paths, no script names, no "(ASSUMED)"; notes header "Instructions:". Boundary tags at the split: "Signal wires to U1 (Figure A1b)" (x2), "To Figure A1b" (36 V pair), "From X stepstick adapter (Figure A1a)", "From Y stepstick adapter (Figure A1a)", "+36 V and 36 V GND from PSU1 (Figure A1a)"; U2 box moved below D3 with the stub tag "To U2 IN+ / IN-" at S1 | `figures/build_figureA1_report.py` (copy of the Step 21 script), `figures/figureA1_log.txt` sentinel `FIGURE_A1_OK`. Details below |
| D19-2 (PDF) | PDF 19.4: Figure 1 JPEG 1290 x 1451, B1 JPEG 1650 x 1375, A1 1950 x 1379 (Designer D19-2) | Export settings below; test export of the 19.4 DOCX gives every image at full PNG size, FlateDecode | Rebuild settings section |
| CS-06 (pipe sockets) | Report line 51 (draft line 73): "Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring." Table 1 "Pipe socket 6" | 6 socket bodies, 12 pipe ends, 2 pipe ends per socket. Both ends of each pipe have a printed socket | QMOD read below |
| check_ste | `figure_labels.md` 8 labels | 16 labels (Kerf plus 7 Figure A1 tags); FLAG 0 | `step19_engineer_check_ste_figures_r2.md` |

## Figure A1a and A1b

| Item | Figure A1a | Figure A1b |
|---|---|---|
| File | `figures/figureA1a_report.png` | `figures/figureA1b_report.png` |
| Sheet crop (mm, sheet coordinates) | x 6 to 192, y 8 to 293 (186 x 285) | x 192 to 414, y 3 to 293 (222 x 290) |
| px | 2154 x 3300 | 2526 x 3300 |
| Bytes | 99,062 | 143,613 |
| Pixel variance | 1840.9 | 2453.2 |
| sha256 | 6bcdc1df7133c49364ee6de7d424648fb3ba8db34c7b3a31e2eb598e39f3db88 | e0605c6de687f4557c88eb285cb178de6d9d431cc4a54082ddaddbc4be93df3a |
| Placement for 19.8 | 8.5 in tall, 5.55 in wide (DERIVED), print scale 0.757 | 6.5 in wide, 8.49 in tall (DERIVED), print scale 0.744 |
| Smallest text, sheet | cap height 26 px = 2.25 mm (PSU1 pin "L") | cap height 25 px = 2.20 mm ("I" of "Instructions") |
| Smallest text, print | em 2.32 mm = 6.6 pt (DERIVED, em = 3.06 mm sheet minimum x 0.757) | em 2.28 mm = 6.5 pt (DERIVED, 3.06 x 0.744) |

Text rule in the copy: size = max(1.6 x Step 21 size, 3.06 mm). Sheet A: LOG1 / U3 / LC1 block moved by (-100, -42) mm into the band freed by the notes; U3 box 20 x 22 mm, LC1 box 20 x 18 mm; stepstick lead labels 1A to 2B moved below the RAMPS box, staggered; lift motor boxes 21 mm wide; endstop boxes 20 mm wide; adapter names under the pin labels. Sheet B: bus labels PUL and ENA at y 268.2, DIR at 271.6; "+12 V (PSU2 +V)" above them. Five render passes to clear overlaps; final images read with no overlapping text.

Wiring content: no connection, value or part changed against `output/electrical/wiring_schematic.png`. Two drawing changes carry the same connections: the two S1 to U2 wires end in the tag "To U2 IN+ / IN-" (U2 box text unchanged: "IN+ / IN- / VBUS to S1"), and the 36 V pair and the six adapter signal lines cross the split as tagged wire ends.

Caption text for A1a and A1b is the Editor's. Page layout for 19.8: each figure on its own portrait page, caption below, no landscape section.

## QMOD read (CS-06)

Source: `CUT JIG - QMOD.step` (19.1b extract, `%TEMP%/qmod19/`), `freecadcmd.exe qmod19_scripts/sockets.py`, log `%TEMP%/qmod19/sockets_log.txt`, sentinel `SOCKETS_DONE 311.2`.

| Socket body | z (mm) | Pipe ends in it | Contact |
|---|---|---|---|
| link_socket_90_bot | 1002.39 to 1047.39 | link_pipe_90_0, link_pipe_90_1, lower ends (z 1012.39) | SOLID001 (sled base, z 982.39 to 1002.39), distance 0.000 |
| link_socket_210_bot | 1002.39 to 1047.39 | link_pipe_210_0, link_pipe_210_1, lower ends | SOLID001, 0.000 |
| link_socket_330_bot | 1002.39 to 1047.39 | link_pipe_330_0, link_pipe_330_1, lower ends | SOLID001, 0.000 |
| link_socket_90_top | 1699.39 to 1744.39 | link_pipe_90_0, link_pipe_90_1, upper ends (z 1734.39) | drill_ring (z 1744.39 to 1756.39), 0.000 |
| link_socket_210_top | 1699.39 to 1744.39 | link_pipe_210_0, link_pipe_210_1, upper ends | drill_ring, 0.000 |
| link_socket_330_top | 1699.39 to 1744.39 | link_pipe_330_0, link_pipe_330_1, upper ends | drill_ring, 0.000 |

Pipes: 6 bodies, each z 1012.39 to 1734.39 (722.0 mm, DERIVED). Each pipe end is 35.0 mm deep in its socket and 10.0 mm short of the sled base or drill ring (DERIVED). Pipe-to-socket common volume 0.0 (pipe in a bore; socket cylinder faces include 26.97 mm). Socket cylinder faces also include 6.4 mm (4 faces per socket); the report says M5 screws. 6.4 mm is an M6 clearance size; the screw size was not read from the QMOD in this task. Fact-Checker item for the screw size.

Sentence for the Editor (`report_draft_final.md` line 73):

"Three printed sockets on the sled base take the lower ends of the six pipes, and three printed sockets under the drill mounting ring take the upper ends; each socket takes two pipes."

Table 1 "Pipe socket 6" agrees with the QMOD count.

## Rebuild settings for 19.8 (lossless figures)

1. DOCX: python-docx `add_picture` writes the PNG bytes unchanged (19.4 DOCX `word/media` hashes equal the file hashes, WD-A2). Add `<w:doNotAutoCompressPictures/>` to `word/settings.xml` so a save in Word does not compress the pictures.
2. PDF: `soffice.com --headless --convert-to "pdf:writer_pdf_Export:{\"ReduceImageResolution\":{\"type\":\"boolean\",\"value\":\"false\"},\"UseLosslessCompression\":{\"type\":\"boolean\",\"value\":\"true\"}}" --outdir . CoreCutterTestJig_Report.docx` (LibreOffice 26.8.2.2).
3. Test on a copy of the 19.4 DOCX (scratch, not a deliverable): PDF 852,140 bytes; image XObjects 4200 x 2970, 2400 x 2000, 2400 x 2700, each /FlateDecode (19.4 PDF: JPEG at 1290 x 1451 and 1650 x 1375, 1950 x 1379).
4. Check after the 19.8 build: pypdf, each image XObject /Filter /FlateDecode and /Width equal to the source PNG width (2060, 2154, 2526, 2400).
5. DOCX picture widths for 19.8: Figure 1 5.5 in; Figure A1a 5.55 in (8.5 in tall); Figure A1b 6.5 in; Figure B1 5.5 in (unchanged). `build_report_docx.py` FIGURES map: replace the "Figure A1." entry with "Figure A1a." and "Figure A1b." pointing at `figures/figureA1a_report.png` and `figures/figureA1b_report.png`, each with a page break before.

## Files written

- `figures/figureB1_iris_section.FCMacro` (Kerf label, kerf band), `figures/figureB1_iris_section.png`, `figures/figureB1_log.txt`
- `figures/crop_figure1.py`, `figures/figure1_jig.png` (cropped)
- `figures/build_figureA1_report.py`, `figures/figureA1a_report.png`, `figures/figureA1b_report.png`, `figures/figureA1_log.txt`
- `figures/figure_labels.md` (16 labels, one per paragraph)
- `step19_engineer_check_ste_figures_r2.md` (FLAG 0)
- Outside the repo: `%TEMP%/qmod19_scripts/sockets.py`, `%TEMP%/qmod19/sockets_log.txt`

## Open items

1. The brief names `figures/figureA1_report.png`; the split gives `figureA1a_report.png` and `figureA1b_report.png`. One 6.5 in figure cannot carry the sheet at 6 pt: at 6.5 in the 420 mm sheet needs 5.4 mm text (DERIVED).
2. Figure A1 becomes Figures A1a and A1b: the report body references to "Figure A1" and the caption are Editor rows for 19.8.
3. Socket screw size: report "M5", QMOD socket holes 6.4 mm. Fact-Checker.
4. No squawks; `step19_ste_squawks.md` not changed.

SIGNED, The Engineer, 2026-12-21.
