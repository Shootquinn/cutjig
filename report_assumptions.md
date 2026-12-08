## Report assumptions list

Counts: DECLARED 124, ASSUMED 360, VERIFIED 38, DERIVED 189, total 711

| Key | Label | Source |
|---|---|---|
| `meta.units` | DECLARED | gameplan Design Notes 4 |
| `meta.seed_date` | DECLARED | Step 1 run |
| `iris.throat_open_radius` | DECLARED | gate B1 (research/quinn/cr_scratch/step0_human_gate_decisions.md) rules 54.2925 a radius; number at double_dong_params.py line 92 (re-read Step 1). A parameter: the new drill is being fabricated and it may change. Change the radius only; the diameter follows. |
| `core.diameters` | DECLARED | workorder.md range 90 to 105; gate B3 seven collets at 2.5 mm (single source for core diameters and the collet family) |
| `core.tol` | ASSUMED | Design Notes 12 assumption: covers Mines manufacturing variation; Phase I data replaces it |
| `core.length_capture` | DECLARED | gate B6 (capture goal 0.5 m) |
| `core.length_install` | DECLARED | gate B6 (install 0.75 m) |
| `core.length_optional` | DECLARED | gate B6 (optional 1 m) |
| `core.top_chamfer` | DECLARED | core stand-in chamfer, 3.0 x 45 deg on the top end only; bottom end square; Rule P mark of the stand-in (research/quinn/cr_scratch/step7_loftsman_definition.md L2) |
| `core.density` | ASSUMED | Design Notes 12 assumption; Mines density not stated |
| `upper.travel_max` | DECLARED | capture = start - capture_end [Step 8.3 promotion, Design Note 58]; status DECLARED: human gate 3g ruling 3 (capture max 500), test_P2 REGISTER_STATUS |
| `upper.metal_stop` | DECLARED | R2-16a (W 63.67 kg, research/sean/cr_scratch/step2_lift_decision.md 6.2); gate B5 (stop owner); pad, post and arm rating written back at Step 8.6 [Step 8.3, Design Note 58] |
| `upper.park_lock` | DECLARED | R2-16b; Design Note 55 (7); R2-11 RETIRED [Step 8.3, Design Note 58] |
| `upper.manual_raise` | ASSUMED | VOID 2026-12-07 (R2-16n manual raise RETIRE; no hoist line on the jig (R2-15e); ICD_FIELDS entry waits on N8/N9): U15 (research/quinn/cr_scratch/step2_system_concept.md); 80 N is an assumption |
| `upper.raise_fuse` | ASSUMED | VOID 2026-12-07 (shear link in the manual-raise hoist line (U15) retires with it, R2-16n; ICD_FIELDS entry waits on N8/N9): U15: shear link in the hoist line = 147 N carriage weight + 150 N jam force; jam force on the core at most 150 N below the 204 N of H2 (research/quinn/cr_scratch/step2_system_concept.md) |
| `upper.load_clearance` | ASSUMED | clearance of the cutter lowest point above the core bottom at the loading park (U13 rule) |
| `jig.height_target` | DECLARED | gate B6 (2 m soft target; recorded and reported, never tested as a limit) |
| `jig.height_is_soft` | DECLARED | gate B6 (yields to design freedom) |
| `loads.torque_design` | DECLARED | gate B4 (design assumption; 20 and 50 N m placeholders retired; no positive core lock) |
| `loads.axial_design` | ASSUMED | design choice bounded by the Phase I WOB test range, INSITU3_text.md 424-430 |
| `loads.nut_torque` | ASSUMED | nut torque used for the holding prediction, hand limit (research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md section 5) |
| `loads.lateral` | ASSUMED | lateral load on the core at 106.4 mm or more above the holder (research/quinn/cr_scratch/step2_system_concept.md decision 3a) |
| `loads.nut_torque_abuse` | ASSUMED | abuse torque (research/quinn/cr_scratch/step3_designer_params.md S2-7c); axial about 0.8 kN by linear scaling of 1.6 kN at 50 N m; ten-member check runs in Step 5 |
| `loads.hand_force_bar` | ASSUMED | hand force on a tommy bar (research/quinn/cr_scratch/step3_designer_params.md S2-7c) |
| `drill.tube_od` | ASSUMED | workorder.md 6.00 in tubing OD; used as keep-out, NOT a cutter OD (Fact-Checker F-3) |
| `drill.tube_id` | ASSUMED | workorder.md 5.75 in tubing ID; keep-out |
| `drill.r_face_margin` | ASSUMED | Design Notes 12: R_face = 76.2 + 10 mm |
| `drill.kerf_standoff` | ASSUMED | double_dong_params.py 372-378: head tip to kerf SPHERE CENTRE, 7 in model, not the pinch plane; carried to the 6 in drill by assumption |
| `collets.count` | DECLARED | gate B3 |
| `collets.spacing` | DECLARED | gate B3 |
| `collets.envelope_min` | ASSUMED | generator envelope default, Detail 1 |
| `collets.min_throat_slack` | ASSUMED | Designer defect B1: slack kept between the largest core plus tolerance and the open throat |
| `collet.c_i` | ASSUMED | bore_free(d) = d + tau + c_i; seed d + 2 mm (Echo registry), tau = core.tol |
| `collet.slit_count` | ASSUMED | Design Notes 11 seed N = 12; confirmed in research/quinn/cr_scratch/step2_system_concept.md decision 7 |
| `collet.slit_width_seed` | ASSUMED | Echo registry seed w_s about 1.5 mm; confirmed in research/quinn/cr_scratch/step2_system_concept.md decision 7 |
| `collet.min_slit_clamped` | ASSUMED | Echo registry seed |
| `collet.min_wall` | ASSUMED | design rule: minimum collet wall at the cone top, checked by C6 and C9 (formerly print.min_wall); not a printer value |
| `collet.web_strain_allow` | ASSUMED | Register row (design assumption, not a material property) |
| `collet.core_seat_height` | ASSUMED | Topologist W-2: relief hole bottom z 3.0 clears the ledge top by 0.5 (no OCC tangency); ledge shear 0.30 MPa at 204 N (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `collet.core_seat_width` | ASSUMED | Designer 8.5 gate 3(a): SF 4.54 at 10 MPa; holds SF 2 down to 4.41 MPa (core compressive strength not on file); bearing land 3.25 on the governing core d 90 - 1.5; ledge ID 82.0 at d 90 stays 1.0 radial over the 80 floor hole; was 3 (core weight seat width, leaves the bore open; Designer name core_stop_width, renamed) [Step 8.5 production, Design Note 60] |
| `collet.notch_azimuth_offsets_deg` | ASSUMED | rim notch azimuths relative to receiver.key_offset_deg; the first rim_notch_count entries are cut; each lies 15 deg from the nearest slit and relief hole (research/quinn/cr_scratch/step5_loftsman_collet_definition.md) |
| `collet.label_azimuth_offset_deg` | ASSUMED | label window centre relative to receiver.key_offset_deg; off the probe azimuths 67, 187, 307 and clear of every slit (research/quinn/cr_scratch/step5_loftsman_collet_definition.md) |
| `collet.label_window_width` | ASSUMED | label window chord, tangential; 3 mm margin to the nearest slit edge (research/quinn/cr_scratch/step5_loftsman_collet_definition.md) |
| `collet.tool_overshoot` | ASSUMED | boolean tool extent beyond a part face so no tool face is coincident with a part face; not a part dimension (research/quinn/cr_scratch/step5_loftsman_collet_definition.md) |
| `collet.rim_notch_width` | ASSUMED | rim notch (research/quinn/cr_scratch/step3_designer_params.md) |
| `collet.rim_notch_depth` | ASSUMED | rim notch (research/quinn/cr_scratch/step3_designer_params.md) |
| `collet.label_text_format` | ASSUMED | grip-window label, lo and hi from collet.grip_window_lo/hi |
| `collet.label_height` | ASSUMED | at least 6 per S2-4 |
| `collet.label_depth` | ASSUMED | label relief depth |
| `collet.file_name_pattern` | ASSUMED | file name, e.g. collet_092p5 for 92.5 mm |
| `collet.chamfer_angle_deg` | ASSUMED | bore lead-in chamfer angle from the axis; the lip fillet turns through the same angle (research/quinn/cr_scratch/step5_loftsman_collet_definition.md) |
| `collet.chamfer_floor` | ASSUMED | chamfer floor at 45 deg (research/quinn/cr_scratch/step3_designer_params.md R3) |
| `collet.bore_lip_radius` | ASSUMED | bore lip radius (research/quinn/cr_scratch/step3_designer_params.md) |
| `collet.colour` | ASSUMED | colour per size, smallest to largest; a finish, not a printer input; redundant with notch count |
| `collet.slit_ligament` | ASSUMED | axial, relief hole edge to far end face; hole bottom z 3.0 clears ring top z 2.0 (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `collet.length` | ASSUMED | Sean S1 2026-12-08 (step8.6 production pass): short collet, collet.length 32 = collet.slit_length 25 + collet.slit_ligament 3 + collet.relief_hole_dia 8 / 2, so step8lib.derived() dL = 0; reverses Design Note 60 (b) D5 B (was [96, 128]); Quinn receiver note item 4 (3 to 4 x 32) [Step 8.6 write-back, Design Note 61] |
| `collet.print_orientation` | ASSUMED | 8.4 working value (work order 1.4) [Step 8.5 write-back, Design Note 60] |
| `collet.cone_length` | ASSUMED | Sean S1 2026-12-08: the full cone over the 32 collet at cone.alpha 10 (= collet.length); derived() dr = (32 - chain.H 30) tan 10 = 0.353 radial, which keeps the holder bore top at the Step 7 cone-top radius (was 96, D5 B) [Step 8.6 write-back, Design Note 61] |
| `thread.pitch` | ASSUMED | Design Notes 3 seed, carried by research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md (hand, pitch 8) |
| `thread.flank_deg` | ASSUMED | Design Notes 3 symmetric 45/45 seed, carried by research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md |
| `thread.starts` | ASSUMED | Design Notes 3 single start, carried by research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md |
| `thread.min_engage_pitches` | ASSUMED | Echo registry seed |
| `thread.hand` | ASSUMED | research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md section 6 (hand, pitch 8, 45/45, single start) |
| `thread.runout_land` | ASSUMED | receiver runout land below the thread run, root radius, z 36.5 to 40.5 (Loftsman step3 section 1) (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `thread.tool_groove_fraction` | ASSUMED | helical sweep tool groove height must stay below 0.9 x pitch (freecad_api_reference helix rule); sets tool overshoot, not a part dimension (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `cone.alpha` | ASSUMED | taper half-angle; self-lock tan 10 = 0.176 < mu_k,min 0.25 (research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md section 6; research/quinn/cr_scratch/step2_system_concept.md decision 2) |
| `cone.alpha_release` | ASSUMED | RETIRED releasing-cone fallback, reference only: misses 10 N m at d = 90 within 12 N m and costs +11.26 mm of thread major (research/quinn/cr_scratch/step2_system_concept.md decision 2) |
| `chain.t_c` | ASSUMED | Design Notes 3 seed |
| `chain.H` | ASSUMED | Design Notes 3 seed |
| `chain.t_h` | ASSUMED | Design Notes 3 seed |
| `chain.t_b` | ASSUMED | Design Notes 3 seed |
| `chain.h` | ASSUMED | Design Notes 3 seed |
| `fit.c_r` | ASSUMED | generic seed; E2 deflection c_r/10 = 0.035 mm; coupon at Step 8 settles |
| `fit.g_a` | ASSUMED | generic seed; coupon at Step 8 settles |
| `fit.seat_clearance` | ASSUMED | gameplan test F1 seed (formerly print.seat_clearance) |
| `fit.model_contact_gap` | ASSUMED | normal gap modelled on every class C pair, lower part face moved -n (research/quinn/cr_scratch/step3_topologist_crossreview.md section 2) |
| `fit.min_contact_patch` | ASSUMED | A1a floor on the class C patch area per pair (a zero-area line contact fails); positive floor chosen as 1 mm2, below every modelled face contact; seat.min_contact_area governs the holder/collet pair |
| `fit.c_r_min` | ASSUMED | T3 floor on measured radial crest clearance: 0.10 = 2 x the E2 tessellation deflection c_r / 10 (0.035) rounded up; built c_r 0.35 passes |
| `fit.g_a_min` | ASSUMED | T3 floor on the total axial flank gap at the pitch line: 0.10 = 1/3 of fit.g_a 0.30; built g_a 0.30 passes |
| `fit.holder_receiver_gap` | DECLARED | S1 declared G 0.2 (step12.2_manager_close.md G6; work order 1.4) [Step 8.5 write-back, Design Note 60] |
| `seat.min_contact_area` | ASSUMED | gameplan test F1 seed |
| `wingnut.span` | ASSUMED | design value: hand-torque arm from the Loftsman model (T7), not a printer limit; Step 3 confirms |
| `wingnut.wing_count` | ASSUMED | wing planform (research/quinn/cr_scratch/step3_designer_params.md) |
| `wingnut.wing_height` | ASSUMED | wing seed; at least 30 (S2-5); NOT the 40 mm floor offset used in stop.collar_top_z |
| `wingnut.wing_root_width` | ASSUMED | wing planform (research/quinn/cr_scratch/step3_designer_params.md) |
| `wingnut.wing_tip_width` | ASSUMED | wing planform (research/quinn/cr_scratch/step3_designer_params.md) |
| `wingnut.wing_thickness` | ASSUMED | wing planform (research/quinn/cr_scratch/step3_designer_params.md) |
| `wingnut.edge_radius` | ASSUMED | wing edge radius (research/quinn/cr_scratch/step3_designer_params.md) |
| `wingnut.hand_clearance` | ASSUMED | hand access below the wings for turning them (research/quinn/cr_scratch/step3_designer_params.md S2-5) |
| `stop.pad_thickness` | ASSUMED | stop pad thickness below stop.height_z (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `stop.pad_xy` | ASSUMED | stop pad centre; y = column face 244 - stop.pad_length/2 (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `stop.pad_hole_dia` | ASSUMED | stop pad M6 clearance holes, two at x = +-stop.pad_hole_x, so the pad carries a boolean record (data71) (Step 6 Pass 1 assumption) |
| `stop.pad_hole_x` | ASSUMED | stop pad hole offset from the pad centre, equal to profile.slot_offset (Step 6 Pass 1 assumption) |
| `stop.owner` | DECLARED | gate B5: metal hard stop belongs to the upper assembly; wing nut only tightens the collet |
| `stop.g_stop` | DECLARED | plain mechanical clearance between the cutter lowest point at the hard stop and the collar top (wings included), at the highest clamped nut position (research/quinn/cr_scratch/step2_system_concept.md ICD row Stop gap); design choice, no standard cited |
| `stop.margin` | ASSUMED | F4 margin seed |
| `stop.pad_width` | ASSUMED | hard-stop face pad on the column face (research/quinn/cr_scratch/step3_designer_params.md) |
| `stop.pad_length` | ASSUMED | 60 x 60 = 3600 mm2 against 1000 N (research/quinn/cr_scratch/step3_designer_params.md) |
| `holder.flange_thickness` | ASSUMED | t_f 8 in the Loftsman stack: plate top minus flange underside = 16 = flange 8 + nut plate 8 (research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md section 4) |
| `holder.key_length` | ASSUMED | axial, from holder bottom (research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md section 3) |
| `holder.insert_count` | ASSUMED | M6 inserts for the collar screws (Loftsman step3 section 9) (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `holder.insert_circle_radius` | ASSUMED | M6 insert circle radius (Loftsman step3 sections 7 and 9) (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `holder.insert_dia` | ASSUMED | M6 tap drill diameter for the insert bore (ISO 261 coarse thread, 5.0) (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `holder.insert_depth` | ASSUMED | insert bore depth into the holder top, 2 x M6 diameter (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `holder.index_notch_width` | ASSUMED | Rule P index notch on the flange rim, tangential (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `holder.index_notch_depth` | ASSUMED | Rule P index notch, radial from the flange rim; angle is -receiver.key_offset_deg (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `holder.print_orientation` | ASSUMED | 8.4 working value (work order 1.4) [Step 8.5 write-back, Design Note 60] |
| `receiver.key_slot_width` | ASSUMED | asymmetric key slot in the register wall (research/quinn/cr_scratch/step3_designer_params.md) |
| `receiver.key_offset_deg` | ASSUMED | slot off-diametral so only one holder orientation fits (research/quinn/cr_scratch/step3_designer_params.md) |
| `receiver.spigot_od` | ASSUMED | Engineer seed: receiver locating spigot into the base plate hole, wall at least 5 outside thread.major 149.58 (needed by base.spigot_hole_dia; the Designer named it without a value) |
| `receiver.register_chamfer` | ASSUMED | rim inner chamfer at 45 deg, pilot lead; counted in the T9 insertion 47.75 (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `receiver.floor_hole_dia` | ASSUMED | debris hole below the smallest core ledge ID 82.0 at d 90 (collet.core_seat_width 5), 1.0 radial margin (Designer 8.5 gate 3(a)); was ledge ID 81.0 at d 85, 0.5 radial (research/quinn/cr_scratch/step3_geometry_crossreview.md) [Step 8.5 production, Design Note 60] |
| `nut.glyph_length` | ASSUMED | tighten and loosen glyph length along its direction: shaft 4.2 + head 5.8 = wing 14 minus 2 x 2.0 walls = NT8 head length (research/quinn/cr_scratch/step6_loftsman_fixpass.md D3) |
| `nut.shaft_width` | ASSUMED | glyph shaft width (research/quinn/cr_scratch/step6_loftsman_fixpass.md D3) |
| `nut.head_width` | ASSUMED | glyph arrowhead width; radial window 95.64 (skirt 95.14 + 0.5) to 109.0 (tip fillet start) (research/quinn/cr_scratch/step6_loftsman_fixpass.md D3) |
| `nut.head_length` | ASSUMED | glyph arrowhead length (research/quinn/cr_scratch/step6_loftsman_fixpass.md D3) |
| `nut.skirt_z_lo` | ASSUMED | dust skirt bottom, nut frame (research/quinn/cr_scratch/step6_loftsman_definition.md section 2); dust skirt, not the reading face (the reading face is nut z 0, witness.index_face_nut_z) |
| `nut.skirt_z_hi` | ASSUMED | dust skirt top, 2 below the wing underside z 16 (research/quinn/cr_scratch/step6_loftsman_definition.md section 2) |
| `nut.skirt_rim` | ASSUMED | dust skirt vertical rim height at the outer radius (research/quinn/cr_scratch/step6_loftsman_definition.md section 2) |
| `nut.skirt_embed` | ASSUMED | dust skirt embed into the nut body so the fuse shares volume (research/quinn/cr_scratch/step6_loftsman_definition.md section 2) |
| `nut.lift_play` | ASSUMED | p, plate top to collar underside; replaces 1.5 (research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md D-3) |
| `nut.washer_pocket_depth` | ASSUMED | washer.thickness 1.3 stands 0.5 proud, so pocket 1.3 - 0.5 = 0.8 |
| `nut.arrow_depth` | ASSUMED | arrow relief depth (research/quinn/cr_scratch/step3_designer_params.md) |
| `nut.tommy_hole_dia` | ASSUMED | tommy-bar socket holes (research/quinn/cr_scratch/step3_designer_params.md) |
| `nut.tommy_hole_count` | ASSUMED | tommy-bar socket holes (research/quinn/cr_scratch/step3_designer_params.md) |
| `nut.tommy_hole_depth` | ASSUMED | tommy-bar socket holes (research/quinn/cr_scratch/step3_designer_params.md) |
| `nut.release_marker` | ASSUMED | release marker (research/quinn/cr_scratch/step3_designer_params.md S2-7b) |
| `nut.washer_window_count` | ASSUMED | three radial notches show the washer colour; absence shows a bare flange (research/quinn/cr_scratch/step3_designer_params.md S2-7d) |
| `nut.washer_window_width` | ASSUMED | radial notch width (research/quinn/cr_scratch/step3_designer_params.md S2-7d) |
| `nut.tommy_boss_od` | ASSUMED | four bosses at 45 + 90k deg; hole bottom r 78.14, 3.0 over the thread root (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `nut.tommy_grip_radius` | ASSUMED | hand grip centroid radius on the bar: loads.hand_force_bar 100 N x 0.150 m = 15 N m (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `nut.pad_count` | ASSUMED | press pads at 0/120/240 deg (research/quinn/cr_scratch/step3_topologist_crossreview.md W-5) |
| `nut.pad_arc` | ASSUMED | pad arc length at r 71.5 (research/quinn/cr_scratch/step3_topologist_crossreview.md W-5) |
| `nut.pad_height` | ASSUMED | equals nut.washer_pocket_depth (research/quinn/cr_scratch/step3_topologist_crossreview.md W-5) |
| `nut.pad_id` | ASSUMED | 0.10 radial interference on washer.od 143.2; common volume 2.40 mm3 in 3 pieces (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `nut.pad_overlap_min` | ASSUMED | class P floor on nut/washer common volume: designed 2.40 (nut.pad_id note), built 2.387; below 2.0 a pad is missing (research/quinn/cr_scratch/step7_loftsman_definition.md Revision 1; orchestrator ruling replaces the Topologist 2.30) |
| `nut.pad_overlap_max` | ASSUMED | class P ceiling on nut/washer common volume: 2.40 designed + 0.05 (research/quinn/cr_scratch/step7_loftsman_definition.md L5 table) |
| `nut.tab_width` | ASSUMED | anti-rotation tab, inner r 70.6; gaps 0.5 tangential per side, 1.0 radial (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `nut.tommy_hole_bottom_r` | ASSUMED | tommy hole bottom radius, 3.0 over the thread root r 75.14 (Loftsman step3 section 6); boss end radius = this + nut.tommy_hole_depth (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `nut.tab_inner_radius` | ASSUMED | anti-rotation tab inner radius: washer notch floor r 69.6 + 1.0 radial gap (Loftsman step3 section 6) (research/quinn/cr_scratch/step3_engineer_first_solids.md) |
| `nut.release_shaft_width` | ASSUMED | NT8 release arrow shaft width; NT8 recess area matched to the NT4 glyph recess area within 10 percent (Orchestrator ruling, Step 6 fix pass item 3) |
| `nut.release_head_width` | ASSUMED | NT8 release arrowhead base width, radial (Orchestrator ruling, Step 6 fix pass item 3) |
| `nut.release_head_length` | ASSUMED | NT8 release arrowhead length, tangential; shaft length follows from nut.release_dead_turn_deg (Orchestrator ruling, Step 6 fix pass item 3) |
| `nut.print_orientation` | ASSUMED | 8.4 working value (work order 1.4) [Step 8.5 write-back, Design Note 60] |
| `register.g_reg` | ASSUMED | radial register fit, holder in receiver bore; the Step 8 coupon settles it (research/quinn/cr_scratch/step2_system_concept.md tolerance budget) |
| `collar.od` | ASSUMED | research/quinn/cr_scratch/step2_loftsman_crossreview_reply.md section 4 |
| `collar.hole_dia` | DECLARED | clearance hole through the collar ring over each holder insert bore (M6 clearance, equal to bracket.hole_dia); opens the Dia 5 insert bores so the ring forms no void shell (research/quinn/cr_scratch/step7_loftsman_definition.md Revision 1; step7_topologist_crossreview.md E1) |
| `washer.type` | ASSUMED | key renamed from washer.material (gate B2 printer-key filter bans the name material); always fitted, adopted design response (research/quinn/cr_scratch/step2_system_concept.md decision 4) |
| `washer.id` | ASSUMED | research/quinn/cr_scratch/step2_system_concept.md decision 4 |
| `washer.od` | ASSUMED | research/quinn/cr_scratch/step2_system_concept.md decision 4 |
| `washer.thickness` | ASSUMED | research/quinn/cr_scratch/step2_system_concept.md decision 4 |
| `washer.retention` | ASSUMED | a lip on a washer standing 0.5 proud overlaps it when seated; pads nut.pad_* (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `washer.notch_width` | ASSUMED | radial tab notch, Rule P feature (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `washer.notch_depth` | ASSUMED | radial, notch floor r 69.6, 1.2 of ring left (research/quinn/cr_scratch/step3_geometry_crossreview.md) |
| `column.spacing` | ASSUMED | VOID 2026-12-07 (base rails deleted; columns at frame_upper.radius 290 (Quinn 12.4, Notes from Quinn item 3); ICD_FIELDS entry waits on N8/N9): column centres on the rail centrelines (rails at y = +-274); 488 mm clear for the drill body (research/quinn/cr_scratch/step2_system_concept.md decision 9) |
| `hoist.anchor_member` | ASSUMED | VOID 2026-12-07 (no hoist eye on the jig, shop hook (R2-15e); manual raise RETIRE R2-16n; ICD_FIELDS entry waits on N8/N9): U15 (research/quinn/cr_scratch/step2_system_concept.md); two 728 mm lengths are on hand |
| `strap.rating` | ASSUMED | 4 x the 20.8 kg core; proven by H10 (research/quinn/cr_scratch/step2_system_concept.md U14) |
| `strap.handle_radial` | ASSUMED | rigid side handle at 0.55 L; no overhead anchor (research/quinn/cr_scratch/step2_system_concept.md U14) |
| `rest.ring` | ASSUMED | C-ring inner radius, outer radius, thickness; inner 58 keeps the roller pin span 59.255 to 78.005 clear of the bore (research/quinn/cr_scratch/step6_loftsman_fixpass.md D2) |
| `rest.pin` | ASSUMED | roller pin diameter; the pin bridges the 0.5 gap to the ring (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.mouth_deg` | ASSUMED | C-ring mouth, centred on -X (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.block` | ASSUMED | column block x, y, z; interface plane at the column face (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.hinge_boss_dia` | ASSUMED | hinge boss at y = rest.arm_length (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.arm` | ASSUMED | arm width and height to the ring (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.roller_height` | ASSUMED | roller height, centred on the roller plane z = 0 (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.ring_z_lo` | ASSUMED | C-ring bottom: roller top 15 + rest.roller_pin_gap 0.5 (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.roller_pin_gap` | ASSUMED | axial gap between roller top and ring (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.handle_dia` | ASSUMED | close handle diameter; length rest.close_handle_length (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.detent_depth` | ASSUMED | detent notch depth in the boss at 90 deg swing (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.detent_width` | ASSUMED | detent notch width, tangential on the boss (Step 6 Pass 1 assumption, Step 9 refines) |
| `rest.tower` | ASSUMED | release tower tangential width and radial depth (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.tower_inboard_r` | ASSUMED | release tower inboard face radius (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `rest.height_positions` | ASSUMED | detents above the seat for the 0.5 m and 0.75 m cores (research/quinn/cr_scratch/step2_system_concept.md U16) |
| `rest.roller_count` | ASSUMED | three linked rollers (research/quinn/cr_scratch/step2_system_concept.md U16) |
| `rest.centre_repeatability` | ASSUMED | to datum B (research/quinn/cr_scratch/step2_system_concept.md U16) |
| `rest.release_tower` | ASSUMED | trip tower on the arm, cam released by the upper assembly lug (research/quinn/cr_scratch/step2_system_concept.md U16) |
| `rest.cam_lug_radius` | ASSUMED | flush with the cutter lowest point (research/quinn/cr_scratch/step2_system_concept.md U16) |
| `rest.roller_dia` | ASSUMED | steady rest roller (research/quinn/cr_scratch/step3_designer_params.md) |
| `rest.arm_length` | ASSUMED | steady rest arm (research/quinn/cr_scratch/step3_designer_params.md) |
| `rest.swing_clear_radius` | ASSUMED | arm swing clear radius (concept U16) |
| `rest.close_handle_length` | ASSUMED | close handle (research/quinn/cr_scratch/step3_designer_params.md) |
| `rest.hold_open_detent` | ASSUMED | rest holds open on a detent (research/quinn/cr_scratch/step3_designer_params.md) |
| `rest.pose_core_d` | ASSUMED | core diameter of the modelled rest pose (research/quinn/cr_scratch/step6_loftsman_fixpass.md D2) |
| `rest.slot_clear` | ASSUMED | pin slot clearance per side in the ring (width) (Orchestrator ruling, Step 6 fix pass item 2) |
| `rest.slot_depth` | ASSUMED | pin slot depth up from the ring bottom; the pin top fuses into the slot ceiling (Orchestrator ruling, Step 6 fix pass item 2) |
| `friction.mu_k` | ASSUMED | Register row (design assumption, not a material property) |
| `friction.mu_c` | ASSUMED | Register row |
| `friction.mu_t` | ASSUMED | Register row |
| `friction.bearing` | ASSUMED | Register row |
| `profile.series` | DECLARED | research/quinn/cr_scratch/step0_human_stock_80-20.md |
| `stock.on_hand` | DECLARED | step0_human_stock_80-20.md (human states exactly this; shared with other projects) |
| `stock.cut_cost` | DECLARED | QMRD3 order document via step0_human_stock_80-20.md |
| `frame.end_x` | ASSUMED | VOID 2026-12-07 (Quinn NO ROLE: NO ROLE in R2-7 (star base, Detail 12.4 item 9); end member centre ...): end member centre x (+-) (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `frame.support_x` | ASSUMED | VOID 2026-12-07 (Quinn NO ROLE: NO ROLE in R2-7 (star base, Detail 12.4 item 9); plate support cent...): plate support centre x (+-) (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `frame.notch` | ASSUMED | VOID 2026-12-07 (Quinn NO ROLE: NO ROLE in R2-7 (star base, Detail 12.4 item 9); datum C slot-line ...): datum C slot-line notch on one rail: across, along, depth (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `hardware.tnut_thread` | DECLARED | step0_human_stock_80-20.md |
| `hardware.tnut_type` | DECLARED | human use on 30-series stock (research/quinn/cr_scratch/step3_human_gate_decisions.md) |
| `hardware.tnut_sku` | DECLARED | human use on 30-series stock (research/quinn/cr_scratch/step3_human_gate_decisions.md) |
| `hardware.bracket_class` | DECLARED | step0_human_stock_80-20.md; Design Notes 7 |
| `hardware.bracket_leg_min` | DECLARED | full-size rule, gate: minimum leg 57 mm and width 57 mm (research/quinn/cr_scratch/step2_system_concept.md bracket choice rule); no bracket below it |
| `hardware.purchased_bracket_joints` | ASSUMED | four outer corners take the purchased 57 mm class, two per joint (research/quinn/cr_scratch/step2_system_concept.md) |
| `hardware.printed_bracket_joints` | ASSUMED | four plate-support ends take the printed 68 mm bracket, two per joint (research/quinn/cr_scratch/step2_system_concept.md) |
| `hardware.bracket_sku` | ASSUMED | geometry matches the human's STEP (57.35 x 57.35 x 57.0 mm, plate 6.0 mm, VERIFIED); the part number is unconfirmed: 8020.net returned 403, Zoro lists '8 hole 57mm 14089' (research/quinn/cr_scratch/step3_engineer_hardware_confirm.md section 2); verify SKU and leg length at purchase |
| `hardware.brackets_per_joint` | ASSUMED | Engineer assumption |
| `hardware.tnuts_per_bracket` | ASSUMED | the 14089 listing is 8 holes (4 per leg, Zoro); the 2 holes assumed before conflicted with it. Assumption: every hole takes a T-nut, so 8 per bracket, applied to purchased and printed brackets alike (the printed bracket slots are assumed to form the same 2 x 2 pattern per leg, 7.0 mm wide). Set to 2 only if the human wants one T-nut per leg |
| `hardware.baseplate_fasteners` | ASSUMED | Engineer assumption: slotted base-plate holes to frame |
| `hardware.spare_fraction` | ASSUMED | Engineer assumption |
| `hardware.screw_length_bracket` | ASSUMED | QMRD3 inventory lengths 10/16/20/25/30 (stock file); on-hand treated as nil, Design Notes 12 |
| `hardware.screw_length_baseplate` | ASSUMED | same |
| `hardware.adjust_interface` | ASSUMED | adjust interface (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `hardware.tnut_fit_30series` | DECLARED | fit in the 30-6060 slot is declared by human use on 30-series stock (research/quinn/cr_scratch/step3_human_gate_decisions.md) |
| `hardware.printed_brackets_per_joint` | ASSUMED | C6 option (a): one printed bracket per plate-support-end joint, inboard; the four outer printed brackets are deleted (rail inner face need 740 mm against 644 mm). Joint capacity with one bracket is DECLARED for Step 12 (research/quinn/cr_scratch/step7_loftsman_definition.md L5; step7_systems_engineer_contract_check.md item 7) |
| `icd.datum_a` | DECLARED | research/quinn/cr_scratch/step12.3_systems_engineer.md section 3 option B and Deletion effects key rows; gate ruling (human, 2026-12-06) item 4 (receiver seat option B, base stack down 12); was base-plate underside [Step 8.3 promotion, Design Note 58] |
| `icd.datum_b` | ASSUMED | research/quinn/cr_scratch/step2_system_concept.md ICD Datum B, decision 5 |
| `icd.datum_c` | ASSUMED | research/quinn/cr_scratch/step2_system_concept.md ICD Datum C, decision 5 |
| `icd.mounting_pattern` | ASSUMED | research/quinn/cr_scratch/step2_system_concept.md ICD Mounting; profile measured in step2_engineer_profile_measure.md |
| `icd.coaxiality_budget` | ASSUMED | budget; chain 0.953, margin 0.047 (research/quinn/cr_scratch/step2_system_concept.md decision 5) |
| `icd.coaxiality_chain` | ASSUMED | [3] restated 0.15 -> 0.022 from guide.running_parallelism (HIWIN Table 2-1-11, C grade, 700 to 900; O8, Loftsman F5) [Step 8.6 write-back, Design Note 61]; 8.5 allocations [Step 8.5 write-back, Design Note 60]: [0] 0.27 stand node pad and stand to the drill axis, set at assembly with a dial on the axis and clamped (pad and flange holes 6.6 on M6 and the T-nut slot float 0.5 do not locate); [1] 0.25 collet to stand = register.g_reg 0.25 (holder in the stand register bore; the collet centres on the holder cone when clamped); was 0.32 and 0.20; earlier text: entries in order: 0.32 stand node pad to member C (radial), 0.20 collet to stand, 0.283 rail to column, 0.15 carriage guide (HGH15CA on HGR15); linear sum 0.953; allocations confirmed or re-split at Steps 8.5 and 8.6 (G-4) (R2-16h; was plate key and stop pin, receiver spigot in plate hole, column foot) [Step 8.3, Design Note 58] |
| `icd.tipover_statement` | DECLARED | R2-16k; R2-12 REPLACED (base.footprint_tip_edge, base.uplift_check); the r16 tip forces retire [Step 8.3, Design Note 58] |
| `icd.cable_exit` | ASSUMED | Design Notes 5, 12 |
| `icd.core_lead_in_capture` | ASSUMED | U12 funnel capture radius, upper assembly only (research/quinn/cr_scratch/step2_system_concept.md) |
| `icd.core_lead_in_centring` | ASSUMED | U12 centring to the drill axis (research/quinn/cr_scratch/step2_system_concept.md) |
| `icd.core_lead_in_bore` | ASSUMED | U12 working bore radius, at least 55.06 for all seven d (research/quinn/cr_scratch/step2_system_concept.md) |
| `icd.torque_reaction` | DECLARED | R2-16j (12.4 base.stand_node); was 'not carried by the base' [Step 8.3, Design Note 58] |
| `icd.mass_target` | ASSUMED | with upper assembly; 25 kg structure (research/quinn/cr_scratch/step2_system_concept.md decision 9) |
| `witness.azimuth_deg` | ASSUMED | receiver.key_offset_deg 37 + 90: reader faces the ruler 90 deg from the key slot (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.channel_width` | ASSUMED | ruler channel width, tangential (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.channel_floor_depth` | ASSUMED | channel floor plane lies thread.minor/2 - 0.30 = 71.99 from the axis: 0.05 to 0.30 under the root cylinder across the width, no tangency (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.line_height` | ASSUMED | graduation line height, axial (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.line_depth` | ASSUMED | graduation line depth below the channel floor (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.band_depth` | ASSUMED | wrong-collet band depth below the channel floor (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.tick_width` | ASSUMED | holder flange tick groove width, tangential (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.tick_depth` | ASSUMED | holder flange tick groove depth, radial from the flange OD (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.tick_height` | ASSUMED | holder flange tick groove height above the flange underside (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.channel_z` | ASSUMED | ruler channel z range in the receiver frame: graduation 0 at 48.5 minus 1.5, top 1.374 above the wrong-collet band top 61.626 (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.line_length` | ASSUMED | graduation line length, tangential, centred on witness.azimuth_deg (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.line_length_major` | ASSUMED | graduation line length at every witness.major_every (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.major_every` | ASSUMED | major graduation and digit every 5th line (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.band_t` | ASSUMED | wrong-collet band strips, tangential range left of the line (t = z x r) (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.digit_t` | ASSUMED | digit pockets, tangential range right of the line (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.digit_height` | ASSUMED | digit pocket height, axial (research/quinn/cr_scratch/step6_loftsman_definition.md section 1) |
| `witness.digit_z_shift` | ASSUMED | digit pocket centre above its line z so no pocket face meets the channel floor edge z 47.0 (research/quinn/cr_scratch/step6_topologist_crossreview.md section 5) |
| `witness.scale_pitch` | ASSUMED | graduation pitch on the witness scale |
| `witness.wrong_collet_band_low` | ASSUMED | gap band below the zone (flange on the rim): wrong collet |
| `witness.wrong_collet_band_high` | ASSUMED | gap band above the zone up to the release gap holder.stroke_gap_R: wrong collet |
| `access.key_sector_deg` | ASSUMED | hand access sector (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `access.key_arm_length` | ASSUMED | arm reach (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `access.head_clear_radius` | ASSUMED | bolt head clearance radius (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `bracket.holes_purchased` | ASSUMED | purchased bracket hole positions along the leg (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.slots_printed` | ASSUMED | printed bracket slot centres along the leg (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.slot_lengths_printed` | ASSUMED | printed bracket slot overall lengths at slots_printed; hardware.printed_bracket_slot_width is the width (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.purchased_leg` | ASSUMED | purchased bracket leg (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.purchased_plate` | ASSUMED | purchased bracket plate (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.printed_leg` | ASSUMED | printed bracket leg (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.printed_plate` | ASSUMED | printed bracket plate (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.width` | ASSUMED | bracket width across the profile face (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.hole_dia` | ASSUMED | purchased bracket clearance hole for M6 (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.across` | ASSUMED | hole and slot offset across the leg from the bracket centre line (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `bracket.face` | ASSUMED | bracket face orientation (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `bolt_down.method` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `bolt_down.count` | DECLARED | no floor fixings [Step 8.3 promotion, Design Note 58] |
| `bolt_down.floor_fastener` | ASSUMED | VOID 2026-12-07 (no floor fixings, bolt_down.count 0 (Quinn 12.4)): floor fastener (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `bolt_down.head_access` | ASSUMED | VOID 2026-12-07 (no floor fixings (Quinn 12.4)): head access (research/quinn/cr_scratch/step3_designer_params.md S2-6) |
| `base.slot_centres` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): slot centres (x, y), long axis X; pattern is not symmetric under a flip about X or Y (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.key_pocket_xy` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): plate key pockets at (+-x, y), underside; y is the datum C slot line (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.pin_pocket_xy` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): stop pin pocket centre; wall x 244.0 touches the pin (contact intended) (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.drain_xy` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): drain hole and tray drain centre (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.column_notch` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): plate edge notch at each column: width, depth from the long edge (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.column_notch_x` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): column notch half-width in x: the notch spans x -35 to +35 about the column at x 0 (research/quinn/cr_scratch/step6_loftsman_definition.md section 3; the 70 x 65 notch is one per long edge) |
| `base.key_pocket_size` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): key pocket square, key 11.5 with 0.25 per side (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.pocket_depth` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): underside pocket depth (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.pin_pocket_size` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): stop pin pocket x, y (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.key_width` | DECLARED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): plate key width, key pocket base.key_pocket_size 12 less 0.25 per side (Step 6 BS4); A3b fit_plate_key_stop_pin = (pocket - key_width) / 2 = 0.25 (research/quinn/cr_scratch/step7_loftsman_definition.md L6) |
| `base.pin_dia` | DECLARED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): end-member stop pin diameter in the stop pin pocket (Step 6 BS4) (research/quinn/cr_scratch/step7_loftsman_definition.md L6) |
| `base.pin_x` | DECLARED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): stop pin centre x: pocket wall x 244.0 touches the pin edge, 247 - pin_dia / 2 (Step 6 BS4) (research/quinn/cr_scratch/step7_loftsman_definition.md L6) |
| `base.drain_hole_dia` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): plate drain hole, 0.5 radial over tray.drain_dia 25 (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `base.plate_thickness` | DECLARED | base plate deleted (Design Notes 26); research/quinn/cr_scratch/step12.3_systems_engineer.md section 3 option B and Deletion effects key rows; gate ruling (human, 2026-12-06) item 4 (receiver seat option B, base stack down 12) [Step 8.3 promotion, Design Note 58] |
| `base.slot_width` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): M6 clearance slot, 7 mm as the measured printed bracket |
| `base.slot_length` | ASSUMED | VOID 2026-12-07 (base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0)): slotted hole length |
| `base.floor_contact` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py); T5 floor pads and the plywood sheet, research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b) [Step 8.3 promotion, Design Note 58] |
| `base.floor_pad` | DECLARED | steel shim plate 210 (along the member) x 60 x 2 under each base member, centred on its column (R - 105 to R + 105), clamped between the member and the plywood by the plywood bolts through it (base.plywood_bolts); a 2 mm steel shim washer at every other plywood bolt keeps the member straight over the 2 mm gap; Topologist T5 (research/quinn/cr_scratch/step12.4_cross_review.md); research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b) [Step 8.3 promotion, Design Note 58] |
| `base.foot_gusset` | DECLARED | user direction 2026-12-07 (gusseted CF-PC brackets at every column foot); not counted in the stiffness; research/quinn/cr_scratch/step12.4_engineer_layout.md ; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.foot_gusset_height` | DECLARED | above the foot plate top; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.foot_gusset_material` | DECLARED | CF-PC (human: brackets in CF-PC); research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58]; value repointed (Decision K-2) |
| `base.foot_gusset_print_orientation` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_layout.md ; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.foot_gusset_s` | DECLARED | radial s of the gusset envelope: column inboard face frame_upper.radius - profile.width / 2 to frame_upper.radius + 100; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.foot_gusset_t` | DECLARED | /t/ of the gusset envelope from the column side face, 50 across; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.layout` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py); R2-7 plan and members unchanged [Step 8.3 promotion, Design Note 58] |
| `base.node_bracket_leg` | DECLARED | printed node-bracket leg along each member side face [Step 8.3 promotion, Design Note 58] |
| `base.node_bracket_material` | DECLARED | CF-PC (human: odd-angle brackets in CF-PC, on hand) [Step 8.3 promotion, Design Note 58]; value repointed (Decision K-2) |
| `base.node_bracket_print_orientation` | DECLARED | R2-7 node-bracket text (base.node_brackets); research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.node_brackets` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_layout.md Base re-layout (R2-7) (research/quinn/cr_scratch/step12.4_layout/base_layout.py, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) [Step 8.3 promotion, Design Note 58] |
| `base.plywood` | DECLARED | 3/4 in plywood, 3 ft x 3 ft (914.4 x 914.4 x 19.05), loose on the floor; user addition to 6b (2026-12-07): base bolted to a 3/4 in plywood sheet 3 ft x 3 ft, loose on the floor, no floor anchors [Step 8.3 promotion, Design Note 58] |
| `base.plywood_bolt` | DECLARED | length: 11.05 plywood above the counterbore + 1.6 washer + 2 pad or shim + 2.2 slot lip (ASSUMED, 30-series) + 4 T-nut (ASSUMED) = 20.85 to the T-nut top; M6 x 25 leaves 4.15 past the nut in the slot; user addition to 6b (2026-12-07): base bolted to a 3/4 in plywood sheet 3 ft x 3 ft, loose on the floor, no floor anchors; research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b) [Step 8.3 promotion, Design Note 58] |
| `base.plywood_bolts` | DECLARED | 19 x M6 (world x, y): per arm A, B, C at 65, 215, 290 (two, both slot lines) and 365 from the axis, slot lines alternating t +15 / -15; C behind the hub at 85 and 145; two at the hub under the stand node pad; research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b) [Step 8.3 promotion, Design Note 58] |
| `base.spare_extrusion` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.stand_node` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_layout.md Base re-layout (R2-7) (research/quinn/cr_scratch/step12.4_layout/base_layout.py, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) [Step 8.3 promotion, Design Note 58] |
| `base.stand_node_size` | DECLARED | pad 120 x 120 x 8 steel, bolted (was welded in the free_base.py SHS star); research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.stand_node_tol` | DECLARED | pad centre on the drill axis; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `base.stand_node_bolts` | ASSUMED | plan points (world x, y) of 4 x M6 ISO 4762 through the stand flange and the pad into roll-in T-nuts in C's top slots (x +-15), one set, no A or B slot bolts; heads in the plinth cavity, driven through the receiver floor hole with the collet out, head r 34.15 inside r 40 (Designer re-check R-1, work order 7.1) [Step 8.5 write-back, Design Note 60] |
| `base.foot_gusset_wall` | ASSUMED | Designer row 5 (work order 6.4): least rib thickness on the mid-t section [Step 8.5 write-back, Design Note 60] |
| `base.foot_gusset_sleeve` | ASSUMED | sleeve OD, bolt hole, sleeve length (Designer row 5, work order 6.4) [Step 8.5 write-back, Design Note 60] |
| `base.node_wedge_bolt_length` | ASSUMED | M6 x 16 ISO 4762 8.8 in all 32 node_wedge leg holes (Designer production gate FIX 1). Grip: leg wall 8, tip 8.0 below the member face; slot floor 9.165 below, clearance 1.165. Thread engagement 8.0 - tnut.neck 2.2575 = 5.74 against the tnut.body proxy nut 6.0 (ASSUMED), short of full-nut engagement by 0.26; strip capacity about pi x 6 x 5.74 x 0.6 x 240 = 15.6 kN per bolt against the worst bolt load of the node_wedge_n5 rating. DERIVED arithmetic on ASSUMED nut data [Step 8.5 fix pass, Design Note 60] |
| `base.foot_gusset_inner_chamfer` | ASSUMED | 6 x 45 along the gusset inner corner (column side face to foot plate top) clear of the a4 foot fillet (leg 5.66) (Topologist R4, O5) [Step 8.6 write-back, Design Note 61] |
| `tray.wall` | ASSUMED | tray wall (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `tray.floor_min` | ASSUMED | tray floor thickness at the drain end (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `tray.hole_r` | ASSUMED | tray hole for the receiver spigot, 1.0 over receiver.spigot_od/2 (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `tray.relief` | ASSUMED | column relief at each long edge: width, depth inward from the edge, y 241 to 260 (research/quinn/cr_scratch/step6_loftsman_definition.md section 3; research/quinn/cr_scratch/step6_topologist_crossreview.md section 5) |
| `tray.length` | ASSUMED | debris tray (research/quinn/cr_scratch/step3_designer_params.md) |
| `tray.width` | ASSUMED | debris tray (research/quinn/cr_scratch/step3_designer_params.md) |
| `tray.depth` | ASSUMED | debris tray (research/quinn/cr_scratch/step3_designer_params.md) |
| `tray.lip_z` | ASSUMED | tray lip below the wings (research/quinn/cr_scratch/step3_designer_params.md); wing underside z fixed at Step 5 |
| `tray.drain_dia` | ASSUMED | drain (research/quinn/cr_scratch/step3_designer_params.md) |
| `tray.floor_slope_deg` | ASSUMED | floor fall to the drain along x, both directions from the drain (3.0 gives floor 26.53 at the wall, over 25) (research/quinn/cr_scratch/step6_loftsman_fixpass.md D5) |
| `tray.drain_plug` | ASSUMED | drain plug |
| `tray.cross_fall_deg` | ASSUMED | floor fall to the drain along y, both directions from the drain (research/quinn/cr_scratch/step6_loftsman_fixpass.md D5) |
| `tray.fall_x` | ASSUMED | floor fall x extent, inner wall to inner wall: tray.length/2 - tray.wall, replaces tray.ramp_x (research/quinn/cr_scratch/step6_loftsman_fixpass.md D5) |
| `caddy.web` | ASSUMED | wall between sockets (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `caddy.border` | ASSUMED | border outside the outer sockets (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `caddy.floor` | ASSUMED | floor under the sockets (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `caddy.row_spacing` | ASSUMED | row spacing, staggered rows of 4 and 3 at pitch 154.08 (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `caddy.rows` | ASSUMED | sockets per row; sum equals collets.count (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `caddy.label_width` | ASSUMED | size label recess width; height collet.label_height, depth collet.label_depth (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `caddy.label_gap` | ASSUMED | size label recess edge off the socket wall (research/quinn/cr_scratch/step6_topologist_crossreview.md section 5) |
| `caddy.socket_clear` | ASSUMED | per side on collet OD; socket count is collets.count (Designer caddy.socket_count merged) |
| `caddy.socket_depth` | ASSUMED | collet caddy socket depth |
| `gauge.cavity` | ASSUMED | cavity diameter and depth from below (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `gauge.handle` | ASSUMED | handle bar on top: length, width, height (research/quinn/cr_scratch/step6_loftsman_definition.md section 5) |
| `gauge.length` | ASSUMED | alignment gauge length |
| `strength.tensile_design` | ASSUMED | design assumption, not a material property (Step 2 key renamed per research/quinn/cr_scratch/step3_designer_params.md section 4) |
| `plug.head_dia` | ASSUMED | drain plug head (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `plug.head_h` | ASSUMED | drain plug head height (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `plug.flange_dia` | ASSUMED | drain plug flange (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `plug.flange_t` | ASSUMED | drain plug flange thickness (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `plug.shank_dia` | ASSUMED | drain plug shank, 0.5 radial clearance in tray.drain_dia 25 (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `plug.shank_h` | ASSUMED | drain plug shank length = tray.floor_min (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `plug.lug_length` | ASSUMED | plug grip lug length along X (research/quinn/cr_scratch/step6_loftsman_fixpass.md D6) |
| `plug.lug_width` | ASSUMED | plug grip lug width (research/quinn/cr_scratch/step6_loftsman_fixpass.md D6) |
| `plug.lug_height` | ASSUMED | plug grip lug height above the head top (research/quinn/cr_scratch/step6_loftsman_fixpass.md D6) |
| `plug.lug_embed` | ASSUMED | plug grip lug embed into the head (research/quinn/cr_scratch/step6_loftsman_fixpass.md D6) |
| `foot.size` | ASSUMED | VOID 2026-12-07 (no floor fixings, bolt_down.count 0 (Quinn 12.4)): bolt-down foot plate x, y, z (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `foot.m6_xy` | ASSUMED | VOID 2026-12-07 (no floor fixings, bolt_down.count 0 (Quinn 12.4)): M6 holes at (x, +-y), slot pitch 30 (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `foot.m6_hole` | ASSUMED | VOID 2026-12-07 (no floor fixings, bolt_down.count 0 (Quinn 12.4)): M6 clearance hole (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `foot.m8_x` | ASSUMED | VOID 2026-12-07 (no floor fixings, bolt_down.count 0 (Quinn 12.4)): M8 floor fastener hole x, 28 from the rail end (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `foot.m8_hole` | ASSUMED | VOID 2026-12-07 (no floor fixings, bolt_down.count 0 (Quinn 12.4)): M8 clearance hole (research/quinn/cr_scratch/step6_loftsman_definition.md section 3) |
| `tnut.body` | ASSUMED | T-nut proxy body: across, along, height; PZRT 3030 has no CAD on disk (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `tnut.neck` | ASSUMED | T-nut proxy neck: across, along, height = profile.slot_neck_depth (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `tnut.hole` | ASSUMED | T-nut proxy tapped hole, M6 tap drill region (research/quinn/cr_scratch/step6_loftsman_definition.md section 4) |
| `tnut.chamfer` | ASSUMED | T-nut proxy long bottom edges chamfered 3.5 x 45 deg (research/quinn/cr_scratch/step6_topologist_crossreview.md section 5) |
| `pose.core_lift_R` | DECLARED | core stand-in bottom above the collet core ledge in pose R: collet/core R gap 1.0 against the 0.5 floor (research/quinn/cr_scratch/step7_loftsman_definition.md L2) |
| `cutter.lead_in_height` | DECLARED | lead-in ring height above the funnel throat, working bore icd.core_lead_in_bore (research/quinn/cr_scratch/step7_loftsman_definition.md L3) |
| `bottom_bracket.blade_thickness` | DECLARED | radial-flexure blade in each foot (thin in s), under an 8 mm bolting pad (R2-8) [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.box_down` | DECLARED | torsion-box bottom below the flange bottom; printed bounding box <= 300 [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.box_wall` | DECLARED | torsion-box wall (R2-8), the two side walls at t +-(59.7 - 6) are the s-z gussets [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.diaphragms` | DECLARED | three t-z diaphragms 6 thick inside the torsion box at these s (R2-8 gussets): hold the box section so the closed-section torsion formula holds [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.form` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) Brackets (R2-8); research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md sections 1, 2; L5 counterbore depth, research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b) [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.k_crank` | ASSUMED | gusseted torsion box (s 125.0 to 232.0, h 213.3, walls 12, diaphragms) under F b: G_zx J / L / b^2, J = 4 A^2 t / perimeter 3.634e+07, L 88.0, G across layers (E_z); band x0.5 to x2 [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.k_foot` | ASSUMED | stabilizer foot 39 x 160 less the camera notch, through-bolts: E_z f1h I_foot / t_f / b^2 (3b J4 basis); band x0.5 to x1.5 [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.material_grade` | DECLARED | R2-8 (the Engineer, 2026-12-07): CF-PC [Step 8.3 promotion, Design Note 58]; leaf renamed from 'material' (gate B2 printer-key regex, Decision K-2) |
| `bottom_bracket.print_orientation` | DECLARED | research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md section 1 (load plane in XY) [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.wall` | DECLARED | body closed-box wall [Step 8.3 promotion, Design Note 58] |
| `bottom_bracket.washer_plate` | ASSUMED | t, w, l: steel plate under the 4 HGH15CA M4 heads (one block), 4 holes on 26 x 26 (Designer row 19, Correction 6.0.5, work order 6.4) [Step 8.6 write-back, Design Note 61] |
| `descent.arm_z` | DECLARED | descent arm underside z_A: R1 build height + 79.44 with the lift stack (gate 3g); post from the arm top to the pad [Step 8.3 promotion, Design Note 58] |
| `descent.cleat_bolts` | ASSUMED | count, column near-wall hole (14 OD crush sleeve), cleat-plate and far-wall hole; M8 x 90 8.8 along t at s 290, z_S 1100.5 / 1150.5 through the vertical cleat plate descent.cleat_plate and the column, heads on the plate, nuts on the far flank (Designer gate 3(a), FIX 1; production ruling O1) [Step 8.6 write-back, Design Note 61] |
| `descent.pad_bolts` | ASSUMED | count, hole: 2 x M6 through the pad into the post top (tapped M6, drill 5.0, 12 deep) (Designer row 27, work order 6.4) [Step 8.6 write-back, Design Note 61] |
| `descent.shim_set` | ASSUMED | steel shim thicknesses under each pad, set coplanar to descent.pad_coplanar_tol 0.05 at fitting (Designer row 27, work order 6.4) [Step 8.6 write-back, Design Note 61] |
| `descent.cleat_plate` | ASSUMED | vertical plate t x s x z: /t/ 30 to 42 on the column arm-side face, s 270 to 310, z_S 1085.5 to 1165.5; the horizontal web /t/ 42 to 70.96 at the arm height joins it to the arm (Designer gate 3(a), O1) [Step 8.6 write-back, Design Note 61] |
| `descent.cleat_bolt_z` | ASSUMED | z_A of the 2 cleat bolts (z_S 1100.5 / 1150.5, pitch 50), s 290 on the tube centreline (Designer gate 3(a), O1) [Step 8.6 write-back, Design Note 61] |
| `descent.pad_cbore` | ASSUMED | counterbore D x depth for the 2 x ISO 4762 M6 heads (dk 10, k 6) in the pad top: heads 0.5 below the contact face, 5.5 under the head (Topologist R3, O5) [Step 8.6 write-back, Design Note 61] |
| `frame_upper.foot` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `frame_upper.foot_plate_x` | DECLARED | across the member: carries the two printed foot gussets at /t/ base.foot_gusset_t (was 90; 210 at R2-7); research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58] |
| `frame_upper.radius` | DECLARED | R2-6: inboard rail with the top-bracket flange in front of the jack screw: r_j 205 + screw 7 + g 10 + printed flange 10 + profile.width / 2 30 + guide.carriage_height 28 = 290; ring rim / nut housing alone give 285 (research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) section 1) [Step 8.3 promotion, Design Note 58] |
| `frame_upper.weld_sequence` | ASSUMED | Sean S3 2026-12-08 (flat bolted tie ring); Designer M-7; was M-8 welded box with stub and top-flange welds [Step 8.6 write-back, Design Note 61] |
| `frame_upper.tie_form` | ASSUMED | Sean S3 2026-12-08: flat laser-cut S355 ring r 200 to 326, 12 thick, bolted to a 12 cap plate welded on each column top (cap fillet a4 all round, outside, reachable); replaces the M-8 welded box (no stub or top-flange welds). Rated against the box in results/step8_ratings.json tie_ring_flat and _cases_8_6.tie_ring_compare [Step 8.6 write-back, Design Note 61] |
| `frame_upper.tie_ring_thickness` | ASSUMED | S3 flat ring plate, S355 laser cut, underside at frame_upper.top_tie_z (z_S 2056.45) [Step 8.6 write-back, Design Note 61] |
| `frame_upper.cap_plate_thickness` | ASSUMED | S3: cap plate 60 x 60 on each column top, z_S 2044.45 to 2056.45 (tube shortened 12), welded to the tube fillet a4 all round [Step 8.6 write-back, Design Note 61] |
| `frame_upper.tie_bolts` | ASSUMED | S3: per column count, ring hole (M8 clearance ISO 273 medium), cap tap drill (M8 x 1.25 tapped through 12 cap): 4 x M8 x 25 8.8 at s 272 / 308, t +-18; plus 2 x D8 dowels reamed through ring and cap at fit-up (t +-18 at s 290) after the column tops are set in the frame fixture [Step 8.6 write-back, Design Note 61] |
| `guide.block_length_listing` | DECLARED | kit listing block length; the model keeps guide.carriage_length 61.4 (HGH15CA catalogue overall length with end seals); confirm on arrival [Step 8.3 promotion, Design Note 58] |
| `guide.k_carriage_radial` | ASSUMED | HGH15CA class radial rigidity about 200 N/um per block (guide.carriage_ktheta source); one block credited in the tangential series term; band x0.7 to x1.3 [Step 8.3 promotion, Design Note 58] |
| `guide.k_rail_mount` | ASSUMED | HGR15 on the 60 x 60 x 4 column face, M4 at 60 pitch tapped in the 4 mm wall (blind rivet nut alternative); two bolts under the block, wall bending and thread; band x0.5 to x2 [Step 8.3 promotion, Design Note 58] |
| `guide.k_stab_couple` | ASSUMED | two-block value accepted by Quinn 2026-12-07 (DN 29), expr dropped at 8.3; one-block estimate open as B7-2 (N18): two HGH15CA end to end resist F b as a couple at pitch p plus two yaw springs; band x0.7 to x1.3 [Step 8.3 promotion, Design Note 58]; Decision K-1 |
| `guide.kit_rail_length` | DECLARED | iMetrx kit, 2 x HGR15 1200 + 4 x HGH15CA per kit, two kits bought (Detail 12.3 item 3 R1); measure on arrival [Step 8.3 promotion, Design Note 58] |
| `guide.lift_block_count` | DECLARED | one HGH15CA per lift carriage (3b: one block holds at a <= 150) [Step 8.3 promotion, Design Note 58] |
| `guide.rail_face` | DECLARED | R2-1 (human, 2026-12-06): rails on the face toward the drill axis [Step 8.3 promotion, Design Note 58] |
| `guide.stab_block_count` | DECLARED | one HGH15CA per stabilizer carriage (Quinn handoff note item 6; Design Note 55 (4)); Quinn 12.3 value 2 (gate ruling 2026-12-06 item 3) [Step 8.3 promotion, Design Note 58] |
| `guide.stab_block_pitch` | DECLARED | block centre to centre, blocks end to end (end seals touching), one 10 mm plate on both [Step 8.3 promotion, Design Note 58] |
| `guide.stab_hang_offset` | DECLARED | b: stabilizer carriage pair centre below the stabilizer mid-plane (bottom bracket hangs down); >= 153.80 (flange top g below the lift motor at top_stop); capture_end carriage bottom 104.94 above the foot plate [Step 8.3 promotion, Design Note 58] |
| `guide.stab_lower_block_offset` | DECLARED | lower block centre above the stabilizer mid-plane: the R1 b = 600 position, which holds the 615.6 rail limit (gate ruling (human, 2026-12-06) item 1) [Step 8.3 promotion, Design Note 58] |
| `guide.stack_clear` | DECLARED | g_min between the lift carriage / top bracket and the anchor at capture_end, and the flange and the nut housing (S6 neighbour g_min) [Step 8.3 promotion, Design Note 58] |
| `guide.stiffness_stabilizer_frame` | ASSUMED | two-block value accepted by Quinn 2026-12-07 (DN 29), expr dropped at 8.3; one-block estimate open as B7-2 (N18): stabilizer-to-frame, jig on the floor (no anchors), 30-6060 star with printed node wedges, worst pose top_stop; low band 0.2092 (bracket chain low, node joints x0.3, member J x0.5, floor contact x0.3); requirement stabilizer.stiffness_min 0.143; research/quinn/cr_scratch/step12.4_engineer_build.md Rerun: floor contact (2026-12-07) (research/quinn/cr_scratch/step12.4_layout/floor_base.py) [Step 8.3 promotion, Design Note 58]; Decision K-1 |
| `guide.type` | DECLARED | Detail 12.4 R2-1, R2-2; research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) section 2 [Step 8.3 promotion, Design Note 58] |
| `guide.block_bolt_hole` | ASSUMED | M4 clearance, ISO 273 medium; HGH15CA flange holes in the printed brackets (work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `guide.block_bolt_pattern` | DECLARED | HGH15CA top mounting holes B 26 x C 26 (guide.block_bolt_cbore source); work order 1.4 [Step 8.6 write-back, Design Note 61] |
| `guide.rail_bolt_pitch` | ASSUMED | HGR15 catalogue P 60 (catalogue class, not fetched; work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `guide.rail_bolt_end` | ASSUMED | HGR15 catalogue E 20 at the bottom end of each cut run; the top cut end takes 21.4 (upper 701.4) and 22.8 (lower 762.8) (DERIVED); work order 1.4 [Step 8.6 write-back, Design Note 61] |
| `guide.rail_bolt_tap_drill` | ASSUMED | ISO M4 tap drill; M4 tapped in the 4 mm tube wall (frame_upper.member_wall), 5.7 threads (work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `guide.running_parallelism` | DECLARED | HGH15CA on HGR15, accuracy grade C (normal), rail length 700 to 900 row (701.4 run): 22 um (HIWIN 'Linear Guideway Technical Information', 25th edition, February 2026, FORM G99TE25-2602, Table 2-1-11 Accuracy of running parallelism (HG-15 via Table 2-1-3), https://www.hiwinsupport.com/download/tech_doc/gw/Linear_Guideway-(E).pdf) [Step 8.6 write-back, Design Note 61] |
| `jackscrew.length` | DECLARED | 900 - 79.44: jackscrew.top_guide_z held at 1863.5; drawn bar (screw_end bottom to guide top) 831.56, was 911.00; gate 3g ruling 3 (human, 2026-12-07): capture max 500; anchor / lift motor / coupling / load-cell stack moved up 79.44 (research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) Travel (R2)) [Step 8.3 promotion, Design Note 58] |
| `jackscrew.placement` | DECLARED | R2-5: screw, nut housing, stop sleeve, guide and its bracket, anchor and its bracket, lift motor, coupling and load cell inboard of the rails; the rails run above and below the lift stack (research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) section 3) [Step 8.3 promotion, Design Note 58] |
| `jackscrew.lube_rule` | DECLARED | Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf page 7 ('KP2K-30-type grease in accordance with DIN 51502'; 'lubricated every 500 cycles'; clean and regrease when dirty, yearly in normal conditions). Holds liftload.capture_mu 0.15; for The Systems Engineer: ASSEMBLY note list item (8.7 maintenance) [Step 8.6 write-back, Design Note 61] |
| `jackscrew.nut_model` | DECLARED | Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf pages 28 to 29 [Step 8.6 write-back, Design Note 61] |
| `jackscrew.nut_flange_od` | DECLARED | EBFM14x3 D4 48 h11 (Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf page 29) [Step 8.6 write-back, Design Note 61] |
| `jackscrew.nut_flange_thickness` | DECLARED | EBFM14x3 L2 12 (Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf page 29) [Step 8.6 write-back, Design Note 61] |
| `jackscrew.nut_length` | DECLARED | EBFM14x3 L1 35 (Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf page 29); stands 35 - 12 - ring 12 = 11.0 above the ring top [Step 8.6 write-back, Design Note 61] |
| `jackscrew.nut_body_od` | DECLARED | EBFM14x3 D1 28 h9 (Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf page 29) [Step 8.6 write-back, Design Note 61] |
| `jackscrew.nut_flange_holes` | DECLARED | EBFM14x3 count, D6, PCD D5 (Dold Mechatronik datasheet 'Trapezoidal screws and thread nuts', Version 2023_04_17, https://www.dold-mechatronik.de/documents/Datasheets/Trapezoidal-screws/Datasheet-trapezoidal-screws-and-thread-nuts.pdf page 29); 3 used at 120 deg [Step 8.6 write-back, Design Note 61] |
| `link.angle` | DECLARED | pinion.angle [Step 8.3 promotion, Design Note 58] |
| `link.count` | DECLARED | one per pinion azimuth [Step 8.3 promotion, Design Note 58] |
| `link.form` | DECLARED | kept in R2 (research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) section 7): the link carries the hung stabilizer so the printed brackets carry no sustained load (3b section 3); research/quinn/cr_scratch/step12.3_hanger_design.md R1 5; gate ruling (human, 2026-12-06) item 5; Loftsman L5 (step12.3_cross_review.md, orchestrator ruling 6b): top end tapped, nothing above the ring top [Step 8.3 promotion, Design Note 58] |
| `link.radius` | DECLARED | inside the stabilizer ring (r 100 to 165) and the ring (bore r 130); D9 clearance hole in the stabilizer, M8 tapped blind (insert) in the ring underside (L5; was D9 clearance, Sean-owned change) [Step 8.3 promotion, Design Note 58] |
| `link.rod_d` | DECLARED | M8 [Step 8.3 promotion, Design Note 58] |
| `link.ring_hole_drill` | ASSUMED | M8 helical-coil insert tap drill, catalogue class (not fetched); through the 12 plate, insert from the underside (work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `link.stab_hole` | DECLARED | placeholders.md stabilizer_ring 'three link holes D9' (work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `loadcell.lamp_hole_d` | ASSUMED | Designer row 12 (M-6, enable lamp in the bought lid; work order 6.4) [Step 8.5 write-back, Design Note 60] |
| `loadcell.cable_entry` | DECLARED | count, clearance hole mm, place: one M20 cable gland, clearance 20.5 (EN 60423 M20, DECLARED size); sized for 3 load-cell leads plus 1 supply (count DECLARED, Sean 2026-12-08, 8.5 gate); the x 130 wall is 25.0 from foot_plate_c, too short for a gland body and a cable bend (Designer 8.5 gate FIX 2) [Step 8.5 production, Design Note 60; count DECLARED at the 8.5 gate, Design Note 61] |
| `loadcell.box` | ASSUMED | transmitter box 80 long x 40 deep in plan, standing 50 tall (index order as the proposed layer: length, height, depth; was 80 x 50 x 30). The M20 gland lock nut (about 27.7 across corners) needs the inner depth: 40 - 2 x 2.5 = 35.0 > 27.7 (30 gave 25.0) (Designer production gate FIX 3) [Step 8.5 fix pass, Design Note 60] |
| `loadcell.box_xy` | ASSUMED | box on the plywood top: x 130 to 210, y -300 to -260 (was -270; the back edge stays at y -300, the box grows 10 toward +y for loadcell.box depth 40); Sean placeholder in the 12.4 layout (research/quinn/sketch3d/s3d_report.py SEAN_PLACE) (Designer production gate FIX 3) [Step 8.5 fix pass, Design Note 60] |
| `printed.E_xy` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; Prusament PC Blend Carbon Fiber TDS v2.0, 19-04-2023 (Czech copy https://materialpro3d.cz/user/related_files/technicky-list-4.pdf; text is an image, values from the search index: E 2.6 +- 0.1 and 3.2 +- 0.1 GPa, column labels not read, lower taken); HDT 114 C as printed, 130 C annealed (Prusa blog, https://blog.prusa3d.com/pccf_51028); Z knock-down for short-fibre filaments: Bambu PAHT-CF TDS v2 E 3860 (XY) / 2180 MPa (Z), ratio 0.565 (https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf) [Step 8.3 promotion, Design Note 58] |
| `printed.E_z` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; Prusament PC Blend Carbon Fiber TDS v2.0, 19-04-2023 (Czech copy https://materialpro3d.cz/user/related_files/technicky-list-4.pdf; text is an image, values from the search index: E 2.6 +- 0.1 and 3.2 +- 0.1 GPa, column labels not read, lower taken); HDT 114 C as printed, 130 C annealed (Prusa blog, https://blog.prusa3d.com/pccf_51028); Z knock-down for short-fibre filaments: Bambu PAHT-CF TDS v2 E 3860 (XY) / 2180 MPa (Z), ratio 0.565 (https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf); E_z ASSUMED 0.565 E_xy (CFZ) [Step 8.3 promotion, Design Note 58] |
| `printed.creep_factor` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; ASSUMED: E(1000 h)/E(short-term) at 30 C, stress <= 10 % of yield, power law E(t) = E0 (t / 1 min)^-n fitted to the 1000 h factor; class values from memory (amorphous PETG / ASA, PLA near its aging range, CF-filled PC stiffer in creep); no coupon test; 1000 h [Step 8.3 promotion, Design Note 58] |
| `printed.design_temperature` | ASSUMED | shop maximum, unheated shop in summer; moduli and creep factors are taken at it [Step 8.3 promotion, Design Note 58] |
| `printed.flange_thickness` | ASSUMED | reference printed flange on the block face for the k_rot values; the Engineer's section replaces it [Step 8.3 promotion, Design Note 58] |
| `printed.hdt` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; Prusament PC Blend Carbon Fiber TDS v2.0, 19-04-2023 (Czech copy https://materialpro3d.cz/user/related_files/technicky-list-4.pdf; text is an image, values from the search index: E 2.6 +- 0.1 and 3.2 +- 0.1 GPa, column labels not read, lower taken); HDT 114 C as printed, 130 C annealed (Prusa blog, https://blog.prusa3d.com/pccf_51028); Z knock-down for short-fibre filaments: Bambu PAHT-CF TDS v2 E 3860 (XY) / 2180 MPa (Z), ratio 0.565 (https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf); Prusa blog, as printed [Step 8.3 promotion, Design Note 58] |
| `printed.k_rot_flange_oop` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; J1 printed flange on one HGH15CA face, moment about an in-face axis: E_z f1h I_min / t_f, contact 34.0 x 39.4, t_f 10.0; band x0.5 to x1.5 [Step 8.3 promotion, Design Note 58] |
| `printed.k_rot_flange_twist` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; J1 in-plane twist (tangential load on the inboard-face rail): G_zx f1h J_c / t_f, one block, stuck; slip at mu n F_p r = 21.7 N m (mu 0.3, F_p 986 N at 10 MPa under a DIN 9021 washer); band x0.5 to x1.5 [Step 8.3 promotion, Design Note 58] |
| `printed.k_rot_flange_twist_2blk` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; J1 twist, two blocks end to end: 2 k_twist + (G A_c / t_f) p^2 / 2, p 61.4; band x0.5 to x1.5 [Step 8.3 promotion, Design Note 58] |
| `printed.k_rot_insert` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; J3 ring side, M5 heat-set inserts in a 60 x 60 printed foot: E_z f1h I_foot / L_ins, L_ins 10.0; preload <= pull-out 1500 N / 3 (pull-out ASSUMED); band x0.5 to x1.5 [Step 8.3 promotion, Design Note 58] |
| `printed.k_rot_through` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; J4 ring side, through-bolts with washer plates, same foot: E_z f1h I_foot / t_f; band x0.5 to x1.5 [Step 8.3 promotion, Design Note 58] |
| `printed.material_grade` | DECLARED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md section 1; human picks at the 3g gate [Step 8.3 promotion, Design Note 58]; leaf renamed from 'material' (gate B2 printer-key regex, Decision K-2) |
| `printed.orientation` | DECLARED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md section 2 [Step 8.3 promotion, Design Note 58] |
| `printed.preload_loss_day` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; bolt preload relaxation in a printed clamp, 24 h, same power law [Step 8.3 promotion, Design Note 58] |
| `printed.preload_loss_month` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; bolt preload relaxation in a printed clamp, 720 h, same power law [Step 8.3 promotion, Design Note 58] |
| `printed.yield_xy` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; Prusament PC Blend Carbon Fiber TDS v2.0, 19-04-2023 (Czech copy https://materialpro3d.cz/user/related_files/technicky-list-4.pdf; text is an image, values from the search index: E 2.6 +- 0.1 and 3.2 +- 0.1 GPa, column labels not read, lower taken); HDT 114 C as printed, 130 C annealed (Prusa blog, https://blog.prusa3d.com/pccf_51028); Z knock-down for short-fibre filaments: Bambu PAHT-CF TDS v2 E 3860 (XY) / 2180 MPa (Z), ratio 0.565 (https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf) [Step 8.3 promotion, Design Note 58] |
| `printed.yield_z` | ASSUMED | R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets (E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.pccf; Prusament PC Blend Carbon Fiber TDS v2.0, 19-04-2023 (Czech copy https://materialpro3d.cz/user/related_files/technicky-list-4.pdf; text is an image, values from the search index: E 2.6 +- 0.1 and 3.2 +- 0.1 GPa, column labels not read, lower taken); HDT 114 C as printed, 130 C annealed (Prusa blog, https://blog.prusa3d.com/pccf_51028); Z knock-down for short-fibre filaments: Bambu PAHT-CF TDS v2 E 3860 (XY) / 2180 MPa (Z), ratio 0.565 (https://uwaterloo.ca/rapid-prototyping-centre/sites/default/files/uploads/documents/bambu_paht-cf_technical_data_sheet_v2.pdf); ASSUMED [Step 8.3 promotion, Design Note 58] |
| `printed.envelope_max` | ASSUMED | Quinn step12.4_engineer_layout.md Brackets: 'All at most 300 (asserted)'; work order 1.4 [Step 8.5 write-back, Design Note 60] |
| `printed.density` | ASSUMED | Quinn step12.1b_loftsman/materials.py CFPC rho (step8.2_engineer_w_restatement.md Correction 5); work order 1.4 [Step 8.5 write-back, Design Note 60] |
| `stabilizer.stud_d` | DECLARED | KRE32-PP eccentric collar de 15, Be 11, e 0.5, stud M12x1.5, nut 22 N m (Schaeffler medias datasheet KRE32-PP-A (generated 13.11.2025, distributor copy https://docs.rs-online.com/820c/A700000014855787.pdf); mounting text: Schaeffler medias 'yoke-type and stud-type track rollers' (bore H7, lead chamfer <= 0.5 x 45)): carrier bore D15 H7, chamfer <= 0.5 x 45; Quinn's D19 stud solid is a placeholder envelope (Topologist R2, R2-17f, O5) [Step 8.6 write-back, Design Note 61] |
| `stabilizer.carrier_boss` | ASSUMED | shoulder (boss) D26 x 2 on the carrier top around the stud bore: bore length 12 >= collar width Be 11, so the eccentric collar sits fully in the H7 bore (O5, R2-17f) [Step 8.6 write-back, Design Note 61] |
| `top_bracket.blade_thickness` | DECLARED | radial-flexure blade in each foot (thin in s); R2-8: 4 mm CF-PC keeps the 3a 5 mm PETG radial stiffness (1150 N/mm) within 5 % and raises t stiffness [Step 8.3 promotion, Design Note 58] |
| `top_bracket.form` | DECLARED | research/quinn/cr_scratch/step12.4_engineer_layout.md (The Engineer, 3a, research/quinn/cr_scratch/step12.4_layout/r2_layout.py) Brackets (R2-8); research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md sections 1, 2; L5 counterbore depth, research/quinn/cr_scratch/step12.4_engineer_build.md Revision pass (6b) [Step 8.3 promotion, Design Note 58] |
| `top_bracket.material_grade` | DECLARED | R2-8 (the Engineer, 2026-12-07): CF-PC; gussets do not pay here: the governing terms are the J1 flange-on-block twist and the radial blades, which must stay thin in s [Step 8.3 promotion, Design Note 58]; leaf renamed from 'material' (gate B2 printer-key regex, Decision K-2) |
| `top_bracket.print_orientation` | DECLARED | research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md section 1 (load plane in XY) [Step 8.3 promotion, Design Note 58] |
| `top_bracket.washer_plate` | ASSUMED | t, w, l: steel plate under the 4 HGH15CA M4 heads in the counterbore floor, 4 holes on 26 x 26 (Designer row 18, Correction 6.0.5, work order 6.4) [Step 8.6 write-back, Design Note 61] |
| `layout.g_min` | DECLARED | Quinn 12.4 acceptance: 'no pair below g_min 10'; work order 1.4 [Step 8.5 write-back, Design Note 60] |
| `rating.sf_min` | ASSUMED | 8.4 working value (work order 1.4); Sean rules at 8.5 [Step 8.5 write-back, Design Note 60] |
| `stand.form` | ASSUMED | work order M-1, 6.2 row 7, 7.1 Designer R-1; Design Note 60 [Step 8.5 write-back, Design Note 60] |
| `stand.envelope_r` | ASSUMED | Sean S1 2026-12-08: built thread major r 75.14 (thread.major / 2 74.79 + dr 0.353) plus the 8.5 wall 13.57 = 88.71, rounded 89 (was 100 at D5 B, 80 placeholder before) [Step 8.6 write-back, Design Note 61] |
| `stand.height_max` | ASSUMED | printed.envelope_max 300 less 50 (work order 1.4); built 172.5 [Step 8.5 write-back, Design Note 60] |
| `stand.print_orientation` | ASSUMED | 8.4 working value (work order 1.4) [Step 8.5 write-back, Design Note 60] |
| `stand.flange_thickness` | ASSUMED | Designer 1.1 (work order 6.4) [Step 8.5 write-back, Design Note 60] |
| `stand.floor_thickness` | ASSUMED | Designer 1.1 (work order 6.4) [Step 8.5 write-back, Design Note 60] |
| `stand.drain_pocket` | ASSUMED | count, width, height: open from the plinth cavity to the outside, no bolt heads (Designer re-check R-1, work order 6.4 / 7.1); the height is the cavity height [Step 8.5 write-back, Design Note 60] |
| `stand.bolt_clear` | DECLARED | ISO 273 medium M6 clearance, as foot.m6_hole (work order 6.4) [Step 8.5 write-back, Design Note 60] |
| `stand.bolt_length` | ASSUMED | M6 x 22 ISO 4762 8.8 for the 4 stand flange bolts (Designer production gate FIX 1; M6 x 25 bottoms 0.24 on the member C slot floor). Stack: head on an ISO 7093-1 washer (1.6) at z_S 96.65, flange 6, pad 8, tip 6.40 below the C face; slot floor 9.165 below, clearance 2.77. Thread engagement 6.40 - tnut.neck 2.2575 = 4.14 against the tnut.body proxy nut 6.0 (ASSUMED), short of full-nut engagement by 1.86; strip capacity about pi x 6 x 4.14 x 0.6 x 240 = 11.2 kN per bolt against the 1250 N clamp. DERIVED arithmetic on ASSUMED nut data [Step 8.5 fix pass, Design Note 60] |
| `ring.r_max_at_rail` | DECLARED | Notes from Quinn 2026-12-07 item 4 (work order 1.4); built ring r 230 at the rail azimuths [Step 8.6 write-back, Design Note 61] |
| `ring.nut_screw_tap_drill` | ASSUMED | ISO M4 tap drill, 3 per nut on PCD 38, tapped through the 12 plate (O3) [Step 8.6 write-back, Design Note 61] |
| `ring.bracket_bolt_hole` | ASSUMED | M5 clearance, ISO 273 medium; ring and stabilizer holes for the printed bracket feet (work order 1.4, Correction 6.0.4) [Step 8.6 write-back, Design Note 61] |
| `ring.bracket_insert_hole` | ASSUMED | M5 heat-set insert bore in the printed bracket feet, supplier sheet at 8.7 purchasing (work order 6.4) [Step 8.6 write-back, Design Note 61] |
| `ring.material_grade` | ASSUMED | key named material_grade (a key named material is a printer key to common.validate_params); Designer M-3 (work order 6.4); flat plate 12, profile-cut [Step 8.6 write-back, Design Note 61] |
| `ring.support_box_holes` | ASSUMED | plan points per lobe in the lobe frame (radius from the jig axis, tangential offset from the lobe radial): 4 x M6 clearance for the drive support box flange; working values pending the drive-top-end step (Design Note 60 D2: fixed before the ring is cut) [Step 8.6 write-back, Design Note 61] |
| `ring.support_box_hole_d` | ASSUMED | M6 clearance ISO 273 medium; working value pending the drive-top-end step (Design Note 60 D2) [Step 8.6 write-back, Design Note 61] |
| `ring.nut_screw_pcd` | DECLARED | jackscrew.nut_flange_holes PCD 38 (Dold EBFM14x3); 3 of the 6 holes: inboard radial and +-60 from the outboard radial [Step 8.6 write-back, Design Note 61] |
| `ring.nut_screw_thread_d` | ASSUMED | ISO 7379 shoulder screw d 5 x M4 in the D6 flange holes (float 0.5 radial = ring.nut_float); ligament to the pass hole 19.0 - 14.5 - 2.0 = 2.5 (Designer FIX 3, O3) [Step 8.6 write-back, Design Note 61] |
| `top_guide.column_bolts` | ASSUMED | count, column inboard (near) wall hole for the 14 OD crush sleeve, column outer (far) wall hole: M8 8.8 from outside, heads on the column outer face s 320, sleeve s 260 to 316 bearing on the outer wall and the bracket, tapped in the bracket (top_guide.bolt_tap_drill) (Designer FIX 2, Topologist R5, O2) [Step 8.6 write-back, Design Note 61] |
| `top_guide.bolt_tap_drill` | ASSUMED | ISO M8 x 1.25 tap drill in the top-guide bracket, blind s 225 to 260, about 33 engaged (Topologist R5, O2) [Step 8.6 write-back, Design Note 61] |
| `top_guide.crush_sleeve` | ASSUMED | OD, ID, length: steel sleeve s 260 to 316 inside the column, through the D14.2 inboard-wall hole (Designer FIX 2, O2) [Step 8.6 write-back, Design Note 61] |
| `top_guide.switch_tab` | ASSUMED | /t/ of the 3-thick home-switch tab, s 190 to 226: Quinn home_switch /t/ 33.31 to 43.01 + g_min 10 = 53.01; switch on 2 x M2.5 in vertical slots 10 long (s 197 / 207) on 10 standoffs, set at fit-up (Topologist R1, Loftsman F4, O2) [Step 8.6 write-back, Design Note 61] |
| `liftload.capture_mu` | DECLARED | Sean S2 2026-12-08: capture lift rated at thread friction mu 0.15 (lubricated Tr14x3 in gunmetal), demand 0.355 N m against pull-out 0.42 at 150 rpm (84.5 percent used). At mu 0.20 the demand is 0.436 N m, short 3.7 percent: the condition jackscrew.lube_rule controls [Step 8.6 write-back, Design Note 61] |
| `liftmotor.model` | DECLARED | StepperOnline 17HS19-2004S1 drawing DWG A0842 REV 0 'ORIGIN' dated 2025-08-01 (maker PDF, distributor copy https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf; product page https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.holding_torque` | DECLARED | StepperOnline 17HS19-2004S1 drawing DWG A0842 REV 0 'ORIGIN' dated 2025-08-01 (maker PDF, distributor copy https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf; product page https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1); was 0.6 ASSUMED (Design Note 37 C2) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.pullout_150rpm` | DECLARED | pull-out curve '17HS19-2004S PULL OUT TORQUE (2A, 24V HALF STEP)', https://www.oyostepper.com/images/upload/File/17HS19-2004S1_Torque_Curve.pdf (StepperOnline sister store; PDF created 2017-11-14, modified 2019-11-05, no revision printed); 2 A/phase, 24 V supply, half step, driver not stated; StepperOnline's current curve (DM320T, 24 V, 1600 microstep) not read (site refuses automated fetch); 150 rpm = 1000 pps half step, plotted point 42 N cm [Step 8.6 write-back, Design Note 61] |
| `liftmotor.pullout_500rpm` | DECLARED | pull-out curve '17HS19-2004S PULL OUT TORQUE (2A, 24V HALF STEP)', https://www.oyostepper.com/images/upload/File/17HS19-2004S1_Torque_Curve.pdf (StepperOnline sister store; PDF created 2017-11-14, modified 2019-11-05, no revision printed); 2 A/phase, 24 V supply, half step, driver not stated; StepperOnline's current curve (DM320T, 24 V, 1600 microstep) not read (site refuses automated fetch); 500 rpm = 3333 pps half step, read between the plotted points 3000 pps 39 and 4000 pps 33 N cm, reading +-0.01 [Step 8.6 write-back, Design Note 61] |
| `liftmotor.rated_current` | DECLARED | StepperOnline 17HS19-2004S1 drawing DWG A0842 REV 0 'ORIGIN' dated 2025-08-01 (maker PDF, distributor copy https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf; product page https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.body` | DECLARED | NEMA ICS 16, frame 17 (Sean, 2026-12-07; work order 1.4); 17HS19-2004S1 flange 42.3 max (StepperOnline 17HS19-2004S1 drawing DWG A0842 REV 0 'ORIGIN' dated 2025-08-01 (maker PDF, distributor copy https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf; product page https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1)) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.bolt_pattern` | DECLARED | NEMA ICS 16, frame 17: M3 on a 31.0 square (work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.pilot` | DECLARED | NEMA ICS 16, frame 17: pilot boss diameter, height (work order 1.4); 17HS19-2004S1 pilot D22 -0.05 x 2 [Step 8.6 write-back, Design Note 61] |
| `liftmotor.shaft_od` | DECLARED | NEMA ICS 16, frame 17 (work order 1.4); 17HS19-2004S1 shaft D5 -0.012 x 24, D-flat 4.5 [Step 8.6 write-back, Design Note 61] |
| `liftmotor.length` | DECLARED | 17HS19-2004S1 body 48 max (StepperOnline 17HS19-2004S1 drawing DWG A0842 REV 0 'ORIGIN' dated 2025-08-01 (maker PDF, distributor copy https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf; product page https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1)); not a design constraint: liftmotor.rear_keepout governs the space behind the face (work order 1.4) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.rear_keepout` | ASSUMED | from the mounting face, 42.3 square: longest common NEMA 17 body 60 + rear connector 15 + cable bend 20 (work order section 2, W11); the picked body is 48 [Step 8.6 write-back, Design Note 61] |
| `liftmotor.rapid_rpm_max` | DECLARED | Sean S2 2026-12-08: rapid capped at 450 rpm (22.5 mm/s on lead 3): pull-out 0.39 N m at 450 rpm on the curve (liftmotor.pullout_500rpm source) against the rapid demand 0.375 N m; 500 rpm reads 0.37 (short 1.3 percent). Ramps stay clear of the 60 rpm dip (0.30 N m) [Step 8.6 write-back, Design Note 61] |
| `liftmotor.pullout_450rpm` | DECLARED | read off the pull-out curve at 450 rpm (as liftmotor.pullout_500rpm, same curve and drive); +-0.01 reading [Step 8.6 write-back, Design Note 61] |
| `liftsync.trip_face` | ASSUMED | Loftsman F4, O2: the nut housing that carried the trip is VOID under M-3 [Step 8.6 write-back, Design Note 61] |
| `liftsync.lever_free_gap` | ASSUMED | lever tip 1.16 above the top-bracket washer-plate top at park (z_S 1885.55), set at fit-up in the 10 slots (Loftsman F4, O2; was on the nut-housing top) [Step 8.6 write-back, Design Note 61] |
| `liftsync.lever_tip_t_max` | ASSUMED | /t/ of the lever tip, column frame: over the washer plate and 7.1 clear of the M5 bracket head (Loftsman F4, O2) [Step 8.6 write-back, Design Note 61] |

Soft target: `jig.height_target` 2000 mm (DECLARED, gate B6), recorded and reported, not tested; frame 60 + columns 1540 = 1600 mm before overhang (Step 2).
