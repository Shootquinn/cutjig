# Step 12.6.5 lane C1: back-cap production features (The Engineer, 2026-12-10)

Stage B1 (gameplan 12.6.5 "Phase B stages"). Script edits and key proposals only; no FreeCAD run, no params.yaml edit, no commit. Parts: te_backcap_cup, te_backcap_plate, te_ring_spacer_lower, te_ring_spacer_mid. C1 has no gear part and no gear FCStd change. Keys: `step12.6.5_key_proposals_c1.md`. Tags: DECLARED, DERIVED, ASSUMED; nothing MEASURED until the queue run.

## Corrections to the brief

1. **Plate dowel hole loaded side.** Designer D-2 puts the barrel load on the -z_F side of the holes in both parts. In the cup that holds: the dowel presses down on the hole, which is the print roof (build Z = -z_F). In the plate the plate's own -Z load (spacers, bottom PTFE, spider thrust) hangs on the dowels, so its holes bear on the +z_F side, which prints as the hole floor on solid layers (lane note B7, 12.6.3). The flat-roof form serves both: the cup's loaded roof line stays on the dowel's top line, and the plate's loaded floor stays round.
2. **Ring-pin holes are horizontal too.** The brief names the barrel dowel holes. The 6 radial D4 ring-pin holes in the cup print the same way (build Z = -z_F) and get the same form. The matching 4-deep holes in te_ring_in and te_ring_out belong to lane C3; they print the same way if the rings print flat. Noted for C3, not edited by C1.
3. **`te_backcap.seam_deg` and `tool_overrun` are merged.** The scripts now read them from params; the 12.6.4 constants are gone.

## 1. Features per part (production)

| Part | Feature | 12.6.4 | 12.6.5 | Basis |
|---|---|---|---|---|
| cup | bed-face edges (aft face z_F 0) | square | 0.5 x 45 deg at OD r 118 and rod bore r 10.25, in the revolve profile | te_backcap.bed_chamfer (DECLARED); OD chamfer is the lead-in to the flange pilot D236 x 4 |
| cup | 12 bolt holes D6.6, PCD 221.0 | Pocket, blind to -34.4 | PartDesign::Hole, blind to te_backcap.bolt_hole_z_bottom -34.6 (DERIVED), 90 deg countersink D7.6 at z_F 0 | te_backcap.bolt_csk (DECLARED) |
| cup | 12 M6 nut pockets | 10.2 x 5.4, z_F -30.4 to -25.0, inner corner r 104.611 | 10.4 x 5.6, z_F -30.6 to -25.0, inner corner r 104.496; roof (bearing face) unchanged | te_backcap.nut_pocket (DECLARED), nut_pocket_r_in (DERIVED); web to D206 bore 1.496 ≥ 1.2 |
| cup | 6 ring-pin holes D4 (theta 90/210/330; z_F -80.3, -48.2), r 106 to 118 | round | flat roof: round on +z_F half, vertical sides x = ±2.0, flat roof at z - 2.0 (a 4.0 bridge at the build top) | Designer D-2; existing keys dowel_ring_pin_d |
| cup | 6 barrel dowel holes D4 (theta 30 + 60n; z_F -123.5) | round | flat roof, as above; roof z_F -125.5, web to the rim -128.5 3.0 (unchanged) | Designer D-2; dowel_barrel_d |
| cup | bores D20.5, D206, D220; shoulder z_F -40.2 | as built | unchanged | |
| plate | bed-face edges (top face z_F -116.5) | square | 0.5 x 45 deg at OD r 110 and floor bore r 70.5 | te_backcap.bed_chamfer |
| plate | 6 barrel dowel holes D4, r 73.0 to 119 tool | round | flat roof, roof z_F -125.5; web to the plate bottom 3.0 ≥ wall_min (asserted in the script) | Designer D-2 |
| plate | bore D141, socket D152.6 x 10, OD D220 | as built | unchanged | |
| spacers | bed-face edges (bottom face) | square | 0.5 x 45 deg at r 103 and r 110 | te_backcap.bed_chamfer |
| spacers | faces z, OD r 110, bore r 103 | as built | unchanged | |

Dowels stay line-to-line in the round half and on the roof line (project practice). No metal insert, no purchase: the M6 x 40 bolts and nuts are unchanged.

## 2. Script diff summary

- `build_parts/pd_te_backcap_cup.py`: reads seam_deg, tool_overrun, bed_chamfer, bolt_csk from params. New helpers: `chamfer_corners` (inserts 45 deg chamfer points at named profile corners, CCW sense kept), `flat_roof_hole` (radial-sketch D-outline: arc + two tangent vertical lines + flat roof, Tangent/Vertical/Horizontal constraints, named centre, diameter and roof-y handles, DoF 0 by count 17 of 17), `flat_roof_tool` (OCCT reference: radial cylinder fused with the roof box). Bolt holes move from Pocket to `te_b2_common.hole_feature` with countersink (label "bolt hole" kept). Reference solid gains the chamfers, countersink cones and roof boxes. Nut-pocket web assert against te_backcap.wall_min. Feature labels unchanged (8), so the record and TE-B6 label set do not move. Record gains `pass`, `bed_chamfer`, `bolt_csk`, hole form.
- `build_parts/pd_te_backcap_plate.py`: same helpers; chamfered profile; flat-roof barrel holes; web assert. Labels unchanged (3).
- `build_parts/pd_te_ring_spacer_lower.py`, `_mid.py`: `chamfer_corners` on the bottom-face corners; seam from params. Label unchanged (1).
- Pure-python check of the chamfered profiles (no FreeCAD): signed areas cup 2422.15, plate 415.75, lower spacer 197.15, mid spacer 112.45, all positive (CCW). pyflakes clean; py_compile clean.
- Preflight: the 12.6.4 FCStds carry their build record. On the queue run without `STEP8_PD_REBUILD`, `common.preflight_check` reports the divergence with its cause (params changed: nut_pocket, bolt_hole_z_bottom, nut_pocket_r_in; new keys) and stops without writing. The 12.6.4 FCStds have no hand edits, so the queue run uses `STEP8_PD_REBUILD=1` (orchestrator authorization logged with the run).

