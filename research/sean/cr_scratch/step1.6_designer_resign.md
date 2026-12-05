# Step 1.6 (c) The Designer: S5 re-sign after the Software Engineer fix pass (sean, 2026-12-05; 7cc1821)

## Corrections to the brief

none

## Item 1: S5-2 `no_row_members` derived from the accepted rows: ACCEPT

- `{member: "{k}/bracket", k_from: "^home_switch_[a-z]$", spec: s3}` matches the S3 rows `home_switch_c`, `home_switch_a`, `home_switch_b` (s3_spec.yaml l.1776, 1975, 2170; MEASURED).
- `{member: "{h}/end_fittings", h_from: "^hanger_\d+_\d+$", spec: s6}` matches the six S6 hanger rows (s6_spec.yaml l.948 to 1189; MEASURED).
- The members it produces are the nine no-row members my sign-off listed. A seventh hanger row now fails S5-2 (Engineer rf2.py: "hanger_90_99/end_fittings maps to no allocation entry"). Live Z passes: 65 scope rows, 76 entries.

## Item 2: `callout_kerf` `leaders_to: [oh_728_1]`: ACCEPT

The kerf callout points at the bar that carries the three cuts and their ticks, which is the reading my section 6 asked for. The Engineer's fix5.py fixture gives three results:
- no `leaders_to`: fails;
- `[oh_728_1]`: passes;
- `[seg_bracket_guide_a]`: fails.

## Item 3: FIGURE_LAYOUTS["s5"] working rectangles: FIX 1

**Measured at the working values.** These are main (0.05, 0.42, 0.92, 0.52) and bought_table (0.05, 0.03, 0.92, 0.33) at the default figsize 14 x 10, using the faithful fixture `s5_fixtures.draw_s5` on the live keys (scratch D:\Unleashed Robotics\_scratch\cutjig\open3\pr2\lay.py, current.png):
- The data extent is x -77 to 1617, y -1515 to 135, so it is about square.
- Equal aspect shrinks the main Axes box to 5.34 x 5.2 in of the 12.9 in rectangle width: 59 % of the width is empty.
- Scale is 0.473 px/mm. A 60 bar draws 28.4 px tall and an 18 mm arm 8.5 px wide.
- The arm segments, ticks, rip offcut and kerf callout crowd into the left 9 px of the 728 #1 bar. The cut and the rip, which the figure exists to show, are unreadable there.
- The table gets 3.3 in for 19 text rows (0.174 in a row).

**FIX 1 (values).**
- In sketch_common.py add `FIGSIZE_SKETCH["s5"] = {"stock": (14, 20)}`.
- Set `FIGURE_LAYOUTS["s5"] = {"main": (0.08, 0.42, 0.88, 0.55), "bought_table": (0.04, 0.02, 0.92, 0.32)}`.
- Both are ASSUMED. Source: Designer 1.6 (c) re-sign.

**Dry run** (same fixture, monkeypatched in the scratch script; no file under docs/sketches edited; fix.png):
- Main Axes box 11.29 x 11.0 in; scale 1.000 px/mm.
- Bar 60.0 px tall, arm 18.0 px wide.
- Table 12.88 x 6.4 in, 0.337 in a row.
- The gap from the main Axes bottom (0.42) to the table top (0.34) is 1.6 in. The x label, the figure-note line and the table title sit in it with no overlap.
- An interim try at main bottom 0.40 / table top 0.36 put the table title on the figure-note line and was dropped.
- `sketch_common.k3` on the fixture context passes at both layouts: measured 0, "one Axes, title, (mm) labels, equal aspect, grids, figsize, dpi 150; every text inside the saved image".
- The Engineer applies FIX 1 and runs the K3 family (K3-T-Z, K3-T-B) and `--controls --fast`. FIGSIZE_SKETCH carries no entry for any accepted record, so `--stale` reads nothing new.

## NOTE for the drawing pass (P6; no FIX)

In draw_s5, bar `oh_728_1` is drawn filled because it carries no `unused` flag, and the leftover hatch sits on that fill. The 665 leftover then reads as allocated. My section 6 calls for a partly used bar drawn as an outline, with its fill coming only from the segment rows, so that allocated (solid), leftover (hatched) and unused (outline) read apart. s5_stock_map.py should draw it that way; M1 judges it under V8.

## Verdict

**NOT SIGNED.** Items 1 and 2 are accepted. Item 3 is FIX 1, with values and dry run above. I re-check FIX 1 on the Engineer's applied run and sign then.

## Gameplan lines to change

none
