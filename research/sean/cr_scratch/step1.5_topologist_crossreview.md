## Corrections to the brief

1. **The green state is P6e, not draw_r1.** At P6e every check passes on S1 r11 (19/19), S2 r12 (18/18), S3 r10 (16/16) and S4 r3 (14/14). S6 r1 is 19/24 on the live tree, failing only S6-3 to S6-7 on stale certifiers (MEASURED, wip records 19:06 to 19:07). The draw_r1 red (K4 137, K7 71, K8 22 and the rest) is history. This review reads the P6e tree.
2. **S6-5 passes a load sense that statics contradicts** (FIX TP1.5e-1). In my copy with S1 r11 to S4 r3 accepted, S6-5 closes 42 links (MEASURED). One of them is iris_stub_c|iris_bush_out_c, filed as "stub top bears up on the bushing bore top". The pinion overhangs inboard of both bushings, so in the stall-down fault the stub bears *down* on the outer bushing. face_issue reads only the edge geometry at the face z, and both bushings have an edge there, so it cannot see this.
3. **The records carry the Z/B tally of an older controls file.** All five wip records (19:06 to 19:07) read K3 Z 3/4, B 9/11; K4 Z 32/37, B 96/105; K8 B 130/131. The controls file of 19:19 reads K3 4/4, 11/11; K4 37/37, 102/105; K8 24/24, 131/131 (MEASURED). No current record carries a clean tally (NOTE TP1.5e-3).

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p7b\. The copy dry\sketches is p6e\dry\sketches at the live hashes (s6_spec 0fb176b3f6ad, checks_s6 0db91e805939, s6_ring_gear ab1ffb6b2e0d, sketch_common 389e4d28eee6, check_sketch 9a26f9a64f17; MEASURED), with S1 r11 to S4 r3 and S6 r1 accepted there by force_accept.py. Logs: drawn.log, tpn_s*.log, variants.log, dry_s6_fix.log. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No live file was edited.

## 1 Senses by sign checks (task 1)

Frame: z_S. Every value is MEASURED from the drawn S6 r1 pieces (drawn.py on the live tree) unless tagged.

### 1.1 Section and plan handedness

| Predicate (sign form) | Value | Result |
|---|---|---|
| section: (u_img x z_img) > 0, px² per mm² | +18.78 | u right, z up |
| section_full: same | +6.10 | same |
| inset_plan: (x_img x y_img) > 0 | +1.32 | seen from +Z |
| u x z = Y x Z = +X, toward the viewer at +X | DERIVED | right-handed, as S3 A-A |
| plane C-C arrows: arrowhead x - line x < 0 (toward -X, the line of sight) | -a = -30 (DERIVED, draw_plane_cc) | correct |
| pinion pair c on +u: place y x sin(pinion.angle[0] 90) > 0 | y 137.72 to 177.33 | holds |
| screw c on -u: place y x sin(jackscrew.angle[2] 270) > 0 | y -212 to -198 | holds |
| inset azimuths: atan2(y, x) of drawn centres | pinion_a 210, pinion_b 330, liftmotor_a 150 (x -206 to -149, y 74 to 131) | holds (a is index 1, b is index 0, c is index 2, as S2) |

### 1.2 Bevel tooth senses and the shared apex

| Predicate | Drill bevel | Iris bevel |
|---|---|---|
| tooth corner z - rim face z (sign = tooth direction) | toe 918.00 - 928.50 = -10.50, heel 922.59 - 928.50 = -5.91: **down** | toe 966.91 - 956.41 = +10.50, heel 962.32 - 956.41 = +5.91: **up** |
| apex z - rim face z (tip line to r 0) | 896.53 - 928.50 < 0: apex below | 988.38 - 956.41 > 0: apex above |
| S6-2 apex estimates (i), (ii), (iii) | +0.033, 0.000, +0.001 | -0.033, 0.000, -0.001 |
| pinion axis z - apex z_S | 1141.34 - 1141.34 = 0.000 | 1233.25 - 1233.25 = 0.000 |
| pinion side: pinion centre z - bevel rim centre z | 1141.34 - 1168.09 = -26.75: below | 1233.25 - 1200.50 = +32.75: above |
| pinion pitch heel z - pinion axis z (dz) | 1169.34 - 1141.34 = +28.00 | 1205.25 - 1233.25 = -28.00 |

