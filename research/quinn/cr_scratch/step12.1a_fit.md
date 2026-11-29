# Step 12.1a fit (The Engineer, 2026-11-28)

**Fit verdict (single case, R1): FAIL against S2 r11 as drawn; PASS with three fixes (all DERIVED).**
- Blocking: bevel tips (r 140.69) strike the top-guide blocks climbing to park (plan -1.70); a back cap of OD 236 under the hat strikes the drill pinions (-7.40) and ring bore (-18.00); the ring sits 570.35 too low on a hat-held drill.
- Fixes: back cap below the ring (top z_F -129); top-guide set +107.75; lift set +570.35 relative to the tip.
- After the fixes: 0 failing pairs of 1,726; least clearance 10.00 against g_min 10 (iris pedestal at 0 deg to guide lug a).

Scripts in `step12.1a_fit/`: `fit.py` (S2 r11 fixed parts and pose bands from `check_stack.evaluate_spec` on `s2_spec.yaml`, read-only import; `fit.json`, `fit_plan.png`), `numbers.py`, `flange_3mf.py`. Each log ends in its SENTINEL line.

## Corrections to the brief

1. **Ring height on the drill.** S2 r11 ring top is 142 above the tip (`ring.position_above_tip` 130 + 12, DECLARED overlay). A hat-held drill (brim underside on the tube top, `drill.length` 800 ASSUMED) puts it at tip + 712.35: shift +570.35, `ring.position_above_tip` 700.35 (DERIVED). Screws, anchors, members, rods and ties shift with it; stroke and tip poses unchanged. Sean S1/S2/S3 effects item.
2. **R1 limit 144 is incomplete.** S2 r11 top-guide blocks (D42 at r 160) sit 24.16 above the nut housing at park (MEASURED, check_stack).
   - Any ring-carried part at r >= 129 above z_R 23.16 strikes a block climbing to park; both bevels do (plan -1.70) (DERIVED).
   - Fix: top-guide set (blocks, arms, ties, screw and member tops) +107.75; `jackscrew.length` 900 to 1,007.75 (DERIVED). Alternative: bevel OD <= 258 (DERIVED); no Loftsman set meets it.
3. **Back cap position.** OD 236 under the hat overlaps the drill pinion toe (r 110.6) by 7.40 and the ring bore (r 100) by 18.00 (DERIVED). Moved below the ring, top at z_F -129 (z_R -35, 10 under the `bearing.*` bottom); the tube from hat to cap passes the ring bore with 23.8 gap (DERIVED).
4. **Motor Designer H11 cap.** At 2.36 A the set's derated pull-out at the drill is 10 N m. The T12a-17 formula (3 x holding x i x g) at that current gives 15.87 N m (DERIVED). The holding-torque cap is 1.49 A peak (DERIVED). See H11.
5. **Motor face radius.** S2 r11 `pinion.motor_r_in` 142 lies inside the pinion heel crown at 140.99. Here the motor face is at r 152 (DECLARED here: bevel heel tip 140.38 + 10, rounded).
6. **Flange.3mf (R3) is the Flange.stl mesh.**
   - 240,210 triangles and 199,495.10 mm³ in both; extent 162.879 x 162.879 x 48.452; placed brim-down (z flip) (MEASURED).
   - Against the N42 STEP: +0.017 % volume (DERIVED). H8 unchanged.
   - The intake's STL volume 199,624.6 is 0.065 % off this probe (method difference, inside 1 %).

## H4 layout (option A, recommended)

z_R is height above the ring top: z_R = z_F + 94 (Loftsman tie). Motor sizes are R5 placeholders (DECLARED). The rest is DERIVED.

