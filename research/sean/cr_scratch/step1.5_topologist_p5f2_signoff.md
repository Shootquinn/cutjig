## Corrections to the brief

None. Scripts and logs: D:\Unleashed Robotics\_scratch\cutjig\open15\p5gt\ (probe.py, probes.log, dup.log, dr.log, dr2.log, sel.log; dry-run copy dr\sketch_common.py). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp; new tmp*, sel_* or lock_* entries on C: 0 (MEASURED). No repo file was edited. The one repo write is the partial file from `--only`.

## 1 Findings

| Finding | Verdict | Control or measurement (MEASURED) |
|---|---|---|
| N1 reflected-frame guard | CLOSED | K5REF-Z clean; K5REF-B fires 1, "section record not reflected". Pre-change: 48 axis issues (fix pass, rfc). `REFLECTED_FRAME` is written only by `reflect_stack`, and `axes_contexts` reflects every section sub-context. |
| R1 pinion hub (hub_to unread; inner-bushing C pairs F 8.498) | OPEN, at S6 r1 (Designer), as scheduled | No change in this pass. |
| N2 section_full strut band | Superseded for this revision by the Designer's stand-in admission; reopens at the designed-hanger revision | The admission below replaces it, subject to TP-P5f2-1. |
| TP1.5c-9 (f) ticks, (g) race balls | OPEN, at S6 r1 per orchestrator note | No reader. |

## 2 New findings (introduced by this pass)

**TP-P5f2-1. The stand-in admission does not count lines. FIX.**
- The rule text (fixes2 item 3) admits *one* two-point Line2D. `stand_in_issue` tests each Line2D on its own, so any number of two-point lines under a stand-in id pass.
- Plant: a second two-point Line2D under hanger_90_30 in section_full, 60 mm off in u (probe `dup`).
  - K5 reads 0 issues.
  - S6-4, S6-7 and S6-11 pass. `_strut_issue` accepts the strut when any one line runs node to node.
  - K9 reads 0.
  - Only K8 projected_extent notices it, and only because the offset leaves the plan_poly by 47.45. A stray segment inside the extent, such as top node to mid-span, is admitted by every check.
- FIX: in `stand_in_issue`, after the two-point test, count `isinstance(b, Line2D)` over `tagged(a.axes).get(row["id"], [])`. Any count other than 1 returns the issue "stand-in {id}: {n} Line2D in Axes {aid} (the admission is one centreline)".
- Dry run (dr\sketch_common.py):
  - K5SI-Z clean.
  - K5SI-B1 fires 1, K5SI-B2 fires 6.
  - `dup` fires 2 (one issue per line). It reads 0 on live, so it is red on the current code.
- New B: K5SI-B3 = `dup` (planted 1 row).

**TP-P5f2-2. body_of entry not tied to the body. FIX.**
- `body_axes_issues` checks only that an `omit: hidden` entry with `body_of` exists. K8 then judges the entry's own theta, r, z and t box, so nothing proves the hidden box is the body.
- Plants on the S3 fixture:
  - Entry shrunk to a 1 x 1 sliver at (switch_r_in, z_min) (`ba_shrink`): K8 0, K9 0.
  - Entry moved 300 down (`ba_moved`): K8 0, K9 0.
- Either way the body is admitted as hidden on evidence about another place.
- FIX: in `body_axes_issues`, once the entry is `omit: hidden`, compare it to the row's own fields:
  - entry theta with `place.theta`;
  - entry r with `[place.r_in, place.r_out]`;
  - entry z with `[z_rule.z_min, z_rule.z_max]`;
  - entry t with `place.half_width`.
  - Compare expressions, whitespace-normalised; evaluated values within TOL_Z are also acceptable.
  - On a difference, return "{id}: body_of entry {fields} differ from the row's place / z_rule (body_axes premise: the hidden entry is the body)".
- Dry run (dr\sketch_common.py):
  - BODYAX-Z clean.
  - B1, B2 and B3 fire 1 each, so B2's K8 firing is unchanged.
  - `ba_shrink` fires K9 1 (r, z). `ba_moved` fires K9 1 (z). Both read 0 on live.
- New B: BODYAX-B4 = `ba_moved`.
- BODYAX-B2's stretched entry now also trips the new premise, and B2 still picks its K8 (h3) text. Its reason list stays as registered.

## 3 Runs

| Run | Result (MEASURED) |
|---|---|
| `--controls --only "K5SI-*,K5REF-*,BODYAX-*" --jobs 9` (live) | 9 controls: Z 3/3, B 6/6, 0 mismatches; 30.3 s. PARTIAL, not a record (sel.log) |
| Fixture functions on the dry-run copy (dr2.log) | the same 9 match; `dup`, `ba_shrink` and `ba_moved` fire |

## 4 Signatures

| Rule | Verdict | Reason |
|---|---|---|
| K5 reflected-frame guard (N1; K5REF-Z, B) | SIGNED | Z clean, B fires 1, red 48 on the pre-change code |
| Designer R1 stand-in strut admission (K5SI-Z, B1, B2) | NOT SIGNED; co-sign on landing of TP-P5f2-1 with K5SI-B3 matching, no further review | The premise checks (callout kind, Axes, a leader to a stand-in strut, two points) are sound: noncallout, noleads and nostub all fire, and node placement is held by `_strut_issue`. The one-centreline clause is unenforced. On landing, `sc.STAND_IN_R1` reads "co-signed Topologist P5f2". |
| body_axes premise as K9 checks it (BODYAX-B1, B3) | NOT SIGNED; sign on landing of TP-P5f2-2 with BODYAX-B4 matching | Only-main-Axes clause fires (probe `ba_inset`); omit not hidden fires (`ba_deferred`); body drawn in a left-out Axes fires (B3). The entry is not tied to the body footprint. |

## 5 Gameplan lines to change

1. Section "Harness checks", K5 row (line 170 as read today), fragment. Supersedes research/sean/cr_scratch/step1.5_engineer_redfirst_fixes2.md item 3.
Old:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1);
```
New:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1); 1.5 (c) R1, co-signed by the Topologist on landing of TP-P5f2-1: a strut row carrying stand_in {callout, owner, retires} admits exactly one two-point Line2D per Axes (its node-to-node centreline), premise the named row is a callout declared in that Axes leading to a stand-in strut, retired at the designed-hanger revision (Design Note 37 A12) (K5SI-Z, K5SI-B1 to B3); K5 on a section context whose record is not reflected returns one issue (Topologist 1.5 (c) N1, signed; K5REF-Z, B); a row's body_axes leave its body out of the main Axes only, with a not_drawn omit: hidden body_of entry whose theta, r, z and t equal the row's place and z_rule (Designer 1.5 (c) N1; Topologist TP-P5f2-2; BODYAX-B1, B4);
```
