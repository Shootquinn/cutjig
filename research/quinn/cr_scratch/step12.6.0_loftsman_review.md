# Step 12.6.0 Loftsman review (The Loftsman, 2026-12-10)

SIGN WITH EDITS

LR6, MAT, BC as in the plan; PG = `step12.1a_intake/psru_gears.json`; PI = `step12.1a_intake/psru_interference.json`. Numbers DERIVED unless tagged.

**1. FIX. Plan A, 12.6.3, bevel bullet. The tooth definition is incomplete.** Replace the bullet with:
"Straight bevel 16/96, Σ 90, α 20. All cones (pitch, face, root) pass through the pitch apex (tapered depth, LR6; LR6 toe tip z_F -10.50 = heel tip scaled 0.8239 about apex -32.00). Heel section: Tredgold involute on the virtual gear, Z_v 16.221 / 583.945, x +0.447 / -0.447 (= (a - m) / m). Heel pitch circular thickness, K = 0 (DECLARED): s_P 6.637, s_G 4.359 (s_G = p/2 - (a_P - a_G) tan α), each less backlash / 2. te_bevel.backlash 0.30 circular at heel pitch (ASSUMED: 0.10 cut class plus 2 x 0.10 printed runout, MAT). Pinion heel top land 1.53 = 0.44 m, check ≥ 0.25 m. Pinion sections are wrapped onto the back cone (slant 28.39) and front cone (23.39): developed (ρ, φ) maps to slant ρ, azimuth φ · R_bc / r_p. A planar pinion section errs 0.36 across 9 mm (s² / 8R_bc); the gear section stays planar (0.010). Tooth-space tool: ruled loft heel to toe, extended 1.0 past each end and 0.5 past the face cone. The revolution seam sits on a tooth centre line; no tool meets the seam (LLM-PLM section 11 item 1). Gear space centred at θ 90, 210, 330; pinion tooth in it."

**2. FIX. Part list rows te_drill_flange, te_iris_bevel; TE-B13 control.** 337.15 is the T12a-3 bound with addendum m (336 + 2 x 3.5 cos 80.538). Gleason tooth: 336.64; BC uses r 168.32. Replace "OD 337.15" with "OD 336.64 (te_bevel.od, DERIVED, Gleason a_G 1.935)"; the TE-B13 passing control reads te_bevel.od.

**3. FIX. Plan A, 12.6.3, PSRU bullet. The quarter-turn rule does not apply and the rebuild has no tooth proportions.** Twist over the 16 face (16 tan β / r_p): sun 20 and input planets 18.06 deg, output planets 9.03, input sun 6.02, rings 3.6. One ruled segment errs 0.27 at the sun tip (22 (1 - cos 9.03 deg)); 8 segments, 0.004. The rebuild stands: the STEP overlaps 3.20 mm3 (output sun-planet) and 29.56 mm3 (input) as placed (PI); its sun lead 323.99 gives β 21.2 (319.01 at 21.5, PG). Replace the bullet with:
"PSRU helical gears rebuilt: m_t 2.000 (DECLARED, planet centres r 60.000 / 80.000 MEASURED, PG), β 21.5 DECLARED, m_n = 2 cos β = 1.86084 DERIVED; α_n 20 and x 0 DECLARED. Per member keys from PG (MEASURED): tip_r, root_r, toothed z band, hand (suns L, planets R, rings R). Contact ratios 1.26 / 1.79 output, 1.39 / 1.83 input (sun-planet / planet-ring); tip lands ≥ 1.29. Twisted sections at segment twist ≤ 2 acos(1 - 0.005 / r_tip). Planet k phase ψ_k = ψ_0 + θ_k (1 + z_s / z_p), mod 2π / z_p. STEP parity: tooth count, tip_r, root_r, hand within 0.01; no volume parity (bores and hubs change)."

**4. FIX. Plan A, 12.6.3. Back cap geometry is not defined, though M7 names it.** Add bullet: "Back cap cup, plate, spacers: revolve profiles from `step12.1b_back_cap/back_cap_section.json` corner points; holes: 12 x M6 heat-set on PCD 142.01 at 0 + 30n deg; ring pins 2 x 3 x Ø4 radial at θ 90 / 210 / 330, z_F -80.30 and -48.20 (mid-face of each ring, BC); barrel dowels 6 x Ø4 at z_F -123.5. Topologist signs their face classes."

**5. FIX. Plan A, part list row te_iris_flange.** "z_F 23.91 to 31.91" drops the hub boss carrying the Ø3 cross pin at z_F 19.91 (BC). Replace with "disc r ≤ 126, z_F 23.91 to 31.91; hub boss r ≤ 15, z_F 15.91 to 23.91; Ø3 cross pin axis z_F 19.91 (BC, DECLARED)".

**6. FIX. Plan A, make-route bullet "Rod: full-length 8 A/F hex bar".** The hex now passes the sun shaft's Ø14.8 top (z_F -27.20 to -19.20, corner wall 2.78, BC correction 1), which R15 took out of the torque path. Add: "Sun shaft socket: hex 8 A/F from the floor (z_F -51.33 = 31.91 - 81.24) to -27.20 (22.13 engagement in Ø24.8); round Ø10.0 clearance from -27.20 to -19.20 (wall 2.40; hex corners Ø9.24)." Keys te_sun.socket_floor, te_sun.clear_d.

**7. FIX. Tests (SE section B).**
- Add TE-B15 (12.6.4): every `geometry_samples.json` point (heel, mid, toe; three z per PSRU member) lies within 0.01 of the built tooth face. Controls: planar pinion section (0.36), one-segment sun (0.27). TE-B7 and TE-M3 miss thin teeth.
- TE-G6 tag β 21.5 DECLARED (MAT correction 2). TE-G7 centre distance from m_t (m_n 1.8608 gives 59.999 against 60.000).
- TE-G8 gap = 2R sin(π/n) - d_ball (chord, LR6): +0.117. TE-G4 reads K and backlash (finding 1).

**8. NOTE. Race web, TE-G10.** Root cone through the apex (heel root r 167.05, z_F 1.69): web under the V insert floor (z_F 2.5), vertical, 4.04 at r 151, least 2.03 at r 161. MAT's 4.21 does not reproduce. Key te_race.web_min from te_geometry; TE-G10 reads it. Iris side least 5.01 at r 159. Printed host recess: slip fit plus bond (te_race.recess_clear).

**9. NOTE. F11 sizes; sequence.** All five carry a basis (blanks 22.5, pinion 39.61 x 65.99, inserts 20 x 9.5 and 16 x 6.92, dowels 44.5 and 12, rings 2). Printed parts are net shape: allowance 0; machining allowance on make_alt only. Cross-review 12.6.3 precedes the first build.

Word count: 899
