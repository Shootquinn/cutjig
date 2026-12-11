# Corrections to the brief

Tags: MEASURED (read from a file or a run), DERIVED (arithmetic on measured values), DECLARED (params or a standard). Scratch: `D:/Unleashed Robotics/_scratch/cutjig/m875_w15_loftsman/` (copies of the 34 FCStd, STEP and JSON; `scripts/`, `logs/`, `out/`). Nothing in the repo was edited or saved.

| # | Brief | Reading | Tag |
|---|---|---|---|
| C-1 | "+0.848 mm3 overlap" in the top guide relief | Not an overlap between two parts. It is the volume excess of the PartDesign body over the STEP solid: FCStd 201846.241 mm3, STEP and JSON 201845.393 mm3 (a, b), c 206283.045 against 206282.196 (+0.849). `FCStd cut STEP` = one disc, x/y 28 x 28, z_S 1938.70 to 1938.71, volume 0.8482 = pi (14.0^2 - 13.0^2) x 0.01. `STEP cut FCStd` = 0. Cause F-2 below | MEASURED, DERIVED |
| C-2 | "top_guide 0.02 mm sliver faces" | a and b: one sliver face each, width 0.0461, area 2.178 mm2, length 47.16, with two tiny edges 0.0462. c: no sliver face, but three faces cut 0.02 inside the declared outline (see F-1). The 0.02 is the clip margin; the 0.0461 is that margin seen across a 30 / 60 degree corner (0.02 x (tan 60 + tan 30) = 0.0462) | MEASURED, DERIVED |
| C-3 | "threads modelled as Boolean cuts" | Two parts carry a modelled thread: stand_receiver (6-turn helical groove, BSpline faces) and wingnut (internal helical groove). Every tapped hole in the other 30 designs is a plain cylinder at the tap drill diameter; `PartDesign::Hole` has `ThreadType None`, `Threaded False` on all 451 features. Jackscrew Tr14x3 is a D14 cylinder | MEASURED |
| C-4 | "sweep reads common volume on every pair" (571 pairs) | The sweep and the overlap probe pair a mover with a static part, or a built part with a Quinn solid. Built-to-built static pairs are not read. `step8_sweep.json` holds no pair for head_stand_N / stand_receiver, head_tower_X_2 / tower_X, washer / wingnut. Common volume over the 266 links of `jig_assembly.FCStd` at the start pose: 388 bbox-overlap pairs, 39 with common volume above 0.0001 mm3 (F-4) | MEASURED |
| C-5 | "32 Bodies, 2 proxies, 34 designs, 266 instances" | 99 Body instances in 32 designs (451 features, 405 sketches) plus 167 `Part::Feature` solids in the two proxy files; 99 + 167 = 266 | MEASURED |
| C-6 | STEP and record volumes agree to 0.1 % | They agree to 1e-6 relative on every part except the three BSpline-bounded solids: wingnut STEP volume differs from the record by 8.52 mm3, collet by up to 0.96, stand_receiver by 0.11. `cut` both ways between the STEP solid and the FCStd solid reads 0.0 for wingnut, collet, stand_receiver. The geometry is identical; the volume integral over thread and BSpline-edge faces is not repeatable to 0.01 mm3 | MEASURED |
| C-7 | print_list bbox of thread parts | wingnut 225.5 x 225.5 x 60.2 and stand_receiver 196 x 196 x 200.1 come from the BSpline control hull. Tessellated extents of the solid: wingnut z 56.0, stand_receiver z 196.5 (4.2 and 3.6 less) | MEASURED |

# Coverage

Parts read: 34 of 34 designs (32 Bodies, 2 proxy files) and `output/step8/jig_assembly.FCStd`. Each Body instance was opened from a scratch copy: object tree, every sketch (solver result and `FullyConstrained`), every feature property, face / edge census, hole census, parity against the STEP and the JSON record. The assembly was opened with its links resolved (scratch `asmroot/`, same relative layout as the repo).

