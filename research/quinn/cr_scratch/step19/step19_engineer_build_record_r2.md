# Step 19.8c The Engineer: rebuild record (r2)

Date 2026-12-21. Brief `step19/step19_prompt_engineer_build.md`, ORCHESTRATOR RULINGS 19.8c REBUILD header. Source `report_draft_final.md` after the 19.8b fix round (`step19/step19_fix_record.md`; line 73 as rewritten by the Orchestrator, Fact-Checker VERIFIED). Values MEASURED unless tagged. 19.4 outputs in `step19/` kept; r2 outputs carry `_r2`. No commit.

## Launches

| Run | Command | PID | Start | End | Exit | Log | Sentinel |
|---|---|---|---|---|---|---|---|
| Figure A1 r2, run 1 | `freecad.exe figures/build_figureA1_report_r2.py` | 231575 | 05:29:36 | 05:29:55 | 0 | `figures/figureA1_log_r2.txt` | FIGURE_A1_OK; "(b)" rendered green (last-made object selected) |
| Figure A1 r2, run 2 | same, sub-label colour reset after recompute | 231582 | 05:30:10 | 05:30:28 | 0 | same | FIGURE_A1_OK; "(b)" still green |
| Figure A1 r2, final | same, `Gui.Selection.clearSelection()` before saveImage | 231592 | 05:30:44 | 05:31:02 | 0 | same | FIGURE_A1_OK; "(a)" and "(b)" pixels (10, 10, 10) |

Figure 1 and Figure B1: 19.8a PNGs, no re-render (hashes below equal the 19.8a record).

## Figure A1 r2 changes (`figures/build_figureA1_report_r2.py`, copy of the 19.8a script)

| Item | 19.8a | r2 |
|---|---|---|
| Split tags, sheet (a) | "Signal wires / to U1 / (Figure A1b)" x2; "To Figure A1b" | "Signal wires / to U1 / Figure A1 (b)" x2; "To Figure A1 (b)" |
| Split tags, sheet (b) | "From X stepstick / adapter / (Figure A1a)"; "From Y ... (Figure A1a)"; "+36 V and 36 V GND from PSU1 (Figure A1a)" | "... Figure A1 (a)" x2; "+36 V and 36 V GND from PSU1, Figure A1 (a)" |
| Sub-labels | none | "(a)" right-justified at sheet (190, 12) mm, "(b)" at (410, 12) mm; size 5.6 mm (3.5 x F 1.6), black; bottom right of each image, clear of drawn content |
| Wiring, crop, scale | unchanged | unchanged: crops x 6..192 / 192..414 mm, px 2154 x 3300 / 2526 x 3300 |

Image-level text grep (all string constants of the script, AST): "release/", "(ASSUMED)", "ASSUMED", "params.yaml", "Source", "Drawn", "FreeCAD", ".md" 0 each in drawn text. "output/", ".py", "build_", "cr_scratch", "Users" hit only the docstring and the ROOT/OUT path variables (not drawn).

`figures/figure_labels_r2.md`: 18 labels (16 from 19.8a with the renamed tags, plus "(a)", "(b)"). check_ste: FLAG 3, UNLISTED "b" (lines 19, 27, 35), `step19_engineer_check_ste_figure_labels_r2.md`. Squawk row 3 appended to `step19_ste_squawks.md` (ruled sub-label letter; no dictionary word).

## Build commands (repo root)

| Step | Command | Exit | Result |
|---|---|---|---|
| 1 | `python -X utf8 scripts/lockspans.py --strip report_draft_final.md research/quinn/cr_scratch/step19/build_source_stripped_r2.md` | 0 | 265 lines, 195 sentences |
| 1 | `python -X utf8 research/quinn/cr_scratch/step19/make_build_source_r2.py` | 0 | `build_source_r2.md` 225 lines, 195 sentences, "<!--" 0. Diff against `build_source.md`: lines 31 (P4.2 sockets), 118 (inner barrel 732.4 mm), 204 (UCS sentence cut), 208 (Table B1 header) |
| 3 | `python -X utf8 research/quinn/cr_scratch/step19/build_report_docx_r2.py` | 0 | headings 10, body paragraphs 40, captions 6, tables 3, references 4 |
| 4 | `soffice.com --headless --convert-to "pdf:writer_pdf_Export:{\"ReduceImageResolution\":{\"type\":\"boolean\",\"value\":\"false\"},\"UseLosslessCompression\":{\"type\":\"boolean\",\"value\":\"true\"}}" --outdir . CoreCutterTestJig_Report.docx` | 0 | 12 pages (pypdf) |
| 4 | Word COM `ComputeStatistics(2)`, read only | 0 | 12 pages |
| 5 | `python -X utf8 scripts/lockspans.py --strip report_outline.md research/quinn/cr_scratch/step19/outline_stripped_19_r2.md` | 0 | byte-equal to `outline_stripped_19.md` |
| 5 | `python -X utf8 scripts/check_outline_openers.py --identical .../outline_stripped_19_r2.md .../docx_text_r2.md > .../step19_engineer_openers_docx_r2.md` | 1 | see Openers |
| 2 | `python -X utf8 scripts/check_ste.py .../figures/figure_labels_r2.md --step 19 --project ste_project.json --report .../step19_engineer_check_ste_figure_labels_r2.md` | 0 | FLAG 3 (UNLISTED b), squawked |

`build_report_docx_r2.py` changes against the 19.4 builder: source and text paths `_r2`; FIGS as lists (Figure 1 5.5 in; Figure A1 image (a) 5.55 in and image (b) 6.5 in, each with page break before, one caption "Figure A1. Motor wiring schematic." after image (b), caption text unchanged; Figure B1 5.5 in); Table B1 header key "Row | Core holder reaction torque | 36 V trunk power"; `w:doNotAutoCompressPictures` in `word/settings.xml` before `w:shapeDefaults` (CT_Settings order).

