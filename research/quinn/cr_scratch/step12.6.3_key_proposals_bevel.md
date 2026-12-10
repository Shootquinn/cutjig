# Step 12.6.3 key proposals, bevel and race lane (The Loftsman, 2026-12-10)

Keys `build_parts/te_geo_bevel.py` reads that are not in the 12.6.2 te_ block. Each reads through the FALLBACK helper until added.

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_bevel.tool_ext_end | 1.0 | mm | LO 1: tooth-space tool extended past the heel (back cone) and toe (front cone); scales (A + 1) / A = 1.00587 and (A - F - 1) / A = 0.81799 about the pitch apex | DECLARED |
| te_bevel.tool_ext_tip | 0.5 | mm | LO 1: tooth-space tool extended past the face cone (developed rho_tip + 0.5) | DECLARED |
| te_bevel.iris_bore_r | 114.0 | mm | BC: iris bevel bore r 114 above z_F 15.91, inner edge of the ledge r 114 to 126 (closed iris half-section, Topologist bevel FIX 2) | DECLARED |
| te_pinion.cross_pin_psi | 90.0 | deg | Ø3 cross-pin axis along w2 (ψ 90 / 270), 75 deg or more clear of the pinion seam at ψ 0 (Topologist bevel FIX 4) | DECLARED |

## Changed keys

| Key | Now | Proposed | Reason |
|---|---|---|---|
| te_bevel.seam_theta | 1.875 | 16.875 | 1.875 lies inside the θ 0 Ø11 counterbore (half-angle 2.853 at r 110.5); 16.875 = 180 / z_gear + 4 x 360 / z_gear is a tooth centre 10.27 deg clear of the nearest counterbore edge and 12.17 deg of the nearest iris dowel edge (Topologist bevel FIX 1); formula `180 / z_gear + 4 * 360 / z_gear` |

No other key value in the 12.6.2 block needs a change. Note on te_bevel.blank_drill / blank_iris 22.5: the revolve profile is bounded by the face and front cones, whose toe tip lies at z_F -10.5042 (drill) and 38.4142 (iris), 0.0042 outside the 22.5 blank. The profile follows the cones (extent 22.5042); the 22.5 key stays as the print-size basis.
