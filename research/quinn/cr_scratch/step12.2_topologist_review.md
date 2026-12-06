# Step 12.2 Topologist review (Detail 12.2 rules 1 to 7, T3D-2, T3D-3)

Basis: 218 unique row ids over S1, S2, S3, S4, S6. Row forms: place footprint radial 68, plan_poly 47 (point list, strip, annulus_slots), place footprint round 38, place round plus section or groove 11, section_true or section only (collet family, holder, receiver, wingnut, washer, liner, spigot) 11, depth only (core_750, core_100, carrier, drill_tube_stub) 4, reference or line 38. 47 ids are absent from S2 and S6. All specs: z_rule_frame z_A; plots in z_S (check_stack.to_shop_floor). K7: classes C, G, F, N; undeclared pairs F; 579 declared pairs, 125 with N in some view, 21 with different classes in different views; neighbours carry `poses`, `axes` and neighbour_groups references.

## FIX 1. Rules 1 to 3 miss 72 rows and send about 30 modelled parts to the not-modelled table
Rule 1 covers 47 rows. Rule 2 does not cover place footprint radial (68 rows: anchors, brackets, pinions, NEMA 23s, rails, ears) or the 4 depth-only rows. Rule 3 sends the 47 rows absent from S2 and S6 to the not-modelled table, but about 30 of them carry their own place or section_true (screw c drive train in S3, collet family in S4).
Replace rules 1 to 3 with:
"1. plan_poly (point list, strip, annulus_slots) with z_rule: the plan polygon extruded over the z band.
2. place footprint radial: the radial_corners rectangle (r_in to r_out at theta, half-width w, turned by rot) extruded over the z band. place footprint round: a cylinder of radius half_width on a Z axis at (r_in, theta) over the z band.
3. A row with section, section_true, section_poly or section_arc: the half-section that sketch_common builds (section_pieces, top_end_half_pieces, section_true_polys, groove_section_polys) revolved about the row's axis. These pieces replace the full disk from rule 2.
3a. Depth-only row on the drill axis: a cylinder of radius max |depth| over the z band.
3b. Reference and line rows (projection line, reference true, callouts) go to the not-modelled table as references. A row with none of these fields goes there with the reason."

## FIX 2. Rule 4: tip-diameter blanks make every gear mesh a clash
drill_bevel and iris_bevel to pinion_a/b/c are declared N in S1 and S2. Two tip blanks at a mesh overlap through about two addenda along the face width, so T3D-3 reports every mesh as a finding. A drill_bevel row is a full disk (place round, half_width gear.heel_tip_r, no section): a cylinder at the heel tip diameter fills the cone where the pinion toe and the back-cap tight spot (19.72) sit.
Replace rule 4's first clause with: "Bevel gears are the revolved 2D half-section with its tooth rim (sketch_common.top_end_half_pieces, bevel_tooth_rim); pinions are their S1/S2 trapezoid revolved about the radial axis; spur and ring gears are blanks at tip diameter. Gear and pinion pairs in mesh are class M: the common volume is reported, the pair is not a finding, and S2-3 (pitch to pitch, 0.05) is re-run on the 3D positions."

## FIX 3. Rule 6: rigid W translation does not reproduce the 2D poses
z_rule expressions read per-pose variables (tip, ring_top, nut_z, capture_core_bottom), rows carry `poses` (present at some poses only), and the core is moves: false with a pose-dependent z. Replace rule 6 with: "Four poses from the S1 pose table (load, start, capture_end, park). Every row's z band is evaluated at each pose from the check_stack pose variables (vars_z_A); a row whose `poses` omits a pose is absent there. W moving as one body is a check: every moves: true row shifts by the same Δtip between poses (T3D-2 reports any that do not)."

## FIX 4. Frame not stated
Add rule 8: "Build frame: origin on the drill axis at z_A 0, z up in z_A (z_S = z_A + floor offset via check_stack.to_shop_floor, used only for the PNGs); +X along slot line C, theta counter-clockwise from +X seen from +Z; x = r cos theta, y = r sin theta. Radial-axis rows (axis X) lie along theta. S1 depth is y; S3, S4, S6 section_u is read in the plane named by the row's axes."

## FIX 5. T3D-3 criterion: volume above 1 mm3 fails contacts and passes interference
(a) A C pair is accepted at any volume, so a C pair 5 mm into each other passes; the 2D rule (_plan_judge) calls that interference. (b) Face-touching solids give zero or sliver volume, so a C pair that opened in 3D passes unseen. (c) 1 mm3 is tighter than the 2D tolerance: 0.01 mm2 plan overlap over a 900 mm band is 9 mm3; a 0.05 mm overlap on a 60 x 60 face is 180 mm3. (d) The 125 N pairs (screw through the ring annulus, nut in housing, bolt through seat) overlap by construction because the holes are not modelled.
Replace T3D-3 with: "T3D-3 Clash matrix: boolean common (fuzzy value 0.05 mm) for every pair at every pose. Per common solid, penetration t = 2V/A. Overlap: V > 1 mm3 and t > 0.05 mm. F, G: overlap is a finding. C: overlap is a finding (interference); minimum distance > 0.05 mm is a finding (open). N: overlap is listed in its own table with volume and location, for Topologist review, and is not a finding. M: as FIX 2."

## FIX 6. Mapping per-view 2D classes to a 3D pair
Replace "C class in the accepted K7 record" with: "3D class of a pair, from the spec neighbours after sketch_loader.expand_neighbour_groups, over every view that declares it at that pose (neighbour `poses` honoured): C if any view says C; else M if it is a gear mesh; else N if any view says N; else G (largest g_min); else F. Undeclared pairs are F. The clash report lists the per-view classes and flags the 21 pairs whose views disagree."

## NOTES
- N1. G pairs: T3D-3 tests volume only. Add minimum distance >= g_min - 0.05 for G pairs at each pose; the 2D G checks are per view and the 3D distance is the first true value.
- N2. T3D-2: check each solid against every spec its id appears in (plan extents against S2/S6, z band and side extents against S1/S3/S4). A disagreement between specs on the same id is a finding.
- N3. liftmotor_a/b/c are place round with half_width body/2 x sqrt(2) (circumscribed). Rule 4's frame box needs liftmotor.body and plan_rot 0; state that key source.
- N4. Screw c drive-train rows (anchor_bearing_c, coupling_c, standoffs_c, home switches) exist for c only. Model a and b by rotating c through the screw angles, or list a and b as not modelled.