A teeth-down gear with its pinion below and a teeth-up gear with its pinion above share one sign pattern: sign(dz) = -sign(apex z - rim z). The two sets hold opposite signs. **PASS.**

### 1.3 Spin sense (RPT s6_spin)

Gear spin ω_g ẑ. Contact point at R r̂ + dz ẑ from the pinion axis, pinion spin ω_p r̂ about the outward radial axis. The two surface velocities must match:
- gear: ω_g ẑ x R r̂ = ω_g R θ̂;
- pinion: ω_p r̂ x dz ẑ = -ω_p dz θ̂.

So ω_p / ω_g = -R / dz. With R 168 (gear.pitch_diameter / 2, DERIVED):
- drill set: dz +28, ratio -6;
- iris set: dz -28, ratio +6.

Holding the iris still on the drill (ω_i = ω_d) gives ω_17 / ω_23 = (+6) / (-6) = -1. Every motor is outboard on the same radial line, so each NEMA 17 turns opposite to its NEMA 23. The reported text matches. **PASS.**

### 1.4 Race contact and its load direction

| Predicate | Value | Result |
|---|---|---|
| ball centre z between the seats: v_insert z_max < z_c < arc_insert z_min | 1185.34 < 1186.82 < 1189.25 | ball between the bevels |
| ball circle: drawn centre u vs race.ball_circle_d / 2 | ±151.00 vs 151.00 | holds |
| contact sense (ball_seat_issue, TP1.5c-3): sign((c - o) · ẑ) = seat side | V -1 (below the centre, both flanks), arc +1 (above) | compression path from the iris bevel down into the drill flange |
| iris mesh axial thrust: away from the iris apex (above) | down; W_t tan α sin Γ = 63.21 x 0.3640 x 0.9864 = 22.70 N at the 10.62 N m rod hold (DERIVED, α 20 ASSUMED, no key) | adds to race compression |
| race load in stall_down and the iris_weight branch | down on the ball from the arc, up from the V | compression, H5 holds |
| any case that loads the race in tension | none: stall_up lifts the iris pinions off; the lifting cases carry the drill on the drill pinions | none |

Drill seating on the mesh (the mesh is the axial bearing): the drill-bevel separating thrust points away from its apex (below), so up. It is 21.37 N at the 10 N m cap. The drill weighs 344.80 N with the steel PSRU and 259.97 N CF-PC, giving lift-off margins of 16.1 and 12.2 (DERIVED, α 20 ASSUMED). Pinion thrust is away from the pinion apex, i.e. +r̂, which puts the hub (r 168.83 to 177.33) onto the inner-bushing flange (inboard face r 177.33). That matches the declared thrust face. **PASS.**

### 1.5 Chain order and link senses (S6-3 to S6-7, S6-9)

Continuity was read link by link. Every consecutive pair shares a member. torque, stall_down, stall_up, lateral and iris close on their first member; weight ends at ground. On the copy, S6-3 27, S6-4 44, S6-5 42, S6-6 10, S6-7 29 and S6-9 18 links pass (MEASURED, dry_s6_fix.log).

