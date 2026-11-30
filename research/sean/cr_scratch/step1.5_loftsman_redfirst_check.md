## Corrections to the brief

1. "FE 0.071 against your hand 0.058": no hand value at the box ring existed. 0.058 / 0.059 is the torque term on the fixed-top model (P2 re-check, `designer_steel_tube`), carried unchanged into the box-ring sum 0.321. The fixed-top FE itself reads 0.0593 (L 1975.40) / 0.0605 (L 1987.40), so 0.058 / 0.059 also sits 2 to 4 percent low on its own basis (MEASURED, guide_lateral kt 1e16). At the drawn box ring 5.12e8 the hand closed form gives **0.0714**, equal to the FE (section 3). The FE governs. The rule sum is **0.335** (DERIVED).
2. "S2-3 assumes the pinion heel edge is the pitch point": confirmed. The S2 plan drawer (s2_plan.py l.217) draws the toothed trapezoid from `pinion.r_toe_tip` 137.72 to `pinion.r_heel` 168.832. That outer edge is the blank back face, R + a_p sin(gamma) = 168 + 5.064 x 0.164399 = 168.8325 (DERIVED). The pinion's heel pitch circle (radius 28, normal to the radial pinion axis) projects in plan to the segment r = R = **168.00**. The 0.83 is the back-cone offset a_p sin(gamma). Ruling and dry run in section 2.

## 1 Fixture coordinates (s6_fixtures.s6_live, pose capture_end)

Every row was dumped from the faithful drawing (tip 184.84 z_A, 244.84 z_S; z_F = z_S - 244.84 - 928.50). The script and output are D:\Unleashed Robotics\_scratch\cutjig\open15\p5l\dump6.py and dump6b.py. All values are MEASURED against my 1.5 (a) table and later sign-offs (DERIVED).

| Row | Drawn (u; z_F) | Mine | Result |
|---|---|---|---|
| back_cap top plate, barrel_socket_end, drill_tube | u 6 to 118, -12 to 0; socket -128.50 to -118.50; tube 73.03 to 76.20, to -858.50 | cap aft face 0, mouth -128.50, floor -118.50, R7 152.4 / 146.05 | PASS |
| drill_flange | 6 to 168.32, 0 to 12; pilot 118 to 124, -4 to 0 | back face 12.00, heel_tip_r 168.32 | PASS |
| drill_bevel tooth corners | (138.67, -10.50), (168.32, -5.91), body z 0 | toe 138.672 / -10.505; heel 168.318 / -5.910 (Gleason gear addendum 1.936) | PASS |
| iris_bevel tooth corners; ledge, rim | (168.32, 33.82), (138.67, 38.41); ledge 114 to 137, 15.91 to 23.91; rim to 27.91 | heel 33.820, toe 38.415 | PASS |
| pinion_c polygon | (137.72, -59.18), (167.17, -64.995), (168.832, -64.995), mirrored to 0.995 | axis -32.00; toe tip offset 27.183; heel tip offset 32.995; back face 168.8325 | PASS |
| iris_pinion_c polygon | the same about 59.91: 26.915 to 92.905 | iris pinion OD top 92.91 (highest point 2041.25 z_S at park) | PASS |
| v_insert, arc_insert | 141 to 161, 2.50 to 12.00; 143 to 159, 15.91 to 22.83 | F6 | PASS |
| race:balls | centre r 151.00, z 13.48, d 12.70 | V floor 4.50 + 6.35 / sin 45 = 13.480 | PASS |
| iris_flange, pin | disc 4 to 126, 23.91 to 31.91; hub 4 to 15 down to 15.91; pin D3 at 19.91 | H2 | PASS |
| rod | D8, -49.33 to 31.91 | F2 | PASS |
| flange_bolts | shank centre u +-71.00, -10 to 12; head 12 to 18 | PCD 142.01 / 2 = 71.005 (0.005, inside TOL_Z) | PASS |
| ring, ring_lobe_c | +u 130 to 230 and lobe 230 to 262; -u 130 to 180; -88 to -76 | bore 130, lobe 262, underside -88, top -76 | PASS |
| support_box_c | plates 178.83 to 188.83 and 208.83 to 218.83, -76 to 84.06 | fit r6 (A) | PASS |
| drill / iris stubs, bushings, couplings, motor shaft | stubs 137.72 to 230.83 at -38 to -26 and 53.91 to 65.91; bushing flanges 177.33 to 178.83; couplings 220.83 to 250.83; shaft 236.83 to 257.83 | axes -32.00 / 59.91 +- 6 | PASS |
| motor23_c, motor17_c | 257.83 to 333.83, -60.60 to -3.40; 257.83 to 305.83, 38.76 to 81.06 | H4 | PASS |
| drill_head, load_stall_down | +-88.90, -928.50 to -858.50; arrow from the tip up | head 70 (C1), arrow +Z | PASS |
| stabilizer_ring, roller_c, roller_carrier_c | -850 to -830; roller 76.20 to 108.20 at -847 to -833; carrier -830 to -820 | plane -840, stud r 92.2 | PASS |
| hanger struts | top node -88 at u 235 / -117.5; bottom node -810 at u 70 / -140 | drop 722 = 840.5 - 88.5 - 10 - 20 (node block); 140 sin 30 = 70 | PASS |
| screw_c, nut_c, nut_housing_c, guide_c, stop_sleeve_c, frame_upper_c (section_full) | screw D14 at u -205 to 762.16; guide block r 13 to 21, 732.16 to 762.16; sleeve r 22.5 to 25, 713.00 to 732.16; member u -304 to -244, to 822.16 | top_guide_z 1875.5 z_A = z_F 762.16; member top 1935.50 z_A | PASS |

