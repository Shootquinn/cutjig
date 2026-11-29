# Step 12.1a: S6 handoff numbers (Quinn to Sean, 2026-11-29)

**Fit verdict against S2 r11:** the top end fits at least clearance 10.00 mm in both weight-path configurations. S2 r11's ring position (130 above the tip) and screw radius (160) do not carry: the ring moves to the drill back and the screws move out to r 205. Quinn picks configuration (A) or (B) below at the 12.1a gate; draw both lightly or wait for the pick.

Frame: z_F = 0 at the back cap aft face (the flange mating face), +Z aft (up). The drill hangs tip down. theta counter-clockwise from +X seen from +Z. Tags: MEASURED (read from a model), DERIVED (computed), DECLARED (stated by Quinn or chosen by the team), ASSUMED (no source on file).

## The machine (Quinn, DECLARED; rulings R6, R7, R8 in `step12.1a_orch_rulings.md`)

- From the tip going aft: outer barrel, back cap (holds the PSRU double planetary), flange bolted to the cap's aft face. The drill bevel ring is integral with the flange, teeth down; three NEMA 23 pinions mesh from below, outboard of the cap.
- The iris bevel ring (teeth up) rides on a ball race on the back of the drill bevel; three NEMA 17 pinions mesh from above. The iris flange on the iris bevel carries a steel rod down through the drill flange to the PSRU sun.
- The inner barrel runs inside the outer barrel with a PTFE sleeve between them and is fixed to the PSRU output spider. The outer barrel and back cap turn with both PSRU ring gears.
- Idle: the NEMA 17s run synchronous with the NEMA 23s and the whole drill spins as one. Actuate: the NEMA 17s slow, the inner barrel turns relative to the outer, and the iris (a separate project, at the tip ends of the barrels) closes. South of the back cap both barrels are plain tubes.
- No drilling: precast cores. No cut up-thrust and no 1000 N load. Axial loads are the drill weight; lift stall is a fault case.

## Handoff table

