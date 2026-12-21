# Step 19.6b Fact-Check: Figure A1 and Figure B1

Date 2026-12-21. Target `research/quinn/cr_scratch/step19/pdf_text.txt` (lines 196 to 197, 286 to 288). Figures: `output/electrical/wiring_schematic.png` (Figure A1, 4200 x 2970), `research/quinn/cr_scratch/step19/figures/figureB1_iris_section.png` (Figure B1, 2400 x 2000). Sources: `release/electrical.md` (el) lines 25 to 29; `release/instrumentation_plan.md` (ip) lines 133, 138; `figures/figure_labels.md`; `step19_engineer_build_record.md` line 43, 45.

## Rows

| 18.2 row | sentence (pdf_text line) | claim | figure content | source and line | result | corrected text | owner |
|---|---|---|---|---|---|---|---|
| 1 | 196 to 197: "The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position (Figure A1, Table A1)." | drill on X, iris on Y | Figure A1: "HiLetgo stepstick adapter (X)" at the RAMPS "X socket" drives U1 inputs 1B to 3B; outputs 1C to 3C go to PUL-, DIR-, ENA- of D1 to D3, each labelled "DM556 (drill)", motors M1 to M3 NEMA 23. "HiLetgo stepstick adapter (Y)" at the "Y socket" drives 4B to 6B; outputs 4C to 6C go to I1 to I3, each "DM556 (iris)", motors M4 to M6 NEMA 17 iris pinion. Table A1 line 311 also carries it (19.3b). | el 27 (X, Drill, 3 x NEMA 23, 3 x DM556); el 28 (Y, Iris, 3 x NEMA 17, 3 x DM556) | VERIFIED | | |
| 7 | 286 to 288: "The inner face of each leaf has a radius of 67.5785 mm, and the outer face has a radius of 70.7535 mm (Figure B1)." | inner R 67.5785 mm, outer R 70.7535 mm | Figure B1 labels "Inner face, R 67.5785 mm" and "Outer face, R 70.7535 mm"; each leader meets a red radius line from the sphere centre on the drill axis. The outer radius line ends on the outer dashed circle, the inner on the inner circle (pixel lengths about 520 and 504, ratio 1.03; source ratio 1.047). figure_labels.md lines 6, 7 match. Build record line 45: 4 leaf bodies carry both faces, centre (0, 0, 127.857). | ip 133 ("leaf faces at R 67.5785 mm and 70.7535 mm", MEASURED, BCTJ2 STEP); ip 138 (R1 = 67.5785, R2 = 70.7535; leaf thickness 3.175 mm) | VERIFIED | | |

## Step 18.2 set

| 18.2 row | result | record |
|---|---|---|
| 1 | VERIFIED | this file, row 1; 19.3b section 5 (Table A1) |
| 5 | VERIFIED | 19.3b section 5 (DM556 manual p.10; el 20) |
| 6 | VERIFIED | 19.3b section 5 (Table B1 line 390; ip 115, 117, 120) |
| 7 | VERIFIED | this file, row 7 |

## Status

SIGNED for the Step 18.2 set: rows 1, 5, 6 and 7 VERIFIED. Row 10 stays with Quinn through the Step 20 list (18.2 status). The 19.3b line 34 corner-bracket fastener row is outside this set and stays open in `step19_factcheck_changed.md`.

The Fact-Checker, 2026-12-21.
