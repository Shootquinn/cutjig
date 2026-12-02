## Corrections to the brief

1. The brief points me to my earlier review, `step1.5_designer_r3b_signoff.md`, for the findings to re-check. That file raised W1, K1, K2 and N2, and all four were closed there. The two items in this pass are Design Note 41 R1 and R2 (M1 s15r3 S6 F1 and S1 F1), together with the side_restack scope and the ring extent named in the orchestrator notes. My r3b NOTEs N3 and N4 are not touched by P9r4 and stay where they were sent (Step 4c re-base list; SUBNOTE-B3 at the next touch).
2. The Engineer's pre-change red is "9/9 error, check absent" (logs\red_pre.log). An error shows the check is new. It does not show that the B depends on the clause. I showed the B controls red by deleting the branches on a copy of the live tree (below).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r4des\ holds logs\live.log, delchk.log, delrender.log, noscope.log, noscope.diff and pairs.log, py\probe.py and pairs.py, and the crops s1_start_r14_crop.png, s1_load_r14_crop.png, s6_r5_struts.png, s6_r5_zoom0.png and s6_r4_zoom0.png. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1, MPLBACKEND=Agg and python -B. I removed the two tree copies (live, noscope) after the runs. No python process is left running (tasklist). No live file was written except this sheet. Git was not run, and no full `--controls` was run.

Runs: fixture functions of `fixtures\step15r4_fixtures.py`, called directly by py\probe.py on a copy of the live tree. Module flags were set before the first build.

| Variant | Flags | Result (MEASURED) |
|---|---|---|
| live | none | HDPX-Z pass; HDPX-B fires 1 (82 solid px, 210-270); HDPX-B2 fires 1 (12 px, 90-150); HDPX-B3 fires 2 (no gap at u 76.20 z 390.47 and u -118.00 z 1069.30); HDPX-PRE-Z pass; SIDEXT-Z pass; SIDEXT-B fires 1 (start ring -147.50 to 147.50); SIDEXT-B2 fires 1 (load ring -146.00 to 146.00); SIDEXT-PRE-Z pass |
| delchk (check branch deleted) | HDPX_CHECK False, SIDEXT_CHECK False | HDPX-B, -B2, -B3, SIDEXT-B, -B2 all clean, 0 of 1 / 1 / 2 / 1 / 1 planted (red) |
| delrender (renderer fix deleted) | STRUT_SPLIT False, SIDE_RESTACK False | HDPX-Z fires 4 (both struts: 3 solid cap px at the hidden node, ink 1.5 to 4.5 px past the break); SIDEXT-Z fires 1 (start ring -147.50 to 147.50) |
| noscope (scope filter deleted, logs\noscope.diff) | `if bool(moves) == bool(moves)` set to `if False` | SIDEXT-Z pass; hidden copies made on nut_a, nut_b, motor_shaft_a, motor_shaft_b in all four poses, liftmotor_a, _b at start |

## 1 Findings

| Finding | State | Evidence |
|---|---|---|
| Design Note 41 R1 (S6 F1): hanger_90_150 drawn solid across the outer barrel wall to its hidden node | **CLOSED** | sketch_common.depth_split l.9055 to 9061: one dashed Line2D per hidden interval, from the break, style `strut_hidden_style(True)` = offset 10 (opens on the 3 pt gap). The node-end clip quad is extended by HDEP_BAND (l.9043). On live S6, HDPX-Z is clean. With STRUT_SPLIT False it fires 4 (MEASURED, live.log, delrender.log). Pixels: wip\s6_ring_gear_r5.png differs from r4 only in bbox x 1021 to 1502, y 2016 to 3802, the two strut runs (MEASURED). In my zoom of x 1440 to 1560, y 3700 to 3820 (s6_r5_zoom0.png against s6_r4_zoom0.png), the solid run ends at the barrel face and a gap follows. Two dashes then run to the node. In r4, ink ran straight through the face. s6_checks_r5.json: K4, K5, K8 and K9 pass. S6-3 to S6-7 fail as stale certifiers, as at r4 (MEASURED). Whether the run reads as dashed inside the sleeve hatch is a visual call, and the M1 re-check makes it. |
| Design Note 41 R2 (S1 F1): stabilizer_ring short at start (+-147.50, spec r 165) | **CLOSED** | side_visible_extent of stabilizer_ring on live S1: load, start, capture_end and park are all -165.00 to 165.00 (MEASURED, live.log). With SIDE_RESTACK False, start is -147.50 to 147.50 and the other three are -165.00 to 165.00. This reproduces the M1 finding (MEASURED, delrender.log). The only splits in live S1 are liftmotor_a and _b at start (hidden copies; MEASURED, live.log). Crop of wip\s1_pose_start_r14.png (s1_start_r14_crop.png): the ring ends are drawn over the grey motor fill, and the motor edge is dashed inside the ring. In the load crop the ring and motor do not overlap. s1_checks_r14.json 19/19 (MEASURED). Depth basis: both rows are round footprints, so side_front is exact. Ring front y = -sqrt(165^2 - x^2) <= 0 over x 147.84 to 165, motor front y >= 72.80 (DERIVED from the placed footprints in pairs.log). The ring is nearer, and the order is correct. |

