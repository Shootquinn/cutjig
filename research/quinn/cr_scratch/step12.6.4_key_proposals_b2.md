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
