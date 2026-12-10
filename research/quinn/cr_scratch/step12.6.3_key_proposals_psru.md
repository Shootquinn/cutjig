# Step 12.6.3 key proposals, PSRU lane (The Loftsman, 2026-12-10)

For the 12.6.2 owner to enter in `params.yaml`. `build_parts/te_geo_psru.py` reads each through `k()` and prints `FALLBACK <key>` until the key exists. Frame z_F. Definition: `step12.6.3_loftsman_geometry_psru.md`. Probe: `step12.6.3_psru/probe_sun_seat.py` (freecadcmd), output `step12.6.3_psru/sun_seat_probe.json`.

## Fill (null now)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_sun.seat_angle | 90.00 | deg | Double Planetary - Helical Gear Remix.step: included angle, 2 x Part.Cone.SemiAngle 45.0000 of the sun shaft (COMPOUND001) shoulder cone; all 14 cone faces on the source shaft and both suns are 45.0000 semi. Probe `sun_seat_probe.json` seat.seat_angle_included_deg | MEASURED |
| te_sun.seat_d | 25.00 | mm | Double Planetary - Helical Gear Remix.step: output spider (OUTPUT PLANETARY/SOLID) bore cylinder r 12.5000 at its top face, the edge under the source output sun hub; diametral. Probe seat.seat_d | MEASURED |
| te_sun.seat_z | -102.30 | mm | Double Planetary - Helical Gear Remix.step: output spider top face z_STEP -1.7651, + te_psru.step_to_zF -100.535 (R8 cap map). Probe seat.seat_z_F | MEASURED |

Source text change on all three: "seated on the **output** spider cone" (the te_ block says input spider; correction C1).

## New keys

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_psru.step_to_zF | -100.535 | mm | z_F = z_STEP + offset: PG out sun z[0] -0.765 at BC hub bottom z_F -101.30; ring bands -88.30 / -56.20 agree | DERIVED |
| te_psru.planet_theta_out | [30.0, 150.0, 270.0] | deg | PG centres (a), (b), (c), atan2 about the axis, r 60.000 | MEASURED |
| te_psru.planet_theta_in | [90.0, 162.0, 234.0, 306.0, 18.0] | deg | PG centres (a) to (e), r 80.000 | MEASURED |
| te_psru.x | 0.0 | | profile shift (LO 3) | DECLARED |
| te_psru.backlash | 0.30 | mm | circular, transverse, at the reference circle, per mesh; each member's tooth (ring: tooth) thinned by 0.15; basis as te_bevel.backlash (0.10 cut class + 2 x 0.10 printed runout, MAT) | ASSUMED |
| te_psru.tool_ext | 1.0 | mm | section span past each face end (LO 1 practice) | DECLARED |
| te_psru.root_fillet | 0.465 | mm | 0.25 m_n, tangent to flank (or radial line) and root circle | DECLARED |
| te_psru.carrier_nut_z | -108.30 | mm | M5 nut centre in the te_spider_out rim under each post (FBD fix F-P1) | DECLARED |
| te_sun.seat_nose | 2.5 | mm | male cone length below seat_z: nose face z_F -104.80, r 10.0 | DECLARED |
| te_sun.seat_depth | 3.0 | mm | female countersink depth below seat_z: r 9.5 at z_F -105.30; relief bore D19.0 below | DECLARED |
| te_sun.hub_bottom_z | -101.30 | mm | output sun hub bottom face, PG out sun z[0] -0.765 + step_to_zF (BC) | MEASURED |
| te_sun.waist_d | 32.0 | mm | sun shaft between the suns (z_F -72.30 to -56.20) = source output sun hub D32.000 (MEASURED, probe) carried up | DECLARED |
| te_sun.thrust_washer_upper | [25.5, 40.0, 1.0] | mm | +Z stop: PTFE washer ID, OD, thickness between input sun hub top z_F -27.20 and input spider underside -26.20; cut from sheet on hand (DN 32 (f)); thickness of the sheet not on file | ASSUMED |
| te_sun.bushing_upper | [25.0, 30.0, 7.0] | mm | plain sintered bronze, ID, OD, length; in an input spider counterbore D30 from its underside -26.20 to -19.20 | ASSUMED |

## Changed keys

| Key | Now | Proposed | Reason |
|---|---|---|---|
| te_sun.envelope | [124.0, 94.0] | [124.0, 85.6] | lower journal deleted; shaft z_F -104.80 to -19.20 (C2) |
| te_psru.carrier_nut_pocket | [8.2, 4.9], nut top -75.10 in the post side | [8.2, 4.9], pocket in the te_spider_out rim under each post, open to the OD (r 75.381 to 84), z_F -110.75 to -105.85 (r2: -109.75 to -104.85) | F-P1 |
| te_fast.carrier_screw_l | 16.0 | 45.0 | ISO 10642 M5 x 45, head flush z_F -66.10, through the carrier ring and the full post into the spider-rim nut, tip -111.10; hole D5.5 to -111.60 (F-P1) |