Park checks (DERIVED from the table, MEASURED in S6-6-B2):
- Housing top at park is z_A 959.84 + 861.50 = 1821.34. The sleeve bottom is 1826.34. The gap is **5.00** = `jackscrew.top_stop_overtravel`.
- The support box top at park + overtravel is 2037.40 z_S, 10.00 under the box underside 2047.40.
- The motor17 top at park + overtravel is 2034.40 z_S.

The three returned items are confirmed on these coordinates (MEASURED):
- F1: sleeve r 22.5 against block r 21, gap **1.50**.
- F2: roller top -833 against carrier bottom -830, gap **3.00**.
- F3: coupling outer end 250.83 against motor face 257.83, gap **7.00**.

**Result: PASS.** Every coordinate agrees with my arithmetic to 0.005 or better. Two exceptions come from key rounding to 0.01: the drill toe tip z (-10.50 against -10.505) and the iris toe tip z (38.41 against 38.415).

## 2 S6-2 expressions

S6-2-Z, MEASURED on the faithful drawing:

| Estimate | Drill set | Iris set | Hand (1.5 (a) 4.2, 1.5 (b) FIX 3) |
|---|---|---|---|
| (i) tip line through the drawn corners | apex z_F -31.967, miss +0.033 | 59.877, -0.033 | -31.967 / 59.877 (corners at 0.01) |
| (ii) gear pitch line | heel (168.002, -4.000); apex -32.000; dr/dz 6.0002 | heel (168.002, 31.910); apex 59.910 | -32.00 / 59.91; tan 6.000 |
| (iii) pinion pitch line | heel (168.00, -4.00); apex -31.999 | heel (168.00, 31.91); apex 59.909 | -32.00 / 59.91 |

The B reasons check against hand arithmetic (MEASURED reason; DERIVED hand):
- **B1:** tan 0.1667, (6 - 0.1667) / 6 = 97.2 percent off.
- **B3:** with the toe corner 1 higher, the line through (168.32, -5.91) and (138.67, -9.50) has slope 0.12108. Its apex is -5.91 - 168.32 x 0.12108 = **-26.29**, a miss of **5.71** (fixture 1147.05 - 1141.34 = 5.71).
- **B2** and the teeth senses read as planted.

Both generators are drawn on dz/dr = 1/6: the gear because tan(Gamma) = 6 measures dr/dz, the pinion because tan(gamma) = 1/6 measures dz/dr. **Result: PASS.**

**FIX 3 (text).** s6_spec.yaml `S6-2.B[2]` reads "tip-line apex miss 5.68". 5.68 is the miss on unrounded corners. The drawn keys are rounded to 0.01 (`gear.toe_tip_above_tip` expr literal -10.5) and read **5.71**, the value the control reports. New text: "gear.toe_tip_above_tip moved 1 mm (tip-line apex miss 5.71 on the drawn corners)".

