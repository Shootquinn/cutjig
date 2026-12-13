# Step 12.6.7 sub-step 2: TE-L5 amendment, s7 baseline

The Software Engineer, 2026-12-12. Authority: step12.6.7_manager_open.md S1, S4, section 3; orchestrator ruling D2 (approved, control red first). File changed: tests/test_topend.py only. No FreeCAD.

## Corrections to the brief

1. REL_FILES (test_topend.py line 98) lists six files; renders.md is not among them. TE-L1 checks six, not seven (MEASURED). The release still writes renders.md per the 12.6.7 entry; no test reads it. No change made.
2. TE-L1 red is six "missing" lines, not a single MISSING: release/topend/ exists (holds gen_topend_release.py and _dryrun/), so TE-L1 takes the per-file branch (MEASURED).

## 1. Baseline s7 (untouched file)

`python -m pytest tests/test_topend.py -m s7`: 8 failed, 8 passed, 4.45 s (MEASURED).

| Test | Red reason |
|---|---|
| TE-L1 | 6 errors: bom, cut_list, print_list, drilling_templates, basement_hours, assembly_order missing |
| TE-L2 | MISSING release/topend/bom.md |
| TE-L3 | MISSING bom.md, print_list.md, cut_list.md |
| TE-L4 | MISSING print_list.md |
| TE-L5 | MISSING print_list.md, cut_list.md |
| TE-L6 | MISSING drilling_templates.md |
| TE-L7 | MISSING assembly_order.md, bom.md |
| TE-L8 | MISSING step12.6.7_designer_wave2.md |

All 8 ctrl_ green. Every red is MISSING; no red for a code reason.

## 2. TE-L5 amendment (S4, D2)

- `te_l5(t, p=None)`: the no-reason material is `te_mass.print_material.default` read from params (`params()` when p is None); PLA today (MEASURED, params.yaml line 1378). Any other material on a print_list or cut_list row needs a non-empty Reason. Weld rule unchanged.
- New control `test_ctrl_TE_L5_default_material_from_params`: (a) PLA row, empty reason, live params: passes; (b) PETG row, empty reason: fires "material 'PETG' with no reason"; (c) params default set to PETG, PLA row with empty reason: fires "material 'PLA' with no reason" (proves the default is read, not fixed).
- Red first: on the old code the control failed at (a): `["TE-L5 print_list.md row TP-01 (te_backcap): material 'PLA' with no reason"]` (MEASURED). Green on the new code.

## 3. Fixtures

- syn_release print_list (TP-02) and ctrl TE-L4 print_list (TP-02): te_support_box PETG with empty reason changed to CF-PC, reason "te_mass.print_material CF-PC list". Hours, qty and totals unchanged.

## 4. Retired ids

s7 block (lines 2571 to 2926 after the edit) names none of te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in, te_dowel_ring_pin, te_backcap_cup, te_backcap_plate, te_dowel_barrel (grep, MEASURED). PARTS: 29 ids, 0 retired (MEASURED, module import). The only PETG left in s7 is inside the new known-bad control.

## 5. After

`-m s7`: 8 failed (the same eight MISSING), 9 passed (9 ctrl_, one new) (MEASURED).

Preview against `release/topend/_dryrun/` (pre-style-pass dry run): new TE-L5 returns 0 errors; print_list rows 9 CF-PC with reason, 5 PLA without, 1 TOTAL (MEASURED). The old TE-L5 would have flagged the 5 PLA rows.

## 6. TE-P4 allowance for 7911a98 (coordinator ruling)

- Before: `-m s1` 1 failed, 3 passed; TE-P4 red, 3 errors: 7911a98 changes core.diameters, drill.tube_id, drill.tube_od outside te_ (MEASURED).
- Change: `ALLOWED_P4_COMMIT = {"7911a98": ({core.diameters, drill.tube_od, drill.tube_id}, "source text only, work order folded into Scope (human 2026-12-11)")}`; te_p4 subtracts those keys only for a commit whose sha starts with 7911a98. The global ALLOWED_P4 set is unchanged.
- After: `-m s1` 4 passed; `-m s2` 16 passed; `-m s7` 9 passed, 8 failed (TE-L1 to TE-L8 MISSING, as section 5) (MEASURED).
- Merge 11 section te_top_ring (params.yaml line 1388, uncommitted): leaf_diff skips every section starting `te_` (line 277). te_p4 on a simulated `quinn:` commit of HEAD to the working-tree params.yaml returns no errors (MEASURED). TE-P4 stays green when merge 11 is committed.
