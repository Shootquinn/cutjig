# Step 12.4 cross-review (sub-step 4 build, Rerun: floor contact)

## The Loftsman

Frame: column-local s radial from the drill axis, t tangential, z_S vertical. R = `frame_upper.radius` 290. Sources: `out/solids_*.json` col_box and bbox (MEASURED), `floor_base.py` / `floor_base.json` (DERIVED), sums mine.

| # | Item | Result |
|---|---|---|
| L1 | Inboard rail placement | SOUND. Column s 260 to 320 = R ± 30; rail_x and rail_low_x s 245 to 260 = R - 45 to R - 30, t ±7.5, on the inboard face at every pose. Block s 232 to 255.7: 260 - 232 = 28 = `guide.carriage_height`, H1 gap 4.30 to the column (clash G 4.3). |
| L2 | Stroke in closed form | SOUND. travel = z_carriage,bot(load) - (z_anchor,top + g) = 1767.94 - (1132.94 + 10) = 625.00; tip load 1007.84 - capture_end 382.84 = 625.00; start 882.84 - 382.84 = 500.00 = capture. Rail lengths close: upper 630 + 61.4 + 2 x 5 = 701.4, lower 630 + 122.8 + 2 x 5 = 762.8; both carriages hold 5.00 to each rail end at top_stop and capture_end. |
| L3 | R2-6 propagation to R 290 | SOUND, one edit. Column, tie posts s 260 to 320; tie plate r 326 against the column corner radius sqrt(320² + 30²) = 321.40, cover 4.60; foot plates s 185 to 395 centred on 290, member end r 395 flush; descent arms s 173.76 to 310 = R + 20 on the side faces (t 30 to 110.96); descent stops s 171 to 202. Ring ears: rows superseded and absent. **Edit:** `ring.ear_s_out` 307 and `ring.ear_theta_offset` 11.31 are NO ROLE keys but appear in the layout Sean-owned table as "ring geometry at R 290 (R2-6)"; label them NO ROLE there. |
| L4 | Printed brackets, 300 envelope, print axis | SOUND, one edit. obb: top 119.4 x 42.0 x 80.4, printer Z = column e_r (42 tall); bottom 107.0 x 119.4 x 295.7, printer Z = e_r, the 295.7 world-z length in the bed plane, 4.3 under 300; foot gussets 130 x 50 x 100, printer Z = e_t; node wedges printer Z = world z, 60 tall. Wedge plan from legs 100 at the corner angle: acute 2·100·sin 30 x 100·cos 30 = 100 x 86.6, obtuse 2·100·sin 60 x 100·cos 60 = 173.2 x 50; the build matches. **Edit:** layout `## Brackets (R2-8)` part table still lists node_bracket_obtuse 60 x 86.6 x 150 and both wedge rows "(deleted, free-standing: welded node)"; replace with 173.2 x 50 x 60 and 100 x 86.6 x 60, printed. |
| L5 | Drawn extent short of real extent | One edit. **M4 block bolts:** the flange sits s 222 to 232 on the HGH15CA face, 10.00 from the screw (s 212). The 4 x M4 per block (B 26, C 26: heads at t ±13) are not drawn; an SHCS head (D 7, k 4) on the flange inboard face reaches s 218 and lies sqrt((218 - 205)² + (13 - 3.5)²) - 7 = **9.10** from the screw surface, under g_min 10, top and bottom brackets, every pose. **Edit:** counterbore the M4 heads 4.5 deep in the 10 flange (gap returns to 10.0). Link rods: drawn ring underside to stabilizer top; the lower nut below z 1091.34 at r 150, link azimuths 60° off the columns, has nothing within 57 (drill_head r 88.9; brackets end at t 59.7 against the rod's t 130). Foot bolts (not modelled, fastener rule): heads at s 200, 230, 350, 380, t ±15, z 70 to 78; nearest neighbours gusset (t 30) 8.5, stab carriage at capture_end 97 above; clear. Gusset nuts under the plate overhang: z ≥ 50, floor clear. |
| L6 | Floor-contact model | **Fails on the load application point.** Detail below. |

### L6

Mechanics of `floor_base.py` as written: supports at s -90, 0, +90 under each foot on the arm (r 200, 290, 380, inside the plate s 185 to 395); compression-only by active set with re-entry on penetration; Coulomb cap mu N at the foot centre, friction opposed to slip; secant from the weight-only state; 30° sweep at every pose and 5° at the worst, which lands on the analytic extremes (load pointing away from a foot: 90, 210, 330). Mass 66.0 + 3 x 19.7 + 7.7 = 132.8 kg; tube 896 x 1965.4 x 7.85e-6 = 13.82 kg. All sound for the load as posed.

Hand re-derivation, least foot load (ring path, top_stop, 210°). Body node h = 1803.64, stand node z 30; couple M = 100 x 1773.64 = 177 364 N mm, carried by the floor. Point feet at R: ΔN_b = M / (1.5 R) = 177 364 / 435 = 407.7 N, leaving 432.2 - 407.7 = **24.5 N**. Rigid base on all nine points: Σ(p·u)² = 268 500 + 2 x 67 125 = 402 750 mm², ΔN_b = M x 870 / 402 750 = 383.1 N, leaving **49.1 N**. The reported 31.6 N lies inside [24.5, 49.1]. It follows. The margin on load is 6 to 13 %: foot b lifts at 106 to 113 N side load against the 100 N design load.

The load pair puts -F at the stand node with no moment. The cutting reaction acts on the core at the cutter; the collet carries it to the stand node as -F and a moment F·L_c, L_c from the stand node to the cut (core 0.5 m, gameplan load table: "21.2 N at the top of a 0.5 m core"). The model drops that moment, so the whole couple F·(h - 30) goes to the floor and the hub never bends. It also measures the stand node's translation; the core tip moves with the hub rotation times L_c. Same model, moment added at the stand node, stiffness at the core tip (top_stop, worst of 24 directions):

| Path, band | L_c 0 (as reported) | L_c 300 | L_c 500 | Least foot at L_c 500 |
|---|---|---|---|---|
| ring, nominal | 0.1738 | 0.1211 | 0.0765 | 206.9 N |
| ring, low | 0.1535 | 0.0755 | 0.0388 | 227.6 N |
| stabilizer, nominal | 0.2504 | 0.1631 | 0.0913 | 390.4 N |

Ring nominal at L_c 500 by pose: load 0.0766, start 0.0793, capture_end 0.0927. Every pose fails 0.143. Uplift improves (the floor sees only F·(h - z_cut)), so the 31.6 N figure is conservative; the stiffness figures are not. This is the 0.0084 free_base mechanism returning through the core: the hub rotation under F·L_c, crossing the node wedges and arm bending.

Floor contact along every member bottom and the hub (50 more compression-only points, same k) does not rescue it: ring nominal 0.1410 at L_c 300, 0.0854 at L_c 500; low band 0.0891, 0.0436.

**Edit (L6):** apply the core moment at the stand node and score at the core tip for L_c over the capture; draw the floor contact set the model uses (T5 pads); then size the hub stiffener to 0.143 at the low band (stand pad tied to all three members, printed braces from the stand node to the arms, or the spare 30 x 30 as hub ties). Re-issue `guide.k_frame_ring`, `guide.k_frame_stab` and `base.uplift_check`.

**Verdict: WITHHOLD.** Failing number: ring-to-frame 0.0765 N/um nominal, 0.0388 low band, at the core tip with L_c 500 (0.1211 / 0.0755 at L_c 300), against 0.143. L1 to L5 sign with the three edits above.

## The Topologist

| # | Item | Result |
|---|---|---|
| T1 | Contact classes of the new pairs | SOUND, one edit. top_bracket / ring C, face z_S = ring underside, bracket on the -z side; top_bracket / carriage C, face s 232, bracket on the -s side; bottom_bracket / stabilizer_ring C and / stab_carriage C, same sides; carriage / rail and stab_carriage / rail_low N (block channel not drawn, 9854.7 and 19709.4 mm³, n_table); carriage / frame_upper G 4.3; screw stack / rail G 10: anchor 13.0, nut_housing 15.0 (columns a, b; column c pairs fall outside the 10 prefilter at box gaps 12 and 15); node wedge / base member C on all 8 leg faces; foot_gusset / frame_upper C and / foot_plate C (12 pairs), / base_member F ok, d 10.00 across the plate; foot_plate / base_member C, / frame_upper C; stand_node / base_member_a, b, c C. **Edit:** stand_node / node_bracket_acute_a, _b, obtuse_a, _b classify F at d 0.00, V 0 (undeclared): the pad underside z_S 60 is coplanar with the wedge tops. Declare C in the s2 neighbours (the pad bears on them), or drop the wedge tops 1 under the pad. |
| T2 | R1 rows removed by R2 | SOUND. DELETE holds 20 ids; R1 minus rebuild = the same 20; none in any pose. The SHS arms, foot_flange_x, foot_anchor_x and spacer tubes were never R1 rows: they are absent from the 45 design rows, from all five poses and from not_modelled. |
| T3 | Changes from R1 causes | **Edit.** 322 rows (115 removed, 207 added), every row has a cause, 22 removed rows carry the wrong one: 10 base_frame pairs read "moved outside the 10 mm prefilter" or "new or re-laid foot_plate_x" (cause: base_frame deleted, R2-7); 10 ring_ear_x pairs read the same (cause: ring_ear_x superseded, Detail 12.4 R2); 2 receiver_spigot pairs (cause: deleted, Design Notes 28). The cause rule tests stab_* and receiver_seat* against DELETE and misses base_frame, ring_ear_* and receiver_spigot. Test every DELETE id. |
| T4 | Screw stack on the inboard half-space of each rail plane | SOUND, no side-face fallback. Sign of s - 245 (n = e_r of the column) at every pose: anchor and bracket_anchor -12, nut_housing and stop_sleeve -15, nut, guide, liftmotor, coupling_sleeve -19, bearings -27, screw -33. Fixed parts on the +s side are z-disjoint from both runs: bracket_guide z_S 1893.5 to 1923.5 (54.2 above the upper run); the load-cell set z_S 948.94 to 1072.94 (16.2 above the lower run, 65.0 below the upper). |
| T5 | Floor plane z_S = 0 | **Edit.** No part crosses below 0 (min z_S 0.000, five poses). The foot plates do not lie on the floor: their undersides are z_S 60.0, in C with the member tops. The parts on z_S = 0 are base_member_a, b, c (full length) and the four node wedges. `floor_base.py` puts the floor at 9 points under the feet, and `base.floor_contact` says the same; the geometry puts the hub and every arm span on the floor too. The model's contact set and the drawn contact set differ. Add a floor pad 2 thick under each member at its foot (210 along) so the drawn contact set is the modelled one and the hub stands 2 above the floor; full-length contact moves the L6 ring number only 0.0765 to 0.0854. |

**Verdict: SIGN WITH EDITS (3: T1, T3, T5).**

Word count (excluding tables, by script): 609 words.
