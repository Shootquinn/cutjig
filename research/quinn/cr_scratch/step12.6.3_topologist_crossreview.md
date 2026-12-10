# Step 12.6.3 cross-review: topology, all three geometry lanes (2026-12-10)

Inputs: `step12.6.3_loftsman_geometry_{bevel,backcap,psru}.md`, `build_parts/te_geo_{bevel,backcap,psru}.py`, `results/topend/geometry_samples_{bevel,backcap,psru}.json`, `step12.6.3_backcap/backcap_check.py`, `step12.6.3_psru/sun_seat_probe.json`, key proposals of each lane, params.yaml te_ block (working tree), LO 1 and LO 4, LR2, DN 32, LLM-PLM 2.5, 2.6, 7.1, 11 item 1.

Frame z_F, +Z aft (up). (r, z) is the axial half-section. r is a radius (per side) and d or Ø a diameter unless stated. Angles θ are azimuths about +Z, measured from +x_F. A half-angle is the angular half-width of a hole or pocket about its own axis, asin(hole radius / hole-axis radius). Key changes from this review: `step12.6.3_key_proposals_topologist.md`.

## Runs

| Run | Result |
|---|---|
| `python -m pytest tests/test_topend.py -q -k "G1 or G2 or G3 or G4 or G5 or G8 or G10"` | 14 passed (7 TE, 7 ctrl_) |
| `python -m pytest tests/test_topend.py -q -k "G6 or G7"` | 4 passed (2 TE, 2 ctrl_) |
| `python research/quinn/cr_scratch/step12.6.3_backcap/backcap_check.py` | RESULT PASS: K1 to K5 pass; 6 of 6 controls fired; SENTINEL present |

The TE-G9 regex passes on any line carrying both the verdict word and the reviewer role. Per-lane verdict lines below carry no role name. The TE-G9 line is the last line of the file. NOTE to the Software Engineer: the regex would also pass on a prose line naming both words; anchoring it to a line that starts with the role name closes that.

---

## Lane 1: bevel 16/96 (drill and iris) and race

SIGN WITH EDITS

**Sign checks that pass (no action).**
- Gear phases: tooth centres at 1.875 + 3.75k deg; space centres at 3.75k. The pinion azimuths are 90, 210 and 330 deg, which equal 3.75 x 24, 56 and 88, so each one is a space centre. The pinion tooth at ψ 0 sits in that space. No tooth meets a tooth at assembly.
- Mesh sense, pitch-point velocity: ω_p u × (28 w1) = Ω ẑ × (168 u), where 28 is the pinion heel pitch radius and 168 the gear heel pitch radius (both m z / 2, DERIVED). Drill w1 = +ẑ: at θ_a 0, u × ẑ = -ŷ, so -28 ω_p = 168 Ω and Ω = -ω_p / 6. Iris w1 = -ẑ: Ω = +ω_p / 6. Both match `gear_omega_per_pinion_omega` in `te_geo_bevel.py`.
- Pinion frame handedness: w1 × w2 = w1 × (u × w1) = u. So (w1, w2, u) is right-handed and det = +1 for both sets.
- Tool reach: at ρ_tip + 0.5 (developed), the tooth half-angle stays positive: gear 0.0678 deg, i.e. half-width 1024.34 x 0.0678 π/180 = 1.21; pinion 0.5023 deg, half-width 0.30. Adjacent space tools are therefore disjoint, and no tool reaches a tooth centre line. Heel extension: the tool root at scale 1.005871 lies at (168.03, 1.893); the back cone at z 1.893 lies at r 167.02, so the tool root lies 1.0 outboard of the rim (in air). Toe extension: the tool root at scale 0.817989 lies at (136.65, -4.44); the front cone at z -4.44 lies at r 137.66, so the tool root lies inboard of the toothed band, below the flange underside z 0 (in air). Neither extension gouges the body.
- Race, correct body and side: the lower V apex at z_F 4.50 lies inside te_drill_flange (body z -10.50 to 12.00), with its mouth at the back face z 12.00, so it opens +Z. The upper V apex at z_F 22.46 lies inside te_iris_bevel (body 15.91 to 38.41), with its mouth at the underside z 15.91, so it opens -Z. Ball centre (151.00, 13.48) is the midpoint of the apexes. The distance from the centre to each 45 deg flank is (22.46 - 13.48) sin 45 = (13.48 - 4.50) sin 45 = 6.3498, against a ball radius of 6.35. Contacts at r 146.51 / 155.49 and z 8.99 / 17.97 lie inside each groove mouth (r 143.50 to 158.50 lower, 144.449 to 157.551 upper). Each V triangle lies on the material side of its face, so the Groove removes material in each case. TE-G8 and TE-G10 pass.
- Straight bevel thrust: the axial force on each gear runs from the apex toward its heel in both rotation senses. That is +Z on the drill gear and -Z on the iris gear, so both gears load the race.