## Placement (PDF, 12 pages)

| Page | Content |
|---|---|
| 1 | Title, byline, Section 1; text ends 3.99 in from the page top, rest blank |
| 2 | Figure 1 (5.5 in) at top with caption, then Section 2 |
| 5 | Table 1 starts |
| 7 | Appendix A text; ends before the page break |
| 8 | Figure A1 image (a), alone, portrait |
| 9 | Figure A1 image (b), portrait, caption "Figure A1. Motor wiring schematic." below |
| 10 | Table A1 |
| 11 | Table B1 |
| 12 | Figure B1 with caption, References |

Figure 1 does not fit on page 1: free height 6.01 in (DERIVED, 10.0 - 3.99); figure block 6.15 in (DERIVED: 5.78 in image + 6 pt before + 2 pt after + caption line + 6 pt after). Largest width that fits on page 1: about 5.35 in (DERIVED). Ruled width 5.5 in kept.

## Figures

| Figure | File | px | Bytes | Pixel variance | sha256 | Sentinel |
|---|---|---|---|---|---|---|
| 1 | `figures/figure1_jig.png` (19.8a) | 2060 x 2164 | 258,260 | 3622.3 (19.8a) | 5ca5cb7b266708c8ed034815028bd257a347ece6af27305a0f647ef2f39fcb6e | FIGURE_1_OK, CROP_FIGURE1_OK (19.8a) |
| A1 (a) | `figures/figureA1a_report_r2.png` | 2154 x 3300 | 99,646 | 1857.9 | 2f13637ee198bce7116eaa59816e6e05ff5545b08419270c81423838cc3b4c90 | FIGURE_A1_OK |
| A1 (b) | `figures/figureA1b_report_r2.png` | 2526 x 3300 | 143,998 | 2460.8 | a45e12a4f5a40fffafd49ee5ef323f94868ae1618aaa751691c43b947aba9da9 | FIGURE_A1_OK |
| B1 | `figures/figureB1_iris_section.png` (19.8a) | 2400 x 2000 | 201,128 | 1787.7 (19.8a) | fce1542a53f09678d98b657ffc8fd13df60a03f9dd9cb61877973d8f0800d33f | FIGURE_B1_OK (19.8a) |

DOCX `word/media/image1..4.png` sha256 equal the four PNG hashes above. PDF image XObjects: 2060 x 2164, 2154 x 3300, 2526 x 3300, 2400 x 2000, each /FlateDecode (widths equal the source PNGs).

## DOCX and PDF

| File | Version | Bytes | sha256 |
|---|---|---|---|
| `CoreCutterTestJig_Report.docx` | 19.4 (overwritten) | 607,780 | 1d12474c426e543d038f72e1136db088cc03bacc219fdc9e6dce5a559cb20a89 |
| `CoreCutterTestJig_Report.pdf` | 19.4 (overwritten) | 784,864 | 273b37bd2fc0ba0bd407c749e1e44623a37fefa49818e1c9795e9f9d15f6f9b0 |
| `CoreCutterTestJig_Report.docx` | 19.8c r2 | 694,110 | b821a66d9cdee90ebb359e2c8dd757cdfe339f51eca69cb97a238c33f7c78035 |
| `CoreCutterTestJig_Report.pdf` | 19.8c r2 | 968,312 | f7632e0e28224832dbb306984a6ef887f4531a435d66ec253ccd7bf122428ea6 |

Core properties: title "Core Cutter Test Jig Design Report", author and last modified by "Quinn Morley"; subject, keywords, comments, category empty. PDF metadata: Title and Author as above, Creator Writer, Producer LibreOffice 26.8.2.2. DOCX XML and rels hits for "@", "C:\", "Users", "QUINNM", "cr_scratch", ".md", ".py": 0 each.

## Openers

`step19_engineer_openers_docx_r2.md`: 51 matched of 51 outline / 51 paragraphs; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0. PUNCT 1 on the outline side only (outline line 123, Prusa reference URL), same as 19.4; exit 1 from that row.

## Grep table

| Pattern | DOCX text (paragraphs and cells) | `docx_text_r2.md` | `pdf_text_r2.txt` | `figure_labels_r2.md` |
|---|---|---|---|---|
| `<!--` | 0 | 0 | 0 | 0 |
| `**` | 0 | 0 | 0 | 0 |
| `##` | 0 | 10 (extractor heading markers) | 0 | 0 |
| `LOCKED` | 0 | 0 | 0 | 0 |
| `TBD` | 0 | 0 | 0 | 0 |
| `release/` | 0 | 0 | 0 | 0 |
| `params.yaml` | 0 | 0 | 0 | 0 |
| `cr_scratch` | 0 | 0 | 0 | 0 |
| `(ASSUMED)` | 0 | 0 | 0 | 0 |
| `.py` | 0 | 0 | 0 | 0 |
| `Figure A1a` / `Figure A1b` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| em dash / en dash | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

## Open items

1. Figure 1 at the ruled 5.5 in moves to page 2 and leaves page 1 blank below 3.99 in. About 5.35 in wide fits on page 1 (DERIVED). Orchestrator ruling.
2. check_ste UNLISTED "b" (3) from the ruled (b) sub-label; squawk row 3 in `step19_ste_squawks.md`.
3. Page 7 ends short of the page bottom because of the page break before Figure A1 image (a) (ruled own-page layout).

SIGNED, The Engineer, 2026-12-21.
