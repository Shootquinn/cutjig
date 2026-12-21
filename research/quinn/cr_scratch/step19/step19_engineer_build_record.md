# Step 19.4 The Engineer: build record

Date 2026-12-21. Brief `step19/step19_prompt_engineer_build.md`. Rulings header done first (`step19/step19_engineer_elbow_read.md`). All values MEASURED unless tagged.

## Rulings

1. Carlos elbow (QMOD body `Carlos' Elbow`): 24 through holes of 6.600 mm, 8 each in the top plate, the bottom plate and the side wall, every hole axis into top_bar_a or top_bar_b; hole pairs 30.0 mm apart across each bar (DERIVED), side holes at bar centre ±15.0 mm. Report line 34 VERIFIED, no text change. Details in the elbow read file.
2. Addendum item 15 cites `research/quinn/gameplan.md` line 1387, the line that holds "Carlos elbow x3" at this read (the ruling names 1385; the gameplan has two more lines than at 19.3b). `step19_approved_numbers.md` rebuilt as step17 approved numbers (198 lines) plus the addendum: 309 lines, sha256 da69a7f39fbc7f014be4ac49d365133cd3b64539da3409e823128f546a289548. One changed line in each file.
3. Runner and test plan not touched.

## Launches

| Run | Command | PID | Start | End | Exit | Log | Sentinel |
|---|---|---|---|---|---|---|---|
| Elbow read | `freecadcmd.exe qmod19_scripts/elbow.py` (temp folder) | foreground | 04:48 | 04:49 | 0 | `%TEMP%/qmod19/elbow_log.txt` | `SENTINEL ELBOW_READ_DONE 48.6` |
| BCTJ2 probe | `freecadcmd.exe qmod19_scripts/bctj_probe.py` | foreground | 04:51 | 04:51 | 0 | `%TEMP%/qmod19/bctj_probe_log.txt` | `SENTINEL DONE` |
| Figure 1, final | `freecad.exe figures/figure1_jig.FCMacro`, background, 1200 s cap | 230751 | 04:56:26 | 04:57:25 (expected 1 min) | 0 | `figures/figure1_log.txt` | `FIGURE_1_OK 53.9 s` |
| Figure B1, final | `freecad.exe figures/figureB1_iris_section.FCMacro`, 600 s cap | foreground | 04:58 | 04:58 | 0 | `figures/figureB1_log.txt` | `FIGURE_B1_OK 6.4 s` |

Figure 1 ran three times (PIDs 230690, 230726, 230751) to move hidden leaders and a clipped label; Figure B1 ran four times (green selection highlight, the "Drill axis" label removed for check_ste UNLISTED "axis", label size). Each PNG mtime is later than its launch.

## Build commands

| Step | Command (repo root) | Exit | Result |
|---|---|---|---|
| 1 | `python -X utf8 scripts/lockspans.py --strip report_draft_final.md research/quinn/cr_scratch/step19/build_source_stripped.md` | 0 | 265 lines, 195 sentences |
| 1 | `python -X utf8 research/quinn/cr_scratch/step19/make_build_source.py` | 0 | `build_source.md` 225 lines, 195 sentences, "<!--" 0 |
| 3 | `python -X utf8 research/quinn/cr_scratch/step19/build_report_docx.py` | 0 | headings 10, body paragraphs 40, captions 6, tables 3, references 4 |
| 4 | `soffice.com --headless --convert-to pdf --outdir . CoreCutterTestJig_Report.docx` | 0 | 10 pages (pypdf) |
| 4 | Word COM `ComputeStatistics(2)` on the DOCX, read only | 0 | 10 pages |
| 5 | `python -X utf8 scripts/lockspans.py --strip report_outline.md research/quinn/cr_scratch/step19/outline_stripped_19.md` | 0 | written |
| 5 | `python -X utf8 scripts/check_outline_openers.py --identical .../outline_stripped_19.md .../docx_text.md` | 1 | see Openers |
| 2 | `python -X utf8 scripts/check_ste.py .../figures/figure_labels.md --step 19 --project ste_project.json --report .../step19_engineer_check_ste_figure_labels.md` | 0 | FLAG 0 |

Sentence counts: prose lines only (headings, table rows and HTML comments out), `check_plain_order.split_sentences`.

## Figures