**NOTE 1.** `apex_estimates` says estimates (ii) and (iii) "never read the apex keys". Estimate (iii) reads `gear.apex_above_tip` through `pinion.axis_above_ring_top` (expr `gear.apex_above_tip - ring.position_above_tip - ring.thickness`), so (iii) is an identity in the keys. That identity is a design identity: H1 and H3 put the pinion axis on the apex. The genuine apex cross-check is (i) and (ii), gear corners against the apex key, with the pinion axis set to that key. (iii) tests the drawn pinion pitch line (diameter, angle, side), as B1 shows. Suggested text: "(iii) reads the apex key through pinion.axis_above_ring_top (design identity, pinion axis = apex) and tests the drawn pinion pitch line".

**SIGNED: S6-2** (rule, expressions, hand values, Z and B1 to B3), with FIX 3 as a text edit.

## 3 S2-3 premise (orchestrator: rule with a dry run)

**FIX 1. S2-3 corrected premise and expression.**

Premise (rule (h)):
- In plan, the drawn heel edge of each pinion's toothed trapezoid is the pinion blank back face. It lies the back-cone offset `pinion.addendum * sind(pinion.pitch_angle)` (0.8325) outboard of the heel pitch point.
- The heel pitch point is the plan projection of the pinion's heel pitch circle, at r = `gear.pitch_diameter / 2`.
- The pinion pitch point is the heel-edge midpoint radius less the offset. It lies at the gear pitch radius within 0.05.

Rule scope: the iris pinions are drawn in the same plan with the same trapezoid, mesh on the same pitch radius and carry the same defect class. They join the check.

Changes:
1. **s2_spec.yaml l.78**, `s2_checks.S2-3`:
   ```
   S2-3: {pinions: [pinion_a, pinion_b, pinion_c, iris_pinion_a, iris_pinion_b, iris_pinion_c], gear: drill_bevel, pitch_r: "gear.pitch_diameter / 2", heel_offset: "pinion.addendum * sind(pinion.pitch_angle)", tol: 0.05, source: "overlay gear.* ASSUMED; heel edge = blank back face, back-cone offset a_p sin(gamma) (Loftsman 1.5 (c) FIX 1)"}
   ```
2. **checks_s2.s2_3**: after `want = ...`, add the line below:
   ```
   off = check_stack.eval_expr(c["heel_offset"], ctx.P, {}) if c.get("heel_offset") else 0.0
   ```
   Then set `r = math.hypot(*hp) - off`. Update the module docstring (l.6 to 8), the s2_3 docstring and `SOURCES["S2-3"]` to read: "pitch point = heel-edge midpoint radius - pinion.addendum sin(pinion.pitch_angle) (blank back face to the heel pitch circle, Loftsman 1.5 (c) FIX 1)". Keep the file's CRLF line ends.
3. **fixtures/builders.py**, new `s2_3_b2`: `_s2_ctx(values={"pinion.r_heel": Params().get("gear.pitch_diameter") / 2})`. This is the pre-1.5 (c) convention, with the heel edge drawn on the pitch radius.
4. **fixtures/manifest.yaml**:
   - S2-3-Z desc: "signed spec: heel edge r 168.83 - back-cone offset 0.83 = gear.pitch_diameter / 2 168.00".
   - S2-3-B1: reason "pitch point r 167.49 vs gear pitch radius 168.00", planted 6.
   - New S2-3-B2: reason "pitch point r 167.17 vs gear pitch radius 168.00 (off -0.83)", planted 6, finding "Loftsman 1.5 (c) FIX 1".
   - Add S2-3-B2 to fast.yaml beside S2-3-B1.

Dry run in D:\Unleashed Robotics\_scratch\cutjig\open15\p5l\dr (a copy of docs/sketches plus params.yaml; TMP and TEMP on D:). The patched files are in ...\p5l\fix1 (three-pinion version; the six-pinion spec and manifest are in ...\p5l\dr). All results MEASURED:

| Run | Result |
|---|---|
| Live code, `--only "S2-3-*"` | S2-3-Z fires: three pinions at 168.83 against 168.00, off +0.83. This reproduces the Engineer's correction 4. |
| Patched, six pinions, `--only "S2-3-*"` | Z clean: all six pitch points at 168.000, within 0.000. B1 fires 6 of 6 (167.49, off -0.51). B2 fires 6 of 6 (167.17, off -0.83). |
| S2-3-B2 on the pre-change checks_s2.py and s2_spec.yaml | Clean, 0 of 3 (pitch points 168.000). **Red.** |
| Patched, `--controls --fast --jobs 12` (fast_fix1.log) | Z 63/63, B 63/63, smoke 5/5, 131/131 match. Wall 90.7 s (shared CPU). |
| Patched, `--only "S2-*,K2-*"` (sel_fix1.log) | 28/28 match. Wall 43.6 s. |

