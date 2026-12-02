## Corrections to the brief

none

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r4top\. pre_tree\ is a copy of the Engineer's p9r4\pre_tree (live tree on the pre-P9r4 sources plus step15r4_fixtures.py). py\probe.py builds S6 from a given tree with `STRUT_SPLIT` set by argument, runs HDPX, HDEP and NODE on section_full, and prints each strut's ink profile along its hidden run. Logs are in logs\. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, MPLBACKEND=Agg, python -B. No live source was edited. All of my runs exited with code 0. Two python.exe processes (PID 5116, 8268) were running after my runs and are not mine.

The `STRUT_SPLIT False` path of the live depth_split is the pre-P9r4 code line for line, apart from the flag test. The diff of p9r4\pre\sketch_common.py against live shows only the flag, `strut_hidden_style`, the `ex` node-end extension, the per-interval loop, the HDPX block, the SIDEXT block and the two k8 calls (MEASURED). So the live check run with `STRUT_SPLIT False` is the new check on the pre-change drawing.

## 1 Per finding

| Item | State | Evidence |
|---|---|---|
| TP1.5r3-1 (NOTE: the hidden-node note line is computed apart from the depth split and has no Z or B) | OPEN, NOTE, deferred by its own terms to the designed-hanger revision | s6_ring_gear.py is byte-identical to pre (diff). The r5 drawing gives one more case of the same class. `hidden_nodes` lists only bottom nodes inside the barrel silhouette. hanger_210_270's hidden interval is at its **top** node: t 0 to 0.02222, u -117.50 to -118.00, z_S 1085.34 to 1069.30, behind the ring (MEASURED, probe_split1.log). The note line does not name that node. The depth split dashes it correctly. Same class; not a class repeat, because no second finding is raised. |

Class repeats: none.

## 2 Signatures

| Rule | Signature |
|---|---|
| depth_split strut branch, `STRUT_SPLIT` (one dashed Line2D per hidden interval, from its break, opening on its gap), and the node-end clip extension `ex` | SIGNED. Sense below. |
| HDPX (p1, p2) against the HDEP convention | SIGNED. Sense below. |

**Renderer sense (live S6 r5, capture_end, section_full; MEASURED, probe_split1.log; 150 dpi, 2.4706 px/mm, strut lw 1.0).**
- hanger_90_150 hidden on t 0.96242 to 1 (break at the barrel face u 76.20, z_S 390.47, to the bottom node). The copy runs from the face to the node, `(10.0, [10.0, 3.0])`.
- hanger_210_270 hidden on t 0 to 0.02222 (top node to break u -118.00, z_S 1069.30). The copy is reversed, so it runs from the break to the node. Its direction is set by `s0, s1 = (t1, t0) if t0 <= 1e-9 < 1.0 - t1`, so each run starts at its break with a visible run.
- Ink along the centreline, 0.5 px steps from 4 px on the visible side of the break, same on both struts:
  - Solid ink ends at the break (0.0 px).
  - There is no ink from 0.5 to 5.0 px. The nominal gap is 3 pt x lw 1 = 6.25 px (DERIVED); the antialias edge takes the rest.
  - The first dash starts at 5.5 px and is about 21 px long (10 pt = 20.8 px, DERIVED).
  - The solid artist has no ink anywhere on the hidden side.
- Node ends: no solid ink from 6 px inside the node to 3.5 px past it on either hidden node.
- The clip band is `ex` = HDEP_BAND / nn in t, which is 2 mm, or 4.9 px, past the node along the axis (DERIVED). The solid's projecting cap is lw/2 = 1.04 px (DERIVED), well inside it.
- HDEP 0, NODE 0, HDPX 0.

**Pre-change sense (`STRUT_SPLIT False`, probe_split0.log, MEASURED).** HDPX fires 4 times:
- p1, 3 solid cap pixels past each hidden node: hanger_90_150 at u 69.82 to 70.23, z 363.01 to 363.41; hanger_210_270 at u -117.99 to -117.18, z 1085.51.
- p2, on each strut: the hidden run opens on ink 1.5 to 4.5 px past its break.
- The ink profiles show the node-to-node copy inking through the face with no gap.
- HDEP and NODE stay clean on that drawing. They read centreline samples against the clip regions, which were already right at r4. HDPX is the check that sees this class.

**HDPX against HDEP.**
- The hidden intervals are recomputed with the same `_depth_hidden`, `_breaks`, `_dedupe`, HDEP_STEP and dedupe epsilon as depth_split. Check and renderer therefore share one half-space test: behind the plane (x < -TOL_Z), and inside a cut polygon or inside an axisymmetric occluder's chord at a radius beyond the point.
- p1 reads only solid-style artists (SOLID_STYLES). Within the stroke half-width, it reads them from HDPX_TOL_PX inside a break, or from the full half-width past a hidden node end. That end allowance is what catches the cap.
- p2 reads every Line2D of the row, so the opening gap has to hold in the final ink.
- Artists are rendered alone with their own clip paths at the figure dpi. The check reads the saved pixel geometry, not samples.