## 3. Free-body read (changes from 12.6.4 rows only)

| # | Part | Load path | What the production feature adds | Arm, cross-layer | Status |
|---|---|---|---|---|---|
| C1-2 | cup barrel dowel holes, ring-pin holes | barrel weight → dowel → cup hole -z_F side (print roof); ring torque → pin → hole sides | flat roof tangent to the D4 circle: the roof contact stays on the dowel's top line, on the dowel axis plane; the sides at x = ±2.0 meet the round half tangentially, so the tangential (ring-pin) bearing at the equator is unchanged | 0; roof in compression across layers (as 12.6.3 B7) | no fix needed |
| C1-3 | plate barrel dowel holes | plate -Z load → plate hole +z_F side (print floor, round) → dowel | roof form on the unloaded side only | 0 | no fix needed |
| C1-4 | cup nut pockets | nut bears up on the roof z_F -25.0 | height +0.2 is all below the nut (floor -30.6); roof and bolt axis unchanged; web 1.496 | 0 | no fix needed |
| C1-5 | cup aft face, plate top, spacer bottoms | flange clamp, spacer and ring axial load | 0.5 chamfers at the edges reduce each contact band by 0.5 at the edge; load line stays inside the band (bolt r 110.5 in r 103 to 117.5; spacer band r 103.5 to 109.5) | 0 | no fix needed |

LR2 F1, F7, F8 and 12.6.4 row C1-1 unchanged. No stress arithmetic (DN 32 (d)). Out of scope (M8): drilling loads, stiffness, iris torque, socket tilt, barrel clearance.

## 4. FreeCAD queue request (stage B3, after Phase A, in the C1 slot)

| Job | Env | Expected minutes | Expected GB | Sentinels |
|---|---|---|---|---|
| freecadcmd build_parts/pd_te_backcap_cup.py | STEP8_PD_REBUILD=1 | 1 (12.6.4: 8.2 s build) | < 1 | STEP8_PD_OK, TE_B2_RECORD_OK |
| freecadcmd build_parts/pd_te_backcap_plate.py | STEP8_PD_REBUILD=1 | < 1 (12.6.4: 0.4 s) | < 1 | same |
| freecadcmd build_parts/pd_te_ring_spacer_lower.py | STEP8_PD_REBUILD=1 | < 1 | < 1 | same |
| freecadcmd build_parts/pd_te_ring_spacer_mid.py | STEP8_PD_REBUILD=1 | < 1 | < 1 | same |
| freecadcmd research/quinn/cr_scratch/step12.6.4_c1/check_c1.py (counts, mates, renders c1_*.png) | | 1 | < 1 | C1_RENDER_OK |

Total about 4 min, under 1 GB, after params merge 8. Each script stops on a missing key, so a merge without the C1 keys shows as STEP8_PD_FAIL with the key named. The first failure point to watch is the flat-roof sketch solve (Tangent plus Vertical); the reference-solid xor check in `PartBuild.save` catches a wrong outline. Renders refresh in the same job (the chamfers and roof forms change the picture of the cup and plate only slightly; the Wave 2 section views stay in 12.6.7).

## 5. Queue run (stage B3 slot 2, 2026-12-10; merge 8 in params.yaml)

Serial, one freecadcmd at a time, `STEP8_PD_REBUILD=1` on the four builds. Log `step12.6.5_c1_logs/queue.txt` and one log per job. Peak is the freecadcmd working set sampled each second (MEASURED).

| Job | Exit | Wall s | Peak GB | Sentinels | Volume mm3 (12.6.4) |
|---|---|---|---|---|---|
| pd_te_backcap_cup | 0 | 8 | 0.13 | STEP8_PD_OK (49 keys, 6.0 s), TE_B2_RECORD_OK | 1298858.175 (1299665.177) |
| pd_te_backcap_plate | 0 | 3 | 0.10 | STEP8_PD_OK (48 keys), TE_B2_RECORD_OK | 239007.150 (239495.352) |
| pd_te_ring_spacer_lower | 0 | 1 | 0.03 | STEP8_PD_OK (47 keys), TE_B2_RECORD_OK | 131924.743 (132092.033) |
| pd_te_ring_spacer_mid | 0 | 2 | 0.03 | STEP8_PD_OK (47 keys), TE_B2_RECORD_OK | 75246.956 (75414.246) |
| check_c1.py | 0 | 11 | 0.24 | C1_RENDER_OK 4 PNG | |

Each Body equals its OCCT reference (xor ≤ 1e-5, PartBuild.save), so the flat-roof sketches solved to the intended outline. Lane check (MEASURED): all four valid, 1 solid; cup 3 bores, 12 bolt-hole axes on r 110.5 spanning z_F -34.6 to -0.5 below the countersink, 12 pocket roofs and 12 floors, 12 radial D4 holes (6 ring pin, 6 barrel); plate 3 bores, 6 radial D4 holes. 67 pairs (mine and built neighbours): largest common 0.000 mm3; contacts 0.000 cup/plate, cup/spacers, plate/lower spacer, dowels in cup and plate, flange nuts on the pocket roofs, bottom PTFE on the plate top; aft PTFE 0.200 to the aft wall. z mates 0.000 against the held ring bands; plate and spacer OD r 110.000. Round parts 236 and 220, within 360. Renders `output/topend/renders/c1_*.png` refreshed after the FCStds.
