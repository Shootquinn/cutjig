# 12.7 lane 7: lift drive on the real Tr10x8 screws (Engineer, 2026-12-13)

## Corrections to the brief
1. The Tr10x8 nut is 19 long and sits inside the 20 plate: flange flush with the ring bottom, body top 1 under the ring top. So the **ring top**, not the nut top, lands on the top-guide stop face at top_stop. The top guide moved down 11.00 so its underside meets the ring top (gap 0.010). The poses do not move.
2. The 5-to-10 coupling is modelled as D20 x 25 (dims ASSUMED from common listings; the brief gave only the bore change).
3. The screw runs z_S 427.39 to 1427.39, the same span as the old stepped bar. The 1000 length closes exactly between the coupling and the upper collar, so the screw position does not change.

## Axial retention
The screw hangs from the top guide in tension, and the bottom support takes up-thrust only.
- **Top guide (normal load and the stall at top_stop):** a DIN 705 A 10 set collar (D20 x 10) sits on a DIN 988 10 x 16 x 1 shim on the upper 6000-2RS inner race. The outer race rests on the D18..D26 shoulder.
  - Load path: screw -> collar -> inner race -> outer race -> shoulder -> guide -> 4 x M6 -> T-nuts.
  - The collar is above the guide's top face, so its set screw is accessible.
- **Screw support (stall at capture_end only):** the same collar and shim sit under the lower 6000-2RS inner race. The bearing goes into a seat cut from the underside, and the outer race pushes up against the D18..D26 shoulder. Set the collar 0.1 to 0.2 below the inner race.
  - A stall at the bottom puts only the support-to-nut span in tension. The long span never sees compression.
  - For comparison, Euler buckling for the D7.5 root over about 900 mm, pinned-pinned, is about 327 N DERIVED. That is close to the 287 N stall thrust, which is why the screw is not stood on the support in compression.
- 3 x M4 x 8 DIN 7984 + washer at r 16.5 (lane 4 retainers, now fitted from below) keep the lower bearing in its seat. They clear the collar by 2 radially.
- **Collars and shims (6 of each) are new hardware and are not in the model** (envelopes were checked, see the neighbour check).

## Loads (state to Quinn)
- **Tr10x8 back-drives** (back-drive efficiency 0.43 > 0, DERIVED at lead angle 15.8 deg, mu 0.15 ASSUMED). The steppers hold the moving group only while powered. **On power loss the moving group (44.476 kg DERIVED, w.moving_mass) descends onto the rail stops.**
- Lift force per screw: 44.476 x 9.81 / 3 = 145.4 N DERIVED.
- Lift torque per motor: F l / (2 pi eta) = 145.4 x 8 / (2 pi x 0.5) = **0.37 N m DERIVED**, against **0.59 N m holding** (17HS19-2004S1, DECLARED).
- Stall thrust: 2 pi x 0.62 x 0.59 / 0.008 = 287 N DERIVED (eta 0.62). It lands on the upper collar at top_stop, or on the lower collar at capture_end.

## Geometry (z_S at the start pose; column frame, screw axis s 311 t 70 DECLARED)
| Item | Value | Status |
|---|---|---|
| Screw | plain Tr10x8 D10 x 1000, 427.39 to 1427.39, no steps | DECLARED / DERIVED |
| Nut | flange D32 x 4 at 982.39..986.39, body D16 to 1001.39, 4 x D3.5 on PCD 24 at 45 deg off the radial | MEASURED (listing drawing) |
| Ring nut seat | D33 x 4 recess from below, D17 pass, 4 x M3 tapped D2.5 through on PCD 24 | DECLARED |
| Top guide | 1377.25 to 1414.25 (37 tall, was 47.16), D12 bore, 6000-2RS seat D26 x 8 from the top (1406.25..1414.25), D18 x 2 relief, bolt rows z 1385.83 / 1397.83, plan and style unchanged | DERIVED |
| Upper collar / shim | 1415.25..1425.25 / 1414.25..1415.25; screw top 2.14 over the collar | DERIVED |
| Screw support housing | 449.39 to 468.39 (was 438.89), seat D26 x 8 from the underside 449.39..457.39, D18 through; flange 370.0 to 449.39, bolt rows unchanged, +t face only | DERIVED |
| Lower collar / shim | 438.39..448.39 / 448.39..449.39 | DERIVED |
| Coupling | D20 x 25, 412.39 to 437.39; D10 x 11 holds the screw end 10 deep, D5 x 14 holds the motor shaft 14 deep (shaft end 1 under the screw end) | ASSUMED dims |
| Motor and bracket | unchanged (face 402.39) | - |
| Lower 6000-2RS mid-plane (anchor_bearing_z) | 453.39 | DERIVED |

