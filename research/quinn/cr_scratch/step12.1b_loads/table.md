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
SENTINEL table.py done
