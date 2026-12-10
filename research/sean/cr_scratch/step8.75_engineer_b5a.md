Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | stand_receiver thread "as its major cylinder over 6 turns (no helix; keep the major cylinder)" | The primitive solid has the helix. `receiver.step8_stand_receiver` cuts a 6-turn groove (cadlib.thread_ridge_stud, 74 BSpline faces); the JSON feature text "(helix at the production pass)" is stale. The reference, the STEP and the JSON volume 1204935.137 all contain the groove. A major cylinder alone misses the volume by the groove (about 2.7 %, over the 0.1 % limit). The FCStd carries the groove, as one Boolean tool | MEASURED |
| 2 | wingnut "thread as root bore" | The primitive cuts the internal thread as a male stud (stud-subtract, LLM-PLM 2.6; 78 BSpline faces). Built the same way, one Boolean tool | MEASURED |
| 3 | "4 x 6.6 through the flange" | 8 holes: `base.stand_node_bolts` has 8 centres, (+-15, +-25) and (+-15, +-65). Inner four open into the cavity; outer four are blind, 7 deep (flange 6 + 1, the primitive tool runs to 1 mm over the flange top) | MEASURED |
| 4 | "bolt cavity 8, floor 6, floor hole D80" | cavity D88 (r 44) x 8 above the flange; floor slab 6; floor hole D80 is in the revolved profile (r 40 from the cavity top to the floor top), not a separate feature | MEASURED |
| 5 | "3 press pads, 2 wings, 4 tommy bosses" as plain features | One feature plus a PartDesign::PolarPattern each (3 x 120, 2 x 180, 4 x 90; tommy sockets 4 x 90). Count and angle are the edit handles | DERIVED |
| 6 | FP-6 reachable at 0.1 % | Not reachable on either part: the JSON bbox is the loose BoundBox of the thread tool geometry (see Parity). The FCStd and the STEP agree to 1e-13 | MEASURED |
| 7 | JSON mtimes | Start and end identical: stand_receiver.json 2026-12-08 22:02:25, wingnut.json 22:02:42. No S-4 regeneration during the run | MEASURED |

Status

- FP-1 to FP-5, FP-7 to FP-12 green on both parts. FP-6 red on both (JSON bbox). Pytest on the batch probe: `2 failed, 22 passed, 2471 deselected` (`-k "stand_receiver or wingnut or FP8"`). The two failures:
  - stand_receiver FP-6: bbox zmax 277.550 vs JSON 281.150 (off -3.600, limit 0.210).
  - wingnut FP-6: bbox zmin 246.139 vs JSON 241.950 (off +4.189, limit 0.070).
