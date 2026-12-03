## Corrections to the brief

1. Even with rigid joints, the struts alone (33.13 N/um) leave the rest of the chain needing 70.1 N/um or more (DERIVED). The filed pinned joints take the hexapod below 22.5 N/um before any ring or stabilizer flex is counted (section 2). The joint change that restores it (option A) adds 3.632 kg to W. The W-dependent ruled numbers move again (section 4).
2. The joint compliances below come from textbook formulas with ASSUMED dimensions. They are estimates for the gate, not measurements. A Step 4 strut-and-joint load-deflection test remains the certifier (R1d item 6).

## 1. Method

The hexapod lateral stiffness is taken at the stabilizer by the same geometry S6-12 uses: K = 3 k_strut (h / L)^2, with h 204.756 and L 750.473 mm (overlay, DERIVED), so (h / L)^2 = 0.07444. In the filed expression k_strut is E A / L. Here k_strut is the series stiffness of the tube and two joint ends:

1 / k_strut = L / (E A) + 2 C_end.

C_end is the sum of the terms in section 2. E is 2.0e5 and G is 7.7e4 N/mm2 (steel, ASSUMED).

Sources:
- Tube, tab, cheek and block terms: L / (E A) in tension or compression.
- Weld term: shear t / (G A).
- Pinned fastener: H. Huth, ASTM STP 927 (1986), fastener flexibility, bolted metallic joints, double shear (n = 2, a = 2/3, b = 3.0):
  C = ((t1 + t2) / (2 d))^a · (b / n) · [1/(t1 E) + 1/(n t2 E) + 1/(2 t1 E) + 1/(2 n t2 E)].
  t1 is the tab and t2 each clevis cheek.
- Friction-grip (preloaded) joint: no bearing term while it does not slip; shear lag 3.0e-7 mm/N (ASSUMED).
- Block-to-ring interface, preloaded: 1.0e-7 mm/N (ASSUMED).

Script and log: D:\Unleashed Robotics\_scratch\cutjig\open2\r1j_des\ (stiff.py, stiff.log, w.py, w.log). TMP held 2 entries before and after (MEASURED).

## 2. Values per joint end and the hexapod

All values are DERIVED from the formulas in section 1 on ASSUMED dimensions (stiff.log).

| Term (per end) | V0 filed: tab 8, cheeks 8, D12 pin | V3: tab 12 × 40, cheeks 10, M16 10.9 friction-grip |
|---|---|---|
| tab outside, 20 long | 4.167e-7 mm/N (8 × 30) | 2.083e-7 (12 × 40) |
| tab inside the slotted tube, 20 effective | 3.102e-7 (8 × 40.3) | 2.068e-7 (12 × 40.3) |
| welds 4 × 40, throat 3, shear | 8.12e-8 | 8.12e-8 |
| pin, Huth, double shear | 1.610e-6 (621 N/um) | — |
| friction-grip shear lag | — | 3.0e-7 (ASSUMED) |
| clevis cheeks, 2 × t × 40, 20 long | 1.563e-7 | 1.250e-7 |
| node block 30 × 40 × 20, compression | 8.33e-8 | 8.33e-8 |
| block-to-ring interface, preloaded | 1.0e-7 (ASSUMED) | 1.0e-7 (ASSUMED) |
| C_end | 2.757e-6 (363 N/um) | 1.105e-6 (905 N/um) |

The tube 48.3 × 4 has A 556.69 mm2, giving L / (E A) = 6.740e-6 mm/N (148.4 N/um).

| Case | k_strut | Hexapod K | Against 22.5 | Rest of chain must be |
|---|---|---|---|---|
| struts only (S6-12 as filed) | 148.4 | 33.13 | passes | 70.1 or more |
| V0 filed, pinned D12 | 81.6 | **18.22** | **fails** | no value restores it |
| V1 pinned, tab 12, cheeks 10, D16 | 92.4 | 20.63 | fails | — |
| V2 friction-grip M12, tab 8, cheeks 8 | 103.8 | 23.18 | passes | 771.2 or more |
| V3 friction-grip M16, tab 12 × 40, cheeks 10 | 111.7 | **24.95** | passes | **228.9 or more** |
| V3 on a 48.3 × 5 tube | 129.4 | 28.90 | passes | 101.6 or more |

Units are N/um throughout. The pin bearing term is 58 % of the filed C_end, so the pinned joints are where the stiffness goes. A larger pin or a thicker tab does not restore 22.5 (V1). A preloaded joint does (V2, V3).

V3 slip check (DERIVED):
- M16 10.9 preloaded to 0.7 × proof (94.1 kN) slips at 37.6 kN over two faces at mu 0.2 (ASSUMED).
- Strut force bound at the 100 N lateral tip load: about 244 N (ASSUMED distribution), plus 7 N of stabilizer weight per strut. The joint does not slip.

## 3. Joint change filed (option A, V3)

