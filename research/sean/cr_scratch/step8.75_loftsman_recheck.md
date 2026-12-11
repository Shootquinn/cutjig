SIGNED. Every BLOCK, FIX and pilot fix reads CLOSED on the current build. Wing nut pad ruling: keep the flat pad, set the floor to the built value (section 3). No new finding stops the build.

# Step 8.75 Loftsman re-check

Tags: MEASURED (read from the files or run this pass), DERIVED (arithmetic on measured values), DECLARED (params). Scratch: `D:/Unleashed Robotics/_scratch/cutjig/tmp/w19_loft/` (chk.py, ov2.py, pil.py). Nothing in the repo was edited. Records read: step8.75_loftsman_review.md, step8.75_loftsman_pilot.md, step8.75_engineer_revision_geo.md, step8.75_engineer_consolidate2.md.

## 1. Review: BLOCK and FIX

| Item | Verdict | Evidence | Tag |
|---|---|---|---|
| B-1 stand bolts, 4 heads inside solid | CLOSED | `base.stand_node_bolts` = 4 inner positions (params l.540). `fastener_heads.json` carries head_stand_0..3 only. Common volume of each with stand_receiver.step 0.0. stand_receiver FCStd valid, 0 sliver faces, 0 tiny edges; FCStd 1206987.767 against STEP 1206987.743 (BSpline thread solid, C-6 of the review) | MEASURED |
| F-1 top_guide clip margin | CLOSED | `lift_stack.py` l.147 `m = 0.0`, `pd_top_guide.py` l.22 `MARGIN = 0.0`. a, b 201866.217, c 206426.015, each equal to the JSON record. Sliver faces 0 and tiny edges 0 on a, b, c. a and b read 201866.217 where the review expected 201846.263: the 0.02 margin also shaved a 0.02 slab off the ymin saw plane, 19.95 mm3 (Engineer C-2). c matches the review value | MEASURED, DERIVED |
| F-2 top_guide relief tool and holder collar tool | CLOSED | top_guide STEP total 610158.448 = 2 x 201866.217 + 206426.015 (610158.449). holder FCStd 1663847.976 = STEP 1663847.976 = JSON. No xor residue in the 0.848 and 0.583 mm3 discs | MEASURED |
| F-3 rod nut proxy on the column axis | CLOSED | Six proxies `head_tower_{a,b,c}_{2,3}` at (326, +-15). Common volume with the tower solid of its own letter 0.0 on all six | MEASURED |
| F-4 no built-to-built static pair read | CLOSED | `tests/test_step8_assembly_overlap.py` exists, run this pass: 11 passed, 1 xfailed (AO5, the pad). `results/probes/step8_assembly_overlap.json`: 271 links, 5 pairs at or above 0.01 mm3, all named (collet_100p0 / holder 20754.178; liftmotor_a, b, c / motor_keepout 84261.563; washer / wingnut 1.327). The five replace the review's 31 explained pairs because the six alternate collets now sit on the park row. Control moves are in the file (14 control records) | MEASURED |
| F-5 link_socket print orientation | CLOSED | `release/print_list.md` row and `release/gen_release.py` l.101: "insert face (the face with the four D6.4 bores) on the bed, pipe bores opening upward along printer Z" | MEASURED |
| F-6 holder "M6 inserts" against D5.0 tap | CLOSED | `holder.json` feature "4 x M6 tapped D5.0 x 12 (no insert), D6.6 clearance through the collar ring"; params `holder.insert_count` source states tapped, no heat-set insert; BOM has no holder insert row | MEASURED |

Review NOTE items N-1 to N-8 are not BLOCK or FIX. The Engineer's table lists which were taken; N-4 is ruled in section 3.

## 2. Pilot: PATTERN SIGNED WITH FIXES (5)

| Fix | Verdict | Evidence | Tag |
|---|---|---|---|
| 1 preflight blind to placement and small edits | CLOSED | `common.preflight_check` (l.167 on) takes `expected_com`, `expected_min`, `expected_shape`; `tol_volume=1e-5`, `tol_bbox=1e-3` mm; com and min corner compared to the reference solid | MEASURED |
| 2 t_stem and t_crossbar section DoF 868 | CLOSED | t_stem `Section30x60`: 292 edges, 292 Block constraints, 0 Coincident, solver 0, FullyConstrained True. The section is now 292 edges against 412: the R2 corners are arcs (fix 4) | MEASURED |
| 3 `from_face` per-edge calls | CLOSED | `step8pd.py` l.316 one `addGeometry(list)`, l.317 one `addConstraint(list)` | MEASURED |
| 4 sixteen-chord corners | CLOSED | `common.profile_primitives` emits ("A", p0, pmid, p1) arcs; t_stem has 0 edges of length 0.1963. t_stem volume 589857.274 against 589831.287 before: +25.99 mm3, the DERIVED +26.0 | MEASURED, DERIVED |
| 5 holder cone half-angle not a handle | CLOSED | holder `TubeProfile` carries constraint `cone_alpha` (`pd_holder.py` l.32); sketch solver 0, FullyConstrained True; all six holder sketches DoF 0 | MEASURED |
| Pilot NOTE 6 axis post-save check | CLOSED | `step8pd.py` l.440 to 447 raises when a Revolution ReferenceAxis is not a named axis after reload | MEASURED |