| Chain | Sense read | Result |
|---|---|---|
| weight | bevel teeth down push the pinion down; stub on the inner-bushing bore bottom (upper drill_stub_c); box feet on the lobe top; nut holds the ring through nut_screws_c; screw below the nut in compression; screw shoulder on the upper inner race | holds. Overhung-pinion lever on the inner bushing: k = (213.83 - 153.00) / 30 = +2.03 (DERIVED), load down, so the stub bears down on it and upper = stub: consistent |
| stall_down | ring pushed down by the nut (counterbore shoulder); screw segment in tension; obstruction reaction +Z at the cutter; barrel end bears up under the socket floor (upper back_cap); flange underside presses the cap aft face (upper drill_flange); race in compression; iris pinion pushes the bevel down; box lifts off the lobe (4 x M5 in tension) | **fails on one link**: iris_stub_c\|iris_bush_out_c, FIX TP1.5e-1 |
| stall_up | nut-housing top against the stop sleeve (upper stop_sleeve_c); screw in compression below the nut; shoulder on the upper inner race; bearing on the block shoulder | holds |
| torque | kerf, core, collet, base, column, rail, carriage, ear, ring, box, stator, rotor, coupling, stub, pinion, bevel, flange, bolts, cap, barrel, head | order closed; no sign is asserted, none needed (reaction torque through the ear flexure is tangential) |
| lateral | rolling link drill_tube\|roller_c, force branch through ring_ear_c\|carriage_c (tangential only) | closes, with no load direction declared (NOTE TP1.5e-2) |
| iris | stator, shaft, coupling, stub, pinion, bevel, flange, rod, cap, flange, drill bevel, drill pinion, NEMA 23 stator | closed loop of the iris reaction torque; holds |

Load arrow: load_stall_down runs from (0, 219.84) to (0, 244.84), so (head - tail) · ẑ = +25.00 > 0. The reaction is up at the cutter, 1928.02 N at μ 0.15 = 3 x 409.44 + 699.70 (DERIVED from the S3 load table). **PASS.**

### 1.6 S3-1 and S3-3 senses (S3 r10)

- S3-1: tension segment. z_nut_bottom - z_anchor_line has a least value of +25.84 over the four poses, the arrow points +Z, and the case flags are set (MEASURED, s3_checks_r10.json). Sign form: the anchor line is below the nut, and the nut is pushed down onto the ring, so the screw between them is pulled up at the nut and held at the anchor. That is tension. **PASS.**
- S3-3 stall_down, chain c: 39 links close (MEASURED). There are six face links: core_750\|core_seat, collet\|receiver, receiver\|base_plate, anchor_c\|anchor_bearing_c, anchor_bearing_c\|anchor_locknut_c and nut_c\|nut_housing_c. Each resolves a face {z}, from the link or from the neighbour entries at s3_spec l.440, 808, 1282 and 1318, and is judged with sense = x above the face (checks_s3._face_issue, sense=True).
- The senses hold under the loop force. The core is pushed down on the ledge. The collet foot and the receiver shoulder are pushed down. The cover sits above the upper outer race. The locknut pushes up under the lower inner race (the screw pulls up). The nut flange is pushed down on the counterbore shoulder.
- None of these links has a two-support lever: each is a single axial seat. **PASS.**

## 2 TP-n rows: parts drawn narrower than their footprint (task 2)

Method: the drawn u extent per row and Axes, compared with the stack place band (u = plan y in section_yz, plan x and y in the inset), or with the depth band for revolved rows. Every pose was read (MEASURED, tpn.py, logs tpn_s1.log to tpn_s6.log). The pinion widths in the radial frame are DERIVED from the inset code.

