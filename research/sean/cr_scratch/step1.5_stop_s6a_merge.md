# Step 1.5 STOP S6-A: merged decision sheet (orchestrator)

Sources: `step1.5_manager_open.md` section 2 (items 1 to 12); `step1.5_designer_params_review.md` section 10 (Des 1 to 9); `step1.5_systems_engineer_loops.md` section 6 (SE 1 to 11); `step1.5_loftsman_arithmetic.md` sections 5 to 7 (numbers). Step 0 and STOP S6-W are closed (Design Note 36).

## A. No conflict between sources (one block)

| # | Decision | Recommended | Sources |
|---|---|---|---|
| A1 | S6 view | section_yz, plane x = 0, viewer +X, u = +Y | M1, Des 1 |
| A2 | 12.1 values into the overlay | adopt the P1 key table; `drill.mass` 35.16 (steel PSRU), CF-PC 26.51 in `drill.mass_cfpc` | M2, Des 9 |
| A3 | Load cases | the cut case leaves the sketches; specs stop reading `loads.axial_design`; `bearing.*` marked no role; params keys to Step 4 | M3 |
| A4 | S3-1 | re-based to stall_down, with the case-flag lint | M4, SE 3 |
| A5 | Short-core route | S4 certifies route 2S inside S6-5 (S4 stays out of S3-3) | SE 2, M4 certifiers A |
| A6 | S6 check set | the P1/P1S set as signed at (b) | M5 |
| A7 | Spec-read glob | record only the specs a check reads; sym_lint moves to the `--stale` harness lints | SE 4 |
| A8 | Lateral case in S3-2 | 100 N coexists with W and T only (severing), stated as a load-case premise | SE 7 |
| A9 | F_stall | the S3 load table governs (1029.54 N at mu 0.15); Quinn's 933 recorded inside the band | SE 8 |
| A10 | Top stop | a designed stop face on the ring against a stop on the top-guide bracket, asserted in S6 | SE 9 |
| A11 | Cutter-to-outer-barrel joint | ask Quinn for the joint and its owner | SE 10 |
| A12 | Hanger stiffness | reported against 22.5 N/µm at S6 r1; gated at the revision that draws the designed hanger | SE 11 |
| A13 | Motor azimuth | keep 90 / 210 / 330; T2-a by a camera on the stabilizer ring (the stabilizer hides the cutter from a 1.6 m eye at every phase) | M8, Des 7 |
| A14 | K4 (n) to (p) firings and S4 r3 | confirm | M10 |
| A15 | Iris callout, Open Questions | callout "iris and spider-to-inner-barrel joint: other developer (Quinn note 7)"; DN23-b to -e, N1, N4, N12, Q2 answered by Quinn 12.1 | M11 |
| A16 | Quinn's open items | sent with the S6 acceptance as batch 4 after M2 | M12 |

## B. Sources disagree

**B1. S3-3 certifiers.** Manager M4: re-base to stall_down; S6 certifies the ring-to-drill segment; certifiers S1, S2, S6 and S3's own section. Systems Engineer SE 1 (A): S3-3 becomes a local segment check on S3's own faces and sense with no record certifiers; S6-5 asserts the loop. Under M4, S3 cannot be accepted before S6 (an S6 to S3 cascade). Orchestrator recommends SE 1 (A).

**B2. Guide members.** The Loftsman (rod only): 2 x Ø35 passes at every end condition (0.122 / 0.490 / 0.232 mm against 0.79); 2 x Ø30 passes fixed only. The Systems Engineer: the nut float 0.5 binds; Ø30 fails at e_align 0.2; Ø35 fixed-fixed (SE 5 A), one bushing housing floats (SE 6 A), rails on tied members as fallback. The Designer: the unbraced frame sways 1.10 mm under 100 N on its own, so every rod option fails until the columns stiffen (G5, Step 2); draw G1 (Ø30) with the sway reported; ask Quinn (G6) whether the 100 N tip case survives precast cores. Orchestrator recommends Ø35 fixed with one floating housing, frame sway reported, G5 to Step 2, and G6 sent to Quinn now.

**B3. Hanger.** The Designer: hexapod, six 42.4 x 4 steel struts, 25.4 N/µm struts only, 17.7 kg, keeps the barrel visible. The Loftsman: a hexapod in its own geometry reached 13.0 N/µm; a closed steel shroud Ø270 x 3 reaches 25.55 N/µm at 14.9 kg but hides the barrel. Either form adds about 15 to 20 kg: W goes from 49.90 to about 67 to 70 kg. Orchestrator recommends the Designer's hexapod as a stand-in, with both stiffness values reported (A12).

## C. Design choices with one source (Designer)

| # | Decision | Options | Recommended |
|---|---|---|---|
| C1 | Drill head against the stabilizer | (a) `drill.head_length` 106.369 to 70 (ASSUMED), 8.5 clear; (b) ask Quinn to move the stabilizer; (c) `head_od` 152.4 | (a), and ask Quinn for the iris / cutter envelope |
| C2 | Lift motors at the new W | (a) keep NEMA 17 0.45 N m and cut the rapid; (b) NEMA 17 about 0.6 N m; (c) NEMA 23 | (b), with (a) checked on a motor curve |
| C3 | Descent-stop pad | (a) pad at theta 168, r 200 to 215; (b) none, stop on the anchor blocks; (c) leave to Step 2 | (a) |
| C4 | Frame members 1923.5 / 1935.5 against 1540 stock | (a) buy three 2 m lengths; (b) splice; (c) decide with G5 at Step 2; S1 and S2 draw single members and report the shortfall | (c), else (a) (M9, Des 3) |
