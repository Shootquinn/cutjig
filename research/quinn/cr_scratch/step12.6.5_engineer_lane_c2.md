# Step 12.6.5 Phase B, Engineer lane C2: production features (te_drill_flange, te_iris_bevel, te_pinion_drill, te_pinion_iris)

Basis: the 12.6.5 step entry in research/quinn/gameplan.md ("Phase B stages"); Manager line C2 (pinion D-bore fit, bore lead-in, Ø11 x 6 counterbores hold, bevel bed-face chamfers clear of the teeth); LLM-PLM 5.2.1 (additive edits), 7.6. No FreeCAD run in stage B1. Keys: step12.6.5_key_proposals_c2.md.

## Features per part

| part | 12.6.4 tree (kept) | 12.6.5 added (additive Groove, revolved 360, after the Tip) | change approval |
|---|---|---|---|
| te_drill_flange | blank and bore, race groove, bolt hole (12 x Ø6.6, Ø11 x 6 counterbore: holds), teeth | **bed chamfer**: 0.5 x 45 on the rod bore edge r 10.25 of the race face (z_F 12, bed face) [te_bevel.bed_chamfer ASSUMED] | G1 approved |
| te_iris_bevel | blank and bore, race groove, dowel hole, teeth | none: keeps its 12.6.4 FCStd | G3 rejected |
| te_pinion_drill (3), te_pinion_iris (3) | blank and bore, torque feature D bore flat, cross pin hole, teeth | **bore lead-in chamfer**: 0.5 x 45 on the Ø12 bore at the hub face a 177.33 (bed face; the stub enters here) [te_pinion.bore_lead_in ASSUMED]. **D flat lead-in**: 45 deg cone from the flat (q 5.0) to the bore wall (q 6.0) at the flat entry a 168.83, 1.0 deep at the flat centre, 0 at the chord ends [te_pinion.shaft_flat_depth DERIVED] | G4 approved |

D-bore fit: zero clearance on the stub (human 2026-12-10), as built in 12.6.4. Bore_d 12.0 on shaft_d 12.0; flat at 5.000 on both, so the across-flat is 11.0 on both [DECLARED / DERIVED]. Measured in 12.6.4: common 0, least distance ≤ 4.2e-14 on all six [MEASURED, c2_tooth_check.json]. No geometry change.

Stub Ø3 cross hole: one route, agreed with B1. Bench-drilled through the pinion hub and stub together at subassembly, before the stub goes into the box. Drill press, D flat down on parallels, toes flush (toe tip a 137.7221 vs shaft_r[0] 137.72 [DERIVED]), printed Ø3 hub hole as the guide. Recorded in the pinion records (record.cross_pin.route, .make) and in both key-proposal files [DECLARED].

## Gear FCStd changes (orchestrator ruling: G1 and G4 approved, G2 and G3 rejected)

| id | FCStd | change | function | ruling |
|---|---|---|---|---|
| G1 | te_drill_flange | bed chamfer, rod bore edge r 10.25 at z_F 12 | elephant foot at the bed layer would close the Ø20.5 rod clearance bore locally | APPROVED |
| G2 | te_drill_flange | bed chamfer, rim edge r 165.33 at z_F 12 (same Groove as G1) | Manager line "bed-face chamfers clear of the teeth"; no mating part at the rim. 11.5 from the tooth band [DERIVED] | REJECTED |
| G3 | te_iris_bevel | bed chamfer, bore r 114 and rim r 165.33 at z_F 15.91 | as G2; nothing seats on either edge | REJECTED |
| G4 | te_pinion_drill, te_pinion_iris | bore lead-in chamfer + D flat lead-in | line-to-line stub fit: the stub must start into the hub bore and the flat without shaving the printed edge | APPROVED |

Applied: gear_production returns the rod-bore triangle for te_drill_flange and nothing for te_iris_bevel. The iris main() then finds the production tree equal to the 12.6.4 tree, passes the preflight and stops with "nothing to build"; its FCStd is untouched.

