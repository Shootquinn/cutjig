# Cut Jig Frame and Linear Motion Build Gameplan (Nikki)

**Document(s) under work:** the physical build of the cut jig frame and linear motion system, to `release/assembly_order.md` (Frame build section, Steps 1 to 11); this plan, `research/nikki/gameplan.md`
**Design authority:** Quinn's Fusion model `CUT JIG - QMOD.step` (download form `step_zips/CUT JIG - QMOD.step.zip`). Where it and the repo differ, the QMOD wins. The repo model and release tables are supporting reference for quantities, fasteners, positions and procedure.
**Operational guide:** `method/operational_guide.md`
**Accumulator file:** none, new project
**Other reference files:** `CLAUDE.md`; `release/assembly_order.md`, `release/bom.md`, `release/cut_list.md`, `release/print_list.md`, `release/drilling_templates.md` (all written by `release/gen_release.py`); `research/quinn/gameplan.md` Detail 12.7 (frame and drive lanes 1, 2, 4, 6, 7, 16; lane reports `research/quinn/cr_scratch/step12.7_lane*.md`); `parts_cache/step8/*.json` (part records); `params.yaml` `jig2.*` (frame, drive, stop, cage, vwheel, plates, poses, stand); `CUT JIG - QMOD.step` (Quinn's Fusion model, the design authority; download form `step_zips/CUT JIG - QMOD.step.zip`); `jig_with_topend.step` (repo model; download form `step_zips/jig_with_topend.step.zip`); `Foot Saddle.step`, `Foot Saddle AB.step` (download forms in `step_zips/`)
**Date:** 2026-12-16
**Current step:** 0
**lit_review:** no

---

## Objectives

1. Nikki builds the frame: base T, plywood base, foot saddles, columns, rails, rail stops, top saddles, top triangle.
2. Nikki builds the linear motion system on it: rail blocks, screw supports, motor brackets, lift motors and couplings, top guides, ring group (stabilizer ring, carriage brackets, lead nuts, link sockets and pipes, drill ring), lead screws, V-wheels.
3. The jig ends with the ring group running the full stroke on the rails, driven by three screws that turn free by hand. The core stand on the stem is out of scope.

Document structure: not applicable (build plan, no document produced).

---

## Conventions

- Units mm. Heights on a column are measured up from its bottom end (the column foot).
- Column faces: s runs outward from the jig axis, t across the side faces. The **+t face** of every column is the side face that faces counterclockwise seen from above (the lead-screw side, same hand on columns a, b, c). The rail goes on the **inboard face**, clockwise-side slot.
- M6 T-nuts are roll-in spring-ball (PZRT 3030); they drop in anywhere along an open slot, but load each slot before a bracket, saddle or the plywood covers it. Rail T-nuts are M4 drop-in.
- Fasteners and T-nuts are Quinn's stock; nothing in this plan is a purchase.

---

## Scope and definitions

Release step = the step number in `release/assembly_order.md` "Steps" table where the part goes on. Qty is per jig.

### Frame

| Repo ID | Plain name | What it does | Make | Qty | Release step |
|---|---|---|---|---|---|
| t_crossbar | crossbar | base bar along x under columns a and b | 30-6060, 952 whole, on hand | 1 | 1 |
| t_stem | stem | base bar from the crossbar centre, runs under column c | 30-6060, 644 whole, on hand | 1 | 1 |
| t_joint | base T bracket | joins the stem to the crossbar, one each side of the stem | printed PLA, Quinn's bracket (`8020_bracket_v2_good.step`), 12 x M6 x 16 each | 2 | 1 |
| plywood base | base sheet | floor under the base T | 3/4 in plywood 914.4 x 914.4, shop stock; 42 x M6 x 25 + 18 OD fender washers from below | 1 | 1 (frame seq 4) |
| floor strip | floor strip | 2 mm steel strip under each base bar | S235 60 x 2, cut 952 and 644, shop stock | 2 | 1 (frame seq 4) |
| foot_saddle (feet) | foot saddle A, B, C | socket that holds each column bottom on the base bar; no bolt in the column (0.3 clear each side) | printed PLA, Quinn's design; B = A mirrored; 8 x M6 x 22 into the bar top slots | 3 | 2 |
| column | column | upright; carries the rail, screw support, motor, top guide | 30-6060, 1540 whole, no holes, on hand | 3 | 3 |
| top_bar | top bar | three bars across the column tops forming the top triangle; each shifted 5 toward its column +t | 30-6060, 980 whole, on hand | 3 | 4 |
| foot_saddle (top, QMOD foot_saddle_top) | top saddle | Quinn's saddle C turned upside down over each column top, plate under the top bar; notch in the inboard wall clears the upper rail and block | printed PLA, Quinn's design; 8 x M6 x 22 up into the top bar bottom slots | 3 | 4 |
| Carlos (QMOD) | Carlos's elbow bracket | joins the two top bars at each triangle corner; 248 x 161 x 80, wraps both bars 10 above and 10 below | printed, Quinn's root files `Carlos's Elbow Bracket.stl`, `.3mf` and `Carlos's Elbow Bracket_0.6n_0.2mm_PETG_MK4IS_11h59m.bgcode` | 3 | 4 |
| M6 roll-in T-nut | T-nut | holds every M6 bolt in the extrusion slots | on hand | 192 (frame 96, base 96) | 1 to 7 |

### Linear motion

| Repo ID | Plain name | What it does | Make | Qty | Release step |
|---|---|---|---|---|---|
| rail | linear rail HGR15 | guides the carriages; one line per column on the inboard face, slot t -15: lower 200 piece + upper 1200 piece butted at 340 above the column foot | on hand: 3 upper 1200 whole (factory end up, flush with the column top) + 3 lower 200 cut from one 1200 | 6 pieces | 3 |
| M4 drop-in T-nut + M4 x 16 | rail fastener | holds the rail to the column slot | on hand | 69 (23 per column) | 3 |
| rail_stop | rail stop | U block that wraps the lower rail end, bottom 138 above the column foot; the lower carriage bracket lands on its boss at the bottom of the stroke, and the moving group settles onto the three stops on power loss (the Tr10x8 back-drives) | printed PLA; 8 x M6 x 16 into both side faces | 3 | 3 |
| cage_block | rail block HGH15CA | carriage block on the rail; 2 per column (upper, lower) | on hand | 6 | 3 (slide on), 9 (bolt up) |
| screw_support | screw support | see "screw_support" below | printed CF-PC | 3 | 5 |
| motor_bracket | motor bracket | steel L-bracket that hangs the lift motor under the screw support; its base leg is clamped by the screw support's z 420 bolt row | bought, Anndason steel NEMA 17 L-bracket | 3 | 5 |
| liftmotor | lift motor | NEMA 17 that turns the lead screw; 4 x M3 x 6 to the bracket leg | on hand, StepperOnline 17HS19-2004S1 | 3 | 6 |
| lift coupling (record ids lift_coupling_a/b/c in liftmotor) | coupling | flexible coupling, motor shaft D5 to the plain screw end D10 | bought, uxcell 5-to-10 L25 x D19 | 3 | 6 |
| top_guide | top guide | CF-PC block on the +t face at the column top end; holds a 6000-2RS; the screw hangs from it on a collar + shim on the bearing's inner race; its underside is the stop face for the stabilizer ring at the top of the stroke | printed CF-PC; 4 x M6 x 16 in D11 counterbores | 3 | 7 |
| 6000-2RS | ball bearing 10 x 26 x 8 | one in each top guide and each screw support | bought (10-pack) | 6 | 5, 7 |
| shaft collar + shim | collar DIN 705 A 10 (D20 x 10) + shim ring DIN 988 10 x 16 x 1 | locate the screw on the bearings: top collar on the top-guide bearing, bottom collar 0.1 to 0.2 under the screw-support bearing | stock | 6 + 6 | 10 |
| jackscrew | lead screw | ReliaBot RZ028-1000 Tr10x8 x 1000, 304 stainless, plain, used as supplied; lifts the ring group; axis 40 off the +t face | on hand | 3 | 10 |
| lift_nut | lead nut | brass flange nut on the screw, flange in a D33 x 4 recess under the stabilizer ring, 4 x M3 x 8 from below | on hand, supplied with the screws | 3 | 8 |
| stabilizer_ring | stabilizer ring | 20 aluminium plate that carries both carriages per column, the three lead nuts and the V-wheels | 6061-T6 plate 20, jigsaw from `output/plates/stabilizer_ring_template` (1:1), holes per `release/drilling_templates.md` | 1 | 8 |
| cage_bracket | carriage bracket | joins a rail block to the stabilizer ring tongue; upper one stands on the ring, lower one hangs under it | printed PLA; 4 x M4 x 16 + 40 x 40 x 3 steel washer plate to the block; 6 x M5 x 55 + nylock per column through both feet and the ring | 6 | 8, 9 |
| washer plate | steel washer plate | spreads the block bolts in the bracket flange pocket | S235 flat 40 x 3, 40 x 40 x 3, 4 x D4.5 on 26 x 26 | 6 | 9 |
| link_socket | link socket | printed double socket that holds two PVC pipes; 4 x M5 heat-set inserts, bolted to the ring face | printed PLA | 6 | 8 |
| link_pipe | link pipe | 3/4 in Sch 40 PVC; carries the drill ring above the stabilizer ring; M5 x 50 cross pin each end, drilled at fit-up | on hand, cut 722.0 | 6 | 8 |
| drill_ring | drill ring | 12 aluminium trefoil plate that carries the top end on the link pipes | 6061-T6 plate 12, jigsaw from `output/plates/drill_ring_template` (1:1) | 1 | 8 |
| vwheel | V-wheel | CR-10 eccentric V-wheel on the stabilizer ring top; rides the V-groove collar on the outer drill tube; eccentric spacer sets preload | on hand, CR-10 S5 kit; M5 x 45 + 2 washers + nylock | 3 | 11 |

### screw_support (measured from `build_parts/pd_screw_support.py` and `parts_cache/step8/screw_support.json`)

- Printed CF-PC block on each column's +t face at the lower end of each Tr10x8 lead screw.
- No bushing. A 6000-2RS ball bearing (10 ID x 26 OD x 8) is the bushing. It presses into a D26 x 8 seat pocketed from the block underside, outer race up against the D18..D26 shoulder.
- The D18 through bore above the seat is clearance only. The Tr10 rod and the bearing's inner race must not rub the plastic. The rod is located by the bearing's 10 mm bore.
- The 3 small holes (D3.3 x 10 from below at r 16.5, 120 deg apart) take 3 x M4 x 8 DIN 7984 low-head screws + washers, self-tapped into the print. The washers overlap the outer race and keep the bearing from dropping out of the seat.
- Flange holes: 2 x M6 x 16 at z 385 in D11 counterbores into roll-in T-nuts in the column slots; 2 x M6 x 25 at z 420 through the steel lift-motor bracket base leg into T-nuts (Q3).
- Load: the screw hangs from the top guide (D20 x 10 collar + shim on the 6000-2RS there). This lower bearing carries no down load. It is a radial guide, and at a stall at the bottom of the stroke (capture_end) it takes up-thrust through a bottom collar on a shim under the inner race.
- T-nut heights on the +t face: 303.95 and 338.95 above the column foot, both slots (z 385 and z 420 in model coordinates; column foot is z 81.05).

---

## Reference model: QMOD to repo mapping

`CUT JIG - QMOD.step` is Quinn's simplified Fusion assembly (143 MB, complete; zipped copy `step_zips/CUT JIG - QMOD.step.zip`; screengrab `CUT JIG - QMOD SCREENGRAB 12-16-26.png`). It is the design authority: the humans have taken over design, and where the repo differs, the QMOD wins. The repo model and release are supporting reference. Names below are its PRODUCT entities and their Fusion groups (FRAME, LINEAR MOTION SYSTEM, SLED, CHRISTMAS TREE STAND, DRILL).

### Reading the QMOD (Quinn, 2026-12-16)

- It is simplified for finding your way around, not for counting parts.
- Some components were renamed or became the group's master body: the groups FRAME, LINEAR MOTION SYSTEM and SLED each carry one body of their own (table below).
- Bolts, nuts and most patterns were removed. One instance can stand for all of them: one Carlos elbow is modelled, 3 go on the jig. Some patterns were kept (3 rails, 3 lead screws, 3 columns).
- Quantities and fasteners come from the repo release (`release/bom.md`, `release/assembly_order.md`), never from the QMOD.

| QMOD group | QMOD component | Repo part ID | Note |
|---|---|---|---|
| FRAME | column_a, _b, _c | column | |
| FRAME | foot_saddle_a, _b, _c | foot_saddle (feet) | |
| FRAME | foot_saddle_top_a, _b, _c | foot_saddle (top C inverted) | |
| FRAME | t_joint_0, _1 | t_joint | |
| FRAME | t_stem | t_stem | |
| FRAME | top_bar_a, _b, _c | top_bar | |
| FRAME | FRAME (master body) | t_crossbar | 952 x 60 x 60 bar, y 125.5 to 185.5, z 21 to 81: the crossbar, butting the stem end |
| FRAME | Carlos | Carlos's elbow bracket (replaces repo top_gusset) | 3 per jig (one modelled). 248 x 161 x 80 elbow (root `Carlos's Elbow Bracket.stl` / `.3mf` / `.bgcode`) at the top-triangle corner between bars a and b (azimuth 90, r 448 to 609), z 1611 to 1691: wraps the 60 bars 10 above and 10 below. One per corner; the top saddles sit at the column tops, not at the corners |
| LINEAR MOTION SYSTEM | rail_up_a, _b, _c | rail (upper 1200) | |
| LINEAR MOTION SYSTEM | LINEAR MOTION SYSTEM (master body), rail_low_b, _c | rail (lower 200) | the master body is rail_low_a: 15 x 15 x 200 at z 221 to 421 on column a |
| LINEAR MOTION SYSTEM | rail_stop_a, _b, _c | rail_stop | |
| LINEAR MOTION SYSTEM | jackscrew_a, _b, _c | jackscrew | |
| LINEAR MOTION SYSTEM | lift_nut_a, _b, _c | lift_nut | |
| LINEAR MOTION SYSTEM | liftmotor_a, _b, _c | liftmotor | |
| LINEAR MOTION SYSTEM | lift_coupling_a, _b, _c | lift coupling (liftmotor record) | |
| LINEAR MOTION SYSTEM | motor_bracket_a, _b, _c | motor_bracket | |
| LINEAR MOTION SYSTEM | screw_support_a, _b, _c | screw_support | |
| LINEAR MOTION SYSTEM | top_guide_a, _b, _c | top_guide | |
| SLED | cage_block_up/low_a, _b, _c | cage_block | |
| SLED | cage_bracket_up/low_a, _b, _c | cage_bracket | |
| SLED | drill_ring | drill_ring | |
| SLED | SLED (master body) | stabilizer_ring | 20 thick plate, top at z 1002.4 (repo stabilizer ring top 1002.39) |
| CHRISTMAS TREE STAND | whole group (master body, collets, holder, saddle bars, stand saddles, washer, wingnut) | stand_receiver, collet, holder, saddle_bar, stand_saddle, washer, wingnut | out of scope (core stand is not Nikki's build) |
| SLED | link_pipe_90/210/330_0, _1 | link_pipe | |
| SLED | link_socket_90/210/330_top, _bot | link_socket | |
| SLED | vwheel_a, _b, _c | vwheel | |
| DRILL | DRILL BEVEL GEAR, IRIS BEVEL GEAR, IRIS WORKINGS, MOTOR BOX, PSRU UNIT, INNER BARREL, OUTER BARREL, TEFLON BARREL SLEEVE, and the te_* parts inside them | top end (`release/topend/`) | outside Nikki's scope; INNER/OUTER BARREL and TEFLON BARREL SLEEVE are te_barrel_in, te_barrel_out, te_barrel_sleeve; te_barrel_collar_a/_b is the drill-tube collar the V-wheels ride |

Summary, Nikki's scope (frame, linear motion, sled), by part type: 25 matched, 0 QMOD-only, 0 repo-only. Where the QMOD differs from the repo it governs: Carlos's elbows replace the repo's 6 gusset plates. The QMOD carries no fasteners: take them from the release.

---

## Steps

Nikki builds every step. The Engineer answers model and drawing questions (dimensions, hole positions, renders from the model). Quinn decides design changes. Done means the physical checks in the Done column pass; nothing else is recorded.

| # | Step | Release ref | Assigned To | Done when | Status |
|---|------|-------------|-------------|-----------|--------|
| 0 | Quinn reviews and approves this plan. | none | Quinn (approve), The Manager (plan) | Quinn says go. | Not started |
| 1 | Walk the frame as it stands after the 2026-12-14 build day; mark each step below already done. Lay out the parts for the rest: printed parts per `release/print_list.md`, bought and on-hand parts per `release/bom.md`. | `release/bom.md`, `print_list.md` | Nikki; The Engineer (parts list questions) | Every step below has a status; every part for the next step is on the bench. | Not started |
| 2 | Cut the 3 lower rail pieces (200) from one HGR15 1200. Mark the cuts off the rail's own holes, numbered from the end whose first hole is nearer the end: 20 past hole 1, 20 short of hole 5, 20 past hole 5, 20 short of hole 9, 20 past hole 9, 20 short of hole 13. Abrasive cut-off wheel; deburr. | Frame seq 1; `cut_list.md` | Nikki | Each piece 200 long with holes 40 / 100 / 160 from either end; ends square and burr-free; a block slides onto each piece without catching. | Not started |
| 3 | Base T: load the crossbar and stem T-nuts (top, -y, side and bottom faces, per the T-nut table); butt the stem to the crossbar -y face at its centre; 2 base T brackets, 12 x M6 x 16 each. | Step 1; frame seq 2, 3 | Nikki | Stem square to the crossbar (diagonals from the stem's free end to each crossbar end equal); all 24 bolts tight. | Not started |
| 4 | Floor strips under the bars; base T onto the plywood; 42 x M6 x 25 + fender washers from below (positions P1 to P42 in `drilling_templates.md`). | Step 1; frame seq 4 | Nikki | Base sits flat on the floor without rocking; all 42 bolts tight. | Not started |
| 5 | Foot saddles A and B on the crossbar, C on the stem, 8 x M6 x 22 each, at the rows in the Foot saddles table. | Step 2; frame seq 5 | Nikki | Each saddle at its table position; a column drops into each socket by hand. | Not started |
| 6 | Columns flat on the bench: load the +t face (12) and -t face (4) T-nuts per the per-face table; fit the rails on M4 drop-in T-nuts (lower piece bottom 140 above the column foot, upper piece factory end flush with the column top); snug all screws, run a block across the butt, tighten from the butt outward. Slide the rail stops on and bolt them (8 x M6 x 16 each, bottom 138 above the foot). | Step 3; frame seq 6 | Nikki; The Engineer (T-nut heights) | A block runs across the rail butt with no bump or catch; all 23 rail screws tight per column; rail stop bottom at 138. | Not started |
| 7 | Slide the 6 HGH15CA blocks onto the rails from the top end, lower block first. Keep each block on its plastic shipping rail until it is pushed onto the steel rail so no balls fall out. | frame seq 7 | Nikki | Each block runs the full rail length by hand with even feel and no catch at the butt. | Not started |
| 8 | Stand the columns in the foot saddles; top saddles (C inverted, notch toward the rail) down over the column tops; top bars on the saddles (8 x M6 x 22 each, bottom and top face T-nuts loaded first); 3 Carlos elbows, one over each corner, bolted through its own holes into the top bar T-nuts. The stabilizer ring (599 x 587) does not pass between the top bars: keep one top bar removable for Step 13 (its 8 saddle-to-bar screws and the screws of its 2 Carlos elbows). | Step 4; frame seq 8, 9 | Nikki | Each column plumb (level on two adjacent faces); the three top bars' corner-to-corner lengths equal; column-to-column distances equal at the bottom and at the top; each rail plumb. | Not started |
| 9 | Screw supports on the +t face: press a 6000-2RS into each seat from below until the outer race stops on the shoulder; 3 x M4 x 8 low-head + washers from below (self-tap). Bolt each support with 2 x M6 x 16 at z 385; put the motor bracket base leg under the flange and bolt the z 420 row (2 x M6 x 25) through it. | Step 5 | Nikki | Bearing seated on the shoulder; the 3 washers overlap the outer race; the inner race spins free by finger; the D18 bore is clear of the inner race all round. | Not started |
| 10 | Lift motors under the bracket legs (4 x M3 x 6 each); couplings on the motor shafts. | Step 6 | Nikki | Motor shaft centred under the screw-support bore (look down the bore); coupling turns by hand. | Not started |
| 11 | Top guides on the +t face (4 x M6 x 16 each); 6000-2RS in each top seat. | Step 7 | Nikki | Top-guide bore in line with the screw-support bore below it (a straight edge or string down the screw axis); bearing turns free. | Not started |
| 12 | Ring group on the bench: lead nuts into the stabilizer-ring recesses (4 x M3 x 8 from below); carriage brackets on the ring tongue (6 x M5 x 55 + nylock per column); heat-set inserts in the link sockets; sockets on both rings; link pipes (M5 x 50 cross pins drilled at fit-up); drill ring. Needs both plates jigsawn (Q5). | Step 8 | Nikki; The Engineer (plate templates, hole positions) | Ring group stands on the bench with the drill ring level above the stabilizer ring; every bolt tight; pipes seated in all 12 sockets. | Not started |
| 13 | Ring group into the frame (top bar off, Step 8 note); carriage brackets to the blocks (4 x M4 x 16 + washer plate per block); refit the top bar and its 2 Carlos elbows. | Step 9 | Nikki | Ring group runs up and down the full rail by hand with no binding; the three lower brackets land on the three rail stops together. | Not started |
| 14 | Lead screws down through the top guides and the lead nuts into the couplings. Top: shim + collar on the top bearing's inner race, the screw hangs here. Bottom: shim + collar 0.1 to 0.2 under the screw-support bearing's inner race. | Step 10 | Nikki | Each screw turns free by hand end to end with the ring group on it; the rod touches no plastic in the screw-support D18 bore; bottom collar gap 0.1 to 0.2 by feeler gauge; with the motors unpowered the ring group back-drives down onto the rail stops. | Not started |
| 15 | V-wheels on the stabilizer ring top (eccentric spacer, M5 x 45, nylock below) after the drill tubes and collar are lowered in; set preload with the spacer. Waits on the top end. | Step 11 | Nikki; The Engineer (top-end interface) | Each wheel sits in the collar groove with no gap and turns with light drag; the drill tube moves without play at the ring. | Not started |

---

## Context recipes

| Step | Agent | Files / Excerpts |
|------|-------|-----------------|
| any | The Engineer (Nikki's model and drawing questions) | `CLAUDE.md`; this gameplan; `release/assembly_order.md`; the part's `parts_cache/step8/<part>.json` and `build_parts/pd_<part>.py`; `params.yaml` `jig2.*`; `jig_with_topend.FCStd` for geometry; `CUT JIG - QMOD.step` for Quinn's reference names |

---

## Progress log

| Step | Date | Notes |
|------|------|-------|
| 0 | 2026-12-16 | Plan written. QMOD mapping re-run with Quinn's conventions: the group master bodies are t_crossbar, rail_low_a and stabilizer_ring; Carlos's elbow is 3 per jig. |

---

## Design notes

1. `CUT JIG - QMOD.step` is the design authority (Quinn, 2026-12-16). The repo model and release are supporting reference.
2. The lead screw hangs from the top guide. The screw support at the bottom is a radial guide plus up-thrust stop only. Nothing in the build should push the screw up into the top guide.
3. The Tr10x8 back-drives: with power off the ring group descends onto the three rail stops. Keep hands clear of the ring group when the motors are unpowered.
4. Closed 2026-12-16: `release/assembly_order.md` frame sequence items 6 and 9 now match the per-face T-nut table (+t 12, -t 4 per column; top bar bottom 12, top 4) and call for the 3 top saddles at the column tops. The top-triangle corners take 3 Carlos elbows (QMOD), not the release's gusset plates.
5. Link pipes (Quinn 2026-12-17): 3/4 in PVC, 6 at 722.0. Buy two 10 ft sticks (4 full 722 lengths per stick plus kerfs, about 150 offcut each); 8 ft sticks also work at 3 per stick. The team will try to get Schedule 80 in place of Schedule 40: same OD 26.67 (sockets unchanged), wall 3.91 (Sch 40 is 2.87). If Sch 80 is bought, update params link pipe form, the link_pipe part and the pipe mass.

---

## Open questions

| # | Question | Raised by | Answer | Status |
|---|---|---|---|---|
| Q1 | What goes in the screw support: a bushing or a bearing, and what are the three small holes and the flange holes for? | Nikki | No bushing. A 6000-2RS ball bearing (10 x 26 x 8) is the bushing: press it into the D26 x 8 seat from the block underside until the outer race stops on the D18..D26 shoulder. The D18 bore above it is clearance only; the Tr10 rod and the inner race must not rub the plastic; the bearing's 10 mm bore locates the rod. The 3 small holes (D3.3 x 10 from below at r 16.5, 120 deg apart) take 3 x M4 x 8 DIN 7984 low-head screws + washers self-tapped into the print; the washers overlap the outer race and hold the bearing in. Flange: 2 x M6 x 16 at z 385 in the D11 counterbores into roll-in T-nuts; 2 x M6 x 25 at z 420 through the steel motor-bracket base leg into T-nuts. The screw hangs from the top guide; this bearing carries no down load: it guides the screw sideways and, at a stall at the bottom of the stroke, takes up-thrust through a bottom collar on a shim under the inner race. | Answered 2026-12-16 |
| Q2 | How far did the 2026-12-14 frame build get? Step 1 records it. | The Manager | | Open (Quinn or Nikki) |
| Q3 | z 420 screw-support bolts: the part record says M6 x 20; `release/bom.md` and the Detail 12.7 ruling say M6 x 25. Which length? | The Manager | M6 x 25 ISO 4762. Stack from under the head: flange 14 + steel bracket base leg 3 = grip 17; slot lip 2.26 puts the T-nut top at 19.26 and the 6.0 T-nut bottom at 25.26; the slot floor is at 17 + 9.17 = 26.17. M6 x 25 engages 5.74 of the 6.0 nut with the tip 1.17 clear of the slot floor; M6 x 20 engages 0.74 (fails); M6 x 30 bottoms in the slot. Builder text, part records and `release/bom.md` now all say M6 x 25. | Answered 2026-12-16 |
| Q5 | Who jigsaws the stabilizer ring (20 plate) and drill ring (12 plate), and when are they ready? Step 12 waits on them. | The Manager | | Open (Quinn) |
