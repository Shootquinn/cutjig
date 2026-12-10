# Step 12.6.4 key proposals, lane B2 (The Engineer, 2026-12-10)

Constants the B2 scripts hold today. For the params merger to append. Values are what the built parts carry.

| Name | Value | Unit | Source | Status | Read by |
|---|---|---|---|---|---|
| te_rod.corner_theta0 | 30.0 | deg | first hex corner azimuth; flats normal to 0, 60, 120 deg; the cross pin runs along x through the flats. te_sun_shaft socket clocks to this (TE-M7 line-to-line) | DECLARED | pd_te_rod, pd_te_iris_flange (HEX_ROT) |
| te_psru.carrier_screw_hole_d | 5.5 | mm | ISO 273 medium M5 | DECLARED | pd_te_carrier_out_top |
| te_psru.carrier_csk | [10.4, 90.0] | mm, deg | ISO 15065 M5 countersink, included angle | DECLARED | pd_te_carrier_out_top |
| te_psru.pin_in_tap_drill | 3.3 | mm | ISO 2306 M4 tap drill (TE-L6 reads 3.3) | DECLARED | pd_te_planet_pin_in |
| te_psru.retainer_in | [22.0, 2.0, 4.5] | mm | OD, thickness, M4 clearance hole (BC C1; ISO 273 medium) | DECLARED | pd_te_retainer_in, pd_te_fastener_heads |
| te_psru.thrust_washers | [[out_lo, 40.0, -102.30], [out_hi, 28.0, -72.30], [in_hi, 30.0, -27.20], [in_lo, 22.0, -57.20]] | mm | OD and underside z_F per row, t 1.0, ID = pin d (BC C1 bands; IDs moved to the Ø20 / Ø16 m6 pins) | ASSUMED | pd_te_thrust_washer |
| te_fast.m4_head | [7.0, 4.0] | mm | ISO 4762 M4 dk, k | DECLARED | pd_te_fastener_heads |
| te_fast.m5_csk_head_d | 10.0 | mm | ISO 10642 M5 head at the flush face, 90 deg | DECLARED | pd_te_fastener_heads |
| te_mass.density | {PETG 1.27, steel 7.85, aluminium 2.70, sintered bronze 7.0, PTFE 2.20} | g/cm3 | catalogue values for mass_kg | ASSUMED | build_parts/te_b2_common.py DENSITY |

Keys read from the 12.6.3 lanes, already merged into params.yaml at build time: te_backcap.ptfe_aft_d, ptfe_bottom_d; te_psru.planet_theta_in, planet_theta_out, carrier_nut_z; te_sun.bushing_upper, thrust_washer_upper; te_fast.carrier_screw_l 45.

Removal: te_sun.bushing_lower_id (done by the merger, Topologist ruling).

## Designer completeness fixes 1 and 2 (2026-12-10)

| Name | Value | Unit | Source | Status | Read by |
|---|---|---|---|---|---|
| te_fast.m3_head | [5.5, 3.0] | mm | ISO 4762 M3 dk, k (NEMA 17 screws, head on the motor wall inner face) | DECLARED | pd_te_fastener_heads (M3_HEAD) |
| te_box.n23_nut_seat | [251.83, z] | mm | NEMA 23 M5 nut bearing face on the pocket floor (motor wall inner face), corners on z (lane B1 fix 3) | DECLARED | pd_te_fastener_heads (N23_NUT_FLOOR_R, N23_NUT_CORNER_DEG 0) |
| te_box.n23_flange_t | 5.0 | mm | NEMA 23 flange thickness: M5 head underside r 262.83 (lane B1; maker drawing not on file) | ASSUMED | pd_te_fastener_heads (N23_FLANGE_T) |

The six pinion cross pins read existing keys only: te_pinion.cross_pin_d, _l, _r, azimuths_*, and te_bevel.apex_z_drill / apex_z_iris. The box pad nuts read te_join.ring_top_zF, te_box.nut_floor, ring.support_box_holes and te_fast.m6_nut.

**Correction to merge 7.** `te_box.n23_nut_seat` merged as [251.83, 90.0] with "corners along t (lane B2 default)". B1's pocket (fix 3) has corners on z, so a nut clocked with corners along t would cut its flats into the pocket walls. Proposal: change the second entry to the clocking with corners on z, and the source text to "corners on z (lane B1 fix 3)". The B2 build uses corners on z and reads only entry [0] from the key.
