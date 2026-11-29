# Step 12.1a test plan (The Software Engineer, 2026-11-28; amended R6/R7 same day)

## Corrections to the brief

1. ~~B1 bound covers the screw only. The nut housing (`ring.nut_housing_od` 50, DECLARED S2 r11) rides on the ring at r 160. A bevel in its z band needs tip r <= 125 (160 - 25 - 10, DERIVED). T12a-4 tests both.~~ Struck by R6: the S2 r11 r 160 screw radius is not binding.
2. Combined 2.25 = 6 / 2.667 is a quotient; stages in series give 16 (DERIVED). The quotient holds for a differential connection only; the grounded member is 12.1b. T12a-2 tags the combination rule DECLARED.
3. Race count: n d < pi D is the arc form. T12a-7 uses the exact chord form.
4. The 50 percent pull-out margin has no source on file: DECLARED here.

### Amendment R6/R7 (2026-11-28)

- Frame: z_F = 0 at the back cap aft face, +Z aft. Back cap envelope r 118, z_F -128 to 0 (236 OD x 128, R6).
- T12a-4 rewritten: back cap clearance for pinions and motor bodies; jack screws placed outboard of bevel and motors. g_min 10 (`s2_spec.yaml` l.77, S2-2) carried as DECLARED.
- T12a-3, T12a-11: single layout; both B1 cases dropped.
- T12a-12: rod path moved to T12a-22; T12a-12 keeps torsion.
- T12a-16: speed mismatch moved to T12a-19; T12a-16 keeps NEMA 17 load.
- T12a-18: weight chains only; up-thrust chain struck (R2); no mesh carries a design axial load. Lift stall is a fault case, recorded and not gated (R2a).
- T12a-18 re-amended (SE item 6): parametrised over gate configs A (drill mesh in chain, pinion shafts in support-ring bushings) and B (`bearing.*` under the back cap); drill mesh flag follows the config, iris mesh false under both.
- Added T12a-19 (synchronous idle), T12a-20 (barrel stack), T12a-21 (spider to inner barrel joint), T12a-22 (rod length and path).
- FIX 3 (check run): T12a-11 body set is the `fit_r6.py` `ring_bodies` and `fixed_bodies` set; T12a-13 length pass is dL - core_tol >= 0, core length re-measured from the STEP to 0.05 mm or better.
- Struck: every reference to cut up-thrust, the 1000 N load, and r 160 as binding.

## Checks

Thresholds are DECLARED (named source, else here). Each check also runs a zero control.