| Key | Value | Unit | Status |
|---|---|---|---|
| hanger.end_fitting | tab 12 × 40, 40 into a slotted tube end, fillet-welded 4 × 40 (throat 3); 2 mm seal cap; M16 10.9 friction-grip bolt, preloaded, in a D17 hole | - | ASSUMED |
| hanger.joint_bolt | M16 10.9, preload 94.1 kN (0.7 proof), double shear, mu 0.2 | - | ASSUMED |
| hanger.clevis_cheek_t | 10 (was 8), two per joint, at the bottom node blocks and the top-node blocks | mm | ASSUMED |
| hanger.node_pin_d | retired (D12 pin replaced by the M16 bolt) | - | - |
| hanger.end_fitting_mass | 5.546 = 2.514 + 12 × (0.0953 tab + 0.1571 bolt set − pin) | kg | DERIVED |
| clevis cheeks | +0.60 for 12 joints: +0.30 into stabilizer.mass (bottom), +0.30 into hanger.top_node_mass (top) | kg | DERIVED |
| hanger.stiffness_joints (new) | 905 per end | N/um | DERIVED |
| hanger.stiffness_lateral (new) | 24.95 = 3 k_strut (h/L)^2, k_strut 111.7 | N/um | DERIVED |

ΔW is +3.632 kg (stiff.log, DERIVED). The tube OD stays 48.3, so the plan clearances of R1d (carriers 5.28, lift motors 11.35, pads 18.26) do not change. The bolt heads and nuts sit on the clevis cheeks at the nodes; the drawing pass re-measures them.

The S6-12 gate changes to: hanger.stiffness_lateral at least stabilizer.stiffness_min. The 228.9 N/um requirement on the rest of the chain is reported as open, owner Quinn.

## 4. W effect (w.log, DERIVED)

| Quantity | R1d, ruled at addendum 3 (j) | A: V3, 48.3 × 4 | B: V3, 48.3 × 5 |
|---|---|---|---|
| W | 78.8775 kg, 773.79 N | 82.5095 kg, 809.42 N | 86.8745 kg, 852.24 N |
| N5 | 2002.10 N | 2037.73 N | 2080.55 N |
| race rating | 0.965 | **0.986** | **1.011, over** |
| rapid threshold | 0.4643 N m | 0.4857 N m | 0.5114 N m |
| capture torque, mu 0.20 | 0.5255 (87.6 %) | 0.5469 (91.1 %) | 0.5726 (95.4 %) |
| retract torque, mu 0.15 / 0.20 | 0.5245 / 0.6443 | 0.5419 / 0.6657 | 0.5628 / 0.6914 |
| retract mu limit at 0.6 N m | 0.1816 | 0.1735 | 0.1645 |
| uplift 3F − W, mu 0.15 / 0.20 | 454.53 / 226.19 N | 418.90 / 190.56 N | 376.08 / 147.74 N |
| S3-2 static / lateral margin | 12.31 / 5.96 | 11.77 / 5.83 | 11.18 / 5.68 |

The race rating at option A leaves 1.4 % headroom; option B exceeds the rating. The foot bolts, pad bearing and pin stresses scale with N5 (2037.73 / 1974.62 = 1.032 for A).

## 5. What stays Quinn's (batch to Quinn)

Under option A, these must total 228.9 N/um or more in series:
1. Stabilizer-ring flex (6061-T6, 20 thick, r 100 to 165, three full-depth roller pockets) under the three bottom-node loads.
2. Roller radial stiffness: KRE32 cam follower, eccentric M12 stud cantilevered from the carrier, and roller-to-barrel contact (the basis of his 22.5 N/um roller-to-ring figure).
3. Roller carrier (chevron, D5 shoulder screws from below, R1d item 3) bending between the stud and the ring.
4. Lobed ring and lobe flex at the top nodes (top-node blocks bolted through the lobe), and the ring's own support on the carriages.
5. Whether stabilizer.stiffness_min 22.5 N/um already includes items 1 to 4, or applies to the hanger alone.

## Items for Sean

1. Strut joints. The filed pinned joints give 18.22 N/um, against 22.5.
   - A (Rec.): V3 friction-grip M16 joints on 48.3 × 4. 24.95 N/um; Quinn's side needs 228.9 N/um or more; W 82.51 kg, race 0.986.
   - B: V3 on 48.3 × 5. 28.90 N/um, Quinn's side 101.6 N/um, but W 86.87 kg puts the race at 1.011, over its rating.
   - C: keep the pins and send the 18.22 to Quinn against his 22.5.
2. Under option A, restate the ruled W numbers at 82.51 kg for STOP M2-R: N5 2037.73 N, race 0.986, rapid threshold 0.486 N m, retract mu limit 0.174, band 0.542 to 0.6 N m.
3. The section 5 list goes to Quinn in the batch, with item 5 as the question.
4. The Step 4 strut-and-joint test stays the certifier for 905 N/um per end.

## Gameplan lines to change

none