| Part | Body inst. | Features | Sketches | Faces (inst. 1) | Sliver faces (all inst.) | Tiny edges < 0.1 | Near-coincident parallel faces | All sketches DoF 0 |
|---|---|---|---|---|---|---|---|---|
| anchor_block | 6 | 27 | 27 | 33 | 0 | 0 | 0 | yes |
| bottom_bracket | 3 | 21 | 21 | 36 | 0 | 0 | 0 | yes |
| cleat_block | 3 | 15 | 15 | 17 | 0 | 0 | 0 | yes |
| collet | 7 | 77 | 49 | 95 | 0 | 12 | 0 | yes |
| column | 3 | 9 | 9 | 294 | 96 | 192 | 0 | yes |
| descent_arm | 3 | 6 | 6 | 15 | 0 | 0 | 0 | yes |
| descent_pad | 3 | 6 | 6 | 12 | 0 | 0 | 0 | yes |
| descent_post | 3 | 9 | 9 | 14 | 0 | 0 | 0 | yes |
| drill_ring | 1 | 6 | 6 | 63 | 0 | 0 | 0 | yes |
| fastener_heads | 77 proxy solids | - | - | 3 faces each | - | - | - | proxy |
| fastener_heads_mov | 90 proxy solids | - | - | 3 faces each | - | - | - | proxy |
| foot_saddle | 3 | 21 | 18 | 55 | 0 | 0 | 0 | yes |
| holder | 1 | 6 | 6 | 40 | 0 | 0 | 0 | yes |
| jackscrew | 3 | 3 | 3 | 9 | 0 | 0 | 0 | yes |
| liftmotor | 3 | 12 | 12 | 22 | 0 | 0 | 0 | yes |
| link_pipe | 6 | 6 | 6 | 4 | 0 | 0 | 0 | yes |
| link_socket | 6 | 18 | 18 | 18 | 0 | 0 | 0 | yes |
| loadcell_box | 1 | 5 | 5 | 18 | 0 | 0 | 0 | yes |
| loadcell_carrier | 3 | 12 | 12 | 18 | 0 | 0 | 0 | yes |
| loadcell_seat | 3 | 9 | 9 | 13 | 0 | 0 | 0 | yes |
| motor_keepout | 3 | 3 | 3 | 6 | 0 | 0 | 0 | yes |
| rail | 6 | 18 | 12 | 66 | 0 | 0 | 0 | yes |
| roller_carrier | 3 | 12 | 12 | 12 | 0 | 0 | 0 | yes |
| stabilizer_ring | 1 | 5 | 5 | 51 | 0 | 0 | 0 | yes |
| stand_receiver | 1 | 7 | 6 | 124 | 0 | 0 | 0 | yes |
| t_crossbar | 1 | 1 | 1 | 282 | 32 | 64 | 0 | yes |
| t_joint | 2 | 6 | 6 | 16 | 0 | 0 | 0 | yes |
| t_stem | 1 | 1 | 1 | 282 | 32 | 64 | 0 | yes |
| tie_segment | 9 | 36 | 36 | 12 | 0 | 0 | 0 | yes |
| top_bracket | 3 | 21 | 21 | 41 | 0 | 0 | 0 | yes |
| top_guide | 3 | 25 | 25 | 23 | 2 | 4 | 0 | yes |
| tower | 3 | 33 | 30 | 63 | 0 | 0 | 0 | yes |
| washer | 1 | 2 | 2 | 7 | 0 | 0 | 0 | yes |
| wingnut | 1 | 13 | 8 | 140 | 8 | 0 | 0 | yes |

Sliver face = area under 1 mm2 or strip width (2 x area / outer perimeter) under 0.2 mm. Tiny edge = length under 0.1 mm. Near-coincident = two parallel planar faces whose plane gap is 1e-7 to 0.1 mm with footprints within 0.1 mm of each other.

Checks that pass on all 99 instances (MEASURED): one valid solid per instance; every sketch solver result 0 and fully constrained; no `Reversed` or `Midplane` on any Pad, Pocket or Hole; `Refine` True on all; no object in `Invalid` or `Error` state; bbox against the JSON record within 0.0005 mm; volume against the JSON record within 1e-6 relative apart from C-1 and C-6; zero near-coincident parallel faces in any part.

Hole diameters against the declared standard (ISO 261 tap drills, ISO 273 medium clearance, the insert bores of the BOM, HIWIN HGR15, ISO 4762 counterbore). Every cylinder of every part was read; the table lists each distinct value.