| Figure | File | Source model | View | Labels | px | Bytes | Pixel variance | Sentinel |
|---|---|---|---|---|---|---|---|---|
| 1 | `figures/figure1_jig.png` | QMOD STEP, 19.1b extract (outside the repo) | isometric, orthographic; one colour per QMOD top-level group | Core holder (holder), Frame (top_bar_c), Linear motion system (top_guide_c), Sled (sled base SOLID001), Drill (te_backcap) | 2400 x 2700 | 280,379 | 2652.2 | FIGURE_1_OK |
| A1 | `output/electrical/wiring_schematic.png` (Step 21, no rebuild) | Step 21 Draft sheet | top | as built | 4200 x 2970 | 144,693 | 1363.7 | n/a |
| B1 | `figures/figureB1_iris_section.png` | `BCTJ2_assembly for Cutjig.step` | front, plane y = 0; y < 0 half of the leaves removed | Leaf; Inner face, R 67.5785 mm; Outer face, R 70.7535 mm | 2400 x 2000 | 192,958 | 1823.5 | FIGURE_B1_OK |

Group body counts in Figure 1: core holder 15, frame 17, linear motion system 30, sled 29, drill 176. Figure B1: 4 leaf bodies carry both spherical faces R 67.5785 and 70.7535 mm, centre (0, 0, 127.857) on the drill axis; leaves 014 and 016 are cut, 015 is behind the plane, 017 is removed. The two kerf spheres are drawn as dashed circles in the section plane; the dash-dot line is the drill axis. `figures/figure_labels.md`: 8 labels, check_ste FLAG 0.

## DOCX and PDF

| File | Bytes | sha256 |
|---|---|---|
| `CoreCutterTestJig_Report.docx` | 607,780 | 1d12474c426e543d038f72e1136db088cc03bacc219fdc9e6dce5a559cb20a89 |
| `CoreCutterTestJig_Report.pdf` | 784,864 | 273b37bd2fc0ba0bd407c749e1e44623a37fefa49818e1c9795e9f9d15f6f9b0 |
| `figures/figure1_jig.png` | 280,379 | da1336784aab47ca090c14427667c92ba4010d6ed843e4dfd7287cb3b685f09e |
| `output/electrical/wiring_schematic.png` | 144,693 | 8f29ae48f1cabe833068994b46762b77540f81e34d91f276f304be63d98130cf |
| `figures/figureB1_iris_section.png` | 192,958 | 90d66d9e560488cafc9d920cdc9304bd76ec93af10d1d370a43a98f1332a0564 |

Pages: 10 in the PDF, 10 in Word. PDF fonts: TimesNewRomanPSMT, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, all embedded subsets. Core properties: title "Core Cutter Test Jig Design Report", author and last modified by "Quinn Morley", subject, keywords, category and comments empty. PDF metadata: Title and Author as above, Creator Writer, Producer LibreOffice. DOCX XML hits for "@", "C:\", "Users", "QUINNM", "cr_scratch", ".md": 0 each. PDF text "@" 0, "C:\" 0, em dash 0, en dash 0.

Layout: Letter 12240 x 15840 twips, margins 1440; Normal Times New Roman 12 pt; body paragraphs open with a tab, spacing 0/4 pt, line 259/240; title 14 pt bold centred; level 1 headings "N. Title" bold, underline, small caps; captions italic, no tab; figures centred directly above their captions (Figure 1 4.3 in, A1 6.5 in, B1 5.5 in wide); Tables 1, A1, B1 Word tables below their captions, clear shading, bold repeating header row, grid widths equal cell widths, 10 pt cell text; references hanging 0.5 in, double spaced.

## Openers

`step19_engineer_openers_docx.md`: 51 matched of 51 outline / 51 paragraphs; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0. PUNCT 1 on the outline side only (outline line 123, the Prusa reference URL); exit 1 from that row.

## Grep table

| Pattern | DOCX text (python-docx paragraphs and cells) | `docx_text.md` | `pdf_text.txt` |
|---|---|---|---|
| `<!--` | 0 | 0 | 0 |
| `**` | 0 | 0 | 0 |
| `##` | 0 | 10 (the extractor's heading markers) | 0 |
| `LOCKED` | 0 | 0 | 0 |
| `TBD` | 0 | 0 | 0 |
| `release/` | 0 | 0 | 0 |
| `params.yaml` | 0 | 0 | 0 |
| `cr_scratch` | 0 | 0 | 0 |

## Open items

1. Figure A1 is the Step 21 landscape sheet at 6.5 in page width; its note text prints small. Not rebuilt (brief).
2. PQ-08 runner fix is with the Software Engineer; the DOCX build does not depend on it.
3. `figures/figure1_exit.txt` is the background wrapper's exit file ("exit 0").

SIGNED, The Engineer, 2026-12-21.