**Mesh senses (which flank drives).** The pinion drives. The gear +φ flank is the flank whose outward normal faces +θ (counter-clockwise seen from +Z). The pinion +φ flank faces +ψ about its own outward axis u (right hand). "+φ" and "-φ" follow the lane's section 3 flank equations. In the samples, `sense` -1 is the +φ flank and `sense` +1 is the -φ flank.

| Set | Pinion sense | Gear sense | Loaded pinion flank | Loaded gear flank |
|---|---|---|---|---|
| drill | ω_p > 0 | Ω < 0 (CW from +Z) | +φ | +φ |
| drill | ω_p < 0 | Ω > 0 | -φ | -φ |
| iris | ω_p > 0 | Ω > 0 (CCW from +Z) | +φ | -φ |
| iris | ω_p < 0 | Ω < 0 | -φ | +φ |

Check, drill set at θ_a 0 with ω_p > 0: the pinion +φ flank at its mesh tooth faces w2 = u × w1 = -ŷ. It pushes the gear flank that faces +ŷ = +θ, which is the gear +φ flank. The gear moves -ŷ, so Ω < 0. On the iris set, w2 = +ŷ, so the pinion pushes the gear flank facing -θ (-φ), and Ω > 0.

**Placement composition into z_F.** The gears are built in z_F with an identity placement. Pinion part file: axis +Z = u (outward), +X = w1 (the ψ 0 tooth, toward the gear), origin at the common pitch apex. The body then lies at local z 137.72 to 177.33 (te_pinion.section). Instance placement: rotation columns [w1, w2, u], translation (0, 0, apex_z).
- Drill at θ_a: w1 = (0, 0, 1), w2 = (sin θ_a, -cos θ_a, 0), u = (cos θ_a, sin θ_a, 0), t = (0, 0, -32.00).
- Iris at θ_a: w1 = (0, 0, -1), w2 = (-sin θ_a, cos θ_a, 0), u as for drill, t = (0, 0, 59.91).
- det = +1 for both; worked at θ_a 90: drill [[0,1,0],[0,0,1],[1,0,0]] (columns w1, w2, u), iris [[0,-1,0],[0,0,1],[-1,0,0]].

**Findings**

1. FIX. Section 4 step 1, section 7, key proposal te_bevel.seam_theta. **The seam at θ 1.875 deg runs through the θ 0 drill bolt counterbore.**
   - Defect: the Ø11 counterbore at r 110.5 spans θ ±asin(5.5 / 110.5) = ±2.853 deg, so the seam at θ 1.875 lies inside it. The Ø6.6 hole spans ±1.711 deg, so its edge lies 0.164 deg (0.32 at r 110.5) from the seam.
   - Faces affected: the lane's own section 7 puts the seam on the planar back face and underside (race face annuli). The hole boundary would then cross the seam edge on the z 12 face and lie 0.32 from it on the z 0 face.
   - Invariant: no cutter boundary meets a seam edge (LLM-PLM 11 item 1), with a margin of at least one hole radius.
   - Fix: seam at θ 16.875 deg (1.875 + 4 x 3.75, a tooth centre). Clearances: 13.125 deg to the nearest bolt (30) and 16.875 to the bolt at 0; 13.125 deg to the iris dowel at 30 (Ø4 on r 120, half-angle 0.955); 73.125 deg to the space at 90. Key te_bevel.seam_theta 16.875, formula 180 / z_gear + 4 x 360 / z_gear.
   - Owner: bevel lane, then the 12.6.4 builder.
2. FIX. Sections 4 and 7. **Neither 96T body has a closed, ordered revolve profile, and the iris inner region is not defined.** Section 4 gives the toothed band only ("Inside r 136.92 the flange body follows the te_flange keys"; iris "mirrored"). The 12.6.4 build needs one closed CCW (r, z_F) polygon per body, with a face class for each edge, as the back-cap lane provides. From the te_ keys and the lane's points (DERIVED), these are the polygons to confirm or correct:
   - te_drill_flange: (10.25, 0) → (118, 0) → (118, -4) → (124, -4) → (124, 0) → (136.920, 0) → toe tip (138.670, -10.504) → heel tip (168.318, -5.908) → (165.333, 12.00) → (10.25, 12.00) → close.
     - Bases: bore Ø20.5 (te_rod.clear_bore_d); pilot recess Ø236 x 4 and skirt OD 248 (te_flange.pilot_skirt); the groove is a later Groove feature.
     - Orientation: each edge has material on its left. Signed area is positive.
   - te_iris_bevel: (114, 15.91) → (165.333, 15.91) → heel tip (168.318, 33.818) → toe tip (138.670, 38.414) → (136.920, 27.91) → (126, 27.91) → (126, 23.91) → (114, 23.91) → close.
     - Bases: ledge r 114 to 126, top z 23.91 (te_bevel.iris_flange_disc_r, _disc_z); disc recess r 126 line-to-line with the iris flange disc; top face z 27.91 = mirror of z 0 about the race mid-plane 13.955.
     - Orientation: CCW, positive area.
     - If the lane intends a different iris top or bore, it states it in its file.
   - Add these face classes:
     - drill: planes z 0 (two annuli, r 10.25 to 118 and 124 to 136.92), z -4 (skirt foot) and z 12; cylinders r 10.25, 118 and 124; 12 counterbore cylinders Ø11 with their floor planes at z 6.0; 12 hole cylinders Ø6.6.
     - iris: planes z 15.91, 23.91 and 27.91; cylinders r 114 and 126; 6 dowel cylinders Ø4 on r 120 with flat bottoms at z 17.91.
   - Owner: bevel lane.
