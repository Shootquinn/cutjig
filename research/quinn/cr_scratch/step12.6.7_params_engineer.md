# Step 12.6.7 params Engineer: merge 11

The Engineer, 2026-12-12. Writer of params.yaml this step. Tags: MEASURED, DERIVED, DECLARED.

## Corrections to the brief

1. The new section is `te_top_ring:`, not `top_ring:`. A non-te_ section breaks three tests (MEASURED, first run with `top_ring:`): TE-P3 (non-te_ section inside the te_ block), P7 and P10 in tests/test_params_bom.py (every DECLARED leaf outside te_ must have a row in report_assumptions.md, a jig-scope file this lane does not write; 4 failures), and TE-P4 at the next `quinn:` commit (a quinn commit may change only te_ sections plus ALLOWED_P4). The te_ prefix is the jig_scope split (test_params_bom.py TE_PREFIX). The three leaves keep their names: te_top_ring.gusset_nose, bed_chamfer, break_skip.
2. pd_top_ring.py markers still read `# PARAMS-PENDING top_ring.<leaf>`. Builders are not edited here. The marker should read `te_top_ring.<leaf>` at the next touch of pd_top_ring.py (build Engineer, sub-step 5, if the top ring fails the Designer). The check script maps `top_ring` to `te_top_ring`.
3. te_psru.post_fillets is the one builder/params mismatch, by instruction: builder POST_F[0] 3.0 is the request; params hold the landed r 2.5 (style Engineer section 2, MEASURED). Not a defect; the builder's fallback ladder (3, 2.5, 2, 1.5) produces 2.5.

## 1. Keys added (10, all DECLARED)

| Key | Value | Source constant |
|---|---|---|
| te_backcap.web | [32.0, 5.0, 5.0] mm | pd_te_backcap.py WEB (BC-1) |
| te_flange.plug_pocket | [32.0, 103.0, -12.0, 9.0] mm | pd_te_drill_flange_6a.py POCKET (DF-1) |
| te_flange.plug_ribs | [3.0, 65.0, 68.0] mm | RIBS (DF-1) |
| te_flange.plug_pocket_fillets | [5.0, 3.0, 1.0] mm | POCKET_F (DF-1) |
| te_flange.skirt_scallop | [22.0, -8.0, 8.0, 5.0] mm | SCALLOP (DF-1) |
| te_psru.housing_edges | [1.0, 1.0, 0.5] mm | pd_te_psru_housing.py EDGE (HS-1) |
| te_psru.post_fillets | [2.5, 1.0] mm (as built; 3.0 requested, in source) | pd_te_spider_out_6a.py POST_F (SO-2) |
| te_top_ring.gusset_nose | 10.0 mm | pd_top_ring.py GUSSET_NOSE (TR-1) |
| te_top_ring.bed_chamfer | 0.6 mm | BED_CHAMFER (TR-2) |
| te_top_ring.break_skip | [3.0, 2.5] mm | BREAK_MIN_LEN, BREAK_MIN_FACE (TR-2) |

Values DECLARED, copied from the builder constants (MEASURED read of the files).

## 2. Key changed (1)

te_psru.housing_screw: r [99.0, 110.0] blind to r [97.0, 110.0] through (thread from the r 97 bore, tool from r 96, to the OD; human ruling, printed radial M6 holes are through). Added screw "ISO 7380 M6 x 16", length 16.0, tip_r 98.2 (DERIVED: bear_r 114.2 - 16 = 98.2, >= 97.5 rule). n 6, theta0 0, z -64.9, bear_r 114.2, clr_d 6.6, cb_d 11.5 unchanged. Readers: release/topend/gen_topend_release.py reads n, z, theta0 (unchanged fields); pd_te_backcap.py record text already says M6 x 16, tip r 98.2.

## 3. Keys retired (2)

te_backcap.gusset [24.0, 35.0, 4.0] and te_backcap.lobe_junction_fillet 3.0, replaced by te_backcap.web (BC-1). Readers in build_parts/, tests/, release/: none (MEASURED, grep of `lobe_junction_fillet`, `LOBE_3D_F`, `gusset` with backcap context; the only hits are the WEB comment and record text in pd_te_backcap.py).

