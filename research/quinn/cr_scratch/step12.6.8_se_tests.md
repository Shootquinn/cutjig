
## 12.6.8 R1

The Software Engineer, 2026-12-13. Orchestrator ruling R1, option (a), no re-export.

- `STEP_INVARIANT_PARTS` (tests/test_topend.py) gains `te_backcap` and `te_drill_flange`, reason in source: style-pass parts with large fillet sets; STEP round-off puts the centre of mass 0.001037 and 0.00101 mm off (MEASURED, P1 12-12).
- Both STEP records are xor records (no `method: invariants`). `te_b10_fp9`: a listed part with an xor record runs Sean's `fp9` with the centre-of-mass line re-judged at `INV_POS_MM` 0.005 mm; xor ratio and bbox minimum keep Sean's limits. Off-list parts unchanged.
- Control `test_ctrl_TE_B10_r1_style_pass_com_limit` (s5): measured values pass; STEP centre of mass +0.004 mm passes, +0.006 mm fires; xor ratio 1e-3 fires; bbox minimum +0.002 mm fires; te_rod with the backcap values fires at 0.001. Red before the amendment (membership assert), green after.
- `-m s5 -q`: 9 passed, 1 failed (TE-B11, builders, owner probe Engineer). TE-B10 green.
- Full `-q`: 154 passed, 1 failed (TE-X2: check results file not written). TE-B11 passed in this later run (builder fix landed between runs). Test count now 155 (89 ctrl_): the 12.6.8 done line of 154 / 88 ctrl_ moves to 155 / 89.