| Sketch | Axes | Row | Footprint | Drawn | Narrower | Reason (true part) |
|---|---|---|---|---|---|---|
| S6 r1 | section, section_full | ring | ±262.00 (lobe_r_out) | -180.00 to 230.00 | 82.00 (-u), 32.00 (+u) | true cut through the plate; nut_housing_c (-u) and ring_lobe_c (+u) are their own rows |
| S6 r1 | section_full | hanger_210_270 | -161.07 to -96.43 | -140.00 to -117.50 | 21.07 each side | stand-in drawn as the node-to-node centreline; the true part is a 42.4 tube (callout_hanger) |
| S6 r1 | section_full | hanger_90_150 | 57.45 to 247.55 | 70.00 to 235.00 | 12.55 each side | as above |
| S6 r1 | inset_plan | pinion_a, _b, _c, iris_pinion_a, _b, _c | radial rectangle, half-width 32.995 | toe half-width 26.92, hub half-width 15.00 (D30, R-HUB) | 6.08 at the toe, 18.00 at the hub (bounding box a, b: 7.36 / 3.04 in x, 4.25 / 5.27 in y) | toothed trapezoid narrowing to the toe, hub D30 |
| S6 r1 | inset_plan | liftmotor_c | r 29.70 circle | 42 square | 8.70 | NEMA 17 square, as S3 |
| S6 r1 | inset_plan | liftmotor_a, _b | as above | inscribed square | 1.01 | as S3 r1 |
| S6 r1 | inset_plan | stabilizer_ring | y ±165.00 | y -164.89 to 165.00 | 0.11 (-y) | plan_poly outline with a chord at theta 270; the true ring is round to r 165 |
| S3 r10 | section | base_plate | ±304.00 | ±239.00 | 65.00 | crop |
| S3 r10 | section | ring | ±262.00 | -180.00 to 230.00 | 82.00, 32.00 | as S6 |
| S3 r10 | section, inset | liftmotor_c | r 29.70 | 42 square | 8.70 | carried |
| S3 r10 | section | nut_screws_c | -226 to -184 | -194 to -184 | 32.00 | carried |
| S3 r10 | section | collet, wingnut | | | 0.30, 19.86 | carried |
| S4 r3 | section, detail_d | collet, collet_105 | ±67.29 | ±66.99 | 0.30 | fit.seat_clearance; detail D repeats it |
| S4 r3 | section, detail_d | wingnut | ±115.00 | ±95.14 | 19.86 | wings off the plane; detail D repeats it |
| S4 r3 | section | base_plate | ±304.00 | ±130.00 | 174.00 | crop, carried |
| S2 r12 | main | pinion_a, _b, iris_pinion_a, _b; liftmotor_a, _b, _c | | | as the S6 inset | carried |
| S1 r11 | side, four poses | wingnut, collet | | | 19.86, 0.30 | carried |

Rows of the 1.5 change set not listed are drawn equal to their band within 0.05: S1 back cap, flange, bevels, pinion sets, motors, projected-extent rows; S6 section pinions, stubs, bushings, couplings and motors. S6 has 7 new rows (ring, the two struts, the pinion family, liftmotor_c, liftmotor_a/_b, stabilizer_ring). S3 r10 adds 2 (base_plate crop, ring) and S4 r3 adds the detail D repeats. Each is the true part, the stand-in or a crop. Note that the S1 side-view check reports descent_arm against its depth band (plan y); that is an X/Y mismatch of the band and not a row.

## 3 Verdict and findings (task 3)

**S6 r1: FIX 1. S1 r11, S2 r12, S3 r10, S4 r3, changed rows: PASS.**

### FIX TP1.5e-1. Overhung-pinion support sense: the stall-down iris path names the outer bushing with the wrong sense

*Defect.* s6_spec stall_down links:
- iris_stub_c\|iris_bush_out_c, face z = iris axis + stub_d / 2, upper iris_bush_out_c, "stub top bears up on the bushing bore top";
- iris_bush_out_c\|support_box_c.

The pinion's mesh load acts at u_m = 153.00, the mean of the drawn pitch line 138 to 168. Both bushings lie outboard of it: inner at 183.83, outer at 213.83 (sleeve centres, DERIVED). For an upward load F on the stub, the shaft bears on support k with k_lever x F, where k_lever = (u_j - u_m) / (u_j - u_k):
- inner bushing: +2.03, the stub bears up (bore top);
- outer bushing: -1.03, the stub bears **down** on its bore bottom.

