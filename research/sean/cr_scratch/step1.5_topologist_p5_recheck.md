## Corrections to the brief

1. **My TP1.5c-8 measurement was wrong.** The 63 K5 issues (50 axis-X) came from `sketch_common.k5` called unsplit on the S6 context, which carries the unreflected stack (`frame_view` None) (MEASURED, p5rt\k5a.py: unsplit k5 on s6_live reads 48 today). The harness runs `CHECKS["K5"] = per_axes(k5)`. `axes_contexts` reflects every section-view stack (`needs_split` is true for every section view), so `axis_parallel` always reads theta' = 90 - theta. The Engineer's return holds. TP1.5c-8 is withdrawn.
2. **My TP1.5c-9 (e) premise was wrong.** The fixture draws no hub rectangle. `pinion_c` and `iris_pinion_c` are each one six-vertex outline ending at the back face r 168.83 (MEASURED, p5rt\pin.py). The hub (r 168.83 to 177.33) is drawn in no form.

Scripts and logs are in D:\Unleashed Robotics\_scratch\cutjig\open15\p5rt\. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp. New tmp* entries on C: 0 (MEASURED). No repo file was edited. The only repo writes were the partial controls files written by `--only` and `--fast`.

## 1 Findings

| Finding | Verdict | Control or measurement (MEASURED unless tagged) |
|---|---|---|
| TP1.5c-1 K8 face_rises / taper on the tooth rim | CLOSED | FACE-Z clean, FACE-B fires 2/2. `face_rises_issue` reads the unique slanted edge of `tooth_rim_pieces` and returns an issue unless exactly one exists. The K8 side taper excludes rectangles; the plan taper is unchanged. |
| TP1.5c-2 S6-2 tooth piece by its toe corner | CLOSED | S6-2-Z2 (P1 draw order) clean; S6-2-Br, -Bw fire. `_tooth_face` requires an off-plane corner at gear.toe_tip_r. |
| TP1.5c-3 race contact sense, two V-flank contacts | CLOSED | GROOVE-B4 (P2), B5 (P3), B6 (P4) fire 1/1 each; GROOVE-Z, Z2, Z3 clean. |
| TP1.5c-4 groove-type premise | CLOSED | GROOVE-B7 (`open: top` raises) and B8 (V end point off the top face) fire. `groove_seat_side` and `groove_section_polys` both read `open`. |
| TP1.5c-5 pinion spin | CLOSED | RPT s6_spin on s6_live: "drill set dz +28.00, w_p / w_g -6.00; iris set dz -28.00, w_p / w_g +6.00". The S6-11 rule text carries it. |
| TP1.5c-6 face load sense | CLOSED | S6-4-B5 (P6) and S6-5-B8 (P5) fire; LINT-B7 (face link without `upper`) fires. `face_issue(upper=...)` filters the order to the named upper row. |
| TP1.5c-7 cap hangs on the bolts | CLOSED (Topologist); link text to The Systems Engineer | LINT-B6 fires on the old face link; S6-4-Z clean, 41 links. |
| TP1.5c-8 K5 parallel test | CLOSED, withdrawn (Correction 1) | Dry-run table below. |
| TP1.5c-9 (a) pitch, (b) pin, (c) groove pieces, (d) gear section rectangles | CLOSED | K5ADM-Z clean; K5ADM-B1 (2), B2 (1), B3 (2) and GROOVE-B2 fire. Per-Axes K5 on s6_live: Axes `section` 0 issues, `inset_plan` 0. |
| TP1.5c-9 (e) pinion outline | CLOSED as landed, with residual R1 | K5ADM-B4 fires (1). Residual R1 below. |
| TP1.5c-9 (f) section ticks, (g) race balls without a body | OPEN, at S6 r1 per orchestrator note | No reader. The race body rectangle is still drawn. |

**TP1.5c-8 dry-run table** (p5rt\k5b.py, s6_live, live code):

| Path | Current test (reflected-frame \|sin t'\| > \|cos t'\|) | TP1.5c-8 rule applied |
|---|---|---|
| `CHECKS["K5"]` (per_axes, harness path) | fail 6 (section_full struts only; section 0) | fail 58 |
| `k5` unsplit (unreflected stack) | fail 48 (my 1.5 (c) source) | 0 |

Sign table, `axis_parallel` on `reflect_record` output against the truth |cos theta| > |sin theta| for normal X. Radial X and tangential Y agree at theta 0, 30, 90, 150, 210, 270 and 330 (7/7 each). The current test is the half-space form for n = X once the record is reflected. I sign it.

**Residual R1 on TP1.5c-9 (e)** (the hub is not drawn; spec text against the admitted form):
- `_pinion_outline` reads `vertices.toe_tip`, `heel_tip` and `back_face`. It never reads `vertices.hub_to` (177.33).
- The admitted outline ends at r 168.83. Both bushings start at r 177.33 (MEASURED).
- K7 reads the declared C pairs drill_bush_in_c|pinion_c and iris_bush_in_c|iris_pinion_c as state F at distance 8.498. These are the thrust faces, and K7 fails on S6 today (226 issues on the fixture).
- The pinion_c shape text still says "four-vertex trapezoid ... hub to r 177.33". It disagrees with the six-vertex vertices form.
- The bevel pinion's axial thrust points away from its cone apex, radially outward, onto that flange through the hub. The load path for that thrust is therefore undrawn.
- **Owner and fix.** The Designer, at S6 r1:
  - The vertices block gains a hub half-height, the outline continues to `hub_to`, and the admission reads it.
  - Or the shape text and the C pair are restated without a hub.
