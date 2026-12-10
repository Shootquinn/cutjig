# Step 12.6.3 geometry definition: bevel 16/96 (drill and iris) and race (The Loftsman, 2026-12-10)

Code: `build_parts/te_geo_bevel.py` (pure python; `bevel(p, set)`, `race(p)`, `samples(p)`). Samples: `results/topend/geometry_samples_bevel.json`, merged by `build_parts/te_geometry.py` into `results/topend/geometry_samples.json`. Frame z_F, +Z aft (up); (r, z) is the axial half-section. Sources: LR6 = `step12.1a_loftsman/bevel_race_r6.json`; LO = `step12.6.0_loftsman_review.md`; LR2 = `step12.6.0_loftsman_materials_r2.md`; CD = CD Bearing STEPs at the repo root. Values read from the 12.6.2 te_ block unless marked FALLBACK.

Test: `python -m pytest tests/test_topend.py -q -m s3`: 20 passed (TE-G1 to TE-G10 and their ctrl_), after the Topologist FIXes (section 10).

## Corrections to the brief

1. **te_race.web_min 6.05 / 7.00 is a vertical drop at r 151, and TE-G10 reads the least distance.** Vertical, V apex to the root cone at r 151: 6.043 drill, 6.992 iris. Least distance, apex to the root cone line (the root cone sits 11.40 deg off the horizontal plane): 5.923 drill, 6.854 iris (DERIVED). The 12.6.2 block carries 5.923495 / 6.854238 (`step12.6.2_params.md` correction 1); this lane recomputes them to 1e-6.
2. **Seam azimuth.** The gear spaces are centred at 90, 210 and 330 deg (LO 1). All three are multiples of the 3.75 deg pitch, so theta 0 is also a space centre, and a revolution seam at theta 0 would lie under a tool. The seam goes on a tooth centre. The first choice, theta 1.875 deg, lay inside the theta 0 bolt counterbore; the seam is at theta 16.875 deg (180 / 96 + 4 x 3.75, DERIVED; Topologist bevel FIX 1). Each revolved feature of te_drill_flange and te_iris_bevel is sketched on a plane through the Z axis rotated 16.875 deg.
3. **Blank height.** The face cone and the front cone meet at the toe tip, z_F -10.5042 on the drill side and 38.4142 on the iris side. That is 0.0042 outside the 22.5 blank (DERIVED). The revolve profile follows the cones, so the extent is 22.5042. A plane at the key value would leave a 0.027 wide sliver face on the face cone. The key stays 22.5 as the print-size basis.

## 1. Keys read

te_bevel: m, z_gear, z_pinion, alpha, sigma, a_p, a_g, h, face, K, backlash, pitch_d, delta_p, delta_g, cone_distance, zv_p, zv_g, od, blank_drill, blank_iris, apex_z_drill, apex_z_iris, face_apex_z_drill, face_apex_z_iris, heel_pitch_z_drill, heel_pitch_z_iris, iris_underside_z, tool_ext_end (FALLBACK), tool_ext_tip (FALLBACK). te_flange: z_top. te_pinion: z, azimuths_drill, azimuths_iris. te_race: apex_r, ball_d, n_balls, lower_apex_z, upper_apex_z, groove_angle, centre_z, pitch_d, web_min.

Geometry is computed from m, z, alpha, sigma, a_p, a_g, h, K, backlash, face and the heel pitch z. The derived keys (pitch_d, delta_p, delta_g, cone_distance, zv_p, zv_g, od, apex_z, te_pinion.z) are recomputed and compared in `bevel()["key_check"]`. All differences are 0 to 1e-6. Further keys read for the closed half-sections and FIXes: te_bevel.seam_theta, iris_bore_r (FALLBACK), iris_flange_disc_r, iris_flange_disc_z, iris_flange_dowel_d, _r, _theta; te_flange.z_mount, pilot_skirt, bolt_cbore; te_backcap.bolt_pcd, bolt_n, bolt_theta0; te_rod.clear_bore_d; te_pinion.cross_pin_psi (FALLBACK). Key proposals: `step12.6.3_key_proposals_bevel.md`.

