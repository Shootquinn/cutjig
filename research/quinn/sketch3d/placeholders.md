# Step 12.4 placeholders

Every solid that is an ASSUMED envelope, a Step 7 base part or a declared simplification (rotated copies listed with their c row), plus the 12.3 items not drawn. List only; no design here (Detail 12.3 item 5).

## Placeholders

| Id | What it is | Owner | Proposed step |
|---|---|---|---|
| `collet` | Step 7 clamped Kd1 collet model (radius -0.30 vs S1), left where it was (12.4 ruling (a)) | Sean (receiver / collet redesign, Design Notes 28) | Sean's receiver / collet redesign |
| `core_750` | 0.75 m core as a depth-only containment cylinder (rule 2 (d)) | Quinn (3D model form) | none needed: process item, not a part |
| `drill_bevel` | drill bevel as a gear blank at its tip diameter (rule 4) | Sean (S1/S3 gear rows) | detail CAD after the handoff |
| `holder` | Step 7 Kd1 holder model (carries the collar) against its S1 row, left where it was (12.4 ruling (a)) | Sean (holder with the receiver redesign) | Sean's receiver / collet redesign |
| `iris_bevel` | iris bevel as its revolved half-section with the tooth rim (rule 4) | Sean (S3) | detail CAD after the handoff |
| `iris_envelope` | ASSUMED envelope for the iris (annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band) | other developer (iris), via Quinn | iris design handoff; replace the envelope with the iris model |
| `iris_pinion_a` `iris_pinion_b` `iris_pinion_c` | iris pinions as the revolved S3 trapezoid (rule 4), a and b the same | Sean (S3) | detail CAD after the handoff |
| `liftmotor_a` `liftmotor_b` `liftmotor_c` | lift motors as the liftmotor.body frame box (rule 4), a and b the same | Sean (S2/S3) | detail CAD after the handoff |
| `liftmotor_pilot_a` `liftmotor_pilot_b` `liftmotor_pilot_c` | lift-motor pilot inside the body box (rule 4); copies a, b | Sean (S3) | detail CAD after the handoff |
| `liftmotor_shaft_a` `liftmotor_shaft_b` `liftmotor_shaft_c` | lift-motor shaft inside the body box (rule 4); copies a, b | Sean (S3) | detail CAD after the handoff |
| `pinion_a` `pinion_b` `pinion_c` | drill pinions as the revolved S6 trapezoid (rule 4), a and b the same | Sean (S6) | detail CAD after the handoff |
| `receiver` | Step 7 receiver model (no D200 shoulder; spigot included), left where it was (12.4 ruling (a)); it enters base member C, A, B and the stand node pad (z_S 48 to 68): placeholder finding | Sean (receiver / collet redesign on the stand node, Design Notes 28) | Sean re-seats the receiver and collet on the stand node pad |
| `ring` | ring as a depth-only containment cylinder (rule 2 (d)): no bore, lobes or ears in the form; three link holes at r 150, link.angle, M8 tapped blind from the underside with an M8 helical-coil insert, not through (L5; was D9 clearance) | Sean (S1/S6 ring section; the link-hole change D9 clearance to M8 tapped blind is a Sean-owned change) | detail CAD after the handoff |
| `screw_a` `screw_b` `screw_c` | jackscrews as cylinders at the major diameter (rule 4), a and b the same | Sean (S3) | detail CAD after the handoff |
| `spider_joint_envelope` | ASSUMED envelope for the spider-to-inner-barrel joint (disc to the barrel socket floor) | other developer (spider joint), via Quinn | spider joint design handoff |
| `stabilizer_ring` | stabilizer ring section without the roller pockets r 100 to 112, the three link holes D9 and the ear-root bolt patterns | Sean (S6) | detail CAD after the handoff; holes per Detail 12.3 R1 section 8 |
| `wingnut` | Step 7 wing nut model (span 190.28 vs S1 230.00) | Quinn (Step 7 models); Sean says which governs | Step 8 part models |
| `stab_carriage_a` `stab_carriage_b` `stab_carriage_c` | two HGH15CA blocks per carriage drawn as one 122.8 box over the lower rail run (catalogue length) | Quinn (measure on arrival) | assembly: measure the kit blocks |
| `loadcell_box` | load-cell box left where it was (12.4 ruling (b)); it lost its seat on the R1 rail and no base member lies under it | Sean (load-cell seat) | Sean re-seats the load-cell box |
| `descent_arm` `descent_arm_b` `descent_arm_c` `descent_stop_post` `descent_stop_post_b` `descent_stop_post_c` | 12.3 rows with z re-tied to descent.arm_z in the 12.4 layer (arm rides with the lift stack) | Sean (S1/S2/S6 rows) | sketch revision by Sean |
| `foot_gusset_l_a` `foot_gusset_r_a` `foot_gusset_l_b` `foot_gusset_r_b` `foot_gusset_l_c` `foot_gusset_r_c` | printed CF-PC foot gussets drawn as their 130 x 50 x 100 envelopes (web and legs not drawn; M8 bolts not drawn) | Quinn (12.4 design) | detail CAD after the handoff |
| `base_member_a` `base_member_b` `base_member_c` | 30-6060 drawn as solid 60 x 60 bars (no slots); T-nuts not drawn | Quinn (12.4 design) | detail CAD after the handoff |
| `node_bracket_acute_a` `node_bracket_obtuse_a` `node_bracket_acute_b` `node_bracket_obtuse_b` | printed CF-PC node wedges drawn as solid wedge envelopes (hollow 5 mm walls and web not drawn; M6 T-nuts not drawn) | Quinn (12.4 design) | detail CAD after the handoff |

## Not drawn (hazards)

| Id | What it is | Owner | Proposed step |
|---|---|---|---|
| `gear_guard_1` `gear_guard_2` `gear_guard_3` | mesh pinch points unguarded after the guard deletion; no drive-enable interlock | Quinn (operating rule or guard at the build) | handoff note to Sean (Systems Engineer 12.3 section 2) |