- The admission's premise check (equality to the spec vertices) is sound as written, so (e) is signed.

## 2 Notes

- **N1 (reflected-frame guard; class of Correction 1, not introduced by the fix pass).**
  - `axis_parallel` assumes a reflected record but does not check it. Any direct `k5` call on a section context (`run.unsplit`, a fixture calling `sc.k5`) gets the wrong normal: 48 false issues on s6_live.
  - The marker exists. `reflect_stack` sets `stack["frame_view"]` = "section_yz (reflected: x' = y, y' = x)" on the `section` and `section_full` sub-contexts, and the unsplit context has None (MEASURED, p5rt\guard.py).
  - **Proposed.** `k5` in a SECTION_VIEW with no reflected `frame_view` returns the single issue "section record not reflected (per_axes)".
    - Z: `CHECKS["K5"]` on s6_live is unchanged.
    - B: unsplit `k5` on s6_live gives 1 issue instead of 48.
  - For the orchestrator. No gate.
- **N2 (section_full struts, fix-pass section 5 item 8).**
  - TP1.1-9 stands: a strut is a solid with area, and a Line2D draws none.
  - The K7 N1 strips already model each strut as a band of half_width strut_od / 2.
  - **Ruling proposed.**
    - The spec projection for the hanger rows in section_full becomes a four-vertex band of that half-width.
    - The checks_s6 strut reader reads the band's centreline (the midpoints of its two short edges).
    - With that, K5's 6 section_full issues (MEASURED) close with no admission.
  - The spec change belongs to The Designer.

## 3 Runs

| Run | Selection | Result (MEASURED) |
|---|---|---|
| Touched families | `--controls --only "FACE-*,S6-2-*,GROOVE-*,S6-4-*,S6-5-*,S6-11-*,LINT-*,K5ADM-*,K5-*,S6-VERD*" --jobs 12` | 143 controls: Z clean 21/21, B fired 122/122, 0 mismatches; 93.6 s wall; 786.3 control-seconds (p5rt\sel.log). PARTIAL, not a record |
| Fast tier | `--controls --fast --jobs 12` | 138 controls: Z 66/66, B 67/67, smoke 5/5; 64.1 s (p5rt\fast.log). PARTIAL, not a record |

## 4 Signatures

| Rule | Verdict | Reason |
|---|---|---|
| S6-2 sense branch and K8 face_rises / taper on bevel rims | SIGNED | TP1.5c-1, -2 closed |
| Race contact sense and the race-groove section-piece type | SIGNED | TP1.5c-3, -4 closed |
| Pinion spin (RPT s6_spin) | SIGNED | TP1.5c-5 closed |
| Chain evaluator face links and chain order (S6-3 to S6-7, S6-9) | SIGNED | TP1.5c-6, -7 closed; the -7 link text awaits The Systems Engineer |
| K5 projection in section_yz (`axis_parallel`, reflected frame) | SIGNED | TP1.5c-8 withdrawn; 7/7 sign table; N1 guard proposed |
| K5 admissions (a) to (e) | SIGNED | (e) with residual R1 to The Designer at S6 r1 |
| K5 admissions (f) ticks, (g) race balls | NOT SIGNED | Not landed; S6 r1 |

## 5 Gameplan lines to change

1. Detail 1.5, insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set" (line 376 as read today). Supersedes research/sean/cr_scratch/step1.5_topologist_redfirst_check.md item 1 (its TP1.5c-8 clause is withdrawn). Apply in the order that file's item 1 named.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) Topologist check (research/sean/cr_scratch/step1.5_topologist_redfirst_check.md) and re-check (step1.5_topologist_p5_recheck.md): TP1.5c-1 to -7 and -9 (a) to (e) closed and signed (K8 tooth-rim face_rises / taper; S6-2 toe-corner tooth piece; race contact sense and groove-type premise; RPT s6_spin drill -6, iris +6; face links name `upper`; weight cap on the 12 x M6, link text to The Systems Engineer; K5 admissions pitch, pin, groove pieces, gear section rectangles, pinion vertices outline). TP1.5c-8 withdrawn: K5 runs per Axes on the reflected record, the present test is |a . n| > |a x n| for n = X (7/7 sign table); a reflected-frame guard on unsplit k5 proposed (NOTE N1). Residual R1 to The Designer at S6 r1: the pinion hub (r 168.83 to 177.33, vertices.hub_to unread) is not drawn and the declared C thrust-face pairs with the inner bushings read F 8.498. TP1.5c-9 (f) ticks and (g) race balls at S6 r1. section_full struts: band of half_width strut_od / 2 in place of Line2D (NOTE N2, Designer).
```