The S6 section uses the same convention. The pinion pitch block's heel is at `gear.pitch_diameter / 2` (168.00), not at the back face, so S2 and S6 now agree on where the pitch point is. The S2 spec change makes the S2 r11 record stale on s2_spec.yaml. It already is (redfirst run 7), and S2 r12 redraws.

**SIGNED: S2-3** on FIX 1 (raiser of the corrected premise; Z and the new B2 in the same revision, B2 red on the pre-change code).

## 4 S6-8 torque term (orchestrator: FE 0.071 against hand 0.058)

Hand closed form at the drawn restraint. The column is fixed at the base, with the top translation free (the tie rotates with the ring under pure torque), a top rotational spring kt, and the load at the carriage height a = 959.84 + 840.5 + 6 = 1806.34 z_A. The column height is L 1987.40, E 200000 and I 470699.
- Condensed tangential stiffness at a: **127.42 N/mm** at kt 5.12e8; **150.53** at fixed tops (DERIVED; numerical condensation of the same two-element beam, s68t.py).
- Ring rotation = T / (3 k R^2) = 10000 / (3 x 127.42 x 274^2) = 3.4844e-4 rad. Torque term = 205 x 3.4844e-4 = **0.0714 mm** (DERIVED). The FE gives 0.0714 (MEASURED, S6-8-Z reason "torque term 0.071, sum 0.335").

| kt (N mm/rad) | Lateral (FE) | Torque term (FE = hand) | Sum |
|---|---|---|---|
| fixed (1e16) | 0.2220 / 0.2179 | 0.0605 / 0.0593 | 0.2824 / 0.2772 |
| 5.12e8 (box ring) | **0.2632** / 0.2585 | **0.0714** / 0.0701 | **0.3346** / 0.3286 |
| 2.47e8 (premise floor) | 0.3000 / 0.2947 | 0.0813 / 0.0799 | 0.3813 / 0.3746 |
| 0 | 0.7001 / 0.6863 | 0.1899 / 0.1862 | 0.8900 / 0.8725 |

Values are L 1987.40 (member c, foot z_A 0) / L 1975.40 (members a, b, foot z_A 12), all MEASURED with checks_s6.guide_lateral. Over the stroke at 5.12e8 the lateral term rises from 0.101 at capture_end to 0.263 at park, so park governs, as coded (MEASURED).

**FIX 2. S6-8 text to the FE basis** (no gate change; the lateral term alone gates):
- (a) s6_spec.yaml `S6-8.models.drawn_box_ring`: "(rule sum 0.321 with the torque term 0.058, reported)" becomes "(torque term 0.071, rule sum 0.335, reported; FE = Loftsman closed form, 1.5 (c))".
- (b) `S6-8.models.designer_steel_tube`: "torque term 0.058 / 0.059 reported beside it (sum 0.275 / 0.280)" becomes "torque term 0.059 / 0.061 reported beside it (FE at fixed tops, L 1975.40 / 1987.40; sum 0.277 / 0.282)".
- (c) `S6-8.B[1]`: "30-6060 columns (1.117 against 0.30)" becomes "30-6060 columns (lateral term 1.054 at the box ring 5.12e8 against 0.30)". The control reads 1.054 (MEASURED, S6-8-B2). The old 1.117 is the retired worst-station value with the torque term at L 1923.5.
- (d) Gameplan Design Note 37 text, items 2 and 3 below.

**NOTE 2 (torque basis, Systems Engineer).** The term is computed at `loads.torque_design` 10 N m (core holding torque). Quinn 12.1 gives a drill running torque of 20.1 N m, which the three NEMA 23 pinions react on the ring. At 20.1 N m the term is linear: **0.1435 mm**, sum 0.407 at the box ring (DERIVED). It is reported only, so no gate changes. The basis belongs in the S6-8 premise text.

**NOTE 3.** guide_numbers uses one column height (L = `frame_upper.top_tie_z` 1987.40, member c on the rail top). Members a and b stand on the plate at 12 and read 0.2585. The coded value is the larger, so it is conservative by 0.005.