| Row | Value | Tag | Source |
|---|---|---|---|
| H1 drill bevel | 96 T, module 3.5, pitch dia 336.00, OD 337.15 (T12a-3 basis; Gleason 336.64), pitch cone 80.538 deg, face 30, back cone distance 1021.90, teeth down; mounting face z_F 0.00 on the cap aft face, flange back face z_F 12.00, pitch apex z_F -32.00 | DECLARED (Z, m, b); DERIVED | Loftsman r6 s2, s3 |
| H2 iris bevel | same set mirrored, teeth up; underside on the race z_F 15.91, pitch apex z_F +59.91, OD 337.15; iris flange disc OD 252, z_F 23.91 to 31.91 | DERIVED | Loftsman r6 s2, s3; fit r6 H6 |
| H3 pinions (6) | 16 T, module 3.5, pitch dia 56.00, OD 65.99, pitch cone 9.462 deg, ratio 6; shafts horizontal, radial, pointing inward, at z_F -32.00 (drill, below its bevel) and z_F +59.91 (iris, above its bevel); toe r 137.72 (19.72 clear of the cap) | DECLARED; DERIVED | Loftsman r6 s2 |
| H4 layout | NEMA 23 x 3 and NEMA 17 x 3 paired at theta 90 / 210 / 330 (NEMA 23 body z_F -60.6 to -3.4, NEMA 17 body z_F 38.76 to 81.06); motor faces r 184.83 in (B), r 257.83 in (A); Tr12 jack screws at r 205, theta 30 / 150 / 270 (window r 199.58 to 209); nut housings Ø50; least clearance 10.00 (pinion heel to column or inner bushing plate) | DECLARED; DERIVED | fit r6 H4 and gate; T12a-11 |
| H5 race | ball circle Ø302, 74 x 12.7 mm balls, gap 0.117 per pitch; 90 deg V groove on the drill bevel back (45 deg contact), R 6.40 arc on the iris bevel underside (conformity 1.008); carries axial compression only (downward on the iris bevel) | DECLARED; MEASURED (groove forms); DERIVED | Loftsman r6 s4; intake s3 |
| H6 rod and iris flange | Ø8 4140, length 66.11, z_F 31.91 to -34.20; pinned in the iris flange hub (Ø3 dowel); hex 8 A/F x 15 at the bottom, axially free in an 8 A/F x 17 socket in the sun shaft (floor z_F -36.20); clear Ø12 bores in the drill flange, cap aft wall and input spider, 2.0 radial gap | DECLARED; DERIVED | Loftsman r6 s5, 5a, R8 section; fit r6 H6 |
| H7 back cap | OD 236 x length 128.5, z_F -128.5 to 0; end walls 12; axial gaps 2.2; PSRU core 100.10 +/- 0.01; sun shaft stopped both ways (1.0 washer z_F -102.30 to -101.30; PTFE 2.0 at -14.20 to -12.20 and -116.5 to -114.5), sun float shimmed to 0.05 or less | DECLARED (R8); MEASURED (core); DERIVED | R8; fit r6 H7; Topologist ruling |
| H8 flange to cap | 12 x M6 SHCS through Ø6.3 on PCD 142.01 into blind M6 in the cap wall; pilot Ø236 H7 x 4. The N42 bolt pattern carries; the N42 brim OD 162.88 and bore 97.3 do not | DECLARED; MEASURED | Loftsman r6 s6; T12a-14 |
| H9 speed | drill 30 rpm; NEMA 23 180 rpm, 4800 Hz (1/8 microstep, 48 V); no gearbox | DECLARED; DERIVED | Motor Designer, re-check r6 |
| H10 iris drive | NEMA 17 at the same step rate, direction inverted (one step clock for all six); rod torque 10.62 N m hold, 7.43 N m running; at the inner barrel x6 or x2.25 depending on the rod-to-gearbox connection (12.1b) | DERIVED | re-check r6 H10 |
| H11 drill torque | NEMA 23 driver current cap 1.24 A peak holds the drill to 10 N m at the core (holding limit); 3.15 N m left for the cutter | DERIVED | re-check r6 H11; T12a-17 |
| H12 weight path | (A): drill mesh carries the weight; pinion stub shafts in bronze bushings carry it to the ring. (B): Sean's `bearing.*` under the back cap carries it; no mesh in the chain. Iris mesh out of both. Lift stall is a fault through the iris mesh and race, 933 N; lift drivers current-capped with stall stop, homed to the top limit before each run | DERIVED | fit r6 gate; T12a-18 |
| Barrels | outer 152.40 OD / 146.05 ID aluminium, 800 tip to cap (ASSUMED); inner 139.70 / 133.35; PTFE sleeve 1/8 wall; largest core 105 clears the inner ID by 14.18 a side | DECLARED; DERIVED | R7 |
| Joints | outer barrel into a Ø152.60 H9 x 10 socket in the cap underside, bonded plus 6 x Ø4 dowels at z_F -123.5; output spider spigot Ø133.35 f7 into the inner barrel ID, bonded plus 6 x Ø4 dowels | DECLARED; DERIVED | fit r6 H7; T12a-21 |

## Weight-path configurations (Quinn picks at the gate)

| | (A) Quinn's path: pinion shafts in bushings (DN23) | (B) thrust bearing under the back cap |
|---|---|---|
| Ring underside | z_F -88, tip + 840.5 | z_F -159.5, tip + 769 |
| What carries the drill | drill mesh, Ø12 stub shafts, two bronze bushings per pinion, support box, ring lobe | `bearing.*` 152.4 x 200 x 25 on a ring seat shoulder at z_F -153.5 |
| NEMA 23 shaft load | 0 N (jaw coupling) | 36.6 N at 20 mm against 75 (ASSUMED) |
| Mesh load per pinion | 110.2 N vertical; teeth seat on both flanks; drill drops 0.139 per 0.1 mm of tooth wear | 0 vertical |
| Moving mass (steel gears / CF-PC), plus iris head | 48.43 / 39.78 kg | 46.65 / 37.99 kg |
| Sean draws | ring lobes to r 262 at 90 / 210 / 330; three support boxes (inner and outer bushing plates, motor plate, side plates); 12 flanged bronze bushings; 6 stub shafts; 6 jaw couplings; motor faces at r 257.83 | one bearing; ring with Ø200 H7 x 6 counterbore seat and Ø184 lip bore; column plates |
| Open | the mesh is the drill's axial bearing | radial location by the meshes within backlash unless the bearing takes combined load (12.1b) |

