# Step 1.5 Software Engineer r2c sign-off (P9d)

## Corrections to the brief

none

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9gs\ (logs\only.log). TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1.

Selected run (`--only RST-*,SCORE-*`, live tree, 6 jobs; MEASURED): 5 controls, SCORE-Z clean, SCORE-B 1/1, RST-B1 2/2, RST-B2 3/3, RST-B3 4/4, 0 mismatches, sibling_lint 0 over 66 pairs, wall 263.9 s, 409.1 control-seconds. No full `--controls`, no `--fast`; the --fast figures are P9d's (178.0 s, 1368.8 control-seconds, logs\fast.log of p9d).

## 1 Findings

| Finding | State | Evidence (MEASURED unless tagged) |
|---|---|---|
| NEW 1, RST-B2 live count in the reason | CLOSED | manifest.yaml l.1070 reason: "hanger_210_150:", "hidden drawn solid"; no integer from the S6 geometry left. RST-B2 3/3 here and in P9d only_d1_rst.log |
| NOTE 1, dead VEC / LEAST branches | CLOSED | grep for LEAST_CAP, LEAST_EARLY, LABEL_FREE_VEC over docs/sketches: 0 hits outside comments; per-box `white()` gone (sketch_common l.2079 docstring records it). Scan l.1967 to 1983 keeps the early skip (best_ <= 1) and passes cap=best_. P9d byte.log: 9/9 PNGs identical at --rev 99 between tA (flags) and tB (deleted). SCORE-Z clean, SCORE-B 1/1 on the live scan |
| NOTE 2, `m1pxk_pre_z` mkdtemp | OPEN (not in P9d scope) | step15r2b_fixtures.py l.339 still `tempfile.mkdtemp(prefix="m1pxk_")`. The runner removes the folder. Next harness pass: `TemporaryDirectory`. Not a class repeat |

No class repeat.

## 2 Signatures

| Rule / item | Signed |
|---|---|
| RST-B2 reason without the count (Sean, "Drop the count") | SIGNED |
| Dead-branch deletion (LEAST_CAP, LEAST_EARLY, LABEL_FREE_VEC, white()) | SIGNED: byte identity 9/9 is the control; no Z or B owed for deleted code |

## 3 New findings

none

## Gameplan lines to change

1. Progress Log, insert after line 702.
Insert after:
```
Next: sign-offs (Topologist, Designer, Software Engineer) and P8r M1 round s15r2. |
```
New:
```
| 1.5 | 2026-12-02 | Software Engineer r2c sign-off (`step1.5_software_engineer_r2c_signoff.md`): NEW 1 (RST-B2 count) and NOTE 1 (dead VEC/LEAST branches) closed and signed; NOTE 2 (m1pxk_pre_z mkdtemp) open for the next harness pass. `--only RST-*,SCORE-*` 5 controls, 0 mismatches, sibling_lint 0. |
```
