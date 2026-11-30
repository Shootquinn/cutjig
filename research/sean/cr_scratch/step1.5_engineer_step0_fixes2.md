# Step 1.5 step 0 residual fix pass, The Engineer (P0F2)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0f2\`.
- `pre\`: the pre-change copy of docs/sketches and params.yaml. `prered\`: that copy plus the new fixtures file and manifest rows (log `prered.txt`).
- `del\<name>\`: the branch-deletion trees (`deltrees2.py`, summary `del_summary.txt`, logs `del\<name>.txt`).
- `dry_pre*.json`, `dry_post*.json`: the K4 (n) to (p) dry runs, as drawn and at shrink 0 (`dryrun_np.py`, counts `dry_counts.txt`).
- `probe2.py` / `probe2.txt`: the constant guard probe. `instr\`: live copy with bypass logging (`instr_sel.txt`, `instr_fast.txt`).
- `sel_run.*`, `fast_run.*`: the selected and fast runs. `rowcmp.txt`: row equality against P0F. `srun\`, `srun_cmp.txt`: the sN re-runs. `stale.txt`, `sha_before.txt`, `sha_after.txt`, `tmp_before.txt`, `tmp_after.txt`.

TMP and TEMP were set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process, with PYTHONDONTWRITEBYTECODE=1. Nothing was written to C:. No git, no `--accept`.

## Corrections to the brief

1. **K4-B97 is not red on this pass's pre-change code.** NP_VERTEX_MM 1.0 landed at P0F, so the planted 0.95 mm corner fires on the pre-change tree (MEASURED, `prered.txt`). P0R-2 sets no new branch, only a value-edge pair. It is shown red on the value tree `n2val` (NP_VERTEX_MM 0.5, the P0 value the Designer cites): there K4-B97 is clean (MEASURED).
2. **The P0F gameplan items are not applied yet.** research/sean/gameplan.md still holds the pre-P0F text at lines 155, 169, 178 and 800 (MEASURED, grep). The items in section 6 therefore supersede the matching P0F, Designer P0r and Topologist P0r items, and quote today's Old text.
3. **The guard now also judges non-literal values that are neither list nor dict** (compiled Pattern, Path). The ruling says "every module-level constant". In sketch_common, check_stack, builders and three drawing modules, 41 UPPER_CASE non-callable names hold a value outside the old immutable types: 28 lists, dicts and sets, 4 Patterns, 9 Paths. 2 of them are skipped as process counters: `builders.DRAW_LOG` and `builders.BUILD_SECONDS` (MEASURED, `probe_consts.py`).
4. **The Designer's K4-Z29 docstring correction (drop the S1 hatch claim) is outside the five items of this pass.** It is not applied (section 5).

## 1 FIX table

| Raiser | FIX | Dry run | Change | Controls | Status |
|---|---|---|---|---|---|
| SE | FIX 1 (a) constant guard, ruling A.4 (1) | Probe on the live tree (MEASURED, `probe2.txt`): clean modules give no name. sc.FIGSIZE reassigned, sc.VIEW_NORMAL item, sc.K7_TEST_FIELDS = [], sc.CHECKS item, sc.WING_VIEW_PLANE item and sc.LEADER_SHRINK_PT = 0 are each named alone, and each clears on restore. Cost 9.2 ms per guard call over seven modules (MEASURED). Bypass log over the selected and fast runs (255 controls, `instr\`): 0 bypass events, matching the 0 controls in that set that draw through draw_cache with a patched name (MEASURED). DRAW-Z clean. | `builders.patched_constants`: every UPPER_CASE value that is not a function, class or module. A literal name is compared with its literal by type and equality, list, dict and set included. Any other name is compared with the SHA-256 of its repr taken at first sight. `_PROCESS_STATE` = DRAW_LOG, BUILD_SECONDS of builders is skipped. `_IMMUTABLE` is removed. | DRAW-B5, DRAW-B6 | closed |
| Designer | P0R-1 (o2) stroke premise per real figure, ruling A.4 (2) | Live premise firings 0 before, 0 after. S3 has one stroke over both Axes (MEASURED, `dry_*.json`). | `leader_premise_issues`: strokes from every Axes of `real_figure(fig)`. One issue, from the context of the first Axes that holds a label leader. The message reads "N leader strokes in one figure (k Axes)". | K4-B98 | closed |
| Designer | P0R-2 n2 value edge, ruling A.4 (2) | none (sets no value) | none in the clause | K4-Z34 (1.05 mm), K4-B97 (0.95 mm) | closed |
| Topologist | TP1.5r-1 (o2) composited colour, ruling A.4 (3) | Live o2 13 before and 13 after, identical text; all K4 (n) to (p) firings 319 to 319 as drawn and 186 to 186 at shrink 0, identical (MEASURED, `dry_counts.txt`). The planted rows reproduce the Topologist's pixel greys: 0.2 under a hatch reads 0.20; a 0.3 veil over 0.2 reads 0.44 (pixels 0.439); a veil over the 0.9 plate reads 0.93 (pixels 0.929). | (o2) per sample: the grey is composited bottom up from paper white, the figure and Axes backgrounds and every area below the leader at its rendered fill alpha (`_paper_grey`, then g (1 - alpha) + g_a alpha). It is judged against the topmost filled area of another row that has no opaque area above it. A hatch of another row fires unless an opaque fill above it covers it. A run ends where nothing renders under an opaque fill. | K4-B99, K4-Z35, K4-B100, K4-Z36, K4-B101, K4-Z37 | closed |
| Topologist | TP1.5r-2 premise (d) rendered stroke, ruling A.4 (4) | Live premise (d) firings 0 before, 0 after (MEASURED) | `leader_piece_issue`: the alpha is the artist alpha, else the edge-colour alpha; alpha 0 is refused. Refused also: line style 'None' (matplotlib's form of 'none', ' ' and ''), and a dash pattern whose on-lengths sum to 0. `drawn_leader` returns None on refusal, so K4 judges no stroke that does not render. | K4-B102, K4-B103 (Z: K4-Z21) | closed |

Five items: 5 closed, 0 returned, 0 to Sean.

## Dry-run table

"Fires on pre-change" is the row observed in `prered\`, which holds the P0F2 pre-change code plus the new fixtures and manifest rows. "Deletion" is the row observed in `del\<name>\`. Live-record firings are the K4 (n) to (p) firings of the clause on S1 r10 (four poses), S2 r11, S3 r9 and S4 r2, every Axes, as drawn, before and after this pass (MEASURED).

| Raiser | Item | Control | Planted | Fires on pre-change | Fires on fixed code (expected verdict) | Deletion tree | Live firings before / after |
|---|---|---|---|---|---|---|---|
| SE | FIX 1 (a) | DRAW-B5 | sc.FIGSIZE (literal dict) reassigned, one view (1.0, 1.0); disk_status s4 | no ("miss") | yes, "bypass: patched sketch_common.FIGSIZE" (fires) | draw_mut: clean | n/a (0 bypass events in 255 controls after) |
| SE | FIX 1 (a) | DRAW-B6 | sc.WING_VIEW_PLANE (non-literal dict) item added after first sight | no ("miss") | yes, "bypass: patched sketch_common.WING_VIEW_PLANE" (fires) | draw_mut: clean | n/a |
| SE | FIX 1 (a) | DRAW-B3 (re-run) | sc.LEADER_SHRINK_PT = 0 | yes | yes (fires) | draw_mut: fires (immutable branch kept) | n/a |
| Designer | P0R-1 | K4-B98 | one figure, two Axes judged as two AxesFig contexts: main 0.35 grey 0.4 pt, inset black 0.8 pt | no | yes, 1 issue "plan: 2 leader strokes in one figure (2 Axes)" (fires, planted 1) | o2fig: clean | premise 0 / 0 |
| Designer | P0R-1 | K4-B86 (re-run) | one Axes, two strokes | yes | yes (fires); reason gains "(1 Axes)" | o2fig: fires | — |
| Designer | P0R-2 | K4-Z34 | another row's corner 1.05 paper mm off the leader | no | no (clean) | n2val: clean | n2 51 / 51 |
| Designer | P0R-2 | K4-B97 | the same corner 0.95 paper mm off | yes (value landed at P0F; Correction 1) | yes, "passes 0.95 mm (5.6 px) ... (K4 n2, least 1.0 mm" (fires) | n2val (0.5 mm): clean | n2 51 / 51 |
| Topologist | TP1.5r-1 | K4-B99 | 0.2 fill of pad under an unfilled `\\` hatch of screen (83 deg off) | no | yes, "over the fill of pad at grey difference 0.15" (fires) | o2comp: clean; o2mix: clean | o2 13 / 13 |
| Topologist | TP1.5r-1 | K4-Z35 | the same hatch over the 0.9 plate alone | no | no (clean) | o2comp, o2mix: clean | — |
| Topologist | TP1.5r-1 | K4-B100 | white alpha 0.3 veil over the 0.2 fill | no | yes, "over the fill of veil at grey difference 0.09" (fires) | o2mix: clean (o2comp: fires) | o2 13 / 13 |
| Topologist | TP1.5r-1 | K4-Z36 | the veil over the 0.9 plate alone | no | no (clean) | o2comp, o2mix: clean | — |
| Topologist | TP1.5r-1 | K4-B101 | `//` hatch of pad, leader 10 deg off, under the veil | no | yes, "over the hatch '//' of pad within 10.0 deg" (fires) | o2comp: clean (o2mix: fires) | o2 13 / 13 |
| Topologist | TP1.5r-1 | K4-Z37 | the same `//` hatch under an opaque 0.9 fill of lid | no | no (clean) | o2comp, o2mix: clean | — |
| Topologist | TP1.5r-2 | K4-B102 | leader colour (0.35, 0.35, 0.35, 0.0), artist alpha None | no | yes, "arrow stroke alpha 0" (fires) | dalpha: clean | premise (d) 0 / 0 |
| Topologist | TP1.5r-2 | K4-B103 | leader linestyle 'none' | no | yes, "arrow line style 'None'" (fires) | dstyle: clean | premise (d) 0 / 0 |