3. FIX. Section 2 first line, section 7 "Conical, analytic, through the pitch apex", and the `te_geo_bevel.py` docstring. **Back and front cones are listed as passing through the pitch apex.**
   - Defect: LO 1 says pitch, face and root. The back and front cones are normal to the pitch cone, so their apexes lie elsewhere on the axis:
     - back cone apex z_F 1004.00 drill and -976.09 iris (lane section 2, apex ± A / cos δ_g);
     - front cone apex z_F 821.52 drill and -793.61 iris (apex ± (A - F) / cos δ_g = ±140.317 / 0.164399; check: through the toe tip (138.670, -10.504) at slope tan 9.462 deg = 0.16667).
   - Risk: a builder face check that asserts "cone apex = pitch apex" would reject the correct heel, toe, rim and skirt faces.
   - Fix: correct the text. The numbers in the code are right.
   - Owner: bevel lane.
4. FIX. Pinion hub, te_pinion.cross_pin_*. **The Ø3 cross pin direction is not stated, and the pinion seam sits at ψ 0.**
   - Defect: a pin along w1 (ψ 0) would pierce the Ø12 bore and Ø30 hub cylinders at ψ 0 and 180, which is on the seam.
   - Fix: pin axis along w2 (ψ 90 / 270). Its half-angle is 14.48 deg in the bore (asin(1.5 / 6)) and 5.74 deg on the hub (asin(1.5 / 15)), so it clears the seam by 75 deg or more. Key te_pinion.cross_pin_psi 90.
   - Owner: bevel lane, then the 12.6.4 builder.
5. NOTE. Section 4 step 3, tool orientation.
   - Gate each per-space loft before fusing: `isValid()` and Volume > 0. If the volume is negative, the wire order produced an inverted solid, and the builder reverses it.
   - Heel and toe wires are scaled copies about the apex with the same point order and start point. That fixes the ruled correspondence.
   - The 96 (gear) or 16 (pinion) tools are disjoint (finding basis above), so the fused tool is a compound of 96 or 16 solids. The LLM-PLM 7.1 "one solid" gate applies to the cut result. Expected volume delta = Σ (tool ∩ blank).
6. NOTE. Section 8 R4 (cross-layer tooth-root bending on both 96T rings): not topology. It stays open with the orchestrator, as the lane states.

---

## Lane 2: back cap

SIGN

**Sign checks that pass.**
- Profiles: all six are closed and CCW in (r right, z up), with signed areas 2422.40, 416.00, 197.40, 112.70, 39.50 and 15.40 (K1, control fired). The outward normal is the right-hand normal of each directed edge. Edge-by-edge check on the cup: rim +r (material up), OD +z (material at r < 118), aft face -r (material below z 0), rod bore -z (material at r > 10.25), aft-wall underside +r (material above z -12), upper bore -z, shoulder +r, lower bore -z. Each has material on its left.
- Nut pocket half-spaces: the bolt is inserted from above (head at z 6.0) and tightening draws the nut toward the head, i.e. +Z. The nut top bears on the pocket roof at z_F -25.0, whose material lies above it, so the roof face's outward normal is -Z, into the pocket. The nut top normal is +Z, giving opposite normals and face contact. The pocket is 10.2 = A/F 10 + 0.2 wide and 5.4 = m 5.2 + 0.2 high. The Ø6.6 bolt hole (r 107.2 to 113.8) lies inside the pocket's radial span (104.611 to 118).
- Stack order: plate, lower spacer, output ring, mid spacer, input ring, cup shoulder, all line-to-line at 0.000 (K2; extent 128.500 = te_backcap.length; section overlap 0 mm² across 10 members).
- Ring thrust has a line-to-line path in both directions. Under +Z: output ring → mid spacer → input ring → cup shoulder at -40.2. Under -Z: rings → lower spacer → plate → barrel dowels.
- Seam at θ 15 deg. Half-angles of the features: bolt and pocket at 0 + 30n, 2.48 deg at the OD r 118; ring pins at 90/210/330, 0.97 deg; barrel dowels at 30 + 60n, 1.50 deg at r 76.3. The seam is 12.5 deg or more from every hole edge.
- Placement: all back-cap parts are built in z_F with an identity placement, revolved about +Z.

