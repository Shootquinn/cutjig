## Corrections to the brief

1. **The R1 joint basis does not carry to R2.** On the inboard face the tangential load lies in the block's mounting plane, so the moment F b twists the flange joint in plane (friction and shear) and loads the block in yaw (MY). R1 pried the bolts axially at 3e8 / 4.1e8 N mm/rad (steel). A printed flange gives 1.3e7 to 1.7e7 in twist (section 2).
2. **Creep acts on bolt preload.** Body stress is near zero in both link cases (section 3). The clamp under the washers creeps and sets preload loss and slip margin.
3. **The ring path's 0.143 has no tip basis.** r1_budget.py re-run: at k_r = 0 the tip needs 0.1434 from the stabilizer path, nothing from the ring path. The ring path is bound by the jack-screw nut float: 0.0967 N/um at R 274 (section 4).
4. **Joint stiffness is filament-independent.** Joints run on E_z; CF filler drops E_z to about 0.565 E_xy, so PC-CF joints equal PETG ones. Filament changes body terms only.
5. **Test plan absent at writing.** Keys use the `printed.` prefix (section 5); the orchestrator realigns them.

## 1. Materials

Design temperature 30 C (ASSUMED, unheated shop). Creep factor = E(1000 h)/E(short-term) at 30 C, stress <= 10 % yield (ASSUMED); power law E(t) = E0 (t / 1 min)^-n.

| Property | PETG | ASA | PLA | PC Blend CF | Tag |
|---|---|---|---|---|---|
| E_xy, GPa | 1.5 | 1.6 | 2.3 | 2.6 | TDS [1][2][3]; PC-CF [4] ASSUMED (column labels not read) |
| E_z, GPa | 1.4 | 1.36 | 1.96 | 1.47 | PETG TDS [1]; others ASSUMED (0.85 E_xy; CF 0.565 [5]) |
| Z knock-down | 0.93 | 0.85 | 0.85 | 0.565 | DERIVED / ASSUMED as above |
| Yield XY / Z, MPa | 47 / 30 | 42 / 11 (interlayer) | 51 / 26 | 45 / 20 | PETG, ASA TDS; PLA XY TDS, Z ASSUMED; PC-CF ASSUMED |
| HDT, C | 68 (0.45 MPa) | 93 (0.45), 86 (1.8) | 55 | 114 (130 annealed) | TDS [1][2]; PLA ASSUMED; PC-CF Prusa blog [6] |
| Creep factor 1000 h | 0.65 | 0.70 | 0.50 | 0.80 | ASSUMED |
| Factor 1 h / 24 h / 720 h | 0.852 / 0.752 / 0.658 | 0.876 / 0.790 / 0.707 | 0.773 / 0.632 / 0.510 | 0.920 / 0.863 / 0.805 | DERIVED (power law) |
| Moisture | 0.07 % 24 h, 0.10 % 7 d | 0.16 % 24 h | low | dry before printing | TDS; ASSUMED |
| Prusa XL effort | easy, no enclosure | bed 110 C, enclosure, warps at 300 | easy | hardened nozzle, enclosure, brittle | DECLARED |

| Ref | Document | Note |
|---|---|---|
| [1] | Prusament PETG TDS, Prusa Polymers, 2020-01-24, https://cdn.shopify.com/s/files/1/1745/6181/files/PETG_TechSheet_ENG.pdf; moisture TDS v1.1 16-02-2022, https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2023/10/c34f5f47-tds_prusament-petg_n_de.pdf | values decoded from a font-substituted extraction; read the PDF table before the build |
| [2] | Prusament ASA TDS v1.1, 20-05-2024, https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2024/05/86987011-tds_prusament-asa_2024_de.pdf | |
| [3] | Prusament PLA TDS v1.1, 2022-07, https://www.matterhackers.com/r/xFvGl8 | MatterHackers copy |
| [4] | Prusament PC Blend CF TDS v2.0, 19-04-2023, https://materialpro3d.cz/user/related_files/technicky-list-4.pdf | page is an image; values from the search index |
| [5] | Bambu PAHT-CF TDS v2, https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf | 3860 / 2180 MPa |
| [6] | https://blog.prusa3d.com/pccf_51028 | |