Deletion texts (each exact, occurring once; `deltrees2.py`):
- draw_mut: the skip line returns to the immutable-type test.
- n2val: `NP_VERTEX_MM = 1.0` becomes 0.5.
- o2fig: `real_figure(fig).axes` becomes `[ax]`.
- o2comp: the top-down walk reads only the topmost area. This branch carries the hatch through a non-opaque top and the fill attribution under an unfilled top.
- o2mix: the composite reads only the topmost area. This branch carries the veil mix.
- dalpha: the edge-colour alpha becomes 1.0.
- dstyle: the line-style test is off.

Each of B97 to B103 and DRAW-B5, B6 gives NO on at least one tree (MEASURED, `del_summary.txt`).

## 2 Controls added

Fixtures: `docs/sketches/fixtures/step15f2_fixtures.py` (new; it reuses the planted figure of `step15f_fixtures.py`). Manifest: 13 rows appended.

| ID | Planted | Reason substring | Red on pre-change | Red by deletion |
|---|---|---|---|---|
| DRAW-B5 | sc.FIGSIZE reassigned | bypass: patched sketch_common.FIGSIZE | clean ("miss") | draw_mut: clean |
| DRAW-B6 | sc.WING_VIEW_PLANE item, after first sight | bypass: patched sketch_common.WING_VIEW_PLANE | clean ("miss") | draw_mut: clean |
| K4-Z34 | corner 1.05 paper mm off the leader | — | clean (Z) | — |
| K4-B97 | corner 0.95 paper mm off the leader | plan/boss: drawn leader passes 0.95 mm; from a drawn vertex of tab; (K4 n2, least 1.0 mm | fires (value at P0F) | n2val: clean |
| K4-B98 | two Axes, two strokes, two AxesFig contexts | plan: 2 leader strokes in one figure (2 Axes); (K4 premise of (o2)) | clean | o2fig: clean |
| K4-B99 | 0.2 fill under an unfilled `\\` hatch | over the fill of pad at grey difference 0.15; (K4 o2, fill | clean | o2comp: clean |
| K4-Z35 | `\\` hatch over the 0.9 plate | — | clean (Z) | — |
| K4-B100 | white alpha 0.3 over the 0.2 fill | over the fill of veil at grey difference 0.09; (K4 o2, fill | clean | o2mix: clean |
| K4-Z36 | white alpha 0.3 over the 0.9 plate | — | clean (Z) | — |
| K4-B101 | `//` hatch under white alpha 0.3 | over the hatch '//' of pad within 10.0 deg; (K4 o2, hatch | clean | o2comp: clean |
| K4-Z37 | `//` hatch under an opaque 0.9 fill | — | clean (Z) | — |
| K4-B102 | leader edge alpha 0 | plan/label:boss: leader not one open piece: arrow stroke alpha 0 | clean | dalpha: clean |
| K4-B103 | leader linestyle 'none' | plan/label:boss: leader not one open piece: arrow line style | clean | dstyle: clean |

Manifest: 700 controls (DERIVED: Z 165, B 531, smoke 4). fast.yaml is unchanged at 100, since DRAW and K4 already have fast members. The 13 new controls take 15.7 control-seconds; the longest is DRAW-B6 at 4.2 s (MEASURED, `sel_run.json`).

## 3 Runs

Selection (Quinn's note 1), by the code this pass touched:
- `sketch_common` (K4 clauses and premise): K4-*;
- `builders.patched_constants`: DRAW-*;
- K1-*: named by the brief.

| Run | Controls | Result | Wall | Control-seconds |
|---|---|---|---|---|
| `--only "K4-*,K1-*,DRAW-*"` | 155 | Z 41/41, B 114/114 | 96.1 s | 1008.2 |
| `--controls --fast` | 100 | Z 48/48, B 48/48, smoke 4/4 | 42.6 s | 353.7 |

Both rows are MEASURED, at 12 jobs.

**Row equality** on CONTROL_EQ_FIELDS against the P0F results (`rowcmp.txt`, MEASURED):
- selected: 142 common rows, 1 differs. K4-B86's reason gains "(1 Axes)" (planned).
- fast tier: 100 common rows, 0 differ.

**Instrumented copy** (`instr\`, the live tree plus a line in `_disk_blob` that logs every bypass to a file): the same two selections, 155/155 and 100/100, with 0 bypass events. The probe confirms the log line works: `_disk_blob` with sc.FIGSIZE changed writes "probe: sketch_common.FIGSIZE" (MEASURED).

**sN runs** (scratch `srun\` with its own wip/; the live wip/ holds only the two partial results files):

| Sketch | Checks | Against the P0F srun record | Against the accepted record |
|---|---|---|---|
| s1 r10 | 19/19 pass | timestamp only | every check result equal |
| s2 r11 | 18/18 pass | timestamp only | every check result equal |
| s3 r9 | 16/16 pass | timestamp only | every check result equal |
| s4 r2 | 14/14 pass | timestamp only | every check result equal |

**`--stale`** (live): 4 records, 0 key differences. Deps: 2 differences, the S1 r10 and S3 r9 script SHA-256, which stand by orchestrator ruling. They are the same as at P0F. X1 passes on 72 shared rows (MEASURED, `stale.txt`).

**TMP:** 144 entries before the first run and 144 after the last, with identical names (MEASURED). The fixture temp folders of DRAW-B5 and B6 are removed in the fixture. The runner still reports and removes temp folders left by older controls: DRAW-B3, DRAW-B4, S3-3-Z, S3-3-B3, DEPS-Z, DEPS-B3, M1C-Z, M1C-B1, SPEC-Z, SPEC-B1, DRAW-Z, DRAW-B2 and R7-B (MEASURED; they predate this pass).

## 4 SHA-256

Before: 126 committed files under docs/sketches/ (wip/ and `__pycache__` excluded). After: 127 (MEASURED). Lists: `sha_before.txt`, `sha_after.txt`.

| File | Before | After |
|---|---|---|
| sketch_common.py | 5416b14d485b | e73c4b329b5b |
| fixtures/builders.py | 8670e0224359 | d327de314355 |
| fixtures/manifest.yaml | f416365a19f6 | 66cf9b957a66 |
| fixtures/step15f2_fixtures.py (new) | — | 9637faaa3dee |

Every other file is unchanged: accepted records and PNGs, specs, scripts, check_sketch.py, step15f_fixtures.py, fast.yaml and `fixtures/controls_results.json`. Unexpected differences: 0. Line endings stay CRLF. No `__pycache__` was written in the live tree.

## 5 Items returned or sent to Sean

1. Returned: none. To Sean: none.
2. **Carried (outside the five items):**
   - The Designer's K4-Z29 docstring correction (drop the S1 hatch claim; P0r Correction 3, section 3) goes to the next harness pass. It is text only.
   - NOTEs P0R-3 and TP1.5r-3 go to P6 and M2, per the ruling.
3. **NOTE (FIX 1 a, residual, same as the SE's P0r NOTE):** a non-literal name is judged against its repr digest at the guard's first sight in the worker. A fixture that changes such a name before that worker's first guard call, and leaves it changed, passes. Today no fixture patches a non-literal name (grep, P0r). DRAW-B6 primes the guard before it patches.
4. **NOTE (FIX 1 a, for the step-0-close run of record):** controls rows do not record DRAW_LOG, so the bypass count across the full run is measurable only with the instrumented copy. This pass measured it on the 255 selected and fast controls.

## 6 Gameplan lines to change

1. K table, K4 row (line 169), B column, the 1.5 step 0 clause text. Supersedes step1.5_engineer_step0_fixes.md item 1.
Old:
```
(n1) section views: a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 0.5 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, its own end excepted; (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, at any distance; (o) a sample of the drawn leader lies under a filled or hatched artist of another row that renders above it, or under a later Axes; (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 1.0 mm of it; thresholds in paper mm at the figure dpi, px printed (DECLARED, Designer to sign at P0D); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused);
```
New:
```
(n1) section and side views (section_yz, section_xz, side_xz, side_yz; P0D FIX N1-1, TP1.5-4): a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 1.0 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, a vertex within 0.75 mm of its own end excepted (P0D FIX N2-1); (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, the run's median distance to that edge segment 8.0 mm or less (P0D FIX N3-1); (o) a sample of the drawn leader lies, inside the artist's drawn region (clip path and Axes clip box), under an opaque fill (rendered alpha 0.75 or more) or a hatch of another row that renders above it (zorder, then child order), or under a later Axes (its background or such an artist of it) (TP1.5-2, TP1.5-3); (o2) over 2.0756 mm or more the colour under the leader merges with it: the face grey (0.299 R + 0.587 G + 0.114 B) composited in draw order from paper white, the figure and Axes backgrounds and every area below the leader at its rendered fill alpha (a hatch-only area adds alpha 0), judged against the topmost filled area of another row with no opaque area above it, lies within 0.40 of the leader stroke grey, or a hatch of another row not covered by an opaque fill above it runs within 15 deg of the leader (directions / 45, \ 135, | 90, - 0, + 0 and 90, x 45 and 135; dot hatches none) (P0D FIX O-1; P0F2 TP1.5r-1, DN35 R4); (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 0.75 mm of it (P0D FIX P-1); thresholds in paper mm at the figure dpi (150 dpi on S1 to S4, 5.906 px per mm), px printed (Designer P0D `step1.5_designer_step0_signoff.md`: n1 0.5 mm, n2 corner 30 deg, n3 5 deg, 2.0756 mm and the straight-edge rule, o step 0.25 mm, p end 0.5 mm SIGNED; N1-1, N2-1, N3-1, O-1, P-1 applied at the fix pass `step1.5_engineer_step0_fixes.md`; P0R-1, P0R-2, TP1.5r-1, TP1.5r-2 at `step1.5_engineer_step0_fixes2.md`); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused, a label: Text that is not an annotation refused, an annotation off its anchor draws its leader), its arrow one open piece with a rendered stroke (arrowstyle '-', straight or polyline, visible, line width > 0, artist alpha or else edge-colour alpha > 0, line style not 'None', a dash pattern with ink; TP1.5-1, TP1.5r-2), no fill of rendered alpha in (0.5, 0.75) above a leader (TP1.5-3), one leader stroke per real figure over every Axes of it (P0R-1) and hatch characters from the (o2) table (O-1);
```
2. K table, K4 row (line 169), B column end. Supersedes step1.5_engineer_step0_fixes.md item 2.
Old:
```
K4-B76 s4_checks_r3.json not exempt |
```
New:
```
K4-B76 s4_checks_r3.json not exempt; step 0 fix pass (`step1.5_engineer_step0_fixes.md`): K4-B77 S1 r10 load screw_a (n1 side_xz), K4-B78 planted side_yz (n1), K4-B79 S4 r2 core stop as drawn 0.56 mm (n2), K4-B80 planted Line2D corner (n2), K4-B81 planted run 7.5 mm from the edge (n3 band), K4-B82 planted end 0.5 mm from a Rectangle edge (p), K4-B83 S3 r9 compression per screw over motor23_c and pinion_c ++ (o2, 2), K4-B84 planted 0.6 face (o2 fill), K4-B85 planted // hatch 10 deg (o2 hatch), K4-B86 two leader strokes (o2 premise), K4-B87 hatch character outside the table (o2 premise), K4-B88 leader drawn '->' (premise d), K4-B89 hatch above (o), K4-B90 equal zorder drawn later (o), K4-B91 later Axes background (o), K4-B92 later Axes artist (o), K4-B93 alpha 0.95 fill (o), K4-B94 alpha 0.6 fill (o premise), K4-B95 label as ax.text (premise b), K4-B96 annotation off its anchor without an arrow (premise c); K4-B72 re-planted 4 data mm below the plate edge (inside the band); residual pass (`step1.5_engineer_step0_fixes2.md`): K4-B97 planted vertex 0.95 mm (n2 value edge, P0R-2), K4-B98 two leader strokes in two Axes of one figure (o2 premise per real figure, P0R-1), K4-B99 0.2 fill under an unfilled hatch, K4-B100 white alpha 0.3 over a 0.2 fill, K4-B101 // hatch seen through white alpha 0.3 (o2 composited colour, TP1.5r-1), K4-B102 leader edge alpha 0, K4-B103 leader linestyle none (premise d rendered stroke, TP1.5r-2) |
```
3. K table, K4 row (line 169), Z column end. Supersedes step1.5_engineer_step0_fixes.md item 3 and step1.5_designer_p0_recheck.md item 1.
Old:
```
K4-Z21 premise, K4-Z22 S4 r2 exempt |
```
New:
```
K4-Z21 premise, K4-Z22 S4 r2 exempt; step 0 fix pass: K4-Z18 re-planted (remedied carrier with core stop and washer removed, their n2 firings true at 1.0 mm; form confirmed at P0r, Designer `step1.5_designer_p0_recheck.md`; P6 routes both at 1.0 mm or more from every corner, judged on s4_checks_r3.json), K4-Z23 planted side_xz near-side leader (n1), K4-Z24 corner at the own end (n2), K4-Z25 S2 r11 drill_head in base_plate 49.2 mm (n3 band), K4-Z26 planted run 8.5 mm (n3 band edge), K4-Z27 S1 r10 load tube OD at shrink 0, keep-out 0.89 mm (p), K4-Z28 planted 0.87 tint (o2), K4-Z29 live S1 and S2 (o2; the Z of record for O-1, the routed S3 and S4 leaders judged on s3_checks_r10.json and s4_checks_r3.json), K4-Z30 equal zorder drawn earlier (o), K4-Z31 Polygon clip path away from the leader (o), K4-Z32 alpha 0.2 fill (o), K4-Z33 fill past the Axes limit over a margin leader (o, Axes clip box); residual pass (`step1.5_engineer_step0_fixes2.md`): K4-Z34 planted vertex 1.05 mm (n2 clean edge, P0R-2), K4-Z35 unfilled hatch over the 0.9 plate, K4-Z36 white alpha 0.3 over the 0.9 plate, K4-Z37 // hatch under an opaque fill (o2 composited colour, TP1.5r-1) |
```
4. Detail 1.0, `check_sketch.py` bullet (line 155), drawing cache. Supersedes step1.5_engineer_step0_fixes.md item 7.
Old:
```
a patched module bypasses it; prebuild tasks first; DRAW-Z, DRAW-B1, DRAW-B2)
```
New:
```
a patched module function or module-level constant bypasses it (every value, list, dict and set included: a literal against its source literal, any other against the SHA-256 of its repr at first sight; builders' process counters DRAW_LOG and BUILD_SECONDS excepted; orchestrator ruling A.4 (1)); prebuild tasks first; a worker finding the lock held builds at once on a failed marker; DRAW-Z, DRAW-B1 to B6)
```
5. K table control pointer (line 178), end of line. Supersedes step1.5_engineer_step0_fixes.md item 10.
Old:
```
fast tier 100 controls, 39.8 s).
```
New:
```
fast tier 100 controls, 39.8 s). The step 0 fix pass (`research/sean/cr_scratch/step1.5_engineer_step0_fixes.md`) added K4-Z23 to Z33, K4-B77 to B96, K1-Z3, K1-B5, DRAW-B3, B4, SEL-B5, B6, ACC-B3, FPR-B2, M1C-B8 to B13, re-planted K4-Z18 and K4-B72; the residual pass P0F2 (`research/sean/cr_scratch/step1.5_engineer_step0_fixes2.md`) added K4-Z34 to Z37, K4-B97 to B103, DRAW-B5, B6 (700 controls: Z 165, B 531, smoke 4; selected run K4, K1, DRAW 155/155 and fast tier 100/100, 42.6 s; full run at the step-0 close).
```
6. Open-items table, after the TP1.4 row (line 800). Supersedes step1.5_engineer_step0_fixes.md item 11, step1.5_designer_p0_recheck.md item 2 and step1.5_topologist_p0_recheck.md item 1.
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md); TP1.5r-1 to -3 (step1.5_topologist_p0_recheck.md); P0D FIX N1-1 to P-1, O-1 (step1.5_designer_step0_signoff.md); P0r FIX P0R-1, P0R-2, NOTE P0R-3 (step1.5_designer_p0_recheck.md); SE P0S-b FIX 1 to 6 (step1.5_software_engineer_step0_check.md, P0r step1.5_software_engineer_p0_recheck.md) | Closed at the step 0 fix pass (step1.5_engineer_step0_fixes.md): TP1.5-1 to -5, N1-1, N2-1, N3-1, O-1, P-1, SE FIX 1 (b) to 6; signed at P0r: Designer n1, n2, n3, o, o2 values, p, the K4-Z18 form (P6 routes core stop and washer 1.0 mm or more from every corner), K4-Z29 as the O-1 Z of record (routed S3 r10 and S4 r3 leaders judged on their records), TP1.5-8 closed ((o) is the draw-order clause); Topologist TP1.5-2, -3 (a), -3 (b) runtime form (K4-Z33), -4, -5, (o2) premise, Z and B; SE items 5, 6, 8, 9. Closed at the residual pass P0F2 under orchestrator rulings A.4 (step1.5_engineer_step0_fixes2.md): SE FIX 1 (a) guard over every module-level constant, mutable included (DRAW-B5, B6); P0R-1 (o2) stroke premise per real figure (K4-B98); P0R-2 n2 value-edge pair (K4-Z34 1.05 mm, K4-B97 0.95 mm); TP1.5r-1 (o2) judges the colour composited in draw order (K4-B99 to B101, K4-Z35 to Z37); TP1.5r-2 premise (d) refuses a stroke that does not render (K4-B102, B103); 0 live firings changed. Raisers sign from the P0F2 dry-run table; a further repeat in these classes goes to Sean. Open: K4-Z29 docstring drops the S1 hatch claim (Designer P0r Correction 3; text only). NOTEs: P0R-3 S1 capture_end guide_b 1.000 to 1.010 mm from guide_tie_a (rerouted at S1 r11; M1 reads r11); TP1.5r-3 K1 helper lint skips sequence and callee defaults (extend when S6 adds helpers); TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256; FIX 1 (a) a non-literal name patched before a worker's first guard call passes (none today); bypass count per control not in the controls rows. S6 tick admission (Topologist step 0 section 3) | raiser signatures on P0F2 before the step-0 close run of record; P0R-3, TP1.5r-3 at P6 and M2; other NOTEs at S6 spec | The Designer, The Topologist, The Software Engineer sign; The Engineer |
```