**Ruling: the two 0.20 gaps (aft PTFE top to the aft wall at -12.00; bottom PTFE top to the te_spider_out underside at -114.30).** These gaps are the axial running clearance the stack needs. They are not a defect.
- Basis: with the sun seated on the spider cone (DN 32 (g); PSRU lane section 6), the members between the two fixed thrust faces form one rotating chain: plate top -116.50 → bottom PTFE 2.0 → te_spider_out 12.0 → cone seat (sun hub bottom fixed 1.00 above the spider top, no play) → te_sun_shaft hub bottom -101.30 to hub top -27.20 (74.10) → upper PTFE 1.0 → te_spider_in 12.0 → aft PTFE 2.0 → aft wall -12.00.
- Chain sum: 2.0 + 12.0 + 1.0 + 74.10 + 1.0 + 12.0 + 2.0 = 104.10, against a space of -12.00 - (-116.50) = 104.50.
- The two gaps are therefore one end float of 0.40 for the whole chain. With shims there would be no running clearance between rotating spiders and fixed thrust faces. With no float the chain would be a closed loop of printed lengths that binds on any print error.
- The DN 32 (g) "no float" is the sun relative to its spider, and that is zero (cone seat).
- Consequences (NOTE, no change):
  - Under gravity the chain settles: bottom gap 0, aft gap 0.40.
  - With the rod fixed by the iris flange cross pin, the rod floor gap ranges 2.0 ± 0.20 and engagement 22.13 ∓ 0.20 about the drawn pose (TE-M7 reads the drawn pose).
  - Under +Z sun thrust (one iris direction), the sun can lift off its cone by up to 0.40, since the output spider gets no net axial force from its planets and stays down. The lower end is then centred radially by the 3 output planets.
  - The 0.40 depends on the PTFE thicknesses 2.0 and 1.0 (sheet on hand, thickness not on file). If the sheet differs, the float changes by the difference.

**Findings**

1. NOTE. Correction 7 and section 3. **The ring band interface is stated as a constraint on the PSRU lane, and the PSRU lane meets it.** The PSRU lane (C6, KP contract notes) holds te_ring_out at z_F -88.30 to -72.30 and te_ring_in at -56.20 to -40.20, OD 220. The PSRU tooth bands match these to 0.006 (PSRU finding 4). The constraint lives in prose in two files and in the `BC` constants of `te_geo_backcap.py`; params has no ring z key. Proposed keys te_psru.ring_out_z, ring_in_z and ring_od, read by both lanes (`step12.6.3_key_proposals_topologist.md`). Owner: 12.6.2 merger.
2. NOTE. Face classes for 12.6.4 are as listed in the lane's section 4. Per nut pocket: roof and floor planes (z -25.0, -30.4); 2 side planes at ±5.1 tangential; 2 inner-end planes meeting at r 104.611; the opening on the OD cylinder r 118. Per hole: one cylinder. There are no cones and no blends.

---

## Lane 3: PSRU and sun seat

SIGN WITH EDITS

**Sign checks that pass.**
- Tooth counts: z_r = z_s + 2 z_p gives 20 + 80 = 100 (output) and 60 + 40 = 100 (input). Equal spacing needs (z_s + z_r) / n to be an integer: (20 + 100) / 3 = 40 and (60 + 100) / 5 = 32.
- Planet phase rule. Planet tooth 0 sits at ψ_k = θ_k + π + π/z_p + (θ_k - φ_s) z_s/z_p, mod 2π/z_p. Derivation: a sun tooth at θ_k needs a planet space at θ_k + π, i.e. a planet tooth at θ_k + π + π/z_p. Turning the sun by ε turns the planet by -ε z_s/z_p (external mesh).
  - Output (pitch 9 deg): θ 30 gives 229.5 mod 9 = 4.5; θ 150 gives 409.5 mod 9 = 4.5; θ 270 gives 589.5 mod 9 = 4.5.
  - Input (pitch 18 deg): θ 90 gives 549 mod 18 = 9; θ 18 gives 261 mod 18 = 9.
  - Both match the lane's table.
