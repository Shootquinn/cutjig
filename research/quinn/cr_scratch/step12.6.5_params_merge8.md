# Step 12.6.5 params merge 8 (params Engineer, 2026-12-10)

Sources: step12.6.5_key_proposals_b1.md, _b2.md, _c1.md, _c2.md, _c3.md. The orchestrator rulings are applied as the lanes wrote them: C2 G1 only, with G2 and G3 rejected; C3 G1 to G5 approved. All writes are inside the te_ block; no non-te_ key changed. Every source field names its proposal file.

## Keys added (17)

| Key | Value | Unit | Status | Lane |
|---|---|---|---|---|
| te_box.lead_in | [0.5, 90.0] | mm, deg | DECLARED | B1 |
| te_box.bushing_fit | 0.0 | mm | DECLARED | B1 |
| te_box.print_bed_face | "t = -36 side wall" | — | DECLARED | B1 |
| te_box.roof_form | [45.0, 1.0] | deg, R | DECLARED | B1 (record; no script reads it) |
| te_pinion.cross_pin_route | "bench, through hub and stub" | — | DECLARED | B1 and C2 (one row) |
| te_bevel.iris_flange_hex_lead_in | 0.5 | mm | ASSUMED | B2 |
| te_bevel.iris_flange_bore_r | 7.0 | mm | DECLARED | B2 |
| te_bevel.iris_flange_edge_chamfer | 0.5 | mm | ASSUMED | B2 |
| te_backcap.bed_chamfer | 0.5 | mm | DECLARED | C1 |
| te_backcap.bolt_csk | [7.6, 90.0] | mm, deg | DECLARED | C1 |
| te_bevel.bed_chamfer | 0.5 | mm | ASSUMED | C2 (te_drill_flange rod bore only) |
| te_pinion.bore_lead_in | 0.5 | mm | ASSUMED | C2 |
| te_psru.planet_bore_clear | 0.3 | mm | ASSUMED | C3 |
| te_psru.bore_lead_in | 0.5 | mm | DECLARED | C3 |
| te_psru.pin_hole_lead_in | 0.5 | mm | DECLARED | C3 |
| te_sun.journal_clear | 0.2 | mm | ASSUMED | C3 |
| te_sun.journal_lead_in | 0.5 | mm | DECLARED | C3 |

## Keys changed (3, all C1)

| Key | Was | Now | Status |
|---|---|---|---|
| te_backcap.nut_pocket | [10.2, 5.4] | [10.4, 5.6] | DECLARED |
| te_backcap.nut_pocket_r_in | 104.611027 | 104.495557 | DERIVED (te_keys.py) |
| te_backcap.bolt_hole_z_bottom | -34.4 | -34.6 | DERIVED (te_keys.py) |

C1 proposed nut_pocket_r_in as 104.495558. te_keys.py gives 104.495557, which differs at the sixth decimal, well inside the 1e-3 TE-P6 tolerance.

## Conflicts between lanes

- te_pinion.cross_pin_route: B1 and C2 propose the same value. It is merged as one row citing both files.
- te_bevel.bed_chamfer (C2, ASSUMED) and te_backcap.bed_chamfer (C1, DECLARED) are separate keys in separate sections, so they do not conflict. Each lane keeps its own status.
- te_box.print_bed_face refines the existing te_box.print_orientation ("on a side wall") to the -t wall. The two keys agree.
- No other key is proposed by two lanes.

## Knock-on, for other owners

- C1's change moves `te_geo_backcap.backcap(p)` output: `results/topend/geometry_samples_backcap.json` and `geometry_samples.json` change on regeneration. The 12.6.3 K3 web numbers 1.611 / 9.800 / 5.800 become 1.496 / 9.6 / 5.6.
- C3 fit-list wants (8 planet pin fits to 0.15, sun journal to 0.1) and C2's flat-fit rows go to the Software Engineer for `tests/probes/topend_fits.json`. No fit list was edited here.

## Checks (no FreeCAD)

- `pytest tests/test_topend.py -m s2`: 16 passed. `-m "s2 or s3"`: 36 passed. `tests/test_params_bom.py`: 214 passed.
- Preflight key reads: an AST scan of build_parts/pd_te_*.py and te_*.py found 885 literal te_ key reads. All resolve against params.yaml. The only literals that do not resolve are name prefixes joined at run time (te_psru.planet_bore_, te_pinion.azimuths_ and the like), and they predate this merge. All 16 read merge 8 keys resolve; te_box.roof_form has no reader. `te_b1_common.dims(p)` runs without FreeCAD and returns lead_in [0.5, 90.0] and print_bed_face.
- Found during the scan: `build_parts/pd_te_sun_bushing_upper.py` does not parse (IndentationError at line 41, a backslash continuation followed by a blank line). The same error is in HEAD (696d733), and this file is not in any 12.6.5 lane list. It will fail when it runs in the FreeCAD queue. Its owner is the 12.6.4 B2/C3 bushing author.