| Value | Parts | Reading |
|---|---|---|
| D2.5 | anchor_block 4, liftmotor 4 | M3 tap drill 2.5, ISO 261. Match |
| D2.1 | top_guide 2 (8 deep, aluminium) | M2.5 tap drill 2.05; 2.1 is 0.05 over, 62 % thread. Acceptable; N-6 on the stale "inserts" wording |
| D3.3 | anchor_block 8, drill_ring 9, roller_carrier 2 | M4 tap drill 3.3. Match |
| D4.5 | bottom_bracket 4, top_bracket 4, loadcell_carrier 4, anchor cover, rail 20 | M4 clearance medium 4.5; HGR15 d 4.5. Match |
| D5.0 | cleat_block 1, descent_post 4, holder 4, stabilizer_ring 6, liftmotor shaft | M6 tap drill 5.0 (cleat, post, holder). Stabilizer ring: D5 H7 for the shoulder screw, drawn at nominal. Holder: F-6 |
| D5.5 / D5.8 | drill_ring 12 + 12, stabilizer_ring 18 + 12, tie_segment 2 | M5 clearance medium 5.5 and coarse 5.8, both declared (link socket zone count). Match |
| D5.6 | tower 8 | M4 heat-set insert bore (BOM row, D5.6). Match |
| D6.4 | bottom_bracket 6, top_bracket 4, link_socket 4 x 6, tower 2 | M5 heat-set insert bore (BOM row, D6.4). Match |
| D6.6 | top_guide 4, descent_arm 3, descent_pad 2, foot_saddle 12, stand_receiver 8, holder 4 (collar), loadcell 2 + 2, cleat 1, t_joint 8 | M6 clearance medium 6.6. Match |
| D6.8 | loadcell_seat 2 (20 and 21 deep) | M8 tap drill 6.8; 21 deep is DN 63 (s). Match |
| D7.5 x 5.3 | rail 20 | HGR15 counterbore D 7.5, h 5.3. Match |
| D8.0 | tower 4 (12 deep) | M6 heat-set insert bore (BOM row, D8.0). Match |
| D9.0 | cleat_block 4, column 12, tower 2 (271.5 deep) | M8 clearance medium 9.0. Match |
| D11 x 6.5 | descent_pad 2 | M6 ISO 4762 counterbore D11, depth 6.5 for head 6.0 plus 0.5 sink. Match |
| D15 H7, D20.5, D26 | roller_carrier bore, loadcell_box gland, anchor seat | KRE32-PP bore, M20 gland clearance, 7000 pair OD 26. Match; D15 H7 and D5 H7 drawn at nominal (N-7) |
| D26.97 | link_socket 2 | 3/4 in Sch 40 OD 26.67 + 0.30. Match |

Print orientation overhangs (printed designs, orientation of `release/print_list.md`). Method: tessellation at 0.05 mm, triangles whose normal is within 45 degrees of straight down, bed-contact triangles excluded; "ceiling" = a horizontal downward face off the bed. Orientation chosen by matching the extent along the build axis to the print_list bbox z.

| Part | Orientation | Bed area mm2 | Overhang mm2 | Ceilings off the bed | Reading |
|---|---|---|---|---|---|
| bottom_bracket | flange on bed (-s up) | 6959 | 237 | none above 3 mm2 each | pass |
| top_bracket | flange on bed (-s up) | 6706 | 1272 | 543 at 45.0, 395 at 30.5, 175 at 11.0 | bridges, spans under 15 |
| collet 90 / 105 | large end on bed (+Z) | 13833 / 11793 | 1113 / 878 | 1.3 at 109 | pass; the six D8 relief holes lie horizontal |
| holder | flange on bed (-Z up) | 16175 | 2793 | 2621 at 14.75 (annulus r 81.5 to 86.5, 5.0 wide), 78.5 at 18.0, 58 at 6.0 | pass; 5.0 bridge |
| stand_receiver | flange on bed (+Z) | 29581 | 11037 | 4085 at 22.0 (cavity roof, arms 14 wide, annulus 4 wide), 1036 at 148.5 | bridges under 15; D80 floor hole opens the roof |
| tower | upright (+Z) | 7208 | 7053 | 3473 at 17.5 (skirt ceiling, span 32 x 108) | N-8 |
| tie_segment | flat (+Z) | 10479 | 1724 | 1724 at 6.0 (upper lap tongue over the missing lower half) | N-8 |
| foot_saddle a, b | on the across-bar side | 1820 | 25897 | 4866 at 60.0, 2240 at 35.0 | N-8 |
| foot_saddle c | on the across-bar side | 1820 | 25134 | 7985 at 22.7, 7272 at 95.3, 4131 at 60.0 | N-8 |
| wingnut | skirt on bed (+Z) | 5468 | 18293 | 6445 at 12.0, 2031 at 49.3, 1365 at 5.0 | N-8 |
| link_socket | "pipe bores along printer Z", end not named | 4358 or 5371 | 1142 or 129 | bore ends 35.0 up (2 x D26.97) or insert ends 8.0 up (4 x D6.4) | F-5 |

