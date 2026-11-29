# Step 12.1b materials and C1 allowable (The Loftsman, 2026-11-29)

Script `step12.1b_loftsman/materials.py` → `materials.json`, `materials.log` (`SENTINEL materials.py done`). Inputs: `bevel_race_r6.json`, `fit_r6.json`, `step12.1b_motor/kinematics.json` (actuation speeds). Loads per R12 and R14: rod 10.62 N m, spider torque 63.7 N m (DERIVED, 12.1a bounds). Scope ends at the output spider face (R14).

## Corrections to the brief

1. **Output planet "±68.7 N"** (my r6 l.149, Manager open C1, T12b-11). Net axial force on an output planet is 0 (DERIVED). Sun and ring contacts sit on opposite sides of the planet axis with the same global tangential direction, so their Ft tan β components oppose. They form a tilting couple, 69.7 x 80 = 5.58 N m per planet at 10.62 N m (DERIVED, β 21.5, K_γ 1.0). The 209 N sun thrust stands. Section 4 gives both the 68.7 N axial criterion and the couple criterion.
2. **β 21.5 "MEASURED"** (T12b-12). 21.5 is DECLARED (STEP label); measured 21.2 to 21.5 (intake l.37). Bending uses 21.2, thrust 21.5 (worst each).
3. **Race fault load** omits the iris mesh axial 24.9 N (r6 5a). F_a = 39.85 + 24.88 + 933 = 997.7 N (DERIVED).
4. **Drill mass.** Fit 33.69 / 25.04 kg already has aluminium bevels. Steel race inserts add 1.47 kg: 35.16 / 26.51 kg (DERIVED).

## 1. CF-PC planetary (T12b-12)

Lewis on Z_v = Z / cos³β, Y from Shigley Table 14-2 (ASSUMED, not on disk); internal ring at the rack value 0.485 (ASSUMED); m_n = 2 cos β; face 16 (MEASURED); K_v 1 (static). Sharing: a floating sun under three planets at 120 deg balances only at equal load, K_γ 1.0 (DERIVED); gate at K_γ 1.5 (ASSUMED, print error; AGMA 6123-B06 settles it). Input stage: free carrier, T_c1 = 0 forces T_s1 = T_r1 = 0 (DERIVED); drag only. Allowable: CF-PC 55 MPa in-layer (ASSUMED; Prusament PC Blend Carbon Fiber or 3DXTech CarbonX PC+CF datasheet settles it), gear axis on build Z, gate 27.5 MPa (SF 2 DECLARED). Cases (a) and (b) give the same 10.62 N m at the sun; spider torque 63.7, ring 53.1 N m (DERIVED).

**Worst ratio 0.952, sun, K_γ 1.5: pass** (0.634 at K_γ 1.0). Print sun and planets in one job, same settings. Contact 48.6 MPa against 70 compressive (ASSUMED), reported.

## 2. Bevel rings and pinions (T12b-13)

