# Step 2 closing pass on the option sheet text (The Engineer, spawn PFb, 2026-12-03; orchestrator A.4 ruling)

## Corrections to the brief

Tags: MEASURED (read from the named file), DERIVED (arithmetic, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\pfb\hand.py`, log hand.log), DECLARED, ASSUMED.

1. None to the brief.
2. Beyond the four named rows, the same text classes were applied where the sheet repeats them: R2-16d (B rating follows R2-16a), the R2-10 landing-loop bullet (l.264), the R2-10 table B cell (l.272), D5 body and A (l.481, l.482) carry the 243.3 qualifier; R2-13 options (l.310), the step (i) row (l.395) and R2-16i retract current limit (l.361) carry the 1A label. No value, pick or check changed.
3. References left unlabelled: section 4 l.424 and l.432 and section 5 B5-2 (l.447) name "descent cap" / "R2-10 D" as a consequence or a question; R2-10 D carries the label.
4. step2_check.py SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 before and after (MEASURED). One Python run (`python -I hand.py`, TMP and TEMP set, PYTHONDONTWRITEBYTECODE=1); `D:\Unleashed Robotics\_scratch\cutjig\tmp` 1 entry after (MEASURED). No `check_sketch.py` or `step2_check.py` run. Pre-change copy: `D:\Unleashed Robotics\_scratch\cutjig\open2\pfb\pre\step2_engineer_options.md`.

## 1 Change table

Sheet lines as now read in research/sean/cr_scratch/step2_engineer_options.md.

| Raiser | Item | Change | Sheet line |
|---|---|---|---|
| P2Y-R | FIX A, R2-16a | B (D5 Rec.) text first: three pads on members a, b, c, azimuths at 2.R, each rated between 642.67 N (all three bearing, driven) and 1928.02 N (one pad first), rating set at 2.R; A text kept as the alternative; C unchanged | 353 |
| P2Y-R | FIX A, R2-16d | "A, D: the R2-16a rating ...; B: the R2-16a per-pad rating set at 2.R" | 356 |
| P2Y-R | FIX A, R2-16g | B: about 81.1 N m per member (642.67 N x 126.2 mm, DERIVED; offset ASSUMED until the pad azimuths are set), pad force alone; 64.8 N m with the anchor at F_stall; 68.2 N m under B + D; stopped split indeterminate by three; symmetry zeroes the axis moment only. A as the alternative | 359 |
| P2Y-R | FIX A, R2-16m | descent-end loop per pick: B one closed loop per pad (k = a, b, c); A the member a loop with parallels; C none (collet nut collar, then obstruction loop); D the loop of the option it joins at 1620.94 N | 365 |
| P2Y-R | FIX A, R2-10 landing loop | B per-pad loop first, A loop second | 264 |
| P2Y-R | FIX A, R2-10 table | B cell: "about 81.1 N m into each member, pad force alone (R2-16g)" | 272 |
| P2Y-R | FIX 6, D1 B | "**Reopens Design Note 37 addendum 1A**" | 463 |
| P2Y-R | FIX 6, search | descent-cap options: R2-5 (b) l.193, R2-10 D l.232, D5 D l.485 (labelled before); R2-13 option "require a current limit (R2-10 D)" l.310 and step (i) row "R2-5 (b) / R2-10 D cap" l.395 labelled now. Same ruling, travel current: R2-16i "retract current limit" l.361 labelled. D13 (ii) l.530 labelled before | 193, 232, 310, 361, 395, 463, 485, 530 |
| Loftsman P2L-R | NOTE 1, R2-16g | A: 243.3 N m pad force alone (upper bound); 185.3 N m net with the screw a anchor reaction, stopped; driven split not computed; A + D 204.6 / 156.6 | 359 |
| Loftsman P2L-R | NOTE 1, same qualifier | member a bullet: four net values 185.3 / 164.0 / 156.6 / 140.7 N m; table A cell; D5 body; D5 A | 246, 272, 481, 482 |
| Loftsman P2L-R | NOTE 2, W units | over-run couple: "+ W x 200.89, W 699.70 N (71.33 kg)"; descent torque premise: "F = W / 3 or (W + 102.02) / 3 in N, W 699.70 N (71.33 kg), core 102.02 N (10.4 kg)"; notation rule as Correction 17 | 259, 216, 21 |

## 2 Arithmetic (DERIVED, hand.py)

Coordinates (MEASURED overlay: pad r 207.5 at theta 176; member a `frame_upper.radius` 274 at `jackscrew.angle[1]` 150; anchor a r 205 at theta 150):
- pad (-206.99, 14.47); member a (-237.29, 137.00); anchor a (-177.54, 102.50).
- pad offset from member a d_p = (30.30, -122.53), 126.22 mm; anchor offset d_a = (59.75, -34.50), 69.00 mm.
- Moment of a vertical force F_z (+ up) at offset d: M = (d_y F_z, -d_x F_z).

W: 3 F_stall + W = 1928.02 N, F_stall 409.44 N (T 0.6, mu 0.15): W = 1928.02 - 1228.32 = 699.70 N = 71.33 kg (699.70 / 9.81 = 71.325). W / 3 = 233.23 N.

FIX A, option B, driven landing, all three pads bearing:
- pad force per pad = F_stall + W / 3 = 409.44 + 233.23 = 642.67 N (= 1928.02 / 3).
- per member = 642.67 x 0.1262 = 81.1 N m (81.12 at 126.216 mm). Offset ASSUMED (A geometry) until the B pad azimuths are set.
- with the anchor reaction at F_stall (screw k pulls anchor k up 409.44 N): M_pad = (78.75, 19.47) N m, M_anchor = (-14.13, -24.46) N m, net (64.62, -4.99), |M| = 64.8 N m.
- B + D (T 0.45, F_stall 307.08): 307.08 + 233.23 = 540.31 N; x 0.1262 = 68.2 N m.
- stopped drivers: three pad forces and three nut forces on one rigid ring, three equilibrium equations: indeterminate by three; per-pad value is a premise.

Loftsman NOTE 1, option A, stopped drivers:
- pad: F_z = -1928.02 N at d_p: M_p = (-122.53 x -1928.02, -30.30 x -1928.02) = (236.23, 58.41) N m, |M_p| = 243.3 N m (pad force alone).
- anchor a: screw a tension 1578.79 N pulls anchor a up, F_z = +1578.79 at d_a: M_a = (-34.50 x 1578.79, -59.75 x 1578.79) = (-54.47, -94.34) N m.
- net: (181.76, -35.93), |M| = sqrt(181.76^2 + 35.93^2) = 185.3 N m; net vertical on member a 1928.02 - 1578.79 = 349.23 N down.
- A + D (1620.94 N pad, 1290.18 N screw a): 204.6 alone, 156.6 net, 330.76 N down. Rows 1699.68 / 1449.69 (164.0 / 140.7) from Loftsman P2L-R NOTE 1, not re-run.
- 243.3 / 185.3 = 1.313: the pad-alone figure is 31 percent over the stopped-case foot moment.

Loftsman NOTE 2: W term 699.70 x 0.20089 = 140.56 N m (unchanged 140.6). Core 10.4 x 9.81 = 102.02 N.

## Gameplan lines to change

none
