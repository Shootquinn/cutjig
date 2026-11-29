# Step 12.1 feasibility: drill top end and iris drive (2026-11-29)

Scope: the drill bevel, the iris bevel, the race, the six pinions on configuration (A), the rod and the back cap PSRU up to the output spider (R14). Sources: `cr_scratch/step12.1a_s6_handoff.md`, the 12.1b Wave 1 files and `cr_scratch/step12.1b_check_results.md`. Rulings R1 to R14 in `cr_scratch/step12.1a_orch_rulings.md`.

## Verdict

**Feasible, with one added part: the adjustable-roller stabilizer ring (R12).** Weight, drive and iris hold pass on every member. The lift-stall fault (933 N) yields nothing. The 100 N lateral tip load (Detail 2 item 3(a)) exceeds the top end as drawn, because the three meshes are the only lateral location. With the stabilizer ring, both coaxiality bases pass.

Check pass (`cr_scratch/step12.1b_check_results.md`, signed by the Software Engineer): **PASS WITH FIXES**. 13 pass, 4 pass with fix (stabilizer ring, lateral load, race inserts, hex socket), 4 info, 4 not run (Wave 2 items cut by R13; T12a-4/-11 wait on the hanger). 31 of 31 controls fire. Basis (a), reported only (R10), is 0.0498 against 0.047. It closes if band roundness plus roller set residual stays at or below 0.017. Basis (b) gates and passes at 0.570.

## Numbers for Sean

| Item | Value | Source |
|---|---|---|
| Bevels | 16/96, m 3.5, ratio 6, OD 337.15; drill bevel integral with the flange, teeth down; iris bevel teeth up | 12.1a handoff |
| Bevel material | 6061-T6 machined, Type III hard anodize; pinions 4140 QT; printed bevels for fit mock-up only | Loftsman 3d |
| Race | 74 x Ø12.7 52100 balls on Ø302, hardened steel insert rings pressed and bonded into both bevels; worst 0.581 at the 997.7 N fault | Loftsman 3d |
| Insert recesses | V insert, drill flange-bevel back, r 141.0 to 161.0, z_F 2.5 to 12.0 (root web 6.22 to 4.21); arc insert, iris bevel underside, r 143.0 to 159.0, z_F 15.91 to 22.83; teeth, pitch circle, contacts and ball count unchanged | Loftsman 3d |
| Drill mass | 35.16 kg steel PSRU / 26.51 kg CF-PC (steel inserts add 1.47 kg) | Loftsman 3d |
| Back cap | OD 236 x 128.5, cup plus 12 mm bottom plate, six Ø4 dowels; rings axially located with 3 x Ø4 anti-rotation pins each | Engineer 3c |
| PSRU CF-PC | worst 0.952, output sun at K_γ 1.5 | Loftsman 3d |
| Kinematics | inner/spider = (θ_iris − θ_drill)/6; 0.050 deg per NEMA 17 full step of offset; 0 at equal steps | Motor Designer 3a |
| Spider torque at rated current (info) | hold 57.3, running 20.1 (handoff 40.1 corrected), braking 63.7 N m | Motor Designer 3a |
| Stabilizer ring | on the outer barrel at z_F −840 (tip + 88.5), three eccentric-stud rollers, ≥ 22.5 N/µm roller to ring; at 50 N/µm coaxiality (a) 0.0498 (reported), (b) 0.570 (chain 1.023), signed values | Engineer 3b |
| Rod and sun shaft socket | Hex 8 A/F engagement deepened to 22.1 into the Ø24.8 section of the CF-PC sun shaft (hoop 49.4 MPa against 27.5 at 15 mm; bearing 14.75 against 10); rod 81.24 long (was 66.11). Ruling R15 | Check run |
| Section | `cr_scratch/step12.1b_back_cap/back_cap_section.png`, YZ plane, tip down | Engineer 3c |

## Open items

1. Stabilizer ring hanger: about 750 mm from the support ring to z_F −840 at ≥ 22.5 N/µm. Braced design not done. Sean's S2/S6.
2. Guide rods: the two Ø20 rods over 1910.5 let the ring move 1.16 (ends fixed) to 4.62 mm (ends pinned) under 100 N, more than the 0.79 allowance in basis (b). Sean's S2.
3. Re-run the 12.1a fit and T12a-4/-11/-18 once the hanger is drawn.
4. Basis (a) at 0.0498 against 0.047 is reported, not gated. Roller band roundness plus set residual of 0.017 or less closes it.

## 1000 N disposition

The 1000 N axial load was the INSITU3 weight-on-bit range. The cut jig uses precast cores and does no drilling, so it is retired (R2a). Axial loads are drill weight (330.5 N steel / 245.6 N CF-PC) and the 933 N lift stall as a fault case.

| Where | Use | Disposition |
|---|---|---|
| `params.yaml` `loads.axial_design`, `loads.wob_max` | axial design load | Retire `axial_design`; replace with drill weight and the 933 N stall fault. `wob_max` stays as a recorded source value with no load role. Overlay for Sean (params is read-only here) |
| `params.yaml` / Sean `bearing.axial_rating_up` | up-thrust rating | Retire; no up-thrust case |
| Quinn gameplan Detail 2 item 8, Design Notes rows (l.707, 779, 942, 945), echo registry | metal stop rated 1000 N; design load | Replace the rating with the 933 N stall fault |
| Quinn gameplan Detail 12 acceptance "Descend" (l.227) | 100 to 1000 N load path | Replace with drill weight plus 933 N stall reaching the metal stop |
| Quinn gameplan Detail 12.1 item 5 (l.318) | 1000 N descent load through the top end | Retired (R2a); 12.1b load cases used |
| `ASSEMBLY.md` l.109 | 1000 N descent path | Replace with 933 N stall; path unchanged |
| Sean gameplan S3 (l.301, 307), descent-end row (l.401), echo row (l.858) | screw tension, cut up on ring, stop rating | Replace with 933 N stall; "cut 1000 N up" has no case. Sean's call (his files) |
| Sean S3 Tr12x3 choice (l.545, 809) | sized against the 1000 N cut | Stands; re-check at 933 N is lighter |

## Effects on Sean's sketches

| Sketch | Effect |
|---|---|
| S1 r10 | none from 12.1 |
| S2 r11 | three NEMA 17 iris pinions and the support boxes added at the ring; stabilizer ring and its hanger; guide-rod lateral stiffness (open item 2) |
| S3 r9 | 1000 N cut case retired; 933 N stall stays |
| S4 r2 | none from 12.1 |
| S6 (Step 1.5) | open on the 12.1a handoff plus this file |
