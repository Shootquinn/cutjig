# Step 12.3 sub-step 2b: PVC hanger with printed PLA Y ends (The Engineer, 2026-12-06)

## Findings

1. **Lateral stiffness at the roller plane: 0.352 N/um, band 0.253 to 0.466 (DERIVED).** Ring or no ring, the same value. Drift under 100 N: 284 um, band 215 to 395 (DERIVED).
2. **No mid-span ring.** The ring's stiffness gain is 1.0000 with pinned nodes and 1.042 with fully fixed nodes (DERIVED, 3D frame). Buckling margin without it is 16.8 (DERIVED).
3. **The pipe sets the stiffness.** It carries 82 percent of strut compliance and the Y ends carry 18 percent (DERIVED). PVC E is the band driver.
4. **Creep and softening pass.** Sustained strut tension is 10.6 N (0.026 MPa in the pipe) (DERIVED). PLA HDT is 55 C against a 35 C maximum environment (ASSUMED / DECLARED).
5. **Clearances grow at every G pair.** Every Y lies inside the run-7 D48.3 strut cylinder (MEASURED, Monte Carlo, 0 points outside). Least: anchor_a/b 14.77 against g_min 10 (DERIVED from run 7 13.52).
6. **W changes by -21.67 kg.** The steel hanger set was 26.39 kg (struts 19.68, ends 5.55, top nodes 0.87, bottom cheeks 0.30). The PVC set is 4.72 kg (DERIVED). S3 `load_cases.W_kg` and every lift-load reader carries the old figure. That is for the orchestrator.
7. **Top node nuts.** The nuts and heads on the ring top sit inside the support box at r 235, t ±12, under the pinion stub and coupling. Their height clearance is not on file. The rebuild measures it.

Scripts: `step12.3_hanger/hanger_pvc.py` → `hanger_pvc.json` (log ends `SENTINEL hanger_pvc.py done`); `overlay_keys.py` → `overlay_keys_candidate.yaml`. Geometry from params + proposed_params via `sketch_loader`; loads from `step12.1b_loads/loads.py` `lateral_solve`.

## 1. Pipe and materials

| Item | Value | Tag | Source |
|---|---|---|---|
| Pipe | 1 in Sch 80 PVC, OD 33.40, min wall 4.55, OD tol ±0.10 | DECLARED | ASTM D1785. CONFIRMED against engineeringtoolbox D1785 table and a PS-21-70 sheet (OD 1.315, min wall 0.179, 630 psi at 73 F) |
| A, I | 412.4 mm2, 43,972 mm4 | DERIVED | nominal section |
| PVC E | 2758 MPa (hot, 35 C: 2480; high 3300) | DECLARED (bands ASSUMED) | ASTM D1784 cell class 12454 min tensile modulus 400,000 psi. NOT CONFIRMED online |
| PVC density, strength, DTUL | 1.40 g/cm3, 48.3 MPa, 70 C | DECLARED | D1784 12454 |
| PLA E (printed, 100 %) | 2800 MPa (band 2000 to 3500) | ASSUMED | raster-direction printed PLA; bulk 3.5 GPa |
| PLA strength XY / Z | 40 / 15 MPa | ASSUMED | printed PLA, layer adhesion about 40 % |
| PLA sustained limit, HDT | 3 MPa, 55 C | ASSUMED | creep threshold at 20 to 35 C; HDT 0.45 MPa 52 to 58 C |
| Epoxy design lap shear | 2.0 MPa | ASSUMED | 2-part structural epoxy on abraded PVC and PLA, catalogue 7 to 15 MPa, derated |
| Bolts | M8 8.8 (As 36.6, proof 580), M5 8.8 | DECLARED | ISO 898-1 |
| Environment | indoor shop, 5 to 35 C, no direct sun | DECLARED | this file |

## 2. PLA Y ends

One Y per node, six in all. Node points are the spec `ends` points (top: ring underside at r 235; bottom: node-block top at r 140). Each Y is the union of two solid cylinders R 22.9 on the two strut axes. Each cylinder runs from the node point to the socket mouth and is trimmed by the node face. The bolt axis passes through the node point, so strut forces put no moment on the joint.