- Ring phase: φ_r = θ_k + ε_k z_p/z_r. In an internal mesh, the ring turns in the same sense as the planet. Output: ε = 1.5 deg, so 30 + 0.6 = 30.6 mod 3.6 = 1.8 deg, matching the lane.
- Hands and leads: sun L with planet R (external, opposite hands); planet R with ring R (internal, same hand). Sun twist rate -360/L_s. The planet must turn (z_s/z_p) x 360/L_s = 360/L_p with L_p = L_s z_p/z_s. The ring must turn (z_p/z_r) x 360/L_p = 360/L_r. The phase set at z_ref therefore holds at every z.
- Drawn mesh: the least clearance of 0.140 to 0.155 on each flank is half the 0.30 backlash, with no penetration (lane script). TE-G6 and TE-G7 pass.
- Sun thrust sign: on a left-hand tooth the tooth line in the unrolled (t, z) plane has direction (-k r, 1), where k = 2π/lead and r is the pitch radius, and the leading-flank normal is (1, k r). The planet pushes back along -(1, k r): -t (reaction torque) and -z. So with the sun driving counter-clockwise from +Z, the sun is pushed -Z onto the cone, matching the lane. The ring takes the equal +Z reaction (planet net axial 0), which travels through the back-cap stack to the cup shoulder (line-to-line path above).

**Mesh senses (which flank drives).** The sun drives and the rings are fixed. +ψ is the flank whose outward normal faces counter-clockwise about the member's own axis, seen from +Z.

| Sun sense (from +Z) | Sun flank | Planet flank at the sun mesh | Planet flank at the ring mesh | Ring tooth flank | Carrier | Sun axial |
|---|---|---|---|---|---|---|
| CCW | +ψ | +ψ | -ψ | +ψ | CCW, 1/6 (out), 0.375 (in) | -Z onto the cone |
| CW | -ψ | -ψ | +ψ | -ψ | CW | +Z onto the upper PTFE |

Check at θ_k 0 (planet centre +x): the sun surface at x 20 moves +ŷ and pushes the planet's flank facing -ŷ at the planet's local angle 180 deg. At that angle, +ψ points (−sin 180°, cos 180°) = -ŷ, so the loaded flank is the planet's +ψ flank. The torque on the planet is (-20)(+F) < 0, i.e. CW. The ring reacts +ŷ at the planet's local angle 0, on the planet -ψ flank and the ring +ψ flank. Planet teeth carry load on opposite flanks at the two meshes.

**Ruling (1): sun seat.** An edge seat (male cone on the sharp Ø25 bore edge of the spider) does not meet DN 32 (g): it is a line contact on an edge, with no cone on the spider. The lane draws a matching female 45 deg countersink in the te_spider_out top, so it meets (g) as drawn.
- Shared cone: r(z) = 12.50 + (z + 102.30). Apex on the axis at z_F -114.80 for both members, so the two surfaces are coaxial and coincident.
- Male, on te_sun_shaft: r 10.00 at -104.80 to r 13.50 at -101.30. Material lies at r < r(z), so the outward normal in (r, z) is (+1, -1)/√2.
- Female, on te_spider_out: r 12.50 at -102.30 to r 9.50 at -105.30. Material lies at r > r(z), so the outward normal is (-1, +1)/√2.
- The dot product of the two normals is -1, so this is face contact. The reaction on the sun, along the female normal, has a +z component, which carries the -Z load, and a radial component, which centres the sun.
- Contact band r 10.00 to 12.50. Clearances: nose to countersink bottom 0.50; hub face to spider top 1.00; male nose r 10.00 over the relief bore r 9.50, 0.50 above it.
- 12.6.4 builds the countersink as a revolved cut in te_spider_out. Its face class is a cone with semi-angle 45 and apex at z_F -114.80.
- te_sun.seat_d 25.00 and seat_z -102.30 are MEASURED values of the source spider's bore edge. The cone faces are new (DERIVED). The lane's C1 states this.

**Ruling (2): deletions.** The lower bushing, the Ø14.8 lower journal and the 1.0 sun thrust washer are deleted. Topology is valid: the radial supports are the cone at the bottom and the upper bushing Ø25 at the top, plus the planets of each stage centring the sun. The -Z stop is the cone. The +Z stop is the upper PTFE under te_spider_in. Under +Z thrust the cone can open by the chain float (back-cap ruling), at most 0.40 axially, which is 0.40 radially on the 45 deg cone. The output planets then centre the lower end. This is a NOTE to the orchestrator. If the human reads (g) as "the sun never leaves the cone", the +Z stop has to move from te_spider_in to a retainer on te_spider_out, which is a design change and outside this review.

**Ruling (3): carrier posts.** The compression path is correct. The countersunk head bears on the te_carrier_out_top top face at -66.10, the ring bears on the post top at -71.10, the post bears on the spider top at -102.30, and the nut bears on the pocket roof. The pocket roof has material above it, so its outward normal is -Z (into the pocket). Tightening draws the nut +Z, so the post layers are in compression and the screw carries the tension. The thread engagement fails its check (finding 1).