## 4. PARAMS-PENDING check

Script: `research/quinn/cr_scratch/step12.6.7_params/pending_check.py`; output `pending_check.txt` beside it. Scope: pd_te_backcap.py, pd_te_drill_flange_6a.py, pd_te_psru_housing.py, pd_te_spider_out_6a.py, pd_top_ring.py. Dict constants compare field by field against the params dict (builder fields must all match; params may carry more). SKIRT_BORE_R compares as 2 r to skirt_bore_d.

Result (MEASURED): 41 constants, 40 match, 0 absent, 1 mismatch:
- pd_te_spider_out_6a.py:32 POST_F (3.0, 1.0) against te_psru.post_fillets [2.5, 1.0]: request against landed value (correction 3).

Outside scope, noted: build_parts/te_6a_common.py carries PARAMS-PENDING markers for te_mass.density PLA / CF_PC and te_c0.*; all present in params from merge 10.

## 5. Tests

MEASURED, after the rename to te_top_ring:
- `python -m pytest tests/test_topend.py -m s2`: 16 passed.
- `python -m pytest tests/test_params_bom.py`: 213 passed (with `top_ring:` it was 209 passed, 4 failed: P7 x3, P10).
- Extra, `-m s1`: TE-P1 to TE-P3 green on the new te_ keys. TE-P4 red, existing before this merge: commit 7911a98 ("quinn: work order folded into gameplan Scope") changed core.diameters, drill.tube_od and one more non-te_ leaf. TE-P4 reads committed history only; this merge adds nothing to it. Owner: Software Engineer (ALLOWED_P4 entry or a ruling on 7911a98), through the orchestrator.

Files written: params.yaml; `research/quinn/cr_scratch/step12.6.7_params/pending_check.py`, `pending_check.txt`. Pre-merge copy of params.yaml in the session scratchpad only.

## Merge 12

Source: research/quinn/cr_scratch/step12.6.7_build_engineer.md section "PARAMS-PENDING keys for merge 12"; builder build_parts/pd_top_ring.py at d377630. Record and builder agree on all nine values (MEASURED, read of both files; no difference to report).

Keys added to te_top_ring, all DECLARED:

| Key | Value | Constant |
|---|---|---|
| te_top_ring.bump | [320.0, 382.0, 42.4] mm (half width was 44.0) | BUMP (TR-4) |
| te_top_ring.box | [376.0, 8.0, 5.0] mm | BOX (TR-4) |
| te_top_ring.cup_skirt_round | 5.0 mm | CUP_SKIRT_ROUND (TR-5) |
| te_top_ring.skirt_cup_s0 | 300.0 mm | SKIRT_CUP_S0 (TR-5) |
| te_top_ring.plate_break | 1.0 mm | PLATE_BREAK (TR-7) |
| te_top_ring.break_chamfer_fallback | 0.8 mm | BREAK_CHAMFER (TR-7) |
| te_top_ring.bridge_gusset_round_aim | 40.0 mm (tip reach) | BRIDGE_GUSSET_REACH (TR-6) |
| te_top_ring.cup_end_chamfer | [0.4, 0.8] mm | CUP_END_CHAMFER (TR-7) |
| te_top_ring.bridge_tip_edge | 8.0 mm (was 6.0) | BRIDGE_TIP_EDGE |

The three 12.6.6a markers now read te_top_ring.<leaf> in the builder (merge 11 correction 2 closed); the check script alias stays harmless.

PARAMS-PENDING check, five builders (MEASURED, `step12.6.7_params/pending_check_m12.txt`): 50 constants, 49 match, 0 absent; pd_top_ring.py 12 of 12 match. The one mismatch is unchanged from merge 11: POST_F 3.0 requested against te_psru.post_fillets 2.5 landed (merge 11 correction 3).

Tests (MEASURED): `-m s1` 4 passed (TE-P4 green after c2b0bec); `-m s2` 16 passed; tests/test_params_bom.py 213 passed.