**Pre-change red, my runs.**
- On my pre_tree copy, all 5 HDPX fixtures error (AttributeError: no `strut_px_issues`, no `HDPX_CHECK`) (MEASURED, pre_hdpx.log). The check is absent there.
- On the pre-change drawing, the probe above fires HDPX 4/4 as listed.
- Live, `--controls --jobs 8 --only "HDPX-*,HDEP-*,NODE-*"`: Z 6/6 clean; B 6/6 match (HDPX-B 1/1, HDPX-B2 1/1, HDPX-B3 2/2, HDEP-B 3/3, HDEP-B2 1/1, NODE-B 1/1); PRE-Z clean ×3; sibling_lint 0 over 8 pairs; 303.9 s, 1669.7 control-seconds (MEASURED, live_hdpx_hdep_node.log).

## 3 New findings

| Item | Class | Note |
|---|---|---|
| TP1.5r4-1 (NOTE) | renderer and check sense differ on a case not drawn | For a hidden interval with breaks at both ends (t0 > 0 and t1 < 1), `strut_hidden_style` phases the run to open on its gap at s0 only. The far break ends wherever the dash pattern falls. HDPX p2 reads both breaks (`(t0, 1.0), (t1, -1.0)`), so such a strut would fire HDPX. The fault would show, never pass silently. No strut in r5 has such an interval (both are face-to-node). Suggested for the designed-hanger revision, where a strut crossing the ring could produce one: draw an interior run as two half-runs from each break toward its middle, each opening on its gap. Nothing is asked of r5. |
| TP1.5r4-2 (NOTE) | B plant narrower than its desc | HDPX-B3 ("the r4 form") re-dashes the live copies node to node but keeps the live clip regions, which already carry `ex`. So it fires p2 only (2/2), not the two p1 cap firings of the true r4 drawing. The cap half of the renderer change is covered by HDPX-Z (with `ex` 0 it would fire p1; probe_split0.log), with no B of its own. Setting `STRUT_SPLIT False` through `_flags` in hdpx_b3 would reproduce all 4 firings (planted 4). Optional; for the Software Engineer. |

## 4 Selection

- Probe, live tree, `STRUT_SPLIT` True and False (S6 build ×2).
- step15r4 HDPX fixtures on the pre_tree copy: 5/5 error (check absent).
- `--controls --only "HDPX-*,HDEP-*,NODE-*"` live, 8 jobs: 12 controls, all matched, 303.9 s.
- No fast or full tier was run.

## Gameplan lines to change

1. Progress Log, insert after line 712.
Insert after:
```
| 1.5 | 2026-12-02 | P9r4 (Engineer, `step1.5_engineer_revision_r4.md`): Design Note 41 R1 (S6 F1): each strut hidden run drawn as its own long-dashed Line2D from the occluder face, opening on its gap; node-end cap clipped; new K8 pixel clause HDPX (no solid strut pixel on a hidden run; gap at the break), HDPX-Z, -B, -B2 (1 mm solid plant inside the barrel), -B3 (r4 form), -PRE-Z. R2 (S1 F1): `side_restack` draws the nearer of two parts in relative motion on top and dashes the hidden part (ring over the lift motors at start, extent +-165 in all four poses, was +-147.50 at start); new K8 clause SIDEXT (equal visible x extent by pose), SIDEXT-Z, -B (r13 form), -B2 (ring short at load), -PRE-Z. New checks absent on the pre-change code (9/9 error); r4 and r13 forms fire them. S6 r5 19/24 (stale certifiers), S1 r14 19/19; s1_mass_report r14 = r13 (cmp), S2 not redrawn; S2 r14, S3 r12, S4 r6 byte-identical. Re-plants FAST-B4 41 to 45, RST-B2 3 to 6; s6_verd_issues.json +4 HDPX lines. `--fast` 145.0 s, 1227.8 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r5 24/24, S1 r14 accepted. Next: Designer A sign-off (Topologist on the HDEP renderer, Software Engineer on HDPX and SIDEXT), M1 re-check S6 and S1, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | P9r4 re-check, Topologist (`step1.5_topologist_r4_signoff.md`): depth_split strut branch (`STRUT_SPLIT`, node-end clip `ex`) SIGNED; HDPX SIGNED against HDEP (same `_depth_hidden` intervals). Live S6 r5: solid ink ends at each break, gap 0.5 to 5.0 px, first dash from 5.5 px, no solid cap at hidden nodes; `STRUT_SPLIT False` (the r4 code) fires HDPX 4 (2 node caps, 2 no-gap breaks) with HDEP and NODE clean. HDPX fixtures error on the pre_tree copy (check absent); live `--only HDPX-*,HDEP-*,NODE-*` 12/12 matched, 303.9 s. TP1.5r3-1 NOTE open (210-270 top node also hidden, not in the note line). NOTEs TP1.5r4-1 (interior hidden interval would open on its gap at one break only; HDPX would fire), TP1.5r4-2 (HDPX-B3 keeps the live `ex` clip, fires p2 only). |
```