| Body | Azimuth (deg) | r (mm) | Plan size | z_F | z_R |
|---|---|---|---|---|---|
| NEMA 23 body | 90, 210, 330 | 152 to 228 | 57 sq x 76 | -70.50 to -13.50 | 23.50 to 80.50 |
| NEMA 23 shaft | same | 131 to 152 | Ø8 | axis -42.00 | 52.00 |
| Drill pinion | same | 110.6 to 141.0 | OD 65.90 | -74.95 to -9.05 | 19.05 to 84.95 |
| NEMA 23 standoff | same | 152 to 210 | 57 wide | | 0 to 23.50 |
| NEMA 17 body | 0, 120, 240 | 152 to 200 | 42 sq x 48 | 24.91 to 66.91 | 118.91 to 160.91 |
| NEMA 17 shaft | same | 128 to 152 | Ø5 | axis +45.91 | 139.91 |
| Iris pinion | same | 110.6 to 141.0 | OD 65.90 | 12.96 to 78.86 | 106.96 to 172.86 |
| NEMA 17 pedestal | same | 152 to 200 | 42 wide | | 0 to 118.91 |
| Jack screw, Tr12 | 30, 150, 270 | 160 | Ø12 | full height | full height (S2 r11) |
| Nut housing | same | 160 | Ø50 | -115 to -85 | -21 to 9 (S2 r11) |
| Lift motor | same | 160 | 42 sq, under anchor | fixed | fixed (S2 r11) |
| Drill bevel, iris bevel | axis | to 140.69 | | -21.40 to 0; 3.91 to 25.31 | 72.60 to 94; 97.91 to 119.31 |
| Back cap | axis | to 118 | OD 236 | -257 to -129 | -163 to -35 |

The iris set sits 30 deg off the drill set and 30 deg off the screws.

Option comparison (DERIVED):

| Iris azimuths | Top-guide raise needed | After fix | Note |
|---|---|---|---|
| A: 0/120/240 | 107.75 (NEMA 17 at 0 against tie a) | 0 fail, least 10.00 | recommended |
| B: 60/180/300 | 107.75 | 0 fail, least 9.99 (S2 r11 rim-to-rod identity) | NEMA 17 at 60 sits on the F6 sightline |
| C: stacked 90/210/330 | 96.15 (iris bevel) | 0 fail | 140-tall towers; NEMA 17 bracket 3 mm off the NEMA 23 mount |

Least clearances, option A after the fixes, T12a-11 rule max(z gap, plan) >= 9.95 (DERIVED):

| Pair | Plan | z gap | Clearance |
|---|---|---|---|
| NEMA 17 pedestal at 0 / guide lug a (both on the ring) | 10.00 | overlap | 10.00 |
| NEMA 23 face / drill bevel tip; NEMA 17 face / iris bevel tip | 11.31 | overlap | 11.31 |
| Back cap / lift motors (circumscribed bound), swept | 12.29 | overlap | 12.29 |
| Iris pinion toe / iris flange | 12.60 | overlap | 12.60 |
| Bevel tips / screws, swept | 13.31 | overlap | 13.31 |

z-separated pairs (DERIVED):

| Pair | z gap |
|---|---|
| NEMA 17 at 0 / guide tie a | 10.00 (set by the raise) |
| Nut housing / anchor and bracket arm | 10.84 (S2 r11) |
| Drill pinions / iris bevel; iris pinions / drill bevel | 12.96 |
| NEMA 23 shaft / drill bevel | 16.60 |

Control (iris set at the screw azimuths): 12 failing pairs, fires. `bearing.*` kept or dropped: 0 failing pairs (DERIVED). Plan plot: `step12.1a_fit/fit_plan.png`.

Highest point at park after the fixes: tie and member tops 1,963.10 z_S, iris pinion top 1,905.05; margin to the 2,000 soft target 36.90 (DERIVED).

## H6 iris flange and rod

| Item | Value | Tag |
|---|---|---|
| Iris flange | Disc OD 196, seated on the iris bevel web inside the toe, z_F 19.3 to 27.3. Bolts on the web r 86 to 98 (bevel bore 86, Loftsman). 13.3 over the brim bolt heads (z_F +6); 12.6 plan to the iris pinion toe | DERIVED; 8 thick DECLARED here |
| Flange bore | Ø8 rod seat, pinned | DERIVED |
| Rod torque T | 3 x 0.59 x 5 = 8.85 N m (T12a-12, η 1) | DERIVED |
| Steel | 4140 pre-hardened, σ_y 655 MPa; τ_allow = 0.577 σ_y / 2 = 189.0 MPa (SF 2) | DECLARED (grade, SF) / DERIVED |
| d_min | 6.20; 1045 CD gives 6.66; S235 gives 8.73 | DERIVED |
| Rod | Ø8, τ 88.0 MPa, SF 4.29 on shear yield | DERIVED |
| Control, d 4 | τ 704 MPa: fails | DERIVED |
| Path | Coaxial, N42 path (a) Ø8.6, wall to the Ø15 pocket 3.2 >= 2 | MEASURED (intake) / DERIVED |
| Length | z_F +19.3 down to the cap top at -129, about 148 plus engagement | DERIVED |

