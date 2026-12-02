# Step 1.5 Software Engineer r4 sign-off (P9r4)

## Corrections to the brief

1. The brief names "git show HEAD". Git was not run. The diff comes from the P9r4 pre-change copies (`_scratch\cutjig\open15\p9r4\pre\`) against the live tree. MEASURED: two live sources differ (sketch_common.py, s1_side_poses.py). Four fixture files differ (manifest.yaml, fast.yaml, s6_verd_issues.json, step15r4_fixtures.py new). This matches the fix-pass list.
2. My r3b review raised no FIX and no open finding. Task items 1 and 2 cover the r3b NOTEs and the P9r4 items the orchestrator assigned (HDPX, SIDEXT, re-plants, s6_verd_issues.json).
3. The p9r4 `pre_tree\fixtures\step15r4_fixtures.py` is older than the live file (HDPX-B re-planted on 210-270 after green_probe). My pre-change runs use the live fixture file.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r4swe\ (pre_tree\ = p9r4 pre_tree with the live step15r4_fixtures.py; graft_tree\ = pre_tree with the live HDPX and SIDEXT check block, sketch_common l.9325 to 9590, appended to the pre-change sketch_common; renderer untouched: no STRUT_SPLIT, no side_restack call in s1_side_poses). TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1, python -B, MPLBACKEND=Agg. Three processes started (PIDs 580, 581, 582); all exited; tasklist shows 0 python.

Runs (MEASURED):
- Pre-change sources against pre_tree: byte-equal to p9r4 pre\ (cmp, 0 differences).
- Graft, the nine fixtures on pre-change drawings (logs\graft_hdpx.log, graft_sidext.log): HDPX-Z fails 4 (90-150 and 210-270: 3 solid cap pixels each on the hidden node end; each hidden run opens on ink at its break). HDPX-B 4, -B2 4, -B3 4 fire. HDPX-PRE-Z clean. SIDEXT-Z fails 1 ("start/stabilizer_ring: visible drawn x extent -147.50 to 147.50, -165.00 to 165.00 in another pose"). SIDEXT-B 1, -B2 2 fire. SIDEXT-PRE-Z clean.
- Live, `--only 'HDPX,SIDEXT,RST-B2,FAST,S6-VERD'`, 10 jobs (logs\live_only.log): 39 controls, Z 6/6, B 33/33, 0 mismatches; sibling_lint 0 over 534 pairs; wall 313.5 s, 2889.9 control-seconds (two graft probes ran beside it). HDPX-B 1, -B2 1, -B3 2, SIDEXT-B 1, -B2 1, RST-B2 6/6, FAST-B4 45/45, 22 S6-VERD rows matched on the regenerated record.

No full `--controls`, no `--fast`, no `--stale`. The `--fast` figure (145.0 s, 0 mismatches) is the Engineer's (p9r4 logs\fast.log).

## 1 Findings

| Finding | State | Evidence (MEASURED) |
|---|---|---|
| r3b NOTE 1, fixtures calling `sc.label_rules` error on pre-P9r3b code | CLOSED (no action was asked) | Same form recurs here as "check absent"; ruled in section 3 |
| r3b NOTE 2, K4-B38 / -B52 live-coupled | CLOSED (no action was asked) | Not touched by P9r4; the full `--controls` at the run of record is the backstop |
| r3b NOTE 3, DRAW-Z2 runner temp | CLOSED (no action was asked) | Pre-existing; not touched by P9r4 |

No finding is open. No class repeat.

## 2 Rules and controls raised: signatures

| Rule / control | Signed |
|---|---|
| HDPX (p1 solid strut pixel on a hidden run, p2 opening gap at a break) in K8 on every section Axes with a strut row | SIGNED |
| HDPX-Z | SIGNED. Red on pre-change drawings through the graft (fails 4), clean live |
| HDPX-B (210-270 far 3/4 solid), HDPX-B2 (1 mm solid inside the barrel, p1 alone), HDPX-B3 (r4 form, p2) | SIGNED. Each fires live at its planted count; each is a distinct branch (B2 p1 only, B3 p2 only) |
| HDPX-PRE-Z | SIGNED. Clean on graft and live |
| SIDEXT (equal visible x extent by pose for a row with an equal projected x band) in K8 on multi-pose side views | SIGNED |
| SIDEXT-Z | SIGNED. Red on pre-change S1 through the graft (start ring -147.50 to 147.50), clean live |
| SIDEXT-B (r13 form), SIDEXT-B2 (ring to +-146 at load), SIDEXT-PRE-Z | SIGNED |
| fast.yaml full_only HDPX, SIDEXT | SIGNED. Least-time Z 104.8 s and 77.6 s alone (DECLARED, fix pass) against the 60 s bar |
| FAST-B4 41 to 45 | SIGNED. Two families, each lacking a fast Z and B: +4 (DERIVED); 45/45 live |
| RST-B2 3 to 6 | SIGNED. 6/6 live; HDPX adds 3 on the same plant (two breaks without a gap, solid pixels on the hidden run) |
| s6_verd_issues.json +4 HDPX lines | SIGNED. Diff against p9r4 pre\s6_verd_issues_live_before.json: 4 added lines, 0 removed, all HDPX on hanger_90_150 / hanger_210_270; 22 S6-VERD rows match |
| depth_split STRUT_SPLIT False path | SIGNED as the r4 form: ex 0, one node-to-node copy with STRUT_HIDDEN_LS, loop breaks after the first copy (read against pre\sketch_common). side_restack with SIDE_RESTACK False returns before any change |

## 3 Red-first ruling (orchestrator question)

The 9/9 AttributeError on pre_tree is the check being absent. It shows nothing about the rule and is not a red. The red that counts is the new check run on the pre-change drawing: the graft supplies the check, the pre-change code supplies the pixels. On that, HDPX-Z and SIDEXT-Z fail and both PRE-Zs stay clean. This is the SUBNOTE shim form (r3b Correction 2) in the reverse direction (check grafted onto old code, where SUBNOTE grafted the missing helper). The flag-off plants (HDPX-B3, SIDEXT-B) agree with the graft except in count: HDPX-B3 live fires 2 (p2 only) where the pre-change drawing fires 4 (p2 and the node-end cap, p1). The B3 plant resets the hidden copies' data and style on the live drawing and keeps the live clip quads, which carry the node-end extension (`ex = HDEP_BAND / nn`), so the cap pixels stay clipped (DERIVED from the code). The B3 reason lists only p2 and is planted 2, consistent with its plant. The p1 cap branch is shown red by the graft HDPX-Z. No action.

## 4 New findings introduced by the fix pass

| # | Finding | Class |
|---|---|---|
| NOTE 1 | side_restack is scoped to pairs in relative motion (spec `moves` differs). Unscoped, it also split nut_a/_b under stabilizer_ring and motor_shaft_a/_b under motor23_a/_b in every pose (fix-pass item 2). SIDEXT compares poses, so it cannot see an occlusion that is the same in every pose. Those pairs passed M1 at s15r3. Whether they are drawn in the right order is the Designer's call (Designer A signs the renderer). No harness action | stacking by depth, constant across poses |
| NOTE 2 | A hidden strut interval with a visible run on both sides opens on its gap at t0 only; the far break's dash phase is not set. HDPX p2 reads both breaks, so such a strut would fail K8. No drawn strut has one today (live HDPX-Z clean) | renderer covers fewer cases than the check |
| NOTE 3 | The HDPX record lines carry pixel counts and u / z ranges ("98 solid strut pixel(s)"). S6-VERD matches them as exact strings. A change of dpi, linewidth or matplotlib version moves them. Same form as the HDEP sample counts already in the record | record identity |
| NOTE 4 | fast.yaml SIDEXT entry gives no time; the fix pass gives SIDEXT-Z 77.6 s alone. Graft SIDEXT-Z took 119.5 s loaded (MEASURED) | record text |

No FIX items. HDPX and SIDEXT, their nine controls, the re-plants and the record regeneration are signed for the M1 re-check and the run of record.

## Gameplan lines to change

1. Progress Log, insert after line 712.
Insert after:
```
| 1.5 | 2026-12-02 | P9r4 (Engineer, `step1.5_engineer_revision_r4.md`): Design Note 41 R1 (S6 F1): each strut hidden run drawn as its own long-dashed Line2D from the occluder face, opening on its gap; node-end cap clipped; new K8 pixel clause HDPX (no solid strut pixel on a hidden run; gap at the break), HDPX-Z, -B, -B2 (1 mm solid plant inside the barrel), -B3 (r4 form), -PRE-Z. R2 (S1 F1): `side_restack` draws the nearer of two parts in relative motion on top and dashes the hidden part (ring over the lift motors at start, extent +-165 in all four poses, was +-147.50 at start); new K8 clause SIDEXT (equal visible x extent by pose), SIDEXT-Z, -B (r13 form), -B2 (ring short at load), -PRE-Z. New checks absent on the pre-change code (9/9 error); r4 and r13 forms fire them. S6 r5 19/24 (stale certifiers), S1 r14 19/19; s1_mass_report r14 = r13 (cmp), S2 not redrawn; S2 r14, S3 r12, S4 r6 byte-identical. Re-plants FAST-B4 41 to 45, RST-B2 3 to 6; s6_verd_issues.json +4 HDPX lines. `--fast` 145.0 s, 1227.8 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r5 24/24, S1 r14 accepted. Next: Designer A sign-off (Topologist on the HDEP renderer, Software Engineer on HDPX and SIDEXT), M1 re-check S6 and S1, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | Software Engineer r4 sign-off (`step1.5_software_engineer_r4_signoff.md`): HDPX (p1, p2) and SIDEXT signed with their nine controls; red-first by grafting the new checks onto the pre-change code (the 9/9 AttributeError is the check absent, not a red): HDPX-Z fails 4 and SIDEXT-Z fails 1 on the pre-change drawings, both PRE-Z clean. Re-plants FAST-B4 45, RST-B2 6, s6_verd_issues.json +4 HDPX lines, full_only HDPX / SIDEXT signed. Live `--only 'HDPX,SIDEXT,RST-B2,FAST,S6-VERD'` 39 controls, Z 6/6, B 33/33, sibling_lint 0. No FIX; NOTEs 4 (restack scope to moving pairs, far-break dash phase, pixel counts in the S6-VERD record, SIDEXT time missing in fast.yaml). |
```
