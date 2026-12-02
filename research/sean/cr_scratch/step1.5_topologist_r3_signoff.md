## Corrections to the brief

none

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3top\. pre_tree\ is a copy of the Engineer's p9r3\pre_tree (live tree with the pre-change sketch_common.py). Logs are in logs\ (pre_block_b45.log, live_block_hdep.log). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, python -B. No live file was edited. Both of my runs exited (exit 1 pre, exit 0 live). One python.exe (PID 7288) was running before and after my runs and is not mine.

## 1 Per finding

| Item | State | Evidence |
|---|---|---|
| TP1.5r2-1 block premise path (first-vertex repeat) | CLOSED | Live sketch_common.block_sub_issues l.6000 to 6001: the block MPath has 5 vertices with the first repeated, `closed=True`. The CLOSEPOLY now drops only the repeated vertex, so the u0 edge is kept and containment reads the full rectangle. The pre-change line (pre_tree l.5965) had 4 vertices. Red first on my copy of pre_tree, `--only "BLOCK-B4,BLOCK-B5"`: B fired 0/2, both observed clean with 2 planted, 94.0 s at 2 jobs (MEASURED, pre_block_b45.log). Live, `--only "BLOCK-*,HDEP-*"`: BLOCK-Z clean, and BLOCK-B, B2, B3, B4 and B5 each fire 2 of 2 planted (MEASURED, live_block_hdep.log). The fixtures are the plants of my r2c file: the lug at u -112 to -95 and the interior piece at u -98 to -90, both at z 1120 to 1130. |

Class repeats: none open.

## 2 Signatures

| Rule | Signature |
|---|---|
| BLOCK (R4) admission, premise by exact overlap (TP1.5r2-1) | SIGNED. Path closure is fixed; BLOCK-B4 and BLOCK-B5 are red 0/2 on the pre-change code and 2/2 live; BLOCK-Z is clean. |
| `STRUT_HIDDEN_LS` long dash for strut hidden runs, and the hidden-node note line (S6 F5), against HDEP | SIGNED. See the HDEP sense below. |

**HDEP sense of `STRUT_HIDDEN_LS`.**
- The hidden copy is drawn with linestyle `(0, (10.0, 3.0))`. Matplotlib reports `get_linestyle()` as `'--'` for this, with dash pattern `[15.0, 4.5]` at lw 1.5 (MEASURED, matplotlib 3.11.2). The HDEP strut branch (sketch_common l.9191, l.9208) classifies a stroke as dashed by linestyle not in `("-", "solid")`, so it reads the long dash as hidden.
- No check in docs/sketches compares a linestyle to `"--"` by equality (MEASURED, grep).
- The pattern is distinct from the hidden-edge `"--"` and from the S6 CHAIN `"-."`.
- HDEP-Z and HDEP-PRE-Z are clean live. HDEP-B fires 3/3 and HDEP-B2 fires 1/1 (MEASURED, live_block_hdep.log).

**Hidden-node note line.**
- `s6_ring_gear.hidden_nodes` (l.212) prints a bottom node as hidden when |u| < `drill.tube_od` / 2. It does not use the depth x.
- This projected test equals the half-space test when the node is behind the plane (x < 0) and outside the barrel (r_node > tube_od / 2). Under those conditions the node's depth |x| exceeds the far-wall depth sqrt(R^2 - u^2).
- Both conditions hold for every strut row in section_full:
  - Struts with a front centreline (x > 0) are kept out of section_full by their `axes` lists, under R-ST.
  - hanger_90_150's bottom node is at x -121.24, u 70.00, r 140, against R 76.20 (DERIVED from `hanger.bottom_node_r` 140, roller angle 150, `drill.tube_od` 152.4). Its depth 121.24 exceeds the far-wall depth 30.10 (DERIVED).
  - The theta 270 node is at u -140.00, outside the silhouette, and gets no note line (DERIVED).
- The note agrees with the renderer for r3.

## 3 New findings

| Item | Class | Note |
|---|---|---|
| TP1.5r3-1 (NOTE) | text claim derived apart from the renderer | The hidden-node note line has no Z or B, and the depth state it states is computed separately from `_depth_hidden`. If the barrel, the node radius or a strut's `axes` changes, the note and the drawn dashed run can disagree, and no check will see it. Suggested for the designed-hanger revision: take the note from the depth split, listing a node when the strut's `_sc_depth_iv` contains t = 1, with a Z and a B. No change is asked of r3. |

## 4 Selection

- `--controls --only "BLOCK-B4,BLOCK-B5"` on the pre_tree copy: B 0/2, 94.0 s, 171.2 control-seconds.
- `--controls --only "BLOCK-*,HDEP-*"` live: Z 3/3, B 7/7, sibling_lint 0 over 22 pairs, 218.1 s at 8 jobs, 1079.3 control-seconds.
- No fast or full tier was run.

## Gameplan lines to change

1. Progress Log, insert after line 706.
Insert after:
```
| 1.5 | 2026-12-02 | Sean on the P9r3 returned findings (S1 F3, S2 F2, S2 F3): "All three to M2 NOTEs (Rec.)". Design Note 39. Next: sign-offs (Topologist, Software Engineer, Designer A, Loftsman), M1 s15r3, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | P9r3 re-check, Topologist (`step1.5_topologist_r3_signoff.md`): TP1.5r2-1 CLOSED (block MPath first vertex repeated); BLOCK-B4, B5 0/2 on the pre_tree copy, BLOCK-Z clean and B to B5 2/2 live; HDEP Z 2/2, B 2/2 live. BLOCK (R4) SIGNED. STRUT_HIDDEN_LS and the hidden-node note SIGNED against HDEP (long dash reads '--'; node x -121.24, u 70.00, behind the far wall). NOTE TP1.5r3-1: the hidden-node note has no Z or B; take it from the depth split at the designed-hanger revision. |
```
