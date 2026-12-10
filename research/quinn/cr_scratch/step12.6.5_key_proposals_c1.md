# Step 12.6.5 key proposals, lane C1 (back-cap production features; The Engineer, 2026-12-10)

For params merge 8 (params Engineer a77ada5c809c88599, only params.yaml writer). The C1 scripts read every key below through `common.get` and stop with a KeyError if one is absent (no fallback). After the merge, recompute the two DERIVED keys with `build_parts/te_keys.py` (formulas already there).

| Key | Value | Unit | Status | Source |
|---|---|---|---|---|
| te_backcap.bed_chamfer | 0.5 | mm | DECLARED | 12.6.5 lane C1: 45 deg chamfer on the bed-face edges of the cup (aft face z_F 0: OD r 118, rod bore r 10.25), plate (top face z_F -116.5: OD r 110, floor bore r 70.5) and both spacers (bottom face: r 103, r 110). Elephant-foot relief and lead-in into the flange pilot D236 and the cup bore D220 (LLM-PLM 7.6) |
| te_backcap.bolt_csk | [7.6, 90.0] | mm, deg | DECLARED | 12.6.5 lane C1: entry countersink on the 12 D6.6 bolt holes at the cup bed face (z_F 0), depth 0.5 = bed_chamfer (DERIVED (7.6 - 6.6) / 2 / tan 45) |
| te_backcap.nut_pocket | [10.4, 5.6] (was [10.2, 5.4]) | mm | DECLARED | 12.6.5 lane C1 (Manager open section 3, "cup M6 nut pocket clearance"): ISO 4032 M6 s 10.0, m 5.2, plus 0.4 print clearance (0.2 a side on the vertical slot walls, the nut slides in radially; 0.4 in height for the bridged pocket floor at the build top). Roof stays at te_backcap.nut_z -25.0 (the bearing face) |
| te_backcap.nut_pocket_r_in | 104.495558 (was 104.611027) | mm | DERIVED | te_keys.py: bolt_pcd / 2 - nut_pocket[0] / sqrt 3. Inner web to the D206 bore 1.496 ≥ te_backcap.wall_min 1.2 (DERIVED) |
| te_backcap.bolt_hole_z_bottom | -34.6 (was -34.4) | mm | DERIVED | te_keys.py: nut_z - nut_pocket[1] - 4.0. M6 x 40 tip z_F -34.0 is 0.6 above it; bolt-hole floor web over the shoulder z_F -40.2 is 5.6 (DERIVED) |

Hole form, no new number: the 12 radial D4 holes in the cup and the 6 in the plate print with a flat roof tangent to the D4 circle on the -z_F side (the build top; build Z = -z_F for both parts). The roof height is te_backcap.dowel_barrel_d / 2 and te_backcap.dowel_ring_pin_d / 2 (existing keys).

Knock-on (for the merger and the Loftsman lane, no action by C1): `te_geo_backcap.backcap(p)` reads nut_pocket and nut_pocket_r_in, so `results/topend/geometry_samples_backcap.json` and `results/topend/geometry_samples.json` change on regeneration (pocket z_F -30.6 to -25.0, inner corner r 104.496). The 12.6.3 self-check K3 numbers in `step12.6.3_loftsman_geometry_backcap.md` section 6 (web 1.611, pocket floor web 9.800, bolt floor web 5.800) become 1.496, 9.6, 5.6.

## Fit list (`tests/probes/topend_fits.json`)

No change. The six fits naming a C1 part (te_ring_in and te_ring_out in the cup D220 bore, want 0.0; input ring top on the cup shoulder z_F -40.2, want 0.0; the three spacer clip fits, want 0.0) keep their gaps: the bore r 110, the shoulder and the spacer contact faces are unchanged. The spacer chamfers remove r 103 to 103.5 and r 109.5 to 110 from the bed faces only; contact remains over r 103.5 to 109.5, least distance 0.
