# Step 12.1a gears and race (The Loftsman, 2026-11-28)

Script `step12.1a_loftsman/bevel_race.py`, output `bevel_race.json`; stdout ends in its SENTINEL line. Numbers below come from that script unless tagged DECLARED.

## Corrections to the brief

1. **Single case (R1).** Case (b), 340 OD with the screws moved, is dropped. Both bevels sit in the screw z band, above the nut-housing band, so tip r <= 144 applies (section 4). The 125 limit does not bind.
2. **Up-thrust (R2, R2a).** The cut up-thrust question and the 1000 N load are retired. Section 6 carries the two axial loads R2a names: drill weight and lift stall. The lift-stall chain is the old up-thrust chain under a new name: the ring pushes the drill down through the iris pinions, iris mesh and race.
3. **"V-groove race" (DN24, Detail 12.1 item 4).** One V only (intake correction 5). The layout uses the 90 deg V on the drill bevel back and the R 6.40 arc on the iris bevel underside (R3).
4. **"45 deg contact" (R3).** That applies to the V flanks only. In the axial layout the arc contact is at 90 deg (pure axial). Each ball has three contact points: two at 45 deg and one at 90 deg.
5. **T12a-3 OD formula.** OD = m Z_g + 2 m cos(Gamma) assumes equal addenda. A 16-tooth pinion at 20 deg has virtual teeth 16.32 against the undercut limit 17.10 (DERIVED). The recommended set uses Gleason long-addendum proportions, which make the gear OD 280.77 (DERIVED). The T12a-3 value 281.37 is the larger of the two, so T12a-3 runs on 281.37 as an upper bound.
6. **Flange datum.** The intake gives the N42 frame with no datum and no orientation in the drill. DECLARED here: N42 +Z = global +Z (brim up, toward the drill top), and z_F = 0 at the N42 brim top face (N42 z 27.686). Quinn confirms at the gate.
7. **S2 r11 gear and pinion keys** (`gear.*` 60/20, m 4.1667, `pinion.r_heel` 125, `pinion.motor_r_in` 142) are superseded for S6 by the sets below. The pinion heel crown now sits at r 140.99, so the motor flange moves outboard of 142 (Engineer, H4).

## 1. Basis

- Straight bevels (Zerol acceptable), 90 deg shaft angle, pressure angle 20 deg (DECLARED).
- Gleason straight-bevel proportions:
  - gear addendum a_G = m (0.54 + 0.46 / i^2)
  - pinion addendum a_P = 2m - a_G
  - whole depth 2.188 m + 0.05
- Tapered depth, with addendum and dedendum scaled by (R - x)/R toward the toe.
- Pitch cone: tan(Gamma) = Z_g / Z_p. Cone distance R = m Z_g / (2 sin Gamma).
- Face width b <= min(R/3, 10 m).
- Straight or Zerol teeth: thrust direction is set by the apex side alone (section 5).
- **Both pairs use the identical tooth set.** The iris bevel is the drill bevel mirrored about the race mid-plane. With equal ratios, the NEMA 17s and NEMA 23s run at one step rate on a common clock, with the NEMA 17 sense reversed (section 5).

## 2. Tooth sets

Recommended set: R1. Alternates for the Motor Designer: A3 and A8, which close the 3-to-8 span; A4 and A6 are extra rows. All values are DERIVED except Z, m and alpha, which are DECLARED as the choice.

| Set | i | Z_p / Z_g | m | alpha | Gamma / gamma (deg) | d_g / d_p | R | b | OD_g (T12a-3 basis) | OD_g Gleason | tip r (T12a-3) | margin to 144 | OD_p | Zv_p (limit) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **R1** | 5.000 | 16 / 80 | 3.5 | 20 | 78.690 / 11.310 | 280 / 56 | 142.77 | 30 | 281.37 | 280.77 | 140.69 | 3.31 | 65.90 | 16.32 (17.10; Gleason x 0.44 > 0.05 needed) |
| A3 | 3.000 | 18 / 54 | 5.0 | 20 | 71.565 / 18.435 | 270 / 90 | 142.30 | 30 | 273.16 | 271.87 | 136.58 | 7.42 | 103.37 | 18.97 (17.10) |
| A8 | 8.000 | 14 / 112 | 2.5 | 25 | 82.875 / 7.125 | 280 / 35 | 141.09 | 25 | 280.62 | 280.34 | 140.31 | 3.69 | 42.21 | 14.11 (11.20) |
| A4 | 4.000 | 20 / 80 | 3.5 | 20 | 75.964 / 14.036 | 280 / 70 | 144.31 | 30 | 281.70 | 280.97 | 140.85 | 3.15 | 79.72 | 20.62 (17.10) |
| A6 | 6.000 | 15 / 90 | 3.0 | 20 | 80.538 / 9.462 | 270 / 45 | 136.86 | 30 | 270.99 | 270.55 | 135.49 | 8.51 | 53.57 | 15.21 (17.10; Gleason x 0.45 > 0.11 needed) |