- Cause: `step8lib.export_part` writes the plain `BoundBox`, which for BSpline thread faces includes control points. True extents: stand_receiver zmax = rim_z 277.55 (the record's own `rim_z`), wingnut zmin = z0 246.139 (the record's own `z0`). The probe reads `optimalBoundingBox` (tight). The STEP reimport reads the same tight values (bbox minimum within 1e-12 of the FCStd). No tolerance loosened; no geometry change would move the FCStd bbox. Remedy outside my file set: export_part writes `optimalBoundingBox(True, False)`, or the JSON bbox rows of the thread parts are regenerated (parts_cache/step8/*.json, step8lib.py). FP-6 for both parts goes green on that change with no rebuild.
- The two FCStds are written (parts_cache/step8/stand_receiver.FCStd, wingnut.FCStd). Second run of step8_pd_build.py printed the preflight on the written files: `stand_receiver/stand_receiver: match (volume 1204935.057, xor 0.00e+00, 7 features, params a0e257be56d3)`, `wingnut/wingnut: match (volume 385320.091, xor 0.00e+00, 13 features, params c0a575acdcb5)`. Sentinel STEP8_PD_BUILD_OK both runs. Repo probe file untouched; probe written to D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b5a/probe_b5a.json.

stand_receiver

Features (7): Revolution Cup; Pocket BoltCavity; Hole BoltHoles; Pocket DrainPockets; Pocket KeySlot; Pocket ColletKeySlot; Boolean Thread.
Sketches (all DoF 0, every vertex pinned and named):
- CupProfile (XZ): 16 vertices p0..p15, `p<i>_r`, `p<i>_z` (zero r on the V axis). Plinth edge chamfers 0.5 and 1.0, thread major cylinder over 6 turns, lead-in chamfer, register bore chamfer, floor hole r 40.
- BoltCavityProfile (XY at cavity top): circle `cav_d` 88, centre on the origin. Pocket length 8.
- BoltHoleCentres (XY at flange top + 1): 8 circles `b0..b7` (`b<k>_d`, `_x`, `_y`). Hole D6.6, flat, depth 7.
- DrainPocketProfiles (XY at cavity top): four rectangles `d0_` to `d3_` at 0/90/180/270 (vertex names `d<k>_<i>_x`, `_y`), 14 wide from r 40 to 99. Pocket length 8.
- KeySlotProfile and ColletKeySlotProfile (XY at rim + 1, spin 37 and -53 deg in the AttachmentOffset): rectangles from r_reg - 1 to r_reg + depth, widths receiver.key_slot_width and 8.4. Pocket length rim + 1 - floor top.
Boolean tool: one fused helical groove, thread_ridge_stud over 229.55 to rim + pitch (quarter-turn ruled helicoids). A sketch cannot express a helicoid; native SubtractiveHelix left C0 edges in Step 7 (receiver.py comment); the stud-subtract is what the primitive and the STEP contain. One tool, one Boolean, last in the tree (the primitive cuts the groove after every other cut). The thread is the major cylinder plus this groove: the helix is present.
Placement: Body.Placement identity; heights in the sketch AttachmentOffset.

| Check | FCStd | Reference | Delta |
|---|---|---|---|
| Volume mm3 | 1204935.057 | JSON 1204935.137 | -0.080 (-6.7e-8) |
| Volume vs STEP import | 1204935.057 | 1204935.029 | +0.028 |
| bbox (FCStd, tight) | -98, -98, 81.05, 98, 98, 277.55 | JSON -98, -98, 81.05, 98, 98, 281.15 | zmax -3.600 (FP-6 red, loose JSON) |
| XOR ratio (STEP vs FCStd) | 0.0 (cut 0.0 + 0.0) | limit 1e-5 | pass |
| Centre of mass | (-0.5450618, -0.0403668, 134.3144145) | STEP (-0.5450621, -0.0403677, 134.3144122) | 1e-5 mm |
| bbox minimum | (-98.0, -98.0, 81.05) | STEP same | 7e-14 mm |
| valid / solids | True / 1 | JSON 1 | equal |
| Body, Tip | Body stand_receiver, Tip Thread | | |
| Direction (5 features) | Reversed False, Midplane False, half-space ok, dV sign ok | | pass |
| DoF | 0 on 6 sketches | | pass |

Build time: 30.5 s alone (script), 54.6 s with wingnut in parallel (run-all 67 to 76 s wall). FCStd 391.9 KB.

wingnut

Features (13): Revolution Nut; Pad PressPad; PolarPattern PressPads; Pad Tab; Pad SkirtFlange; Pad SkirtWall; Pad Wing; PolarPattern Wings; Pad TommyBoss; PolarPattern TommyBosses; Pocket TommyHole; PolarPattern TommyHoles; Boolean Thread.
Sketches (all DoF 0, every vertex pinned and named):
- NutProfile (XZ): 8 vertices `p<i>_r`, `p<i>_z`: bore at the thread crest radius, plate with holder hole, washer pocket.
- PressPadProfile (XY at pocket floor, spin key + 60): rectangle `pp<i>_r`, `pp<i>_w`, arc width nut.pad_arc. Pad = pocket depth. PolarPattern 3 x 360.
- TabProfile (XY, spin key az): rectangle `t<i>_r`, `t<i>_w`. Pad = pocket depth.
- SkirtFlangeRing, SkirtWallRing (XY): annuli, circles `fo_d`, `fi_d`, `wo_d`, `wi_d`. Pads 2 and skirt_z_hi - skirt_z_lo.
- WingProfile (XZ, global frame at key + 90, offset by half the thickness): trapezoid `w<i>_r`, `w<i>_z`; Pad = wing thickness (one side, symmetric about the radial plane without Midplane). PolarPattern 2 x 360.
- TommyBossProfile and TommyHoleProfile (radial frame at key + 45): circles `bs_d` (boss OD) and `th_d` (socket); Pad 15.65, Pocket 21 from the boss end. PolarPattern 4 x 360 each.
Boolean tool: one thread stud (internal thread, male stud at the fit radii, quarter-turn helicoid fuse). Same reason as stand_receiver; LLM-PLM 2.6 requires the stud-subtract for female threads and prohibits SubtractiveHelix in a bore. The primitive's trim to the skirt plane is a no-op on the FCStd (xor and bbox minimum equal).
Placement: Body.Placement identity.

| Check | FCStd | Reference | Delta |
|---|---|---|---|
| Volume mm3 | 385320.091 | JSON 385320.101 | -0.010 (-2.6e-8) |
| Volume vs STEP import | 385320.091 | 385328.621 | -8.5 (import volume noise on BSpline faces; the XOR cut reads 0.0) |
| bbox (FCStd, tight) | -112.757, -112.757, 246.139, 112.757, 112.757, 302.139 | JSON -112.757, -112.757, 241.950, 112.757, 112.757, 302.139 | zmin +4.189 (FP-6 red, loose JSON) |
| XOR ratio (STEP vs FCStd) | 0.0 | limit 1e-5 | pass |
| Centre of mass | (-0.2281737, 0.0903688, 275.2271591) | STEP (-0.2282111, 0.0907926, 275.2271472) | 4e-4 mm (limit 1e-3) |
| bbox minimum | (-112.75689, -112.75689, 246.13910) | STEP same | 6e-13 mm |
| valid / solids | True / 1 | JSON 1 | equal |
| Body, Tip | Body wingnut, Tip Thread | | |
| Direction (7 Pad/Pocket) | Reversed False, Midplane False, half-space ok, dV sign ok | | pass |
| DoF | 0 on 8 sketches | | pass |

Build time: 37.4 s alone (script), 64.6 s with stand_receiver in parallel (run-all 78 to 79 s wall). FCStd 549.0 kB.

Defects found while building

1. Volume noise on cylinder-cylinder junctions. First wingnut build: Body 385359.126 vs reference 385320.101 (+39 mm3, 1e-4) with the XOR cut reading 0.0 (the cut of near-coincident BSpline junction faces returned empty) and the centre of mass 2.1e-3 mm off, over the save-time limit. Cause: the tommy boss sketch circle had its seam on the tangent; `Part.makeCylinder` along +x has its seam on +z. With the seam moved to the jig z axis (`radial_frame` in step8pd_ext_b5a.py) the Body equals the reference: pre-thread volume 413612.497 vs 413612.497. Both numbers were off the analytic boss increment (6157.214 against 6156.54 reference and 6159.16 first build), so the volume integral on a trimmed face depends on seam placement. Candidate rule for step8pd: when a circle feature meets another curved face, align the seam with the primitive's cylinder. A volume match alone does not prove a match here; the XOR cut can read 0.0 on a 39 mm3 error.
2. STEP-import volume of wingnut 385328.62 vs FCStd 385320.09 (8.5 mm3, 2.2e-5): import and integration noise on BSpline faces; the probe xor (ratio 0.0) and the centre of mass pass. FP-9 carries no volume row against the STEP.
3. `PartBuild.tool` works as written (Part::Feature tool object plus PartDesign::Boolean, Group). The tool objects ThreadTool sit outside the Body (probe finds none as instance Labels).
4. A Transformed feature created with `body.newObject` does not become the Tip. The next feature then attached after the pad and the pattern fell to the end of the Group (feature order wrong, caught by the end-of-build feature list check). `ext.polar` sets `body.Tip`.

Helper candidates for step8pd (all in build_parts/step8pd_ext_b5a.py)

- `frame(origin, xdir, ydir)`: Placement from two axes in the jig frame.
- `radial_frame(az, r, z)`: sketch frame for a radial feature, normal outward, seam on the jig z axis.
- `sketch_at(pb, body, label, plane, placement)`: sketch on an Origin plane with the AttachmentOffset computed from a global frame (wing plane at an arbitrary azimuth, radial bosses).
- `polar(pb, body, feature, count, label, angle=360)`: PartDesign::PolarPattern about the Body Z axis, Tip set, recompute and direction-checked through `pb._done`.

What the primitive built that a sketch could not express

- External helical groove of the receiver (6 turns, 45/45 flank, ruled helicoids): Boolean tool.
- Internal thread stud of the wingnut: Boolean tool.
- Everything else is a sketch feature or a pattern of one: no OCCT shape for the cup, plinth, pockets, holes, slots, pads, skirt, wings, bosses, sockets.
- The rim chamfers, plinth edge chamfers and the floor hole are in the revolved profile (the primitive revolves them), not Chamfer or Fillet features. No fillet exists in either part.

Files

- build_parts/pd_stand_receiver.py, build_parts/pd_wingnut.py, build_parts/step8pd_ext_b5a.py
- parts_cache/step8/stand_receiver.FCStd (391.9 KB), parts_cache/step8/wingnut.FCStd (549.0 KB)
- research/sean/cr_scratch/step8.75_engineer_b5a.md
- Scratch and logs: D:/Unleashed Robotics/_scratch/cutjig/m875_w4_b5a/ (logs/, logs2/, probe_b5a.json, ref.log, dbg*.py, dbg*.log)
- params.yaml, step8pd.py, common.py, tests, JSON, STEP untouched.