**Findings**

1. FIX. KP te_psru.carrier_nut_z -108.30, pocket z_F -110.75 to -105.85, M5 x 45. **The screw tip does not clear the nut by one pitch.**
   - Defect: under the clamp the nut (ISO 4032 M5, m 4.7; te_fast.m5_nut) sits on the roof, from -110.55 to -105.85. The tip is at -66.10 - 45 = -111.10 (ISO 10642 length is overall), so it is 0.55 past the nut against a 0.80 pitch.
   - Invariant: thread past the nut ≥ 1 pitch (same rule as back-cap K5).
   - Option ruled out: M5 x 50 would put the tip at -116.10, which passes the spider underside -114.30 into the bottom PTFE and plate (r 76.3 to 84 covers r 80).
   - Fix: raise the pocket 1.0 to -109.75 to -104.85, with nut centre -107.30.
   - Result: tip 1.55 past the nut bottom (-109.55). Roof web to the spider top (-102.30) is 2.55; floor web to the underside (-114.30) is 4.55; both ≥ 1.2 (te_backcap.wall_min basis, collet.min_wall). Screw hole Ø5.5 to -111.60 unchanged.
   - Owner: PSRU lane.
2. FIX. Section 2, "common with the face blank (band z, r up to tip_r, 0.5 tip chamfers)". **The blank's cylinder is coincident with the tooth tips.**
   - Defect: the lofted tip strips lie on r = tip_r at each section plane and within 0.005 inside it between sections (the twist limit). A Boolean common against a cylinder at r = tip_r is a near-coincident face pair. It leaves sliver faces, or splits tip lands, at random.
   - Fix, external members:
     - Blank cylinder at r tip_r + 0.5 (key te_psru.blank_ext_r 0.5).
     - Each end's 0.5 x 45 chamfer cone continued out to that radius, so the common cuts teeth only at the end planes and the two chamfer cones.
     - Each chamfer cone revolved with its seam at the tooth-0 centre at that band end: θ_end = phase + sense x 360 (z_end - z_ref) / lead. Twist across the 16 band is 1.003 tooth pitch for every member (16 tan β / (π m_t) = 16 x 0.39391 / 6.2832), so no straight seam lies on a tooth at both ends. One chamfer tool per end, each with its own seam angle.
   - Fix, rings:
     - Build the cutter as one closed full outline per section through all 100 spaces: root lands at r 102, tip arcs at r 97.5, loft seam at the root-land midpoint of space 0, twisting with the helix. Ruled-loft it, extended ±1.0.
     - Cut it from a solid r 110 disc with no bore. The ring's tip lands then come from the cutter. The blank has no inner periodic face for a space to cross. (A straight bore seam at r 97.5 would be crossed by a space somewhere in the band, because the ring twist of 3.61 deg exceeds the 3.6 deg pitch.)
   - Owner: PSRU lane.
3. FIX. Sections 5 and 7, te_spider_out, te_carrier_out_top, te_sun_shaft. **No revolve seam angle is stated for the PSRU revolved parts.**
   - Fix: seam at θ 0 for te_spider_out, te_spider_in, te_carrier_out_top, te_sun_shaft and both ring blanks.
   - Clearances at θ 0: output planet pin holes Ø20 on r 60 at 30/150/270 (half-angle 9.59, 20.4 deg clear); posts and nut pockets at 90/210/330 (pocket half-width 4.1 on r 84, 2.80 deg; 27.2 deg clear); input pins at 18 + 72n (Ø16 on r 80, half-angle 5.74; 12.3 deg clear); ring-pin holes at 90/210/330 (Ø4 on r 110, 1.04 deg).
   - The sun shaft has no feature that crosses a periodic face. The hex socket (corners r 9.24) ends at the z -27.20 step under the Ø19.5 bore, and the R1.0 blend meets the tooth end plane at r 17.00, inside root r 17.285.
   - Owner: PSRU lane.
4. FIX. Section 1 band column, `te_geo_psru.py` `band_z` (raw PG). **The tooth band ends differ from the revolve planes by 0.004 to 0.006.**
   - Defect:
     - output sun -88.304, planet -88.305;
     - input sun top -40.194, planet top -40.197;
     - revolve planes and rings at -88.30, -72.30, -56.20, -40.20.
   - Consequence: fusing the output and input tooth sets onto the sun-shaft revolve at planes 0.004 and 0.006 apart leaves sliver faces. The LLM-PLM 7.1 minimum face and edge check would flag them.
   - Fix: snap every member's band to the ring band of its stage (te_psru.ring_out_z / ring_in_z, `step12.6.3_key_proposals_topologist.md`). PG stays the parity source for count, tip_r, root_r and hand; band parity is within 0.01.
   - Owner: PSRU lane.
