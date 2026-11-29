# Step 12.1b item 5: loads and coaxiality under configuration (A) (The Engineer, 2026-11-29)

## Corrections to the brief

1. R12: the barrel-to-cap joint term is withdrawn from both bases. The terms for tube straightness and cap/flange face runout (test plan T12b-7) are withdrawn as well, since R12 lists top-end terms only.
2. T12b-4 says the W row reproduces 227.0 N on the inner bushing. 227.0 N is the fit's W+T value, hypot(110.2, 21.8) x 2.02 (DERIVED). W alone gives 222.6 N (DERIVED). Row WT reproduces 227.0 N exactly (DERIVED).
3. The fit's chain (i) has the box bearing on the lobe. The inner bushing plate (r 178.83 to 188.83, DECLARED fit) sits on the ring hub inside r 200, so the box has two supports: the hub at r 183.83 and the lobe at r 254.83 (motor plate) (DERIVED). The lobe arm is 54.83, measured from r 200 to the motor plate support (DERIVED). The fit's r 262 is the lobe edge.
4. No box-to-ring fasteners or pinion-to-stub fixing are on file. Declared here: 4 x M5 class 8.8 per box (2 at the hub, 2 at the lobe); a Ø3 cross pin from pinion hub to stub; bushing flange OD 20 (ASSUMED).
5. R14: the torque loop stops at the output spider face. No case or member goes past it.

## Findings

1. **W, WT, WTI: every member passes at SF 2 (DECLARED).** Worst metal: drill inner bushing 1.89 MPa against 14, ratio 0.135, PV 0.214 against 1.75 (DERIVED; limits ASSUMED). Worst overall: drill pinion root 5.29 MPa against 25 (CF-PC 50 ASSUMED, halved), 0.211 (DERIVED). Motor rows read 1.00 by definition (R4 cap 0.556 N m; 12.1a bound 0.59 N m).
2. **F (933 N, 311 N per iris pinion, DERIVED): no member yields.** Worst: iris inner bushing 647 N, 5.39 MPa against 14, 0.385; PV 0.61 recorded (DERIVED).
3. **L = 100 N at the tip (Detail 2 item 3(a), ASSUMED) exceeds the top end as drawn.** The meshes are the only lateral location.
   - The 89.6 N m moment unloads one drill pinion at L 28.2 N steel / 21.0 N CF-PC (DERIVED). Above that the flange is held through the race and iris pinions across 0.327 clamp play (iris backlash 0.10 ASSUMED, race play 0.10 DECLARED Loftsman, iris bushing clearance; DERIVED).
   - Lateral stiffness is motor holding stiffness, 131.8 N/mm (DERIVED; 50-tooth torque-angle model ASSUMED). NEMA 23 holding is exceeded at L 46.1 N cutting, 67.3 N idle; at 100 N demand is 1.38 N m against 0.556, ratio 2.49 (DERIVED).
   - Member stresses still pass; tooth root 22.8 MPa, 0.91 (DERIVED).
4. **The 12-thick ring is 92 percent of each pinion support's vertical compliance**, 1.34e-3 of 1.45e-3 mm/N (DERIVED; straight beam on the 355.1 screw chord, model ASSUMED).
5. **Coaxiality as drawn (DERIVED):** (a) 0.958 at W+T against 0.047, **FAIL**. (b) 0.896 at W+T **PASS** against 1.29; 6.35 at W+T+I+L **FAIL**. Chain form 1.349 / 6.81, FAIL.
6. **Fix: stabilizer ring on the outer barrel at z_F -840 (tip + 88.5), three eccentric rollers, stiffness at least 22.5 N/µm (DERIVED).** At 50 N/µm: (a) 0.034 at W+T, 0.044 at W+T+I+L; (b) 0.559, chain form 1.012 (DERIVED). Both pass.
7. **Outside the R12 term set, for Sean (S2):** two Ø20 guide rods over 1910.5 let the ring move 1.16 (ends fixed) to 4.62 mm (ends pinned) under 100 N (DERIVED; fixity ASSUMED), more than the 0.79 allowance in (b).

## Method and load cases

