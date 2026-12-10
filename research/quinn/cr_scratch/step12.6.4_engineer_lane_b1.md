# Step 12.6.4 lane B1: support boxes, stub shafts, bushings, couplings, motor envelopes (The Engineer, 2026-12-10)

## Corrections to the brief

1. **`tests/probes/probe_topend.py` crashes on every PartDesign Body.** FreeCAD 1.1.4 `Part.getShape(Body)` returns a Compound with one solid. This holds for Sean's washer and drill_ring and for lane 2's te_rod as well as mine (MEASURED). Line 258 calls `sh.CenterOfMass`, which raises AttributeError, and the probe prints TOPEND_PROBE_FAIL. Amendment for the Software Engineer: in `open_bodies`, take `Solids[0]` when the shape holds one solid. My evidence below comes from a scratch copy with that one-line change. `results/probes/` was not written.
2. **TE-B6 against FreeCAD's label renaming.** TE-B6 requires every instance's feature labels to equal the record's `features`. FreeCAD renames a repeated label across Bodies: "Motor mount n23" turns into "Motor mount n001" in the second Body, and lane 2's "dowel" turns into "dowel001" (MEASURED). My scripts turn on the `DuplicateLabels` preference while building (`te_b1_common.dup_labels`, restored afterwards). The labels survive save and reload. Lane 2's records fail TE-B6 on this today (127 errors in the full-cache scratch probe, none on lane B1 parts).
3. **F-14 (TE-B11, s5) and proxies.** `step8pd.proxy_part` creates its document inside step8pd, so the AST check does not see main() create a document. pd_te_motor_envelope.py saves through a local `save_proxy` that follows the same pattern, and passes F-14. Lane 2's pd_te_fastener_heads.py fails F-14 ("never calls preflight_check").
4. **LR2 F3 says the rib carries the loads in the layer plane. It does not.** With the box printed on a side wall, the layers are r-z planes. The rib is an r-t plate, and a z load bends it across the layers. Free-body rows B1-1 and B1-2 cover it; the fix is a bulkhead.
5. **`rotates`.** In the clash probe, `rotates: true` means a revolved envelope about z_F. The stub shafts, bushings and couplings turn about their own radial axes, so all five lane B1 parts carry `rotates: false` (DECLARED).
6. **te_motor_envelope contents.** The brief lists bodies, rear keep-outs and the lead box. I added the pilot boss and the front shaft, so that the box pilot bore and the coupling motor bore have mating solids (line to line, MEASURED 0.0000 gap, 0 common).
7. **The pytest selector.** `-k "B1 or ..."` also selects TE-B10, B11, B14 and B15 by substring.
8. **Helper file.** I wrote `build_parts/te_b1_common.py`, which is shared by the five scripts and is not in the brief's file list. Its name does not match `pd_te_*`, so TE-B11 does not scan it. Lane 2 has the same arrangement in `te_b2_common.py`.
9. **Stub cross hole (orchestrator request).** Each te_stub_shaft has the Ø3 hole as the feature "Cross pin hole", at r 173.08 (te_pinion.cross_pin_r; 35.36 from the toe end, DERIVED) with its axis along t. The probe reads `hole_d` [3.0] (MEASURED) for TE-L6.

## Parts built

All parts are in the lobe frame (x = r, y = t, z = z_F), with Body.Placement = lobe azimuth 90 / 210 / 330 (te_join.lobes = te_pinion.azimuths_*). Stub axes are at z_F -32.00 (drill, te_bevel.apex_z_drill) and 59.91 (iris, te_bevel.apex_z_iris), both DERIVED. Each script ran under freecadcmd; the logs are in the scratchpad.

| Part | Instances | make / material | Features (record = probed labels) | Per instance volume, mass | freecadcmd |
|---|---|---|---|---|---|
| te_support_box | 3 | print / PETG, print_round false | Base pad, Side walls, Bulkhead, Motor mount n23, Motor mount n17, Bushing tubes, Stub ribs, Tube bores, Pilot bore n23, N23 bolt pattern, Pilot bore n17, N17 bolt pattern, Coupling windows, Bolt holes, Nut pockets | 366515.979 mm3, 0.4655 kg (MEASURED volume; PETG 1.27 ASSUMED) | exit 0, STEP8_PD_OK; rerun with the FCStd present: PREFLIGHT match x 3, STEP8_PD_OK |
| te_stub_shaft | 6 | cut / steel | Shaft, Cross pin hole | 10446.334 mm3, 0.0820 kg | exit 0, STEP8_PD_OK |
| te_bushing | 12 | bought / bronze | Flange, Sleeve | 1280.199 mm3, 0.0113 kg | exit 0, STEP8_PD_OK |
| te_jaw_coupling | 6 | bought / aluminium / elastomer | Hub, Stub bore, Motor bore | 12275.773 (12-8) / 12735.231 (12-5) mm3, 0.0331 / 0.0344 kg | exit 0, STEP8_PD_OK |
| te_motor_envelope | 6 (n23, n17 per lobe) | bought / none (proxy, Part::Feature, no Body) | pilot boss, front shaft, body, rear keep-out, lead box (NEMA 23) | 1.15 / 0.39 kg catalogue (ASSUMED) | exit 0, STEP8_PD_OK; rerun: PREFLIGHT xor 0 x 6 |

