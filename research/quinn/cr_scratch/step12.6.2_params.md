# Step 12.6.2 params keys, F11 sizes, free-body fixes (The Engineer, 2026-12-10)

Outputs: `params.yaml` (te_ block appended after Sean's `top_guide`/`tower` sections on the 2fee144 tree, his `collet.top_wall_floor` lines untouched; `ring.support_box_holes` and `ring.support_box_hole_d` status DERIVED, source te_box keys, values unchanged), `build_parts/te_keys.py` (`DERIVED` 39 formulas, `SOURCES` 66 rows). Generator: scratch only; the block is plain YAML in the file's flow form.

## Corrections to the brief

1. **te_race.web_min 6.05 / 7.00.** Those are vertical drops from the V apex to the root cone at r 151 (recomputed 6.04 / 6.99). The least web, which TE-G10 measures (segment distance from the root cone to the flank segments), is the perpendicular from the V apex: **5.9235 drill, 6.8542 iris** (DERIVED: root cone through the pitch apex, heel root = heel pitch + dedendum 5.7733 on the back-cone normal). The flanks run away from the root cone on both sides of the apex. Key set to the least web.
2. **te_bevel.od 336.64** is 336.6361 to 2 places (Gleason a_G 1.9347). Stored 336.6361 so TE-P6 recomputes within 1e-3.
3. **Blank 22.5.** The toe tip computes to z_F -10.505 (drill) and 38.414 (iris): teeth span 22.505 / 22.504. Blank set 22.5 DECLARED on the BC band; the 0.005 toe-tip corner falls outside it, below print resolution.
4. **Upper apex 22.46** is 22.4605; centre 13.4803. No change.
5. **Rod clearance Ø20.5** gives 1.01 radial over the 18.475 corners (brief: 1.0).
6. **Input planet pins.** BC keeps the input retainers on M4 screws into the pin end. ISO 8734 m6 dowels are through-hardened and cannot be tapped. Input pins set to ISO 2338 m6 Ø16 x 40 (unhardened, m6 ground), tapped M4 x 10 in the basement. Output pins ISO 8734 Ø20 x 45 hardened, untapped (straddled by te_carrier_out_top).
7. **Planet pin lengths.** Output: -66.10 top with the BC 10 shank needs 46.2; stock 45, blind hole 8.8 in te_spider_out (floor 3.2). Input: 41.2 needed; stock 40 with the bottom held at -57.40, blind hole 8.8 in te_spider_in (top skin 3.2).
8. **Barrel dowel 44.5 → stock 45.** Flush at the cup OD, hole depth 45.0 to r 73.0: the tip ends 0.025 past the barrel ID face, into the bonded PTFE sleeve's outer face (bore face untouched). BC assembly 12 drill stop moves from r 73.5 to r 73.0. Ring pins 12 stock, hole 12 flush.
9. **NEMA 17 rear keep-out is 35, not 14.** Detail's r 340.83 = 257.83 + 48 + 35.
10. **F2 inner pair fails the access rule** (section F2 below); the Detail default ("inner pair used if it meets the rule") does not apply.
11. **te_sun.seat_*** carry value null, status MEASURED, source the PSRU STEP; 12.6.3 fills them.

## Key table summary

210 te_ leaves: DECLARED 147, DERIVED 39, MEASURED 13, ASSUMED 11. Every DERIVED leaf has a formula in `te_keys.DERIVED`; every SOURCES row matches its file within its decimals.

| Section | Keys set | Notes |
|---|---|---|
| te_bevel | m 3.5, z 96/16, α 20, Σ 90, face 30; pitch_d, δ_p 9.4623, δ_g 80.5377, A 170.3174, Z_v 16.2207 / 583.9466, a_g 1.9347, a_p 5.0653, h 7.708, dedendum_g 5.7733, od 336.6361 (DERIVED); K 0 (DECLARED), backlash 0.30 (ASSUMED, LO 1); heel_back 16, iris_underside_z 15.91; heel pitch -4.00 / 31.91, apex -32.00 / 59.91, face apex = pitch apex (DERIVED); blank 22.5 / 22.5; print_allowance 0; iris_flange_disc/hub; iris_flange_dowel_* (F5) | stack DERIVED from t_f 12 and back 16 (LR6 s3) |
| te_flange | z_mount 0, t 12, z_top 12 (DERIVED); pilot skirt [236, 248, 4]; bolt hole 6.6, counterbore [11, 6] (heads flush z_F 12) | F1 |
| te_pinion | z 16; section [39.61, 65.99]; bore 12; hub 30; azimuths [90, 210, 330] both sets; torque feature cross pin Ø3 x 28 at r 173.08; shaft Ø12, r [137.72, 230.83], l 93.11 (DERIVED) | F11 sizes |
| te_race | ball 12.7, n 74, spares 8, apex_r 151, pitch_d 302; groove 90 deg (MEASURED, CD); lower depth 7.5 → apex 4.50; centre 13.4803; upper apex 22.4605; upper depth 6.5505; face gap 3.91; web_min [5.9235, 6.8542] | no insert key |
| te_box | r [178.83, 257.83], z [-76, 84.06], half_w 36, print orientation (side wall); bolt_hole_d 6.6; nut_pockets [10.2, 5.4]; nut_floor 4; **pad_r_out 262**; pad_half_w 36; pad_t 13; bushing_tube [178.83, 218.83]; bushings (12 x 16 x 10, flange 22 x 1.5, ASSUMED); couplings D25 x 30 r [220.83, 250.83], bores 12-8 (ASSUMED) and 12-5; motor face 257.83, wall 6; NEMA 23: 23HS30-3004S, body 76, sq 57.2, bolt square 47.14, pilot 38.1 x 1.6, rear keep-out 14, lead box [20, 57.2, 35]; NEMA 17: 17HS19-2004S1, body 48, sq 42.3, bolt square 31, pilot 22 x 2, rear keep-out 35 | F2, F3; tube wall and rib section set at 12.6.4 |
| te_backcap | length 128.5, od 236, upper wall r [103, 118]; bolt_pcd 221.0 (DERIVED); 12 bolts from 0 deg every 30; nut_z -25 (nut bearing face, nut -30.2 to -25.0); nut pocket [10.2, 5.4]; dowels barrel Ø4 x 45 hole 45 at z -123.5, 30 + 60n; ring pins Ø4 x 12 hole 12 at z -80.30 / -48.20, 90/210/330; PTFE 2.0; profile source back_cap_section.json | F1; no shim key |
| te_psru | ring_count 2; m_t 2.0, β 21.5, m_n 1.8608, α_n 20; z and n per stage (MEASURED, PG); centres 80 / 60 (DERIVED); spiders Ø192 x 12 (z -26.20 to -14.20), Ø168 x 12 (z -114.30 to -102.30); carrier_r [30, 92], carrier_z [-71.10, -66.10], 3 CSK M5, nut pocket [8.2, 4.9] top z -75.10; posts Ø16 r 80 at 90/210/330, z [-102.30, -71.10]; pins out Ø20 x 45 top -66.10 hole 8.8; in Ø16 x 40 bottom -57.40 hole 8.8, tap M4 x 10; planet bores 16 / 20 | F4; no te_psru key names a sun except z_sun_in/out |
| te_sun | socket_af 16 (DERIVED = te_rod.af); socket_top_z -27.20; floor_gap 2.0; socket_floor -51.33, engagement 22.13 (DERIVED); clear_d 19.5 to z -19.20; journal_top_d 25; bushing ID upper 25, lower 14.8; suns_integral true; envelope [124, 94]; seat_angle, seat_d, seat_z (MEASURED, null until 12.6.3) | F6; no shim or float key; upper bushing OD, flange and spider counterbore set at 12.6.3 |
| te_rod | af 16 (DECLARED, human 2026-12-10); length 81.24; top_z 31.91; corner_d 18.4752 (DERIVED); clear bore 20.5; cross pin Ø3 x 28 at z 19.91; stock text | |
| te_fast | box bolt M6 x 25, head 6; flange bolt M6 x 40 (tip z -34.0); carrier M5 x 16 CSK; input retainer M4 x 10; NEMA 23 M5 x 20 + nut (ASSUMED, flange thickness not on file); NEMA 17 M3 x 10 (ASSUMED, thread depth not on file); ISO 4032 M6 / M5 nuts; ISO 4762 M6 head; 24 M6 nuts | |
| te_join | ring_underside_zF -88; ring_top_zF -76 (DERIVED from ring.thickness); lobes [90, 210, 330]; link_socket_r_in 125 (MEASURED, link_socket.json); min_gap_moving 7.0 (DERIVED: 125 - 236 / 2, SE 3 first case) | |

`ring.support_box_holes` [[238, ±25], [252, ±25]] and `ring.support_box_hole_d` 6.6: values unchanged; status DERIVED; source names te_box.bolt_hole_d, te_box.pad_r_out, te_fast.box_bolt_d; "working value" text removed.

## F2 box bolts: pad to the lobe outline, four existing holes

Rule (human: "just put the bolts somewhere we can get to them when fixing stuff"; Sean `access.*`): each head reachable with a hand tool, top end installed: head clear radius ≥ 25, a 150 key arm free over a contiguous 60 deg sector. Heads are under the lobe (z_F -88 to -94); nuts are captive in box pad pockets and take no tool.

Read against Sean's start-pose solids in `parts_cache/step8/*.json` (bboxes; the 90 deg lobe is axis-aligned, so its numbers are exact for the rectangular socket) and the back cap r 118:

| Hole (lobe frame r, t) | Nearest solid in the head band | Head clear radius | Free key sector (bbox, conservative) |
|---|---|---|---|
| inner pair (190, ±25) | link_socket_*_top outer face r 175 | **15.0 < 25: fails** | 190 deg at lobe 90 |
| existing (238, ±25) | link_socket_*_top | 63.0 | ≥ 207 deg |
| existing (252, ±25) | link_socket_*_top | 77.0 | ≥ 226 deg |

The link sockets hang directly under the ring at every lobe azimuth (r 125 to 175, x ±55, 45 deep), so a socket or hex key cannot seat on a head at r 190. Choice: option (ii), `te_box.pad_r_out` 262. The box base pad runs from the box inner end to the lobe outline on the four existing holes, M6 x 25 from under the lobe into captive nuts in pad pockets (pad 13, nut floor 4, compression). The 54.2 lift arm stays and runs through the side walls and the bushing-tube rib in the layer plane with the box printed on a side wall (LR2 F2 (ii), F3). TE-K5 measures the access at 12.6.6.

No new holes in Sean's ring: nothing for the drilling template, no change for Sean beyond the status and source text on his two ring keys.

## LR2 F1 to F6 as set

| Fix | Keys |
|---|---|
| F1 flange to cup | te_backcap.bolt_pcd 221.0 (r 110.5 on the side wall r 103 to 118), bolt_n 12, bolt_theta0 0, nut_z -25.0, nut_pocket [10.2, 5.4], bolt_hole_d 6.6; te_flange.bolt_cbore [11, 6]; te_fast.flange_bolt_l 40 |
| F2 box base | te_box.nut_pockets [10.2, 5.4], nut_floor 4, pad_r_out 262, pad_half_w 36, pad_t 13; te_fast.box_bolt_l 25; no ring_holes_inner key |
| F3 bushing seats | te_box.bushing_tube [178.83, 218.83], bushing_per_tube 2, print_orientation side wall |
| F4 output straddle | te_psru.carrier_r, carrier_z, carrier_screw_n, carrier_nut_pocket, post_d, post_r, post_theta, post_z, pin_out_* (top -66.10); te_fast.carrier_screw_l 16; output retainers deleted |
| F5 iris flange torque | te_bevel.iris_flange_dowel_d 4, _l 12, _n 6, _r 120, _theta 30 + 60n, _depth_bevel 6, _depth_flange 8 (through the disc) |
| F6 one-piece sun shaft | te_sun.suns_integral true, envelope [124, 94]; no te_psru sun member |

No te_ key or section names an insert.

## Amendment proposals for the Software Engineer

1. **test_params_bom.py goes red on the te_ block (16 new reds; baseline 1, P7_keys_the_cad_tests_read, pre-existing).** Cause: (a) `common.STATUSES` lacks MEASURED, so `validate_params` reports 13 te_ MEASURED leaves (te_sun.seat_* are forced MEASURED by TE-P7), and every P test asserting `validate_params(params) == []` fails, plus P2 status counts (995 vs 982); (b) `test_P7_every_assumed_or_declared_listed` wants every ASSUMED / DECLARED leaf in its register (159 te_ rows absent). Proposal: add "MEASURED" to `common.STATUSES` (one line, `build_parts/common.py`), or have test_params_bom skip `te_` sections; and exclude `te_` sections from the P7 register (TE-P2 holds their form). A2 covered TE-P1 only. Not edited here.
2. **TE-G1 to TE-G8, TE-G10 red on ModuleNotFoundError** (`build_parts.te_geo_bevel`, `build_parts.te_geo_psru`): the 5f52579 `te_geometry.py` aggregator imports lane modules not yet on disk, so these do not print MISSING. Proposal: the aggregator (or `mod()`) returns None when a lane module is absent, so the stated red reason stays "MISSING (12.6.3)". Owner 12.6.3.
3. **Sean's 6515b67 params lines.** TE-P4 reads only `quinn:` commits and TE-H1 only the two ring keys, so Sean's `collet.top_wall_floor` does not fire either test. No amendment needed now. If a later check diffs whole sections against BASE_SHA, move the base to the 12.6.2 commit or exclude non-`quinn:` commits.
4. No key rename.

## Test counts

- `python -m pytest tests/test_topend.py -m s2 -q`: **16 passed** (TE-P1 to TE-P7, TE-F1, TE-H1 and their controls), 110 deselected.
- `python -m pytest tests/test_topend.py -q`: **73 passed, 53 failed.** 44 red say MISSING, each naming 12.6.3 to 12.6.8; 9 (TE-G1 to G8, G10) red on ModuleNotFoundError from the 12.6.3 aggregator (amendment 2). Every ctrl_ passes.
- `python -m pytest tests -q --co`: 5415 collected, no collection error.
- `tests/test_params_bom.py`: 17 failed, 196 passed (baseline 1 failed; amendment 1).

## 12.6.3 key merge

Merged from `step12.6.3_key_proposals_bevel.md`, `_backcap.md`, `_psru.md` into the te_ block; `build_parts/te_keys.py` updated in step (4 new DERIVED formulas, seat SOURCES rows name the probe field). The te_ block is regenerated in place; Sean's sections and the two ring keys are unchanged by the merge.

| Lane | Keys added or changed |
|---|---|
| bevel | te_bevel.tool_ext_end 1.0, tool_ext_tip 0.5 (DECLARED); seam_theta 1.875 (DERIVED, 180 / z_gear) |
| back cap | te_backcap.lower_wall_r, shoulder_z, aft_t, plate_t, plate_floor_t, plate_bore_d, socket_d, socket_depth, spacer_r, spacer_lower_z, spacer_mid_z, ptfe_aft_d, ptfe_bottom_d (DECLARED); bolt_hole_z_bottom -34.4, nut_pocket_r_in 104.611 (DERIVED); wall_min 1.2 (ASSUMED) |
| PSRU | te_sun.seat_angle 90.0, seat_d 25.0, seat_z -102.30 (MEASURED, PSRU source STEP via `step12.6.3_psru/sun_seat_probe.json`; seat on the **output** spider cone, source text corrected from "input"); te_sun.seat_nose 2.5, seat_depth 3.0, waist_d 32.0 (DECLARED); hub_bottom_z -101.30 (MEASURED); thrust_washer_upper [25.5, 40, 1.0], bushing_upper [25, 30, 7] (ASSUMED); te_psru.step_to_zF -100.535 (DERIVED, hub_bottom_z - PG out sun z[0]); planet_theta_out, planet_theta_in (MEASURED); x 0, tool_ext 1.0, root_fillet 0.465, carrier_nut_z -108.30 (DECLARED); backlash 0.30 (ASSUMED); carrier_nut_pocket moved to the te_spider_out rim; te_fast.carrier_screw_l 16 → 45 (F-P1) |

Held until the Topologist rules (`step12.6.3_topologist_crossreview.md`): deletion of te_sun.bushing_lower_id and the lower bushing (stays 14.8 in params), and te_sun.envelope [124, 85.6] (it follows the same lower-journal deletion; stays [124, 94]). The back-cap 0.20 gaps are held too; no proposal key touches them. The PARTS removal of te_sun_bushing_lower is an A8 amendment for the Software Engineer.

Checks after the merge:
- `python -m pytest tests/test_topend.py -q -m "s2 or s3"`: 35 passed, 1 failed (TE-G9 MISSING, the Topologist cross-review, 12.6.3).
- `te_geo_bevel.py`, `te_geo_backcap.py`, `te_geo_psru.py`: 0 FALLBACK lines each. `te_geo_backcap.py` still builds from its internal BC dict; the new te_backcap keys are in params for it to read.

## 12.6.3 key merge 2 (bevel lane revision, Topologist rulings)

- te_bevel.seam_theta 1.875 → **16.875** (DERIVED, `180 / z_gear + 4 x 360 / z_gear`): 1.875 lay inside the θ 0 Ø11 counterbore (Topologist bevel FIX 1). te_keys.DERIVED updated.
- te_bevel.iris_bore_r 114.0 (DECLARED, BC; Topologist bevel FIX 2). te_pinion.cross_pin_psi 90.0 (DECLARED; Topologist bevel FIX 4).
- Topologist ruled the lower sun bushing deletion valid: te_sun.bushing_lower_id deleted; te_sun.envelope [124, 94] → [124, 85.6] (shaft z_F -104.80 to -19.20, seat cone is the lower bearing).
- Back-cap 0.20 gaps: ruled running clearance (0.40 end float). No key change; no shim key.
- Not merged (second merge, after the PSRU lane fixes): te_psru.ring_out_z, ring_in_z, ring_od, blank_ext_r, seam_theta, and carrier_nut_z -108.30 → -107.30 with its pocket band.

Checks: `-m "s2 or s3"` 36 passed (TE-G9 now green); `te_geo_bevel.py` prints 0 KEYCHANGE and 0 FALLBACK lines.

### Amendment proposal for the Software Engineer (A8 registry)

Remove `te_sun_bushing_lower` from `PARTS` in the `tests/test_topend.py` docstring and registry. The lower D14.8 journal and its bushing are deleted: the sun's cone seat on the output spider is its lower radial and axial bearing (PSRU lane C2; Topologist ruling in `step12.6.3_topologist_crossreview.md`; te_sun.bushing_lower_id removed from params). Any TE-B2 part-id set or bom check that lists it moves with it. The 1.0 sun thrust washer at z_F -102.30 to -101.30 also leaves the stack; `te_thrust_washer` stays in PARTS for the planet washers and the upper PTFE washer.

## Key merge 3 (PSRU r2, Topologist PSRU items, 12.6.4 lanes B1 and B2)

- Topologist PSRU items: te_psru.ring_out_z [-88.30, -72.30], ring_in_z [-56.20, -40.20], ring_od 220.0, blank_ext_r 0.5, seam_theta 0.0; carrier_nut_z -108.30 → **-107.30**, carrier_nut_pocket band z_F -109.75 to -104.85 (all DECLARED).
- PSRU Revision r2: te_sun.waist_d 32 → **52** (D32 neck z_F -72.30 to -72.00 in its source); seat_depth source gains the floor, throat and counterbore. The sun +Z tie: te_sun.tie_screw [5, 50] (M5 x 50, on hand), tie_nut_z -64.0 (pocket in the waist at θ 180), tie_throat [6.0, -107.30], tie_counterbore_d 13.0, tie_hole_d 5.5 (DECLARED); tie_ptfe [5.5, 12.0, 1.0] (ASSUMED, sheet thickness not on file).
- Lane B1: te_box.side_wall_t 6, tube_wall 6, rib_t 10, bulkhead [178.83, 188.83], window [4, 15], n23_hole_d 5.5, n17_hole_d 3.4, nut_slot_dir t (DECLARED); mount_split_z 17.68 (DERIVED, new te_keys formula); coupling_split 15, n23_shaft [8, 21], n17_shaft [5, 24], n23_mass 1.15 kg, n17_mass 0.39 kg (ASSUMED).
- Lane B2: te_rod.corner_theta0 30; te_psru.carrier_screw_hole_d 5.5, carrier_csk [10.4, 90], pin_in_tap_drill 3.3, retainer_in [22, 2, 4.5] (DECLARED); thrust_washers rows (ASSUMED); te_fast.m4_head [7, 4], m5_csk_head_d 10.0 (DECLARED).
- New section te_mass.density {PETG 1.27, CF_PC 1.2, steel 7.85, aluminium 2.70, bronze_sintered 7.0, PTFE 2.20} g/cm3 (ASSUMED). Bronze: B1 proposed 8.8, B2 7.0; the bushings are sintered bronze (BC), so 7.0. CF_PC 1.2 was added because neither lane proposed it and the bevels and pinions need it; the lanes should read `CF_PC`.
- **Conflict flag, pinion cross pin:** te_pinion.cross_pin_psi 90 (Topologist bevel FIX 4: pin axis along w2, 75.5 deg clear of the revolve seam at ψ 0) and te_pinion.cross_pin_dir "t" (lane B1: pin horizontal along t; the stub cross hole is built that way) are both on file. Whether w2 at ψ 90 is the t direction depends on the pinion frame; the pinion lane reconciles the clocking, and one key retires after that.
- PARTS notes for the Software Engineer: te_ptfe_washer gains the tie washer instance; the M5 x 50 and its nut go to te_fastener_heads and the BOM (12.6.4, 12.6.7).

Checks: `-m "s2 or s3"` 36 passed; `te_geo_psru.py` and `te_geo_bevel.py` print 0 KEYCHANGE and 0 FALLBACK lines.

## Key merge 4 (Topologist tie FIX, cross-review r2 finding 1)

- te_sun.tie_nut [8.0, 5.0] (new, DECLARED): DIN 985 M5 nylon-insert nut (s, h). Replaces the ISO 4032 plain nut; prevailing torque locks the tie screw to the sun.
- te_sun.tie_nut_z -64.0 → **-63.95** (DECLARED): nut z_F -66.45 to -61.45; waist pocket 8.2 wide x 5.2 high, z_F -66.45 to -61.25; tip -58.30 is 3.15 past the nut; pocket roof 9.92 below the socket floor.

Checks: `-m "s2 or s3"` 36 passed; `te_geo_psru.py` prints 0 KEYCHANGE and 0 FALLBACK lines.

## Key merge 5 (12.6.4 lanes C1, C2; C2-1 free-body fix)

- Lane C1: te_backcap.seam_deg 15.0, tool_overrun 1.0 (DECLARED); te_mass.petg 1.27 (ASSUMED).
- Lane C2: te_mass.cf_pc 1.20 (ASSUMED; te_mass.density CF_PC 1.20 stands); te_pinion.hub_z [168.83, 177.33] (DERIVED: hub face = shaft_r[0] + section[0], hub centred on cross_pin_r); te_bevel.tooth_count_shell (DECLARED, the TE-B7 shell).
- te_pinion.cross_pin_dir "t" now agrees with te_pinion.cross_pin_psi 90: w2 lies along ±t at every lobe (C2 reconciliation). The merge 3 conflict flag is closed.
- **C2-1 free-body fix as keys.** Torque now enters the pinion over the whole tooth band through a flat on the stub and a matching D bore. The Ø3 cross pin keeps axial location only. Sizes follow from the stub diameter and the pinion hub, with no stress arithmetic:

| Key | Value | Status | Basis |
|---|---|---|---|
| te_pinion.shaft_flat_depth | 1.0 | DERIVED | shaft_d / 12: D-shaft proportion, across-flat 11.0 on the Ø12 ground stub; milled in the basement |
| te_pinion.shaft_flat_r | [137.72, 168.83] | DERIVED | [shaft_r[0], hub_z[0]]: toe tip to hub start, under the tooth band only. The cross pin (r 173.08) and the bushing journals (from 177.33) stay on round bar |
| te_pinion.shaft_flat_l | 31.11 | DERIVED | shaft_flat_r[1] - shaft_flat_r[0] |
| te_pinion.bore_across_flat | 11.0 | DERIVED | bore_d - shaft_flat_depth over the same band; round bore_d 12 through the hub |

Lanes B1 (te_stub_shaft flat) and C2 (te_pinion D bore) read these keys.

Check: `-m "s2 or s3"` 36 passed.

## Key merge 6 (12.6.4 lane C3)

- te_psru.post_z [-102.30, -71.10] → **[-114.30, -71.10]** (DECLARED, C3-1): the D16 posts at r 80 reach r 88, past the r 84 spider disc. Each post now runs from the spider underside on the bed to the carrier ring underside, so no post layer starts in air.
- te_psru.carrier_nut_pocket_r [75.381, 89.0] (DERIVED: inner end at the M5 nut corner post_r - s / sqrt 3, outer end post OD + tool_overrun; new te_keys formula). Replaces the 12.6.3 "from r 75.4", which interfered 0.019 with the nut corner.
- te_psru.tool_overrun 1.0, ring_pin_floor "flat" (DECLARED); planet_hub_out [29.40, -101.30, -88.30], planet_hub_in [15.52, -40.20, -27.20] (MEASURED, PG); te_sun.tie_nut_pocket [8.2, 5.2, 4.7] (DECLARED). te_geo_psru.tie() still draws the pocket 4.9 tall; the build reads the keys (PSRU lane to align).

Check: `-m "s2 or s3"` 36 passed.

## Key merge 7 (12.6.4 Designer completeness fixes 1 to 3)

- Lane B1 (fix 3, motor-wall M5 nut pockets and motor envelope clearance): te_box.n23_nut_pocket [8.2, 4.9], n23_boss [7.0, 7.0], boss_snap 2.0 (DECLARED); n23_flange_t 5.0, n23_head_relief [10.0, 10.0], n17_tap_relief_depth 4.5 (ASSUMED). Tags as proposed. The file tags 3 of the 6 ASSUMED; the brief said 4.
- Lane B2 (fixes 1 and 2): te_fast.m3_head [5.5, 3.0] (DECLARED). te_box.n23_nut_seat was proposed "PENDING lane B1". PENDING is not a te_ status, so it is entered as [251.83, 90.0] (mm, deg; DECLARED): the floor radius is the lane B1 pocket floor (motor wall inner face) and the clocking is the lane B2 default, corners along t. The pinion cross pins and the box-pad nut proxies read existing keys only.

Check: `-m s2` green (16 passed).

## Key merge 7 correction

`te_box.n23_nut_seat` changed from [251.83, 90.0] to [251.83, 0.0] (mm, deg), DECLARED. Entry [1] is the hex corner clocking in the lobe frame: 0.0 puts the corners on z, matching B1's pocket (fix 3) and pd_te_fastener_heads N23_NUT_CORNER_DEG 0. The 90.0 entry was B2's corners-along-t placeholder. Source: step12.6.4_key_proposals_b2.md, correction to merge 7. Radius 251.83 unchanged. `-m s2`: 16 passed.
