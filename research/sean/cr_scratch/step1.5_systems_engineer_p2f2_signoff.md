# Step 1.5 P2f2 sign-off: chains, continuity lint, S3 cap key (The Systems Engineer, 2026-11-30)

## Corrections to the brief

1. **S6-8 in the live spec still gates the rule quantity.** `s6_spec.yaml` l.134 (`s6_guide_deflection`) and the S6-8 premise at l.2414 compare lateral plus torque term (0.275 / 0.280 mm) with 0.30 and send 1.11e9 to Sean (MEASURED, grep). Sean's addendum after P2f2, "Lateral term only", came after the pass: the lateral term (0.217 / 0.221, DERIVED) gates at 0.30 and the torque term (0.058, DERIVED) is reported beside it. `frame_upper.top_restraint_min` 2.47e8 already sits on that basis (MEASURED, Params). The text change goes with the Designer's tie-plate return. Gameplan items 1 and 2 below.

## Verdict

**SIGNED** for my items. FIX 1, 2, 7 and N1 to N5 are CLOSED. No class repeat. Loaded-lift keys CLOSED. Two NOTEs on text, N6 and N7. No gate rests on either.

## 1 Findings

Lint run on the live tree with `D:\Unleashed Robotics\_scratch\cutjig\open15\p2ss\lint_ss.py`: live `checks_s6.py` and the pre-change copy (`p2f2\backup\checks_s6.py`) on the live `s6_spec.yaml`, plus plants (MEASURED).

| Item | Status | Control or measurement |
|---|---|---|
| FIX 1 Continuity lint | CLOSED | `route` (alternatives) and `parallel` (all present) are separate keys. Every route and parallel must have two path ends, both on the host. Live spec: 0 issues. Extra plants beyond LINT-B1 to B4, all red on the new code and 0 on the old: stall_down parallel screw_a ending at frame_upper_a (1); stall_down route long_core ending at core_750 (1); stall_up with the last link removed, chain not closed (1) (MEASURED). |
| FIX 2 Parallels from the ring, nut its own link | CLOSED | weight and stall_down: `ring\|nut_housing_x`, `nut_housing_x\|nut_x`, `nut_x\|screw_x` with SYM certifiers from c. Path ends ring / base_plate, both on the main path (MEASURED). A lumped nut still passes the lint (fix pass correction 7). The SYM certifiers hold that form. Accepted. |
| FIX 7 Lateral chain closed | CLOSED | Force branch: ring, ear, carriage, rail, column, base frame, base plate, receiver, collet, then the core routes to drill_head (`closes_on: drill_head`). Moment branch: housing c, nut c, screw c, column, base frame (`closes_on: base_frame`). Rule (4) passes on the force branch: it joins the last main member (ring) and closes on the first (drill_head) (MEASURED). |
| N1 933 N | CLOSED | `wob_max` and the S3 header place 933 N 11.76 N above the stall-up band (749.99 to 921.24) and below stall-down (999.98 to 1228.32). `s6_race_fault` carries both bands at their T (MEASURED, grep). |
| N2 Duplicate keys | CLOSED | `p2rs\dupkeys.py` on the overlay, s1, s2, s3, s4 and s6: 0 duplicates. Params reads member_E 200000 and member_I 470699 (MEASURED). |
| N3 Top-restraint premise | CLOSED (premise) | S6-8 premise (2) is in, with Z (top_restraint_min) and B (pin, 0.700; drawn plate 1.07e7, 0.613) (MEASURED, s6 l.2414 to 2422). The drawn plate fails the premise. That is the Designer's return under Sean's "Gate top restraint". Gated quantity: correction 1. |
| N4 Cap key | CLOSED | `s3_checks.S3-2.cap_key`: key, rule "present and below holding", Z 0.45, B "key absent" and "key 0.6", reason "stall_up cap". The rule clause adds "and cap_key holds" (MEASURED). Params: 0.45 < 0.6. |
| N5 Tr12x3 and cut-case text | CLOSED | Labels read "Tr14x3 screw L" (S1 l.708, S3 l.1203). The hold label (S3 l.1891) and `hold.device` read Tr14x3. "26.25 kg" is gone. `tension_segment` reads "stall-down fault". The remaining Tr12x3 hits are history and the kept lead / starts / thread_z sources (MEASURED, grep). Text residue: N7. |
| Loaded lift | CLOSED | `liftload.lift_speed_loaded` 7.5 ASSUMED. `lift_rpm_loaded` expr reads 150 (MEASURED, Params). `lift_pullout` RPT is in S3 l.253. No pull-out placeholder value. `rapid_speed` source points to the loaded key. |

