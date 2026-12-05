# Step 1.6 (h) The Designer: S5 r2 sign-off (sean, 2026-12-05; 6fa6093)

## Corrections to the brief

none

## Layout FIX 1 (re-sign): in place as given

The values in sketch_common.py match FIX 1 exactly (MEASURED):
- l.58 `FIGSIZE_SKETCH["s5"] = {"stock": (14, 20)}`.
- l.136 `FIGURE_LAYOUTS["s5"] = {"main": (0.08, 0.42, 0.88, 0.55), "bought_table": (0.04, 0.02, 0.92, 0.32)}`.

## Item 1: `label_with: [<bar>]` on 9 rows: ACCEPT

| Row | Bar | Edge shared with the bar (DERIVED from the spec rows) |
|---|---|---|
| seg_base_frame_rail_1, _2 | oh_644_1, _2 | right end x 644 (whole piece) |
| seg_base_frame_end_1, _2 | oh_488_1, _2 | right end x 488 |
| seg_base_frame_plate_support_1, _2 | oh_468_1, _2 | right end x 468 |
| seg_bracket_guide_a | oh_728_1 | left end x 0, bottom y 0 |
| left_oh_728_1 | oh_728_1 | right end x 728 |
| rip_oh_728_1 | oh_728_1 | left end x 0, top y 60 (offcut from 33 to 60) |

- Each piece lies inside its bar outline, which is the K4 premise of the relief, and the relief is the existing P9b form used in S2 and S4. Each leader lands on a part edge that is also bar edge, so no leader crosses bar ink.
- r2 measurements: S5-5 (a) finds 0 leaders inside a bar; K4 passes on 27 labels (Engineer, MEASURED).
- On wip/s5_stock_map_r2.png each piece label reads beside its own piece: base-frame labels at the right ends, the 665 leftover at x 728, the arm and rip labels in the left column.

## Item 2: S5-5 spec block: FIX 1

Parts (a) and (b), and part (c) for the main Axes, are accepted as written. Thresholds are read from the module (NP_END_MM, NP_STEP_MM, TEXT_TOL_PX, TEXT_LABEL_CLEAR_PX 12.0). B1 to B4 reproduce the r1 F1 to F3 readings.

**FIX 1. S5-5 (c) scope: every text of the figure, bought_table Axes included.**

- **Why.** M1 F3 was the text-against-the-spine class. Detail 1 common, rule scope, says a label rule added after an M1 finding covers the finding's class in every view the harness draws. S5-5 (c) as written judges "every label and note text of the main Axes" only.
- **Measurement** on the live r2 build (`s5_fixtures.s5_script_ctx()`, scratch D:\Unleashed Robotics\_scratch\cutjig\open3\pr2\tab.py; MEASURED):

| Axes | Right edge (px) | Least right clearance (px) | Text |
|---|---|---|---|
| main | 2004.3 | 17.7 (passes 12) | the figure note |
| bought_table | 2016.0 | **0.0** | the bo_1 shop-note cell "3 x about 1975 from one 6 m length; left at finished 94.80" |

  On the PNG that cell runs flush to the table's right edge, the same reading as F3.
- **Value (spec text).** In `s5_checks` S5-5 `rule` part (c), replace "every label and note text of the main Axes lies inside the Axes box by at least TEXT_LABEL_CLEAR_PX" with "every label, note and table-cell text of every Axes of the figure (main and the bought_table inset) lies inside its own Axes box by at least TEXT_LABEL_CLEAR_PX".
  - Add B5: "bo_1 shop-note cell unwrapped, 0.0 px from the table Axes right edge (r2)".
  - The r2 drawing then needs the bo_1 shop note wrapped at "; " (two lines, as the r2 table already does for the hld_l32 rows) or its column widened.
- **Dry run.** The measurement above is the B: the r2 build gives 0.0 px against 12, so the extended part (c) fires on r2. The Z is the Engineer's rebuild with the wrap, at least 12.0 px clearance in both Axes, measured by the same predicate. S5-5 (a) and (b) are unchanged.

## Verdict

**NOT SIGNED.** label_with is accepted and layout FIX 1 is in place. S5-5 needs FIX 1: part (c) is extended to the table Axes, and the bo_1 shop-note cell is wrapped.

## Gameplan lines to change

none