At 527.70 N per iris pinion (μ 0.15) that is 1070.0 N up on the inner bushing and 542.3 N down on the outer (DERIVED). The filed link certifies a face contact that opens in the fault it names. S6-5 passes it because face_issue reads edges only (variants.log "B1 filed-outer OFF": S6-5 pass, 42 links).

*Rule (class scope).* A face link between a shaft and one of two or more journal supports carries face.support {load: <row>:<sub-artist>, other: <row>, load_sense: up|down}. The check computes k_lever from the drawn centres and requires:
- upper = the support when k_lever x sign(F) > 0;
- upper = the shaft otherwise.

A face link on such a shaft with no face.support is a spec error. *Premise:* rigid stub, two radial supports, load at the drawn pitch-line centre. sign(k_lever) is robust while u_m lies outside the support span, as both pinions do here (|k| ≥ 1). Class members today: weight drill_stub_c\|drill_bush_in_c (consistent, k +2.03, load down, upper stub) and stall_down iris_stub_c (wrong).

*Spec edit (s6_spec chains.stall_down, two lines).*
- Line 1: iris_stub_c\|iris_bush_in_c, same face z, upper iris_bush_in_c, support {load: "iris_pinion_c:pitch", other: iris_bush_out_c, load_sense: up}, certifier "S6 iris_stub_c\|iris_bush_in_c".
- Line 2: iris_bush_in_c\|support_box_c one_body, certifier "S6 iris_bush_in_c\|support_box_c".
- chains.weight drill_stub_c\|drill_bush_in_c gains support {load: "pinion_c:pitch", other: drill_bush_out_c, load_sense: down}.

The exact text is in D:\Unleashed Robotics\_scratch\cutjig\open15\p7b\s6_spec_fix.yaml at l.2747 and l.2818 to 2819.

*Harness.* checks_s6.support_sense_issue, called in _s6_cert after face_issue, with the SUPPORT_SENSE_OFF branch flag. The copy is in ...\p7b\dry\sketches\checks_s6.py and is about 40 lines.

*Dry run (MEASURED, variants.log, dry_s6_fix.log):*

| Control | Plant | Clause on | Clause off (pre-change) |
|---|---|---|---|
| SUPS-Z | fixed spec | S6-4 pass 44, S6-5 pass 42 | |
| SUPS-B1 | filed link (outer, upper outer) with support written | S6-5 fail 1: "support sense: iris_stub_c bears down on iris_bush_out_c (k_lever -1.003, load at u 153.00, ... at 213.08, ... at 183.08); upper must be iris_stub_c" | pass 42 |
| SUPS-B2 | spec as filed (no support field) | S6-4 fail 1, S6-5 fail 1: "names no face.support" | pass |

The full check_sketch s6 --rev 1 on the fixed copy gives **24/24** (dry_s6_fix.log). The drawn k reads hull centres including the flange (2.00 / -1.00); the sleeve centres give 2.03 / -1.03. Both have the same sign. No pixel changes: the edit is to chains only.

*Owner.* The Engineer applies the spec edit and the clause with SUPS-Z, B1, B2. The Systems Engineer signs the link text. I sign once SUPS-B1 and B2 are red with SUPPORT_SENSE_OFF and on the live code.

### NOTE TP1.5e-2. Lateral chain: no load direction for a compression-only roller and a tangential-only carriage

drill_tube\|roller_c (rolling) carries load only when F̂ · r̂_270 > 0, i.e. F_y < 0. carriage_c through the radial ear flexure carries only F̂ · t̂_270 ≠ 0, i.e. F_x ≠ 0. A pure -Y load leaves carriage c unloaded, and a pure ±X load leaves roller c unloaded. S6-7 closes on the c members with no direction stated. Declare the 100 N direction on the chain, for example theta_F in (180, 360) excluding 270, so both c links carry load. Add the two dot-product signs as the premise. To the Systems Engineer. No revision.

### NOTE TP1.5e-3. Record Z/B tallies predate the controls of record

