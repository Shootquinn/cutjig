# Step 12.3 placeholders

Every solid that is an ASSUMED envelope, a Step 7 base part or a declared simplification (rotated copies listed with their c row), plus the 12.3 items not drawn. List only; no design here (Detail 12.3 item 5).

## Placeholders

| Id | What it is | Owner | Proposed step |
|---|---|---|---|
| `collet` | Step 7 clamped Kd1 collet model (radius -0.30 vs S1) | Quinn (Step 7 models) | Step 8 part models |
| `core_750` | 0.75 m core as a depth-only containment cylinder (rule 2 (d)) | Quinn (3D model form) | none needed: process item, not a part |
| `drill_bevel` | drill bevel as a gear blank at its tip diameter (rule 4) | Sean (S1/S3 gear rows) | detail CAD after the handoff |
| `holder` | Step 7 Kd1 holder model (carries the collar) against its S1 row | Quinn (Step 7 models) | Step 8 part models |
| `iris_bevel` | iris bevel as its revolved half-section with the tooth rim (rule 4) | Sean (S3) | detail CAD after the handoff |
| `iris_envelope` | ASSUMED envelope for the iris (annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band) | other developer (iris), via Quinn | iris design handoff; replace the envelope with the iris model |
| `iris_pinion_a` `iris_pinion_b` `iris_pinion_c` | iris pinions as the revolved S3 trapezoid (rule 4), a and b the same | Sean (S3) | detail CAD after the handoff |
| `liftmotor_a` `liftmotor_b` `liftmotor_c` | lift motors as the liftmotor.body frame box (rule 4), a and b the same | Sean (S2/S3) | detail CAD after the handoff |
| `liftmotor_pilot_a` `liftmotor_pilot_b` `liftmotor_pilot_c` | lift-motor pilot inside the body box (rule 4); copies a, b | Sean (S3) | detail CAD after the handoff |
| `liftmotor_shaft_a` `liftmotor_shaft_b` `liftmotor_shaft_c` | lift-motor shaft inside the body box (rule 4); copies a, b | Sean (S3) | detail CAD after the handoff |
| `pinion_a` `pinion_b` `pinion_c` | drill pinions as the revolved S6 trapezoid (rule 4), a and b the same | Sean (S6) | detail CAD after the handoff |
| `receiver` | Step 7 receiver model (no D200 shoulder; spigot included) against its S1 row; cross-sketch rows | Quinn (Step 7 models) | Step 8 part models: add the shoulder, re-place |
| `ring` | ring as a depth-only containment cylinder (rule 2 (d)): no bore, lobes or ears in the form | Sean (S1/S6 ring section) | detail CAD after the handoff |
| `screw_a` `screw_b` `screw_c` | jackscrews as cylinders at the major diameter (rule 4), a and b the same | Sean (S3) | detail CAD after the handoff |
| `spider_joint_envelope` | ASSUMED envelope for the spider-to-inner-barrel joint (disc to the barrel socket floor) | other developer (spider joint), via Quinn | spider joint design handoff |
| `stabilizer_ring` | stabilizer ring section without the roller pockets r 100 to 112, the three link holes D9 and the ear-root bolt patterns | Sean (S6) | detail CAD after the handoff; holes per Detail 12.3 R1 section 8 |
| `wingnut` | Step 7 wing nut model (span 190.28 vs S1 230.00) | Quinn (Step 7 models); Sean says which governs | Step 8 part models |
| `gear_guard_1` `gear_guard_2` `gear_guard_3` | mesh pinch points unguarded after the guard deletion; no drive-enable interlock | Quinn (operating rule or guard at the build) | handoff note to Sean (Systems Engineer 12.3 section 2) |
| `stab_ear_a` `stab_ear_b` `stab_ear_c` | two-blade radial flexure under each ear root (0.5 x 20 spring steel) not drawn; ear drawn as solid plate | Quinn (12.3 design) | detail CAD of the stabilizer bracket after the handoff |
| `receiver_seat` | the two 30 x 30 x 3 hanger angles and 4 x M6 into the support slots not drawn; 4 x M5 shoulder holes not drawn | Quinn (12.3 design); Sean draws the seat in S2/S4 | sketch revision by Sean |
| `stab_carriage_a` `stab_carriage_b` `stab_carriage_c` | HGH15CA blocks drawn as 61.4 boxes over the rail (catalogue length; kit listing 41.4); ninth block to buy | Quinn (measure on arrival) | assembly: measure the kit blocks |
| `descent_arm` `descent_arm_b` `descent_arm_c` `descent_stop_post` `descent_stop_post_b` `descent_stop_post_c` | re-tied in the 12.3 design layer only (arm under the cut rail, posts up to the raised pads) | Sean (S1/S2/S6 rows) | sketch revision by Sean |
