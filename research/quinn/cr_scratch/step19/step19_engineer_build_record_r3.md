# Step 19.8d The Engineer: layout rebuild record (r3)

Date 2026-12-21. Brief `step19/step19_prompt_engineer_build.md`, ORCHESTRATOR RULING 19.8d header. Layout only: Figure 1 width. Source `build_source_r2.md` (unchanged), figures as r2. Values MEASURED unless tagged. No commit.

## Change

`build_report_docx_r3.py` (copy of `build_report_docx_r2.py`): Figure 1 width from 5.5 in to FIG1_W (argument), text output `docx_text_r3.md`. No other change.

## Width search (DOCX build, then soffice PDF export with the r2 lossless settings; Figure 1 page = page with the image and its caption)

| FIG1_W (in) | PDF pages | Figure 1 page |
|---|---|---|
| 5.45 | 12 | 2 |
| 5.40 | 12 | 2 |
| 5.35 | 12 | 2 |
| 5.30 | 12 | 2 |
| 5.28 | 12 | 2 |
| 5.26 | 12 | 2 |
| 5.24 | 12 | 2 |
| 5.23 | 12 | 2 |
| 5.22 | 11 | 1 |
| 5.20, 5.10, 5.00, 4.80 | 11 | 1 |

The 19.8c estimate of about 5.35 in did not hold in LibreOffice; the largest width at 0.01 in steps is 5.22 in. Final build at 5.22 in. Word COM (read only): 11 pages, Figure 1 image page 1, caption page 1, image width 5.22 in.

## Build commands (repo root)

| Command | Exit | Result |
|---|---|---|
| `python -X utf8 research/quinn/cr_scratch/step19/build_report_docx_r3.py 5.22` | 0 | headings 10, paragraphs 40, captions 6, tables 3, references 4 |
| `soffice.com --headless --convert-to "pdf:writer_pdf_Export:{\"ReduceImageResolution\":{\"type\":\"boolean\",\"value\":\"false\"},\"UseLosslessCompression\":{\"type\":\"boolean\",\"value\":\"true\"}}" --outdir . CoreCutterTestJig_Report.docx` | 0 | 11 pages (pypdf) |
| `python -X utf8 scripts/lockspans.py --strip report_outline.md research/quinn/cr_scratch/step19/outline_stripped_19_r3.md` | 0 | byte-equal to `outline_stripped_19_r2.md` |
| `python -X utf8 scripts/check_outline_openers.py --identical .../outline_stripped_19_r3.md .../docx_text_r3.md > .../step19_engineer_openers_docx_r3.md` | 1 | see Openers |

## Placement (PDF, 11 pages)

| Page | Content |
|---|---|
| 1 | Title, byline, Section 1, Figure 1 (5.22 in wide; image box 4.08 to 9.57 in from the page top) and caption; text ends at 10.0 in |
| 4 | Table 1 starts |
| 7 | Figure A1 image (a), alone, portrait |
| 8 | Figure A1 image (b), portrait, caption "Figure A1. Motor wiring schematic." |
| 9 | Table A1 |
| 10 | Table B1 |
| 11 | Figure B1 with caption, References |

PDF image XObjects: 2060 x 2164, 2154 x 3300, 2526 x 3300, 2400 x 2000, each /FlateDecode. DOCX `word/media` hashes equal the four PNG hashes in the r2 record; `w:doNotAutoCompressPictures` present.

## DOCX and PDF

| File | Version | Bytes | sha256 |
|---|---|---|---|
| `CoreCutterTestJig_Report.docx` | 19.8c r2 (overwritten) | 694,110 | b821a66d9cdee90ebb359e2c8dd757cdfe339f51eca69cb97a238c33f7c78035 |
| `CoreCutterTestJig_Report.pdf` | 19.8c r2 (overwritten) | 968,312 | f7632e0e28224832dbb306984a6ef887f4531a435d66ec253ccd7bf122428ea6 |
| `CoreCutterTestJig_Report.docx` | 19.8d r3 | 694,111 | bbaf8d4cb1885e7ea21a2b1694b0871cd4c49e3393c90676ae982d2715c27a05 |
| `CoreCutterTestJig_Report.pdf` | 19.8d r3 | 967,923 | 3f72a05d0ffc2d58e00b6cde64131af5e75b49e790cd41c5e3a4a05cc1423efc |

Core properties: title "Core Cutter Test Jig Design Report", author and last modified by "Quinn Morley". PDF metadata Title and Author as above, Producer LibreOffice 26.8.2.2. DOCX XML and rels hits for "@", "C:\", "Users", "QUINNM", "cr_scratch", ".md", ".py": 0 each.

## Openers

`step19_engineer_openers_docx_r3.md`: 51 matched of 51; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0; PUNCT 1 on the outline side (Prusa reference URL), as at 19.4 and r2. `docx_text_r3.md` is identical to `docx_text_r2.md`.

## Grep table

| Pattern | DOCX text | `docx_text_r3.md` | `pdf_text_r3.txt` |
|---|---|---|---|
| `<!--` | 0 | 0 | 0 |
| `**` | 0 | 0 | 0 |
| `##` | 0 | 10 (extractor heading markers) | 0 |
| `LOCKED` | 0 | 0 | 0 |
| `TBD` | 0 | 0 | 0 |
| `release/` | 0 | 0 | 0 |
| `params.yaml` | 0 | 0 | 0 |
| `cr_scratch` | 0 | 0 | 0 |
| `(ASSUMED)` | 0 | 0 | 0 |
| `.py` | 0 | 0 | 0 |
| `Figure A1a` / `Figure A1b` | 0 / 0 | 0 / 0 | 0 / 0 |
| em dash / en dash | 0 / 0 | 0 / 0 | 0 / 0 |

## Open items

None. Squawk row 3 ("b") concurred by the Orchestrator (`ste_project.json` 238); not touched here.

SIGNED, The Engineer, 2026-12-21.