| Item | Top Y | Bottom Y | Tag |
|---|---|---|---|
| Included angle between its struts | 18.63 deg | 31.54 deg | DERIVED |
| Node point to socket bottom (bores 33.8 + web 3 apart) | 114 | 68 | DERIVED |
| Socket bore × depth, wall | 33.8 × 45, 6 (OD 45.8) | same | DECLARED |
| Socket mouth from the node point | 159 | 113 | DERIVED |
| Retention | epoxy bond plus 1 × M5 8.8 cross bolt per socket, through socket and pipe, match-drilled at squaring | same | DECLARED |
| Node bolt (R-b, modelled) | 2 × M8 × 30 8.8, down through the ring at (r 235, t ±12), head and washer on the ring top | 2 × M8 × 60 8.8, up through the stabilizer ring and node block at (r 128, r 152, t 0) | DECLARED |
| Nut plate | steel 5 × 24 × 46, two M8 tapped holes, captured 8 above the node face (print pause) | same | DECLARED |
| Bolt torque | snug, 2 N m, thread-locked; no friction credit | same | DECLARED |
| PLA volume, print time each | 334 cm3, 16.7 h | 223 cm3, 11.2 h | DERIVED (volume Monte Carlo; rate ASSUMED 20 cm3/h) |

Print orientation: the strut plane lies on the bed. Strut axial load and the node-bolt pull both run along the rasters, so no load path crosses the layers in tension. The pad face is 77 deg to the bed and is printed with support. Bolt holes are printed as teardrops.

The joint does not rely on preload. Strut tension pulls the hub PLA onto the far side of the nut plate. Compression pushes the 8 mm clamp layer onto the node face. Both paths load PLA in compression only. Horizontal load goes from bolt shank to nut plate to the plate pocket wall.

The steel node blocks stay, each drilled 2 × Ø9. The clevis cheeks and steel top-node blocks are deleted.

## 3. Mid-span ring

If fitted, the section would be a hexagon of 3/4 in Sch 80 PVC chords (OD 26.67, wall 3.91, DECLARED D1785) bonded into printed split saddles at strut mid-height, 2 × M5 clamps each. Chords alternate 121.2 and 203.5 long, inner chord at r 128.7 (DERIVED, half the opposing node chords).

Not fitted. Frame model (rigid ring joints, upper bound): gain 1.0000 with pinned nodes, 1.042 fully fixed. The hexapod is statically determinate, so the ring works only through strut bending. Buckling does not need it (4 (ii)). `hanger.ring_fitted: false`; no `mid_ring` rows.

## 4. Checks

### Stiffness and drift

| Case | k (N/um) | Drift 100 N at roller (um) | Drift W+T (um) | Drift W+T+I+L (um) | Tag |
|---|---|---|---|---|---|
| no ring | 0.3517 (band 0.253 to 0.466) | 284 (215 to 395) | 0 | 285 (215 to 396) | DERIVED |
| ring | 0.3517 (band 0.253 to 0.466) | 284 (215 to 395) | 0 | 285 (215 to 396) | DERIVED |

(i) Basis: 1 / k_strut = pipe_length / (E A) + C_top + C_bot, k_lat = 3 k_strut (h / L)^2 × 0.9714. The factor is the six-DOF stabilizer tilt with the load at the roller plane, 30 below the bottom-node plane. The 3D frame with pinned nodes agrees within 0.01 %. pipe_length is 568.47 (strut 750.47 less 114 and 68).

Per-end compliance (mm/N): socket 3.05e-5, PLA arm and hub 2.90e-5 (top) / 1.91e-5 (bottom), clamp layer 1.9e-6, bolts 2.0e-6, bond line 4e-8. The mean gives `hanger.stiffness_joints` 17.09 N/um per end. The band varies PVC E (2480 hot to 3300), PLA E (2000 to 3500) and end compliance (×2 to ×0.5) together.

`hanger.stiffness_struts` (full node-to-node pipe, no joints) is 0.338, below 0.352, because the Y arm is stiffer than the pipe it replaces.

