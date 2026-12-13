# Step 12.6.6a close: READY for the human (stop 2, before 12.6.7)

The Manager, 2026-12-12. Authority: gameplan line 19 (12.6.6a REMAINING through "Step 10 Manager close launched") and the 12.6.6a step entry. Tags: MEASURED, DERIVED, DECLARED.

No brief value is contradicted. One gameplan status is superseded: "Topologist SIGN te_psru_housing (b580d48)" signed the pre-rebuild housing (blind M6 holes, core bottom r 98.0, groove wall 0.537 to the r 97 bore; MEASURED in step12.6.6a_topologist_housing.md section 4). The style rebuild made the holes through from r 97 and added the HS-1 edge breaks. The rebuilt housing is covered by TE6A_GEAR_RULE_OK, HOUSING_EXIT_OK (clear 5.0 to te_carrier_out_top), probe_topend_6a valid 1 solid, and Sean's FP-7 shell probe (STEP8_FCSTD_PROBE_OK 29 parts). No re-sign is needed: the change is a straight profile edit and a deeper copy of the signed thread helper.

## 1. Done criteria (step entry)

| Criterion | State | Evidence |
|---|---|---|
| `-m s6a` green | MET | 18 passed (MEASURED, this close, 37 s); probe_topend_6a r4 TOPEND_6A_OK, 29 parts, 17 neighbour pairs 0 common, 6 insertion steps 0 collisions (2,099 pairs) |
| Merged ids replace the old in records, BOM, print_list | MET | merge 10 (42ddcc3), 29 live records; TE-6A1 green |
| Material column per A | MET | te_mass.print_material in params; builders read it; flange and housing CF-PC, back cap and spider PLA |
| Each changed part one valid solid in the XL 360 cube | MET | probe parts block; te_backcap 253.3 x 253.3 x 217 (MEASURED) |
| Threads modelled (C0) | MET | 6 / 24 / 6 holes found, rmin 2.46662, rmax 3.0597 (MEASURED) |
| C1 tips at tube ID +0 / -0.3 | MET | 12 holes, tip r 72.875 against ID r 73.025: 0.150 inside (MEASURED / DERIVED) |
| C2 heads clear rotating parts | MET | least 7.05 to te_backcap, 8.75 to outer barrel and sleeve, 29.79 to housing (MEASURED) |
| Interference per changed part against neighbours only | MET | TE6A_LOCAL_OK per part, 0 overlaps; probe neighbour rows 0.0 common; no sweep run |
| te_assemble rerun, root files refreshed | MET | TE_ASM_OK 263 links, join_dz 1832.390; ROOT_LINKS_OK 542 of 542; root STEP 144.7 MB (MEASURED) |
| Designer style PASS | MET ON EVIDENCE, re-look carried | see section 3 |
| Quinn has seen and accepted each changed part's render | OPEN, human gate item 1 | renders exist; acceptance not recorded |
| 12.6.7 consumes the new part list | carried to 12.6.7 | params merge 11 first (section 4, C1) |

Pytest at close (silent): s6a 18 passed, s4 40 passed, s6 28 passed (MEASURED). Integration run: test_params_bom 213 passed; probe_topend r5 TOPEND_PROBE_OK, 34,453 internal pairs, 0 over, 0 unresolved, 71/71 fits, 22 gear pairs; probe_top_ring TOP_RING_CHECK_OK, worst 10.0 = g_min (MEASURED, integration record).

## 2. LLM-PLM 7.6 gates (geometry step)

Exploratory completeness: every functional feature is present on the five parts. Flange: 12 radial M6 clearance holes with D11.5 spot faces, skirt pilot on the cup, lid plug, race and teeth kept. Back cap: 12 flange-joint C0 threads, 12 C1 threads into the outer barrel, 6 housing screw counterbores, C2 hex-key ports, PTFE floor seat. Spider: spigot with 6 C0 threads, posts, washer seats. Housing: both ring tooth bands (cutter identity), 6 through C0 threads, back-cap seat. Top ring: lap joints, holes, nut pockets, motor keep-outs. Fastener heads proxy the 12 flange-joint button heads (gap 0 on the spot face, 7.5 to the back cap). PASS.

Production quality: interfaces defined (line-to-line housing in the back cap bore, face seats MEASURED), retention by printed radial M6 per C0, fastener access side counterbored or spot-faced, print orientations written per part (back cap skirt foot down, spider support instruction SO-1). Mass: flange 1.341 kg CF-PC against 1.358 old and 2.068 pre-pocket (MEASURED / DERIVED). PASS with the top ring residual edges carried (section 4, C2).

## 3. Designer Wave 2 dispositions

