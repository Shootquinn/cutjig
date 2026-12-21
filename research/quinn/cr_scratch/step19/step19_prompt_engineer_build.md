ORCHESTRATOR RULING 2026-12-21, 19.8d (layout only; governs this run): place Figure 1 at the largest width that keeps it on page 1 (about 5.35 in, MEASURED by you at 19.8c), so page 1 has no blank half page. No other change. Output names get the suffix `_r3`; overwrite `CoreCutterTestJig_Report.docx` and `.pdf`; record page count, Figure 1 page and width, openers on the DOCX text, grep table, both hashes, in `step19/step19_engineer_build_record_r3.md`. Squawk row 3 ("b") is concurred (`ste_project.json` 238). Spawn: background.

ORCHESTRATOR RULINGS 2026-12-21, 19.8c REBUILD (govern; supersede the 19.4 rulings block below for this run):
1. Rebuild from `report_draft_final.md` after the 19.8b fix round (record `step19/step19_fix_record.md`). Every output name in `step19/` gets the suffix `_r2`; `CoreCutterTestJig_Report.docx` and `.pdf` are overwritten; record both versions' sha256.
2. Use the 19.8a figures and settings (`step19/step19_engineer_figures_r2.md`): Figure 1 cropped (5.5 in wide), Figure B1 with the Kerf label, Figure A1 as two images a and b each on its own portrait page under Quinn's one locked caption "Figure A1. Motor wiring schematic." (no caption added or edited; the image sub-labels read (a) and (b) and the split tags name "Figure A1 (a)" and "Figure A1 (b)"); PDF export with ReduceImageResolution=false and UseLosslessCompression=true.
3. Do not redo the elbow read or the figure renders except to set the (a)/(b) sub-labels. Grep the image-level text list too: no paths, script names or "(ASSUMED)".
4. Run the openers check on the DOCX text and the grep table as at 19.4; page count; hashes.
5. Spawn: background.