Lewis at the mean section, Tredgold Z_v = Z / cos δ, m_mean 3.192, b 30. Flank normal V / (2 sin α sin Γ) + W_t / (2 cos α); Lewis load x cos α (reproduces the fit's 174.8 N). Every material passes in bending. Two effects decide:
- Coaxiality: tooth runout enters T12b-7 as 2 dz / (1.5 r) x 896.5. Printed dz 0.10 (ASSUMED) costs 0.78 of the 0.79 basis (b) allowance; machined 0.02 (ASSUMED) costs 0.156 (DERIVED).
- Creep: drill weight wedges every drill tooth at 163 N per flank continuously; polymer creep becomes tooth-thickness loss at 1.39 drop per unit (fit).

Recommendation: drill flange-bevel and iris bevel 6061-T6 machined, Type III hard anodize on the teeth (cut undersize for the 25 µm build per surface); six pinions 4140 QT. Printed CF-PC bevels serve as a fit mock-up only. Steel bevels add 12.3 kg (DERIVED).

## 3. Race (T12b-14)

Hertz point contact, Hamrock-Brewe approximation (Hamrock & Dowson 1981, ASSUMED). Balls 52100 Ø12.7 G25. Arc side: crown contact, normal Q, meridional curvature 1/6.35 - 1/6.40, circumferential 0 at the torus crown. V side (correction 7): two flat 45 deg flanks, Q / (2 cos 45) each, cone circumferential curvature ±sin 45 / r. Sharing bracket: n_eff 74 (equal, ISO 76 thrust basis) and n_eff 3 (one ball per pinion azimuth; groove runout of 0.01 exceeds the 2 µm ball deflection at 13 N, DERIVED). The V side governs.

Hardened steel grooves pass both brackets: 0.581 at fault, n_eff 3. 6061 fails at equal sharing (1.20); 7075 fails at n_eff 3 (1.954); a groove in printed CF-PC fails (2.77 fault, 1.11 weight) and does not hold.

**Fix: hardened steel insert rings (52100 or O1, 58 to 62 HRC; ISO 76 4200 MPa ASSUMED, Fact-Checker), pressed and bonded, DECLARED geometry.** V insert r 141.0 to 161.0, z_F 2.5 to 12.0, r6 V unchanged; aluminium web to the drill root at r 151 drops 6.22 → 4.21. Arc insert r 143.0 to 159.0, z_F 15.91 to 22.83, R 6.40 unchanged; 6.80 aluminium to the iris root. Pitch circle, contacts, ball count and conformity unchanged. Recess floor pressure 0.05 MPa at fault (DERIVED).

## 4. C1 planet retention allowable (T12b-11)

Pair: CF-PC planet face (compression across layers) on a greased hardened steel washer. p_allow 10 MPa (ASSUMED, creep limit about 1/7 of 70 MPa compressive; datasheet creep data or a coupon settles it). PV_allow 0.05 MPa m/s (ASSUMED, PC on steel; PV coupon settles it), recorded. Planet speed relative to the spider 25 rpm in the Motor Designer "reverse" state, 0 at idle (DERIVED). Tilt: faces alone, half of each annulus bearing, p_max = M r_o / I, r_i 9.8 (bore Ø19.6, MEASURED). If the pin reacts the couple, edge force 192 N over the 29 body (DERIVED). The Engineer names the reacting member.

## 5. Geometry changes for re-signature (Loftsman with the Topologist)

1. V insert recess, drill flange-bevel back: r 141.0 to 161.0, z_F 2.5 to 12.0; root web 6.22 → 4.21.
2. Arc insert recess, iris bevel underside: r 143.0 to 159.0, z_F 15.91 to 22.83.
3. Tooth sets, race pitch circle, groove forms, contacts, ball count, envelopes and PSRU unchanged. T12a-3 to -11 re-run for the body sections only.

## Tables

| Load case | T_sun N m | Ft per planet, K_γ 1.5 | Basis |
|---|---|---|---|
| (a) rod hold, bound | 10.62 (DERIVED, 12.1a) | 265.5 N | T / r_s / 3 x K_γ, r_s 20 |
| (b) spider braking torque, bound | 63.7 / 6 = 10.62 (DERIVED) | 265.4 N | T_c / (1 + Z_r / Z_s), then as (a) |

| Member (output stage) | Z_v | Y | σ_F MPa, K_γ 1.5 | σ / 27.5 | Basis |
|---|---|---|---|---|---|
| Sun 20 | 24.68 | 0.340 | 26.17 | **0.952** | Lewis Ft / (b m_n Y), β 21.2 |
| Planet 40 | 49.36 | 0.408 | 21.82 | 0.793 | same |
| Ring 100 int | 124.2 | 0.485 | 18.35 | 0.667 | same, rack Y |
| Sun, K_γ 1.0 | | | 17.45 | 0.634 | same |
| Contact sun-planet / planet-ring | | | 48.6 / 21.7 | 0.69 of 70 | ISO 6336-2 form, Z_ε 1, reported |
| Input stage | | | 0 | | free carrier, T_c1 = 0 |
| Control (a): allowable 0.9 σ | | | | fails as required | `ctrl_psru_allow09_passes` False |
| Control (b): face 29 | | | 14.44 ≠ 26.17 | basis test fires | same Lewis, b 29 |

| Bevel case | V per pinion N | W_t N | F_n drive N | σ pinion / ring MPa | Basis |
|---|---|---|---|---|---|
| Drill W + T, steel gears | 110.2 | 21.8 | 174.9 | 5.77 / 3.57 | wedge, 10 N m / (3 x 153.2), Y 0.298 / 0.480 |
| Drill W + T, CF-PC gears | 81.9 | 21.8 | 132.9 | 4.38 / 2.72 | same |
| Iris F (933 N) + 10.62 N m | 311.0 | 23.1 | 473.2 | 15.61 / 9.68 | same |

| Bevel material | Drill pinion / ring vs Sy/2 | Iris pinion / ring vs Sy | Contact, drill / iris MPa | Drill mass kg (steel / CF-PC PSRU) | Basis |
|---|---|---|---|---|---|
| CF-PC (Sy 55) | 0.210 / 0.130 | 0.284 / 0.176 | 22.3 / 36.8 | 31.69 / 23.04 (with inserts) | ratio = σ / allowable; Hertz line contact, Tredgold radii |
| 6061-T6 ring, 4140 pinion (REC) | 0.018 pinion / 0.026 ring | 0.024 / 0.035 | 111.7 / 183.8 vs 276 | **35.16 / 26.51** | same; fit volumes x ρ, plus inserts 1.47 |
| Steel 4140 | 0.018 / 0.011 | 0.024 / 0.015 | 157.6 / 259.3 | 46.01 / 37.36 (no inserts) | same |
| Tooth runout term, printed / machined | | | | 0.78 / 0.156 mm | 2 dz / (1.5 x 153.2) x 896.5 |

| Race case (F_a N) | Groove | n_eff | Q per ball N | p0 arc / V inner MPa | Limit MPa | Ratio V | Basis |
|---|---|---|---|---|---|---|---|
| Weight 64.7 | 52100 | 74 / 3 | 0.87 / 21.6 | 115 / 337; 336 / 981 | 2100 | 0.160 / 0.467 | ISO 76 / 2, Hamrock-Brewe |
| Fault 997.7 | 52100 | 74 | 13.48 | 287 / 838 | 4200 | 0.200 | ISO 76 static |
| Fault 997.7 | 52100 | 3 | 332.6 | 835 / 2441 | 4200 | **0.581** | same |
| Fault | 6061-T6 | 74 | 13.48 | 181 / 530 | 442 | 1.20 FAIL | p0 = 1.6 Sy (Johnson) |
| Fault | 7075-T6 | 74 / 3 | | 185 / 540; 538 / 1572 | 805 | 0.671 / 1.954 | same |
| Weight / fault | CF-PC | 74 | 0.87 / 13.48 | 13 / 39; 33 / 97 | 35 | 1.11 / 2.77 FAIL | compressive 70 / 2 |
| Arc contact half-length at fault, n_eff 3 | 52100 | | | 2.07 | 5.90 groove half-width | inside | Hamrock-Brewe major axis |

| C1 item | Value | Basis |
|---|---|---|
| p_allow / PV_allow | 10 MPa / 0.05 MPa m/s | ASSUMED, CF-PC on greased hardened steel |
| Axial criterion, 68.7 N | A_min 6.87 mm² | F / p_allow |
| Couple, K_γ 1.0 / 1.5 | 5.58 / 8.37 N m | Fa x d_p, Fa = Ft tan 21.5 |
| Face r_o minimum for p, r_i 9.8 | 11.49 (A 113.0 mm²) / 12.22 (A 167.4 mm²) | M r_o / I ≤ 10 |
| PV at r_o 15 / 20 / 29.4 (hub) | 0.101 / 0.049 / 0.022 | p_max x ω r_o, 25 rpm, recorded |
| Pin edge force if the pin reacts | 192 N | M / 29 |
| Control: A = 0.99 x F / p_allow | fails as required | `ctrl_c1_099_passes` False |

Word count (prose, tables excluded; script count of non-table lines): 927
