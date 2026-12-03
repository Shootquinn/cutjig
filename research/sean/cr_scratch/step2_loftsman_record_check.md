## Corrections to the brief

Tags: MEASURED (read from the named record), DERIVED (my arithmetic from first principles; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p4l\hand.py`, log hand.log), DECLARED, ASSUMED.

1. None to the brief.
2. Constants: g 9.81; lambda = atan(3 / (pi 12.5)); eta = tan lambda / tan(lambda + atan(mu / cos 15)) = 0.32582 / 0.26525 (DERIVED); F_stall = 2 pi T eta / lead; P_cr = pi^2 E I / (0.7 x 870)^2 with E 200000, I = pi 10.5^4 / 64; strut mass = 6 pi (OD - t) t L 7.85e-6, L 750.473 (s6 keys_read, MEASURED); W0 71.3252 kg (s1_mass_report_r14 load.W_kg, MEASURED).
3. Temp: `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 1 entry before and 1 after my one Python run (MEASURED). No `check_sketch.py` run.

## 1 Section 2 cited values against the records

Read from docs/sketches s1_checks_r14, s2_checks_r14, s3_checks_r12, s4_checks_r6, s6_checks_r5, s1_mass_report_r14 (MEASURED). Rows already hand-checked in P2L / P2L-R are marked "P2L".

| Cited value | Record | Hand | Result |
|---|---|---|---|
| Tr14 lead 3, d3 10.5, block 42, SF 3, F_bind 300, T 0.6, cap 0.45, core 10.4, nut 0.05, overtravel 5.0, pad theta 176, strut OD 42.4, hanger 17.057, pad count 1 | keys_read values match | strut mass 17.057 from the tube formula | agree |
| S3-2 6.245; margins 13.62 / 11.88 / 9.53 / 6.24 / 10.34; P_cr 3175.6; rigid 7077.9 | match | 3175.6 / 508.52 = 6.2448; P2L | agree |
| f_stall, wob_max, kept_axial, stall-up band, lift_torque, lift_pullout, backdrive | match | P2L section 1 | agree |
| L_min 885.00, drawn bar 911.00 | match | 885.00 + 4.55 = 889.55 | agree; see NOTE 2 |
| n_crit fixed-pinned 2577 rpm, 5.15 x | match | 2577 / 500 = 5.154 (P2L 2578) | agree |
| screw_share 233.23, 508.52; tension segment 40.84 | match | 699.70 / 3 = 233.23 | agree |
| S6-8 0.2632 against 0.30 | checks[S6-8].measured 0.2632, threshold 0.3 | quoted | agree |
| s6_W 71.325 kg, 699.70 N, 233.23 | match | | agree |
| s6_race_fault 1583.10 / 1354.76, 527.70 / 451.59, ring-side 36.17 | match | 71.3252 - 35.16 = 36.165; P2L section 4 | agree |
| s6_pinion_forces 114.97, 527.70, 87.95, 1066.4 / 8.89, 538.7, 232.3 / 117.4 | match | P2L section 5 | agree |
| s6_hanger_stiffness 28.72, 13, 17.057 | match | P2L section 7 | agree |
| s6_coax_a 0.0498 / 0.047 | match | quoted (DECLARED Quinn) | agree |
| s6_iris_torque 0.590 against 0.556, 6 percent | match | 10.62 / 18 = 0.5900; 10.0 / 18 = 0.5556; 1 - 10 / 10.62 = 5.8 percent | agree |
| s6_spin; s6_clearances 14.43, 46.62, 10.00, 14.30 | match | quoted | agree |
| Tip force at COM 364 to 582, frame top 221 to 243 | mass report 364.19 / 582.36, 220.64 / 242.82 | P2L section 6 | agree |
| Jig mass 170.77 / 155.17; W 71.33 | 170.7747 / 155.1747; 71.3252 | | agree |
| Footprint 644 x 608; metal_stop "rated 1000 N"; stroke 775 | match | | agree |
| Extents above plate x -310.09 to 310.00, y -310.00 to 333.83 | match | | agree |
| Annulus 12.21 MPa; S4 kept_axial 1928.02 / 1699.68 | match | 1928.02 / (pi (50.5^2 - 50^2) = 157.865 mm2) = 12.213 | agree |

## 2 Section 3 derived values (new at W 74.22)

| Record value | Mine (DERIVED) | Inputs | Result |
|---|---|---|---|
| DV-2 strut mass 19.677, +2.621 | 19.6775, +2.6207 | 48.3 x 4, L 750.473 | agree |
| DV-1 W 74.22 (74.2159), 728.06 N, 242.69 per screw | 74.2159, 728.058, 242.686 | 71.3252 + 2.6207 + 0.270 | agree |
| DV-4 1956.38 / 1728.04; 1649.30 / 1478.05 | 1956.37 / 1728.04; 1649.29 / 1478.04 | F_stall from T and eta | agree (0.01 N from the rounded F_stall totals) |
| DV-5 race 1611.46 / 1383.12; ring-side 39.06 | 1611.45 / 1383.12; 39.056 | F_stall total + (W - 35.16) g | agree |
| DV-5 0.938 / 0.805 (load ratio); 0.682 / 0.648 (F^(1/3)) | 0.9384 / 0.8054; 0.6817 / 0.6478 | ratio over 997.7, x 0.581 | agree |
| DV-6 inner 1085.5, 9.05 MPa; outer 548.3; thrust 89.53; stub 97.0 | 1085.6, 9.05; 548.4; 89.52; 96.98 | per pinion 537.15 at u 153.20, sleeves 183.83 / 213.83; tan 9.462; D12 | agree |
| DV-6 with thrust couple 1009.4 N, 8.41 MPa, 83.5 MPa | 1009.4, 8.41, 83.51 | couple arm 25.53 | agree |
| DV-7 static 0.356 / 0.437, capture 0.406 / 0.498 N m | 0.35564 / 0.43684, **0.40547** / 0.49806 | T = F lead / (2 pi eta) | agree within tolerance; capture lift mu 0.15 prints 0.405 (NOTE 1) |
| DV-7 of 0.45: 79.0 / 97.1, 90.1 / 110.7; of 0.6: 59.3 / 72.8, 67.6 / 83.0 | 79.03 / 97.08, 90.11 / 110.68; 59.27 / 72.81, 67.58 / 83.01 | | agree |
| DV-8 cap reached at 76.45 kg, 2.23 kg room | 76.451, 2.235 | 0.45 / 5.886 mN m per kg | agree |
| DV-9 13.09, 11.48, 9.27, 6.13, 10.34 | 13.085, 11.477, 9.267, 6.131, 10.341 | P_cr 3175.6; bind (W + 300) / 3 = 342.69 below 409.44; couple 275.29 | agree |
| DV-10 642.67 / 652.13 N; 81.1 / 82.3 N m; 68.2 / 69.4 N m | 642.67 / 652.12; 81.12 / 82.31; 68.20 / 69.39 | offset 126.216 (pad r 207.5 theta 176 to member a r 274 theta 150) | agree |
| DV-11 405.95, 393.0 N m, 679 MPa | 405.95, 393.01, 679.0 | R x 0.2075; F_stall (336.71 + 265.95) + W 200.89; / 578.8 | agree |
| DV-12 mu 0.0738; DV-13 0.437 | 0.07379; 0.43684 | | agree |
| 3.1 S4 seat_bearing 12.39 | 12.393 | 1956.38 / 157.865 | agree |
| 3.1 lift_pullout rapid 59 / 73 percent of 0.6 | 59.3 / 72.8 | | agree |
| 3.1 S1 mass 173.67 / 158.07 | 173.665 / 158.065 | + 2.6207 + 0.270 | agree |
| 3.1 tip at COM 370 to 594 (S2 428 / 450 / 594 / 370) | 428.4 / 450.3 / 593.6 / 369.6; COM 1208.92 / 1150.23 / 872.45 / 1275.31 | added mass at the mass-report heights of the hanger item (1489.34 / 1364.34 / 714.34 / 1489.34 z_S) and nuts item (1866.34 / 1741.34 / 1091.34 / 1866.34) | agree |
| 3.1 frame top 225 to 247 | 224.7 / 246.9 | lever 304, frame top 2097.40 | agree |
| 3.1 struts to lift motors about 11.35 | 11.35 | 14.30 - (48.3 - 42.4) / 2 | agree (radial growth only, as stated) |
| R2-7a capture lift 0.481 = 106.9 percent of 0.45 | 106.90 | | agree |

## 3 Stale or superseded sources

1. No record number traces to a superseded record. Every section 2 field reads the accepted revision.
2. s2_spec.yaml l.94, reported item `tip_force_footprint`, source literal "s1_mass_report_r8.json tip_force_at_com_N" (MEASURED). checks_s2.py reads the latest accepted S1 report and s2_summary_r14.md l.93 states r14; the values 423 / 444 / 582 / 364 are r14 values. The spec literal names a superseded record. Same class as R2-17g (S4 item literals): carry it into R2-17g or R2-17j for the S2 revision at 2.R (NOTE 3).

## 4 What Design Note 46 addendum changes in the record as written

| Record location | As written | After the addendum |
|---|---|---|
| R2-1 choice and reason | homing at the 0.45 cap, no core aboard, D13 (i); addendum 1A stands | homing at full current (D13 (ii)); addendum 1A reopened for homing; D13 (i) withdrawn |
| R2-11 reason | homing into an engaged pin meets 749.99 to 921.24 N | at full current the homing stall-up meets 999.98 to 1228.32 N (S3 RPT f_stall, wob_max stall-down band, T 0.6) |
| R2-16i | none ruled, owner Sean | retract current limit (firmware), checked against F_bind 300 N |
| DV-8 | 2.23 kg homing headroom for pin, guards, camera | no mass budget on homing grounds |
| DV-9 / 3.1 S3-2 row, stall up | 10.34 (T 0.45) | 7.76 at T 0.6 (3175.6 / 409.44 = 7.756, DERIVED, agrees with the addendum); least margin stays 6.13 (static lateral) |
| 3.1 row D13 (i), R2-1 | opens none | D13 (ii) re-runs S3 and S6 at 2.R (both already open) |
| R2-5, R2-8 / DV-13, R2-13 | 0.938; 0.437; 1956.38 N | held by addendum (b); values agree with mine |
| 3.1 W sentence | pin, guards, camera to be massed | unchanged; addendum (d) states the same split |

## 5 NOTEs

1. DV-7 and 3.1 lift_torque: capture lift at mu 0.15, W 74.2159 is 0.40547 N m, which rounds to 0.405; the record prints 0.406 (calc.log prints 0.4055 and the record rounds the rounded figure). 0.13 percent, inside tolerance. Print only; the percentages 90.1 and 67.6 are right.
2. R2-6a and 3.1 D2 row: the overlay key `jackscrew.length` reads 900 (s3 keys_read; S1 RPT screw_length_q9 "drawn jackscrew.length 900", MEASURED); the drawn bar is 911.00 (screw_end_c bottom to guide_c top, S3 RPT L_min). The record does not state what the 11.00 difference is. The vendor question at 2.R must name which length is ordered; R2-6a states only 911.00.
3. s2_spec.yaml `tip_force_footprint` source literal names s1_mass_report_r8 (section 3 item 2).

## Verdict: PASS

Every new number in the record agrees with my hand value within tolerance. Three NOTEs, no pick change.

## Gameplan lines to change

none