`step12.1b_loads/loads.py` writes `loads.json`; `loads.log` ends `SENTINEL loads.py done`, 02:50:09; prior outputs `loads_run1.json`, `loads_run2.json`; `table.py` builds the summary table. `MEMBERS` takes the (A) stems of `fit_r6.ring_bodies` plus the `SUP` items; `TERMS` and `TORQUE_LOOP` are module-level for T12b-4, -6, -7.

| Tag | Case | Per pinion | Source |
|---|---|---|---|
| W | drill weight 330.5 N steel / 245.6 N CF-PC | 110.2 / 81.9 N vertical, two-flank; pinion thrust V tan γ 18.4 N | DERIVED, fit r6 |
| T | R4 cap, 10 N m at drill | 0.556 N m, 21.8 N tangential (holding cap bounds every drill-pinion tangential) | DERIVED, R4 |
| I | rod hold 10.62 N m (R12 bound) | iris pinion 23.1 N tangential, 8.3 N separating, 1.4 N thrust | DERIVED, 12.1a |
| L | 100 N at the tip, lever 896.5 | ΔV ±390 N at the mesh couple; 100 N lateral at the meshes | ASSUMED Detail 2 item 3(a); DERIVED |
| F | lift stall 933 N | iris pinion 311 N vertical plus I | DERIVED, fit r6 |

Coexisting combinations: W, W+T, W+T+I, W+T+I+L, F+I. Models: stub overhung 30.63 on a 30 span; box on hub and lobe supports with all masses at their stations (fit r6, ASSUMED); lobe cantilever 60 x 12; ring 70 x 12 on the screw chord.

## Drive torque loop

All pairs class C; named faces in `TORQUE_LOOP`.

| Branch | Path |
|---|---|
| Drive | NEMA 23 rotor → jaw coupling → Ø12 stub → Ø3 pin → drill pinion → drill mesh → drill bevel flange → 12 x M6 clamp on cap aft face z_F 0 → back cap → barrel-to-cap joint (bond, 6 x Ø4 dowels) → outer barrel → cutter → kerf → core → collet → holder cone → receiver → base plate → frame → screw anchors → jack screws → nuts → ring → lobe → support box → motor plate → NEMA 23 stator |
| Iris | NEMA 17 rotor → coupling → stub → iris pinion → iris mesh → iris bevel → iris flange → Ø3 dowel → rod → hex slip joint → sun shaft → input stage (free carrier) → output stage → output spider face z_F -114.30: **interface, other developer (R14)** |
| Reaction | PSRU ring gears → back cap → 12 x M6 → drill bevel flange → drill mesh → drill pinion → stub, bushings, plates → support box → motor plate → NEMA 17 stator |

The drive branch closes on its own stator; the iris branch closes through the reaction branch.

## Coaxiality

Terms at the tip, with pivot at the drill mesh plane and lever 896.5 (DERIVED). A pinion-height difference δz maps to the tip by 896.5 / (1.5 x 153.2) = 3.90 per mm (DERIVED).

| Term | Frame | Input | Tip, mm | Tag, source |
|---|---|---|---|---|
| Bevel axial runout | drill (orbit) | Fr 0.05 | 0.146 | ASSUMED, ISO 17485 grade 8 class, not on disk |
| Bevel radial eccentricity | drill (orbit) | Fr 0.05 | 0.025 | ASSUMED, same |
| Pinion angle error | ring, cyclic | 5 % of 1.8 deg, 0.040 tangential | 0.027 | ASSUMED, stepper step accuracy class |
| Bushing clearance difference | ring, static | 0.016 to 0.052 (F7/h7) | 0.213 | ASSUMED, ISO 286 |
| Tooth thickness difference | ring, static | 0.05 x 1.39 | 0.271 | ASSUMED, ISO 23509 class; fit r6 |
| Pinion axis height | ring, static | ±0.02 bore position | 0.156 | ASSUMED |
| Pinion axial position | ring, static | 0.10 x tan γ | 0.065 | ASSUMED |
| Wear difference | ring, static | 0.01 x 1.39 | 0.054 | DECLARED, B1 case |
| L response, as drawn | ring, Δ W→W+T+I+L | 100 N | 4.18 elastic + 1.28 clamp play | DERIVED |
| Barrel bending, L, 800 from cap | drill-side | 100 N | 0.060 | DERIVED, E 68.9 GPa ASSUMED |