## S1, S2 and S6 values this changes

| Key / item | S1/S2 r11 | (A) | (B) |
|---|---|---|---|
| `ring.position_above_tip` | 130 | 840.5 | 769 |
| `jackscrew.pitch_radius` | 160 | 205 | 205 |
| `jackscrew.anchor_z` / `top_guide_z` | 265 / 1165 | 975.5 / 1875.5 | 904 / 1804 |
| thread start / end | 300 / 1120 | 1010.5 / 1830.5 | 939 / 1759 |
| anchor / guide bearing z | 280 / 1150 | 990.5 / 1860.5 | 919 / 1789 |
| frame upper member / rail | 1213 / 1225 | 1923.5 / 1935.5 | 1852 / 1864 |
| frame top z_S | 1285 | 1995.5 | 1924 |
| `guide.length` (rod top) | 1200 (1212) | 1910.5 (1922.5) | 1839 (1851) |
| ring z_A load-park / start / capture_end | 1089.84 / 964.84 / 314.84 | 1800.34 / 1675.34 / 1025.34 | 1728.84 / 1603.84 / 953.84 |
| highest point z_S, load/park | 1969.84 | 2041.25, 41.25 over the soft 2000 | 2041.25 |
| `ring.od`; bore | 420; 200 | lobed, to r 262 at the motor azimuths; 260 | lobed; seat Ø200 H7 over a Ø184 lip |
| `gear.*`, `pinion.*` | 60/20, m 4.17, pitch r 125 | 96/16, m 3.5, pitch r 168 | same |
| `drill.mass` | 8 | 33.69 steel gears / 25.04 CF-PC | same |
| moving mass W | 26.25 | 48.43 | 46.65 |
| F6 eye limit, axis / cutter rim | 0.49 / 0.58 m | 1.28 / 1.35 m; the NEMA 23 at theta 90 hides the axis at the 1.60 m eye (motor azimuth phase is Sean's call, S2-1) | 1.58 / 1.82 m |
| S2-5a lift motor to sector edge | 11.71 | 23.36 | 23.36 |
| S1-5a core top to the cap at capture_end | | 0.75 m core 192.34 (need 25); 0.5 m core 442.34 | same |
| `jackscrew.length` | 900 | 900 stands | 900 stands |
| `bearing.*` | collar on the tube | no role | thrust bearing under the cap |
| S6-1 gear bore on the tube | | void: the flange bolt joint replaces it | void |
| S6-3 torque loop | | adds the cap and the flange bolts | same |
| S6-4 weight chain | | as written (mesh in chain) | rewritten per H12 (B) |
| S6-5 up-thrust | | struck pending 12.1b | struck pending 12.1b |

S1-1 to S1-4 and S1-7 are unchanged (tip-based or shifted). Re-run tip force and COM with the new W.

## Open items (12.1b or Quinn)

1. Quinn: pick weight path (A) or (B).
2. Quinn: the highest point 2041.25 is 41.25 over the soft 2000.
3. Quinn: confirm the 23HS30-3004S 75 N shaft limit (StepperOnline pages returned 403; ASSUMED) and the motor models (R5).
4. 12.1b: rod to the sun shaft (iris ratio 6, input stage idles) or to the input spider (2.25).
5. 12.1b: NEMA 17 rod reaction at full current (7.43 N m) exceeds the capped NEMA 23 pull-out (6.30 N m); actuate with the drill stopped or cap the NEMA 17 current.
6. 12.1b: a core jam with the iris at its end stop puts 20.62 N m on the core; only the common alarm stop protects it.
7. 12.1b: output planet retention on the spider pins against +/-68.7 N each; NEMA 17 running load (T12a-16 PENDING); the 1000 N retirement across Design Notes, the Step 12 acceptance spec and `bearing.axial_rating_up`.

## Sign-offs

- Bevel and race senses: the Loftsman and the Topologist (`step12.1a_topologist_crossreview.md`, signed with the orchestrator ruling).
- Numeric checks: the Software Engineer (`step12.1a_check_results.md`, final sign-off): 25 rows, 23 PASS, 0 FAIL, 1 PENDING (T12a-16), 1 FLAG (T12a-17, capped to 10.0), every control fired.
