# Step 1.6 (h) raiser sign-off: S5-5 against M1 s5r1 F1 to F3 (The Designer, M1 reviewer, spawn p8)

## Corrections to the brief

None. Read: docs/sketches/checks_s5.py s5_5 (lines 468 to 578), s5_spec.yaml S5-5 block (lines 238 to 244), fixtures/s5_fixtures.py s5_script_ctx and s5_5_z, s5_5_b1 to b4 (lines 425 to 505), fixtures/manifest.yaml S5-5 rows (1397 to 1405), sketch_common NP_END_MM 0.5, NP_STEP_MM 0.25, TEXT_TOL_PX 1.0, TEXT_LABEL_CLEAR_PX 12.0 (DECLARED, signed values), research/sean/cr_scratch/step1.6_engineer_revision_r2.md. The r2 PNG is not judged here.

Fixture run (scratch p8/run/s55.py, python -B, 31.5 s wall; TMP 2 entries before and after; 0 .pyc written) (MEASURED):

| Fixture | S5-5 issues | Message |
|---|---|---|
| S5-5-Z | 0 | 27 labels, every text inside the Axes by 12 px |
| S5-5-B1 | 1 | seg_base_frame_rail_1: leader inside bar oh_644_1 by 4.21 paper mm (24.9 px) |
| S5-5-B2 | 1 | labels callout_kerf and seg_bracket_guide_a: 2.3 px apart, under one text line 12.6 px |
| S5-5-B3 | 1 | callout callout_kerf: leader ends 3.11 paper mm from the nearest tick of oh_728_1 |
| S5-5-B4 | 1 | note:key: text -19.7 px inside the Axes right edge |

## 1 Coverage by finding class

| Class (finding) | Where the S5 figure can show it | S5-5 covers | Gap |
|---|---|---|---|
| Leader entering a bar (F1) | every label leader and every callout line, against all 17 bar outlines | (a): every leader sample, every bar, depth over NP_END_MM. B1 puts the rail_1 end on the fill top, the r1 form | none |
| Callout ending off a tick (F2, leader end) | callout_kerf, the only callout row; any later callout row | (b): one end of the callout's own line within NP_END_MM of a tick of its bar | yes, G1 |
| Labels closer than one text line (F2, text) | label texts on the main Axes; the key and the figure note | (b): every pair of label: texts, one text line apart in x or y | yes, G3 |
| Text past the Axes edge (F3) | label: and note: texts of the main Axes; the bought_table inset texts | (c): main Axes only | yes, G2 |

**G1. The r1 callout passes S5-5.** The Engineer's report (correction 2) states the r1 callout line started on the first tick's bottom end at x 19.5 and that S5-5 (b) does not fire on r1. What I saw in r1 was a 14 px leg (MEASURED in the report) too short to read, so the end read at the bar corner. B3 moves the line start to x 0, a geometry r1 did not have. B3 fires, but it reproduces my description and leaves out the r1 cause. A later build with a 14 px leg off the tick passes (b) and shows the same defect.

**G2. The bought_table inset is out of (c).** The loop runs over the main Axes texts only. The r1 table's shop-note column ended about 17 px from the right image edge ("left at finished 94.80", crop tabright.png of the r1 gate). K3 checks only that text is inside the saved image. A table row past its Axes edge or against the image edge passes S5-5.

**G3. Notes are out of the spacing pair test.** (b) pairs label: texts only. The key and the figure note (note:key, note:figure_note) are two text blocks on the same Axes, one blank line apart in r1. The r2 rewrap narrows the key, which adds lines, and nothing keeps the figure note one text line below the key.

Not a gap: a leader running along a bar edge, less than NP_END_MM deep, passes (a). That is the "along a bar" item of V8, which none of F1 to F3 raised. Not added here.

## 2 FIX

**FIX 1 (G1), S5-5 (b), callout leg.** Add: the callout's own line runs at least one text line (the callout label's line height, read from its drawn box as in the pair test) from its tick end before its first bend or its far end, and its far end lies at least one text line from every corner of its bar outline. Add **S5-5-B5**: the callout line at the r1 geometry (start on the first tick's bottom end at x = stockmap.arm_length + stockmap.kerf / 2, diagonal leg to x 0 of about 14 px, as in the pre-change copy p9r2/pre/s5_stock_map.py). Expected: 1 issue, "callout callout_kerf: leg ... under one text line". Dry run: S5-5-Z clean and B1 to B5 one issue each; `--controls --only "S5-5*"` and `--controls --fast` inside 1660 control-s and 180 s wall.

**FIX 2 (G2), S5-5 (c), table inset.** Run (c) over the bought_table Axes texts too (gid note:bought_table:*): each inside the table Axes box by TEXT_LABEL_CLEAR_PX, and the table Axes inside the figure. Add **S5-5-B6**: the bo_1 shop note with "left at finished 94.80" extended so it ends past the table Axes right edge. Expected: 1 issue naming note:bought_table:bo_1. Dry run as FIX 1.

**FIX 3 (G3), S5-5 (b), notes in the pair test.** Include the main-Axes note: texts in the pair list with the label: texts. Add **S5-5-B7**: note:figure_note moved up so its top touches the key's last line. Expected: 1 issue, "labels note:key and note:figure_note ... under one text line". Dry run as FIX 1. Z must stay clean on the r2 build. If the r2 key and note fail this, the script moves the figure note down.

B1, B2 and B4 reproduce F1, the F2 text half and F3 as I raised them (r1 form, 1 issue each, MEASURED). B3 stays as a second callout control.

## 3 Verdict

NOT SIGNED: FIX 1 to FIX 3. S5-5 (a) covers F1. The F2 leader end is open because the r1 geometry passes. Text past the Axes edge is open in the bought_table inset, and label spacing is open for the notes.

## Gameplan lines to change

none