## 2. Bevel pair, both sets (equations)

Straight bevel, Sigma 90, alpha 20, Gleason long-short addendum, tapered depth. Pitch, face and root cones pass through the pitch apex (LO 1). Back and front cones are normal to the pitch cone; their apexes lie on the axis at z_F 1004.00 / 821.52 (drill) and -976.09 / -793.61 (iris), apex ± A / cos delta_g and apex ± (A - F) / cos delta_g.

| Quantity | Equation | Value | Tag |
|---|---|---|---|
| Pitch angles | delta_p = atan2(sin Σ, z_g / z_p + cos Σ); delta_g = Σ - delta_p | 9.46232 / 80.53768 deg | DERIVED |
| Cone distance | A = m z_g / (2 sin delta_g) | 170.3174 | DERIVED |
| Heel pitch radius (gear) | m z_g / 2 | 168.000 | DERIVED |
| Pitch apex z_F | heel_pitch_z ∓ 168 / tan delta_g (drill -, iris +) | -32.000 / 59.910 | DERIVED; TE-G1 |
| Addenda, dedenda (heel) | a_G 1.9347, a_P 5.0653, h 7.708; b_G = h - a_G 5.7733, b_P = h - a_P 2.6427; clearance 0.708 | | DERIVED (LR6) |
| Profile shift | x = (a - m) / m = -0.447 gear, +0.447 pinion | | DERIVED |
| Heel pitch thickness | s_G = πm/2 - (a_P - a_G) tan α + K = 4.3586; s_P = πm - s_G = 6.6370; each less backlash / 2 (0.15) | s_G 4.2084, s_P 6.4872 | DERIVED; K 0 DECLARED; backlash 0.30 ASSUMED; TE-G4 |
| Virtual (Tredgold) numbers | Z_v = z / cos delta | 16.2207 / 583.9452 | DERIVED; TE-G3 |
| Back-cone slant at heel pitch | R_bc = Z_v m / 2 = A tan delta | 28.3862 / 1021.9041 | DERIVED |
| Base radius (developed) | r_b = R_bc cos α | 26.6743 / 960.2757 | DERIVED |
| Tip, root (developed) | R_bc + a, R_bc - b | pinion 33.4515, 25.7435; gear 1023.8388, 1016.1308 | DERIVED |
| Start of active profile | ρ_SAP = sqrt(r_b² + (C sin α - sqrt(r_a,mate² - r_b,mate²))²), C = R_bc,p + R_bc,g | pinion 27.0145 (above r_b 26.6743, no undercut); gear 1017.3751 | DERIVED |
| Pinion heel top land | 2 ρ_tip (s/(2R_bc) + inv α - inv acos(r_b/ρ_tip)) | 1.530 before backlash (0.44 m), 1.353 after | DERIVED |
| Toe scale | f = (A - F) / A, F 30 | 0.823860 | DERIVED; TE-G5 |
| Back-cone apex z_F (gear) | apex ± A / cos delta_g | 1004.00 drill / -976.09 iris | DERIVED |
| Front-cone apex z_F (gear) | apex ± (A - F) / cos delta_g | 821.52 drill / -793.61 iris | DERIVED |

Half-section points (r, z_F), gear axis = Z:

| Point | Drill | Iris |
|---|---|---|
| Heel pitch | 168.000, -4.000 | 168.000, 31.910 |
| Heel tip (OD 336.636) | 168.318, -5.908 | 168.318, 33.818 |
| Heel root | 167.051, 1.695 | 167.051, 26.215 |
| Toe tip | 138.670, -10.504 | 138.670, 38.414 |
| Toe root | 137.626, -4.240 | 137.626, 32.150 |
| Face cone, root cone angle to the XY plane | 8.81, 11.40 deg | same, mirrored |

