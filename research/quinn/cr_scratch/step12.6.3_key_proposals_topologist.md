# Step 12.6.3 key proposals, topology cross-review (2026-12-10)

For the 12.6.2 params owner (or the named merger). Basis: `step12.6.3_topologist_crossreview.md`. Frame z_F.

## New keys

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_bevel.seam_theta | 16.875 | deg | revolve seam of te_drill_flange and te_iris_bevel on a tooth centre, 180 / z_gear + 4 x 360 / z_gear; 13.125 deg from the nearest drill bolt counterbore (Ø11 on r 110.5, half-angle 2.853) and the nearest iris dowel (Ø4 on r 120, half-angle 0.955). Replaces the bevel lane's proposed 1.875, which lies inside the θ 0 counterbore (cross-review bevel 1) | DERIVED |
| te_pinion.cross_pin_psi | 90.0 | deg | Ø3 cross-pin axis along w2 (ψ 90 / 270), clear of the pinion revolve seam at ψ 0 by 75.5 deg in the Ø12 bore (half-angle 14.48) (cross-review bevel 4) | DECLARED |
| te_psru.ring_out_z | [-88.30, -72.30] | mm | output ring band, z_F; back-cap spacer interface (BC; back-cap correction 7; PSRU C6); band of every output-stage tooth set (cross-review PSRU 4) | DECLARED |
| te_psru.ring_in_z | [-56.20, -40.20] | mm | input ring band, z_F; as above | DECLARED |
| te_psru.ring_od | 220.0 | mm | ring OD, line-to-line in the cup Ø220 bore (BC) | DECLARED |
| te_psru.blank_ext_r | 0.5 | mm | external-member face blank cylinder at tip_r + 0.5, chamfer cones continued to it; no blank face coincident with the tooth tips (cross-review PSRU 2) | DECLARED |
| te_psru.seam_theta | 0.0 | deg | revolve seam of te_spider_out, te_spider_in, te_carrier_out_top, te_sun_shaft, ring blanks; 20.4 deg or more clear of every pin hole, post, pocket and ring-pin hole (cross-review PSRU 3) | DECLARED |

## Changed keys

| Key | Now | Proposed | Reason |
|---|---|---|---|
| te_psru.carrier_nut_z | -108.3 | -107.3 | nut on the roof spans -109.55 to -104.85 (m 4.7); M5 x 45 tip -111.10 is 1.55 past it (was 0.55 against pitch 0.80) (cross-review PSRU 1) |
| te_psru.carrier_nut_pocket source | z_F -110.75 to -105.85 | z_F -109.75 to -104.85 | same; roof web 2.55 to the spider top -102.30, floor web 4.55 to the underside -114.30 |

## Revision r2 (sun tie, cross-review r2 finding 1)

| Key | Now (KP r2) | Proposed | Reason |
|---|---|---|---|
| te_sun.tie_nut (new) | ISO 4032 M5 (s 8, m 4.7) | DIN 985 M5 nylon-insert nut, [8.0, 5.0] (s, h) | prevailing torque locks the screw to the sun; head drag on the PTFE (0.18 F to 0.36 F N·mm) overlaps the plain-thread loosening torque (0.26 F N·mm) |
| te_sun.tie_nut_z | -64.0 (pocket -66.45 to -61.55) | -63.95 (nut -66.45 to -61.45; pocket -66.45 to -61.25, 8.2 wide x 5.2 high) | pocket height for h 5.0 + 0.2; tip -58.30 3.15 past the nut; roof to the socket floor -51.33: 9.92 |