**SIGNED: S6-8** quantities (lateral 0.263 gated, torque term 0.071 and sum 0.335 reported), with FIX 2 as text edits.

## 5 S3 re-base (read for the arithmetic it carries)

MEASURED on the patched copy:
- S3-1-Z: least tension segment **25.84** = (1031.34 - 15) - 990.50, as 1.5 (a) 6.
- S3-2-Z: P_cr **3175.6 N** = pi^2 x 200000 x (pi 10.5^4 / 64 = 596.66) / 609^2 = 3175.5 (DERIVED).
- S3-1-B3 and S3-3-Z read as planted.

PASS.

## 6 Signatures

- **S6 fixture coordinates (s6_fixtures.py, section and section_full): SIGNED.**
- **S6-2: SIGNED** (FIX 3 text).
- **S2-3 corrected premise and expression: SIGNED** on FIX 1 (dry run green, B2 red-first).
- **S6-8 torque term and sum: SIGNED** at 0.071 / 0.335 (FIX 2 text).

FIX count: 3 (1 rule with a dry run, 2 text). NOTE count: 3.

## Gameplan lines to change

1. Detail 1.2 table, row S2-3 (line 295 as read today).
Old:
```
| S2-3 | Pinion mesh: each pinion pitch point at the gear pitch radius within 0.05 mm (drawn pitch point: midpoint of the heel edge of the pinion's toothed trapezoid, drawn toe to pinion.r_heel with its hub outboard; 1.2 (c)) | Fixture from the spec | Pinion placed on the gear OD | overlay `gear.*` ASSUMED |
```
New:
```
| S2-3 | Pinion mesh: each drill and iris pinion pitch point at the gear pitch radius within 0.05 mm (drawn pitch point: midpoint of the heel edge of the pinion's toothed trapezoid, drawn toe to pinion.r_heel with its hub outboard, less the back-cone offset pinion.addendum sin(pinion.pitch_angle) 0.83 from the blank back face to the heel pitch circle; 1.2 (c), Loftsman 1.5 (c) FIX 1) | Fixture from the spec | Pinion placed on the gear OD; heel edge drawn on the pitch radius (B2) | overlay `gear.*` ASSUMED |
```
2. Design Notes, item 37, addendum after P2f2 (line 875 as read today), torque-term fragment.
Old:
```
the torque term (0.058 mm) is reported beside it.
```
New:
```
the torque term (0.058 mm at fixed tops; 0.071 at the box ring 5.12e8, FE and Loftsman closed form, Loftsman 1.5 (c)) is reported beside it.
```
3. Same line, box-ring fragment.
Old:
```
lateral term 0.263 mm against 0.30, rule quantity 0.321 reported,
```
New:
```
lateral term 0.263 mm against 0.30, rule quantity 0.335 reported (torque term 0.071; 0.321 used the fixed-top 0.058, Loftsman 1.5 (c)),
```
4. Supersedes research/sean/cr_scratch/step1.5_engineer_redfirst.md item 1 (insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set", line 376 as read today).
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) red-first (research/sean/cr_scratch/step1.5_engineer_redfirst.md): checks_s6 readers S6-1 to S6-11 with one chain evaluator (S6 figure, S1 to S4 record certifiers, declared, all_of struts at both nodes, exclude), fixtures/s6_fixtures.py (Z from the spec, one B per branch; 67 new controls, 49 B all red on the pre-change code), the race-groove section-piece type (GROOVE), the continuity lint (LINT), the overlay duplicate-key lint (DUPKEY, K2), the K7 swept inset rows (N1) and K8 arithmetic azimuths (K8AZ); S3-1 case-flag lint, S3-2 cap_key, S3-3 local segment (record branches B2, B3, B7, B8 retired, Design Note 37 B1). S6-8 gates the lateral term (0.263 at the box ring 5.12e8, premise 2.47e8); the torque term 0.071 and the rule sum 0.335 are reported (FE equals the Loftsman closed form; the earlier 0.058 was the fixed-top value). S2-3 reads the pitch point as the heel edge less the back-cone offset 0.83, drill and iris pinions, new B2 (Loftsman 1.5 (c) FIX 1, research/sean/cr_scratch/step1.5_loftsman_redfirst_check.md). Returned: stop sleeve off the drawn top-guide block (1.50), roller stud and NEMA 17 shaft links through undrawn parts.
```
