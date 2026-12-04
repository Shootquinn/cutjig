## Corrections to the brief

none. One correction to my own R4 re-check: I wrote that PLANCVX-PRE-Z "can sit in --fast". That conflicts with my own fast rule (one least-time Z and one least-time B per family), and PLANCVX-Z and PLANCVX-B already fill those slots. The Engineer's Correction 3 is right, and fast.yaml stays as it is.

Runs were made on my own scratch copy of docs/sketches (wip, PNGs and __pycache__ excluded; diff -rq against live showed it the same), params.yaml and ASSEMBLY.md, at D:/Unleashed Robotics/_scratch/cutjig/open2/r5r_swe/sk/. Logs: r5r_swe/logs/. Scripts: r5r_swe/scripts/ (mutate.py, runs.sh). Each mutant was restored and checked byte-equal to live with filecmp, and each red_*.log says "equal to live" at its end. TMP held 2 entries before the runs and 2 after (MEASURED). The partial controls JSON is in the scratch wip. Every value below is MEASURED unless it is tagged otherwise.

## 1 Item status

| Item | Status | Control or measurement |
|---|---|---|
| NEW 2: PLANCVX-B through K2 | **CLOSED** | step2r4_fixtures.py `_plancvx_k2` runs sc.CHECKS["K2"] on the S6 spec with the filed L. It keeps the PLANCVX issues. `_full_issues` swaps sc._summ for an untruncated join; k2 calls the module global `_summ` at l.3475, so the swap takes effect. Live: fires 1, planted 1, match. **Red:** with the K2 call (sketch_common l.3471) replaced by `pass`, PLANCVX-B is "observed clean (0, planted 1) match NO" and PLANCVX-Z is still clean (red_nocall_k2.log). |
| NEW 2: SIDEHID-B through K8 | **CLOSED** | `_sidehid_k8` draws S1 at load with SIDE_HIDDEN False, and passes script_paths [s1_side_poses.py] so the gate's on side is exercised. It goes through sc.CHECKS["K8"]. Live: fires 22, planted 22, match. **Red:** with only the K8 call (l.8578) replaced, SIDEHID-B is "observed clean (0, planted 22) match NO" (red_nocall_k8.log). Each B is red against its own call site. |
| NEW 2: PLANCVX-PRE-Z, SIDEHID-PRE-Z | **CLOSED** | manifest l.1322 and l.1323. Each runs the B plant through K2 or K8 with the flag False. Live: clean, match. This is the PRE-Z form: on the B plant the pre-R4 code is silent, so each B is red by behaviour on the pre-change code. **Red:** with the flag guards removed (l.3429, l.9930; grep shows these lines are the flags' only readers), both PRE-Z are "observed fires, match NO" (red_noflag.log). |
| NEW 3: S6-14-B16 | **CLOSED** | manifest l.1312, fixture `s6_14_lug_past_tip`. The plant is the lug drawn at the key expression + 5, on live keys. Live: fires 1, planted 1, match. **Red:** with the old read restored (checks_s6 l.1328 `lug_out = s_out`), B16 is "observed clean (0, planted 1) match NO" and the other 15 S6-14 Bs and both Zs still match (red_oldtip.log). |
| S6-14-B8 reason edit | **CLOSED** | The reason now reads "want park_pin.switch_withdrawn_clear 40", the plant value. B16 fires "...clear 10", so B8's substrings are no longer all contained in B16's firing. Live: B8 match. sibling_lint 0 over 244 pairs in my run, and 0 over 240 pairs in the oldtip run. The integer is outside reason_lint, which is the declared limit that stands. |
| BUDGET-B4 re-base | **CLOSED** | manifest l.1225: planted 3, with the three named label reasons. This follows Design Note 49 (b): no label_at change, so the R3 dependency is ruled and the re-base to live is the right move. Live: fires 3, planted 3, match. **Red:** the fixture body with the plant removed (BUDGET_FREE True) gives 0 issues (the Engineer's budget_unplanted.log; the script reads the live S1 spec and script, not literals). |

## 2 Runs

| Run | Result | Wall |
|---|---|---|
| `--controls --only 'PLANCVX-*,SIDEHID-*,S6-14-*,BUDGET-B4'` (live.log) | 25 controls: Z 6/6, B 19/19, 0 mismatches; sibling_lint 0 over 244 pairs | 267 s |
| same, mutant nocall_k2, `PLANCVX-*` (red_nocall_k2.log) | PLANCVX-B match NO; Z 2/2 | 23 s |
| same, mutant nocall_k8, `SIDEHID-*` (red_nocall_k8.log) | SIDEHID-B match NO; Z 2/2 | 75 s |
| same, mutant noflag, the PRE-Z pair (red_noflag.log) | both PRE-Z match NO | 35 s |
| same, mutant oldtip, `S6-14-*` (red_oldtip.log) | B16 match NO; B 15/16, Z 2/2 | 31 s |

No full --controls run was made. The selection and --fast results of record are the Engineer's (246 and 238 controls, 0 mismatches, rfinal section 2).

## 3 New findings

None of FIX class. One NOTE:

**NOTE 3 (whole-drawing B on the live S1 record).** BUDGET-B4 builds the live S1 spec and script. Design Note 49 (b) moves six labels at the next S1/S2 revision, and that move will change B4's count and reasons again. This is the established whole-drawing re-count form (FIX 6 class), not a defect. The re-count belongs in that revision's harness delta. B16's "279" literal is the Engineer's NOTE (rfinal 3.2). It is in the same class as my NOTE 1, which Design Note 49 (d) already carries.

## Verdict: SIGNED

NEW 2, NEW 3, the BUDGET-B4 re-base and the S6-14-B8 reason edit are closed, each with its own B or PRE-Z shown red. NOTE 1, NOTE 2 and NOTE 3 are carried.

## Gameplan lines to change

none
