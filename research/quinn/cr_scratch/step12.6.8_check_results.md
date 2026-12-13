# Step 12.6.8 Check results

The Software Engineer, 2026-12-13. Authority: gameplan Detail 12.7 last bullet ("12.6 closes first, lean"); rulings R1 to R3 in `step12.6.8_manager_open.md`.

## Full run

`python -m pytest tests/test_topend.py -q -rf`, 2026-12-13, 171.9 s: **154 passed, 1 failed** (155 collected: 66 TE, 89 ctrl_).

| Red | Message | Owner |
|---|---|---|
| TE-X2 check run signed | step12.6.8_check_results.md MISSING | Software Engineer (this file) |

TE-X2 is the only red. No red comes from the staged pd_top_ring moves to superseded/ or the uncommitted build_parts/pd_top_tie.py (top tie work owned by 12.7).

## Fixes landed in 12.6.8

| Test | Fix | Commit |
|---|---|---|
| TE-B10 step parity | te_backcap (0.001037 mm) and te_drill_flange (0.00101 mm) join STEP_INVARIANT_PARTS, limit 0.005 mm, no re-export (R1); control red first | 495a5c1 |
| TE-B11 preflight | preflight_check first in main() of pd_te_backcap.py, pd_te_psru_housing.py, pd_te_drill_flange_6a.py, pd_te_spider_out_6a.py; each matched on the existing FCStd, no rebuild | 20d5ebc |

## Probes (standing from last green runs, not rerun)

Inputs unchanged since these runs (top-end FCStd mtimes 12-11 23:58 to 12-12 00:22; no STEP change after R1), per R2/R3.

| Probe | Last green run | Result |
|---|---|---|
| probe_topend (P2) | r5, 12-12 06:18 to 08:24 | TOPEND_PROBE_OK; 34,453 internal pairs, 0 over, 71/71 fits, 22 gear pairs |
| probe_topend_6a (P3) | r4, 19,023 s, topend_6a.json 12-12 17:10 | TOPEND_6A_OK |
| Sean's per-part probe (P1, run_fcstd_per_part.py) | 12-12 01:07 to 02:17 | STEP8_FCSTD_PROBE_OK, results/probes/topend_fcstd.json |

Signed: The Software Engineer, 2026-12-13

Rerun after signing, 2026-12-13, 177.0 s: **155 passed, 0 failed.**
