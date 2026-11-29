# Step 12.1a gears and race, R6/R7 stack (The Loftsman, 2026-11-28)

Script `step12.1a_loftsman/bevel_race_r6.py`, output `bevel_race_r6.json`; stdout ends in `SENTINEL bevel_race_r6 done`. Numbers come from that run unless tagged otherwise. Frame: z_F = 0 at the back cap aft face, +Z aft, drill axis Z, theta CCW from +X seen from +Z. Back cap r <= 118, z_F -128 to 0 (DECLARED, brief).

## Corrections to the brief

1. **"About 316 OD" (audit).** 316 is the failure threshold. The set at that size (15/90, m 3.5, b 30, OD 316.15) leaves the pinion toe at r 127.23: 9.23 to the cap, under 10 (DERIVED, control row in section 1). The recommended set runs at OD 337.15 (T12a-3 basis).
2. **First-pass set 16/80 m 3.5.** Its pinion toe sits at r 109.80, 8.20 inside the cap OD (DERIVED). Withdrawn.
3. **Back cap 128 "DERIVED in intake".** The intake gives the 99.7 core only. 128 = 12 + 2 + 99.7 + 2 + 12 comes from the fit, with walls and gaps DECLARED there. The internal z map below inherits those DECLARED walls.
4. **"Input sun gear."** The PSRU sun shaft (`COMPOUND001`, both suns) ends at z_F -19.06, inside the input spider plate band (-26.06 to -14.30) (DERIVED, intake z + offset -100.4). The rod reaches it only through a bore in the input spider. With both rings fixed in the cap and the rod on the sun shaft, the input carrier is free and drives nothing; iris ratio cap-to-inner-barrel is the output stage alone, 6 (DERIVED). The PSRU's own power path (rod on the input spider) gives 2.25. Mechanism choice: 12.1b. Rod length moves by 4.76 (section 5).
5. **Rod length "about 148" (fit).** 65.97 (section 5).
6. **Rod torque and SF.** At i 6: 3 x 0.59 x 6 = 10.62 N m, SF 3.58 (first pass 8.85 N m, SF 4.29 at i 5) (DERIVED).
7. **H11 cap 1.49 A** was set at i 5. At i 6 the holding cap is 10 / (3 x 6 x 0.448) = 1.24 A peak (DERIVED, eta 1); the Motor Designer's dynamic cap at i 6 is 1.97 A (DERIVED there).
8. **Gearbox g (Motor Designer H9).** The drill bevel is bolted to the cap, so g = 1 by construction (DERIVED, R6/R7). The PSRU sits in the iris path only.
9. **N42 interface.** Brim OD 162.88 and bore 97.3 do not carry (section 6). The 12 x 6.3 on PCD 142.01 pattern carries.

## 1. Basis and tooth sets

Straight bevels (Zerol acceptable), 90 deg shaft, alpha 20 deg, Gleason proportions: a_G = m(0.54 + 0.46/i^2), a_P = 2m - a_G, h = 2.188m + 0.05, tapered depth (DECLARED basis, as first pass). tan Gamma = Z_g/Z_p, R = m Z_g / (2 sin Gamma), b <= min(R/3, 10m). Pinion least radial reach = toe tip: x_toe = (R - b) cos gamma - k a_P sin gamma, k = (R - b)/R. Pass: OD (T12a-3) <= 340, x_toe - 118 >= 10, motor face - gear heel tip r >= 10. Motor front face = pinion heel crown + 12 (hub 10 + gap 2, DECLARED). Gleason minimum pinion teeth at 20 deg: 13 (mate >= 30), 14 (>= 20), 15 (>= 17), 16 (DECLARED, Gleason table).

A search over m 3 to 6, Z_p 13 to 24, i 3 to 8 finds 445 passing sets, every integer ratio 3 to 8 present (DERIVED).