S235 (d_min 8.73) does not fit the Ø8.6 path.

## H7 back cap envelope

| Item | Value | Tag |
|---|---|---|
| OD | 236 = 220 ring blank + 2 x 8 wall (PSRU housing bore 212, seat 220, OD 236) | MEASURED basis, DERIVED |
| Length | 128 = 99.7 core + 2 x 12 end walls + 2 x 2 running gaps | 99.7 DERIVED (intake); walls and gaps DECLARED here |
| Position | Top at z_F -129, below the ring | DERIVED (correction 3) |

T12a-13 margins: OD - 220 = 16 >= 2 x 8; L - 99.7 = 28.0 >= 0 (DERIVED).

The cap sits inline in the drill tube below the ring. Rod-to-sun coupling and grounded member: 12.1b.

## H9, H10, H11 at i = 5 (Motor Designer formulas, R4 basis B)

| Row | Value | Tag |
|---|---|---|
| H9 | Drill 30 rpm; motor 150 rpm; 4,000 Hz at 1/8 microstep; gearbox 1. NEMA 17 set on the same step train, DIR inverted | 30 DECLARED (MD); rest DERIVED (MD sections 2, 3, 6) |
| H10 | Rod hold 7.97 N m, running 5.54 (3 x 0.59 or 0.41 x i x 0.9). Planetary output 17.92 / 12.45, CONDITIONAL on the grounded member | DERIVED (MD section 4) |
| Lost step | One full step = 0.36 deg of bevel, 0.16 at the output (CONDITIONAL); a 4-step slip = 1.44 deg | DERIVED (MD section 6) |
| H11, uncapped | 3 x 1.9 x 5 = 28.5 N m: FLAG | DERIVED |
| H11, MD cap 2.36 A peak | Derated pull-out 10 N m; holding 15.87 N m (k_t 0.448 N m/A): FLAG | DERIVED (MD section 5 formula) |
| H11, holding cap 1.49 A peak | 0.667 N m per motor, 10.0 N m at the drill: pass. Usable cut torque at the 0.5 pull-out margin: 3.15 N m | DERIVED |

Quinn picks the cap basis, dynamic (5 N m usable) or holding (3.15 N m usable). The cutter torque has no source on file.

## H12 draft (R2, R2a; topology and senses only)

**Drill weight (down).** Drill tube, head and back cap → hat with integral drill bevel (brim underside on the tube top, 12 x M6, PCD 142.01) → drill mesh x3 → drill pinions → NEMA 23 shafts and front bearings → motor bodies → standoffs → ring → nut housings → floating nuts → Tr12 screws → 7000 anchor pair → anchor blocks → bracket arms → frame members → base.

The iris bevel, iris flange and rod weigh on the drill bevel through the race (compression) and join at the hat.
- Pinion mesh in the chain: **yes (drill).**
- `bearing.*` used: **no.**
- Load per pinion: 26.2 N (DERIVED, Loftsman), radial on each NEMA 23 shaft at 26.7 mm overhang (pinion mid-face r 125.3 against face r 152; DERIVED).

**Lift stall (ring driven down onto a stopped drill, 1029.5 N, DERIVED in S3 r9).** Frame → anchors → screws → nuts → nut housings → ring → NEMA 17 pedestals → NEMA 17 bodies and front bearings → shafts → iris pinions → iris mesh x3 → iris bevel → race (61 balls, compression) → drill bevel and hat → drill tube → cutter on the obstruction or metal stop.

- Pinion mesh in the chain: **yes (iris).** The drill mesh opens.
- `bearing.*` used: **no.**
- Loftsman section 6: 343.2 N separating force, radial, per NEMA 17 shaft; wedge flank normal 511.6 N (DERIVED); the iris turns through its backlash under stall.
- The NEMA 17 front-bearing radial rating is not on file. Catalog class is tens of newtons (DECLARED, unverified): 343 N is about ten times that.
- Fix choice (outboard bushing, `bearing.*` hold-down, or lift current cap) is 12.1b.