Pinion half-section (axial distance from the gear axis along the pinion axis, z_F), drill: heel tip 167.167, 0.996; heel pitch 168.000, -4.000; heel root 168.434, -6.607; toe tip 137.722, -4.816. Iris: z mirrored about 13.955 (heel tip 26.914, toe tip 32.726). The pinion axis lies at z_F -32.00 / 59.91 and runs radially at the azimuths in te_pinion.azimuths_*. Pinion back-cone apex: 172.667 along the axis.

## 3. Control curves (developed section and wrap)

**Developed heel section.** Polar (ρ, φ) about the back-cone apex. Tooth centred on φ = 0:
- flank at +φ: φ(ρ) = ψ_h - inv(acos(r_b / ρ)); flank at -φ: φ(ρ) = -ψ_h + inv(acos(r_b / ρ)); ψ_h = s / (2 R_bc) + inv α, inv α = 0.0149044.
- ψ_h = 0.1291714 rad (pinion), 0.0169635 rad (gear).
- Involute from max(r_b, ρ_root) to ρ_tip + 0.5. Pinion: radial line from r_b 26.6743 down to the root 25.7435, then the root arc. Gear: involute down to the root arc, since its root 1016.13 lies above r_b. Root arc at ρ_root between adjacent flanks. Developed space half-angle at the root: 0.0750 deg (gear, 2.66 wide), 3.696 deg (pinion).
- At the tool outer edge ρ_tip + 0.5 the tooth half-angle stays positive: gear 0.0678 deg, pinion 0.5023 deg. The flanks of one tooth do not cross before the tool ends, so no tool reaches a tooth centre line.

**Wrap onto the back cone** (LO 1): slant ρ along the back-cone generator, azimuth ψ = φ / cos delta. In member-local coordinates (a = axial distance from the pitch apex toward the heel, q = radius from the member axis): a = A / cos delta - ρ sin delta, q = ρ cos delta. Check: ρ = R_bc gives a = A cos delta, q = A sin delta.

**Toe section** = heel section scaled by f about the pitch apex (front cone). **Mid** = scale (A - F/2) / A. Every flank is a cone through the apex, so the ruled loft heel to toe is exact.

**Member frames.**
- Gear: x = q cos ψ, y = q sin ψ, z = apex + s a, with s = +1 drill (heel above the apex, teeth face -Z) and s = -1 iris (teeth face +Z).
- Pinion at azimuth θ_a: u = (cos θ_a, sin θ_a, 0) along its axis; w1 = (0, 0, s), pointing at the gear pitch generator; w2 = u × w1. Point = (0, 0, apex) + a u + q (cos ψ w1 + sin ψ w2).

**Phases.**
- Gear tooth centres at ψ = 1.875 + 3.75 k deg (16.875 is k = 4); space centres at 3.75 k, which include 90, 210 and 330 (LO 1).
- Pinion tooth centred at ψ = 0, the mesh side, so it sits in the gear space at θ_a. Pinion space centres at 11.25 + 22.5 k deg.
- Revolution seams: gear θ 16.875 deg, 10.27 deg clear of the nearest counterbore edge (drill) and 12.17 deg of the nearest dowel edge (iris); pinion ψ 0 (a tooth centre).

The pinion section must be wrapped. A planar pinion section errs 0.36 (LO 1), and the TE-B15 control fires on it. The gear back cone is 9.46 deg off the axis and stays within 0.010 planar, but the wrap applies to both members.

## 4. Tool construction order (12.6.4 builder, LLM-PLM 2.5 case 3, 2.6)