Sums: e_rot 0.171, cyclic 0.027, e_static 0.760 (DERIVED).

The two bases:
- (a) = e_static + e_rot + cyclic, plus the L response.
- (b) = 0.50 + 2(e_rot + cyclic) + Δe_static. Under U12 the funnel absorbs the static terms.

T + I add equal tangential load on all three pinions. They move nothing laterally; Δe from W to W+T+I is 0 (DERIVED).

**Stabilizer ring.** The rollers carry L. The top end keeps only the three-point tilt, and every tilt term reaches the tip scaled by (z_s - z_tip) / 896.5 (DERIVED). The rollers are set with the tip indicated on the ring axis: residual 0.010, plus 0.010 band roundness (both ASSUMED).

| z_s | k_s N/µm | e_a W+T | e_a W+T+I+L | e_b | Roller N | NEMA 23 N m | ΔV pinion N |
|---|---|---|---|---|---|---|---|
| -540 | 20 | 0.083 | 0.364 | 0.927 | 143.8 | 0.537 | 72.2 |
| -740 | 20 | 0.051 | 0.099 | 0.630 | 119.1 | 0.333 | 23.1 |
| -840 | 20 | 0.034 | 0.048 | 0.562 | 108.3 | 0.244 | 9.2 |
| -840 | 50 | 0.034 | 0.044 | 0.559 | 108.4 | 0.245 | 8.8 |

All DERIVED. The stabilizer is sized as follows (DECLARED here):
- **Ring:** steel, carried on three hangers from the ring lobes past the cap (r ≥ 130), down to z_F -840.
- **Rollers:** three Ø19 stud track rollers at θ 30/150/270, each with an eccentric stud. Static rating 3 kN or more (ASSUMED; catalog not on disk). The most any one roller sees is 108 N under L (DERIVED).
- **Band:** a 6061 band Ø160 x 20 bonded to the outer barrel and turned in place.
- **Adjustment:** the eccentrics are set with a dial indicator on the tip, rotating the drill on its own meshes. Re-set after wear.

What it changes:
- **R6:** stack unchanged; adds band, ring and three hangers; the drill is located at the meshes and the stabilizer.
- **Race:** L no longer reaches the clamp. Pinion ΔV 8.8 N against 110.2 N lift-off, so race and iris pinions carry I and F only (DERIVED).
- **Fit:** hangers from z_F -88 to -840; the ring at z_A 273 at capture_end, 88 above the stop height 184.84 (DERIVED). Re-run T12a-4, -11, -18 and the fit pairs.
- **Open:** 22.5 N/µm through about 750 mm of hanger needs a braced design (DERIVED).

## Summary table

Rows show the governing normal case (W, W_cf, WT, WTI), WTIL as drawn where its ratio is at least 0.1, and F. Values are DERIVED. Ratio = value / allowable; the allowable is yield / 2 for normal cases and yield for F.

