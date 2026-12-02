# Step 1.5 Software Engineer r3b sign-off (P9r3b)

## Corrections to the brief

1. The brief names "git show HEAD". I did not run git. The diff comes from comparing the P9r3b pre-change copies (`_scratch\cutjig\open15\p9r3b\pre\`, `pre_tree\`) with the live tree. MEASURED: five live files differ from pre_tree outside fixtures/ (sketch_common.py, checks_s4.py, s4_spec.yaml, s6_ring_gear.py, proposed_params.yaml). Five fixture files differ (step15r2_fixtures.py, step15r2b_fixtures.py, s3_fixtures.py, manifest.yaml, fast.yaml). The fix pass lists step15r2b_fixtures.py too. Its `_rules` is the fixture file that changed for FIX 3.
2. Fix-pass Correction 1 and item 4 say SUBNOTE-B and -B2 were "observed clean" on the pre-change code. With the fixtures as they landed, every SUBNOTE row returns error on pre_tree: "AttributeError: module 'sketch_common' has no attribute 'label_rules'" (MEASURED, logs\red_pre.log). The landed fixtures call `sc.label_rules`, which the pre-change code lacks. The engineer's red_pre run used an earlier `_rules`. Red shown here with a shim (section 1).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3bswe\ (pre_tree\ = p9r3b pre_tree with the five landed fixture files overlaid; py\, logs\). TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1, python -B, MPLBACKEND=Agg. All processes ran in the foreground or exited (leak2 exited 0); none is left running.

Runs (MEASURED):
- Pre-change, `--only 'TXCL,SUBNOTE,DRAW-Z2,DRAW-Z3,DRAW-B7,SLICE,K2-B8,K2-Z2'`, 8 jobs, pre_tree (logs\red_pre.log): Z 5/9, B 4/7, 90.7 s. Red: DRAW-Z3 fires ("label rules left set: sketch_common.LABEL_WITH (1 entries; patch guard lists it); ... LABEL_POSES (1 entries; ...)"). SLICE-Z fires (kerf centre - pole 35.069, three dish pairs inverted). K2-B8 clean ("69 expr leaves agree"). SUBNOTE x4 error (Correction 2). DRAW-B7, SLICE-B, TXCL-B and TXCL-B2 fire, which is their designed form on both trees.
- Pre-change SUBNOTE with a `label_rules` shim (py\subnote_pre.py, logs\subnote_pre.log). The shim is the pre-change `set_label_rules` and does no restore. SUBNOTE-Z clean, SUBNOTE-B 0 issues, SUBNOTE-B2 0 issues: red. Live, same script (logs\subnote_live.log): Z clean, B 1, B2 1 with the manifest reasons.
- Live, `--only 'TXCL,DRAW-Z2,DRAW-Z3,DRAW-B7,SLICE,K2-B8,K2-Z2,FAST-B4,K4-B38,K4-B52,K4-Z5,K4-Z6,K4-Z7,K4-B20,K4-B21,K4-B22,K4-B25'`, 12 jobs (logs\live_only.log): 22 controls, Z 10/10, B 12/12, 0 mismatches. sibling_lint 0 over 644 pairs. Wall 86.9 s, 267.2 control-seconds. FAST-B4 41/41.
- Order dependence, one process on the live tree (py\leak2.py, logs\leak2.log, 249.8 s). Step 1: DRAW-Z2 alone, pass. Step 2: live S1, S2 and S4 script builds, then k4, k4_np, leader_drawn_issues and leader_issues on every sub-context. After each sketch both dicts are `{}`. Step 3: DRAW-Z2 pass, "disk_status script s1 miss". The P9r3 failing order (an S4 build ahead of DRAW-Z2) is now clean.

The full `--controls` and `--fast` were not run. The `--fast` figure (148.6 s, 0 mismatches, DRAW-Z2 match) comes from p9r3b logs\fast2.log.

## 1 Findings

| Finding | State | Evidence (MEASURED) |
|---|---|---|
| FIX 1, TXCL margin exemption without a control | CLOSED | `_txcl(margin=True)`: text at xytext (322, 230) ha left, vertical rail 10 px left of the text box inside the Axes. TXCL-Z2 clean. TXCL-B2 (`_inside_axes` always True) fires 1 with the i3 rule (l) reason. Same results on pre_tree and live. The plant matches my P9r3 dry run (txcl_margin). same_firing TXCL-B / -B2 declared; sibling_lint 0 |
| FIX 2, TXCL gaps bracket 12 px | CLOSED | TXCL-B 10.0 px fires 1. TXCL-Z 14.0 px clean. TXCL-PRE-Z moved to 10.0 and is clean. The engineer's value sweep (txcl_sweep.log) pins the rule to 10 to 13.5 px. My P9r3 gap sweep fired to 11.5 and was clean from 12.5 |
| FIX 3 / P9r3-1, label rules left in the worker | CLOSED | `label_rules` (sketch_common l.649 to 663) saves, sets and restores in `finally`. `_scoped_label_rules` wraps place_labels, place_plan_labels, k4, leader_issues, leader_drawn_issues and k4_np. No `set_label_rules` call remains outside `label_rules` in the code or in any fixture except the DRAW-B7 plant (grep). The patch guard unwraps the decorator (builders l.2234, `inspect.unwrap`, the existing DEPS form), so DRAW-Z2 does not list the decorated functions. DRAW-Z3 is red on pre_tree and clean live. DRAW-B7 fires 2 on both. DRAW-Z2 is order-independent (leak2) |
| P9r3-1 latent stale read (S6 rows sharing S2 label_with ids) | CLOSED | `_np_axes_judge`, called directly by step15d l.180 and step15e l.180 on S6 contexts, now reads `{}` at rest. S6 declares no label_with or label_poses (grep count 0), so `{}` is S6's own rule set |

No finding is open. No class repeat.

## 2 Rules and controls raised: signatures

| Rule / control | Signed |
|---|---|
| TXCL-Z2, TXCL-B2 (FIX 1) | SIGNED |
| TXCL-Z 14 px, TXCL-B 10 px, TXCL-PRE-Z 10 px (FIX 2) | SIGNED |
| `label_rules(spec)` and the `_scoped_label_rules` decorator on the six entry points; step15r2b `_rules` under the scope; `_PROCESS_STATE` unchanged (FIX 3, Design Note 40 R1) | SIGNED |
| DRAW-Z3 (red pre-change), DRAW-B7 | SIGNED. DRAW-B7 plants the leftover state and shows the guard reads it. DRAW-Z3 red on pre_tree is the scope's branch proof |
| DRAW-Z2 in `--fast` | SIGNED on p9r3b fast2 (match) and on leak2 (worst order, clean) |

## 3 Items outside the brief and new controls (harness form)

| Item | Ruling | Evidence (MEASURED) |
|---|---|---|
| K4-B38 re-plant (227.1 mm, load_stall_down) | SIGNED | Mismatched on the pre-P9r3b tree (p9r3b logs\pre_k4b38.log). Matches live. The `227.1: plant` tag is the live-coupled form declared at P5f4 and carries the same cost: a move of the S3 labels re-plants it |
| K4-B52 re-plant (load_stall_down) | SIGNED | as K4-B38; matches live |
| FAST-B4 planted 39 to 41 | SIGNED | live 41/41. SUBNOTE full_only meets the full_only bar: least-time Z 99.4 s (DECLARED, fast.yaml comment) |
| s3_fixtures note strip (l.745, 834, 884) | SIGNED | The strip removes `note` with `label` from sub-artist blocks on fixture drawings that draw no sub-artist lines. K4-Z5, -Z6, -Z7, -B20, -B21, -B22, -B25 match live. Same form as the label strip |
| SUBNOTE-Z, -B, -B2, -PRE-Z | SIGNED | Red on pre-change through the shim (Correction 2): B and B2 0 issues. Live: B and B2 fire 1 each, Z clean. PRE-Z is the B plant with `SUBNOTE_ON` False |
| SLICE-Z, SLICE-B | SIGNED | SLICE-Z red pre and clean live. SLICE-B (params kerf 70, pole kept) fires 4 live. Both rows are in the fast list (no build) |
| K2-B8 | SIGNED | Clean pre (red, 69 expr leaves) and fires 1 live ("value 71 .. expr drill.head_length .. 1.00 apart"). K2-Z2 clean on both |

## 4 New findings introduced by the fix pass

| # | Finding | Class |
|---|---|---|
| NOTE 1 | Every fixture that calls `sc.label_rules` (step15r2b `_rules`: LAT, LWITH, LPOSES, KEYMARK, SUBNOTE) errors on code older than P9r3b. Pre-change red runs of those rows need the shim (py\subnote_pre.py). No action: the live tree has the function | red-on-pre plumbing |
| NOTE 2 | K4-B38 and K4-B52 mismatched from P9r3 until this pass, and no touched-family selection caught them. Their reasons are tied to the longest S3 leader. The full `--controls` at the run of record is the backstop. No action | live-coupled B rows |
| NOTE 3 | "temp left by DRAW-Z2: 1 entry (removed by the runner)" prints on the live tree, as at P9r3. Pre-existing. No action | runner temp |

No FIX items. The pass is signed for the M1 round and the run of record.

## Gameplan lines to change

1. Progress Log, insert after line 708.
Insert after:
```
| 1.5 | 2026-12-02 | P9r3b (Engineer, `step1.5_engineer_revision_r3b.md`): SWE FIX 1 (TXCL-Z2, TXCL-B2 by deletion of the `_inside_axes` exemption), FIX 2 (TXCL-B 10 px, TXCL-Z 14 px; sweep pins the rule to 10 to 13.5), FIX 3 / Design Note 40 R1 (`label_rules(spec)` scopes LABEL_WITH and LABEL_POSES on place_plan_labels, place_labels, k4, k4_np, leader_drawn_issues, leader_issues; DRAW-Z3 red pre-change, DRAW-B7); Designer W1 (K4 sub note, SUBNOTE-Z, -B, -B2, -PRE-Z; red pre-change), K2 (`drill.kerf_standoff_jig` expr `drill.head_length`, K2-B8 red pre-change), K1 and LF1.5r3-1 / Design Note 40 R2 (slice_numbers back on params kerf and pole, advance text says so; SLICE-Z red pre-change, SLICE-B), N2 (S6 note names "hanger strut (stand-in) 90-150"). TP1.5r3-1 deferred. Re-planted K4-B38, K4-B52 (pre-existing since P9r3), FAST-B4 39 to 41. S4 r6 14/14 (pixels = r5), S6 r4 19/24 (stale certifiers; one note line changed); S1 r13, S2 r14, S3 r12 pixels unchanged (cmp), not redrawn. `--fast` 148.6 s, 1254.5 control-seconds, 0 mismatches; touched `--only` runs matched; scratch acceptance S6 r4 24/24. Next: sign-offs (SWE, Designer, Loftsman), run of record. |
```
New:
```
| 1.5 | 2026-12-02 | Software Engineer r3b sign-off (`step1.5_software_engineer_r3b_signoff.md`): FIX 1 (TXCL-Z2 / -B2), FIX 2 (TXCL 10 / 14 px) and FIX 3 (`label_rules` scope, DRAW-Z3 red on pre_tree, DRAW-B7; DRAW-Z2 clean after live S1, S2, S4 builds and K4 in one process) closed and signed; re-plants K4-B38, K4-B52, FAST-B4 41, s3_fixtures note strip, SUBNOTE x4 (red pre-change through a `label_rules` shim; the landed fixtures error on pre-change code), SLICE-Z / -B, K2-B8 signed. Live `--only` 22 controls, Z 10/10, B 12/12, sibling_lint 0. No FIX; NOTEs 3 (pre-change plumbing, live-coupled K4-B38 / -B52, DRAW-Z2 runner temp). |
```