## Systems Engineer review

**FIX 4.** After the three fixes the layout is one ring. The back cap fix opens a new clash.

| Item | Number | Ruling |
|---|---|---|
| Top guide | Tip r 140.69 against block edge r 139.00: 1.69 overlap (DERIVED) | Right. The raise is right: NEMA 17 at 0 against tie a (plan -1.16) needs the same 107.75, so a smaller bevel does not clear it. S3-2 margin 3.97 to 3.15 against SF 3 (DERIVED, L_t 977.75) |
| Back cap | r 118 against pinion toe r 110.6, ring bore r 100 (DERIVED) | Right. No cap fits under the hat: clearance needs OD <= 201, below the m 2 ring root, about 205 (DERIVED). Below the ring it closes the bore at tip + 549.35; the 0.75 m capture core stands 607.66 above the tip at capture_end (S1 r10): 58.31 overlap (DERIVED). fit.py carries no core |
| Ring height | +570.35 (DERIVED, `drill.length` 800 ASSUMED) | Right. DN24 forces it; descent-stop posts shift too |

**H11.** The Engineer is right. A stalled stepper reaches its holding torque at the set current; the 0.7 derate is a running figure. 2.36 A puts 15.87 N m on the core (DERIVED). Cap: 1.49 A peak at i 5 (DERIVED), set as the closed-loop driver's peak current. R4 fixes the basis, so the dynamic option is no pick. Usable cut torque 3.15 N m (DERIVED); no cutter figure on file.

**Accidental interfaces.**
1. Bore ceiling, above.
2. A tube spool, hat to cap, through the ring bore (23.8 gap): new part, carries the hat's 12 x M6. The CF-PC cap housing enters the torque and weight chains.
3. Drill bevel mounting distance is set by tooth contact under weight (Loftsman section 6); race and iris mesh stack on it. Without `bearing.*` the meshes are the only radial locator. `bearing.*` fits (cap top 10 below it).

**H12.**
- Weight: cutter, lower tube, cap, spool, hat and drill bevel, drill mesh x3, pinions, NEMA 23 shafts, bodies, standoffs, ring, nut housings, nuts, screws, anchors, arms, members, base. Mesh: yes (drill). Iris branch joins via the race.
- Lift stall on an obstruction: ring, NEMA 17 pedestals, bodies, shafts, iris pinions, iris mesh x3, iris bevel, race, hat, spool, cap, lower tube, cutter. Mesh: yes (iris). Stall on the descent-stop post stays off the meshes.
- S6-5 keeps the mesh out. Options: `bearing.*` as a two-way axial locator (also sets mounting distance), or rewrite S6-5. 12.1b item 8.

**S6 changes.** S6-1 retired (hat-to-spool, cap joints). S6-2 two pairs, 80/16 m 3.5. S6-3 adds spool, cap, iris loop. S6-4 per H12. S6-5 cut case retired, lift stall 12.1b. Reported: ratio 5; torque at the 1.49 A cap; per pinion 26.2 N weight, 343.2 N stall; 1000 N bearing case retired.

**Quinn approves (Sean's accepted sketches).**
1. `ring.position_above_tip` 700.35; lift structure +570.35 (S1 r10, S2 r11, S3 r9, S4 r2 lengths).
2. Top guide +107.75, `jackscrew.length` 1,007.75.
3. `pinion.motor_r_in` 152; iris set 0/120/240 (S2 r11).
4. Back cap inline below the ring, and F1 (S1 r10; DN24).
5. `gear.hub` retired.

**FIX (Engineer).**
- F1. Core and bore ceiling into the fit and H7. Quinn picks: (a) drill tube +83.31, frame top 2,046.41 z_S; (b) 0.75 m stop 184.84 to 268.15, inside `stop.height_range` 315 (s1_spec stop_k, g_stop 25); (c) cap above the iris pinions, rod running up (reverses DN24). All DERIVED.
- F2. H12 chain with spool and cap.
- F3. H11 value 1.49 A peak; strike the basis pick.
- F4. Verdict line carries S3-2 3.15 and frame +678.10 (DERIVED).