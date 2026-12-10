# Step 12.6.3 key proposals, back-cap lane (The Loftsman, 2026-12-10)

Keys `build_parts/te_geo_backcap.py` needs beyond the 12.6.2 te_ block. Today they sit as constants in its `BC` dict. For 12.6.2 (Engineer) to append; none is in params.yaml yet. Basis: r = radius, d = diameter, z = z_F, all to the face named.

| Name | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_backcap.lower_wall_r | [110.0, 118.0] | mm | cup side wall below the shoulder, bore radius D220 to OD radius (BC member table) | DECLARED |
| te_backcap.shoulder_z | -40.2 | mm | D206 / D220 step face; input ring top seats under it (BC) | DECLARED |
| te_backcap.aft_t | 12.0 | mm | aft wall z_F -12.0 to 0 (R8; BC) | DECLARED |
| te_backcap.plate_t | 12.0 | mm | bottom plate z_F -128.5 to -116.5 (R8 end wall; BC) | DECLARED |
| te_backcap.plate_floor_t | 2.0 | mm | plate floor over the barrel socket, z_F -118.5 to -116.5 (BC) | DECLARED |
| te_backcap.plate_bore_d | 141.0 | mm | floor bore diameter (BC; R14 spider access) | DECLARED |
| te_backcap.socket_d | 152.6 | mm | barrel socket diameter, barrel OD 152.40 + 0.10 bond per side (R7; BC) | DECLARED |
| te_backcap.socket_depth | 10.0 | mm | socket depth from the plate bottom face z_F -128.5 to -118.5 (BC) | DECLARED |
| te_backcap.spacer_r | [103.0, 110.0] | mm | both ring spacers, bore radius to OD radius (BC) | DECLARED |
| te_backcap.spacer_lower_z | [-116.5, -88.3] | mm | plate top to output ring bottom (BC) | DECLARED |
| te_backcap.spacer_mid_z | [-72.3, -56.2] | mm | output ring top to input ring bottom (BC) | DECLARED |
| te_backcap.ptfe_aft_d | [20.5, 60.0] | mm | aft PTFE washer ID (= te_rod.clear_bore_d), OD (BC OD) | DECLARED |
| te_backcap.ptfe_bottom_d | [152.6, 168.0] | mm | bottom PTFE washer ID moved from BC D141 to the socket diameter so the washer sits only over the socket wall (FBD B5); OD = spider_out D168 | DECLARED |
| te_backcap.bolt_hole_z_bottom | -34.4 | mm | nut_z - nut_pocket[1] - 4.0 (bolt tip run in the te_backcap.bolt_hole_d source) | DERIVED |
| te_backcap.nut_pocket_r_in | 104.611 | mm | pocket inner corner radius, bolt_pcd / 2 - nut_pocket[0] / sqrt(3) (corners radial) | DERIVED |
| te_backcap.wall_min | 1.2 | mm | printed wall floor for back-cap holes and pockets; same value as collet.min_wall (formerly print.min_wall), the only printed wall floor in the gameplan | ASSUMED |

Needed from the PSRU lane (not proposed here; the spacers mate to these): output ring band z_F [-88.3, -72.3], input ring band z_F [-56.2, -40.2], ring OD 220.0 (BC). If PSRU moves a ring, `te_backcap.spacer_*_z` and `te_backcap.ring_pin_z` (ring mid-faces) move with it.