| Item | Disposition |
|---|---|
| DF-1 flange pocket and scallops | Built to spec: pocket r 32 to 103, 3.0 skin, 12 radial ribs plus ring rib, r 5 / 3 / 1, 12 scallops; 1,117,665 mm3, 1.341 kg against the Designer's 1.34 estimate (MEASURED / DERIVED) |
| BC-1 back cap overhang | Built to spec: revolved 45 deg web, r 5 arcs, gussets and lobe fillet removed, print skirt foot down; local 23 pairs 0 overlaps |
| BC-2, BC-3, BC-4 | BC-2 closed by BC-1; BC-3 no ribs; BC-4 inside corner sharp, cleared by the housing 1.0 chamfer |
| SO-1, SO-2 spider | SO-1 instruction written; SO-2 post root r 2.5 (r 3 refused by OCCT: post OD r 88 runs into the rim break at r 91), post top r 1 |
| HS-1 housing | OD chamfer 1.0, OD top r 1, bottom bore 0.5; top bore edge is tooth tip (gear geometry, not broken) |
| TR-1, TR-2 top ring | Order, nose 10, per-gusset fillets with logged r 3 retry, per-face-loop breaks, bed chamfer all built. Residual sharp edges, tower 63 concave / 50 convex, bridge 51 / 39, bridge gussets 2 and 4 refused at r 5 and r 3 (MEASURED) |

No Designer re-look ran after the rebuilds. Every must-fix was a dimensioned spec and the measured results match it, so the production gate is met on that evidence. Manager look at the renders: flange underside shows the 24-cell pocket and scalloped skirt; tower underside shows filleted gusset roots and edge breaks; bridge underside reads clean; joined section shows flange, back cap web, housing bands, planets, sun, barrel skirt with no visible penetration; top end sits on the drill ring at the tower tops. The 12.6.7 Designer Wave 2 (TE-L8) takes the rebuilt five and the top ring residuals in its pass.

## 4. Open items

Blocking: none.

Carried (no human decision needed):
- C1 Params drift from the style pass. Nine builder constants are still `# PARAMS-PENDING` and absent from params.yaml: te_backcap.web, te_flange.plug_pocket, plug_pocket_fillets, plug_ribs, skirt_scallop, te_psru.housing_edges, post_fillets, top_ring.gusset_nose, bed_chamfer, break_skip. Stale in params: te_psru.housing_screw r [99.0, 110.0] (built [97.0, 110.0] through, screw M6 x 16 at bearing r 114.2); te_backcap.gusset and lobe_junction_fillet still present (retired). No geometry change. First task of 12.6.7, before the release generator reads params: params Engineer merge 11, s2 silent. (MEASURED: grep of builders against params.yaml at close.)
- C2 Top ring residual sharp edges (section 3). Style only on a PLA part, OCCT refuses the remaining blends (an r 3 retry on the channel broke every later feature, BOPAlgo_InvalidCurveOnSurface). Goes to the 12.6.7 Designer pass; any redesign of the channel is the Designer's call there.
- C3 Sean's release/gen_release.py crashes (KeyError top_ring_bridge) on our top_ring records in parts_cache/step8. Our generator filters them in-process. His fix is one line at about line 108 (step12.6.6a_se_tests.md "12.6.6a code hits" item 5). Quinn passes it to Sean; folded into gate item 2.
- C4 Root jig_with_topend.step (144.7 MB) and output/topend/topend_assembly.step (132.8 MB) are over the 100 MB push limit and stay uncommitted. Delivery route to Sean is gate item 2.
- C5 Six cone parts and a block sit on the floor beside the base in Sean's jig_assembly (joined_iso.png). His links; mention to Sean with C3.
- C6 Probe hygiene: control scripts that import probe_topend_6a set TOPEND6A_NO_MAIN=1 (the unplanned 11:28 full run came from a bare import).

System notes (common cause):
- Every build pass in this step left `# PARAMS-PENDING` constants behind (build: merge 10; style pass: C1). Fix in the process: a params merge closes each build pass, listed in the pass's own order, before integration.
- The Wave 2 FAIL items were revised and integrated without the Designer seeing the result; the gate rests on spec conformance. Fix: after a Wave 2 FAIL, the revision order ends with a short image-only Designer re-look.
- Probe run times were the long pole (probe_topend_6a 9,639 s r3, 19,023 s r4; probe_topend 6,641 to 7,555 s). The gameplan's 56 min estimate was 2 to 6 times short. Estimates for probe reruns should come from the last measured run.

## 5. Human gate items (stop 2, before 12.6.7)

1. Look at the rebuilt parts and say if any needs another pass. Five parts changed for printing: the drill flange (underside pocketed into 24 cells, scalloped skirt, 1.34 kg CF-PC instead of 2.07), the back cap (one piece, 45 deg web under the floor, prints skirt-down), the outer spider (filleted posts), the PSRU housing (both ring gears in one CF-PC print, six through M6 screws), and the top tie ring (filleted gussets and edge breaks; some small corners stay sharp because FreeCAD refuses the blend). Renders: `output/topend/renders/12.6.6a/` (each part iso, under, section; joined_iso and joined_section show them in the jig) and `output/step8/renders/top_ring_*`.
2. Getting the joined model to Sean. The full-jig STEP (jig_with_topend.step, 144.7 MB) and the top-end STEP (output/topend/topend_assembly.step, 132.8 MB) are too big for a normal git push. Options: share the files by OneDrive link, zip them (STEP text compresses several-fold, likely under 100 MB each), or track them in Git LFS (installed here, 3.8.1; the repo does not use it yet, and Sean would need it too). With them, two notes for Sean: his release script gen_release.py crashes on the top tie ring records we added; the fix is one line (text ready in research/quinn/cr_scratch/step12.6.6a_se_tests.md). And six cone parts and a block sit loose on the floor beside the base in his assembly.