## 2 Rule signatures

| Rule | Status | Reason |
|---|---|---|
| Chain continuity lint (FIX 1, 2, 7) | **SIGNED** | Z live spec 0. LINT-B1 to B4 and three extra plants fire on the new code, and the old code reads 0 on each. The lint does not test the nut-as-own-link form (correction 7) or a branch body's path form (all_of struts). SYM certifiers and K7 carry those. |
| LINT-Z, LINT-B1 to B4 | **SIGNED** | Reproduced on the live tree: 0 / 1 / 3 / 1 / 2 issues, with the reason substrings as listed in the fix pass. Pre-change code 0 on each (red). Condition: manifest registration at (c). |
| S3-2 cap_key (N4) | **SIGNED** | The condition does not depend on the margin. B1 and B2 fire on "stall_up cap", while the margin-only form reads 7.76 and passes. Condition: the `checks_s3.s3_2` reader at (c) reproduces Z, B1 and B2 (the fix pass ran a replica, `p2f2\work\capkey.py`). |
| S6-7 chain closure | **SIGNED** | The FIX 7 closure is now lint-enforced (LINT-B2 to B4). |

## 3 New findings (introduced by the fix pass)

**N6 (NOTE). Lateral `receiver|collet` cites the torque key.** In the lateral force branch (s6 l.2595), `receiver|collet` is kind `declared` with the certifier "collet foot key at theta 37", copied from torque. The key reacts a moment about Z. A radial 100 N goes through the collet in the receiver register bore (`receiver.register_bore_radius`, S4). FIX (text): kind `face_record`, certifier "S4 record collet|receiver (register bore, radial)". On the same grounds, `base_plate|receiver` (l.2594) carries radial load on the 4 x M5 clamp friction until the 0.20 spigot gap (S4 `receiver_spigot`) closes. Note that in the link. The lint is unaffected.

**N7 (NOTE). Two stale numbers in shape text.** S3 l.1885 `shape` reads "lambda 5.2 < phi 8.8". At Tr14x3, lambda is 4.37 deg and phi_n 8.83 (DERIVED, as in S3-2 `expected`). The printed label reads `expr_ref`, so the drawing is right. S1 l.701 `shape` reads "rectangle 12 wide", and the row draws `jackscrew.nominal / 2` (14) (MEASURED). The S3 load-case header (l.126) gives F_stall at `holding_torque` only, while stall_up reads `torque_up`. Text fix at the S1 r11 / S3 r10 draw.

## Gameplan lines to change

1. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md item 9 New; apply after it.
Old:
```
rule quantity at the park ring height 0.275 / 0.280 mm (lateral 0.217 / 0.221 + torque term 0.058 / 0.059) against 0.30
```
New:
```
lateral term at the park ring height 0.217 / 0.221 mm against 0.30 (gated; Sean addendum after P2f2, "Lateral term only"), torque term 0.058 / 0.059 reported beside it (sum 0.275 / 0.280)
```

2. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md item 9 New; apply after it.
Old:
```
(Sean addendum after P2r, Gate top restraint, "about 2.4e8"; 1.11e9 for the rule quantity, open to Sean)
```
New:
```
(Sean addendum after P2r, Gate top restraint, "about 2.4e8"; Sean addendum after P2f2, lateral term only; drawn plate 1.07e7 at 0.613, tie plate and top joint with the Designer)
```