Every Body equals its OCCT reference solid at save (xor ≤ 1e-5, centre of mass ≤ 1e-3 mm; step8pd `save()` check). Sketches are fully pinned (FP-11 clean).

**Box geometry (lobe frame, mm).** Values are DECLARED from te_box unless tagged.
- Pad: r 178.83 to 262 (te_box.pad_r_out), t ±36, z_F -76 to -63.
- Side walls: t ±30 to ±36, r 178.83 to 257.83, z_F -63 to 84.06.
- Bulkhead: r 178.83 to 188.83, wall to wall, full height (12.6.4 DECLARED).
- Motor wall: r 251.83 to 257.83, split at z_F 17.68 (DERIVED) into Motor mount n23 and n17.
- Bushing tubes: OD 28, bore 16, r 178.83 to 218.83 on both stub axes. Ribs: z_stub ±5 over the tube length.
- Motor wall holes: pilot bores Ø38.1 / Ø22 and bolt patterns 4 x Ø5.5 on 47.14 / 4 x Ø3.4 on 31.0, each 7 deep (wall 6 + 1 run-out).
- Coupling windows: both side walls, r 222.83 to 247.83, z_stub ±15.
- Ring fastening: 4 x Ø6.6 at ring.support_box_holes [238, ±25], [252, ±25]. M6 hex pockets 10.2 x 5.4 on a 4 floor (z_F -72 to -66.6), with an entry slot along t through the pad side face.
- Print envelope: 83.17 x 72 x 160.06 (MEASURED) ≤ 300.

**Fits (lobe 90, MEASURED least distance / common volume mm3).**

| Pair | Least distance | Common volume |
|---|---|---|
| tube bore / bushing OD | 0.0000 | 0 |
| bushing ID / stub | 0.0000 | 0 |
| coupling stub bore / stub | 0.0000 | 0 |
| coupling motor bore / motor shaft | 0.0000 | 0 |
| pilot bore / pilot boss | 0.0000 | 0 |
| motor face / motor wall | 0.0000 | 0 |
| coupling / outer bushing flange | 0.5000 | 0 |
| coupling / box | 2.0000 | 0 |
| stub / box | 2.0000 | 0 |
| NEMA 23 / NEMA 17 envelopes | 7.16 | 0 |

The box pad sits on Sean's drill_ring top face line to line (0.0 gap, 0 common, start pose, z_jig = z_F + 1832.39). At the start pose, no other Sean part comes within 10 mm of any lane B1 instance (MEASURED, all parts_cache/step8 shapes). The full clash sweep belongs to E2.

## Internal check

- **Lane B1 alone:** 33 instances, 528 pairs, 0 pairs with common volume > 1e-9 mm3 (MEASURED).
- **Full current cache** (20 parts from lanes B1 and B2): 21736 pairs, 0 over 1e-9 mm3 (MEASURED, scratch probe).

## Free-body read against the LR2 section 3 table

Rows added for printed features that carry load and are not in the table. Layers are r-z planes (box printed on a side wall, te_box.print_orientation). No stress arithmetic (DN 32 (d)); excluded load classes (M8) are named only as paths.