5. FIX. Section 7, te_ring_*. **The ring-pin holes the back-cap lane assigns to this lane are missing from the ring face classes.**
   - Add, in each ring: 3 radial blind Ø4 holes at θ 90/210/330 from the OD r 110 to r 106 (4 deep), axes z_F -80.30 (output) and -48.20 (input) (te_backcap.ring_pin_*).
   - Web from the hole bottom to the root r 102: 4.0.
   - Owner: PSRU lane.
6. NOTE. Ring bands, ruling (5): they match the back-cap spacers, -88.30 to -72.30 and -56.20 to -40.20, OD 220 (PSRU C6; backcap_check K2 0.000). The key proposal makes this one value.
7. NOTE. F-P1 pocket floor: the bottom PTFE (r 76.3 to 84) bears on the te_spider_out underside under each pocket, across an 8.2 span with a 4.55 floor after finding 1. The spider prints flat, so that bending lies in the layer plane and adds no cross-layer load. No change.
8. NOTE. Face classes for 12.6.4 are as in the lane's section 7, plus findings 2, 3 and 5. Additions: chamfer cones with per-end seams; ring cutter as a full-outline loft; te_spider_out female seat cone (semi-angle 45, apex z_F -114.80) and Ø19.0 relief cylinder; 3 nut pockets (box, open at the OD r 84) at the finding 1 z; Ø5.5 screw cylinders.

---

## Lane 3 recheck, r2 (lane "Topologist FIXes applied" and the sun +Z tie, 2026-12-10)

SIGN WITH EDITS

Runs: `-m s3` 20 passed; `-k "G6 or G7"` 4 passed; `backcap_check.py` RESULT PASS.

**Round-1 FIXes as applied.**
- PSRU 1: closed. Pocket -109.75 to -104.85, nut on the roof -109.55 to -104.85, M5 x 45 tip -111.10, 1.55 past the nut. Roof web 2.55, floor web 4.55. params still holds -108.30 until the 12.6.2 merger enters r2.
- PSRU 2: closed. Blank at tip_r + 0.5; a chamfer cone per end with its seam at that end's tooth-0 centre; ring is a disc r 110 with no bore, minus a full-outline cutter whose seam is at the root-land midpoint and twists with the helix.
- PSRU 3: closed. Seams at θ 0; the tie pocket at θ 180 opens on the waist r 26 with a half-angle of asin(4.1 / 26) = 9.07 deg.
- PSRU 4: closed. Bands snapped to the te_psru.ring_*_z keys, with PG parity asserted within 0.01.
- PSRU 5: closed, with NOTE r2-4.

**Tie: relative motion.** The sun turns at ω_s and te_spider_out at ω_s / 6, so the relative speed is 5/6 ω_s in both senses (iris open and close).

| Pair | Members | Relative rotation | Contact | Status |
|---|---|---|---|---|
| seat cone | sun male / spider female | 5/6 ω_s | face, preloaded | running face (DN 32 (g)) |
| head / PTFE / throat underside z_F -107.30 | screw (turns with the sun) / spider | 5/6 ω_s | face, PTFE between | running face. It lies between a sun-borne member and a spider face, so it sits where the relative rotation is |
| screw shank Ø5 / throat Ø6 | sun-borne / spider | 5/6 ω_s | radial gap 0.50 | clear at every angle. Both are coaxial, centred by the cone |
| head dk 8.5 / counterbore Ø13 | sun-borne / spider | 5/6 ω_s | radial gap 2.25 | clear at every angle |
| PTFE OD 12 / counterbore Ø13 | either / spider | | radial gap 0.50 | clear |
| screw thread / nut | screw / nut held by the pocket flats in the sun | 0 only if the screw does not turn in the nut | thread | FIX r2-1 |
| nut / pocket floor z_F -66.45 | nut / sun | 0 | face: the floor's material lies below it, so its outward normal is +Z; the screw draws the nut -Z; the normals are opposite | pass |

**Half-spaces and clearances (DERIVED from the r2 values).**
- Nut pocket in the waist: z -66.45 to -61.55, inside the Ø52 band from -72.00 to -56.20.
  - Floor web to the output sun band top (-72.30): 5.85. Roof to the hex socket floor (-51.33): 10.22. Tip -58.30 to the hole end -57.80: 0.50. Hole end to the socket floor: 6.47.
  - The pocket runs through the axis and cuts the Ø5.5 hole cylinder by full planes at z -66.45 and -61.55. No pocket edge crosses the sun seam at θ 0 on a periodic face.
  - The closed end at x +4.7 is a plane inside the solid.