## Deleted keys and parts

| Item | Reason |
|---|---|
| te_sun.bushing_lower_id | the seat cone is the sun's lower bearing (radial and axial); lower D14.8 journal deleted (C2) |
| PARTS te_sun_bushing_lower | same; registry change is an A8 amendment for the Software Engineer |
| sun thrust washer 1.0 (BC, z_F -102.30 to -101.30) | replaced by the cone seat (-Z stop) |

## Contract notes for 12.6.4 (not keys)

- Instance ids the samples name (TE-B15): `te_planet_out_030`, `_150`, `_270`; `te_planet_in_018`, `_090`, `_162`, `_234`, `_306`; `te_ring_out`; `te_ring_in`; `te_sun_shaft` (both suns). Suffix = planet centre angle, as the bevel lane's `te_pinion_<set>_<az>`.
- Ring bands held for the back-cap spacers: te_ring_out z_F -88.30 to -72.30, te_ring_in -56.20 to -40.20, OD 220.

## Revision r2 (Topologist SIGN WITH EDITS; sun +Z tie), 2026-12-10

The first-round rows above are in params.yaml. The rows below change or add keys. The lane code reads params and falls back to these values until they land.

### Changed keys

| Key | Now (params) | Proposed | Unit | Source | Status |
|---|---|---|---|---|---|
| te_psru.carrier_nut_z | -108.30 | -107.30 | mm | nut on the pocket roof spans -109.55 to -104.85; M5 x 45 tip -111.10 is 1.55 past the nut (cross-review PSRU 1) | DECLARED |
| te_psru.carrier_nut_pocket (source) | z_F -110.75 to -105.85 | z_F -109.75 to -104.85 | mm | roof web 2.55, floor web 4.55 (cross-review PSRU 1) | DECLARED |
| te_sun.waist_d | 32.0 | 52.0 | mm | waist D52 from z_F -72.00 (0.30 over the output planet top faces) to the input sun bottom -56.20. A D32 neck runs from -72.30 to -72.00. The tie nut pocket cuts the waist, and D52 leaves the torque section whole round it. Carrier ring bore r 30 clears it by 4.0 | DECLARED |
| te_sun.seat_depth (source) | "relief bore D19.0 below" | "floor at -105.30 from r 3.0 to 9.5; throat D6.0 to -107.30; counterbore D13.0 to the underside -114.30" | | tie design | DECLARED |

### New keys

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| te_sun.tie_screw | [5.0, 50.0] | mm | ISO 4762 M5 x 50, on hand (DN 32 (h)). Head z_F -113.30 to -108.30 in the te_spider_out counterbore, 1.0 above the spider underside. Tip -58.30 | DECLARED |
| te_sun.tie_nut_z | -64.0 | mm | M5 nut (ISO 4032) in a side pocket of the sun waist at theta 180 (the seam is at theta 0). Pocket 8.2 wide, z_F -66.45 to -61.55, from the waist OD through the axis to r -4.7. Nut drawn down on the pocket floor (-66.45 to -61.75), with 3.45 of thread past it | DECLARED |
| te_sun.tie_throat | [6.0, -107.30] | mm | te_spider_out throat bore D6.0, z_F -107.30 to -105.30 (web 2.0 between the countersink floor and the counterbore) | DECLARED |
| te_sun.tie_counterbore_d | 13.0 | mm | te_spider_out counterbore D13.0, z_F -114.30 to -107.30 (M5 head dk 8.5 and PTFE OD 12) | DECLARED |
| te_sun.tie_ptfe | [5.5, 12.0, 1.0] | mm | PTFE washer ID, OD, thickness between the head and the throat face (running face); cut from sheet on hand (DN 32 (f)); sheet thickness not on file | ASSUMED |
| te_sun.tie_hole_d | 5.5 | mm | screw clearance in te_sun_shaft, z_F -104.80 (nose face) to -57.80; 6.47 web under the socket floor -51.33 | DECLARED |
| te_psru.blank_ext_r, seam_theta, ring_out_z, ring_in_z, ring_od | per step12.6.3_key_proposals_topologist.md | | Topologist | DECLARED |

### Parts and back cap

- PARTS: te_ptfe_washer gains one instance (the tie washer). The M5 x 50 and its nut go in te_fastener_heads and the BOM (12.6.4, 12.6.7).
- Back cap (te_geo_backcap.py): no change. The tie sits inside te_spider_out and te_sun_shaft. The stack chain lengths, the 0.40 end float, the PTFE 2.0 washers and the ring bands are unchanged.
