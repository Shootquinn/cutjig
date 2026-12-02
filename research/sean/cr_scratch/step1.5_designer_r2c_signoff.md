## Corrections to the brief

none. Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9gd\ (crops s6_note.png, s2_note.png, s2_lobe90.png, s2_lobe210.png, s2_lobe330.png; only_keymark.log). TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, python -B. No live file written by this spawn except this sheet (the `--only` runner writes its PARTIAL results where it always does).

## 1 Findings

| Finding | State | Evidence |
|---|---|---|
| FIX D1 (S6 key-mark line read as "Not drawn") | **CLOSED** | wip/s6_ring_gear_r2.png (10:48:51, MEASURED) crop s6_note.png: "1: drill pinion 16 T, axis above ring top 44.0" on its own line between the hatch / outline legend and "Not drawn:". s6_ring_gear.py l.406 as patched. `--only "KEYMARK-*"` (only_keymark.log, PARTIAL, MEASURED): KEYMARK-Z clean, B 1/1, B2 2/2, PRE-Z clean; 4/4 match, sibling_lint 0 over 2 pairs, 92.4 s at 8 jobs. |
| D2 (wip PNGs stale against the records) | **CLOSED** | Last live source edit sketch_common.py 2026-12-02 10:42:11 (MEASURED); every r2 PNG later: S4 10:47:12 / 10:47:21, S1 10:48:21 to 10:48:32, S6 10:48:51, S2 10:50:16, S3 10:50:31 (MEASURED). No spec or overlay edit after 2026-12-01 12:58. |
| S2 F3 dashed union outline of ring and lobes | **CLOSED by withdrawal** | The P9d Correction 1 geometry holds: lobe chord at r 230 meets the base circle at its midpoint only, corners r 233.45, sliver 3.50 mm deep (DERIVED). An outline of one body drawn over pieces that are not one body would draw geometry the params do not have. Note line now ends "lobes to r 262 under the support boxes" (crop s2_note.png, MEASURED). The note no longer reads ahead of the drawing. |
| P9d-1 (lobe r_in 230 against <= 226.50 for one body) | **Ruled: S2 r13 stands, no value change in this batch; NOTE N-P9d-1 to Step 4 params** | See section 3. |

No class repeats.

## 2 Signatures

| Rule / item | Signature |
|---|---|
| key mark (R3), with the D1 placement | **SIGNED** (placement closed; KEYMARK-Z, B, B2, PRE-Z as above) |
| S2 ring note clause removal | **SIGNED** |

The other rules of the r2 re-check (label_with, label_poses, block sub-artist, detail T, label_at with LAT) stand as signed there; P9d did not touch their code paths except BLOCK, which is the Topologist's to sign.

## 3 Ruling on P9d-1

The defect is at the params level: `ring_lobe_*` rows place the lobe at `r_in: ring.r_base` with footprint radial, a straight chord tangent to the base circle, and declare `neighbours: ring, class C, g_min 0, kind one_body`. The C check reads plan distance, which is 0 at the tangent point, so the one_body premise passes on a single line of contact through the plate thickness (DERIVED). A modeller extruding these params at Step 4 gets a lobe joined to the ring along one line, plus two 3.50 mm notches per lobe: a functional part (it carries the support box and the hanger top node) described by a non-representative footprint.

It does not reach the S2 pixels. Plan scale 1.85 px/mm (MEASURED from the x ticks -300 / +300 on s2_plan_r13.png); the sliver is at most 6.5 px deep over 148 px of chord (DERIVED), in the unfilled band outside the pale fill, under the dashed support-box and hidden lobe lines (crops s2_lobe210.png, s2_lobe330.png; at theta 90 under the operator sector fill, s2_lobe90.png). No reader sees a gap. A value change now edits the overlay and four accepted-path specs (S1, S2, S3, S6 rows read `ring.r_base` as the lobe r_in), opens four revisions and re-runs M1 before M2 for a feature no drawing shows.

Ruling: S2 r13 stands as drawn. **NOTE N-P9d-1** (Step 4 params, with the A3 key moves): add `ring.lobe_r_in`, value 220 (ASSUMED; corners at r 223.61, 6.39 inside the base circle, DERIVED), the lobe body defined as ring disc union lobe rectangle; S1, S2, S3, S6 rows switch `r_in` to the new key at the first revision after Step 4 opens. Not a FIX, so no dry run.

## 4 Observation (pre-existing, not raised)

The S6 "Not drawn:" list ends "Hanger: six-strut stand-in (The Designer); struts behind the plane drawn as node-to-node centrelines." Both lines describe drawn content inside the not-drawn list (crop s6_note.png). Present before P9d; outside rule 3 of this re-check. For the orchestrator to route to P8r or the next pass.

## Gameplan lines to change

1. Progress Log, insert after line 702.
Insert after:
```
| 1.5 | 2026-12-02 | P9d (Engineer) (`step1.5_engineer_revision_r2c.md`): TP1.5r2-1 exact block test, BLOCK-B3 (0/2 on the old grid, 2/2 live); D1 key-mark note entry; RST-B2 count dropped; dead VEC/LEAST branches deleted (PNGs byte-identical); S2 ring dashed outline not drawn and the note claim removed (finding P9d-1 to the Designer: one body needs lobe r_in <= 226.50). Redrawn to wip 10:47 to 10:56: S1 r12 19/19, S2 r13 18/18, S3 r11 16/16, S4 r4 14/14, S6 r2 19/24 (stale certifiers). `--only` touched families 0 mismatches; `--fast` 178.0 s, 1368.8 control-seconds. Scratch acceptance: S6 r2 24/24, S3-3 39. Next: sign-offs (Topologist, Designer, Software Engineer) and P8r M1 round s15r2. |
```
New:
```
| 1.5 | 2026-12-02 | P9gd (Designer A re-check, `step1.5_designer_r2c_signoff.md`): D1 closed (S6 key-mark line on its own above "Not drawn:"; KEYMARK `--only` 4/4); D2 closed (all r2 PNGs after the 10:42:11 code edit); S2 F3 outline withdrawn, note clause removal signed; P9d-1 ruled: S2 r13 stands (sliver <= 6.5 px, not visible), NOTE N-P9d-1 to Step 4 params (`ring.lobe_r_in` 220 ASSUMED, lobe one body with the ring disc). Observation: S6 "Not drawn" list ends with two drawn-content lines (hanger stand-in, centrelines), pre-existing. |
```
