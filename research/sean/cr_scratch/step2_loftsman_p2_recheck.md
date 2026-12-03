## Corrections to the brief

Tags: MEASURED (read from the named file), DERIVED (my arithmetic; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p2lr\hand.py`), DECLARED, ASSUMED.

1. None to the brief.
2. Temp: `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 2 entries before my one Python run and 4 after (MEASURED). The two added are `step2chk_*` roots stamped 02:12, the prefix step2_check.py uses; another spawn's concurrent run made them. hand.py writes no temp. No `check_sketch.py` or `step2_check.py` run.

## 1 Findings raised in P2L

| P2L FIX | Where applied (MEASURED, step2_engineer_options.md) | Check | Status |
|---|---|---|---|
| 1 Over-run hand value; D5 Rec | l.258 over-run bullet: 387.3 / 341.4 / 325.6 / 291.2 N m, distances 336.71 / 265.95 / 200.89, 669 / 563 MPa, 1.84 deg bound, "screws yield before the geometric bound". l.253 nut row T 0.45, mu 0.20 +1129.24 / -561.01 / +181.76. l.480 D5 body; l.481 A with a stop-at-contact means or accepted screw yield; l.485 **Rec.: B** by the D5 rule. l.271, l.446 (B5-2) carry the stopped and driven values. | Every value equals P2L section 2. | CLOSED |
| 2 Race 0.922 governing | l.181 to 184 (P1 0.678, P2 0.922, governing 0.922, why neither premise reproduces 0.581); l.423, l.448 (B5-4 asks quantity, allowable, ball-load distribution); l.461 D1 A "0.922 governing (P2, 8 percent left)". | 0.581 x 1.58675 = 0.922; 0.581 x 1.58675^(1/3) = 0.678. | CLOSED |
| 3 Stale overlay texts | l.383 R2-17j lists `descent_arm_thickness`, `stop_pad_r_in`, `stop_pad_r_out`, `jackscrew.lead` / `starts`, `jackscrew.length`, owner the Engineer at 2.R or Step 4c. | Texts match P2L section 9 items 1 to 5. | CLOSED |

Class repeats: none.

## 2 Numbers the fix pass added (hand values)

| Sheet value | Mine | Inputs | Result |
|---|---|---|---|
| Pad to member a centre 126.2 mm | 126.216 | pad (207.5, 176) = (-206.99, 14.47); member a (274, 150) = (-237.29, 137.00) | agree |
| Pad force x 126.2: 243.3 / 214.5 / 204.6 / 183.0 N m | 243.3 / 214.5 / 204.6 / 183.0 | R 1928.02 / 1699.68 / 1620.94 / 1449.69 | agree on its premise; see NOTE 1 |
| Homing torque 76.0 / 93.3 / 87.0 / 106.9 percent of 0.45 | 75.95 / 93.33 / 87.03 / 106.90 | 0.34178 / 0.41999 / 0.39162 / 0.48104 N m | agree |
| stall_up margin 3175.6 / 409.44 = 7.76 | 7.756 | | agree |
| W slopes 9.81 N/kg; 2.036 N m/kg (axis, x 0.2075); 1.238 N m/kg (member a, x 0.12622) | 9.81; 2.0356; 1.2382 | | agree |
| Lift torque per kg 4.79 / 5.89 mN m | 4.792 / 5.886 | (9.81 / 3) x 3 / (2 pi eta), eta 0.32582 / 0.26525 | agree |
| Core top below bore ceiling 192.34 | 192.34 | 800 - 607.66 | agree |

## 3 New findings from the fix pass

NOTE 1 (no change to a pick; one qualifier owed at R2-16g). The 243.3 N m at l.245 and in R2-16g (l.358) is the pad force alone about the member a axis, written as the moment on "member a, its weld and its 4 x M8 foot plate" and as the new `icd.column_foot_moment`. Anchor a sits on bracket_anchor_a, which bears on the member a face at r 244 (s1_spec.yaml l.946 to 961, MEASURED), so the screw a reaction enters the same member. Stopped-driver case: screw a pulls anchor a up 1578.79 N at r 205, theta 150, 69.0 off the member axis. Net at the member a foot (DERIVED):

| R | Pad alone | Stopped, with anchor a | Net vertical on member a | Driven, anchor a at F_stall |
|---|---|---|---|---|
| 1928.02 | 243.3 N m | **185.3 N m** | 349.23 N down | 224.7 N m (screw bending not included) |
| 1699.68 | 214.5 | 164.0 | 335.49 | 199.3 |
| 1620.94 | 204.6 | 156.6 | 330.76 | 190.5 |
| 1449.69 | 183.0 | 140.7 | 320.45 | 171.5 |

The arm (965.64 to 985.64 z_A) and bracket_anchor_a (975.5 to 1005.5 z_A) land on member a at overlapping heights, so no length of the member carries 243.3 N m alone. The 243.3 is an upper bound 31 percent over the stopped-case foot moment. In the driven case the screw bending couple (P2L section 2) also returns through the anchors, and no figure on file gives its split among members a, b, c. Option sheet wording, R2-16g: "243.3 N m pad force alone (upper bound); 185.3 N m net with the screw a anchor reaction, stopped drivers; driven-case split not computed". No gameplan line carries the foot value.

NOTE 2 (notation). l.258 writes the axis term "W g x 200.89" (W in kg); the same sheet uses W in N in "3 F_stall + W". Either form gives 140.6 N m. Print consistency only.

## Verdict: PASS

P2L FIX 1 to 3 CLOSED. Fix-pass numbers agree with my hand values. NOTE 1 (member a foot moment 185.3 net against the 243.3 bound) and NOTE 2 carry no pick change.

## Gameplan lines to change

none
