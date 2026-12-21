# Step 20 D1 The Software Engineer: DOCX/PDF rows on the r3 build

Date 2026-12-21. HEAD 689950b. Brief `step20/step20_prompt_software_engineer_d1.md`; defect D1 in `step20/step20_manager_close.md`. Script `step19/run_docx_pdf_rows.py` sha256 7a880f39...bee7f before, b54f996a...11bdb after. Report, DOCX and PDF not edited. Not committed.

Files read (sha256, equal before and after each run, equal to the r3 record and the Step 20 close):
- `CoreCutterTestJig_Report.docx` bbaf8d4cb1885e7ea21a2b1694b0871cd4c49e3393c90676ae982d2715c27a05
- `CoreCutterTestJig_Report.pdf` 3f72a05d0ffc2d58e00b6cde64131af5e75b49e790cd41c5e3a4a05cc1423efc

## 1. Change to `run_docx_pdf_rows.py`

| Part | Before | After |
|---|---|---|
| `FIG_FILES` | one PNG per figure; Figure A1 `output/electrical/wiring_schematic.png`, `build_wiring_schematic.py` | tuple of PNGs per figure, top to bottom; Figure A1 `step19/figures/figureA1a_report_r2.png`, `figureA1b_report_r2.png`, script `figures/build_figureA1_report_r2.py`; Figure 1 and B1 unchanged (one PNG each) |
| WD-A3 (DOCX) | figure captions = picture paragraphs | `picture_groups()`: consecutive picture paragraphs (empty paragraphs skipped) directly above a figure caption form one figure. Fires on a picture group with no figure caption below it ("picture with no caption") and on figure captions not equal to captioned picture groups |
| WD-A2 | one picture directly above the caption; the figure file's hash found anywhere in `word/media/` | the picture group above the caption; group size equal to the files on record; each picture's embedded image (by its `r:embed` relationship) equal to its file, in order; macro or build script exists. Figure table has one row per picture |
| Fixtures | zero.docx, bad.docx, zero_md.docx | plus four DOCX-only fixtures from zero.md: `fig2_zero` (Figure 1 one picture; Figure A1 r2 (a), (b) under one caption), `fig2_badfile` ((b) = superseded `figureA1b_report.png`), `fig2_uncaptioned` (one extra picture in the body, no caption below it), `fig2_stray` (one extra picture directly above Figure 1's picture) |

## 2. Controls, red first

Run 1 (before): new fixtures and control rows added, detectors and `FIG_FILES` unchanged. Run 2 (after): detectors and `FIG_FILES` amended. Command both runs (repo root): `python -X utf8 research/quinn/cr_scratch/step19/run_docx_pdf_rows.py --report <scratch>`.

| Control | Kind | Before | Observed before | After | Observed after |
|---|---|---|---|---|---|
| 64 Step 19.5 controls | zero and known-bad | 64 PASS | as 19.5 | 64 PASS | Figure 3 caption with no picture still fires (WD-A2 known-bad) |
| WD-A3 pictures per caption, `fig2_zero` | zero | FAIL | "figure captions 2, pictures 3" | PASS | 0 hits |
| WD-A3 pictures per caption, `fig2_uncaptioned` | known-bad | PASS | "figure captions 2, pictures 4" | PASS | "picture with no caption: 1 picture(s) above 'Figure 1 shows the frame, ...'" |
| WD-A2 file, `fig2_zero` | zero | FAIL | "Figure A1: embedded image differs from wiring_schematic.png" | PASS | 0 hits |
| WD-A2 file, `fig2_badfile` | known-bad | FAIL | fired on the old file path only, not on (b) | PASS | "Figure A1: picture 2 of 2 differs from figureA1b_report_r2.png" |
| WD-A2 file, `fig2_stray` | known-bad | FAIL | Figure 1 not flagged | PASS | "Figure 1: 2 pictures above its caption, 1 files on record"; "picture 1 of 1 differs from figure1_jig.png" |
| Total | | 65 PASS, 4 FAIL, exit 1 | | 69 PASS, 0 FAIL | |

The `fig2_stray` control covers the hole the grouping rule opens: a stray picture directly above a captioned picture joins that figure's group, and WD-A2 catches it by the count and file checks.

## 3. Results on the r3 build (run 2, exit 0, 52 rows)

| Row | Mode | Before (Step 20 close run) | After | Evidence |
|---|---|---|---|---|
| FB-01 | A | PASS | PASS | both at the repo root; PDF Creator Writer, Producer LibreOffice; titles equal; PDF newer |
| FB-02 | A | PASS | PASS | 1 section, Letter, 1440 margins |
| FB-03 | A | PASS | PASS | 40 body paragraphs |
| FB-04 | A | PASS | PASS | 40 body paragraphs open with a tab |
| FB-05 | A | PASS | PASS | title "Core Cutter Test Jig Design Report" |
| FB-06 | A | PASS | PASS | 10 headings |
| FB-07 | A | PASS | PASS | level 1 only |
| FB-08 | A | PASS | PASS | 0 bold runs outside headings, title, header rows |
| FB-09 | X | PASS | PASS | 10 italic runs, 0 candidates |
| FB-10 | A | PASS | PASS | 3 tables |
| FB-12 | X | PASS | PASS | 4 entries |
| FB-13 | A | PASS | PASS | byline exact |
| FB-14 | A | PASS | PASS | PDF 11 pages, Word 11 pages; TimesNewRomanPS subsets only |
| PQ-08 | A | PASS | PASS | P-DASH 0 on DOCX text (426 paragraphs and cells) and PDF text |
| CS-09 | A | PASS | PASS | P-OLDNAME 0, DOCX and PDF |
| CS-10 | A | PASS | PASS | P-INTCITE 0, DOCX and PDF |
| PQ-14 | A | PASS | PASS | 0, DOCX and PDF |
| SR-07 | A | PASS | PASS | five targets 0 |
| SR-08 | A | PASS | PASS | five targets 0 |
| WD-A3 | A | FAIL | PASS | captions Figure 1, A1, B1, Table 1, A1, B1 (DOCX and PDF); call-outs Figure 1, A1, B1, Table A1, B1; 3 captioned picture groups (4 pictures), 0 uncaptioned; 3 Word tables |
| WD-A2 | X | CANDIDATES | PASS | Figure 1 `figure1_jig.png` 5ca5cb7b2667 equal; Figure A1 (a) `figureA1a_report_r2.png` 2f13637ee198 equal; Figure A1 (b) `figureA1b_report_r2.png` a45e12a4f5a4 equal; Figure B1 `figureB1_iris_section.png` fce1542a53f0 equal; macro or build script present for each |
| F-01, F-12, F-13, F-17, F-19, F-20, F-23, F-27, F-28, F-30, F-31, F-32, F-36, F-39, F-42, F-45 to F-55, F-57, F-59 (29 rows) | A | PASS | PASS | report text 158 lines, each found in the PDF text |
| EB-08 | A | PASS | PASS | exact PB.7 sentence |
| AN-03 | A | PASS | PASS | (1 + 100/60)(1 + 100/20) = 16.0000; 96/16 = 6 |
| AN-04 | A | PASS | PASS | 1 stress-term sentence (J/mm3 to MPa conversion), no printed part |

Counts: 52 rows, 52 PASS (A 50, X 2). A-mode FAIL none. Controls 69 PASS. DOCX and PDF unchanged.

WD-A2 result above is the script part. The reader part (raster text in the figure images) is outside D1 and was not re-read in this run.

## 4. Open items

None from D1. Manager re-close on D1.

SIGNED, The Software Engineer, 2026-12-21.