| ID | Row | Quantity | Pass | Source | Known-bad control (must fire) |
|---|---|---|---|---|---|
| T12a-1 | intake | Intake script against `step12.1_orch_count_teeth.py`: imports, function names, identical lines over 30 chars (imports excepted); tooth counts against `step12.1_orch_teeth.json` | 0 shared; counts equal or differences listed | manager open l.32 | Orch script compared with itself |
| T12a-2 | H7 | Per stage: Z_r = Z_s + 2 Z_p; (Z_r + Z_s)/n_p integer; planet centre radius m_t (Z_s + Z_p)/2 against MEASURED; planet spacing 360/n_p; ratio 1 + Z_r/Z_s; sun and planet opposite hand, planet and ring same; 6/(8/3) = 2.25 | exact; 0.05 mm; 0.1 deg | DN24; Detail 12.1 | Output planet 60 (docx l.61): 140 != 100, centre radius 80 != 60 |
| T12a-3 | H1, H2 | OD = m Z_g + 2 m cos(Gamma), both bevels, single layout | <= 340 mm | DN24; R1 upper limit | OD 342 |
| T12a-4 | H1, H2, H4 | (i) Radial and axial gap from the back cap envelope (r 118, z_F -128 to 0) to: each NEMA 23 pinion toe, pinion body, NEMA 23 body; each NEMA 17 body. Gap = distance from the solid to the envelope cylinder (radial where z bands overlap, else axial). (ii) Each jack screw and nut housing against the drill bevel tip circle, iris bevel tip circle, every pinion and every motor body: max(z gap, plan distance). ~~Bevel tip r against screw at r 160 and nut housing, cases (a) and (b)~~ | (i) >= 10 mm; (ii) >= 10 mm; screw radius reported | `s2_spec.yaml` l.77 (S2-2 g_min 10), DECLARED; R6 | First-pass set (drill bevel OD 281.37) must fail (i) |
| T12a-5 | H1 to H3 | Per pair: tan(Gamma) against Z_g/Z_p; gear and pinion apex z on the drill axis; d - m Z each member; one m per pair | 0.5 percent; 0.5 mm; 0.01 mm | Sean gameplan l.363 (S6-2) | Pitch angles swapped |
| T12a-6 | H3 | Pinion pitch point radius against gear pitch radius | 0.05 mm | `s2_spec.yaml` l.78 (S2-3) | Pinion moved 0.1 mm radially |
| T12a-7 | H5 | 2 R_pc sin(pi/n) - 12.7 >= g (Loftsman states g > 0). Gothic arc: r_groove/r_ball inside the intake range. V groove: contact angle = 90 - half-V. Contact angle and load directions stated | all hold; 0.5 deg | DN24; intake | n + 1 balls at full complement |
| T12a-8 | H1, H2 | Tooth-face normal . Z: drill bevel, iris bevel | < 0; > 0 | DN24; R6 | Iris normal reversed |
| T12a-9 | H1 to H3 | Shaft axis a = -e_r, omega_p = +w a; v = omega_p x (P - O_p); sign(omega_g . Z) = sign(v . e_theta). Pinion below drill bevel gives +1; pinion above iris bevel gives -1 for the same motor sense (DERIVED): equal bevel speeds need the NEMA 17 sense reversed | matches the Loftsman's sign table | DN24 | Iris pinion placed below its bevel |
| T12a-10 | H5 | Mesh-induced axial thrust on each bevel (straight or Zerol: apex to heel; spiral: from hand and sense) . Z; race compressed when the product < 0 | drill > 0; iris < 0 | DN24 | Iris pinion below its bevel |
| T12a-11 | H4 | Plan clearance, R6 layout, body set of `step12.1a_fit_r6/fit_r6.py`: `ring_bodies` (ring; per motor station: drill and iris pinions, drill and iris pinion heel hubs, column or inner bushing plate `SUP["in_plate"]`, outer bushing plate, motor plate, drill and iris couplings, NEMA 23, NEMA 17; nut housings; rod bushings) and `fixed_bodies` (jack screws, anchors, guide blocks, lift motors, anchor and guide arms, members, guide rods, ties), against each other and against back cap, drill bevel, iris bevel: every pair, max(z gap, plan distance), poses load, start, capture_end, park. ~~Both B1 cases~~ | >= 9.95 mm | `s2_spec.yaml` l.31, l.77 | NEMA 17 body moved onto a screw axis |
| T12a-12 | H6 | Rod tau = 16 T/(pi d^3), T = 3 T17_stall i_i (H10). ~~Rod centre inside the N42 free annulus~~ (path: T12a-22) | tau <= 0.577 sigma_y / 2 (grade stated) | SF 2 DECLARED | d halved |
| T12a-13 | H7 | OD_cap - ring blank OD; L_cap - stack length (intake) | >= 2 x wall (stated); dL - core_tol >= 0, core_tol = stated tolerance of the planetary core length, re-measured from the STEP to 0.05 mm or better | DN24; intake; R6 (236 x 128) | Length from 2 x 16 against 2 x 29 mm gears |
| T12a-14 | H8 | Flange.stl against N42: bbox per axis, volume, key diameters | 0.5 mm; 1 percent; 0.5 mm | Detail 12.1 item 1; LLM-PLM 2.1 | N42 scaled 1.02 |
| T12a-15 | H9 | NEMA 23 load 10/(3 i_d g eta) against pull-out at its step rate (catalog, stated V and microstep; eta stated) | <= 0.5 pull-out | `params.yaml` l.48 | Step rate past the curve knee |
| T12a-16 | H10 | NEMA 17 running load against pull-out at its step rate (speed match: T12a-19) | <= 0.5 pull-out, PENDING 12.1b if no running load is stated | DECLARED | Step rate past the curve knee |
| T12a-17 | H11 | 3 T23 i_d g against 10 N m | FLAG above, never FAIL | `params.yaml` l.48; R4 | 1.0, 8, 1 (24) must FLAG; 3 must not |
| T12a-18 | H12 | Parametrised over the gate configuration: (A) DN23/DN24, flange → drill bevel → drill mesh → NEMA 23 pinions → pinion shafts in bushings → support ring → ring; (B) FIX, back cap → `bearing.*` → ring seat → ring, no mesh. Weight chains member by member to the ring: (i) outer barrel, back cap, flange, then (A) or (B); (ii) inner barrel, output spider, PSRU, back cap; (iii) iris bevel, race, drill flange. Per pair: class C, named face. Flags: drill mesh in chain, iris mesh in chain, `bearing.*` used. (A) only: per-pinion shaft load at the bushing against the bushing rating (stated); NEMA 23 shaft overhung load against 75 N (DECLARED, SE item 2). Lift stall: chain listed, FAULT case, not gated. ~~Up-thrust chain~~ | Both configs: chains closed, every pair class C with a named face; drill mesh true under A, false under B; iris mesh false under both; under A both loads reported against their limits | Sean gameplan l.365 (S6-4); DN23; DN24; R2, R2a; `step12.1a_fit_r6.md` SE item 6, H12 | Race removed opens chain (iii); iris pinion placed in chain (iii) reads iris mesh true |
| T12a-19 | H10 | Synchronous idle: omega_d = n23 Z_p23/Z_g_d, omega_i = n17 Z_p17/Z_g_i at the Motor Designer's stated idle motor speeds, signs from T12a-9; rod ratio iris bevel to sun 1:1 stated | \|omega_d - omega_i\|/omega_d <= 1e-4 | R7; threshold DECLARED (from former T12a-16) | i_i off by one tooth |
| T12a-20 | R7 | Barrel stack: inner OD 139.70 + 2 x PTFE wall 3.175 against outer ID 146.05; core 105 against inner ID 133.35, radial clearance reported (14.175 expected) | 0.05 mm; clearance > 0 | R7 (DECLARED, DERIVED); workorder.md | PTFE wall 1/16 in (1.5875) |
| T12a-21 | R7 | Output spider interface diameter (intake, MEASURED) against inner barrel ID 133.35: difference, fit class (ISO 286), joint type named by the fit (clearance: fastened or bonded; interference: press) | fit and joint type stated and consistent; interface diameter present | R7; intake; ISO 286 DECLARED | Spider interface 140.0 with joint "slip" |
| T12a-22 | H6 | Rod length: iris flange face to input sun engagement end, z_F, against the stack (T12a-13). Rod path: radial wall from rod OD to every bore it passes (drill flange, back cap aft wall, anything between) | length within 0.5 mm of model, sun engagement >= stated; wall >= 2 mm each bore | wall 2 DECLARED (as T12a-12) | Rod OD = flange bore - 2 (1 mm wall) |

## Run policy (Design Notes 24)

All 22 checks are new and run once at sub-step 8, after the fit re-runs on the Loftsman's R6 re-sizing (`step12.1a_loftsman_gears_race_r6.md`); the first fit (`step12.1a_fit.md`) is superseded. No `params.yaml` key and no `docs/sketches/` file changes in 12.1a, so no existing pytest test and no `check_sketch.py` control runs. After a fix round, re-run by changed input:

| Input changed | Re-run |
|---|---|
| Intake | 1, 2, 7, 12, 13, 14, 21 |
| Loftsman | 3 to 11, 15 to 19, 22 |
| Motor Designer | 12, 15, 16, 17, 18, 19 |
| Fit | 4, 11, 12, 13, 18, 21, 22 |
| Barrel or core spec (human) | 18, 20, 21 |

## Ceremony cut

- H1 and H2 share one parametrised check per quantity.
- ~~S2-1 azimuth phase runs only if case (b) moves the screws.~~ S2-1 azimuth phase re-runs: R6 moves the screws.