No finding open. No class repeats.

### New findings introduced by P9r4

None at FIX level.

**N5 (NOTE, to the Topologist as co-owner of the renderer conventions).** The side_restack scope leaves two depth inversions in place in all four S1 poses. I measured both by deleting the filter (noscope.log, pairs.log):
- nut_a / nut_b over ring. The nut fill (opaque, rank 124) is drawn over the ring outline (rank 95) at x -198.5 to -156.5, z 1735.3 to 1747.3. The nut is a round footprint at y 81.5 to 123.5, so it sits behind the near half of the ring annulus (front y about -147 at the nut centre x, DERIVED). The ring is nearer. This is a real inversion over a 12 mm band, and it has been in every S1 revision M1 passed.
- motor_shaft_a / _b over motor23_a / _b. Both rows are radial footprints, and side_front reads a non-round row as the low end of its depth band (motor23 -191.68, shaft -132.38), not as its front at x. The motor's band low end is its outer corner, so this split is probably an artefact of the approximation, not an inversion.

Neither pair changes by pose, so neither falls in the R2 class (extent by pose) or under SIDEXT. If the scope is ever widened to every pair, side_front first needs a true front at x for radial footprints, or the motor/shaft pair will be split wrongly. Not a gate for this round.

**N6 (NOTE).** The comment on the scope filter says "spec moves differs", but the code compares `bool(moves)`. In S1 every `moves` value is a boolean (all 72 rows MEASURED, True or False), and all `moves: True` rows ride one carrier, so the two forms agree today. A spec that names separate motions (two moving groups) would fall outside the filter. Compare the values themselves at the next touch.

## 2 Signatures

| Rule / item | Signature |
|---|---|
| Design Note 41 R1 as landed in S6 r5: strut hidden run per interval, opening on its gap at the face; node cap clipped | **SIGNED** (Z red with STRUT_SPLIT False, MEASURED) |
| HDPX controls (Z, B, B2, B3, PRE-Z), from the values side | **SIGNED**: B, B2 and B3 are red with HDPX_CHECK False (delchk.log). The Software Engineer signs the rule code. |
| Design Note 41 R2 as landed in S1 r14: ring on top at start, motor edge dashed behind | **SIGNED** (ring -165.00 to 165.00 in all four poses, MEASURED) |
| side_restack scope, limited to pairs in relative motion | **SIGNED**, with N5 and N6. The scope meets R2 as written. Widening it is a separate decision. |
| SIDEXT controls (Z, B, B2, PRE-Z), from the values side | **SIGNED**: B and B2 are red with SIDEXT_CHECK False (delchk.log), and Z is red with SIDE_RESTACK False (delrender.log). |

## Gameplan lines to change

1. Progress Log, insert after line 712.
Insert after:
```
| 1.5 | 2026-12-02 | P9r4 (Engineer, `step1.5_engineer_revision_r4.md`): Design Note 41 R1 (S6 F1): each strut hidden run drawn as its own long-dashed Line2D from the occluder face, opening on its gap; node-end cap clipped; new K8 pixel clause HDPX (no solid strut pixel on a hidden run; gap at the break), HDPX-Z, -B, -B2 (1 mm solid plant inside the barrel), -B3 (r4 form), -PRE-Z. R2 (S1 F1): `side_restack` draws the nearer of two parts in relative motion on top and dashes the hidden part (ring over the lift motors at start, extent +-165 in all four poses, was +-147.50 at start); new K8 clause SIDEXT (equal visible x extent by pose), SIDEXT-Z, -B (r13 form), -B2 (ring short at load), -PRE-Z. New checks absent on the pre-change code (9/9 error); r4 and r13 forms fire them. S6 r5 19/24 (stale certifiers), S1 r14 19/19; s1_mass_report r14 = r13 (cmp), S2 not redrawn; S2 r14, S3 r12, S4 r6 byte-identical. Re-plants FAST-B4 41 to 45, RST-B2 3 to 6; s6_verd_issues.json +4 HDPX lines. `--fast` 145.0 s, 1227.8 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r5 24/24, S1 r14 accepted. Next: Designer A sign-off (Topologist on the HDEP renderer, Software Engineer on HDPX and SIDEXT), M1 re-check S6 and S1, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | P9r4 Designer A re-check (`step1.5_designer_r4_signoff.md`): closed Design Note 41 R1 (S6 r5 strut hidden runs open on a gap at the face; HDPX-Z red with STRUT_SPLIT False) and R2 (S1 r14 stabilizer_ring -165 to 165 in all four poses, -147.50 at start with SIDE_RESTACK False); HDPX-B, -B2, -B3, SIDEXT-B, -B2 red with the check flags off; no class repeats, no FIX. Signed R1, R2, the side_restack scope (pairs in relative motion) and the HDPX / SIDEXT controls from the values side. NOTE N5 (Topologist): out of scope, nut_a/_b fill over the ring's near half (real, 12 mm band, every pose) and motor_shaft over motor23 (side_front band-low-end artefact for radial footprints); N6: scope filter compares bool(moves), not the values. |
```
