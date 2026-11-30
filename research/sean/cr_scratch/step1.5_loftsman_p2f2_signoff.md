# Step 1.5 P2f2 sign-off: The Loftsman on research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md (2026-11-30)

Scope: my items in the P2f2 dry-run table (FIX 3, 6, 7, 8, 9, 11, 12, N1 to N3) and the 2.47e8 N mm/rad figure, read on the live tree (docs/sketches/proposed_params.yaml, s1, s2, s3, s6 specs). Nothing drawn, no check of record run. Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p2sb\ (ev2.py pitch blocks and race arc through `check_stack.eval_expr` at park; strut.py; s68x.py; hang.py; pp.py, a multi-piece copy of p3b\plan_pairs.py). Controls selected: none; the touched checks (S6-2, S6-8, S6-10) are `_not_yet` readers at (c).

## Corrections to the brief

1. Fix pass row FIX 3 and the S6-2 `apex_estimates` text (s6 l.2368) give the tip-line hand values as z_F **-31.997 / 59.906**. On the keys as filed the tip line meets r 0 at **-31.967 / 59.877** (miss 0.033 each, DERIVED; the fix pass's own table row FIX 3 (i) says -31.967 / 59.877). New finding N1 (text).
2. "Strut to carrier: z gap 10.00" (FIX 7, R1) is the node point to the carrier top. The tube clearance is **8.53 mm** at the carrier's outer top edge (r 112, z 10 above the stabilizer top), with the D42.4 tube taken to the node point. It passes G 5 (DERIVED, strut.py).
3. The S2 column rows still end at **1995.5 z_S** (frame_upper_a/_b/_c `member_length_rail`, shape text "30-6060 end-on"). The tie plate underside is 2047.40 (MEASURED, evaluate_spec on S2 at park). The S6-8 lengths L 1975.40 / 1987.40 run to the plate underside, so the drawn columns stop 51.9 mm short of the plate they are "bolted to". This predates the fix pass. It belongs to the Designer's column redraw and is recorded here because S6-8 at (c) reads "the drawn rail and column rows".

## 1 Findings

| FIX | Status | Control or measurement |
|---|---|---|
| 3 S6-2 apex estimates | **CLOSED** | (ii) gear pitch blocks: heel r 168.002, z_F -4.000 (drill) / 31.910 (iris), from `gear.heel_tip_above_tip` and the addendum. Apex -32.000 / 59.910, miss 0.0003, tan 6.0002. The block carries the apex key only as `check_against` (MEASURED, ev2.py). (iii) pinion pitch blocks on pinion_c / iris_pinion_c: heel (168.000, pinion axis ± 28), apex -31.999 / 59.909, miss 0.0010 (MEASURED). B: `gear.heel_tip_above_tip` + 1 moves the (ii) apex 1.00 against 0.5 and fires. Text residue N1. |
| 6 Race arc | **CLOSED** | `section_arc.centre` z_F 13.43, crown 19.83 = ball top 19.83, gap -1.1e-13 (MEASURED, ev2.py). Drawing of the arc piece stays with the harness item at (c). |
| 7 Strut against the carrier | **CLOSED** | Carrier r 82 to 112, ±32, node blocks 20. Strut axis to carrier box 29.73, tube clearance **8.53** against G 5 at both struts of a node (DERIVED, correction 2). |
| 8 S6-8 model values | **CLOSED** | `designer_steel_tube` reads "rule quantity 0.275 / 0.280 = lateral 0.217 / 0.221 + torque 0.058 / 0.059; member-top lateral 0.227 / 0.232" (MEASURED, s6 l.2416). Params reads member_E 200000, member_I 470699 (MEASURED). FE fixed-top lateral term 0.2220 against my hand 0.221 at L 1987.40 (s68x.py). Text left to change under Sean's "Lateral term only" ruling: the S6-8 `rule` (l.2413) still gates lateral + torque. The premise (l.2414) and `s6_guide_deflection` (l.134) still say "1.11e9 ... sent to Sean". This is a ruling edit, not a defect of the pass (gameplan item 1). |
| 9 S6-10 carriage share | **CLOSED** | S6-10 ring entry (l.2435) and the s3 `couple_per_screw` comment (l.138) carry the replacement text verbatim: conservative for S3-2, up to 56 percent at park, the flexure stiffness not stated, 47.2 N m at the rigid-ear bound (MEASURED). |
| 11 Stale coordinates | **CLOSED** in the listed scope; **class repeat** on one overlay line | grep over s1, s2, s3, s6 and the overlay: "137.83", "11.58", "u 95.22", "1110.84", "1115.39", "r 181", "r 82 to 122", "r 125", "26.3" give 0 hits (MEASURED). One stale line remains in the overlay, outside the fix pass's grep: `frame_upper.stop_pad_width` source (proposed_params.yaml l.328) ends "theta 168 kept as ruled (C3)", while the pad is now at 176. Text only. |
| 12 Descent arm | **CLOSED** | descent_arm (two strips) at capture_end and park: plan distance to bracket_anchor_a 10.00, anchor_a 29.41, screw_a 50.46, liftmotor_a 27.78, overlap 0.00 (MEASURED, pp.py on S2). The arm under rail_a overlaps 225 mm² in plan with the z gap 10.00 (arm top 1045.64, rail bottom 1055.64), as designed. |
| N1 Duplicate overlay keys | **CLOSED** | dupkeys.py: 0 duplicates in proposed_params.yaml and in s1, s2, s3, s4, s6 specs (MEASURED). The duplicate-key loader lint stays with the Software Engineer at (c). |
| N2 Six-DOF hanger | **CLOSED** | r 140, drop 722: struts only 28.72, six-DOF 28.37 x and y, mass 17.057 (DERIVED, hang.py), matching `s6_hanger_stiffness` and the callout. The `hanger.stiffness_loftsman` source text is spliced: new finding N2. |
| N3 933 N statement | **CLOSED** | s3 header l.122 to 123, `wob_max` l.251 and s6 `s6_race_fault` l.131 state 11.76 N above the Tr14x3 stall-up band, inside the Tr12x3 band only (MEASURED). |

**2.47e8 N mm/rad per top, lateral term 0.30 at park: confirmed.** A closed-form flexibility solve (s68x.py) uses cantilever flexibilities with the top moment as the redundant, θ_L + M L / EI = -M / k_t, and the tied tops and tangential carriages condensed through Σ t tᵀ = 1.5 I. It reads k_t = **2.469e8** for 0.300. The lateral term is 0.3019 at 2.4e8, 0.6128 at the drawn plate 1.066e7, 0.2220 fixed and 0.7001 free (DERIVED). Inputs are DECLARED from work/s68b.py: E 200000, I 470699, a 1806.34, L 1987.40, 100 N. I checked a = ring mid 1866.34 - foot 60 on member c (MEASURED, S2 park). The drawn plate is 23 times short of the premise. That item is with the Designer.

## 2 Signatures (rules I raised)

| Rule | Signature |
|---|---|
| S6-2 three apex estimates, (ii) and (iii) independent of the apex keys (FIX 3) | **SIGNED** |
| S6-8 model values as the rule's own quantity (FIX 8) | **SIGNED**, on the condition that the rule and premise text move to Sean's "Lateral term only" ruling (gameplan item 1) |
| S6-10 carriage entry as the A8 premise (FIX 9) | **SIGNED** |
| Duplicate-key lint (N1) | not landed (Software Engineer at (c)); unsigned until its Z and B exist |

## 3 New findings (introduced by the fix pass)

**N1. S6-2 hand values.** s6 l.2368 `apex_estimates` reads "tip-line apex z_F -31.997 (drill) / 59.906 (iris)". It should read **-31.967 / 59.877** (correction 1). Text, no dry run.

**N2. `hanger.stiffness_loftsman` source spliced.** The P2f2 edit inserted the new sentence into the middle of the old source. It now reads "... Loftsman P2 re-check N2) sign-off (research/sean/cr_scratch/step1.5_loftsman_spec_signoff.md) correction 6): hexapod in the Loftsman geometry ...", and the Loftsman geometry appears twice. Replacement: "Loftsman 1.5 (a) geometry (top r 170, bottom r 130, struts D40 x 4), research/sean/cr_scratch/step1.5_loftsman_arithmetic.md 5.3, reported only beside hanger.stiffness_struts (Design Note 37 B3); on the drawn stand-in (bottom nodes r 140, drop 722) six-DOF 28.37 against struts only 28.72 (research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md; method of research/sean/cr_scratch/step1.5_loftsman_p2_recheck.md N2)". Text, K2 citation form to be kept.

## Gameplan lines to change

1. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md item 9 New; apply after it.
Old:
```
rule quantity at the park ring height 0.275 / 0.280 mm (lateral 0.217 / 0.221 + torque term 0.058 / 0.059) against 0.30 (member-top lateral 0.227 / 0.232; Designer 1.5 (b) sign-off FIX 4; Loftsman 1.5 (b) re-check FIX 8)
```
New:
```
the lateral term gates at 0.30 at park (Sean addendum after P2f2, "Lateral term only"): 0.222 with the tops fixed (FE; hand 0.217 / 0.221 at the park ring height, member-top 0.227 / 0.232); the torque term 0.058 / 0.059 is reported beside it (sum 0.275 / 0.280; Designer 1.5 (b) sign-off FIX 4; Loftsman 1.5 (b) re-check FIX 8)
```

2. Detail 1.5, check row S6-8 fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec_fixes2.md item 9 New; apply after it.
Old:
```
(Sean addendum after P2r, Gate top restraint, "about 2.4e8"; 1.11e9 for the rule quantity, open to Sean)
```
New:
```
(Sean addendum after P2r, Gate top restraint, "about 2.4e8"; lateral term only after P2f2; 2.469e8 by a closed-form flexibility solve, Loftsman P2f2 sign-off)
```