## 3. Wing nut pad ruling

What the pad does. Three pads at 120 degrees, 10 mm wide, 0.8 mm high, stand in the nut's washer pocket wall (`nut.retention`). They press the rim of the PTFE washer (ro 86.0588) and hold it centred in the pocket while the nut is off the holder. Once the nut sits on the holder flange the washer is trapped between plate and flange; the core load runs through the collet and holder (consolidate2, section 3), so the pads carry no load and no rating reads them. The washer weighs about 5 g (2192 mm3 PTFE, ASSUMED 2.2 g/cm3).

Why 1.327 and not 2.40. `nut.py` l.434 builds each pad with `L.radial_box`: a flat face at distance 85.9588 from the axis (`nut_r_pad`, 0.1 inside the washer rim). The design value 2.40 = 3 x 10 mm x 0.1 x 0.8 assumes a face that follows the rim over the full 10 mm arc. A flat face meets a circle only over a chord: half-width sqrt(86.0588^2 - 85.9588^2) = 4.147 mm, circular segment area 0.5531 mm2, x 0.8 = 0.4425 mm3 per pad, 1.3274 mm3 for three. Common solid read this pass: 3 solids of 0.4425, z 294.639 to 295.439; each has a 6.636 mm2 plane face (pad) and a 6.639 mm2 cylinder face (washer rim). Outside the chord the pad edge stands clear of the rim by up to 0.045 (sagitta 0.145 less the 0.1 interference). MEASURED, DERIVED.

Works as printed in CF-PC: yes. Each pad is a 0.8 mm high wall of 4 layers at 0.2 mm, straight along the chord, no overhang and no support, a feature the 0.4 mm nozzle prints cleanly. The interference is 0.1 mm at the pad middle and falls to 0 at the chord ends. A printed 172 mm pocket scatters by 0.1 to 0.2 mm, as large as the interference, so the exact volume (1.3 or 2.4) is not what holds the washer. The PTFE rim is the compliant part: 0.1 mm across the 3.2 mm rim wall is 3 % strain, enough to seat the pad into the rim at three points and centre it (modulus and yield of PTFE ASSUMED, no test). If one printed pad lands out of contact the other two still locate the washer against the pocket wall by gravity; loss of all three leaves a loose washer that the holder flange traps on assembly. Failure mode: a nuisance, no load path.

Pick: keep the flat pad, set the floor to the built value. A curved pad face would restore 2.40 but it re-cuts the BSpline wing nut body, STEP, FCStd, JSON, the assembly and every probe at the closing pass, to buy a retention force nobody rates. Exact change (the Engineer applies it; this pass edits nothing):

1. `params.yaml` `nut.pad_overlap_min` 2.0 to 1.3 (floor, one pad missing reads 0.885 and still fires); `nut.pad_overlap_max` 2.45 to 1.36; source text: "3 flat-faced pads on the round rim: 3 x 0.4425 = 1.327 mm3 (segment area r^2 acos(d/r) - d sqrt(r^2 - d^2) = 0.5531 mm2 x 0.8, r 86.0588, d 85.9588); the 2.40 of the arc-faced design is retired". The `nut.pad_id` note that cites "designed 2.40, built 2.387" gets the same correction.
2. `tests/test_step8_assembly_overlap.py`: remove the strict xfail from `test_AO5_wingnut_pad_overlap_within_params_min_and_max` (it would otherwise read XPASS and fail); in `test_control_AO5_pad_overlap_predicate_zero_and_known_bad` use (1.327, 1.3, 1.36) as the zero control and 0.885 (one pad), 2.40, None as the known-bad values.
3. `tests/probes/assembly_overlap_rules.py` keeps the named pair washer / wingnut 1.327 +-0.5 %; replace "the designed 2.40 in para..." with the segment derivation above.
4. Class P in `tests/probes/gates.py` reads the same two keys and then passes at 1.327.

## 4. Notes

1. `build_parts/holder.py` l.1 and l.162 docstrings still say "four M6 insert bores"; the part and JSON are correct (text only).
2. 30-6060 section keeps 0.0695 mm edges (t_stem 64 tiny edges); bought stock, no part function depends on them (review N-1).
3. collet_090p0 keeps twelve 0.0755 mm edges at the D8 relief hole (review N-2); no print effect at a 0.4 mm nozzle.
4. Wing nut, collet and stand_receiver STEP and FCStd volumes differ from the JSON record by up to 8.5 mm3 (BSpline thread faces, review C-6); overlap tests read common volume and hold.
5. `jackscrew` axis post-save check is in code and was not run this pass.