**Stroke (MEASURED on the built parts, a/b/c identical):**
- At capture_end (dz -500), the nut bottom and the ring bottom are both at 482.39, which is 14.000 over the support (was 10).
- At top_stop (dz +374.85), the ring top is 0.010 under the top guide and the nut top 1.010 under it.
- The upper HGH15CA top is at 1575.74 (45.31 under the rail end, unchanged).
- Poses are unchanged: jig2.poses and step8col.POSE_DZ were not edited. Travel 874.85, stroke 869.85.

## Files changed
- params.yaml, edited by line replacement after a fresh read (backup in scratchpad/lane7/params.pre_lane7.yaml):
  - jig2.drive: screw (DECLARED), anchor_bearing_z, top_guide_z, screw_steps, guide_block (DECLARED), lift_stack_z (coupling), support_block (DECLARED; the `relief` key was removed).
  - New key jig2.drive.axial_retention (DERIVED).
  - jig2.drive.motor_bracket source text now names Quinn's Anndason brackets; the dims are still ASSUMED and the builder was not rebuilt.
  - jig2.cage: nut (DECLARED), nut_dims (MEASURED), ring_lobe seat_d / seat_depth / pass_d / tap_d (DECLARED).
- build_parts/pd_jackscrew.py: single step, new record text.
- build_parts/pd_top_guide.py: D12 bore, top seat, D18 relief.
- build_parts/pd_screw_support.py: seat from below, D18 bore, retainers from below, new nut-clearance assert.
- build_parts/pd_liftmotor.py: coupling D20 x 25, bores 10 / 5.
- build_parts/pd_cage_hardware.py: lift_nut proxy uses the new nut; hole angles 45 deg off the radial.
- build_parts/pd_stabilizer_ring.py: 4 M3 taps on the nut rule, docstring and record text.

## Parts rebuilt (sentinels)
- STEP8_PD_OK + DRIVE2_RECORD_OK: jackscrew, top_guide, screw_support, liftmotor (+ lift_coupling).
- STEP8_PD_OK + CAGE_RECORD_OK: cage_block (no shape change), lift_nut, stabilizer_ring.
- All instances are valid and single-solid.

## Neighbour check (scratchpad/lane7/check7.py, 88 s): **0 hits**
- Fixed parts checked: jackscrew, top_guide, screw_support, liftmotor and lift_coupling, plus D20 x 10 collar and D16 x 1 shim envelopes.
  - Checked in place against column, rail, frame_bracket, motor_bracket, motor_keepout, rail_stop, t_joint, top_bar, foot_saddle and each other (65 pairs).
  - Swept dz -500..+374.85 at 5 mm against cage_bracket, cage_block, vwheel, link_socket, link_pipe and drill_ring.
- Moving parts checked:
  - lift_nut, swept against all of the fixed set above.
  - stabilizer_ring, swept against the drive parts and collars only (its change is the nut seat).
  - Both also checked against the moving group at start.
  - 77 swept pairs in total.

## Assembly and tests
- STEP8_ASM_OK: 102 links of 102 instances, poses 125 / 0 / -500 / 369.85 / 374.85.
- STEP8_ASSEMBLY_PROBE_OK: 102 links, 5 poses.
- `pytest tests/test_step8_assembly_fcstd.py`: **676 passed**.

## Print list delta
- top_guide x 3: CF-PC, reprint, 60 x 62 x 37. Underside on the bed.
- screw_support x 3: CF-PC, reprint, 60 x 64 x 98.4. t 30 face on the bed.
- No PLA part changed.
- Not printed but changed: the stabilizer ring (6061 plate, nut seat re-cut; Quinn designs it out next under NEXT (3)).

## Hardware delta
- Out:
  - 7000 back-to-back pairs.
  - M10x0.75 locknuts.
  - Dold EBFM14x3 nuts.
  - Tr14x3 bars and the lathe work.
  - 5-to-8 couplings.
- In:
  - 6 x 6000-2RS (Quinn's 10-pack).
  - 3 x 5-to-10 couplings.
  - 6 x DIN 705 A 10 collars and 6 x DIN 988 10 x 16 x 1 shims.
  - 12 x M3 x 8 (nut to ring) instead of 9 x M5.
- Release tables (release/gen_release.py) still say Tr14x3 / EBFM14x3 / turned ends. They regenerate under NEXT (3).