# Findings

Counts: BLOCK 1, FIX 6, NOTE 8.

## BLOCK

### B-1 stand_receiver: 4 of the 8 stand flange bolts have their heads inside solid

- Part, feature: `stand_receiver`, plinth cavity (`receiver.py` l.264, `cavity_r` = floor hole r 40 + 4 = 44) against `base.stand_node_bolts` (params l.540, 8 entries).
- Measured: `head_stand_4` to `head_stand_7` (M6 ISO 4762 head D10 x 6, z_S 96.65 to 102.65, at (+-15, +-65), r 66.71) each have common volume 471.2389 mm3 with `stand_receiver`, 100 % of the head. Section at z_S 99.65 (`out/stand_receiver_bolt_heads_section.png`): the cavity is a disc r 44 plus four 14-wide drain arms; the quadrants between the arms are solid from r 44 to r 98. The four bolts at (+-15, +-25), r 29.2, sit in the disc and reach the D80 floor hole (r 40). The four at r 66.7 are 22.7 outside the cavity wall and 26.7 outside the floor hole; their D6.6 holes stop at the flange top (z_S 95.05) and the slab above them is solid.
- Source read: params l.540 (8 bolts, Step 8.6.1 close), l.865 and `receiver.py` l.246 to 270 ("4 x stand.bolt_clear", cavity r + 4), `step8_heads.py` l.124 to 126 (8 heads from `base.stand_node_bolts`), `bom.md` l.126 (8 stand bolts).
- Effect: the outer four bolts cannot be installed or tightened. The sweep and overlap probes never pair a head with the static receiver, so no test fires.
- Pick: reduce `base.stand_node_bolts` to the four inner positions [[-15,-25],[15,-25],[-15,25],[15,25]]. Their heads fit the cavity (head edge r 34.2 against floor hole r 40) and the driver reaches them. Follow-ups: `release/bom.md` stand flange bolts 8 to 4 (M6 x 22 total 44 to 40), T-nut count in the stem slots, the stand tipping check (params l.540 gives 543 N per bolt at 8 bolts; the 4-bolt value is Sean's recompute, not stated here).
- Rejected alternatives: (a) wells D20 through the slab at (+-15, +-65) to let the bolts drop in from above: the collet foot ring bears on the floor top at r 63.79 to 66.99 (params `collet.foot_ring`, `fit.seat_clearance`), so each well would remove the support under it; (b) cavity r 76 or a rectangular cavity: the heads then sit in the cavity but the D80 floor hole is the only driver path and it reaches r 40 only.
- Decision for Sean (new, not one of S-1 to S-5): outer four bolts removed, or the plinth redesigned. Section: `D:/Unleashed Robotics/_scratch/cutjig/m875_w15_loftsman/out/stand_receiver_bolt_heads_section.png`.

## FIX

### F-1 top_guide: the clip margin 0.02 shifts three faces of c and cuts two empty saw cuts in a and b

- Feature: `env_clip` (`lift_stack.py` l.146 `m = 0.02`), `pd_top_guide.py` l.22 `MARGIN = 0.02`; PartDesign `SawCut_*`.
- Measured, per feature volume (FCStd): a `SawCut_xmin` removes 0.022 mm3 and `SawCut_ymin` 4579.752; b `SawCut_ymax` 0.022 and `SawCut_xmin` 4579.752; c `SawCut_xmax` 51.876, `SawCut_ymin` 47.896, `SawCut_ymax` 43.198. The cap corner (s 281, t 30) lies on Quinn's xmin wall at x = -258.3531; the clip plane is 0.02 inside, so it shaves a 0.02 wedge and leaves the 0.0461 sliver face. In c the three outline faces coincide with Quinn's box faces and the 0.02 shaves a 0.02 layer from each. Built c: s 180.02 to 280.98 (declared 180 to 281), t -20.8 to 29.98 (declared 30).
- Change: `m = 0.0` in `env_clip`, `MARGIN = 0.0` in `pd_top_guide.py`. `saw_walls` (eps 1e-9) then omits the zero-volume walls: a keeps `SawCut_ymin`, b keeps `SawCut_xmin`, c has no saw cut. Expected volumes (DERIVED): a, b 201846.263 (FCStd, after F-2 the STEP agrees), c 206426.015 (+143.82 on the STEP's 206282.196, which includes the F-2 disc 0.849). Feature count a, b 24, c 22. Sliver faces 0, tiny edges 0 on all three.

### F-2 top_guide and holder: STEP tools start 0.01 mm inside a neighbouring feature

- `lift_stack.py` l.128: relief tool `C.zcyl(rj, 0, bod/2 + 1.0, zb + bw/2 - 0.01, gz1 + 1)` starts 0.01 below the seat top and cuts a D28 ring 0.01 high into the D26 seat floor: 0.8482 mm3 per cap (cause of C-1). `holder.py` l.184: collar hole tool `L.cyl(.., zb + zt - 0.01, ..)` starts 0.01 below the ring bottom and cuts a D6.6 counterbore 0.01 deep around each D5.0 insert bore: 4 x pi/4 (6.6^2 - 5.0^2) x 0.01 = 0.5831 mm3 (FCStd minus STEP, four discs of 0.1458 at z 302.879 to 302.889).
- Change: top_guide, cut bore, seat and relief with one revolve profile (D18 to the seat bottom, D26 for the seat, D28 above), no overlapping tool. Holder, build the collar ring with its D6.6 holes cut in the ring solid, then fuse to the tube; delete `- 0.01` at l.184. Expected: STEP volume top_guide a 201846.263 after F-1, holder 1663847.976, equal to the FCStd to 0.001.
- Other 0.01 offsets read and harmless: `lift_stack.py` l.48, l.126 (bore tool end 0.01 inside a larger void), l.270, l.271 (motor pilot and tap tools end inside the pilot); they change no volume (FCStd and STEP agree on anchor_block, liftmotor).

### F-3 step8_heads: the M8 rod nut proxy sits on the column axis, inside the tower

- `step8_heads.py` l.74: `head_tower_{x}_2` is one cylinder at (s R, t 0) = (311.0, 0.0), z_S 1894.55 to 1901.35. The tower has two rod bores D9.0 and two nut pockets D16 x 10 at (326.0, +-15.0) (z_S 1892.55 to 1902.55). Common volume of the proxy with `tower_X` = 1104.375 mm3 on a, b and c = 100 % of the proxy. The BOM carries 2 nuts per tower (6; `bom.md` l.147).
- Change: replace l.74 by a loop over `t_ in (-TC.CAP_T, TC.CAP_T)` adding `head_tower_{x}_{2 + k}` at `C.zcyl(326.0, t_, NUT_M8[0] / 2, zt_tower - 8.0, zt_tower - 8.0 + NUT_M8[1])` (326.0 = the tower D9 bore s; take it from `tower_cfg`, not a literal). Expected: 6 nut proxies, common volume with the tower 0.0 (nut 14.38 in a D16 pocket, 0.81 per side).

### F-4 overlap sweep reads no built-to-built static pair

- Measured over the 266 links at the start pose (`scripts/asm.py`, `out/asm.json`): 39 pairs above 0.0001 mm3. Explained by design: collet_X with collet_Y 21 pairs (seven alternative sizes at one seat, 631277 to 826030 mm3); liftmotor_X with motor_keepout_X 3 (84261.563); collet_X with holder 7 (20736.17 to 20790.19, the W12 clamp contact, linear in size, 9.004 per step). Not explained: head_stand_4 to _7 with stand_receiver 4 (B-1), head_tower_X_2 with tower_X 3 (F-3), washer with wingnut 1 (N-4: 3 x 0.4425 = 1.3274 mm3, above the present TOL 1.0).
- Change: add `tests/test_step8_assembly_overlap.py` (or rows in `test_step8_assembly_fcstd.py`) that loads the 266 links, prefilters by bbox, reads `common().Volume` for every pair and fails any pair at or above TOL that is not in a named list of the 31 explained pairs above, each with an expected volume and a band of +-0.5 %. Zero control: move one link 1 mm and read the pair fire.

### F-5 link_socket: the print orientation does not name the end on the bed

- `release/print_list.md` row link_socket: "pipe bores along printer Z". Bore mouths on the bed leaves two blind bore ends as ceilings 35.0 up: 1142 mm2, span D26.97, supports needed in a closed bore. Insert face on the bed leaves four D6.4 ceilings 8.0 up: 128.6 mm2, span 6.4, bridges. Bed area 5371 against 4358.
- Change (gen_release.py): "insert face (the face with the four D6.4 bores) on the bed, pipe bores opening upward". The Engineer decides whether the bore ends on the 10 mm floor print clean from above; the geometry gives a flat floor at 10.0 above the bed with nothing over it.

### F-6 holder: "M6 inserts" text against a D5.0 tapped bore and a BOM with no holder inserts

- `holder.json` feature "4 x M6 inserts", `params.yaml` `holder.insert_count` / `insert_dia` (l.204 to 207: "M6 insert", "M6 tap drill diameter for the insert bore", 5.0, 12 deep); the part has four D5.0 x 12 bores; `bom.md` l.152 counts 12 M6 heat-set inserts, all in the tower caps (4 per tower), none for the holder.
- Measured wall (holder, radial section at the insert circle r 62.0): inner cone surface at r 55.0 (12 below the top 56.8), outer r 90.7 to 81.5. A D8.0 insert bore (r 58.0 to 66.0) leaves 1.0 mm of wall to the cone at the bore bottom (58.0 - 56.97); the D5.0 tap bore leaves 2.5 mm.
- Pick: M6 tapped D5.0 x 12 directly in the CF-PC (ISO 261 tap drill 5.0; 12 deep = 2 d). Change: rename the feature string to "4 x M6 tapped D5.0 x 12 (no insert)", rename the params keys to `tap_*` or keep the keys and change their source text, and state the tap in the release drilling text. Rejected: M6 heat-set D8.0, 1.0 mm cone wall.

## NOTE

### N-1 30-6060 section: 0.0695 mm edges on 5 designs

- column (3), t_crossbar, t_stem. Each section carries 32 edges of 0.0695 (a short 45 degree line between the r 2.0 tube corner arc, length 3.3678 or 2.5258, and the 135 degree web flank line of length 1.1032, e.g. (-17.335,-11.051) to (-17.384,-11.100)). Extruded: 32 sliver faces per member, width 0.0695, area 66 to 107 mm2; total 160 faces and 320 tiny edges. Source: `common.profile_primitives` tube against body, `build_profile` l.698 to 701. Bought stock; no part function depends on them. Section area 915.927 against `profile.area_step` 916.56.
- Change if wanted: after `removeSplitter()` at l.701 merge the 0.0695 segment into the neighbouring arc (`Part.Wire.fix` with tolerance 0.1, or move the tube-arc end point onto the flank line). Area change under 0.005 mm2. Not needed for the gate.

### N-2 collet_090p0: twelve 0.0755 BSpline edges

- The D8 relief hole (axis z_S 214.05, lowest generatrix 210.05) cuts the R46.0 outer cylinder 0.015 above its lower ring edge: face z range 210.1209 to 218.05 on the hole, R46 face top 210.1358. Only the 90 mm size; the other six sizes have a shortest edge of 0.7854. Change: move the relief hole axis z by +0.5 on the 90 size (bottom at 210.55, 0.41 above the ring) or lower it onto the ring plane exactly; the Engineer picks by the slit design. Printed on a 0.4 nozzle: no print effect.

### N-3 wingnut: eight sliver faces at the thread run-out

- Widths 0.161 to 0.193, areas 0.15 to 4.46 mm2 (planes and the R86 cylinder where the helical groove ends). Below the 0.4 mm slicer resolution. No change.

### N-4 washer and wingnut: 1.3274 mm3 common volume at the press pads

- Three solids of 0.4425 mm3, z_S 294.639 to 295.439 (the top 0.8 of the washer; `nut.pad_height` 0.8 = `nut.washer_pocket_depth`). If the pads press the PTFE by design, name the pair with 1.3274 mm3 (band +-0.5 %). If not, set the pad reach so each pad ends on the washer face (0.0).

### N-5 rail hole pattern: end distances 20 and 40

- `rail_lift_a`, `rail_stab_a`: 20 holes, pitch 60.0, first hole 20.0 from one end and last 40.0 from the other (z_S 690.55 to 1830.55 on a 670.55 to 1870.55 rail). A 1200 rail with 20 holes at pitch 60 is symmetric at 30 / 30 if it is cut that way by the vendor. The tower insert pitch (8 per tower, z_S 1620 to 1865 at 60) and the T-nut positions follow the model holes. Params l.709: "measure on arrival". Change: add the end distance to the arrival check; mark the tower insert z values ASSUMED until the rail is in hand (a 10 mm shift moves every hole).

### N-6 stale feature strings

- `lift_stack.py` l.309 top_guide: "6000-2RS seat D26 x 8, mid-plane z_S 1929.55". Built mid-plane z_S 1934.71 (seat 1930.71 to 1938.71); 1929.55 is Quinn's start-frame value, 5.16 lower (`pdz`). Quinn's `guide_bearing_X` (z 1925.55 to 1933.55, full D26 x 8) overlaps the cap by 1426.534 mm3 = pi (13^2 - 9^2) x 5.16 at every pose; it is a placeholder pair in `overlap_rules.PLACEHOLDER` (`top_guide_X`: `guide_bearing_X`). Change the string to 1934.71. `top_guide.switch_tab` source reads "2 x M2.5 inserts"; the part has two D2.1 tapped holes in 6061 (no heat-set inserts in aluminium); change the source text to "2 x M2.5 tapped".

### N-7 reamed holes drawn at nominal

- stabilizer_ring 6 x D5 H7 (shoulder screw), roller_carrier D15 H7 (KRE32-PP). The model carries 5.0 and 15.0; the shop needs a 5 mm and a 15 mm reamer (drill 4.8, 14.8). Add the two reamers to the tool list in the BOM; the model needs no change.

### N-8 print orientation: parts that need supports or long bridges

- tower: 3472.8 mm2 ceiling at 17.5 (U skirt, span 32, length 108.5). foot_saddle a, b, c: 25.9k and 25.1k mm2 overhang (ceilings 4866 at 60.0 and 2240 at 35.0); with the flange face down (+Z) the same part has 0 mm2 overhang and bed area 22417 against 1820, at the cost of the layer-plane wall bending that `yield_xy` assumes. wingnut: 6445 mm2 ceiling at 12.0 inside the skirt, open to the bed so supports lift out from below. tie_segment: 1724 mm2 cantilevered tongue 6.0 up. `print_list.md` lists the slicer pass for foot saddle, tower and collet; wingnut (largest overhang of any part after the saddle) and the tie arcs are not in it. Insert bores D6.4 (bottom_bracket 6, top_bracket 4) and D5.6 (tower 8) lie horizontal in the print orientation; they print oval at the top. Drill them to size after printing (drill press on hand), or print undersized by 0.2.

# Overlap tolerance 1.0 to 0.01

With F-1, F-2, F-3, B-1 and the F-4 test in place, the following blocks 0.01 and nothing else is found: (1) the Quinn placeholder families in `overlap_rules.PLACEHOLDER` (top_guide_X against bracket_guide, frame_upper, guide, guide_bearing, stop_sleeve: 49763, 47083, 29584, 1427, 19504 mm3), which remain family exemptions; give each an expected volume instead of a family so a 0.01 mm3 change shows. (2) N-4, 1.3274 mm3. The BSpline-bounded solids do not limit it: `common(s, s)` minus `Volume` reads 0.000000 for wingnut, stand_receiver, collet_090p0. Volume comparisons against the JSON record on those three do not hold 0.01 (C-6); the overlap tests use common volume and hold it. Parity rows FP-x on top_guide (0.848) and holder (0.583) fall to under 0.001 after F-2.
