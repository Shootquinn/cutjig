# Step 1.5 Software Engineer r2 re-check (P7r-swe)

## Corrections to the brief

1. **P9c changed six manifest rows, not seven.** Diff of `_scratch/cutjig/open15/p9c/manifest_pre.yaml` against the live `fixtures/manifest.yaml`: K8-B60, K8-B69, K4-B38, K4-B64, VERDF-B, RST-B2 (MEASURED). Gameplan Progress row 698 says "seven".
2. **No fixture or manifest row reads LABEL_FREE_VEC, LEAST_EARLY or LEAST_CAP** (grep over docs/sketches, MEASURED). Their False branches are unreached code: the scalar `white()` and the full least-score count.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p7rs\ (logs\only.log). TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1.

Selected run (`--only` POC, BUDGET, STUBE, TXA, WRAP, M1PXK, FREE, YLAB, LAT, Q-UNDER-*, Q-NEST-*, Q-OVER-B, K4-B27, B29, B36, B38, B47, B52, B64, K8-B60, B69, RST-B2, VERDF-B, ONEB-B, SUBH-B, SUBP-B, PLC-B2, SCRIPT-B; 12 jobs; MEASURED): 53 controls, Z 17/17, B 36/36, 0 mismatches, sibling_lint 0 over 1101 pairs, wall 582.8 s, 4329.7 control-seconds. No full `--controls`, no `--fast`. The --fast figures below are P9c's.

## 1 Items

| Item | State | Evidence (MEASURED unless tagged) |
|---|---|---|
| 2.1, 2.2 cost code (white_np, LEAST_EARLY, LEAST_CAP) | CLOSED | P9c --fast 177.6 s, 1352.0 control-seconds against 180 / 1400 (DECLARED, P9c logs\fast.log) |
| 2.3 DRAW-Z2 for DRAW-Z; 2.5 full_only bar | CLOSED | fast.yaml l.120, full_only CUTC to WFRAC with times |
| S4-FULL full_only_smoke | CLOSED | fast.yaml l.33 to 34 |
| Plant-only counting (POC) | CLOSED | POC-Z clean, POC-B fires 1; 10 rows carry `base:` |
| Budget lint (free clause) | CLOSED | BUDGET-Z, Z2 clean; B1 1, B2 3, B3 1, B4 10, B5 1, all match |
| STUBE | CLOSED | Z clean, B 1, PRE-Z clean |
| TXA (i4 widened) | CLOSED | Z clean, B 1, B2 1, B3 1, PRE-Z clean |
| WRAP | CLOSED | Z clean, B 1 |
| M1PXK | CLOSED | Z clean, B 1, PRE-Z clean |
| FREE | CLOSED | Z clean, B 17 (absolute: the deletion re-lays S3) |
| YLAB | CLOSED | Z clean, B 1 |
| Q-UNDER, Q-NEST | CLOSED | Q-UNDER-Z, PRE-Z clean, B 1, B2 1; Q-NEST-Z clean, B 1, B2 1; Q-OVER-B 1 |
| 10 class C re-plants | CLOSED | K4-B27 2, B29 2, B52 1, ONEB-B 1, SUBH-B 2, SUBP-B 4, PLC-B2 5, SCRIPT-B 17, BUDGET-B1 1, B2 3, all match |
| VEC-Z, LEAST-Z | **Ruled unneeded** | see section 2 |
| label_at kept with LAT-Z, B, PRE-Z | CLOSED; supersedes my 1.9 deletion | readers exist (S1, S3, S6 values); LAT-Z clean, B 1, PRE-Z clean |
| K4-B38 live-coupled tag 179.4 | CLOSED | fires 1, sibling_lint 0 |
| P9c re-plants (six rows) | CLOSED | K8-B60 1, K8-B69 1, K4-B64 1, K4-B38 1, VERDF-B 12, RST-B2 3, all match |

No item open. No class repeat on my r2 items.

## 2 VEC-Z and LEAST-Z

Ruled unneeded. Each would build S4 twice to compare a live branch with a branch nothing runs. The P9i-swe dry runs are the record of equality (55000 positions, 0 mismatches; placer records equal on S3, S4, S6). LEAST exactness also holds by the code (DERIVED, sketch_common l.1966 to 1983, l.4901 to 4907): a candidate skipped by LEAST_EARLY has score at least 1 at a later index than a held score at most 1; a capped count stops at a value at least the held least, so the argmin index and `least` do not move. No check reads the scores of non-picked candidates.

NOTE 1 (Engineer, next harness pass): delete the dead branches, `white()` with LABEL_FREE_VEC, and the LEAST_EARLY / LEAST_CAP flags with the uncapped count. Byte-identical drawings (DERIVED: every path runs with the flags True). Opens no revision.

## 3 Signatures

| Rule | Signed |
|---|---|
| Plant-only counting (POC-Z, POC-B) | SIGNED |
| Budget lint amendment (free clause; BUDGET-B4, B5) | SIGNED |
| label_at kept with LAT-Z, B, PRE-Z | SIGNED |
| M1PX-K (M1PXK-Z, B, PRE-Z) | SIGNED |
| (i4) widened (TXA-B3, PRE-Z) | SIGNED |
| STUBE, FREE, WRAP, YLAB, Q-UNDER amended, Q-NEST | SIGNED |
| fast.yaml tier and full_only_smoke | SIGNED |
| K4-B38 live-coupled plant tag 179.4 | SIGNED (P5f4 declared cost) |
| K8-B60, K8-B69 named by hidden sample count (532, 266) | SIGNED: the count scales with the planted depth (20 mm, 10 mm) |
| K4-B64 plant family, VERDF-B 12 | SIGNED |
| RST-B2 re-count 3 | NOT SIGNED: see NEW 1 |

## 4 New findings

**NEW 1 (class repeat: P5f2 FIX 5, live absolute values in B reasons).** RST-B2's added substring "hanger_210_150: 2492 sample(s) hidden drawn solid" carries a count read off the live S6 strut length and the HDEP sample step. The plant is "draw the strut in section_full"; any S6 hanger or section_full dimension edit moves 2492 and turns the control red with the plant unchanged. reason_lint does not see it (integers sit under the integer-token limit). Proposed reason: "hanger_210_150:", "hidden drawn solid" (no count; RST-B2 has no sibling on HDEP, sibling_lint 0). To the orchestrator.

**NOTE 2.** `step15r2b_fixtures.m1pxk_pre_z` makes a `mkdtemp` folder it never removes; the runner reported "temp left by M1PXK-PRE-Z: 1 entry" and removed it (MEASURED, logs\only.log). Wrap it in `TemporaryDirectory` at the next pass.

## Gameplan lines to change

1. Detail 1.5, after line 400.
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (h) Software Engineer r2 re-check (research/sean/cr_scratch/step1.5_software_engineer_r2_recheck.md): every r2 input closed; POC, budget free clause, label_at with LAT, M1PX-K, (i4) widened, STUBE, FREE, WRAP, YLAB, Q-UNDER, Q-NEST, the fast tier, K4-B38 tag 179.4 and the P9c re-plants (six rows) signed; VEC-Z and LEAST-Z ruled unneeded (dead pre-change branches to be deleted, NOTE 1). RST-B2 reason count 2492 a live value (class repeat of P5f2 FIX 5, to the orchestrator). Selected 53 controls, Z 17/17, B 36/36, sibling_lint 0.
```
2. Progress Log, line 698.
Old:
```
seven manifest re-plants after the P9b re-run
```
New:
```
six manifest re-plants after the P9b re-run
```