| # | Part / feature | Real load path | What the print adds | Extra arm | Fix (built) |
|---|---|---|---|---|---|
| B1-1 | te_support_box, stub rib (LR2 F3) | Vertical mesh load and lift-stall fault (F2) at the bushings, stub axis to the side walls | The F3 rib is an r-t plate. A z load bends it as a plate spanning t, so the bending stress runs across the layers | 30 (tube to wall, plate bending across layers) | Bulkhead r 178.83 to 188.83 (t-z plane), wall to wall, pad top to box top, fused to both tubes, both ribs, both walls and the pad. A z load enters the bulkhead in its own plane and goes down to the pad and across to the walls with no plate bending across layers. The rib keeps the r thrust in its own plane. Arm 0 |
| B1-2 | te_support_box, bushing tubes | Tangential tooth force (t) at each stub; its magnitude is drilling or iris torque, an excluded class (M8): path only | The side walls (r-z) would take t out of plane, bending across layers | 30 to 136 (stub height above the pad, side-wall bending) | Same bulkhead: t lies in its plane, so it carries t to the pad as in-plane shear. The side walls are not bent out of plane. Arm 0 |
| B1-3 | te_support_box, tube past the bulkhead | Outer bushing (centre r 213.83) to the bulkhead face r 188.83 | Tube cantilever bending along r; r lies in the layers | 25.0 (DERIVED) in layer | Rib runs the full tube length and ties the tube to both walls along it. No cross-layer stress. None further |
| B1-4 | te_support_box, M6 nut pocket floor (F2) | Under lift, the nut bears down on the 4 floor; the floor carries it into the pad | With a slot along r, the floor would span t as a strip, bending across layers | 5.1 (half the across-flats) | Entry slot along t (te_box.nut_slot_dir proposal). The floor becomes a one-way strip spanning r between the slot walls, so its bending runs along r, in the layers. Arm unchanged, in layer |
| B1-5 | te_support_box, motor mounts | Motor mass on the motor wall (NEMA 23 CG about 38 outboard of the face, half the body; ASSUMED from body length) | Wall bending about t: stress along z, in the layers. M5 nut and M3 heads on the wall inner face are in compression | 38 (inherent to the motor; the print adds none) | none |
| B1-6 | te_support_box, coupling windows | none; the lift path runs inboard of r 222.83 and the motor wall stands on the pad | — | none | none |

Rows F1 to F12 were re-read. My parts touch only F2 and F3. F2 (pad, four existing holes, nuts in compression on the 4 floor) is built as written. F3 is built with the B1-1 bulkhead added.

## Renders

`output/topend/renders/`:
- b1_te_support_box.png
- b1_te_support_box_under.png
- b1_te_stub_shaft.png
- b1_te_bushing.png
- b1_te_jaw_coupling.png
- b1_te_motor_envelope.png
- b1_lobe90_set.png
- b1_all_lobes.png

They are matplotlib shaded tessellations (0.3 mm) of the saved shapes, made because freecadcmd has no GUI.

## Tests

`python -m pytest tests/test_topend.py -q -k "B1 or B3 or B4 or B5 or B6 or B7 or B8 or B12 or B13"`: **15 passed, 11 failed.** No failure names a lane B1 part.

| Red | Reason | Owner |
|---|---|---|
| TE-B1, B4, B5, B10, B12 | MISSING results/probes/topend_fcstd.json | shared probe run (orchestrator) |
| TE-B6, B7, B8, B15 | MISSING results/probes/topend.json | shared probe run; B7 and B15 also wait on the gear parts (Wave C); probe crash (correction 1) |
| TE-B14 | MISSING Designer completeness file | Designer, E1 |
| TE-B11 (s5) | pd_te_fastener_heads.py F-14; te_assemble.py F-14; no ParamsSlice probed | lane 2, lane 3, shared probe |