1. **Blank: PartDesign Revolution** of one closed CCW (r, z_F) polygon per body (material on the left of each edge; `bevel()["half_section"]`), sketched on the plane through Z at θ 16.875 deg. Each edge is named by the face it forms:
   - te_drill_flange (area 2146.59): (10.25, 0) plane z_mount → (118, 0) cylinder skirt ID → (118, -4) plane skirt foot → (124, -4) cylinder skirt OD → (124, 0) plane z_mount → (136.920, 0) front cone → toe tip (138.670, -10.504) face cone → heel tip (168.318, -5.908) back cone (rim) → (165.333, 12.00) plane z_top (race face) → (10.25, 12.00) cylinder bore Ø20.5 → close. Bases: te_rod.clear_bore_d 20.5; te_flange.pilot_skirt [236, 248, 4]; te_flange.z_mount 0, z_top 12.
   - te_iris_bevel (area 829.59): (114, 15.91) plane underside (race face) → (165.333, 15.91) back cone (rim) → heel tip (168.318, 33.818) face cone → toe tip (138.670, 38.414) front cone → (136.920, 27.91) plane top → (126, 27.91) cylinder disc recess → (126, 23.91) plane ledge → (114, 23.91) cylinder bore r 114 → close. Bases: bore r 114 (BC, proposed te_bevel.iris_bore_r); disc recess r 126 line-to-line with the iris flange disc (te_bevel.iris_flange_disc_r), ledge top z 23.91 (iris_flange_disc_z[0]); top z 27.91 = mirror of z_mount 0 about the race mid-plane 13.955 (DERIVED).
   - Later features: drill 12 x Ø6.6 holes and Ø11 x 6 counterbores (floor z 6.0) at PCD 221.0, θ 0 + 30n; iris 6 x Ø4 dowel holes on r 120 at θ 30 + 60n, flat bottoms z 17.91.
   - The back cone continues straight past the heel root. It forms one conical face, and the tool's 1.0 extension past the heel lies in air.
2. **Race groove: PartDesign Groove**, a revolved V triangle on the same sketch plane (section 6).
3. **Tooth-space tool**, OCCT:
   - Developed space profile: right flank of tooth k, root arc, left flank of tooth k+1, closing arc at ρ_tip + 0.5. At least 40 points per involute flank, interpolated as B-splines.
   - Wrap per section 3.
   - Heel section scaled by (A + 1) / A = 1.005871 about the pitch apex; toe section by (A - F - 1) / A = 0.817989.
   - `Part.makeLoft([heel_wire, toe_wire], True, True)` (solid, ruled).
4. **Pattern:** rotate copies about the member axis to every space centre (96 gear, 16 pinion), fuse them into one tool, and make one `PartDesign::Boolean` Cut (Fuse First, Boolean Once). No tool touches a seam (section 3). Gate per LLM-PLM 7.1: valid solid, one solid, volume delta.
5. **Pinion:** the same sequence in the pinion's own frame (axis Z in the part file, placed by the instance placement), seam at ψ 0. The Ø3 cross pin (te_pinion.cross_pin_d, at r 173.08) runs along w2 (ψ 90 / 270); half-angle 14.48 deg in the Ø12 bore and 5.74 deg on the Ø30 hub, so it clears the seam by 75 deg or more (Topologist bevel FIX 4). The bore runs through the full length. te_pinion.shaft_r starts at r 137.72, the toe tip, so the steel shaft lies under the whole face width.

Instance ids for TE-B15 (Body Label = id): te_drill_flange, te_iris_bevel, te_pinion_drill_090 / _210 / _330, te_pinion_iris_090 / _210 / _330. Pinions are built at mesh phase: tooth at ψ 0 toward w1.

## 5. Mesh senses

ω_p is about the pinion's outward radial axis; Ω_g is about +Z. Drill set: Ω_g = -(16/96) ω_p. Iris set: Ω_g = +(16/96) ω_p. Same motor sense gives opposite gear senses. Pitch-line velocities are equal at the heel pitch point: ω_p × (28 w1) = Ω_g ẑ × (168 u).

Axial mesh force on each gear points from the apex toward its heel: +Z on the drill gear, -Z on the iris gear (LR6 thrust_z). Both bodies are pushed toward the race in every direction of rotation.

## 6. Race