ORCHESTRATOR RULINGS 2026-12-21 (govern; do these first, before the build):
1. 19.3b blocking row (`step19/step19_factcheck_changed.md`, `report_draft_final.md` line 34, "M6 screws in roll-in T-nuts attach each bracket to the slots of the base or of a top bar."): read the Carlos corner elbow in the QMOD extract (`C:\Users\QUINNM~1\AppData\Local\Temp\qmod19\`, from 19.1b; re-extract from `step_zips/CUT JIG - QMOD.step.zip` if gone) and measure its screw-hole diameter and the faces it sits on. Minutes only. Record MEASURED values in `step19/step19_engineer_elbow_read.md`. A hole of 6.4 to 6.8 mm clearance on faces against the top-bar slots verifies the sentence with no text change. Any other result: stop before the build and report it in that file.
2. `step19/step19_number_sources_addendum.md` item 15 cites `gameplan.md` line 1383; the Carlos elbow text is at line 1385. Correct the citation and rebuild `step19/step19_approved_numbers.md` the same way 19.1b built it.
3. PQ-08 is a TEST DEFECT being fixed at 19.3c by the Software Engineer beside you (test files only); the build does not depend on it. Do not edit the runner or the test plan.
4. Spawn: background.

ORCHESTRATOR RULINGS 2026-12-21 (govern): Figure 1 and every figure are FreeCAD renders (GUI macro, saveImage); DOCX in claude-docx-bundle house style; no file over 100 MB committed. Spawn: background (A.3.4; FreeCAD and the build run over 30 s). Record PID, log path and expected finish at launch.

# Step 19.4 The Engineer: build source, figures, `CoreCutterTestJig_Report.docx` and `.pdf`
Runs after 19.3a and 19.3b pass (every FLAG, FAIL and WRONG row fixed by the Editor and rerun). Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Engineer, code implementation, execution, empirical verification, engineering reporting copy.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.6 (The Engineer) in full. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files and every label you draw obey it.

SESSION HISTORY (accumulator, The Engineer, summarized):
- Step 12.6.7 and 12.7: seam-free GUI re-renders; background FreeCAD runs with PID and log; under FreeCAD 1.1.4 an uncaught exception exits 0, so success is a sentinel line plus a fresh output mtime (A.15).
- Step 21.3: wiring schematic `output/electrical/wiring_schematic.png` built by `output/electrical/build_wiring_schematic.py`. Correction received: blank PNGs came from saveImage before first paint; 20 x updateGui and redraw before the grab.
- Step 14.9.4 and r2: built the review DOCX and PDF in Quinn's layout (`research/quinn/cr_scratch/step14.9/build_review_docx.py`, records `step14.9_engineer_build_record.md`, `step14.9_r2_engineer_build_record.md`); PDF by `soffice.com --headless --convert-to pdf`; openers NOTSAME 0 on the DOCX text.
- This step: 19.1b QMOD read and tables; 19.3a close checks.

CONTEXT (read in full unless marked):
1. `report_draft_final.md`; `research/quinn/cr_scratch/step19/step19_engineer_close_checks.md` and `research/quinn/cr_scratch/step19/step19_factcheck_changed.md` (both must show the pass state; if not, stop and report).
2. `claude-docx-bundle/SKILL.md`, `claude-docx-bundle/docx_style.md` (house style), `claude-docx-bundle/PDF_SKILL.md`.
3. `report_test_plan.md` rows FB-01 to FB-14, PQ-08, PQ-14, SR-07, SR-08, CS-09, CS-10, CA-02, WD-A2, WD-A3 (what the DOCX and PDF must meet).
4. `research/quinn/cr_scratch/step14.9/build_review_docx.py` (starting point; copy it, do not edit it).
5. Figures: the QMOD extract path and the top-level groups in `research/quinn/cr_scratch/step19/step19_engineer_qmod_release.md` and `report_test_plan.md` line 38; `BCTJ2_assembly for Cutjig.step` (repo root) and `release/instrumentation_plan.md` lines 133 and 138 (leaf radii); `output/electrical/wiring_schematic.png`.
6. `prompt0.md` line 16 (FreeCAD 1.1.4 in `C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\`; use `freecad.exe` for GUI saveImage).

STANDING RULINGS (Quinn), binding:
- Quinn's locked text is never edited; the build source is `lockspans.py --strip` of `report_draft_final.md` with HTML comments removed, and nothing else changes in it.
- Figures are FreeCAD renders (GUI macro, saveImage); no matplotlib or other kernel. Read the QMOD and the BCTJ2 STEP; change nothing in them.
- No internal-file names, local paths, user names or email addresses in the DOCX, its core and app properties, the PDF text or PDF metadata (SR-07, SR-08, CS-10).
- Check budget: minutes per figure. A FreeCAD run gets a sentinel line in its log and a wall cap of 20 min; at the cap, stop and report.
- No file over 100 MB enters the repo; the QMOD extract stays outside the repo. Write only the files named in OUTPUT. Do not commit.

TASK:
1. Build source: `python -X utf8 scripts/lockspans.py --strip report_draft_final.md research/quinn/cr_scratch/step19/build_source_stripped.md`; write `research/quinn/cr_scratch/step19/make_build_source.py` that removes HTML comments and the blank lines they leave, to `research/quinn/cr_scratch/step19/build_source.md`. Record line and sentence counts of both.
2. Figures, each from a GUI macro in `research/quinn/cr_scratch/step19/figures/` with a log and a sentinel, output PNG in the same folder:
   - Figure 1 (`figure1_jig.png`): the whole jig from the QMOD, isometric view, with five labels (core holder, frame, linear motion system, sled, drill) on the five QMOD top-level groups, per the L3 caption.
   - Figure A1: `output/electrical/wiring_schematic.png` as built at Step 21 (no rebuild).
   - Figure B1 (`figureB1_iris_section.png`): section through the iris leaves from `BCTJ2_assembly for Cutjig.step` showing the spherical-shell kerf, with the inner face radius 67.5785 mm and outer face radius 70.7535 mm labelled.
   - Write every label you draw in Figures 1 and B1 to `research/quinn/cr_scratch/step19/figures/figure_labels.md` (one label per line) and run `python -X utf8 scripts/check_ste.py research/quinn/cr_scratch/step19/figures/figure_labels.md --step 19 --project ste_project.json --report research/quinn/cr_scratch/step19/step19_engineer_check_ste_figure_labels.md` (FLAG 0, or a squawk row in `research/quinn/cr_scratch/step19/step19_ste_squawks.md`).
   - Check each PNG is not blank (pixel variance) and record size in px and bytes.
3. DOCX: copy the 14.9 builder to `research/quinn/cr_scratch/step19/build_report_docx.py`; build `CoreCutterTestJig_Report.docx` (repo root) from `build_source.md` in the house style (FB-02 to FB-13), with Figure 1, A1, B1 placed at their captions and Tables 1, A1, B1 as Word tables (FB-10). Core properties: title "Core Cutter Test Jig Design Report", author as the byline's first author, no email.
4. PDF: `soffice.com --headless --convert-to pdf --outdir . CoreCutterTestJig_Report.docx` to `CoreCutterTestJig_Report.pdf`; record exit and page count.
5. Text and checks on the build: extract the DOCX text to `research/quinn/cr_scratch/step19/docx_text.md` and the PDF text to `research/quinn/cr_scratch/step19/pdf_text.txt`; `python -X utf8 scripts/lockspans.py --strip report_outline.md research/quinn/cr_scratch/step19/outline_stripped_19.md` and `python -X utf8 scripts/check_outline_openers.py --identical research/quinn/cr_scratch/step19/outline_stripped_19.md research/quinn/cr_scratch/step19/docx_text.md > research/quinn/cr_scratch/step19/step19_engineer_openers_docx.md`; grep the DOCX and PDF text for "<!--", "**", "##", "LOCKED", "TBD", "release/", "params.yaml", "cr_scratch" (each 0). Record sha256 and size of the DOCX, PDF and each PNG.

OUTPUT:
- `CoreCutterTestJig_Report.docx`, `CoreCutterTestJig_Report.pdf` (repo root).
- In `research/quinn/cr_scratch/step19/`: `build_source_stripped.md`, `make_build_source.py`, `build_source.md`, `build_report_docx.py`, `figures/` (macros, logs, PNGs, `figure_labels.md`), `docx_text.md`, `pdf_text.txt`, `outline_stripped_19.md`, the openers and check_ste reports, and `step19_engineer_build_record.md`: launch PID, log paths and times; build commands with exits; figure table (file, source model, view, labels, px, bytes, sentinel); DOCX and PDF hashes and page count; openers result; grep table; every number tagged MEASURED.

DONE WHEN: DOCX built from `build_source.md`; PDF exported from the DOCX; Figures 1 and B1 are FreeCAD renders with sentinels and non-blank pixels; Figure A1 placed; openers `--identical` NOTSAME, MISSING, EXTRA, DIFFERS 0 on the DOCX text; grep table all 0; record written.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
