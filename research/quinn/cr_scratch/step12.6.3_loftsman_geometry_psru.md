# Step 12.6.3 PSRU geometry definition (The Loftsman, 2026-12-10)

Lane: PSRU double planetary and the sun seat. Code `build_parts/te_geo_psru.py` (pure python); samples `results/topend/geometry_samples_psru.json` (merged by `te_geometry.py`); STEP probe `step12.6.3_psru/probe_sun_seat.py` and `sun_seat_probe.json`; keys `step12.6.3_key_proposals_psru.md` (KP). Frame z_F, +Z aft (up); x_F, y_F = STEP x, y; z_F = z_STEP - 100.535 (DERIVED, KP). Tags per row. Sources: PG, BC, LO, LR2 as in Detail 12.6.

## Corrections to the brief

**C1. The source STEP has no spider cone.** Probe (FreeCAD 1.1.4, Import.insert, global placements, 7.4 s): output spider (OUTPUT PLANETARY/SOLID) and input spider (COMPOUND) carry 0 conical faces and 0 inclined planar facets (MEASURED). Every cone on the sun assembly is 45.0000 deg semi-angle (MEASURED, 14 faces): edge chamfers 0.5 x 45 (suns' tips and hubs) and 1.0 x 45 (input sun bore and hub), plus one seat-class cone, the shaft shoulder (COMPOUND001) r 7.986 to 11.814, z_STEP 35.871 to 39.699 (z_F -64.66 to -60.84), narrow end down. That shoulder sits between the two suns and faces no spider. Read made: the seat angle is the sun cone's angle (90 included, MEASURED). The seat circle is the output spider bore edge under the source sun hub: D25.000 at the spider top z_STEP -1.7651, z_F -102.30 (MEASURED). The female cone in the spider and the male nose on the sun are new geometry built on those three values (DERIVED, section 6).

**C2. The seat is on the output spider.** The te_ block source strings say "input spider cone". The source cone faces down. The sun's weight is -Z. The source sun hub sits 1.00 above the output spider top. A seat on the input spider would hold +Z only and drop the sun under its own weight. So the seat goes on `te_spider_out`. The cone takes radial as well as axial load, so it is the sun's lower bearing. The lower bronze bushing and the D14.8 lower journal come out (three radial supports on one shaft otherwise). That deletes `te_sun.bushing_lower_id` and PARTS `te_sun_bushing_lower` (A8 amendment, Software Engineer). Envelope 124 x 85.6 (was 94).

**C3.** `te_sun.seat_angle` is the included angle in the te_ block: 90.00 (semi 45.00).

**C4.** The Detail has no PSRU backlash. Proposed `te_psru.backlash` 0.30 ASSUMED (KP). Without it the drawn meshes are line-to-line.

**C5.** The 12.6.2 carrier nut pocket (post side, nut top -75.10, M5 x 16) leaves the post root in cross-layer tension. Fixed in F-P1 (section 9): nut in the spider rim, M5 x 45 through the full post.

**C6.** No other lane is affected: the ring bands stay at z_F -88.30 to -72.30 and -56.20 to -40.20, OD 220, for the back-cap spacers.

## 1. Members (te_psru, te_sun_shaft)

Common: m_t 2.000, beta 21.5 (DECLARED); m_n 1.86084, alpha_t 21.3714 deg (DERIVED); alpha_n 20, x 0 (DECLARED); backlash 0.30 per mesh, each member's tooth thinned 0.15 at the reference circle (ASSUMED). tip_r, root_r, band and hand are PG (MEASURED). Lead = pi z m_t / tan beta (DERIVED).

| PG member | Instance | z | Hand | r_ref | r_base | tip_r / root_r | Band z_F | Lead | Tip land |
|---|---|---|---|---|---|---|---|---|---|
| out sun 20 | te_sun_shaft | 20 | L | 20.000 | 18.626 | 22.000 / 17.285 | -88.304 to -72.300 | 319.016 | 1.129 |
| out planet 40 (a, b, c) | te_planet_out_030, _150, _270 | 40 | R | 40.000 | 37.251 | 41.160 / 36.637 | -88.305 to -72.300 | 638.032 | 2.063 |
| out ring 100 | te_ring_out | 100 | R | 100.000 | 93.128 | 97.500 / 102.000 | -88.300 to -72.300 | 1595.080 | 1.180 |
| in sun 60 | te_sun_shaft | 60 | L | 60.000 | 55.877 | 62.000 / 57.421 | -56.200 to -40.194 | 957.048 | 1.314 |
| in planet 20 (a to e) | te_planet_in_090, _162, _234, _306, _018 | 20 | R | 20.000 | 18.626 | 21.340 / 16.766 | -56.200 to -40.197 | 319.016 | 1.868 |
| in ring 100 | te_ring_in | 100 | R | 100.000 | 93.128 | 97.500 / 102.000 | -56.200 to -40.200 | 1595.080 | 1.180 |

Radii are per side (radius) unless noted. Tip lands are DERIVED at the tip radius after the backlash thinning.

Planet centres (MEASURED, PG): output r 60.000 at 30, 150, 270 deg; input r 80.000 at 18, 90, 162, 234, 306 deg. Stage centre distance (z_s + z_p) m_t / 2 = 60 / 80 (DERIVED) equals the keys.

**Transverse profile** (member frame, tooth or space 0 on angle 0, reference plane z_ref). External tooth half-angle at radius rho: h(rho) = s_t / (2 r) + inv(alpha_t) - inv(acos(r_b / rho)), s_t = pi m_t / 2 - backlash / 2. Ring space half-angle: same form with e_t = pi m_t / 2 + backlash / 2. Flank: involute from max(r_b, root_r) to the tip. Out sun, out planet and in planet (r_b > root_r): a radial line runs from r_b down to the root. Root: arc on root_r with fillet 0.465 (0.25 m_n, DECLARED), tangent to the flank or radial line and to the root circle. Tip: arc on tip_r. External members: 0.5 x 45 tip chamfer at both face ends (MEASURED on both source suns).

## 2. Helix segment construction

- Section at z: the transverse profile turned by sense x 360 (z - z_ref) / lead. Sense +1 for R (the angle rises with z) and -1 for L. PG lead signs agree.
- Section planes span band -1.0 to band +1.0 (`te_psru.tool_ext`). Each ruled segment's twist is at most 2 acos(1 - 0.005 / r_max), with r_max = max(tip_r, root_r). For the rings r_max is the root (102), which is stricter than the tip_r that TE-G6 uses.

| Member | Segments x twist (deg) | Limit (deg) | Section pitch |
|---|---|---|---|
| out sun 20 | 9 x 2.257 | 2.443 | 2.000 |
| out planet 40 | 6 x 1.693 | 1.786 | 3.000 |
| out ring 100 | 4 x 1.016 | 1.135 | 4.500 |
| in sun 60 | 5 x 1.355 | 1.455 | 3.600 |
| in planet 20 | 9 x 2.257 | 2.481 | 2.000 |
| in ring 100 | 4 x 1.016 | 1.135 | 4.500 |

The section z values are `segments.ends_z` in `psru(p)`. The samples file gives the same values as `ends`.

- **External members:** one closed outline wire per section (all z teeth). Ruled loft through the n+1 sections, solid. Then `common` with the face blank (band z, r up to tip_r, 0.5 tip chamfers), which trims the ±1.0 extension. Then fuse the hub, waist or bore features at planar end faces.
- **Rings:** one closed tooth-space core wire per section. Ruled loft, extended ±1.0. One cut from the ring blank annulus (r 97.5 to 110, band z).
- Each wire starts at the tip-land midpoint of tooth 0 (ring: the root-land midpoint). The loft seam runs on a tooth centre line, never on a flank (LLM-PLM 11 item 1).
- Each involute is a B-spline through at least 25 points per flank.
- No helicoid booleans (Step 4 record).

## 3. Planet phase and ring phase

- Sun tooth 0 centre at 0 deg at z_ref, for both suns (DECLARED). The two suns' relative phase is free: both carriers turn at assembly, and any relative phase meshes.
- z_ref is the ring mid-face: z_F -80.30 (output), -48.20 (input). These are the BC ring-pin planes.
- Planet k at theta_k: tooth-0 centre (world angle about its own centre) psi_k = theta_k + pi + pi / z_p + (theta_k - phi_s) z_s / z_p, mod 2 pi / z_p.
- Ring space centre from planet k: phi_r = theta_k + eps_k z_p / z_r, with eps_k = psi_k - theta_k wrapped to one planet pitch.

| Stage | psi (all planets) | Ring space phase | Spread over k | (z_s + z_r) / n |
|---|---|---|---|---|
| out | 4.5000 deg | 1.8000 deg | 0.0000 | 40 |
| in | 9.0000 deg | 1.8000 deg | 0.0000 | 32 |

All DERIVED. The ring-pin holes (theta 90 / 210 / 330) are drawn with the teeth at this ring phase.

Drawn-mesh check (script, outlines of every tooth tested against each mating member at z_ref and at band + 1): least clearance 0.140 to 0.155 on every sun-planet and planet-ring pair. That is half the 0.30 backlash on each flank. No penetration.

## 4. Mesh senses

| Stage | Pair | Kind | Hands | Root clearances (DERIVED) |
|---|---|---|---|---|
| out | sun-planet | external | L / R (opposite) | 1.363, 1.555 |
| out | planet-ring | internal | R / R (same) | 0.840, 0.863 |
| in | sun-planet | external | L / R | 1.234, 1.239 |
| in | planet-ring | internal | R / R | 0.660, 0.734 |

Kinematics with the rings fixed, per unit sun rotation (DERIVED):

| Stage | Carrier | Planet spin |
|---|---|---|
| output | 1/6 (ratio 6) | -1/4 |
| input | 0.375 (idles) | -1.5 |

Sun axial thrust (DERIVED): with the left-hand sun driving counter-clockwise seen from +Z, the planet reaction pushes the sun -Z, onto the cone seat. Driving clockwise pushes it +Z, onto the upper thrust washer. The direction reverses between iris open and iris close. Magnitude is per BC (206 N); no new number.

## 5. te_sun_shaft layout (one PETG part, axis vertical; (r, z_F))

| Feature | From | To | Tag |
|---|---|---|---|
| Nose face | (0, -104.80) | (10.00, -104.80) | DERIVED |
| Seat cone, male, 45 deg semi | (10.00, -104.80) | (13.50, -101.30) | DERIVED from seat_* |
| Hub bottom face | (13.50, -101.30) | (15.50, -101.30) | MEASURED z |
| Chamfer 0.5 x 45 | (15.50, -101.30) | (16.00, -100.80) | MEASURED |
| Output hub cylinder | (16.00, -100.80) | (16.00, -89.30) | MEASURED |
| Blend R1.0 to tooth end face | (16.00, -89.30) | | DERIVED from the source z gap |
| Output sun 20T | -88.30 | -72.30 | section 1 |
| Waist D32 | -72.30 | -56.20 | DECLARED |
| Input sun 60T | -56.20 | -40.19 | section 1 |
| Tooth top face, blend R1.5 to hub r 32.5 | -40.20 | -38.70 | MEASURED, source |
| Hub | -38.70 | -28.20 | MEASURED, source |
| Chamfer 1.0 x 45 | -28.20 | top face -27.20 at r 31.5 | MEASURED, source |
| Top face, +Z stop | -27.20, r 12.5 to 31.5 | | DECLARED, BC |
| Journal D25 | -27.20 | -19.20 | Detail |
| Hex socket 16 A/F | -51.33 (floor) | -27.20 | te_sun keys |
| Clearance bore D19.5 | -27.20 | -19.20 | te_sun keys |

- **Seated sun z:** the sun sits on the cone with its hub bottom face at z_F -101.30. That is the BC/source position, so `te_sun.socket_floor` -51.33, the rod end -49.33 and the engagement 22.13 all stand.
- **Clearances:** waist to the carrier ring bore r 30: 14.0 radial. Waist to the output planet tips (r 18.84 from the axis, up to -72.30): 2.84.
- **+Z stop:** input sun hub top -27.20 bears on a PTFE washer D25.5 / D40 x 1.0, which bears on the input spider underside at -26.20. The upper journal runs in a plain bronze bushing 25 x 30 x 7, pressed into an input spider counterbore D30 from -26.20 to -19.20. The rod bore D20.5 continues above (ASSUMED, KP).
- **Print:** axis vertical, output end on the bed. The male cone widens upward at 45 deg and needs no supports.

## 6. Seat (DN 32 (g))

- Shared cone: r(z) = 12.50 + (z + 102.30), 90 deg included.
- **Male (te_sun_shaft):** r 10.00 at z_F -104.80 to r 13.50 at -101.30.
- **Female (te_spider_out top):** countersink from the mouth r 12.50 at -102.30 down to r 9.50 at -105.30. Relief bore D19.0 from -105.30 through the spider underside at -114.30.
- **Contact band:** r 10.00 to 12.50, z -104.80 to -102.30 (slant 3.54). Nose end to countersink bottom: 0.50. Hub face to spider top: 1.00.
- TE-M7 reads the seat as least distance <= 0.01 with common <= 0.01: the faces coincide and the volumes meet at the face.
- The 1.0 bronze sun thrust washer and both shims are gone. Under -Z the sun stands on its spider. Under +Z it bears on the upper washer; the input spider can rise by its aft stack gap (0.20, stack as drawn) before the aft PTFE grounds it.

## 7. Face classes (for the Topologist)

- **te_planet_*, te_ring_*, te_sun_shaft tooth sets:**
  - FLANK: ruled B-spline, 2 per tooth per segment.
  - TIP and ROOT: ruled strips between twisted arcs.
  - FILLET: ruled.
  - END: plane at each band end.
  - CHAMFER: cone 45 deg at the tip edges of external members.
  - The seam lies on the tooth-0 centre line.
- **te_sun_shaft, other faces:**
  - Planes: nose face, hub bottom, tooth end faces, hub top, journal top, socket floor.
  - Cones: seat (male, 45 deg), chamfers.
  - Cylinders: hub, waist, input hub, journal, D19.5 bore.
  - Toroids: blend R1.0, R1.5.
  - Six planes: socket flats.
- **te_spider_out additions:**
  - Cone: seat (female).
  - Cylinder: D19.0 relief bore.
  - Nut pockets (F-P1): 3 box pockets open to the OD, with a D5.5 cylinder through each.

## 8. Samples (TE-G6, TE-B15)

- `geometry_samples_psru.json` holds two top-level keys and no `sentinel`.
- **`psru`:** one entry per PG label with `lead`, `twist_deg[n]`, `ends` [tip_r, theta, z] on the helix, `theta0_deg`, `z0` = z_ref and `sense`.
- **`members`:** 12 entries named `psru_*`, 18 points each.
  - Points lie on both flanks of tooth 0 (ring: space 0), at 3 radii on the involute.
  - The 3 z values are section planes at least 0.6 inside the face. A ruled loft is exact on its section planes.
  - Coordinates are world z_F at the drawn instance (planet centre, phase, twist). The `instance` ids are listed in KP.

## 9. Free-body read: printed carrier and sun shaft (DN 32 (d))

| # | Part, feature | Load path | Moment arm the print adds | Fix |
|---|---|---|---|---|
| F-P1 | te_spider_out posts + te_carrier_out_top | The pin tops put the top ring's share of each planet's tangential load into the ring. The ring returns it to the spider through 3 posts D16, 31.2 tall. | Racking bends each post as a cantilever from the spider. The root sees tension across the layers (posts print axis-vertical). The 12.6.2 nut in the post side at -75.10 clamps only the top 4 of the post. | M5 ISO 10642 x 45 runs from the flush head at -66.10 through the ring and the full post length into an M5 nut in a pocket in the spider rim under each post. Pocket z_F -109.75 to -104.85 (r2, FIX 1), open to the OD r 84, from r 75.381. The post layers stay in compression and the steel screw carries the root tension. Arm removed from the print. Keys: KP. |
| F-P2 | Seat cone, spider lip | -Z sun load onto the 45 deg cone. Its radial part becomes hoop in the spider lip. | None: hoop is in the layer plane (spider prints flat). | none |
| F-P3 | Sun shaft axial | -Z: nose cone to hub; +Z: hub top face to the PTFE washer. | None: compression across layers both ways. | none |
| F-P4 | Hex socket, waist | Rod torque on the flats (in the layer plane), then torsion down the D32 waist to the output teeth. | None added: the torsion is the problem's own load about z. | none |
| F-P5 | Sun teeth | 3 / 5 planets balance the radial and tangential tooth loads. | None: net radial is 0 and the shaft carries no bending. | none |
| F-P6 | Output pins D20 | Straddled spider to top ring; bearing in both holes is in the layer plane. | none | none |
| F-P7 | Input pins D16 | Cantilever from the input spider, drag load only; edge pair in the bore, in plane (LR2 F9). | none | none |
| F-P8 | Planets | Bore on pin in plane; helical couple taken as a radial pair on the pin. | none | none |

No stress, utilisation or creep arithmetic was made.

## 10. Checks run

- `python build_parts/te_geo_psru.py`, then `python build_parts/te_geometry.py`. Merged keys: backcap, bevel, members, psru, sentinel.
- `python -m pytest tests/test_topend.py -q -k "G6 or G7"`: **4 passed** (TE-G6, TE-G7 and their controls), on the te_ block in params.yaml.
- 14 lane keys ran on FALLBACK (the KP new and null keys). The run prints each one.

## 11. Keys read

te_psru: step_to_zF, m_t, beta, alpha_n, x, backlash, tool_ext, root_fillet, z_sun_in, z_planet_in, z_ring_in, n_in, centre_in, planet_theta_in, z_sun_out, z_planet_out, z_ring_out, n_out, centre_out, planet_theta_out, spider_out_z.

te_sun: seat_angle, seat_d, seat_z, seat_nose, seat_depth, hub_bottom_z, waist_d, journal_top_d, clear_z_top, socket_top_z, clear_d, socket_af, socket_floor.

PG is read for tip_r, root_r, band and hand.

## Topologist FIXes applied (r2, 2026-12-10)

Source: `step12.6.3_topologist_crossreview.md` (PSRU, SIGN WITH EDITS). Keys: KP "Revision r2".

| FIX | Change | Where |
|---|---|---|
| 1 | The carrier nut pocket moves up 1.0: nut centre z_F -107.30, pocket -109.75 to -104.85. The M5 x 45 tip is 1.55 past the nut (at least one 0.80 pitch). Roof web 2.55, floor web 4.55. | KP te_psru.carrier_nut_z; section 9 F-P1 |
| 2 | External members: common with a face blank of r tip_r + 0.5 (`te_psru.blank_ext_r`). The 0.5 x 45 chamfer cones continue out to that radius. Each end's chamfer cone has its own seam at the tooth-0 centre of that end, θ_end = phase + sense x 360 (z_end - z_ref) / lead (`blank.chamfer.seam_deg_at_band_ends`). Rings: a solid disc r 110 with no bore, minus one full-outline cutter. The cutter is one closed outline per section through all 100 spaces, ruled over ends_z, with its seam at the root-land midpoint beside space 0, twisting with the helix (`blank` on the ring members). | te_geo_psru.py members[*].blank; section 2 superseded on blanks |
| 3 | Revolve seams at θ 0 for te_spider_out, te_spider_in, te_carrier_out_top, te_sun_shaft and both ring discs (`te_psru.seam_theta`). The new tie nut pocket sits at θ 180, away from the sun-shaft seam. | sun_shaft.seam_theta_deg |
| 4 | Each tooth band is snapped to its ring band: output -88.30 to -72.30, input -56.20 to -40.20 (`te_psru.ring_out_z`, `ring_in_z`). The code asserts PG parity within 0.01. z_ref comes from the same keys. Twist segment counts are unchanged; the input sun runs 5 x 1.354. | psru() band_z |
| 5 | Ring face classes add 3 radial blind Ø4 ring-pin holes at θ 90 / 210 / 330, from r 110 to r 106 (4 deep), with axes at z_F -80.30 (output) and -48.20 (input). Face classes: one cylinder and one cone tip (118 deg drill point) or one flat floor per hole; 12.6.4 picks one and states it. Web to the root r 102: 4.0. | members[ring].blank.ring_pin_holes |

## Sun held on its cone in both thrust senses (design item)

**The issue.** The chain from the plate to the aft wall has 0.40 end float (Topologist; back-cap lane). Under +Z sun thrust the sun pushes the input spider up through the upper PTFE, while gravity keeps te_spider_out down on the bottom PTFE. So the cone can open by up to 0.40. Changing where the float sits does not close this: whatever the stack does, the sun has to be tied to its own spider in +Z.

**Design: an adjustable tie screw through the seat, with a PTFE running face.**
- **Fasteners (on hand, DN 32 (f), (h)).** ISO 4762 M5 x 50 enters from below te_spider_out. It runs up the sun axis into an M5 nut held in a side pocket of the sun waist.
- **te_spider_out centre, top down:**
  - female seat cone from z_F -102.30 (r 12.5) to -105.30 (r 9.5);
  - flat floor at -105.30, r 3.0 to 9.5;
  - throat D6.0 from -105.30 to -107.30 (web 2.0);
  - counterbore D13.0 from -107.30 to the underside at -114.30.
- **In the counterbore:** PTFE washer 5.5 / 12 x 1.0 (-108.30 to -107.30), then the M5 head (-113.30 to -108.30). The head sits 1.0 above the underside, so nothing protrudes into the R14 output face. The head is reachable from below through the D141 plate bore.
- **te_sun_shaft:**
  - D5.5 hole from the nose face (-104.80) to -57.80, leaving a 6.47 web under the socket floor (-51.33);
  - nut pocket 8.2 wide x 5.2 high at θ 180, z_F -66.45 to -61.25 (te_sun.tie_nut_z -63.95), open at the waist OD and running through the axis; pocket roof 9.92 below the socket floor;
  - DIN 985 M5 nylon-insert nut (te_sun.tie_nut [8.0, 5.0]) drawn down on the pocket floor (-66.45 to -61.45); screw tip at -58.30, 3.15 past the nut.
- **Waist:** D52 from -72.00 (0.30 above the output planet top faces at -72.30) to the input sun at -56.20, with a D32 neck from -72.30 to -72.00. The carrier ring bore r 30 clears it by 4.0, so the ring still slides on over the output sun from below.

**Assembly** (replaces BC steps 3 and 7 for the sun):
1. Drop the nut into the waist pocket.
2. Seat the sun on te_spider_out (its planets and pins already fitted).
3. Fit the PTFE washer and the screw from below.
4. Tighten until the sun has no axial shake and turns by hand on its cone.
5. The nylon-insert nut locks the screw to the sun. The screw and nut turn with the sun, and only the head face runs, on the PTFE.

The adjustment takes up print-length error; no shims.

**Load paths (free-body read, DN 32 (d)):**
- **-Z thrust and weight:** sun, cone, te_spider_out, bottom PTFE, plate. Compression, as before.
- **+Z thrust:** sun hub top, upper PTFE, te_spider_in, aft PTFE, aft wall. Compression. The sun and te_spider_out rise together as one unit inside the chain float; the tie carries only the weight of te_spider_out and the inner barrel.
- **Screw preload loop:**
  - sun nut-pocket floor, down through the output sun hub to the male cone: compression across layers;
  - female cone, floor, then the throat web to the PTFE and head: compression, with a 2.0 web overhang inside r 6.5 in the layer plane;
  - the screw carries the tension.
- Every sun section between the cone (-104.80) and the upper PTFE (-27.20) stays in compression while the cone is seated. No printed part sees cross-layer tension.
- The pocket sits in the waist, above the output teeth, so the screw preload holds the teeth region in compression.
- The PTFE under the head and the cone run at the sun-to-spider relative speed (5/6 of the sun's). Both are faces.

**Sun axial travel (DERIVED):**
- Relative to its cone: 0.00 in both thrust senses (preloaded tie). This is the DN 32 (g) quantity.
- Absolute, the sun and te_spider_out as one unit within the back-cap chain: up to 0.40 (gravity rest at the bottom; +Z thrust lifts the unit to the upper PTFE stop). Rod floor gap 2.0 +0.40 / -0, engagement 22.13 -0.40 / +0 about the drawn pose. The stack is unchanged: 2.0 PTFE washers, gaps as drawn.

**Face classes added:**
- te_spider_out: plane floor -105.30; cylinder throat D6; plane throat underside -107.30; cylinder counterbore D13.
- te_sun_shaft: cylinder D5.5 hole; nut pocket (box: floor, roof, two side planes, closed end at r -4.7 past the axis, opening on the waist cylinder); plane waist step -72.00; cylinder D52 waist.

**Interim state.** params.yaml holds waist_d 32 and carrier_nut_z -108.30 from round 1, so the lane computes with those until 12.6.2 enters r2. The tie fits the D32 waist too: the pocket leaves 11.9 of wall each side.

## Checks run (r2)

- `python build_parts/te_geometry.py` merges: backcap, bevel, members, psru, sentinel.
- `python -m pytest tests/test_topend.py -q -m s3`: **20 passed**.