The five wip records read the tally of a controls file older than 19:19 (Correction 3). The accepted records must be re-run after the pre-M2 full --controls of record, so that each check's z_result and b_result is n/n. Orchestrator.

### NOTE TP1.5e-4. Bushing loads on the lever (for RPT s6_pinion_forces, s6_race_fault)

Per inner / outer bushing (DERIVED, k 2.03 / 1.03):
- drill pinion static: 233.1 / 118.2 N;
- iris pinion in stall_down: 1070.0 / 542.3 N at μ 0.15, 915.7 / 464.1 N at μ 0.20.

The iris inner bushing (D12 x 10 projected, 120 mm²) sees 8.92 MPa. The s6_race_fault text compares against "the iris inner bushing (linear)" at the pinion force, not the lever load. To the Systems Engineer.

### Selection

No control was run. All runs were in the scratch copy: two S6 builds (drawn.py, variants.py), one full s6 --rev 1 check, and five tpn builds.

## Gameplan lines to change

1. Detail 1.5, after line 400 (after the P6 to P6e lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (e) Topologist cross-review (research/sean/cr_scratch/step1.5_topologist_crossreview.md): S6 r1 FIX 1, S1 r11 / S2 r12 / S3 r10 / S4 r3 changed rows PASS. Senses as sign checks hold: drill teeth down (corner - rim -10.50 / -5.91), iris up (+10.50 / +5.91), pinion axes on the apexes (0.000), dz +28 / -28 so w_p / w_g -6 / +6 and NEMA 17 opposite NEMA 23; race V below and arc above the ball, compression in every case; display cross products +18.78 / +6.10 / +1.32; S3-1 tension 25.84, S3-3 six face links with sense. FIX TP1.5e-1: stall_down iris_stub_c|iris_bush_out_c names the stub bearing up on the outer bushing; the pinion overhangs inboard of both bushings (k_lever inner +2.03, outer -1.03), so the link moves to iris_bush_in_c and face links on a two-support shaft carry face.support with a lever-sign clause (SUPS-Z 24/24 on the copy, SUPS-B1, B2 fire, 0 with the clause off). NOTEs TP1.5e-2 (lateral load direction), -3 (record Z/B tallies), -4 (bushing lever loads 1070.0 / 542.3 N). TP-n: 7 S6 rows, S3 r10 2 new, S4 r3 detail D repeats.
```

2. Open items table, row "TP-n (narrower than footprint)", cell 2.
Old:
```
S4 r1 and S1 r9 (Topologist 1.4 (e), step1.4_topologist_crossreview.md): S4 wingnut (skirt r 95.14 in the sweep band r 115, 19.86; wings off the plane), collet and collet_105 (foot r 66.99 in the register band r 67.29, 0.30), base_plate (crop u +-130 in +-304, 174.00); S1 r9 wingnut (19.86, wings not drawn) and collet (0.30), each the true part |
```
New:
```
S4 r1 and S1 r9 (Topologist 1.4 (e), step1.4_topologist_crossreview.md): S4 wingnut (skirt r 95.14 in the sweep band r 115, 19.86; wings off the plane), collet and collet_105 (foot r 66.99 in the register band r 67.29, 0.30), base_plate (crop u +-130 in +-304, 174.00); S1 r9 wingnut (19.86, wings not drawn) and collet (0.30), each the true part; S6 r1 (Topologist 1.5 (e), step1.5_topologist_crossreview.md): ring in both section Axes (true cut, housing and lobe their own rows, 82.00 / 32.00), hanger_210_270 and hanger_90_150 (centreline stand-ins of the 42.4 tube, 21.07 / 12.55), the six inset pinions (toe 6.08, hub D30 18.00), liftmotor_c 8.70 and liftmotor_a, _b 1.01 in the inset, stabilizer_ring inset chord 0.11 at theta 270; S3 r10 base_plate (crop +-239, 65.00) and ring (as S6); S4 r3 detail D repeats collet, collet_105 (0.30) and wingnut (19.86) |
```