| Item | Value | Tag, basis |
|---|---|---|
| Groove form, both | 90 deg included V, flanks ±45 deg (flank_deg [45, -45]) | MEASURED: CONICAL_SURFACE semi-angle 0.785398 rad = 45.000 deg in both `CD Bearing Inner Race (Fore).step` and `CD Bearing Outer Race (Aft).step`; G3 A |
| Ball | Ø12.70, 74, full complement, pitch Ø302.00 (r 151.00) | DECLARED (CD, H5) |
| Chord gap | 2R sin(π/n) - d = 0.1172 per pitch | DERIVED; TE-G8 |
| Lower V (te_drill_flange back face, opens +Z) | apex (151.00, 4.50); depth 7.50 from z_F 12.00; face width r 143.50 to 158.50 | DERIVED (LR2 1) |
| Upper V (te_iris_bevel underside, opens -Z) | apex (151.00, 22.46); depth 6.5505 from z_F 15.91; face width r 144.449 to 157.551 | DERIVED |
| Ball centre | (151.00, 13.48), midpoint of the apexes. 6.3498 from every flank; ball radius 6.35 | DERIVED; TE-G8 within 1e-3 |
| Contacts | r 146.510 and 155.490 at z_F 8.990 (lower) and 17.970 (upper) | DERIVED |
| Face gap | 3.91 (z_F 12.00 to 15.91) | DERIVED |
| Web, root cone to groove (least) | 5.9235 drill, 6.8542 iris, at the V apex | DERIVED; TE-G10 |
| Flank cones (analytic) | lower: inner flank apex on the axis at z_F 155.50, outer at -146.50; upper: inner flank at -128.54, outer at 173.46 | DERIVED |

Revolve sketch: the V triangle apex, face-left and face-right points, on the θ 16.875 plane. Nothing else cuts within r 143 to 159 on either face. The drill M6 counterbores (r 110.5) and the iris flange dowels (r 120) lie inboard. The bolt counterbore edge at r 116 is 27.5 from the groove edge.

## 7. Face classes to expect (Topologist)

te_drill_flange and te_iris_bevel, toothed band and race:
- Planar: race face annulus, split by the groove into r < 143.50 and r > 158.50 (iris: 144.449 / 157.551); flange underside z_F 0 (drill).
- Conical, analytic (face and root cones through the pitch apex; back cone apex z_F 1004.00 / -976.09, front cone apex 821.52 / -793.61, drill / iris):
  - face cone: 96 top-land strips;
  - root cone: 96 strips;
  - back cone: 96 tooth heel faces plus the rim to the race face, one face with them where uncut;
  - front cone: 96 toe faces plus the inner skirt.
- Conical, analytic, race: 2 V flank cones per body (semi-angle 45).
- B-spline: 192 tooth flank faces (ruled), plus the pinion flank-to-root radial strips (32 per pinion, ruled planar-in-section).
- Drill flange body: planes z 0 (annuli r 10.25 to 118 and 124 to 136.92), z -4 (skirt foot) and z 12; cylinders r 10.25, 118 and 124; 12 counterbore cylinders Ø11 with floor planes at z 6.0; 12 hole cylinders Ø6.6.
- Iris bevel body: planes z 15.91, 23.91 and 27.91; cylinders r 114 and 126; 6 dowel cylinders Ø4 on r 120 with flat bottoms at z 17.91.
- Seams: the θ 16.875 deg line, on a tooth centre, clear of every hole. Faces carrying it: top-land strip, rim and skirt cones, planes, bore and recess cylinders, V cones. No B-spline face carries a seam.

Pinions: face, root, back and front cones; 32 involute flank B-splines; 32 radial strips below r_b; 16 root strips; bore cylinder; hub per te_pinion keys. Seam at ψ 0, through a tooth.

## 8. Printed-race free-body read (DN 32 (d))

Moment arms and out-of-plane loads the printed design adds, beyond the problem's own FBD:

| # | Item | Real path | Print-added arm or cross-layer load | Disposition |
|---|---|---|---|---|
| R1 | Race grooves | iris mesh thrust and weight (-Z) → upper V → balls → lower V → drill flange | None. Grooves are integral (DN 32 (a)); no insert, recess, cage, keeper, clip or tab | none found |
| R2 | V flank contact | 45 deg normals into the body | Compression into the solid; no tension across layers. Both race faces print on the bed; the V roof prints at 45 deg, self-supporting | none found |
| R3 | Race radius vs mesh | mesh mean radius 153.2 vs race 151.0 | 2.2 radial offset in the problem's own FBD: the race lies under the tooth band, and the thrust passes through the web (5.92 / 6.85) without an overhang | problem FBD, not print-added |
| R4 | Gear tooth bending, both 96T | tangential tooth load, tooth height along the back cone (cos 9.46 deg = 0.986 of it axial) | Cross-layer: the ring prints flat (round part, full bed), so root bending tension runs along Z across layers. No other orientation fits the 336.6 ring on the 360 bed. The gear carries the short addendum (a_G 1.935, x -0.447), which puts the tip load 7.71 from the root | found; not removable by orientation. OPEN for the team |
| R5 | Pinion toothed band on the shaft | mesh at mid-face r ≈ 153 → steel stub shaft → bushings r 178.83 to 218.83 | None in the print. The shaft spans r 137.72 to 230.83 under the full face width (te_pinion.shaft_r); the 25.6 overhang to the inner bushing is in the steel shaft. Pinion prints axis-vertical, so tooth bending lies in the layer plane | none found |
| R6 | Iris flange to iris bevel, 6 x Ø4 dowels on r 120 (LR2 F5) | torque at r 120, dowel shear at the seat face | Arm = seat gap. Defined line-to-line: the flange disc underside z_F 23.91 seats on the bevel ledge, so the shear plane is the seat and the arm is 0 | designed out (seat face = shear plane) |
| R7 | Drill flange bolts, PCD 221.0, heads flush at z_F 12 (LR2 F1) | cup wall → flange | Covered by LR2 F1; the counterbores lie 27.5 inboard of the groove | none new |

R4 is the one item a geometry change in this lane cannot remove. It goes to the orchestrator.

## 9. Samples (TE-G3, TE-G5, TE-B15)

- `bevel.<set>.<gear|pinion>`: heel and toe developed flanks (8 radii from ρ_SAP to ρ_tip, both senses), `scale` 1 and f; `heel3d` and `toe3d` in z_F.
- Gear teeth sampled: the seam tooth at 16.875 deg and the two teeth beside each space at 90, 210 and 330. Pinion teeth sampled: ψ 0 and 22.5.
- `members`: bevel_drill, bevel_iris (336 points each: heel, mid, toe); pinion_<set>_<az> (96 points each), on the instance ids of section 4.
- Lane file writes the top-level `sentinel` "TOPEND_SAMPLES_OK". `te_geometry.write_samples` stops on a duplicate top-level key, so the PSRU and back-cap lane files must not write it.

## 10. Topologist FIXes applied (`step12.6.3_topologist_crossreview.md`, bevel 1 to 4)

| FIX | Change | Where |
|---|---|---|
| 1 Seam in the θ 0 counterbore | Seam moved to θ 16.875 deg (tooth centre, 180 / 96 + 4 x 3.75); 10.27 deg clear of the nearest Ø11 counterbore edge, 12.17 deg of the nearest Ø4 dowel edge (`seam_hole_clearance_deg`). params.yaml carries 1.875; the code prints KEYCHANGE until the key is changed | code `bevel()`; samples (seam tooth 16.875); sections 0, 3, 4, 6, 7, 9; key proposals |
| 2 Closed half-sections | One closed CCW polygon per body with a face class per edge (`half_section`, `half_section_area`); iris inner region defined: bore r 114, ledge z 23.91, disc recess r 126, top z 27.91. Polygons equal the Topologist's | code; section 4 step 1, section 7 |
| 3 Back and front cone apexes | Text corrected: only pitch, face and root cones pass through the pitch apex; back cone apex z_F 1004.00 / -976.09, front cone apex 821.52 / -793.61 (`front_cone_apex_z` added) | code docstring; sections 2, 7 |
| 4 Pinion cross pin direction | Pin along w2 (ψ 90 / 270), `pinion_cross_pin_psi_deg`; key te_pinion.cross_pin_psi 90 proposed | code; section 4 step 5; key proposals |

Rerun: `python build_parts/te_geometry.py` merged bevel, backcap and psru; `python -m pytest tests/test_topend.py -q -m s3`: 20 passed.
