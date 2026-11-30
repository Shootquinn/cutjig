# Step 1.5 step 0 P0F3 sign-off, The Topologist

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0ts2\`. Files: `sel_run.txt` (selected controls), `t_alpha.py` / `t_alpha.txt` (P0F2 probe, unchanged, against the fixed tree), `t_alpha2.py` / `t_alpha2.txt` (alpha and edge colour set after construction). TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp`; MPLCONFIGDIR in the scratch folder.

Result: TP1.5r2-1 CLOSED. Premise (d) SIGNED.

## Corrections to the brief

none

## 1 Finding

| Finding | Status | Control or measurement |
|---|---|---|
| TP1.5r2-1 premise (d) takes the artist alpha ahead of the edge colour | CLOSED | Code read, sketch_common l.3053 to 3055: the stroke alpha is `ap.get_edgecolor()[3]` alone (0 when None); `get_alpha()` no longer read; line-width, line-style and dash tests unchanged (l.3051, 3056 to 3060); `drawn_leader` returns None on refusal (l.3069). `--only` run: K4-B102, B103, B104 fire, K4-Z21, Z35, Z36, Z37 clean, 7/7 match, 17.6 s at 12 jobs (MEASURED, `sel_run.txt`). |

P0F2 probe against the fixed tree, leader grey 0.35 (MEASURED, `t_alpha.txt`):

| Arrow | artist alpha | `get_edgecolor()` alpha | Premise (d) | `drawn_leader` | Darkest pixel at the midpoint |
|---|---|---|---|---|---|
| as drawn | None | 1.0 | pass | path | 89 |
| edge colour 'none', alpha 0.5 | 0.5 | 0.0 | refuses | None | 255 (paper) |
| edge colour (0.35, 0.35, 0.35, 0), alpha 0.5 | 0.5 | 0.5 | pass | path | 171 |
| alpha 0 | 0.0 | 0.0 | refuses | None | 255 |

Setters called on the arrow patch after `annotate` (MEASURED, `t_alpha2.txt`): `set_alpha(0)`; `set_edgecolor('none')` under alpha 0.5; `set_alpha(0.5)` over edge colour 'none'; `set_alpha(None)` over an edge colour of alpha 0. Each refuses and each renders 255 at the midpoint. Verdict equals render in 8 of 8 cases.

## 2 Signature

| Rule | Signature | Reason |
|---|---|---|
| Premise (d), rendered stroke: arrowstyle '-', straight or polyline, visible, line width > 0, edge-colour alpha > 0, line style not 'None', a dash pattern with ink | SIGNED | K4-B102, B103, B104 fire, K4-Z21 clean; verdict equals render on 8 planted arrows. |

## Gameplan lines to change

none. step1.5_engineer_step0_fixes3.md section 4 items 1 to 4 stand; item 4 New text, "the Topologist signs premise (d) from K4-B104", is met by this file.