On the scratch probes, lane B1 parts give 0 errors on TE-B1, B3, B4, B5, B6, B8, B13, H2 (3 boxes, 4 holes each, no extra) and H3 (Sean's ring holes match at all three lobes). B9 is also 0. The scratch probes are Sean's probe_step8_fcstd.py on parts_cache/topend and probe_topend.py with the correction 1 line. Purchase items (bushings 12 + 2, couplings 3 x 12-8 and 3 x 12-5, motors) are listed in the records for the 12.6.8 walk; nothing is decided.

## Files

- `build_parts/pd_te_support_box.py`, `pd_te_stub_shaft.py`, `pd_te_bushing.py`, `pd_te_jaw_coupling.py`, `pd_te_motor_envelope.py`, `te_b1_common.py`
- `parts_cache/topend/{te_support_box, te_stub_shaft, te_bushing, te_jaw_coupling, te_motor_envelope}.FCStd` and `.json`
- `output/topend/renders/b1_*.png`
- `research/quinn/cr_scratch/step12.6.4_key_proposals_b1.md`

## Amendments 12.6.4 P1 and P4, applied 2026-12-10

- **P1:** `mounts_on: ["drill_ring"]` is set on te_support_box.
- **P4:** `rotates_axis` is null on all five records, and `rotates` stays false. The field is record-level in `te_k1`, but my instances spin about six different radial axes. Each part is a solid of revolution about its own axis, or a proxy that does not turn, so no revolved envelope is needed. Each instance carries its own axis as `spin_axis` [[0, 0, z_stub], [cos a, sin a, 0]]; it is null on the bushings, which do not turn.
- **Amendment proposal (Software Engineer):** if a lane sets `rotates: true` on a part with per-instance radial axes, `te_k1` should read `i.get("rotates_axis") or r.get("rotates_axis")`.
- **Records:** regenerated in place; shapes unchanged, no rebuild. `te_b1_common.write_record` and the scripts now write these fields.
- **Tests:** `python -m pytest tests/test_topend.py -q -m s4 -k "K1 or K2 or B"` gives 18 passed, 10 failed. No error line names a lane B1 part. The reds are other lanes' parts not yet built (B1, B2, B4 to B7, B15), a stale probe from before the latest builds (B8 at 22578 of 24753 pairs, B12), and the missing Designer file (B14). TE-K1 and TE-K2 are marked s6, so `-m s4` deselects them.

## Amendment 12.6.4 P4a, applied 2026-12-10

- **Spinning parts:** te_stub_shaft and te_jaw_coupling are `rotates: true` with no `rotates_axis`. Each instance has `spin_axis` [[0, 0, z_stub], [cos a, sin a, 0]] in z_F, the radial axis at lobe azimuth a; z_stub is -32.00 (drill) or 59.91 (iris).
- **Non-spinning parts:** te_support_box, te_bushing and te_motor_envelope are `rotates: false` with no `spin_axis`. The motor envelope is a static keep-out.
- **Records:** regenerated in place; shapes unchanged, no rebuild. The scripts and `te_b1_common.write_record` write the same fields.

## Free-body fix C2-1 on te_stub_shaft, 2026-12-10

- **Change:** te_stub_shaft has a new feature, "Flat", between Shaft and Cross pin hole. It is te_pinion.shaft_flat_depth 1.0 deep over te_pinion.shaft_flat_r 137.72 to 168.83, giving 11.0 across the flat (DERIVED keys).
- **Clocking:** the flat faces +z_F, normal (0, 0, 1). That is 90 deg from the cross pin axis (t), and the same on all six stubs. Lane C2 clocks the D-bore flat to +z_F.
- **Unchanged:** the cross pin at r 173.08 and both bushing journals (r 177.33 to 220.33) stay on round bar. The pin now gives axial location only.
- **Build:** `STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_te_stub_shaft.py` exited 0. The preflight divergence is the expected one (the new Flat feature and the new params), and the rebuild flag authorized the overwrite. STEP8_PD_OK, TE_B1_RECORD_OK.
- **Result:** 10306.292 mm3 and 0.0809 kg per stub (MEASURED). The record keeps rotates true and spin_axis per instance (P4a).
- **Overlap:** each stub against its pinion and both bushings: common 0.00000 mm3, least distance 0.0000, on all 18 pairs (MEASURED).
- **The pinion D bores have not landed.** The pinion files on disk still have a round bore: pinion material inside the flat band reads the same on the top and bottom sides, 0.1823 mm3 each, on all six (MEASURED). The stub-to-pinion overlap check needs a rerun after C2 lands.

## Designer completeness fixes 3 and 4 (2026-12-10): scripts edited, build waits for "go build"

### Fix 3: te_support_box, NEMA 23 M5 nut pockets

The screws go in from the motor side. Each nut drops into a captive hex pocket on the motor wall inner face, so no tool enters the box.

**New features:**
- **"N23 nut bosses"** (Pad), after Motor mount n17. Four bosses at the NEMA 23 bolt pattern on the motor wall inner face: r 244.83 to 251.83 (7 deep), t ±16.57 to ±30 (fused to the side wall), z_hole ±7. The lower pair runs down to the pad top, z_F -63.00 to -48.57; the upper pair spans z_F -15.43 to -1.43. All DECLARED 12.6.4.
- **"N23 nut pockets"** (Pocket), after N23 bolt pattern. Four M5 hex pockets 8.2 across flats x 4.9, r 246.93 to 251.83. The pocket floor is the motor wall inner face (r 251.83), with the full 6 wall behind the nut. Hex corners are on z. An entry slot 8.2 wide runs up (+z) through the boss top: the nut drops in from above and sits on the two lower hex faces, and the hex stops it turning. A 2.1 cap (r 244.83 to 246.93) closes the pocket on the box side.
- **N23 bolt pattern** holes now run through the boss: Ø5.5, 14.0 deep from r 257.83 to 243.83.

**Print orientation** (box on a side wall, build Z = t; layers are r-z planes): the pocket axis r lies in the layers. The face of the pocket and slot farthest from the bed is a flat bridge 4.9 long in r, spanning from the cap to the motor wall. The hex corners point along z, in the bed plane. No support is needed.

**Clearances:** bosses to coupling 4.07 in t (boss |t| ≥ 16.57, coupling r 12.5); bosses to pilot bore Ø38.1, no intersection; bosses lie outside the coupling windows in z (DERIVED).

**Free-body row D-3** (Designer file): screw tension pulls the nut +r onto the pocket floor, which is the motor wall inner face. The load lies in the layer plane, the arm is 0, and the cap carries no load. Built as fix 3.

**NEMA 23 fasteners for lane B2** (ISO 4762 M5 x 20, te_fast.n23_screw; nut ISO 4032 M5 s 8.0 m 4.7, te_fast.m5_nut):
- **Screw axis:** radial, pointing inward (−r). Head underside at r 262.83 (motor face 257.83 + flange 5.0 ASSUMED); head top at r 267.83 (k 5.0); tip at r 242.83.
- **Nut:** r 247.13 to 251.83, centre r 249.48; flats parallel to the radial-z plane, corners on z.
- **Positions:** lobe frame t ±23.57, z_F -55.57 and -8.43. Per box instance in z_F (x, y), with the screw axis direction (cos a, sin a, 0):

| Box | Hole (t, z_F) | Nut centre (x, y) | Head underside (x, y) | Tip (x, y) |
|---|---|---|---|---|
| te_support_box_90 | (-23.57, -55.57), (-23.57, -8.43) | (23.570, 249.480) | (23.570, 262.830) | (23.570, 242.830) |
| te_support_box_90 | (+23.57, -55.57), (+23.57, -8.43) | (-23.570, 249.480) | (-23.570, 262.830) | (-23.570, 242.830) |
| te_support_box_210 | (-23.57, -55.57), (-23.57, -8.43) | (-227.841, -104.328) | (-239.402, -111.003) | (-222.082, -101.003) |
| te_support_box_210 | (+23.57, -55.57), (+23.57, -8.43) | (-204.271, -145.152) | (-215.832, -151.827) | (-198.512, -141.827) |
| te_support_box_330 | (-23.57, -55.57), (-23.57, -8.43) | (204.271, -145.152) | (215.832, -151.827) | (198.512, -141.827) |
| te_support_box_330 | (+23.57, -55.57), (+23.57, -8.43) | (227.841, -104.328) | (239.402, -111.003) | (222.082, -101.003) |

Each row is two fasteners, one at each z_F given.

**NEMA 17 fasteners for lane B2** (ISO 4762 M3 x 10, te_fast.n17_screw):
- Heads on the motor wall inner face, r 248.83 to 251.83 (k 3.0); screw axis +r; tip at r 261.83, 4.0 into the motor flange.
- Positions: lobe frame t ±15.5, z_F 44.41 and 75.41. The global (x, y) for lobe azimuth a is x = r cos a − t sin a, y = r sin a + t cos a, as for the NEMA 23.

**te_motor_envelope:** the proxy gets reliefs so that these fasteners do not overlap it.
- NEMA 23: four Ø10 x 10 reliefs behind the 5 flange at the corner holes, r 262.83 to 272.83 (ASSUMED).
- NEMA 17: four Ø3 x 4.5 tapped-hole reliefs from the face, r 257.83 to 262.33 (ASSUMED; thread depth not on file).

### Fix 4: renders

- b1_te_stub_shaft.png and b1_lobe90_set.png re-render after the build, showing the Flat.
- The tessellation script reads the rebuilt FCStds; no FreeCAD run until "go build".

### Build after "go build" (params merge 7)

- **Keys:** `te_b1_common.dims` now reads the merged te_box keys in place of the `LANE` constants; the values are unchanged.
  - The pocket floor is `te_box.n23_nut_seat[0]` 251.83.
  - `te_box.mount_split_z` 17.68 is asserted against its formula.
  - The NEMA 17 relief depth is `te_box.n17_tap_relief_depth`.
- **te_support_box:** built with `STEP8_PD_REBUILD=1`, exit 0. Preflight diverged as expected (the new N23 nut bosses and nut pockets features) and the rebuild flag authorized the overwrite. STEP8_PD_OK, 17 features, 369966.109 mm3 and 0.4699 kg per box (MEASURED). `mounts_on` is ["drill_ring"].
- **te_motor_envelope:** exit 0, STEP8_PD_OK, TE_B1_RECORD_OK.
- **Overlap:** lane B1 parts with the six pinions: 726 pairs, 0 over 0.01 mm3, worst 0.00000 (MEASURED).
- **Renders:** b1_te_stub_shaft.png (flat visible on top) and b1_lobe90_set.png were redone.