| Case | Member | Quantity | Value | Allowable | Ratio | Tag | Allowable source |
|---|---|---|---|---|---|---|---|
| WTI | bplate_out | in-plane direct (bushing loads) | 0.233 MPa | 138.0 | 0.002 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | bplate_out | in-plane direct (bushing loads) | 0.545 MPa | 276.0 | 0.002 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| WTI | column | out-of-plane bending at ring top (thrust) | 1.053 MPa | 138.0 | 0.008 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | column | out-of-plane bending at ring top (thrust) | 7.232 MPa | 276.0 | 0.026 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| WT | coupling_d | torque | 0.556 N m | 1.5 | 0.371 | DERIVED; allow ASSUMED | jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk |
| WTIL | coupling_d | torque | 0.556 N m | 1.5 | 0.371 | DERIVED; allow ASSUMED | jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk |
| F | coupling_d | torque | 0.0 N m | 3.0 | 0.0 | DERIVED; allow ASSUMED | jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk |
| WTI | coupling_i | torque | 0.59 N m | 1.5 | 0.393 | DERIVED; allow ASSUMED | jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk |
| WTIL | coupling_i | torque | 0.59 N m | 1.5 | 0.393 | DERIVED; allow ASSUMED | jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk |
| F | coupling_i | torque | 0.59 N m | 3.0 | 0.197 | DERIVED; allow ASSUMED | jaw coupling Ø25 class (Lovejoy L-050 rating), catalog not on disk |
| WT | drill_hub | Ø3 cross pin shear, hub to stub | 3.277 MPa | 189.0 | 0.017 | DERIVED; allow ASSUMED | hardened dowel, 0.577 x 655 (4140 Sy, Loftsman r6 rod basis) |
| F | drill_hub | hub face on bushing flange (Ø12-20) | 0.0 MPa | 14.0 | 0.0 | DERIVED; allow ASSUMED | same as bush_p |
| WT | drill_pinion | Lewis root stress (Y 0.296) | 5.287 MPa | 25.0 | 0.211 | DERIVED; allow ASSUMED | CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle |
| WTIL | drill_pinion | Lewis root stress (Y 0.296) | 22.768 MPa | 25.0 | 0.911 | DERIVED; allow ASSUMED | CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle |
| F | drill_pinion | Lewis root stress (Y 0.296) | 0.0 MPa | 50.0 | 0.0 | DERIVED; allow ASSUMED | CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle |
| WTI | iris_hub | Ø3 cross pin shear, hub to stub | 3.478 MPa | 189.0 | 0.018 | DERIVED; allow ASSUMED | hardened dowel, 0.577 x 655 (4140 Sy, Loftsman r6 rod basis) |
| F | iris_hub | hub face on bushing flange (Ø12-20) | 0.265 MPa | 14.0 | 0.019 | DERIVED; allow ASSUMED | same as bush_p |
| WTI | iris_pinion | Lewis root stress (Y 0.296) | 0.743 MPa | 25.0 | 0.03 | DERIVED; allow ASSUMED | CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle |
| WTIL | iris_pinion | Lewis root stress (Y 0.296) | 13.288 MPa | 25.0 | 0.532 | DERIVED; allow ASSUMED | CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle |
| F | iris_pinion | Lewis root stress (Y 0.296) | 14.679 MPa | 50.0 | 0.294 | DERIVED; allow ASSUMED | CF-PC tensile, worst gear material pending item 7 (3d); datasheet would settle |
| W | mplate | out-of-plane bending, motor weight | 1.264 MPa | 138.0 | 0.009 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | mplate | out-of-plane bending, motor weight | 1.264 MPa | 276.0 | 0.005 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| WTI | nema17 | shaft torque vs 12.1a hold bound | 0.59 N m | 0.59 | 1.0 | DERIVED; allow DERIVED | 12.1a bound: rod 10.62 = 3 x 0.59 x 6 (R12) |
| WTIL | nema17 | shaft torque vs 12.1a hold bound | 0.59 N m | 0.59 | 1.0 | DERIVED; allow DERIVED | 12.1a bound: rod 10.62 = 3 x 0.59 x 6 (R12) |
| F | nema17 | shaft torque vs 12.1a hold bound | 0.59 N m | 0.59 | 1.0 | DERIVED; allow DERIVED | 12.1a bound: rod 10.62 = 3 x 0.59 x 6 (R12) |
| WT | nema23 | shaft torque demand vs holding at R4 cap | 0.556 N m | 0.556 | 1.0 | DERIVED; allow DERIVED | R4 cap: 10 N m / (3 x 6); recheck r6 H11 |
| WTIL | nema23 | shaft torque demand vs holding at R4 cap | 1.382 N m | 0.556 | 2.485 | DERIVED; allow DERIVED | R4 cap: 10 N m / (3 x 6); recheck r6 H11 |
| F | nema23 | shaft torque demand vs holding at R4 cap | 0.0 N m | 0.556 | 0.0 | DERIVED; allow DERIVED | R4 cap: 10 N m / (3 x 6); recheck r6 H11 |
| W | ring | plate between screws, SS beam chord 355.1 | 7.738 MPa | 138.0 | 0.056 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | ring | plate between screws, SS beam chord 355.1 | 14.953 MPa | 276.0 | 0.054 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| WT | stub_d | bending at inner bushing | 20.275 MPa | 265.0 | 0.077 | DERIVED; allow ASSUMED | 1045 cold drawn Sy, ASTM A108; not on disk |
| WTIL | stub_d | bending at inner bushing | 90.409 MPa | 265.0 | 0.341 | DERIVED; allow ASSUMED | 1045 cold drawn Sy, ASTM A108; not on disk |
| F | stub_d | bending at inner bushing | 0.0 MPa | 530.0 | 0.0 | DERIVED; allow ASSUMED | 1045 cold drawn Sy, ASTM A108; not on disk |
| WTI | stub_i | bending at inner bushing | 4.433 MPa | 265.0 | 0.017 | DERIVED; allow ASSUMED | 1045 cold drawn Sy, ASTM A108; not on disk |
| WTIL | stub_i | bending at inner bushing | 52.208 MPa | 265.0 | 0.197 | DERIVED; allow ASSUMED | 1045 cold drawn Sy, ASTM A108; not on disk |
| F | stub_i | bending at inner bushing | 57.799 MPa | 530.0 | 0.109 | DERIVED; allow ASSUMED | 1045 cold drawn Sy, ASTM A108; not on disk |
| WT | bush_d_in | pressure | 1.891 MPa | 14.0 | 0.135 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WTIL | bush_d_in | pressure | 8.433 MPa | 14.0 | 0.602 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| F | bush_d_in | pressure | 0.0 MPa | 14.0 | 0.0 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WT | bush_d_out | pressure | 0.955 MPa | 14.0 | 0.068 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WTIL | bush_d_out | pressure | 4.26 MPa | 14.0 | 0.304 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| F | bush_d_out | pressure | 0.0 MPa | 14.0 | 0.0 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WTI | bush_i_in | pressure | 0.413 MPa | 14.0 | 0.03 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WTIL | bush_i_in | pressure | 4.87 MPa | 14.0 | 0.348 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| F | bush_i_in | pressure | 5.391 MPa | 14.0 | 0.385 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WTI | bush_i_out | pressure | 0.209 MPa | 14.0 | 0.015 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WTIL | bush_i_out | pressure | 2.46 MPa | 14.0 | 0.176 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| F | bush_i_out | pressure | 2.724 MPa | 14.0 | 0.195 | DERIVED; allow ASSUMED | sintered bronze catalog class, fit r6 l.187; bushing catalog would settle |
| WT | side_plate_a | in-plane shear tying plates | 0.044 MPa | 79.626 | 0.001 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | side_plate_a | in-plane shear tying plates | 0.081 MPa | 159.252 | 0.001 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| WT | side_plate_b | in-plane shear tying plates | 0.044 MPa | 79.626 | 0.001 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | side_plate_b | in-plane shear tying plates | 0.081 MPa | 159.252 | 0.001 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| W | box_bolts | tension per bolt (worst support) | 11.569 N | 4118.0 | 0.003 | DERIVED; allow ASSUMED | M5 class 8.8 proof 580 MPa x 14.2 mm2, ISO 898-1, not on disk |
| F | box_bolts | tension per bolt (worst support) | 222.568 N | 8236.0 | 0.027 | DERIVED; allow ASSUMED | M5 class 8.8 proof 580 MPa x 14.2 mm2, ISO 898-1, not on disk |
| W | lobe | cantilever r 200 to 254.83 bending | 0.881 MPa | 138.0 | 0.006 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |
| F | lobe | cantilever r 200 to 254.83 bending | 6.174 MPa | 276.0 | 0.022 | DERIVED; allow ASSUMED | 6061-T6 Sy; ASM Handbook vol 2 / MatWeb, not on disk |

Deflections (DERIVED): drill stub at pinion 0.0105 (WT), 0.047 (WTIL); lobe tip 0.0021 (W), 0.015 (F); ring 0.197 (W, uniform) and 0.38 (F).

Word count (prose, tables excluded; script count of non-table lines): 1127

## Systems Engineer review