**Recommendation: Prusament PETG.** Joint terms are equal across candidates. The body needs I >= 1.83e6 mm4 at b 300 for k_body 260 N/mm (for example a solid-equivalent 80 (t) x 43 (s)), which fits the 300 envelope. HDT is 38 C above design temperature, and it is the easiest print. PC Blend CF is the lever if the section does not fit (I >= 0.98e6). PLA is out: creep 0.50 and HDT 55 C at 30 C. ASA gains nothing indoors and warps.

**Print orientation:** each bracket lies on its side, with the tangential load and the b lever in the layer plane. The block flange prints on the bed and its bolts clamp through Z in compression. The ring foot prints vertical, so its bolts and inserts load in XY. No load puts the layers in tension.

## 2. Joint terms (PETG, short-term E x 1 h factor; band x0.5 to x1.5, ASSUMED)

| Reference geometry (ASSUMED; the Engineer's section replaces it) | Value |
|---|---|
| Block contact | 34 x 39.4 (I_min 129,048, J_c 302,343, A_c 1340) |
| Printed flange | t_f 10 |
| Bolts | 4 x M4 at 26 x 26, DIN 9021 washers |
| Preload | 986 N per bolt at 10 MPa sustained bearing |
| Friction | mu 0.3 |
| Worst bracket load | 66.7 N (100 N case / 1.5) |

| Joint | Formula | k_rot, N mm/rad | k/b^2 at b 150 / 300, N/mm | Slip or limit | Tag |
|---|---|---|---|---|---|
| J1 printed flange on one block, prying | E_z I_min / t_f | 1.54e7 | 684 / 171 | preload held | ASSUMED |
| J1 one block, in-plane twist | G_zx J_c / t_f, G = E_z / 2.7 | 1.34e7 | 594 / 148 | slips at mu n F_p r = 21.7 N m new, 14.3 N m at a month; demand 10.0 / 20.0 N m | ASSUMED / DERIVED |
| J1 two blocks end to end, twist | 2 k_twist + (G A_c / t_f) p^2 / 2, p 61.4 | 1.38e8 | 6144 / 1536 | block shear 163 / 326 N against slip 1183 N new, 779 N at a month | ASSUMED / DERIVED |
| J2 metal adapter plate on the block | steel to steel 4.1e8 (R1 value); printed joint moves to the plate pattern, k proportional to J of that pattern | 4.1e8 + pattern | | | ASSUMED |
| J3 M5 heat-set inserts, 60 x 60 ring foot | E_z I_foot / L_ins, L_ins 10 | 1.29e8 | 5724 / 1431 | preload at most pull-out / 3 = 500 N (pull-out 1500 N ASSUMED) | ASSUMED |
| J4 through-bolts with washer plates, same foot | E_z I_foot / t_f | 1.29e8 | 5724 / 1431 | preload set by washer bearing | ASSUMED |

**Finding.** At b 300 one block under a printed flange gives 148 N/mm in twist alone against a 130 N/mm per-bracket need; with the other terms in series it fails, and it slips after a month (14.3 against 20.0 N m). Two blocks give 1536 N/mm, slip margin x2.4 at a month. Bottom bracket at b about 300: two blocks (as R1) or J2. Top bracket on one block holds at a <= 150. Ring side: J4; J3 only at 500 N preload.

## 3. Sustained loads and creep (PETG)

| Case | Sustained load per bracket | Stress | Drift +24 h / +720 h | Preload loss 24 h / 720 h | Tag |
|---|---|---|---|---|---|
| Link kept (R1 3 x M8) | 0 lateral; transient 66.7 N, root moment 20.0 N m at b 300 | 0 sustained | 0 | 25 % / 34 % | DERIVED |
| Link dropped: stabilizer 3.501 + 6 blocks 1.2 + 3 brackets 1.2 kg (0.40 each ASSUMED) = 57.9 N on the brackets and a carriage tie | 19.3 N vertical, 1.16 N m at Δs 60 | 0.23 MPa at Z 5000 mm3 | 13 / 20 um vertical (k_v 500 ASSUMED) | 25 % / 34 % | DERIVED |

Drift is vertical; no coaxiality effect. Retorque at 24 h (ASSUMED practice). Link dropped: the top bracket also carries the hung weight.

## 4. Requirement re-check

r1_budget.py (12.1b loads.py at z_F -840, e_b <= 1.29) re-run 2026-12-06:

| k_r (ring path), N/um | inf | 0.300 | 0.134 | 0.050 | 0 |
|---|---|---|---|---|---|
| k_s required, N/um | 0.1342 | 0.1349 | 0.1358 | 0.1375 | 0.1434 |
| Mesh share H, N | 10.67 | 9.81 | 8.91 | 6.97 | 0 |
| Ring drift, mm | 0 | 0.033 | 0.067 | 0.140 | n/a |

A softer ring path moves load from the mesh to the rollers; the k_r = 0 bound covers it.

**Ring-path requirement (DERIVED).** Ring drift relative to the screws uses the nut float residual ring.nut_float - guide.e_align = 0.3 mm. Ring torque reacts through the brackets (K_phi = 3 k_b r_b^2 = 2 k_lat r_b^2), an equivalent lateral T r_n / (2 r_b^2) at the nut, r_b = frame_upper.radius - 30 - guide.rail_height / 2, r_n 205. k_r >= (10.67 + T r_n / (2 r_b^2)) / 0.3:

| R | T cap 10 N m | T running 3.15 N m | T cap + iris hold 10.62 N m |
|---|---|---|---|
| 274 | 0.0967 | 0.0548 | 0.1615 |
| 285 | 0.0913 | 0.0531 | 0.1506 |
| 298 | 0.0859 | 0.0514 | 0.1394 |

Per-bracket need (R1 frame terms, R 274, top_stop):

| Path, requirement | Per bracket |
|---|---|
| Stabilizer, 0.143 | 130.1 N/mm |
| Ring, 0.143 | 150.2 N/mm |
| Ring, 0.0967 | 85.6 N/mm |
| Ring, 0.1615 | 183.3 N/mm |

**Recommendation: split** (human decides). `stabilizer.stiffness_min` 0.143 gates the stabilizer path; new `stabilizer.stiffness_min_ring` (expr, 0.0967 at R 274; a `ring.` or `guide.` name would fall in T12.4-6's Sean-owned prefix set) gates the ring path, cutting the top bracket's need 43 %. If the iris rod-hold torque reacts through the ring brackets, the ring needs 0.1615 and the single key under-gates it (R14 interface). Under the split T12.4-7 reads `stabilizer.stiffness_min_ring` for the ring path (Software Engineer).

## 5. Keys (`research/quinn/cr_scratch/step12.4_systems/printed_keys.yaml`)

| Key | Value (PETG) | Status |
|---|---|---|
| printed.material | Prusament PETG | DECLARED |
| printed.orientation | load plane in XY, flange on the bed | DECLARED |
| printed.E_xy, printed.E_z | 1500, 1400 MPa | DECLARED (TDS) |
| printed.yield_xy, printed.yield_z, printed.hdt | 47, 30 MPa; 68 C | DECLARED (TDS) |
| printed.creep_factor, printed.load_duration_factor | 0.65, 0.8519 | ASSUMED, DERIVED |
| printed.k_rot_flange_oop, _flange_twist, _flange_twist_2blk, _insert, _through | 1.54e7, 1.34e7, 1.38e8, 1.29e8, 1.29e8 N mm/rad | ASSUMED |
| printed.preload_loss_day, _month | 0.248, 0.342 | ASSUMED |
| printed.design_temperature, printed.flange_thickness | 30 C, 10 mm | ASSUMED |
| printed.candidates.{pccf, asa, pla}.* | same leaves | as section 1 |
| stabilizer.stiffness_min | 0.143 N/um | DERIVED |
| stabilizer.stiffness_min_ring | expr, 0.0967 N/um | DERIVED, proposed |

Script `step12.4_systems/printed_basis.py` writes the YAML and `printed_basis.log` (last line `SENTINEL printed_basis.py done`).

## Problems

1. A single block under a printed flange at b 300 fails stiffness and slips within a month. The fix is two blocks or J2. Owner: Engineer, 3a.
2. Iris torque reaction path is open. If it runs through the ring brackets, the ring needs 0.1615. Owner: human / R14.
3. Creep factors ASSUMED, no coupon; wide band.
4. PETG moduli from a decoded extraction, PC-CF from a search index; read both PDFs before the build.

Word count (script, non-table lines, headings included): 769.
