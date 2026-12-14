# Step 12.7 lane 11: closure audit (Engineer, 2026-12-13)

Read-only audit. Inputs: params.yaml (433 leaves with status ASSUMED; `grep -c ASSUMED` gives 448 because 15 DECLARED sources contain the word), parts_cache/step8 and parts_cache/topend records, release/*.md, release/topend/*.md, ASSEMBLY.md, report_assumptions.md, bom_purchased.md, bom_stock_allocation.md, step12.7 lane reports 1 to 9 and cleanup. "Live reader" means a module reached from a parts_cache record `module` plus step8_assemble / te_assemble / gen_release / gen_topend_release imports (83 modules).

## Summary

| Subsystem | A catalogue | B measure | C derived | D decision | E text / delete | In lane 8 / 10 | Total |
|---|---|---|---|---|---|---|---|
| Jig: params ASSUMED | 6 | 10 | 2 | 155 | 223 | - | 396 |
| Jig: stale DECLARED params, records, release, root docs, lane leftovers | 4 | 2 | 4 | 5 | 19 | - | 34 |
| Top end: params ASSUMED | 8 | 9 | 5 | 13 | 2 | (12 of these tagged) | 37 |
| Top end: stale DECLARED params, records, release, lane leftovers | 0 | 2 | 1 | 3 | 24 | 4 | 34 |
| **Total** | **18** | **23** | **12** | **176** | **268** | **4** | **501** |

Findings that change a purchase or a frame step:
1. NEMA 23 shaft. Quinn's cart has 3 x uxcell 12-to-6 couplings for the drill motors. The motor modelled is StepperOnline 23HS30-3004S. Retail listings for that motor give a D6.35 x 21 shaft with a 15 D-cut ([Tindie StepperOnline listing](https://tindie.com/products/stepperonline/nema-23-stepper-motor-19nm269ozin)). A 6.00 bore coupling does not go on a 6.35 shaft. Measure one motor shaft before the cart is ordered (B3). If it is 6.35, the cart line becomes 12-to-6.35 (1/4 in) couplings and `te_box.coupling_bores_drill` becomes [12.0, 6.35].
2. Rail cut. The cut list says "cut at 40, 240, 280, 480, 520, 720 from one factory end". That is right only from an end whose first hole is 20 from the end. The model (`guide.rail_bolt_end`, `pd_rail.py`) has 20 at one end and 40 at the other on an uncut 1200 (20 + 19 x 60 = 1160). Measured from the 40 end, the first cut at 40 goes through a hole centre. Measure E1 and E2 on one rail before cutting (B1). Rule: cut at E+20, E+220, E+260, E+460, E+500, E+700 from the end with the smaller end distance E (E = 20 gives the current numbers).
3. Screw support z 420 bolt row. Its grip is 17 (support flange t 30 to 44 = 14, plus the bracket base leg 3). An M6 x 20 leaves 3 past the column face. With the 2.2 slot lip and a 4 T-nut (both ASSUMED in `base.plywood_bolt`) that is under 1 thread turn of engagement. Use M6 x 25 (C2). Roll-in T-nuts go in after the frame is up, so the frame build does not wait on this.
4. No frame part needs a FreeCAD rebuild. The frame depends on text only: the rail-cut rule (B1/C4), the bracket screw length (C1), and the foot-saddle bolt rows. The release already uses Quinn's rows; `base.t_foot_bolt_rows` is stale.

## Itemized list: params.yaml (status ASSUMED)

### params.yaml, bucket A. Catalogue / datasheet

| Side | Key | Current | Closed value / action | Source string to write | Rebuild |
|---|---|---|---|---|---|
| JIG | `guide.block_bolt_hole` | 4.5 | 4.5 | ISO 273 medium series, M4 clearance 4.5 | no |
| JIG | `guide.rail_bolt_pitch` | 60 | 60 | HIWIN linear guideway catalogue, HGR15 hole pitch P 60 | no |
| JIG | `guide.carriage_length` | 61.4 | 61.4 | HIWIN linear guideway catalogue, HGH15CA block length L 61.4 | no |
| JIG | `jackscrew.lead` | 3 | 8 | ReliaBot RZ028-1000 listing: Tr10x8, pitch 2, 4 starts, lead 8 (jig2.drive.screw) | no |
| JIG | `jackscrew.thread_half_angle` | 15 | 15 deg | ISO 2904 / DIN 103 trapezoidal, 30 deg included | no |
| JIG | `ring.bracket_bolt_hole` | 5.5 | 5.5 | ISO 273 medium series, M5 clearance 5.5 | no |
| TE | `te_box.bushing_id` | 12.0 | 12.0 | uxcell flanged sintered bronze 12 x 16 x 15 (bought, listing title) | in lane 10 |
| TE | `te_box.bushing_od` | 16.0 | 16.0 | uxcell flanged sintered bronze 12 x 16 x 15 (bought, listing title) | in lane 10 |
| TE | `te_box.coupling_d` | 25.0 | 25.0 | uxcell 12-to-6 flexible coupling L30 x D25 (Quinn cart) | in lane 10 |
| TE | `te_box.coupling_l` | 30.0 | 30.0 | uxcell 12-to-6 flexible coupling L30 x D25 (Quinn cart) | in lane 10 |
| TE | `te_box.n17_shaft` | [5.0, 24.0] | [5.0, 24.0] | StepperOnline 17HS19-2004S1 datasheet DWG A0842: shaft D5 D-cut, 24 +-1 | no |
| TE | `te_box.n17_mass` | 0.39 | 0.40 | StepperOnline 17HS19-2004S1 manual: 0.88 lb (0.40 kg) | no |
| TE | `te_fast.n17_screw` | [3.0, 10.0] | [3.0, 10.0] | 17HS19-2004S1 datasheet DWG A0842: 4 x M3, thread depth 4.5 min; wall 6 + 4 = engagement 4 <= 4.5 | no |
| TE | `te_mass.pla` | 1.24 | 1.24 | Prusament PLA technical data sheet, 1.24 g/cm3 | no |

### params.yaml, bucket B. Measure on hand

| Side | Key | Current | Closed value / action | Source string to write | Rebuild |
|---|---|---|---|---|---|
| JIG | `drill.tube_od` | 152.4 | measure | outer drill tube OD | no |
| JIG | `drill.tube_id` | 146.05 | measure | outer drill tube wall (ID = OD - 2 wall) | no |
| JIG | `washer.thickness` | 1.3 | measure | PTFE sheet thickness (the 1.3 sheet) | no |
| JIG | `tnut.body` | [16, 16, 6.0] | measure | PZRT roll-in M6 T-nut body length/width/height | no |
| JIG | `tnut.hole` | 5.0 | measure | T-nut thread (M6) and thread length | no |
| JIG | `tnut.chamfer` | 3.5 | measure | T-nut chamfer | no |
| JIG | `guide.rail_bolt_end` | 20 | measure | first-hole distance from each end of one HGR15 1200 (E1, E2) and the pitch | no |
| TE | `te_box.bushing_flange` | [22.0, 1.5] | measure (lane 10 rebuild) | uxcell 12 x 16 x 15: flange D and thickness | in lane 10 |
| TE | `te_box.bushing_flange_iris` | [14.0, 1.5] | measure (lane 10) | on-hand 8 x 10 x 12 bushing: flange D and thickness | in lane 10 |
| TE | `te_box.coupling_d_iris` | 19.0 | measure (lane 10) | on-hand 5-to-8 coupler OD | in lane 10 |
| TE | `te_box.coupling_l_iris` | 25.0 | measure (lane 10) | on-hand 5-to-8 coupler length | in lane 10 |
| TE | `te_box.n23_shaft` | [6.0, 21.0] | measure | NEMA 23 front shaft D and length; 23HS30-3004S listings give D6.35 x 21, not D6 | no |
| TE | `te_box.n23_flange_t` | 5.0 | measure | NEMA 23 flange thickness | no |
| TE | `te_psru.thrust_washers` | [["out_lo", 40.0, -102.3], ["out_hi", 28.0, -72.3], ["in_hi" | measure | PTFE sheet thickness for the 1.0 washers | no |
| TE | `te_sun.thrust_washer_upper` | [25.5, 40.0, 1.0] | measure | PTFE sheet thickness for the 1.0 washer | no |
| TE | `te_sun.tie_ptfe` | [5.5, 12.0, 1.0] | measure | PTFE sheet thickness for the 1.0 washer | no |
| JIG | `jig2.drive.motor_bracket` | {"thk": 3.0, "width": 49.0, "base_t": 44.0, "base_z": [402.3 | measure on arrival | Anndason bracket: thickness, width, slot spacing (model 30), slot size, motor-centre offset from base-leg back face (model 26), pilot hole | no |
| JIG | `jig2.vwheel.profile` | {"tip_r": 11.95, "tip_flat": 0.6, "flank_deg": 45.0, "flank_ | measure | CR-10 wheel: OD, width, V tip flat, V depth, included angle | no |
| JIG | `jig2.vwheel.ecc_spacer` | {"hex_af": 10.0, "height": 6.0, "shank_d": 7.12, "shank_l":  | measure | eccentric spacer: hex A/F, height, shank D and length, offset (half the throw) | no |

### params.yaml, bucket C. Derived

| Side | Key | Current | Closed value / action | Source string to write | Rebuild |
|---|---|---|---|---|---|
| JIG | `link.socket_bore` | 26.97 | 26.97 | ASTM D1785 3/4 in Sch 40 OD 1.050 in = 26.67, + 0.30 slip (DERIVED) | no |
| JIG | `ring.mass` | 2.97 | 3.899 kg | drill_ring record volume x 2.70 g/cm3 (step12.7_cleanup.md item 8) | no |
| TE | `te_box.coupling_r` | [220.83, 250.83] | [220.83, 250.83] | start r + coupling_l 30 | in lane 10 |
| TE | `te_box.coupling_split_iris` | 12.5 | coupling_l_iris / 2 | 12.5 at L25; follows the B measurement | in lane 10 |
| TE | `te_box.coupling_split` | 15.0 | coupling_l / 2 = 15.0 | uxcell L30 | in lane 10 |
| TE | `te_box.n17_tap_relief_depth` | 4.5 | 4.5 | te_fast.n17_screw l 10 - wall 6 + 0.5 | no |
| TE | `te_fast.n23_screw` | [5.0, 20.0] | M5 x 20 if flange <= 8 | wall 6 + n23_flange_t (B) + nut 4 + 2 | no |

### params.yaml, bucket D. Engineering decision (status ASSUMED to DECLARED; value kept unless stated)

Single rows are keys with a changed value or a specific reason. Grouped rows keep the as-built value and change status and source only: "design choice, as built and fitted (Step 6 to 12.7)". No rebuild for any D row in this table.

| Side | Key(s) | Current | Recommended | Justification | Geometry |
|---|---|---|---|---|---|
| JIG | `loads.axial_design` | 1000 | VOID / 0 N, text only | no WOB: precast cores, the drill only travels down and runs the cutter (Quinn); common.py REQUIRED_KEYS keeps the key | text only |
| JIG | `stop.margin` | 5 | 5, DECLARED | design margin in core.min_exposed; as built | text only |
| JIG | `bottom_bracket.washer_plate` | [3, 40, 40] | [3, 40, 40], DECLARED; move key to jig2.cage.washer_plate | S235 flat 40 x 3 under the 4 HGH15CA M4 heads in each carriage bracket; pd_cage_bracket.py reads it | text only |
| JIG | `base.` plywood_bolts (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `chain.` t_c, H, t_h, t_b, h (5) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `collar.` od (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `collet.` c_i, slit_count, slit_width_seed, min_slit_clamped, min_wall, core_seat_height, core_seat_width, notch_azimuth_offsets_deg, label_azimuth_offset_deg, label_window_width, tool_overshoot, rim_notch_width, rim_notch_depth, label_height, label_depth, chamfer_angle_deg, bore_lip_radius, colour, slit_ligament, length, print_orientation, cone_length (22) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `collets.` envelope_min, min_throat_slack (2) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `cone.` alpha (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `core.` tol (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `drill.` kerf_standoff (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `fit.` c_r, g_a, seat_clearance, model_contact_gap (4) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `holder.` flange_thickness, key_length, insert_count, insert_circle_radius, insert_dia, insert_depth, index_notch_width, index_notch_depth, print_orientation (9) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `icd.` datum_b, datum_c, mounting_pattern, coaxiality_budget, coaxiality_chain, cable_exit, core_lead_in_capture, core_lead_in_centring, core_lead_in_bore, mass_target (10) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `liftmotor.` rear_keepout (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `link.` pipe_pitch, socket_depth, socket_height, socket_bolts (4) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `nut.` glyph_length, shaft_width, head_width, head_length, skirt_z_lo, skirt_z_hi, skirt_rim, skirt_embed, lift_play, washer_pocket_depth, arrow_depth, tommy_hole_dia, tommy_hole_count, tommy_hole_depth, washer_window_count, washer_window_width, tommy_boss_od, pad_count, pad_arc, pad_height, pad_id, tab_width, tommy_hole_bottom_r, tab_inner_radius, release_shaft_width, release_head_width, release_head_length, print_orientation (28) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `receiver.` key_slot_width, key_offset_deg, spigot_od, register_chamfer, floor_hole_dia (5) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `register.` g_reg (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `ring.` thickness (1) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `saddle.` bolt_y, wall_y, tower, floor_z, slot, detent_bump, peg, bar, bar_knob, bar_dimples, bar_tap (11) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `stand.` form, envelope_r, print_orientation, flange_thickness, floor_thickness, drain_pocket, plinth_slab (7) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `thread.` pitch, flank_deg, starts, hand, runout_land, tool_groove_fraction (6) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `washer.` type, id, od, notch_width, notch_depth (5) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `wingnut.` span, wing_count, wing_root_width, wing_tip_width, wing_thickness, edge_radius (6) | as in params | keep, DECLARED | design choice, as built | text only |
| JIG | `witness.` azimuth_deg, channel_width, channel_floor_depth, line_height, line_depth, band_depth, tick_width, tick_depth, tick_height, channel_z, line_length, line_length_major, major_every, band_t, digit_t, digit_height, digit_z_shift, scale_pitch, wrong_collet_band_low, wrong_collet_band_high (20) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_barrel.` tube_stock (1) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_bevel.` backlash, iris_flange_hex_lead_in, iris_flange_edge_chamfer, bed_chamfer (4) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_box.` n23_mass, n23_head_relief (2) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_mass.` density, cf_pc (2) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_pinion.` bore_lead_in (1) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_psru.` backlash, planet_bore_clear (2) | as in params | keep, DECLARED | design choice, as built | text only |
| TE | `te_sun.` journal_clear (1) | as in params | keep, DECLARED | design choice, as built | text only |

### params.yaml, bucket E. Dead or stale keys (delete; no geometry change)

Delete the key unless the row says otherwise. Before deleting a key that a builder still reads (marked "read"), remove the read first. Some readers are imported by live builders: frame_upper.py (loaded by pd_rail.py for COL; reads descent.cleat_bolt_s, loadcell.hole_near), ring.py, stabilizer.py, frame_t.py, collet_family.py (caddy.*), step8_heads.py. Edit those reads out and run the importing builder's preflight once; move dead builders (tower.py, tray.py, plug.py, rest.py, gauge.py, foot.py, frame.py, bracket.py, tie_ring.py, lift_stack.py) to build_parts/superseded/; drop VOID keys from common.py REQUIRED_KEYS / ICD_FIELDS.

| Side | Section | Keys | Reason |
|---|---|---|---|
| JIG | `access` | key_sector_deg, key_arm_length, head_clear_radius (3) | no live reader |
| JIG | `base` | slot_centres, key_pocket_xy, pin_pocket_xy, drain_xy, column_notch, column_notch_x, key_pocket_size, pocket_depth, pin_pocket_size, drain_hole_dia, slot_width, slot_length (12) | VOID source |
| JIG | `base` | t_foot_bolts (1) | no live reader |
| JIG | `bottom_bracket` | stand_height (1) | no live reader |
| JIG | `bottom_bracket` | form (read), print_orientation (read) (2) | retired part |
| JIG | `bracket` | holes_purchased, slots_printed, slot_lengths_printed, purchased_leg, purchased_plate, printed_leg, printed_plate, across (8) | no live reader |
| JIG | `bracket` | width (read), hole_dia (read), face (read) (3) | retired part |
| JIG | `caddy` | border, row_spacing, label_width, label_gap (4) | no live reader |
| JIG | `caddy` | web (read), floor (read), rows (read), socket_clear (read), socket_depth (read) (5) | retired part |
| JIG | `collet` | web_strain_allow, label_text_format, file_name_pattern, chamfer_floor (4) | no live reader |
| JIG | `column` | spacing (read) (1) | VOID source |
| JIG | `cone` | alpha_release (1) | no live reader |
| JIG | `core` | density (1) | no live reader |
| JIG | `descent` | pad_bolts, cleat_block, cleat_strip, pad_cbore, post_stock, post_bolts (6) | no live reader |
| JIG | `descent` | cleat_bolt_s (read) (1) | retired part |
| JIG | `drill` | r_face_margin (1) | no live reader |
| JIG | `fit` | min_contact_patch, c_r_min, g_a_min (3) | no live reader |
| JIG | `foot` | size (read), m6_xy, m6_hole (read), m8_x, m8_hole (5) | VOID source |
| JIG | `frame` | end_x, support_x, notch (read) (3) | VOID source |
| JIG | `frame_upper` | tie_ring_thickness, tie_segments, tie_lap (3) | no live reader |
| JIG | `gauge` | cavity, handle, length (3) | no live reader |
| JIG | `guide` | k_carriage_radial, k_rail_mount, k_stab_couple, stiffness_stabilizer_frame, rail_bolt_tap_drill, stab_stand_offset (6) | no live reader |
| JIG | `hardware` | purchased_bracket_joints, printed_bracket_joints, bracket_sku, brackets_per_joint, baseplate_fasteners, spare_fraction, screw_length_bracket, screw_length_baseplate, adjust_interface, printed_brackets_per_joint (10) | no live reader |
| JIG | `hardware` | tnuts_per_bracket (read) (1) | retired part |
| JIG | `hoist` | anchor_member (read) (1) | VOID source |
| JIG | `liftload` | core_mass_capture (1) | no live reader |
| JIG | `liftmotor` | coupling_length (1) | no live reader |
| JIG | `link` | ring_hole_drill (read) (1) | VOID source |
| JIG | `link` | pvc_derate (1) | no live reader |
| JIG | `loadcell` | cell_shift, clamp_strip, lamp_hole_d, box, box_xy (5) | no live reader |
| JIG | `loadcell` | hole_near (read) (1) | retired part |
| JIG | `loads` | nut_torque, lateral, nut_torque_abuse, hand_force_bar (4) | no live reader |
| JIG | `nut` | release_marker, tommy_grip_radius (2) | no live reader |
| JIG | `plug` | head_dia, head_h, flange_dia, shank_dia, shank_h, lug_length, lug_width, lug_height, lug_embed (9) | no live reader |
| JIG | `plug` | flange_t (read) (1) | retired part |
| JIG | `printed` | E_xy, E_z, creep_factor, design_temperature, flange_thickness, hdt, k_rot_flange_oop, k_rot_flange_twist, k_rot_flange_twist_2blk, k_rot_insert, k_rot_through, preload_loss_day, preload_loss_month, yield_xy, yield_z, envelope_max, density (17) | no live reader |
| JIG | `printed_pla` | E_z (1) | no live reader |
| JIG | `rating` | sf_min (1) | no live reader |
| JIG | `rest` | mouth_deg, block, hinge_boss_dia, arm, roller_height, ring_z_lo, roller_pin_gap, handle_dia, detent_depth, detent_width, tower, tower_inboard_r, roller_dia, arm_length, swing_clear_radius, close_handle_length, pose_core_d, slot_clear, slot_depth (19) | no live reader |
| JIG | `rest` | ring (read), pin (read), height_positions (read), roller_count (read), centre_repeatability (read), release_tower (read), cam_lug_radius (read) (7) | retired part |
| JIG | `ring` | bracket_insert_hole, material_grade, nut_screw_thread_d, nut_float (4) | no live reader |
| JIG | `saddle` | arc_gap, cheek_windows, cheek_window_z, rib_xz, bar_travel, contact_x, tnut_pullout, tnut_lip_bearing (8) | no live reader |
| JIG | `seat` | min_contact_area (1) | no live reader |
| JIG | `stabilizer` | lateral_tip_load (1) | no live reader |
| JIG | `stand` | height_max (1) | no live reader |
| JIG | `stop` | pad_thickness, pad_xy, pad_hole_dia, pad_hole_x, pad_width, pad_length (6) | no live reader |
| JIG | `strap` | rating (read), handle_radial (read) (2) | retired part |
| JIG | `thread` | min_engage_pitches (1) | no live reader |
| JIG | `tnut` | neck (1) | no live reader |
| JIG | `top_bracket` | washer_plate (read) (1) | retired part |
| JIG | `top_guide` | column_bolts, bolt_tap_drill, spacer_sleeve, switch_tab (4) | no live reader |
| JIG | `tower` | insert_hole, lap_insert_hole, cap_bolts, rod, skirt_bolts (5) | no live reader |
| JIG | `tower` | skirt (read), print_orientation (read), wing (read), head (read) (4) | retired part |
| JIG | `tray` | wall, floor_min, hole_r, lip_z, drain_dia, floor_slope_deg, drain_plug, cross_fall_deg, fall_x (9) | no live reader |
| JIG | `tray` | relief (read), length (read), width (read), depth (read) (4) | retired part |
| JIG | `washer` | retention (1) | no live reader |
| JIG | `wingnut` | wing_height, hand_clearance (2) | no live reader |
| TE | `te_backcap` | wall_min (1) | no live reader |
| JIG | `upper.manual_raise` | VOID text kept | REQUIRED_KEYS in common.py; drop from REQUIRED_KEYS and delete |
| JIG | `upper.raise_fuse` | VOID text kept | same |
| JIG | `base.t_foot_saddle` | delete | stand-in saddle dims; saddles are Quinn STEP (foot_saddle_quinn.py). Readers frame_t.py docstring, step8_ratings.py |
| JIG | `base.t_foot_bolt_rows` | replace | [95,115,135] is the stand-in; Quinn saddle rows A/B +-75, +-105, C +-65, +-100 (assembly_order.md, foot_saddle_engineer.md) |
| JIG | `jackscrew.pitch_radius` | retire | layout A radius 205; screw axis is jig2.drive.screw_axis_st (s 311, t 70). Readers lift_stack.py, ring.py, step8_ratings.py are old-layout code: retire them with the key |
| JIG | `stabilizer.carrier_boss` | delete | KRE32 roller carrier retired (lane 5); reader stabilizer.py, step8_heads.py |
| JIG | `stabilizer.ring_od` | delete | KRE32-era ring OD 330; ring is now the lobed 599 x 587 plate (pd_stabilizer_ring) |
| JIG | `ring.nut_screw_tap_drill` | delete | old drill-ring nut (O3); drill ring has no nut seat (lane 3) |
| TE | `te_mass.petg` | delete | no PETG part left |


## Itemized list: stale DECLARED params, records, release, root documents, lane leftovers

### Bucket A. Catalogue / datasheet

| Id | Side | File / key | Current | Closed value and source string | Rebuild |
|---|---|---|---|---|---|
| A-J1 | Jig | params.yaml `jig2.drive.lift_stack_z` source; `jig2.drive.lift_stack_z.coupling` | "5-to-10 D20 x 25 coupling", dims ASSUMED (lane 7) | coupling D19 x L25, bores 5 / 10: "uxcell 5-to-10 flexible coupling L25 x D19, 4-pack (Quinn's cart)". Keep the z span 412.39 to 437.39 (L25 unchanged) | no: the D20 envelope covers D19 (0.5 more radial clearance) |
| A-J2 | Jig | parts_cache/step8/liftmotor.json `make` | "a D20 x 25 5-to-10 flexible coupling" | "uxcell 5-to-10 flexible coupling L25 x D19 (Quinn's cart)" | no |
| A-J3 | Jig | lift_nut mass basis (step12.7_cleanup.md item 8; w.moving_mass) | gunmetal 8.8 g/cm3 ASSUMED | brass 8.50 g/cm3 ("ASTM B16 C36000 free-cutting brass, 8.50 g/cm3"); moving mass changes by -0.026 kg | no |
| A-J4 | Jig | vwheel mass basis (cleanup item 8) | POM 1.41 ASSUMED | POM 1.41 g/cm3 ("acetal homopolymer, DuPont Delrin 100 data sheet 1.41 to 1.42") | no |

### Bucket B. Measure on hand (beyond the params rows)

| Id | Side | File / key | Current | Measure | Rebuild |
|---|---|---|---|---|---|
| B-J1 | Jig | params.yaml `base.plywood_bolt` source (slot lip 2.2, T-nut 4 "ASSUMED"); every M6 length in release/bom.md | ASSUMED inside a DECLARED key | 30-6060 slot lip thickness, slot depth from the face to the cavity floor; PZRT roll-in M6 T-nut height (with `tnut.*`) | no |
| B-J2 | Jig | params.yaml `jig2.frame.rail_hole_pitch` ("end 20"), `jig2.frame.rail_low_holes`; release/cut_list.md row 13; release/assembly_order.md Cut list and Rail installation | E 20 assumed at the cutting end | E1, E2 on one uncut HGR15 1200 (with `guide.rail_bolt_end`); then C4 | no |
| B-T1 | TE | params.yaml `te_box.coupling_bores_drill` | [12.0, 6.0] "DECLARED by Quinn's purchase" | NEMA 23 shaft D (6.00 or 6.35): finding 1 | conditional: te_jaw_coupling drill bore (in lane 10), te_motor_envelope |
| B-T2 | TE | parts_cache/topend/te_ptfe_washer.json `stock`, te_thrust_washer.json `stock` | "sheet thickness not on file (model t 1.0)" | PTFE sheet thicknesses (B5) | conditional: pd_te_thrust_washer, pd_te_ptfe_washer only if a sheet is not 1.0 / 2.0 |

### Bucket C. Derived

| Id | Side | File / line | Current | Formula and result | Rebuild |
|---|---|---|---|---|---|
| C1 | Jig | release/bom.md rows 86, 87 (M6 x 16 at Quinn's brackets, "length ASSUMED") | ASSUMED | Bracket leg 9.0 (MEASURED on parts_cache/step8/t_joint.FCStd, lane 6: stem leg x 30 to 39; same STEP for frame_bracket). Tip past the slot face = 16 - 9 = 7 >= lip 2.2 + T-nut thread 4 = 6.2. Keep M6 x 16. Source: "leg 9 MEASURED (lane 6); 7 past the face". Holds if B-J1 gives lip + T-nut <= 7 | no |
| C2 | Jig | release/bom.md row 92; parts_cache/step8/motor_bracket.json features; screw_support.json; `jig2.drive.support_block.bolt_z` 420 row | M6 x 20 | grip = flange 14 + bracket leg 3 = 17; length >= 17 + lip 2.2 + T-nut 4 = 23.2 and <= 17 + slot depth (B-J1): M6 x 25 ISO 4762 | no geometry; fastener-heads proxy (R-1) |
| C3 | Jig | release/bom.md rows 115, 116 (link sockets, "length ASSUMED") | M5 x 30 (stabilizer ring), M5 x 20 (drill ring) | insert bore depth 8 (lane 6: D6.4 x 8). Length <= plate + 8 - 1. Stabilizer ring 20: M5 x 25 (5 in the insert, 3 short of the bore floor); M5 x 30 bottoms 2 past the bore. Drill ring 12: M5 x 16 (4 in, 4 short); M5 x 20 bottoms at the bore floor. Re-run when Quinn's plate thicknesses change | no |
| C4 | Jig | release/cut_list.md row 13; release/assembly_order.md lines 23, 84 | "cut at 40, 240, 280, 480, 520, 720 from one factory end" | cut points E+20, E+220, E+260, E+460, E+500, E+700 from the end with end distance E (B-J2); each 200 piece has holes 40 / 100 / 160 from either end when the pitch is 60. Text: "from the end whose first hole is E" | no |
| C5 | TE | release/topend/bom.md TB-39, TB-40 (motor screws "ASSUMED length") | M5 x 20, M3 x 10 | `te_fast.n23_screw` and `te_fast.n17_screw` rows (params C and A tables) | no |

### Bucket D. Engineering decision

| Id | Side | File / line | Current | Recommended | Justification | Geometry |
|---|---|---|---|---|---|---|
| D-J1 | Jig | release/bom.md row 105 | "M5 nylock ASSUMED nut type" | ISO 10511 M5 nylock, DECLARED | through bolts in a printed foot under vibration; matches the V-wheel nuts | text |
| D-J2 | Jig | release/assembly_order.md line 113, release/basement_hours.md line 3, release/print_list.md hours (0.0171 h/cm3) | "Minutes ASSUMED", hours ASSUMED | label "estimate" (status DECLARED estimate); slicer hours replace print hours | planning numbers, not design values | text |
| D-J3 | Jig | lane 4 item 16: HGH15CA grease nipple not in the block proxy | open | accept: 8 above the stop's rail wrap | the nipple screws into the block end face; 8 is the allowance set by lane 4 | text |
| D-J4 | Jig | lane 6 item 4: 2 of 4 vertical corners per stand-saddle half left sharp (OCC refused the fillet) | open | accept sharp | cosmetic; r 1 breaks on the other edges; no load at those corners | text |
| D-J5 | Jig | lane 7: DIN 705 A 10 collars and DIN 988 shims not modelled | open | add as proxies in the step8 fastener-heads rebuild (R-1) | they were checked as envelopes in lane 7; the proxy puts them in the joined model | in R-1 |
| D-T1 | TE | release/topend/cut_list.md line 3 (kerf 3 ASSUMED), release/topend/basement_hours.md (rates ASSUMED) | ASSUMED | kerf 3 DECLARED (hacksaw, stock lengths have margin); rates labelled estimate | planning numbers | text |
| D-T2 | TE | release/topend/assembly_order.md line 31 ("12.3 placeholder, SE 5") | placeholder | delete "placeholder"; the unplug-the-supply rule is the guarding design | Quinn's jig, no interlock planned | text |
| D-T3 | TE | lane 5 item 21: no check of barrels against the iris | open | one neighbour check te_bctj2 vs te_barrel_in / te_barrel_out / te_barrel_sleeve in the Orchestrator join (minutes) | te_bctj2 is now in the model (inner barrel seats on its spigot shoulder z_F -851.91) | check only |

### Bucket E. Text / record fix

Params, stale DECLARED keys (no geometry change unless noted):

| Id | Side | Key(s) | Current | Action |
|---|---|---|---|---|
| E-J1 | Jig | `jackscrew.placement, bar_length, lube_rule, nut_model, nut_flange_od, nut_flange_thickness, nut_length, nut_body_od, nut_flange_holes` | Tr14x3 / Dold EBFM14x3 data | delete; the screw and nut are `jig2.drive.screw`, `jig2.cage.nut`, `jig2.cage.nut_dims`. Readers: ring.py (drill-ring nut seat, retired) and step8_heads.py (`nut_flange_thickness` 12 sets the nut-screw head z): fix both in R-1 |
| E-J2 | Jig | `ring.nut_screw_pcd` | 38 (EBFM) | delete |
| E-J3 | Jig | `upper.park_lock` | "lead-only hold: self-locking Tr14x3" | "no hold: Tr10x8 back-drives (efficiency 0.43, 12.7 lane 7); on power loss the moving group descends onto the rail stops" (key stays: common.py REQUIRED_KEYS) |
| E-J4 | Jig | `base.t_joint` | "BOUGHT ... 8020-14089" | "Quinn's printed corner bracket, root 8020_bracket_v2_good.step, 2 off (pd_t_joint_quinn.py)" |
| E-J5 | Jig | `liftload.f_stall_up`, `liftload.capture_mu` | Tr14x3 values | delete (stall 287 N, lift 145.4 N in `jig2.drive.axial_retention`) |
| E-J6 | Jig | `printed.material_grade`, `printed.orientation`, `printed.load_duration_factor` | CF-PC for brackets (R2-8) | delete (contradicts PLA default; no reader) |
| E-J7 | Jig | `stabilizer.stud_d` | KRE32-PP | delete with `stabilizer.carrier_boss`, `stabilizer.ring_od` (reader stabilizer.py) |
| E-J8 | Jig | `top_bracket.blade_thickness` | CF-PC flexure blade | delete (top_bracket retired) |
| E-T1 | TE | `te_backcap.dowel_barrel_d, _l, _hole_depth, _z, _theta` | barrel dowels | delete: the one-piece back cap has no dowel holes (lane 5 item 11) |
| E-T2 | TE | `te_psru.carrier_r` source, `te_sun.suns_integral` source | "PETG" | "PLA" (te_carrier_out_top) and "CF-PC" (te_sun_shaft) |

Records:

| Id | Side | File / field | Current | Action |
|---|---|---|---|---|
| E-J9 | Jig | parts_cache/step8/motor_bracket.json `make`, `features[0]` | "bought"; "StepperOnline ST-M1 class, dims ASSUMED" | make "bought: Anndason steel NEMA 17 L-bracket"; dims text after B (params row `jig2.drive.motor_bracket`) |
| E-J10 | Jig | parts_cache/step8/cage_block.json `make` | "bought" | "on hand: HIWIN HGH15CA" |
| E-J11 | Jig | parts_cache/step8/vwheel.json `purchase` | 3 kits + spacers + M5 fasteners | remove `purchase`; make "on hand: CR-10 S5 eccentric V-wheel kit" (fasteners stay in the BOM) |
| E-T3 | TE | parts_cache/topend/te_cross_pin.json `stock` | "7 off (on hand or buy list)" | "ISO 2338 3 x 28, Quinn's hardware"; count from lane 10 (hardened D8 iris stubs take a flat, no cross hole) |
| E-T4 | TE | te_spider_out.json `mass_basis` | "PETG 1.27 (ASSUMED)" | "volume x PLA 1.24 g/cm3" (mass_kg 0.498 already uses 1.24) |
| E-T5 | TE | `mass_basis` / `density_tag` "ASSUMED" in te_carrier_out_top, te_iris_flange, te_spider_in, te_planet_in, te_planet_out, te_sun_shaft, te_support_box, te_stub_shaft, te_drill_flange, te_iris_bevel, te_pinion_drill, te_pinion_iris | ASSUMED tag | drop the tag once `te_mass.density` is DECLARED (params D) |
| E-T6 | TE | te_motor_envelope.json `purchase`, `mass_basis` | "acceptance at the 12.6.8 buy-list walk"; masses ASSUMED | "on hand: 3 x NEMA 23, 3 x NEMA 17 (Quinn's stock)"; masses per `te_box.n17_mass` (A) and `te_box.n23_mass` (D) |
| E-T7 | TE | te_race_ball.json `purchase` | "74 + 8 spares unless on hand" | buy item: 82 x steel ball 1/2 in (12.7) G25. Add to bom_purchased.md (not on it today) |
| E-T8 | TE | te_retainer_in.json `purchase` | "2 mm steel plate if none on hand" | shop stock row in release/topend/bom.md Stock; drop `purchase` |
| E-T9 | TE | te_bctj2.json `make` | "bought" | "Quinn's BCTJ2 iris (his design, frozen import)" |

Release and root documents (jig):

| Id | File / line | Current | Action |
|---|---|---|---|
| E-J12 | release/bom.md rows 26, 50, 51, 53, 54; bom_purchased.md rows 9, 10, 12, 13 | 6000-2RS, Anndason, uxcell 12 x 16 x 15, SpinCo shown "in cart" / "buy" | move to bought / on hand; off the buy list. SpinCo note: "cut to overall 11.8 (flange 3.175 + sleeve 8.625)" |
| E-J13 | release/bom.md row 55; bom_purchased.md row 14 | jaw couplings D25 x 30, 3 x 12-8, 3 x 12-5 | replace: 3 x uxcell 12-to-6 L30 x D25 (cart; bore per finding 1); 3 x 5-to-8 couplers on hand; add 6 x 8 x 10 x 12 flanged bushings on hand, 8 mm chrome rod on hand, 12 mm x 300 chrome rod 2-pack (cart) |
| E-J14 | release/bom.md rows 23, 52; bom_purchased.md row 11 | 5-to-10 coupling "D20 x 25 ... buy" | "uxcell 5-to-10 L25 x D19, 4-pack (Quinn's cart)" |
| E-J15 | bom_purchased.md | balls missing | add 82 x 1/2 in G25 steel balls (E-T7) |
| E-J16 | ASSEMBLY.md (Step 2 document; Parts, Relations, Load path, ICD sections) | base plate, datum-C rail notch, purchased 14089 brackets, metal stop pads, 1000 N descent path, strap, steady rest | rewrite to the 12.7 jig: whole 30-6060 frame on Quinn's brackets and gussets; one rail line and rail stops per column; Tr10x8 hanging from the top guide, screw support, Anndason bracket; stabilizer ring, carriage brackets, HGH15CA, V-wheels; load path: moving group 44.476 kg on 3 nuts, power loss onto the rail stops; core stand section kept |
| E-J17 | report_assumptions.md | generated by build_parts/superseded/bom_tools.py; counts 836 / 415 ASSUMED | regenerate from params.yaml after this closure (new small script) or retire the file |
| E-J18 | lane 4 item 20 / R-1: build_parts/step8_heads.py | emits cleat, pad, post heads and EBFM nut-screw heads at flange 12 | rewrite head list for the 12.7 parts (rebuild R-1) |
| E-J19 | lane 6 item 11: build_parts/stand_saddle.py `export`, build_parts/link.py `export` | write pre-12.7 stand_saddle / saddle_bar / link_socket records if step8_build.py runs | drop those exports (link.py keeps the link_pipe record) |

Release (top end), regenerate with release/topend/gen_topend_release.py after lanes 8 and 10, with these generator edits:

| Id | File / row | Current | Action |
|---|---|---|---|
| E-T10 | gen_topend_release.py lines 10 to 40, 106 | reads top_ring records, "Sean" wording | drop the top-ring section and RC.built_parts patch; Sean wording out |
| E-T11 | topend/print_list.md TP-16 and lines 28 to 33 | top_ring_tower rows | removed by E-T10 |
| E-T12 | topend/renders.md TR-65 to TR-80, line 3 | top ring renders | removed by E-T10 |
| E-T13 | topend/bom.md TB-08 | bushing 12 x 16 x 10, flange 22 x 1.5, buy | uxcell 12 x 16 x 15 (bought) drill side; 8 x 10 x 12 on hand iris side (lane 10) |
| E-T14 | topend/bom.md TB-09 | jaw couplings 12-8 / 12-5 | as E-J13 |
| E-T15 | topend/bom.md TB-22 | plain bronze 25 x 30 x 7, buy | SpinCo SAE 841 1 x 1-1/4 x 1 flanged (bought), cut to 11.8 |
| E-T16 | topend/bom.md TB-23 | sintered bronze thrust washers, buy | PTFE cut from sheet, no purchase; add a cut_list row (TE-L3) |
| E-T17 | topend/bom.md TB-44; cut_list TC-01 | ground D12 h6, 577, 6 cuts, buy | 12 mm x 300 chrome rod 2-pack (cart), 3 cuts 93.11; 8 mm rod on hand, 3 cuts (lane 10 length) |
| E-T18 | topend/bom.md TB-46; cut_list TC-03 | "2.0 and 1.0 (1.0 not on file)", "Sean's PTFE 1.3 on his buy list" | sheet list from B5; no buy |
| E-T19 | topend/drilling_templates.md TD-06 | 6 stub cross holes | 3 (drill stubs only) |
| E-T20 | topend/drilling_templates.md TD-08, TD-09 | TD-09 D6.6 at 9.7 below the top; release/drilling_templates.md and te_barrel_in.json say D6.4 at 4.5 | regenerate from the te_barrel records |
| E-T21 | topend/drilling_templates.md TD-01 to TD-04 | "Sean's drill_ring hole, drilled by Sean" | "drill_ring S1 holes, Quinn's plate (release/drilling_templates.md)" |
| E-T22 | topend/assembly_order.md TA-11, TA-18 | 4 bronze bushings per box; 12-8 / 12-5 jaw couplings | lane 10 result |
| E-T23 | topend/bom.md every Stock note, line 3 | "buy-list walk at 12.6.8; nothing ordered before it", "Sean-allocated" | status from bom_purchased.md |
| E-T24 | lane 5 item 21 / R-7: build_parts/pd_te_fastener_heads.py | no heads for C1 (12 x ISO 7380 M6 x 16) and C2 (6 x ISO 7380 M6 x 12) | add them (rebuild R-7) |

In lane 8 / lane 10 (listed, not duplicated):

| Id | Item | Owner |
|---|---|---|
| L-1 | te_bushing.json purchase "12 x 16 x 10 ... ASSUMED; listed for the 12.6.8 buy-list walk", mass basis 8.8 | lane 10 |
| L-2 | te_jaw_coupling.json purchase "3 bored 12-8, 3 bored 12-5 (ASSUMED)" | lane 10 |
| L-3 | te_stub_shaft.json "ground D12 bar ... 6", D3 cross hole | lane 10 |
| L-4 | te_sun_shaft rebuild, export, probes, fcstd merge, te_assemble, pytest; post-build neighbour run scratchpad l8/nb.py | lane 8 |


## Bucket B measurement list for Quinn (calipers, under a minute each)

| No | Part | Measure | Closes |
|---|---|---|---|
| B1 | One uncut HGR15 1200 rail | distance from each end to its first hole centre (E1, E2); span over 5 holes (pitch) | rail cut points (C4), `guide.rail_bolt_end`, `jig2.frame.rail_low_holes`. Before the rail cut tomorrow |
| B2 | PZRT M6 roll-in T-nut; 30-6060 slot | T-nut height and thread length; slot lip thickness; slot depth face to cavity floor | `tnut.*`, `base.plywood_bolt`, every M6 length (C1, C2) |
| B3 | One NEMA 23 drill motor | front shaft D (6.00 or 6.35), shaft length from the face, flange thickness, label part number | cart coupling bore (finding 1), `te_box.n23_shaft`, `te_box.n23_flange_t`, `te_fast.n23_screw` |
| B4 | Outer and inner drill tubes | outer: OD and wall; inner: OD | `drill.tube_od`, `drill.tube_id`, sleeve running clearance (model 0.175 radial) |
| B5 | Each PTFE sheet | thickness (model uses 1.0, 1.3, 2.0, 3.0 etched) | `washer.thickness`, `te_psru.thrust_washers`, `te_sun.thrust_washer_upper`, `te_sun.tie_ptfe`, PTFE records |
| B6 | One CR-10 V-wheel and its eccentric spacer | wheel OD, width, V included angle, V depth, tip flat; spacer hex A/F, height, shank D and length, throw | `jig2.vwheel.profile`, `jig2.vwheel.ecc_spacer`, collar groove |
| B7 | One on-hand 5-to-8 coupler | OD, length, bore depth each side | `te_box.coupling_d_iris`, `_l_iris`, `_split_iris` (lane 10) |
| B8 | One on-hand 8 x 10 x 12 flanged bushing | flange D and thickness | `te_box.bushing_flange_iris` (lane 10) |
| B9 | 8 mm chrome rod | diameter | iris stub fit in the 8 bore (lane 10) |
| B10 | One RZ028 brass nut | flange D and thickness, body D, length, hole PCD | `jig2.cage.nut_dims` (now from the listing drawing) and the ring seat D33 x 4 / D17 |
| B11 | uxcell 12 x 16 x 15 bushing (on arrival) | flange D and thickness | `te_box.bushing_flange` (lane 10) |
| B12 | Anndason NEMA 17 bracket (on arrival) | thickness, width, base-leg slot spacing (model 30) and slot size, motor centre to base-leg back face (model 26), pilot hole D | `jig2.drive.motor_bracket`, pd_motor_bracket |

## Ranked rebuild list

Frame / 8020 / cut list / drilling: no FreeCAD rebuild needed. Text items for the frame build, in order: C4 rail cut rule after B1; C1 bracket screw length after B2; `base.t_foot_bolt_rows` replaced (release already right).

| Rank | Builder | Why | Depends on | Status |
|---|---|---|---|---|
| R-1 | build_parts/step8_heads.py -> pd_fastener_heads.py, pd_fastener_heads_mov.py | heads list still has cleat, pad, post and EBFM nut screws at flange 12; add rail stop, screw support (M6 x 25 at z 420), top guide, motor M3, nut M3 x 8 from below at the RZ028 flange (4), collars and shims (D-J5) | C2, E-J1 | ready |
| R-2 | build_parts/pd_motor_bracket.py | dims ASSUMED (StepperOnline class); Anndason bought | B12 | waits for the bracket |
| R-3 | build_parts/pd_vwheel.py | proxy profile ASSUMED | B6 | only if B6 differs from the model |
| R-4 | build_parts/pd_te_sun_shaft.py | SpinCo journal | - | in lane 8 |
| R-5 | pd_te_stub_shaft, pd_te_pinion_iris, pd_te_bushing, pd_te_jaw_coupling, pd_te_support_box | iris stubs D8; drill coupling bore 6.35 if B3 says so | B3, B7, B8, B9, B11 | in lane 10 |
| R-6 | build_parts/pd_te_motor_envelope.py | NEMA 23 shaft [6.0, 21] and flange 5 | B3 | only if B3 differs |
| R-7 | build_parts/pd_te_fastener_heads.py | C1 / C2 barrel screws missing | - | ready |
| R-8 | build_parts/pd_te_barrel_collar.py | V groove sized on an ASSUMED wheel profile | B6 | only if B6 differs |
| R-9 | build_parts/pd_te_barrels.py | sleeve and inner barrel on nominal tube sizes | B4, B5 | only if the running clearance falls under 0.1 radial or the sleeve sheet is not 3.0 |
| R-10 | pd_te_thrust_washer.py, pd_te_ptfe_washer.py | washer thickness 1.0 / 2.0 | B5 | only if a sheet differs |
| - | pd_liftmotor.py | coupling D20 -> D19 | - | not needed (envelope covers it) |

After the rebuilds: step8_assemble and te_assemble join, neighbour checks on the changed parts only, release/gen_release.py and release/topend/gen_topend_release.py regenerated.

## Sources (web, this audit)
- 23HS30-3004S shaft D6.35 x 21: [Tindie StepperOnline listing](https://tindie.com/products/stepperonline/nema-23-stepper-motor-19nm269ozin); weight 1.04 to 1.2 kg across listings ([manuals.plus](https://manuals.plus/asin/B077Z5QJCL)).
- 17HS19-2004S1 shaft D5 x 24, M3 depth 4.5 min, 0.40 kg: [datasheet PDF](https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf), [manuals.plus](https://manuals.plus/asin/B00PNEQKC0).
- Anndason bracket and uxcell 12 x 16 x 15 flange: no listing with dimensions found; both are B items.