- Ø52 waist step at -72.00 against the output planets.
  - The planets reach r 60 - 41.16 = 18.84 from the axis, inside r 26.
  - The planet top face is drawn at -72.30. Its +Z stop is the BC upper bronze washer (-72.30 to -71.30) under the carrier ring at -71.10, so the planet can rise 0.20 to -72.10, leaving 0.10 under the step.
  - The sun and te_spider_out move as one unit (tie), so the chain float adds nothing between them. Pass, at 0.10 minimum.
  - The step face (r 16 to 26) and the planet top face turn relative to each other. NOTE r2-2.
- Ø52 waist against the carrier ring bore (r 30): 4.0 radial over -71.10 to -66.10. Pass.
- Ø32 neck: it runs from -72.30 to -72.00, inside the output planet tip circle (r 18.84). Pass.
- Input stage: the nearest input-stage features (planet tips at r 58.66 from the axis, retainers at r 69 to 91) lie 32 or more outboard of r 26. te_spider_in (-26.20 to -14.20) lies 30 above the waist top (-56.20). The waist and neck do not reach the input spider bore. Pass.
- Screw entry from below:
  - The head (-113.30 to -108.30) sits 1.00 above the te_spider_out underside (-114.30).
  - Under the axis: the bottom PTFE is at r 76.3 to 84 (clear); the plate floor bore is Ø141 (r 70.5), open; the barrel and its contents are R14, outside this review.
  - The rod ends at -49.33, inside the socket above the -51.33 floor, so the screw tip (-58.30) lies 8.97 below the rod end. No contact.

**Findings r2**

1. FIX. KP r2 assembly step 5, "running never turns the screw in the nut". **Nothing locks the screw to the sun except thread friction, and the head drag from the same preload can turn it.**
   - Defect: both torques scale with the tie preload F.
     - Thread torque to loosen (steel M5, P 0.80, d2 4.480, μ_t 0.15): F (0.577 x 0.15 x 4.480 - 0.80 / 2π) = 0.26 F N·mm.
     - Head drag on the PTFE (bearing annulus r 2.75 to 4.25, mean friction radius 3.55, μ 0.05 to 0.10): 0.18 F to 0.36 F N·mm.
     - The ranges overlap, so the head drag can turn the screw.
   - Sign: seen from +Z, a sun counter-clockwise relative to the spider drags the head clockwise from +Z, which is counter-clockwise seen from below (the head side). That is the loosening sense for a right-hand screw inserted from below. The reverse sense tightens.
   - Result: iris open and close cycles walk the tie loose one way and tight the other. Loose opens the cone (the state r2 exists to prevent). Tight raises the cone preload.
   - Invariant: zero relative rotation between screw and nut in every running sense, held by a part.
   - Fix: replace the ISO 4032 nut with a DIN 985 M5 nylon-insert nut (s 8, h 5.0). Its prevailing torque does not depend on F.
     - Nut pocket height 4.9 → 5.2, z_F -66.45 to -61.25. Roof to the socket floor: 9.92.
     - Nut drawn on the floor, -66.45 to -61.45. Tip -58.30 is 3.15 past the nut, and the thread passes the nylon insert by ≥ 1 pitch.
     - Key te_sun.tie_nut (DIN 985) and the pocket z in `step12.6.3_key_proposals_topologist.md`.
   - Owner: PSRU lane.
2. NOTE. The waist step at -72.00 sits 0.10 over the output planet's highest position (BC washer stack). The planet's upper washer and the carrier ring are fixed values, so the 0.10 holds as long as the BC planet washer keys hold. A change to the planet washers or the carrier ring z re-opens this check. Re-check owner: Topologist.
3. NOTE. Assembly: the nut pocket opens sideways at θ 180. Until the screw engages, the nut is held only by gravity on the pocket floor; the carrier ring bore r 30 overlaps the pocket z by 0.35 and does not retain it. Assembly order: thread the screw a few turns into the nut before the sun drops into the train, or start the screw from below with the sun seated and the barrel off. The adjustment is done from below with the barrel removed (R14 access).
4. NOTE. Ring-pin holes, PSRU round-1 finding 5: a 118 deg drill point measured 4 deep to the shoulder puts the tip 1.20 deeper (2 / tan 59 deg), so the web to root r 102 is 2.80. A flat floor gives 4.00. Both are ≥ 1.2. 12.6.4 states which.

The r2 PSRU verdict above supersedes the round-1 PSRU verdict. Round-1 PSRU findings 1 to 5 are closed.

---

## Re-check owner

Every open FIX is re-checked by the Topologist against the lane's revised file and code before 12.6.4 builds the affected feature: bevel 1 to 4, PSRU r2-1 (PSRU round-1 1 to 5 closed in r2). A rebuild of a signed part after a geometry change voids its sign for that feature.

The Topologist: SIGN, all three lanes (bevel and race: SIGN WITH EDITS; back cap: SIGN; PSRU r2: SIGN WITH EDITS), 2026-12-10, TE-G9; mesh senses and face classes listed above.