W+T and W+T+I put no lateral load on the stabilizer (12.1b: T and I are equal tangential loads). The W+T+I+L roller load is 100.29 N, from `lateral_solve` at k 0.352. At that k the tip moves 0.317 mm, pinion ΔV is 37.5 N against 110.2 N lift-off, and NEMA 23 demand is 0.177 N m (DERIVED). These are for the Systems Engineer's requirement, not judged here.

(ii) Buckling and joints. Statics, load swept over azimuth in 5 deg steps, with W_stab 61.1 N (stabilizer less cheeks, plus bottom hardware and the lower half of the hanger):

| Check | Demand | Capacity | Margin | Tag |
|---|---|---|---|---|
| Strut buckling, no ring, K 1, L 750.47, E hot | 114.0 N compression (W+T+I+L) | 1911 N | 16.8 | DERIVED |
| Strut buckling, ring (L / 2) | 114.0 N | 7644 N | 67.1 | DERIVED |
| Socket bond pull-out | 135.1 N | 9444 N (45 × π 33.4 × 2.0) | 70 | DERIVED; allow ASSUMED |
| Cross bolt alone (bond failed) | 135.1 N | 1200 N (PLA socket bearing governs) | 8.9 | DERIVED; allow ASSUMED |
| Node bolts, tension | 270 N per node | 42.5 kN | 157 | DERIVED |
| Nut plate on PLA pocket | 1.12 MPa | 15 MPa (Z) | 13 | DERIVED; allow ASSUMED |

Slip: the bond is gap-free. A reversing load at the node moves between two PLA compression paths; lost motion is creep under 10.6 N, negligible.

(iii) Creep and softening. Sustained loads are the W tensions only. PVC 0.026 MPa, PLA arm 0.006 MPa, PLA hub 0.013 MPa, bond 0.002 MPa, against a 3 MPa PLA limit (DERIVED). PLA HDT 55 C against 35 C max gives 20 C margin. PVC DTUL is 70 C. Out of limits: direct sun or a closed vehicle (dark PLA reaches above 60 C). PVC E falls about 10 % at 35 C, and that is inside the band.

(iv) Clearances, analytic. Pipe radius drops 24.15 → 16.70 (+7.45). Each Y lies inside the run-7 strut cylinder of R 24.15 (+1.15 or more). Run-7 closest points mapped to strut, Y or pipe:

| Partner (g_min) | Run 7 | PVC (at least) | Where | Pose |
|---|---|---|---|---|
| anchor_a, _b (10) | 13.52 | 14.77 | bottom Y, 22 from node | start |
| descent_arm, _b, _c (10) | 45.04 | 46.29 | bottom Y | start |
| descent_stop, _b, _c (10) | 45.69 | 46.94 | bottom Y | start |
| descent_stop_post, _b, _c (10) | 47.70 | 48.95 | bottom Y | start |
| liftmotor_a, _b (10) | 128.02 | 135.47 | pipe | capture_end |
| roller_carrier_a, _b, _c (5) | 11.43 | 12.68 | bottom node face | all |

Node bolts and nuts lie outside the strut envelope and are not covered here. Bottom heads are under the stabilizer ring at r 128 and r 152; top nuts are on the ring top inside the box. The rebuild measures them. Ring clearances: not fitted.

(v) Cost and print time:

| Item | Qty | Cost USD | Print h | Tag |
|---|---|---|---|---|
| 1 in Sch 80 PVC, 10 ft stick (5 struts per stick at 562.5 cut) | 2 | 40 | | ASSUMED price |
| PLA, 2.07 kg net + 20 % waste | 2.5 kg | 50 | 83.6 | DERIVED mass; price and rate ASSUMED |
| Structural epoxy, 50 ml | 2 | 30 | | ASSUMED |
| M8 8.8 sets (×30 and ×60), M5 8.8 cross bolts | 12 + 12 | 15 | | ASSUMED |
| Steel flat 5 × 25, 0.3 m (6 nut plates) | 1 | 6 | | ASSUMED |
| Total | | about 141 | 83.6 (top 3 × 16.7, bottom 3 × 11.2) | |

Hanger set mass 4.72 kg (PVC 1.95, PLA 2.07, hardware 0.70) (DERIVED).