| Set | i | Z_p / Z_g | m | Gamma / gamma deg (atan Z_g/Z_p) | d_g / d_p (mZ) | R | b | OD_g T12a-3 / Gleason | OD_p (d_p + 2a_P cos gamma) | Pinion toe r | Toe clear to cap | Motor to rim | Zv_p, x need / have |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **REC** | **6** | 16 / 96 | 3.5 | 80.538 / 9.462 | 336 / 56 | 170.32 | 30 | 337.15 / 336.64 | 65.99 | 137.72 | **19.72** | 12.52 | 16.22, 0.05 / 0.45 |
| ALT-3 | 3 | 18 / 54 | 6.0 | 71.565 / 18.435 | 324 / 108 | 170.76 | 30 | 327.80 / 326.24 | 124.04 | 131.34 | 13.34 | 13.55 | 18.97, 0 / 0.41 |
| ALT-8 | 8 | 14 / 112 | 3.0 | 82.875 / 7.125 | 336 / 42 | 169.31 | 30 | 336.74 / 336.41 | 50.65 | 137.79 | 19.79 | 12.34 | 14.11, 0.18 / 0.45 |
| ctrl | 5 | 16 / 80 | 3.5 | 78.690 / 11.310 | 280 / 56 | 142.77 | 30 | 281.37 | 65.90 | 109.80 | -8.20 FAIL | 12.61 | first pass |
| ctrl | 6 | 15 / 90 | 3.5 | 80.538 / 9.462 | 315 / 52.5 | 159.67 | 30 | 316.15 | 62.49 | 127.23 | 9.23 FAIL | 12.52 | audit 316 |

Z, m, alpha, b DECLARED (choice); all else DERIVED. tan Gamma = Z_g/Z_p to 1e-12 on every row.

**Pick REC (16/96, m 3.5, i 6) for both pairs.** It meets the Motor Designer's request i >= 6, keeps 16 pinion teeth (no undercut margin needed), and gives the largest toe clearance at i 6. ALT-3 needs the iris flange disc and the pilot skirt pulled in to r <= 121.3 (its pinion toe is at 131.34; DERIVED); ALT-8 drops in on the REC stack.

**Iris bevel OD.** It can differ: the iris pinions sit above z_F 0, so the cap toe limit does not apply to them. Pick identical to the drill bevel: one tooth design mirrored, the race lands back-to-back in the tooth band of both rings, and equal ratios put both motor sets on one step clock.

## 2. Recommended set REC, both pairs