tan(Gamma) = Z_g / Z_p to 1e-12 for every set; the swapped-angle control fails.

Recommended set R1 in detail. It applies to both pairs.

| Field | Gear (drill or iris) | Pinion (drill or iris) | Basis |
|---|---|---|---|
| Teeth | 80 | 16 | DECLARED choice |
| Module (heel) | 3.5 | 3.5 | DECLARED |
| Pitch dia | 280.00 | 56.00 | m Z |
| Pitch angle | 78.690 deg | 11.310 deg | atan(Z/Z') |
| Addendum / dedendum (heel) | 1.954 / 5.754 | 5.046 / 2.662 | Gleason |
| OD | 280.77 (281.37 T12a-3) | 65.90 | d + 2a cos(pitch angle) |
| Face width | 30 | 30 | <= R/3 47.6, <= 10m 35 |
| Back cone distance | 713.86 | 28.55 | r / cos(pitch angle) |
| Virtual teeth | 407.9 | 16.32 | Z / cos(pitch angle) |
| Pitch r, heel / toe | 140.00 / 110.58 | (radial position along the pinion axis) 140.00 / 110.58 | R sin Gamma; (R - b) sin Gamma |
| Pinion heel crown, along its axis | | r 140.99 | R cos gamma + a_P sin gamma |
| Ratio to motor | | 5.000 motor rev per bevel rev | Z_g / Z_p |
| Shaft axis | Z (drill axis) | horizontal, radial, a = -e_r (pointing at the drill axis), through the apex | 90 deg shaft angle |

With gearbox ratio g, drill torque = 3 x 5 x g x T23 and drill rpm = n23 / (5 g). The Motor Designer sets the numbers (R4 cap).

## 3. Stack, z_F frame (r, z in mm; DERIVED)

| Feature | r | z_F |
|---|---|---|
| Drill pinion axis = drill pitch apex | 0 (on Z) | -42.00 |
| Drill pinion envelope | 110.6 to 141.0 along e_r | -74.95 to -9.05 |
| Drill bevel heel pitch (gear) = pinion heel pitch | 140.00 | -14.00 (gap 0.000, T12a-6) |
| Drill bevel heel tip / toe tip | 140.38 / 110.89 | -15.92 / -21.40 |
| Drill bevel heel root / toe root | 138.87 / 109.69 | -8.36 / -15.43 |
| **Drill bevel back face = race face (mounting face, the brim top plane extended)** | web from brim r 81.44 out to 141 | **0.00** |
| N42 brim underside (drill mounting face, 12 x 6.3 on PCD 142.01, bore 97.3 kept) | 61.65 to 80.94 | -6.35 |
| V groove apex / ball centre | 125.00 | -7.50 / +1.48 |
| **Iris bevel underside = race face** | 125 +- 5.9 groove | **+3.91** |
| Iris bevel heel pitch / heel tip / toe tip | 140.00 / 140.38 / 110.89 | 17.91 / 19.83 / 25.31 |
| Iris pinion axis = iris pitch apex | 0 (on Z) | +45.91 |
| Iris pinion envelope | 110.6 to 141.0 along e_r | 12.96 to 78.86 |

- **Apexes.** The drill apex is at (0, 0, -42.00) and the iris apex at (0, 0, +45.91), both on the drill axis. The drill pinion is below its bevel; the iris pinion is above its bevel.
- **V apex to drill bevel root at r 125:** 4.46 (1.3 m); the back face sits 14.0 above the heel pitch for this (12.0 left 2.5).
- **Tie to S2 r11.** If `pinion.axis_above_ring_top` 52 is kept:
  - ring top is at z_F -94;
  - the nut housings span z_F -115 to -85;
  - the lowest bevel point (-21.40) is 63.6 above the housings. Both bevels are therefore in the screw band only, and the T12a-4 limit is r <= 144.
- **Iris bevel bore.** It must clear the brim bolt heads at r 71 +- ~5 (z_F 0 to about +6). Recommended inner radius >= 86 (10 mm g_min, DECLARED head size). The iris flange (H6) attaches inside the toe, at r < 105.

## 4. Race (DERIVED unless tagged)

| Item | Value | Basis |
|---|---|---|
| Ball | 12.7 | DECLARED |
| Pitch circle | Ø250.00 (r 125.00), mid face | DECLARED choice, inside the toe-to-heel band 110.6 to 140.0 |
| Lower groove, drill bevel back, faces +Z | 90 deg V, depth 7.50, width 15.00 at face | CD inner race form (intake, MEASURED 90 deg) |
| Upper groove, iris underside, faces -Z | arc R 6.40, depth 3.92, width 11.80 at face, centre z_F 1.43 | CD outer race form (intake, MEASURED) |
| Face gap | 3.91 | ball centre +1.48; faces at 0 and 3.91 |
| Contacts | V flanks at r 120.51 and 129.49, z_F -3.01 (45 deg); arc crown z_F 7.83 (90 deg) | r_b / sqrt 2 offsets |
| Conformity | arc 6.40 / 6.35 = 1.008; V flank flat | |
| Edge clearance | ball half-width at the iris face 5.867 against groove 5.900; at the drill face 6.175 against 7.50 | |
| Ball count | **61, full complement**: 2R sin(pi/n) - 12.7 = +0.170 per pitch, 10.35 total. Control n = 62: -0.038 (fails) | chord form |
| Radial play, iris to drill | +-0.05, self-centring under axial load | arc - ball radius |
| Load directions | axial: compression only (iris bevel pressed toward drill bevel). Radial: both ways, through the V and arc walls, while axial load is present (V 1:1, arc edge 67 deg) | form |
| Lift-off | none restrained. Gravity and both mesh thrusts close the race (section 5). Handling with the drill inverted needs a light keeper with axial gap (12.1b) | |
| Assembly | balls drop into the upward V; the iris bevel lowers on top; no split race | |
| Motion | the race turns only during iris differential motion. Both bevels turn together while the iris holds, so the race is near static | DN24 |

## 5. Senses (T12a-8 to T12a-10; for the Topologist)

Pinion at azimuth theta. Shaft axis a = -e_r. Positive motor rotation is omega_p = +w a, which is counter-clockwise seen from the shaft end. P is the pitch contact point.

| Member | Face normal . Z | omega . Z for +w | Mesh axial thrust . Z | Race face loaded |
|---|---|---|---|---|
| Drill pinion | (radial) | 0; omega . a = +1 | outward, +e_r (away from its apex) | |
| Drill bevel | (cos Gamma, -sin Gamma) . Z = -0.981 < 0 | **+1**. Contact on top of the pinion: v = w(-e_r) x (r_p Z) = +w r_p e_theta | **+1** (apex below, thrust toward the back) | V face, from below |
| Iris pinion | (radial) | 0; omega . a = +1 | outward, +e_r | |
| Iris bevel | (cos Gamma, +sin Gamma) . Z = +0.981 > 0 | **-1**. Contact under the pinion: v = -w r_p e_theta | **-1** (apex above) | arc face, from above |

- Azimuths 90, 210, 330, 0, 45: drill +1, iris -1 at every one.
- Control: an iris pinion placed below its bevel gives +1, so the sign table fails.
- Thrust product drill x iris = -1: the race is compressed for either drive sense (straight or Zerol teeth).
- Half-spaces:
  - ball centre to the drill face: (c - z_B) . (+Z) = +1.48 > 0;
  - ball centre to the iris face: (c - z_I) . (-Z) = +2.43 > 0;
  - n_B . n_I = -1, so the grooves face each other.
- **The R3 sense finding is confirmed.** With the same motor sense, the bevels turn opposite ways. The iris holds when the NEMA 17s run at the NEMA 23 step rate with the sense reversed (equal ratio 5). Differential iris motion = (omega_iris - omega_drill).

## 6. Axial loads through the meshes (R2a; for H12 and 12.1b)

The drill bevel rests on its pinions; the pinions can only push it up.

**Drill weight.** It runs flange, drill bevel, drill mesh, drill pinions, ring. Pinion mesh in the chain: yes.
- With W = 78.5 N (`drill.mass` 8 kg, ASSUMED, overlay), each pinion takes 26.2 N.
- Seated two-flank in the backlash, the flank normal is (W/3) / (2 sin alpha sin Gamma) = 39.0 N.
- Held single-flank, it would need 73.3 N tangential (2.05 N m per pinion).

**Lift stall.** The ring is driven down onto a stopped drill (F_stall 1029.54 N, S3 r9 `f_stall`, mu 0.15, DERIVED there). The drill pinions move away from the drill bevel. The force runs ring, iris pinions, iris mesh, iris bevel, race, drill bevel, flange, drill.
- Pinion mesh in the chain: yes (iris). The race is in the chain, in compression.
- Each iris pinion takes 343.2 N separating force, with a wedge flank normal of 511.6 N. Held single-flank it would need 961.6 N tangential (26.9 N m per NEMA 17), which the motors cannot hold. The iris mesh wedges in two-flank contact after the iris bevel turns through its backlash. That is iris motion under stall.
- Race: 16.9 N per ball uniform (61 balls), 51.5 N per ball if 20 balls carry the load.
- The 343 N radial load on each NEMA 17 shaft is above front-bearing class for that frame (Motor Designer to state the catalog figure). It needs an outboard pinion bushing, a stall path off the iris mesh (`bearing.*` hold-down, S6-5), or a lower lift current cap. 12.1b decides.

Handoff rows:
- H1, H2: set R1, faces at z_F 0.00 and +3.91.
- H3: 16-tooth pinions, OD 65.90, axes at z_F -42.00 and +45.91.
- H5: Ø250 pitch circle, V/arc grooves, 61 balls, 45/90 deg contacts.