(vi) Length adjustment for squaring. Cut each pipe 562.47, which is nominal 568.47 less 2 × 3. That leaves a 3 mm seat gap per socket and ±6 mm per strut. To square:

1. Dry-assemble with all twelve sockets unbonded.
2. Set the stabilizer ring level and concentric to the ring axis (dial on the barrel band, rollers backed off).
3. Hold it with three spacer blocks.
4. Match-drill the M5 cross holes through the printed guide holes into each pipe.
5. Withdraw each pipe, bond it, and re-pin it.

After the bond: 0.5 mm steel shims under the bottom Y pad, and the roller eccentrics (±0.5) trim the barrel position.

## 5. Overlay key block

`step12.3_hanger/overlay_keys_candidate.yaml`, evaluated under the 12.3 layer; T12.3-3's failure function on it plus this file returns only "no human acceptance line".

| Key | Value | Unit | Status | Source |
|---|---|---|---|---|
| hanger.form | hexapod, 1 in Sch 80 PVC, PLA Y per node, 2 × M8, no ring | | DECLARED | Design Notes 26; section 2 |
| hanger.strut_od | 33.40 | mm | DECLARED | D1785 |
| hanger.strut_wall | 4.55 | mm | DECLARED | D1785 |
| hanger.youngs_modulus | 2758 | N/mm2 | DECLARED | D1784 12454 |
| hanger.pipe_density (new) | 1.40e-6 | kg/mm3 | DECLARED | D1784 |
| hanger.y_socket_bottom_top / _bottom (new) | 114 / 68 | mm | DERIVED | section 2 |
| hanger.y_socket_depth, y_socket_bore, y_socket_od (new) | 45, 33.8, 45.8 | mm | DECLARED | section 2 |
| hanger.length_adjust (new) | 3 | mm | DECLARED | 4 (vi) |
| hanger.pipe_length (new) | 568.473, expr strut_length - y_socket_bottom_top - y_socket_bottom_bottom | mm | DERIVED | 4 (i) |
| hanger.mass | 1.9484, expr strut_count π (od - wall) wall (pipe_length - 2 length_adjust) pipe_density | kg | DERIVED | no steel literal |
| hanger.end_fitting | PLA Y, bonded sockets + M5 cross bolt, captured nut plate, 2 × M8 | | DECLARED | section 2 |
| hanger.end_fitting_mass | 2.169 | kg | DERIVED | six Ys + M5s |
| hanger.top_node_mass | 0.30 | kg | DERIVED | nut plates + M8s; steel blocks and cheeks deleted |
| hanger.node_bolt (new) | 2 × M8 8.8 per node, positions as section 2 | | DECLARED | R-b |
| hanger.stiffness_joints | 17.086 | N/um | DERIVED | 4 (i) |
| hanger.roller_plane_factor (new) | 0.9714 | | DERIVED | six-DOF / formula |
| hanger.ring_stiffness_gain (new) | 1.00001 | | DERIVED | frame, pinned nodes |
| hanger.ring_fitted (new) | false | | DERIVED | section 3 |
| hanger.stiffness_struts | 0.338447 (expr unchanged) | N/um | DERIVED | re-set, PVC |
| hanger.stiffness_lateral | 0.351665, expr reads pipe_length, strut_od, strut_wall, youngs_modulus, stiffness_joints, roller_plane_factor | N/um | DERIVED | 4 (i) |
| hanger.stiffness_lateral_ring | 0.351669, same × ring_stiffness_gain | N/um | DERIVED | 4 (i) |
| stabilizer.stiffness_min | 0.10 PLACEHOLDER | N/um | ASSUMED | the orchestrator replaces it with the Systems Engineer's k_min; keep it ≠ 0.351665 |
| hanger.residual_stiffness_min | 0.139735 at the placeholder (expr unchanged) | N/um | DERIVED | recompute when stiffness_min is set |

Retired with the steel hanger: `hanger.joint_bolt`, `hanger.clevis_cheek_t`. `stabilizer.mass` 4.371 stands: the bottom M8 sets and nut plates (0.30) replace the bottom clevis cheeks (0.30).

Word count (script, tables excluded): 1187.

## Requirement and acceptance
