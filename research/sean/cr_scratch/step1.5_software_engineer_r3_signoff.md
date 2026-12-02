# Step 1.5 Software Engineer r3 sign-off (P9r3)

## Corrections to the brief

1. The brief asks me to review "the live diff of commit 925823d: git show 925823d", and its CONTEXT says "Do not run git". I did not run git. The diff here comes from comparing the P9r3 pre-change copies (`_scratch\cutjig\open15\p9r3\pre\`) with the live tree (MEASURED, diff). The files that differ are the ones the fix pass lists in its "Live files changed" line.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3swe\ (py\, logs\). TMP and TEMP were on D:, PYTHONDONTWRITEBYTECODE=1, python -B. No process was left running.

Selected run (`--only 'TXCL,M1PXK-*,DRAW-*'`, live tree, 6 jobs; MEASURED, logs\only.log): 14 controls. Z 6/6 clean, B 8/8 fired, 0 mismatches. sibling_lint 0 over 30 pairs. Wall 63.5 s, 112.4 control-seconds. I did not run the full `--controls` or `--fast`. The --fast figures are from P9r3 (logs\fast2.log of p9r3: 173.3 s, 1353.9 control-seconds, 1 mismatch DRAW-Z2).

## 1 Items

| Item | State | Evidence (MEASURED unless tagged) |
|---|---|---|
| NOTE 2, `m1pxk_pre_z` temp root | CLOSED | step15r2b_fixtures l.341 uses `tempfile.TemporaryDirectory(prefix="m1pxk_", dir=root)`. M1PXK-Z, -B and -PRE-Z match. The runner reports no temp left by M1PXK (logs\only.log) |
| TXCL rule (K4 i3 rule (l), 12 px; `LABEL_FREE_PAD_PX` 3 to 12) | landed, signed with FIX 1 and FIX 2 | sketch_common l.5464 to 5494. TXCL-Z clean, TXCL-B 1/1, TXCL-PRE-Z clean. In TXCL-PRE-Z, `TEXT_LABEL_CLEAR_PX` 0 removes the new clause, which is the pre-change K4 (i3) (diff against pre\sketch_common.py: the clause and `_inside_axes` are the only K4 additions). Gap sweep on the TXCL plant (logs\txcl_gap.log): fires at 6, 10 and 11.5 px; clean at 12.5, 14 and 20 px |
| Seven re-planted rows and s6_verd_issues.json | CLOSED | Diff against pre\fixtures: BUDGET-B2 3 to 4, BUDGET-B3 1 to 2, ONEB-B 1 to 5, FREE-B 17 to 13 (reason core_750 to hold_callout), STUB-B 3 to 2, STUB-B2 3 to 2 (reason back_cap to hanger_90_150). s6_verd_issues.json adds one line, "[section] capture_end/iris_coupling_c: no annotation label:iris_coupling_c", which matches the new key mark 3 on a fixture drawing that places no labels. All rows match in p9r3 logs\only_rerun.log (40/40) |
| P9r3-1, DRAW-Z2 order dependence | OPEN: FIX 3. Class repeat of SWE NEW 2 (K7 `GROOVE_ROWS` process state) | Reproduced in one process (logs\leak.log, 27.2 s). (1) DRAW-Z2 run alone is clean. (2) After `sc.set_label_rules(s4_spec)`, which is the state that `place_plan_labels` and `k4` leave after an S4 build, DRAW-Z2 fires: "disk_status script s1: bypass: patched sketch_common.LABEL_POSES, sketch_common.LABEL_WITH". (3) After both dicts are cleared, it is clean again |

### P9r3-1: cause and why the proposed exemption is rejected

The source assigns the literals `LABEL_WITH = {}` and `LABEL_POSES = {}` (sketch_common l.623 and 624), so the guard compares their current values with `{}` (builders.patched_constants, through `_source_consts`). `set_label_rules` fills both dicts from the current spec and nothing empties them afterwards. Every later `draw_cache` call in that worker then reads them as patched and skips the disk cache.

The cost is not only the DRAW-Z2 mismatch: in both `--fast` and `--controls`, every build later in that worker misses the disk cache. That cost was not measured; the runner does not log DRAW_LOG.

Several readers of the dicts never set them, so they see whatever rules the last spec in the worker left:
- `place_labels`, used by the builders.py l.139 and l.1040 fixture drawings
- `leader_issues`, called directly by step15e `_cross_issues`
- `_np_axes_judge`, called directly by step15e `call_issues` and step15d l.180
- step15r2b l.85, which calls `set_label_rules` and leaves the dicts set

S6 has rows `frame_upper_b` and `descent_stop`, the same ids as the S2 label_with rows (s6_spec l.2172 and 2539). After an S2 build, the S6 fixture judges therefore look up S2's label_with entries for those two rows. The named rows tie_post_b and descent_stop_post do not occur in S6, so no wrong verdict was measured. The stale read is latent.

Adding the two names to `_PROCESS_STATE`, as P9r3 proposed, would keep that stale read. It would also let a drawing built under another spec's label rules into the disk cache under a key that does not include those rules.

Class scope: I searched the drawing modules for other module-level containers that change at run time. Only `LABEL_WITH` and `LABEL_POSES` stay changed after a call. `s6_ring_gear.BEYOND` is cleared in the function that fills it. `HUB_LINT_TRACE` is None unless a fixture sets it.

## 2 FIX items

| # | FIX | Dry run (MEASURED) |
|---|---|---|
| 1 | **TXCL margin branch without a control.** `_inside_axes` exempts labels in a margin column, and no Z or B covers that exemption. Add TXCL-Z2: the TXCL plant with the label at `xytext (322, 230)`, `ha="left"` (outside xlim -20 to 320), and a vertical rail 10 px left of the text box inside the Axes; expected clean. Add TXCL-B2 by deletion: the same plant with `sc._inside_axes` set to always True; expected to fire once with the reason "plan/boss: a drawn line of rail lies within 12 px of the label text (i3, rule (l) text clearance)". Add both to manifest.yaml; fast.yaml optional | py\txcl_margin.py, logs\txcl_margin.log. Text x0 1353.0, Axes x1 1346.2, `_inside_axes` False. Live: 0 issues. Branch deleted: 1 issue, the reason above |
| 2 | **TXCL-Z and TXCL-B do not pin the 12 px value.** The current gaps, 20 px clean and 6 px fires, would also pass with any rule value from 7 to 19 px. Set the TXCL-B gap to 10.0, the S3 F4 measured case. Set the TXCL-Z gap to 14.0. Docstrings change to match | logs\txcl_gap.log: 10.0 fires 1, 14.0 clean |
| 3 | **P9r3-1, scope the label rules.** In sketch_common, add a context manager `label_rules(spec)`. It saves copies of `LABEL_WITH` and `LABEL_POSES`, fills them with `set_label_rules(spec)`, and in `finally` restores the saved contents. Restore, not clear, because `k4` calls `leader_issues` while its own rules are in force. Wrap the bodies of `place_plan_labels`, `k4`, `k4_np` and `leader_drawn_issues` in `with label_rules(ctx.spec):`, and the bodies of `place_labels(ax, spec, ...)` and `leader_issues(ctx)` in the same form. step15r2b l.85 uses the wrapper. `_PROCESS_STATE` stays unchanged. Controls: **DRAW-Z3** runs `k4` on the S1, S2 and S4 record contexts (the specs with label_with or label_poses), then reads `patched_callables((sc, check_stack))`; expected: neither name listed, both dicts `{}`. **DRAW-B7** (red on the pre-change code) runs the same with `set_label_rules(s4_spec)` called outside the wrapper; expected to fire with reason "sketch_common.LABEL_WITH". DRAW-Z2 is then order-independent. The run of record needs `--fast` and `--controls` clean, so this lands before that run | logs\leak.log: case (2) fires on the current code (B form); clearing the dicts gives clean (case 3, the state the wrapper restores to) |

## 3 Signatures

| Rule / item | Signed |
|---|---|
| TXCL, K4 (i3) rule (l) 12 px for label texts inside an Axes, with white-space pad 12 | SIGNED on condition that FIX 1 and FIX 2 land. The rule and its PRE-Z are sound. The margin exemption needs its own Z and B (FIX 1), and the B and Z gaps need to bracket 12 (FIX 2) |
| Control record updates (6 manifest rows, s6_verd_issues.json) | SIGNED. Each changed count traces to a drawing change named in the row's desc |
| m1pxk_pre_z TemporaryDirectory | SIGNED |
| P9r3-1 exemption of LABEL_WITH and LABEL_POSES in `_PROCESS_STATE` | NOT SIGNED. It hides the stale read; FIX 3 replaces it |

## 4 New findings introduced by the fix pass

| # | Finding | Class |
|---|---|---|
| NOTE 1 | STUB-B no longer moves the callout_iris stub off its ink: the cap underside runs along u, so a 10 mm shift in u stays on it (planted 3 to 2). The stub_at premise branch is still covered by hanger_90_150 and drill_tube. No action | coverage note |
| — | FIX 1 above: the `_inside_axes` branch arrived with TXCL in this fix pass | branch without a control |

## Gameplan lines to change

1. Progress Log, insert after line 706.
Insert after:
```
| 1.5 | 2026-12-02 | Sean on the P9r3 returned findings (S1 F3, S2 F2, S2 F3): "All three to M2 NOTEs (Rec.)". Design Note 39. Next: sign-offs (Topologist, Software Engineer, Designer A, Loftsman), M1 s15r3, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | Software Engineer r3 sign-off (`step1.5_software_engineer_r3_signoff.md`): m1pxk temp root closed and signed; 6 re-planted rows and s6_verd_issues.json signed; TXCL signed on FIX 1 (TXCL-Z2 / -B2 for the `_inside_axes` margin exemption, dry run 0 live / 1 deleted) and FIX 2 (TXCL-B 10 px, TXCL-Z 14 px; sweep fires to 11.5, clean from 12.5). P9r3-1 reproduced (DRAW-Z2 fires after S4 label rules in the worker); `_PROCESS_STATE` exemption not signed; FIX 3: `label_rules(spec)` context manager restores LABEL_WITH and LABEL_POSES at every entry point, DRAW-Z3 / DRAW-B7; class repeat of SWE NEW 2 (K7 process state) to the orchestrator. `--only TXCL,M1PXK-*,DRAW-*` 14/14, sibling_lint 0. |
```
