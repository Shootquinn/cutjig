# Step 12.1a fit, R6/R7 stack (The Engineer, 2026-11-29)

Files in `step12.1a_fit_r6/`: `fit_r6.py`, `fit_r6.json`, `fit_r6.log` (ends `SENTINEL fit_r6 done`), `fit_r6_plan.png`, `fit_r6_elevation.png`. Moving parts: z_A = tip_zA + 928.5 + z_F. Rotating parts are measured against boxes by exact r-z distance; box pairs by max(z gap, plan gap). Configurations: **DECL** (R7, drill weight on the drill mesh, pinions on bare motor shafts; kept as the control), **(A)** (human, DN23: pinions carry the weight, pinion stub shafts in bushings on a support box per azimuth, motors on couplings) and **(B)** (`bearing.*` as a thrust bearing under the cap; formerly FIX, ring re-seated in the fix round). The gate record is "## Weight-path configurations for the gate" below.

## Corrections to the brief

1. **T12a-18 pass line** ("mesh in chain false for both bevel meshes") contradicts R7 and this brief (drill weight on the drill mesh). In DECL and (A), chain (i) reads drill mesh = true by declaration. In (B) it reads false.
2. **Loftsman motor face r 180.83 leaves no room for a mount.** A 6 mm face plate at r 174.83 sits 6.26 from the drill bevel rim (DERIVED, control row). Motor faces move to r 184.83, pinion hub 10 → 14 (DECLARED here). The H3 axes and z values stand.
3. **No spider interface diameter on file for a barrel.** The intake gives the output spider plate as Ø168.0 and the prop shaft as Ø32.0/24.9 (MEASURED). Neither seats in ID 133.35. A new spigot is specified (H7).
4. **Lift motors do not ride the ring.** They hang under the frame-fixed anchor blocks (`liftmotor.position`). The ring carries six motors: 3 NEMA 23 and 3 NEMA 17.
5. **Bore ceiling.** The cap underside is at tip + 800. Inside the inner barrel, the closure is the spider spigot at tip + 802.20 (DERIVED).
6. **Drill mass.** `drill.mass` 8 kg (ASSUMED) becomes 33.69 kg (DERIVED, densities ASSUMED; iris head not included). Basis: PSRU gears in steel, 7850 kg/m³ (ASSUMED; DN24 BOM lists KHK steel gears), 10.29 kg of the 33.69 (DERIVED: ring gears 2.05, output sun and planets 3.98, input sun and planets 4.27). DN24 first prints in CF-PC: at 1250 kg/m³ (ASSUMED) the gears are 1.64 kg and the drill is **25.03 kg** (DERIVED; the SE's 25.04 is the same figure rounded from unrounded parts). Barrels, cap and bevels aluminium 2700 (ASSUMED), PTFE 2200 (ASSUMED).

## H4 layout (DECL)

Motors stack on Sean's pinion azimuths (S2-1 phase 60 kept). One 6 mm column plate per azimuth carries each motor pair off the ring.

| Body | theta deg | r (along e_r for boxes) | Plan width | z_F | Tag |
|---|---|---|---|---|---|
| Back cap | axisym | 0 to 118 | | -128.5 to 0 | DECLARED (R8) |
| Outer barrel | axisym | 73.03 to 76.20 | | -928.5 to -128.5 | DECLARED (R8) |
| Drill flange + bevel | axisym | to 168.58 | | -10.50 to 12.00 | DERIVED (Loftsman) |
| Iris bevel + flange | axisym | to 168.58 | | 15.91 to 38.41 | DERIVED (Loftsman) |
| Drill pinion x3 | 90, 210, 330 | 137.72 to 168.83 | ±33.00 | -65.00 to 1.00 | DERIVED (Loftsman) |
| Iris pinion x3 | 90, 210, 330 | 137.72 to 168.83 | ±33.00 | 26.91 to 92.91 | DERIVED (Loftsman) |
| Pinion hubs Ø30 | same | 168.83 to 182.83 | ±15 | axis ±15 | DECLARED |
| Column plate x3 | same | 178.83 to 184.83 | ±30 | -76.00 to 84.06 | DECLARED |
| NEMA 23 x3 | same | 184.83 to 260.83 | ±28.60 | -60.60 to -3.40 | DERIVED |
| NEMA 17 x3 | same | 184.83 to 232.83 | ±21.15 | 38.76 to 81.06 | DERIVED |
| Lift ring | | annulus 130 to 200; nut lobes to 230; guide lugs to 250 at 0/180 | | -88.00 to -76.00 | DECLARED |
| Nut housing Ø50 x3 | 30, 150, 270 | 205 | | -97.00 to -67.00 | DECLARED |
| Jack screw Tr12 x3 | 30, 150, 270 | **205** | Ø12 | fixed, z_A 975 to 1875 | DECLARED |
| Anchor block 42 sq / guide block Ø42 | same | 205 | | z_A 975-1005 / 1845-1875 | DERIVED |
| Lift motor 42 sq | same | 205 | | z_A 891-939 | DERIVED |
| Guide rod Ø20, bushing Ø40 | 0, 180 | 230 | | rod z_A 12-1922; bushing z_F -118 to -76 | DERIVED |
| Frame member 60 sq | 30, 150, 270 | 244 to 304 | ±30 | z_A 12-1935 | Sean |

Screw radius window (DERIVED): guide block clear of the bevel rim needs r_s ≥ 168.58 + 21 + 10 = 199.58. Nut housing clear of the member face (244) needs r_s ≤ 244 - 25 - 10 = 209. r_s 205 sits inside that window.

Least clearances, all four poses (DERIVED; pass ≥ 9.95 DECLARED). In (A) the "column plate" row is the inner bushing plate at the same r 178.83.

| Pair | DECL | (A) | (B) | Pose |
|---|---|---|---|---|
| Pinion heel to column / inner bushing plate | **10.00** | **10.00** | **10.00** | all |
| Back cap to ring | 12.00 | 12.00 | 19.00 | all |
| Bevel rims to column / inner bushing plate | 10.26 | 10.26 | 10.26 | all |
| Nut housing to anchor block / arm | 10.84 | 10.84 | 10.84 | capture_end |
| Iris bevel to iris hub; drill bevel to drill hub | 11.00; 11.04 | same | same | all |
| Ring to drill pinion | 11.00 | 11.00 | 82.00 | all |
| Ring and nut housing to frame member | 14.00 | 14.00 | 14.00 | load |
| Drill bevel to iris pinion; iris bevel to drill pinion | 14.91 | 14.91 | 14.91 | all |
| Outer barrel to ring bore | 67.04 | 67.04 | 15.80 | all |
| Bevels to guide block | 16.91 | 16.91 | 15.42 | load / start |
| Back cap to drill pinion (T12a-4) | 19.72 | 19.72 | 19.72 | all |
| Ring to anchor block | 19.84 | 19.84 | 19.84 | capture_end |
| Ring to drill-shaft coupling | n/a | 31.50 | n/a | all |
| Bevels to jack screw | 30.42 | 30.42 | 30.42 | start |
| Bevels to guide tie | 31.47 | 31.47 | 36.22 | load |
| NEMA 23 to guide tie | 73.85 | 103.60 | 73.85 | load |

T12a-4 (i), back cap envelope (DERIVED): drill pinion 19.72, iris pinion 33.37, hub 50.83, column 60.83, nut housing 62.0, guide and anchor blocks 66.0, NEMA 23 66.83, lift motor 73.38, NEMA 17 77.26, screw 81.0. No pair falls under 10.

Controls (DERIVED), each fires: first-pass toe -8.20 (T12a-4); column plate at Loftsman face 6.26; NEMA 17 on a screw axis 0.0 (T12a-11); PTFE 1/16 mismatch 3.175 (T12a-20); bore-minus-2 wall 1.0 (T12a-22).

## Ring position and Sean's numbers

Ring underside z_F -88 = **tip + 840.5** (DECL and (A), DERIVED). In (B) the ring underside is z_F -159.5 = **tip + 769** (DERIVED; was 778 before the seat fix). Sean's rules shift every screw height by Δ = 840.5 - 130 = 710.5 ((B): 639) (DERIVED). L_min 885 does not change, so `jackscrew.length` 900 stands.

| Key / item | S1/S2 old | DECL and (A) new | (B) new | Tag |
|---|---|---|---|---|
| ring.position_above_tip | 130 | 840.5 | 769 | DERIVED |
| jackscrew.pitch_radius | 160 | 205 | 205 | DECLARED |
| jackscrew.anchor_z | 265 | 975.5 | 904 | DERIVED |
| jackscrew.top_guide_z | 1165 | 1875.5 | 1804 | DERIVED |
| thread_start / thread_end | 300 / 1120 | 1010.5 / 1830.5 | 939 / 1759 | DERIVED |
| anchor_bearing_z / guide_bearing_z | 280 / 1150 | 990.5 / 1860.5 | 919 / 1789 | DERIVED |
| frame_upper.member_length / _rail | 1213 / 1225 | 1923.5 / 1935.5 | 1852 / 1864 | DERIVED |
| Frame top z_S | 1285 | 1995.5 | 1924 | DERIVED |
| guide.length (rod top) | 1200 (1212) | 1910.5 (1922.5) | 1839 (1851) | DERIVED |
| Ring z_A load/park, start, capture_end | 1089.84, 964.84, 314.84 | 1800.34, 1675.34, 1025.34 | 1728.84, 1603.84, 953.84 | DERIVED |
| Descent pad top z_A | 314.84 | 1025.34 | 953.84 | DERIVED |
| ring.od; clearance_bore | 420; 200 | lobed (see H4; (A) adds lobes to r 262 at 90/210/330); 260 | lobed; seat Ø200 H7 x 6 over lip bore Ø184 | DECLARED |
| Highest point z_S load/park | 1969.84 | 2041.25 (iris pinion), 41.25 over the soft 2000 | same | DERIVED |
| Highest point z_S start / capture_end | 1844.84 / 1285 | 1995.5 / 1995.5 (frame) | 1924 / 1924 | DERIVED |
| Moving mass W, steel gears / CF-PC | 26.25 kg | DECL 44.36 / 35.71; (A) 48.43 / 39.78, + iris head | 46.65 / 37.99 incl. bearing 1.5, + iris head | DERIVED |
| gear.*, pinion.* | 60/20, m 4.17, pitch r 125 | 96/16, m 3.5, pitch r 168 | same | DERIVED (Loftsman) |
| S2 tight pinion toe to hub; rim to rod | 5.22; 10.00 | gone (toe to cap 19.72); ring to rod 20.0 | same | DERIVED |
| S2-5a lift motor to sector edge | 11.71 | 23.36 | 23.36 | DERIVED |
| F6 eye limit, axis / cutter rim | 0.49 / 0.58 m z_S | DECL 1.58 / 1.82 m; (A) 1.28 / 1.35 m (NEMA 23 out to r 333.83) | 1.58 / 1.82 m | DERIVED |
| bearing.* | tube collar on ring | no role | thrust bearing under cap | see gate section |

S1-1 to S1-4 and S1-7 are unchanged (tip-based or shifted by Δ). Sean re-runs tip force and COM with the new W.

**Core-top clearance at capture_end (tip z_A 184.84):**
- Cap underside z_A 984.84 (DERIVED).
- 0.75 m core top 792.50: clearance **192.34** to the cap and 194.54 to the spigot. S1-5a, need 25 (DERIVED).
- 0.5 m core top 542.50: clearance 442.34 (DERIVED).

At eye height 1.60 m z_S the NEMA 23 at theta 90 hides the axis; the cutter rim stays visible (DERIVED). Motor azimuth is Sean's call (S2-1).

## H6 rod and iris flange

- Iris flange: disc OD 252, z 23.91 to 31.91 (Loftsman). Hub boss Ø30, z 15.91 to 23.91, sits 3.91 above the drill flange top (DECLARED).
- Rod seat: bore Ø8 H7 x 16 deep. Rod top 31.91, bottom -34.20 on the R8 map: rod length **66.11** (DERIVED; Loftsman 65.97).
- Cross pin: Ø3 hardened dowel. τ_pin 187.8 MPa; net rod section at the hole 68.5 mm³, τ 155.0 MPa nominal against 189 allowed (0.577 x 655 / 2). Kt at the cross hole goes to 12.1b (DERIVED).

| Bore | z_F | Bore Ø | Radial wall to rod Ø8 | Pass ≥ 2 |
|---|---|---|---|---|
| Iris flange hub (seat, pinned) | 15.91 to 31.91 | 8 H7 | hub wall 11.0 | pass |
| Drill flange centre, clear bore | 0 to 12 | 12 | 2.0 | pass |
| Cap aft end wall | -12 to 0 | 12 | 2.0 | pass |
| Input spider plate | -14.20 to -19.20 | 12 | 2.0 | pass |
| Sun shaft hex socket 8 A/F x 17, axially free slip joint, no pin (Loftsman r6 section 5a; floor z_F -36.20) | -19.20 to -36.20 | shaft Ø24.8 | 7.78 at the corners (DERIVED, (24.8 - 8/cos 30)/2) | pass |

All bores DECLARED; walls DERIVED.

## H7 back cap, joints, barrel stack

**Cap internal z map (R8; STEP z MEASURED + offset -100.5349 DERIVED; walls, gaps DECLARED):**

| Zone | z_F |
|---|---|
| End walls | -128.5 to -116.5 and -12 to 0 |
| PTFE washers 2.0 | -116.5 to -114.5; -14.20 to -12.20 |
| Output spider plate | -114.30 to -102.30 |
| Output gears | -101.30 to -72.30 |
| Input gears | -56.20 to -27.20 |
| Input spider plate | -26.20 to -14.20 |
| Sun shaft | -113.25 to -19.20 |

**T12a-13:**
- Diameter: 236 - 220 = 16, against 2 x 8 wall. Pass, at the limit (DERIVED).
- Length: 128.5 - (12 + 2 + 100.10 + 2 + 12) = 0.40; at core tolerance 0.39 ≥ 0. Pass (DERIVED). Gaps 2.2: float 0.20 each end (DERIVED).

**Outer barrel to cap (T12a-21 form):**
- Socket Ø152.60 H9, 10 deep, in the bottom end wall, z_F -128.5 to -118.5. Floor 2 thick, -118.5 to -116.5, r 70.5 to 76.3 (DECLARED).
- Fit: clearance on the purchased tube OD 152.40. Joint: **bonded plus 6 x Ø4 radial dowels at z_F -123.5** (DECLARED).
- The tube is 810 long overall (DERIVED).

**Output spider to inner barrel (T12a-21):**
- New spigot on the output spider: Ø133.35 f7 (-0.043/-0.083), z_F -114.30 to -126.30. It enters the barrel ID 133.35, accepted as H11 (0/+0.250). Clearance 0.043 to 0.333 (DERIVED).
- Joint type: **bonded plus 6 x Ø4 radial dowels** (DECLARED).
- Barrel top end butts the spider plate underside at z_F -114.30. Barrel passes the end-wall bore Ø141, radial gap 0.65 (DERIVED).
- Load at η 1: spider torque 63.72 N m, which is 955 N tangential. Bond 0.19 MPa; dowel bearing in the 3.175 wall 12.5 MPa (DERIVED).

**T12a-20:**
- 139.70 + 2 x 3.175 = 146.05 against outer ID 146.05. Difference 0.00 (DERIVED).
- Core 105 in ID 133.35: radial clearance 14.175 (DERIVED).

## H12 weight chains

Each arrow is a named face. Chains (ii) to (iv) and the PTFE sleeve feed chain (i) in every configuration. Chain (i) for (A) and (B) is in the gate section below.

| Chain | Members and faces | Mesh in chain |
|---|---|---|
| (i) outer barrel, DECL | barrel → socket bond and dowels → back cap → cap M6 threads (12 x) → bolt shanks, tension → head underside / flange top, z_F 12 → drill bevel teeth → NEMA 23 pinion → motor shaft and bearings → column plate → ring → nut housings → nuts → screws → anchor bearings → frame | drill mesh: **true** |
| (ii) inner barrel | barrel → spigot bond and dowels → output spider plate underside → PTFE thrust washer 2 thick, r 70.5 to 84, z_F -116.5 to -114.5 → cap end-wall top face → (i) | false |
| (iii) iris | iris bevel, iris flange, rod (axially free hex slip joint into the sun shaft, Loftsman r6 section 5a; the sun shaft is located in the cap and leaves this chain) → arc groove → 74 balls → V groove (drill bevel back face) → (i) | false |
| (iv) input carrier (free) | spider → flanged bushing on the sun shaft → bushing flange underside / input sun hub top face, z_F -27.20 → sun shaft → output sun hub bottom face, z_F -101.30 → 1.0 washer → output spider → (ii) | false |
| PTFE sleeve | bonded in the outer barrel → (i) | false |

Lift stall is a fault case and is not gated:
- Stall force: 3 x 311 = 933 N (0.45 N m, η 0.33, lead 3; DERIVED).
- Tip on an obstruction: ring → column → NEMA 17 pinion → **iris mesh** → iris bevel → race → drill flange → tip. Iris mesh and race carry up to 933 N (DERIVED); the drill mesh unloads. Same in (A) and (B).

**Motor shaft limit.** 23HS30-3004S max radial force 75 N at 20 mm from the flange: **ASSUMED**. The StepperOnline product page and datasheet PDF (https://www.omc-stepperonline.com/nema-23-bipolar-1-9nm-269oz-in-3a-57x57x76mm-4-wires-stepper-motor-23hs30-3004s; https://www.omc-stepperonline.com/download/23HS30-3004S.pdf) returned HTTP 403 on 2026-11-29; a web search found no copy. Quinn files the datasheet or confirms the value.

**DECL (control), drill weight on the drill mesh, pinion on the bare motor shaft, steel gears (W 330.5 N, DERIVED):**
- Per pinion: 110.2 N vertical (DERIVED), radial on the NEMA 23 shaft at 31.6 from the face (DERIVED), equal to 174.2 N at 20 mm static and 177.6 N with drive torque at the R4 cap (DERIVED). Against 75 N (ASSUMED): **2.3 times**. CF-PC: 81.9 N per pinion, 129.4 N static at 20 mm (DERIVED), 1.7 times.
- Single-flank hold needs 7.83 N m per motor (DERIVED) against 1.9 N m holding (DECLARED R5). The gear seats on both flanks, 163.3 N normal per flank (DERIVED); tooth thickness and wear set the mounting distance.

## Weight-path configurations for the gate

Common to both: drill 33.69 kg steel gears / 25.04 kg CF-PC (DERIVED, R8); R4 drive cap 0.556 N m per NEMA 23 (10 N m at the drill / 18, DERIVED), 21.8 N tangential at the pinion mean pitch radius 25.53 (DERIVED); pinion mean load point r 153.2 (DERIVED, Loftsman). Loads are the steel-gear case; CF-PC in brackets.

### Configuration (A): pinions carry the weight, pinion shafts in bushings on a support box (human, DN23)

1. **Ring position.** Underside z_F -88, **tip + 840.5** (DERIVED), same as DECL. Sean's heights as the DECL column of the table above.
2. **Support box, one per motor azimuth 90 / 210 / 330** (all DECLARED here, r along e_r):
   - Inner bushing plate 6061, 10 thick, r 178.83 to 188.83, 60 wide, z_F -76 to 84.06 (ring top to above the NEMA 17 axis).
   - Outer bushing plate, same section, r 208.83 to 218.83.
   - Motor plate 6 thick, r 251.83 to 257.83; motor faces at r 257.83 (moved out from 184.83).
   - Two side plates 6 thick at ±30 tie the three plates; the box bolts to a ring lobe that runs to r 262 at each motor azimuth.
   - Bushings: four flanged sintered bronze per box, bore Ø12, OD Ø16, length 10, flange 1.5, centres r 183.83 (inner) and 213.83 (outer), on both axes z_F -32 (drill) and 59.91 (iris). Span 30, pinion overhang 30.6 from the inner bushing centre (DERIVED).
   - Stub shafts: Ø12 steel, pinion toe r 137.72 to shaft end r 230.83; the pinion hub face at r 177.33 bears on the inner bushing flange and takes the outward pinion thrust.
   - Couplings: jaw type Ø25 x 30, r 220.83 to 250.83, bores 12 to 8 (NEMA 23) and 12 to 5 (NEMA 17). Motor shafts 8 x 21 and 5 x 24 (ASSUMED, catalog not on file) engage 14 and 17 (DERIVED).
3. **Shaft loads per pinion (DERIVED):** NEMA 23 shaft overhung load **0 N** (coupling carries torque only; coupling misalignment force ASSUMED negligible). Stub shaft resultant 112.3 N (84.7). Inner bushing **227.0 N** (171.2), outer 114.7 N (86.5). Bushing pressure 1.89 MPa against 14 MPa, PV 0.214 MPa·m/s against 1.75 (limits ASSUMED, sintered bronze catalog class) at 180 rpm pinion (30 rpm drill, Motor Designer). Stub bending 3.44 N m, 20.3 MPa. Flange thrust 18.4 N (13.6).
4. **Mesh loads per pinion (DERIVED):** 110.2 N vertical (81.9) through the teeth. Both flanks seated: 163.3 N normal each static; at the drive cap 174.8 N driving flank, 151.7 N coast flank (132.9 / 109.7). Single-flank hold would need 7.83 N m per motor against 1.9 (DECLARED); the mesh runs at zero backlash. Drill height drops 0.139 per 0.1 mm of combined tooth-thickness wear. Lewis root stress on the pinion about 5.8 MPa (Y 0.296 DECLARED).
5. **Least clearance:** **10.00** pinion heel to inner bushing plate (DERIVED); every pair passes. New pairs: ring to coupling 31.50, NEMA 23 to guide tie 103.60 (DERIVED).
6. **H12 chain (i), (A):** barrel → socket bond and dowels → back cap → cap M6 threads (12 x) → bolt shanks, tension → head underside / flange top, z_F 12 → drill bevel teeth, both flanks → drill pinion teeth → Ø12 stub shaft → inner bushing (r 183.83) and outer bushing (r 213.83) → inner and outer bushing plates → side plates → ring lobe top face (z_F -76) → ring → nut housings → nuts → screws → anchor bearings → frame. Drill mesh **true**; NEMA 23 shaft **out of the chain**; `bearing.*` no role.
7. **Moving mass:** **48.43 kg** (39.78) plus iris head (DERIVED); support boxes 3.25, stub shafts 0.50, bushings 0.12, couplings 0.30 (DERIVED, densities ASSUMED).
8. **Sean draws:** ring lobes to r 262 at 90 / 210 / 330; three support boxes (two bushing plates, motor plate, two side plates); 12 flanged bronze bushings; 6 stub shafts with pinions; 6 jaw couplings; motors at face r 257.83. S6-4 as written (mesh in chain). F6 eye limit drops to 1.28 m axis / 1.35 m rim (DERIVED); S2-1 phase is Sean's call.
9. **Result:** motor shaft limit passes (0 against 75 ASSUMED). Open: the mesh is the drill's axial bearing, and tooth thickness sets drill height.

### Configuration (B): thrust bearing under the back cap (Engineer)

1. **Ring position.** Underside z_F -159.5, **tip + 769** (DERIVED). Sean's heights as the (B) column of the table above (Δ 639).
2. **Bearing and seat:** `bearing.*` 152.4 x 200 x 25, 2000 N rated (Sean, ASSUMED), 1.5 kg (Sean, ASSUMED). Inner race on the outer barrel OD 152.4, top face under the cap underside z_F -128.5. Outer race bottom face z_F -153.5. Ring plate 12 thick, z_F -159.5 to -147.5; counterbore Ø200 H7 x 6 from the ring top; **seat shoulder: annular face z_F -153.5, r 92 to 100, the counterbore floor**; lip bore Ø184 below it (all DECLARED here). The ring drops 9 mm (DERIVED) to close the 3 mm hang (bearing bottom -153 against the old ring underside -150).
3. **Shaft loads per pinion (DERIVED):** drive only. Radial 23.1 N at 31.6, **36.6 N at 20 mm** against 75 (ASSUMED): passes. Thrust 1.3 N. Bearing axial 330.5 N (245.6) against 2000 (ASSUMED).
4. **Mesh loads per pinion (DERIVED):** 0 N vertical; 23.2 N normal on the driving flank at the cap. Backlash shimmed at the column plate.
5. **Least clearance:** **10.00** pinion heel to column plate (DERIVED). Cap to ring 19.00, outer barrel to ring bore 15.80 (DERIVED).
6. **H12 chain (i), (B):** barrel → socket bond and dowels → back cap → cap underside (z_F -128.5, r 76.3 to 86.2) → bearing inner race top face → balls → outer race bottom face (z_F -153.5) → ring seat shoulder (z_F -153.5, r 92 to 100) → ring → nut housings (r 205) → floating nuts → Tr12 screws → anchor bearings → anchor blocks → frame members. Flange and drill bevel sit on the cap, face z_F 0 (flange underside / cap aft face), clamped by 12 x M6. Drill mesh **false**; `bearing.*` yes.
7. **Moving mass:** **46.65 kg** (37.99) plus iris head, including the bearing 1.5 and the re-bored ring 3.39 (DERIVED).
8. **Sean draws:** one bearing; the ring with counterbore seat and lip; column plates as DECL; S6-4 rewritten per item 6. F6 eye limit 1.58 / 1.81 m (DERIVED).
9. **Result:** motor shaft limit passes. Open: radial location of the drill comes from the three meshes within backlash unless `bearing.*` is a combined-load type (12.1b).

## Fit verdict

Geometry passes at least clearance 10.00 (DERIVED) in DECL, (A) and (B). DECL fails the motor shaft limit (174.2 N against 75 ASSUMED). (A) and (B) pass it. The human picks (A) or (B) at the gate.

## Systems Engineer review

**Framing.** DECL matches the human's statement (DN23, DN24, R6, R7). FIX departs three ways: (a) weight goes cap → bearing → ring, where DN24 has the ring supporting the flange "through that gear"; (b) ring 840 (DECLARED) moves to 778; (c) it assigns `bearing.*` a role R2 left to 12.1b item 8.

**Sources.** 33.69 kg (DERIVED): `fit_r6.py masses()`, densities ASSUMED, PSRU gears steel (10.29 kg). DN24 prints first gears in CF-PC: at 1.25 g/cc (ASSUMED) the drill is 25.04 kg, 81.9 N per pinion, 129.3 N at 20 mm, 1.7 x the limit (DERIVED). The 75 N limit (DECLARED) has no file. Arithmetic holds: 330.5 / 3 = 110.2; x 31.6 / 20 = 174.1 (DERIVED).

**Weight path.**

| | DN23 fallback: shafts in ring bushings | FIX: `bearing.*` under cap |
|---|---|---|
| Shaft load | Relieved only by a toe-side straddle bushing (r < 137.72) or a stub shaft in two bushings plus coupling; a column-plate bushing leaves the cantilever | 0 vertical |
| Mesh load | 110.2 N axial per pinion on the teeth. Hold needs 7.83 N m against 1.9, so the bevel seats on both flanks, 163.3 N normal each (DERIVED); drill height set by tooth thickness, drops with wear | Torque only; backlash shimmed at the column plate |
| Fit | Not run; toe housing gets 9.72 radial (DERIVED) | Passes, 10.00 (DERIVED) |
| Sean draws | 3 bushing blocks, 3 couplings; S6-4 as written | One bearing and seat; S6-4 rewritten |

Recommend **FIX**: the fallback leaves the mesh as the axial bearing. Human decides at the gate.

**H12 (FIX).** Flange and drill bevel → 12 x M6 (flange underside on cap aft face, z_F 0) → back cap → cap underside (z_F -128) → bearing inner race → balls → outer race → ring seat → ring → nut housings (r 205) → floating nuts on shoulder screws → Tr12 screws → anchor bearings → anchor blocks → frame members. Chains (ii), (iii) feed in as in the Engineer's table. Both meshes false; `bearing.*` yes. Gap: the bearing (z_F -153 to -128) hangs 3 below the ring underside (-150); no ring face under the outer race.

**T12a-18 pass line:** chains (i) to (iii) closed, consecutive pairs class C with named faces; iris mesh false; drill mesh per the gate: true under DN23/DN24 with NEMA 23 shaft load at or under the filed limit or carried by support-ring bushings, false under FIX with `bearing.*` yes. Lift stall listed, FAULT. Control: FIX with bearing removed reads drill mesh true.

**Lift stall (R2a).** 933 N (DERIVED) through the NEMA 17 pinions, iris mesh and race in both configurations. Protection: lift drivers current-capped with stall stop, homed to the top limit before each run.

**Sean values (FIX; DERIVED unless noted).**
1. `ring.position_above_tip` 130 → 778 (DECLARED).
2. `jackscrew.pitch_radius` 160 → 205 (DECLARED); S2-2 margin 97.8.
3. `anchor_z` 265 → 913; `top_guide_z` 1165 → 1813.
4. Thread 300/1120 → 948/1768; bearings 280/1150 → 928/1798.
5. Member/rail 1213/1225 → 1861/1873; frame top 1285 → 1933.
6. `guide.length` 1200 → 1848.
7. Ring poses, descent pad: +648.
8. `ring.od` 420 → lobed; bore 200 kept.
9. Highest point, load/park, 2040.75: 40.75 over the soft 2000.
10. W 26.25 → 44.36 kg, plus `bearing.mass` 1.5 (uncounted), plus iris head.
11. `gear.*`/`pinion.*` → 96/16, m 3.5, r 168, Γ 80.54 (S6-2).
12. S2 pinion toe to cap 19.72; ring to rod 20.0; S2-5a 23.36.
13. F6 eye limit 1.58 m: NEMA 23 at θ 90 blocks the 1.60 eye; S2-1 phase to Sean.
14. S6-1 gear bore on tube: void; flange bolt joint replaces it.
15. S6-3 torque loop adds cap and flange bolts.
16. S6-4 per H12 above.
17. S6-5 up-thrust: struck pending 12.1b.
18. `drill.mass` 8 → 33.69.
19. S1-5a 192.34 against 25; `jackscrew.length` 900 stands.

**Verdict: FIX, 6.**
1. Fit records both paths for the gate.
2. File the 23HS30 datasheet or tag 75 N ASSUMED.
3. State the steel-gear basis for 33.69 kg; add the CF-PC case.
4. Name the ring face under the bearing outer race.
5. Add `bearing.mass` to W.
6. Amend T12a-18 per the line above.

## Fix round reply

The Engineer, 2026-11-29. Script re-run: `step12.1a_fit_r6/fit_r6.py` now carries three configurations (DECL control, A, B); `fit_r6.log` ends `SENTINEL fit_r6 done`. Item 6 is the Software Engineer's.

| Item | Disposition | Edit |
|---|---|---|
| 1. Both paths for the gate | ACCEPTED | New section "Weight-path configurations for the gate", (A) and (B) in nine numbered items each; clearance and Sean tables carry DECL / (A) / (B) columns |
| 2. 75 N source | MODIFIED | Tagged ASSUMED. Product page and datasheet URLs returned HTTP 403; search found no copy. URLs filed in H12 for Quinn |
| 3. Gear basis, CF-PC case | ACCEPTED | Correction 6: steel 7850 (ASSUMED), gears 10.29 kg; CF-PC 1250 (ASSUMED) gives 25.03 kg (DERIVED; SE's 25.04 is a rounding of the same sum). Shaft loads in brackets in both configurations |
| 4. Ring face under the outer race | ACCEPTED | Seat shoulder z_F -153, r 92 to 100, floor of a Ø200 H7 x 6 counterbore; ring drops 9 to z_F -159 to -147; ring position 778 → 769 (DERIVED) |
| 5. Bearing mass in W | ACCEPTED | W (B) 46.64 kg steel / 37.98 CF-PC, including bearing 1.5 and ring 3.39 (DERIVED) |

**(A) as sized.** The SE table listed a toe-side straddle or a two-bushing stub shaft. The straddle housing sits 10.00 from the cap and 8.4 to 10.4 under the drill bevel at Ø24 to Ø28 housing OD (DERIVED); the stub shaft has margin, so (A) uses it. A support box per azimuth carries two bushing plates and the motor plate; jaw couplings take the motor overhung load to 0 N (DERIVED).

| Per pinion, steel (CF-PC) | DECL | (A) | (B) |
|---|---|---|---|
| Ring above tip | 840 | 840 | 769 |
| NEMA 23 equiv at 20 mm, N | 177.6 (133.9) | 0 | 36.6 (36.6) |
| Against 75 N (ASSUMED) | fail | pass | pass |
| Inner / outer bushing, N | n/a | 226.9 / 114.6 (171.2 / 86.5) | n/a |
| Mesh vertical, N | 110.2 (81.9) | 110.2 (81.9) | 0 |
| Flank normal drive / coast, N | 174.8 / 151.7 | 174.8 / 151.7 | 23.2 / 0 |
| Least clearance | 10.00 | 10.00 | 10.00 |
| W moving, kg | 44.36 (35.70) | 48.42 (39.77) | 46.64 (37.98) |
| F6 eye limit, axis / rim, m | 1.58 / 1.81 | 1.28 / 1.35 | 1.58 / 1.81 |

All table values DERIVED except the 75 N limit.

**Changes to Sean values against the SE list (B):** item 1 778 → 769; items 3 to 7 shift by 639 (was 648): anchor 904, top guide 1804, thread 939 / 1759, bearings 919 / 1789, member / rail 1852 / 1864, frame top 1924, guide 1839, descent pad 953.84; item 10 W 46.64 kg (DERIVED). (A) uses the DECL column unchanged, plus ring lobes to r 262 and motors at face r 257.83.

**Open, both stated in the gate section:** (A) drill height rides on tooth thickness, 0.139 drop per 0.1 mm wear (DERIVED). (B) radial location of the drill relies on the meshes within backlash unless `bearing.*` takes radial load (12.1b).

## Reply to the Topologist

The Engineer, 2026-11-29. No number changed; `fit_r6.py` not re-run. `fit_r6.log` ends `SENTINEL fit_r6 done`.

| Item | Disposition | Edit |
|---|---|---|
| 1. Cap-to-flange link | ACCEPTED | H12 (i) DECL and gate item 6 (A): "back cap → cap M6 threads (12 x) → bolt shanks, tension → head underside / flange top, z_F 12 (DECLARED)". (B) item 6: flange and drill bevel "sit on the cap, face z_F 0 (DECLARED)". Chain (iv): "bushing flange underside / input sun hub top face, z_F -27.06 (MEASURED intake + offset)". |
| 2. Drill flange bore | ACCEPTED | H6 row: "Drill flange centre, clear bore", Ø12 (DECLARED), radial gap 2.0 to the Ø8 rod (DERIVED). No other bushing on the rod in the fit file. Loftsman sec. 5 goes to the Loftsman. |

Orchestrator integration (2026-11-29): chain (iii) edited per the Loftsman's reply to Topologist item 3 (rod-to-sun hex slip joint; sun shaft located axially in the cap, out of the iris weight chain).
Orchestrator integration (2026-11-29): H6 sun-shaft row changed from the pinned Ø8 H7 seat to the hex slip joint, per the check run's correction.
R8 propagation (2026-11-29): `fit_r6.py` rerun, SENTINEL. Cap 128 → 128.5, underside z_F -128 → -128.5, tip -928 → -928.5 (DECLARED, R8); core 99.7 ±1 → 100.10 ±0.01 (MEASURED); T12a-13 margin 0.30 → 0.40 (DERIVED); ring above tip (A) 840 → 840.5, (B) 769 unchanged; ring (B) z_F -159 → -159.5, bearing seat -153 → -153.5; (A) Sean heights +0.5 (anchor 975.5, top guide 1875.5, frame top 1995.5, highest 2041.25); core top to spigot 194.34 → 194.54, to cap 192.34 unchanged; map offset -100.4 → -100.5349, sun top -19.06 → -19.20, rod 65.97 → 66.11; W (A) 48.42 → 48.43, (B) 46.64 → 46.65, CF-PC drill 25.03 → 25.04 (all DERIVED).