## Script diff summary

- build_parts/pd_te_drill_flange.py (C2 library):
  - New functions: chamfer_tri, gear_production, pinion_production, add_production, cut_production, open_doc.
  - prepare_gear and prepare_pinion hold two trees: feats/refs (12.6.4, for the preflight) and feats_prod/refs_prod (12.6.4 reference cut by the revolved chamfer triangles, for PartBuild.save).
  - make_gear and make_pinion, additive path: take the Bodies of the opened FCStd, append the Grooves (sketch on XZ at the 12.6.4 seam angle, triangles pinned by named constraints c<k>_<i>_r/z or _q/a), save. The teeth Boolean is not recomputed.
  - make_gear and make_pinion, full path (no FCStd or STEP8_PD_REBUILD=1): the same Grooves follow the teeth.
  - Records:
    - features = the production list.
    - Gear record.bed_chamfer; pinion record.lead_ins; record.production.
    - Pinion record.cross_pin.route (te_pinion.cross_pin_route) and the bench-drill make text.
- pd_te_iris_bevel.py, pd_te_pinion_drill.py, pd_te_pinion_iris.py, and the library main(). Same main in all four:
  1. Feature-name preflight against the production tree; no booleans.
  2. If it matches, the full preflight against refs_prod, then stop ("nothing to build").
  3. Otherwise the full preflight against the 12.6.4 tree and references; any divergence stops the run.
  4. Then open_doc and the additive make.
  5. With no FCStd: new_doc and the full build.
  - preflight_check stays lexically before new_doc (TE-B11 / F-14).
- Plain-Python evaluation of the triangles (no FreeCAD):

  | triangle | vertices (r, z) |
  |---|---|
  | drill bore | (11.457, 12.707), (9.543, 10.793), (9.543, 12.707) |
  | pinion bore lead-in | (7.207, 178.037), (5.293, 176.123), (5.293, 178.037) |
  | pinion D flat lead-in | (6.0, 168.83), (4.5, 167.33), (4.5, 169.33) |

  Each lies in air or bore void except the chamfered corner [DERIVED].
- Check sensitivity:
  - PartBuild.save compares at xor 1e-5 of the reference volume: 11.3 mm3 on the drill flange.
  - With the rim chamfer rejected, the drill flange Groove is the bore chamfer alone (about 8 mm3), under the save-check limit (11.3 mm3). The c2 check rerun in the queue measures it directly: Body volume against the 12.6.4 volume 1131946.863.

## Free-body rows

| row | item | read |
|---|---|---|
| C2-7 | bed chamfer G1 | removes unloaded edge material at the rod bore; no contact face there; no print-added arm. None |
| C2-8 | pinion lead-ins G4 | the D flat loses at most 1.0 of its 27.58 axial band at the flat centre (a 167.83 to 168.83) [DERIVED]; torque still enters over the tooth band in plane (C2-1). The hub face bearing annulus on the bushing flange loses r 6.0 to 6.5. No print-added arm. None |

## FreeCAD jobs for the queue (after params merge 8; one at a time)

| job | expected minutes | expected peak GB |
|---|---|---|
| freecadcmd build_parts/pd_te_pinion_drill.py (preflight 3 bodies + additive) | 3 | 3 |
| freecadcmd build_parts/pd_te_pinion_iris.py | 3 | 3 |
| freecadcmd build_parts/pd_te_drill_flange.py (tool, reference, preflight xor, additive, save xor) | 12 | 6 |
| research/quinn/cr_scratch/step12.6.4_c2_check.py rerun (mesh, TE-B15, overlap against the cache) | 10 | 4 |

12.6.4 full builds took 74 s per pinion part and 333 to 338 s per gear [MEASURED, results/topend/c2_build_*.log]. Peak memory was not logged in 12.6.4; the GB figures are ASSUMED.