| Field | Drill bevel (teeth down) | Iris bevel (teeth up) | Pinion (each) | Basis |
|---|---|---|---|---|
| Teeth | 96 | 96 | 16 | DECLARED |
| Module (heel) | 3.5 | 3.5 | 3.5 | DECLARED |
| Pitch dia | 336.00 | 336.00 | 56.00 | m Z |
| Pitch angle | 80.538 | 80.538 | 9.462 | atan(Z/Z') |
| Addendum / dedendum, heel | 1.935 / 5.773 | same | 5.065 / 2.643 | Gleason |
| OD | 336.64 (337.15 T12a-3) | same | 65.99 | d + 2a cos(pitch angle) |
| Face width | 30 | 30 | 30 | <= R/3 56.8, <= 10m 35 |
| Back cone distance | 1021.90 | 1021.90 | 28.39 | r_pitch / cos(pitch angle) |
| Cone distance R | 170.32 | 170.32 | 170.32 | m Z_g / (2 sin Gamma) |
| Pitch r heel / toe | 168.00 / 138.41 | same | along own axis 168.00 / 138.41 | R sin Gamma; (R - b) sin Gamma |
| Mounting face z_F | 0.00 (flange underside on cap) | 15.91 (underside on race) | | section 3 |
| Pitch apex z_F | **-32.00** | **+59.91** | on own shaft axis | heel z -/+ d_p/2 |
| Shaft axis | Z | Z | horizontal, a = -e_r, through its gear's apex, 90 deg to Z | |
| Ratio | | | 6 motor rev per bevel rev | Z_g / Z_p |

Drill: torque at the drill = 3 i T23, drill rpm = n23 / 6; 30 rpm drill = 180 rpm NEMA 23. H11 holding cap 1.24 A peak (ALT-3 2.48, ALT-8 0.93; 10 / (3 i k_t), k_t 0.448). All DERIVED.

**Synchronous idle.** Each motor's speed measured positive about its own inward shaft axis: omega_drill.Z = +n23/i_d, omega_iris.Z = -n17/i_i (section 7). Equal bevel speeds need **n17 = -n23 x i_i / i_d**. With REC on both: equal step rate, NEMA 17 DIR inverted (DERIVED). Actuation = n17 below that value; iris differential = omega_iris - omega_drill.

## 3. Axial stack and envelopes (z_F; DERIVED from DECLARED t_f 12, back 16)

| Feature | r | z_F |
|---|---|---|
| Cap pilot skirt on flange underside (recess Ø236 H7 x 4 over cap OD) | 118 to 124 | -4 to 0 (DECLARED) |
| Drill flange underside = mounting face | 0 to 124 | 0.00 |
| Drill flange top = drill bevel back face (race lower face) | 0 to 168.3 | 12.00 |
| Drill bevel heel pitch / heel tip / heel root | 168.00 / 168.32 / | -4.00 / -5.91 / 1.70 |
| Drill bevel toe tip (lowest point) | 138.67 | -10.50 |
| Drill pinion axis = drill apex | 0 | -32.00 |
| Drill pinion envelope | x 137.72 to 168.83 along e_r | -65.00 to 1.00 |
| NEMA 23 body (57.2 sq x 76) | 180.83 to 256.83 | -60.60 to -3.40 |
| Race ball centre | 151.00 | 13.48 |
| Iris bevel underside (race upper face) | 114 to 168.3 | 15.91 |
| Iris flange ledge on iris ring / iris flange disc | 114 to 137 / 0 to 126 | 15.91 to 23.91 / 23.91 to 31.91 (DECLARED 8 + 8) |
| Iris bevel heel pitch / heel tip / toe tip | 168.00 | 31.91 / 33.82 / 38.41 |
| Iris pinion axis = iris apex | 0 | 59.91 |
| Iris pinion envelope | x 137.72 to 168.83 | 26.91 to 92.91 |
| NEMA 17 body (42.3 sq x 48) | 180.83 to 228.83 | 38.76 to 81.06 |

Clearances (DERIVED; rule max(z gap, plan gap) >= 10):

| Pair | Clearance |
|---|---|
| Drill pinion toe to back cap (z bands overlap) | **19.72** (least) |
| Drill pinion toe to pilot skirt r 124 | 13.72 |
| NEMA 23 body to back cap | 62.83 |
| NEMA 23 body to drill bevel rim (plan) | 12.52 |
| NEMA 17 body to iris bevel rim | 12.52 |
| Iris pinion to back cap (z) | 26.91 |
| Iris pinion toe to iris flange disc r 126 | 11.72 |
| Drill pinion to iris pinion (z) / NEMA 23 to NEMA 17 (z) | 25.92 / 42.16, any azimuth |

The motor bodies reach r 256.8. The screws and ring layout (Fit) clear that radius or sit between motors.

## 4. Race (between drill bevel back and iris bevel underside)

| Item | Value | Basis |
|---|---|---|
| Ball | 12.7 | DECLARED |
| Pitch circle | Ø302.00 (r 151.00) | DECLARED, inside tooth band r 138.41 to 168.00 |
| Lower groove, drill bevel back, faces +Z | 90 deg V, depth 7.50, width 15.00, apex z_F 4.50 | CD inner race form (intake, MEASURED) |
| Web, V apex to drill tooth root at r 151 | 6.22 (1.8 m) | DERIVED |
| Upper groove, iris underside, faces -Z | arc R 6.40, depth 3.92, width 11.80, centre z_F 13.43 | CD outer race form (intake, MEASURED) |
| Face gap | 3.91 (12.00 to 15.91) | DERIVED |
| Contacts | V flanks r 146.51 and 155.49 at z_F 8.99 (45 deg); arc crown z_F 19.83 (90 deg) | r_b/sqrt2 offsets |
| Conformity | arc 6.40/6.35 = 1.008; V flanks flat | DERIVED |
| Ball count | **74, full complement**, gap +0.117 per pitch, 8.68 total; n_max 74; control 75: -0.054 FAIL | 2R sin(pi/n) - 12.7 |
| Load carried | axial compression only: iris mesh thrust (24.9 N at 10.62 N m) plus iris bevel, flange and rod weight, arc face down onto V face. Radial location both ways through V and arc while loaded, play +-0.05 | DERIVED; holds with the section 5a sun joint |
| Lift-off | unrestrained; gravity and iris thrust close it. With a pinned rod-to-sun joint the sun thrust lifts the iris flange once T > W_iris / 17.05 m (section 5a); the section 5a joint removes that path. Inverted handling needs a keeper (12.1b) | DERIVED |
| Motion | turns only during actuation | R7 |

Race faces by load direction: iris bevel load -Z (mesh thrust, weight) reaches the upper arc face, balls, then the lower V face on the drill bevel back. Sun thrust -Z reaches the output spider washer and cap bottom wall; +Z reaches the input spider washer and cap aft wall. No +Z load reaches the race (DERIVED).

## 5. Rod path

| Item | z_F | Basis |
|---|---|---|
| Rod top, seated through iris flange disc (pinned) | 31.91 | DECLARED seat |
| Iris flange underside | 23.91 | |
| Drill flange, centre bore Ø12 clear, radial gap 2.0 to the Ø8 rod | 12.00 to 0.00 | DECLARED bore; gap DERIVED |
| Cap end wall | ~-12 to 0 | fit, DECLARED |
| Input spider plate (centre bore needed) | -14.30 to -26.06 | intake MEASURED + offset |
| Sun shaft top end | -19.06 | intake 81.34 + (-100.4) |
| Input sun teeth | -40.06 to -56.06 | same |
| Rod bottom, 15 hex engagement in sun shaft, axially free (5a) | -34.06 | DECLARED engagement |
| Sun shaft hex socket floor | -36.06 | DERIVED, 2 below rod bottom |
| **Rod length** | **65.97** (free span 42.97) | DERIVED |
| Alternate: rod on input spider plate top, 15 engagement | 61.21 | DERIVED |

Rod Ø8 4140 stands: T 10.62 N m at i 6, tau 105.6 MPa, SF 3.58 on 0.577 x 655 (DERIVED); control Ø4 SF 0.45 fails. ALT-8 raises T to 14.16 N m, SF 2.68.

## 5a. Output-sun helical thrust and rod-to-sun joint

The input carrier is free, so the output sun (`COMPOUND001`, Z 20, m_t 2, r 20, LH) takes all rod torque with no input-sun thrust to balance it (DERIVED).

| Item | Value | Tag |
|---|---|---|
| Ft at r 20, T 10.62 N m | 531.0 N | DERIVED |
| Fa = Ft tan beta, beta 21.2 (MEASURED) / 21.5 (DECLARED) | 206.0 / 209.2 N; 19.39 / 19.70 N per N m | DERIVED |
| Iris mesh axial, Wt tan 20 sin Gamma at r_mean 153.2 | 24.9 N; 2.34 N per N m | DERIVED |
| Sign on the sun, LH: F = -(Ft / cos beta)(cos beta e_theta + sin beta Z) | T > 0 about +Z: -Z; T < 0: +Z. Reverses with stroke | DERIVED |
| Pinned joint, T < 0 stroke | rod pushes iris flange up; lift at T > W_iris / 17.05 m (17.35 at 21.5) | DERIVED |

**Fix: rod-to-sun joint axially free.** A race keeper has no room: the rod holds r 0 to 6, the drill pinions hold r 137.72 to 168.83 below the race (DERIVED).
- Rod lower end: hex 8 A/F x 15, corners Ø9.24, turned from Ø10 4140 with the Ø8 shank above; passes the Ø12 bores at assembly. Torsion on the Ø8 inscribed circle: tau 105.6 MPa, SF 3.58 (DERIVED).
- Sun shaft: hex socket 8 A/F slip (+0.05/+0.10 DECLARED) x 17 deep, floor z_F -36.06; wall to Ø24.8, 7.78 (DERIVED). No cross pin.
- Sun thrust -Z: output sun hub bottom face z_F -101.17 → thrust washer 1.0 thick, r 7.5 to 16 → output spider plate top -102.17 → H12 chain (ii) PTFE washer → cap bottom end wall (gap 1.0 MEASURED).
- Sun thrust +Z: input sun hub top face -27.06 → bushing flange → input spider plate underside -26.06; plate top -14.30 → PTFE washer 2.0 thick, r 8 to 30 → cap aft end wall underside -12.00. Sun shaft axial float 0.30 (DERIVED); shimmed to at most 0.05 (DECLARED, orchestrator ruling on Topologist sign-off item 3: the hex joint locks by friction under torque, so the float sets the iris lift on the T < 0 stroke).
- Output planets take ±68.7 N each (DERIVED); +Z retention on the spider pins goes to 12.1b.
- The rod carries torque only; sun shaft and input carrier weight leave the race (H12 chain (iii), Engineer's file).

## 6. Flange-to-cap interface

| Item | Value | Tag |
|---|---|---|
| Bolts | 12 x M6 SHCS through Ø6.3, PCD 142.01, 0 deg + 30 deg n (N42 pattern) | DECLARED, carried |
| Cap end | 12 blind M6, 10 deep thread in the 12 end wall | DECLARED; wall depth 12.1b |
| Head clearance | heads proud on the flange top (z_F 12 to 18); 5.91 under iris flange disc | DERIVED |
| Pilot | flange recess Ø236 H7 x 4 over cap OD | DECLARED |
| N42 brim OD 162.88 | does not carry: the flange OD is the gear, 336.64 | DERIVED |
| N42 bore 97.3 | does not carry: no tube passes; centre bore is the rod path | DERIVED |

The N42 pattern lands at r 71.0 on the solid cap end wall; the blind holes stop 2 short of the wall's inner face, with the input spider plate a further 2 below. Any PCD inside r ~106 works. The 12 x 6.3 / 142.01 pattern keeps BCTJ tooling.

## 7. Senses (T12a-8 to T12a-10)

Pinion at azimuth theta, shaft axis a = -e_r, positive motor rotation omega_p = +w a (CCW seen from the motor shaft end). v = omega_p x (P - O_p).

| Member | Face normal . Z | omega . Z, +w | Mesh axial thrust . Z | Race face loaded |
|---|---|---|---|---|
| Drill pinion (below bevel) | radial | 0; omega . a = +1 | +e_r (away from apex) | |
| Drill bevel | -sin Gamma = -0.986 | **+1** | **+1** (apex below) | V face pushes balls up |
| Iris pinion (above bevel) | radial | 0; omega . a = +1 | +e_r | |
| Iris bevel | +0.986 | **-1** | **-1** (apex above) | arc face pushes balls down |

Azimuths 0, 45, 90, 210, 330 give drill +1, iris -1 at each; control (iris pinion below its bevel) gives +1 and fails. Thrust product -1: race in compression for either motor sense with the section 5a joint; a pinned rod-to-sun joint adds ±206 N (DERIVED) and breaks this on the T < 0 stroke. Ball centre half-spaces: +1.48 above the drill face, +2.43 below the iris face. Senses from the first pass stand. The drill weight rides the drill mesh (pinions push up), with the race outside that path.

## Handoff rows

- H1: drill bevel REC, mounting face z_F 0.00, back face 12.00, apex -32.00, OD 337.15.
- H2: iris bevel REC mirrored, underside 15.91, apex +59.91, OD 337.15; iris flange 23.91 to 31.91.
- H3: 16-tooth pinions m 3.5, OD 65.99, axes z_F -32.00 and +59.91, i 6; NEMA 23 face r 180.83, NEMA 17 face r 180.83.
- H5: Ø302, V/arc, 74 balls, 45/90 deg, conformity 1.008.
- H6 (rod, sun): rod 65.97, Ø8 shank, hex 8 A/F x 15 bottom, axially free in sun-shaft hex socket 8 A/F x 17, floor -36.06.
- H7 (cap thrust): washer 1.0, r 7.5 to 16, z_F -102.17 to -101.17; PTFE washer 2.0, r 8 to 30, z_F -14.30 to -12.30.

## Reply to the Topologist

- Item 2 (Loftsman half): ACCEPTED. Section 5 drill flange row: clear bore Ø12, radial gap 2.0 to the Ø8 rod (DERIVED).
- Item 3: MODIFIED. Thrust confirmed: 206.0 N at beta 21.2 (MEASURED), 209.2 N at 21.5 (DECLARED), 10.62 N m, r 20 (DERIVED); LH sign -Z for T > 0, +Z for T < 0; lift threshold W_iris / 17.05 m confirmed. Fix as proposed, with a hex 8 A/F slip joint in place of double-D, and both sun stops named (section 5a). The keeper alternative is rejected: no radial room between rod r 6 and pinion toe r 137.72 for a hook under the drill flange (DERIVED).


## Orchestrator integration, R8 (2026-11-29)

Ruling R8 (back cap 128.5, core 100.10 MEASURED from the STEP faces, offset -100.5349) moves the cap internal map. These values govern over sections 5 and 5a (DERIVED, Engineer, fit_r6.json):
- Sun top -19.06 -> -19.20; input sun hub top -27.06 -> -27.20; output sun hub bottom -101.17 -> -101.30; 1.0 washer -102.17 -> -102.30; aft PTFE washer -14.30 to -12.30 -> -14.20 to -12.20.
- Sun float 0.30 -> 0.20 before shimming; shimmed to at most 0.05 (Topologist ruling stands).
- Rod bottom -34.06 -> -34.20; hex socket floor -36.06 -> -36.20; rod length 65.97 -> 66.11; alternate (rod on input spider) 61.21 -> 61.11.
