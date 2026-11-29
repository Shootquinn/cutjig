## Corrections to the brief

1. **Up-thrust has a source upstream of 12.1a.** Quinn's own record carries it: Design Notes 23, lead-screw bullet (DECLARED 2026-11-24): "Cutting force pushes the ring up ... if 1000 N of cutting load put it in compression." Also Detail 2 item 3(c) "cutter descent load (1000 N)", the Step 12 acceptance row "Descend | Axial load path 100 to 1000 N ... rate at least 5 mm/min", and Sean's overlay `bearing.axial_rating_up` "cut case load 1000 N up". The 12.1a team inherited the case. These four lines are still live and contradict Quinn's 2026-11-28 statement.
2. **"The flange is the current BCTJ part."** N42 has no feature for a bevel (intake section 4, MEASURED). The integral-bevel hat is a new part that keeps the N42 interface (orch rulings R3).
3. **"V-groove race as in the borebot bearing."** The borebot bearing is radial, with one 90 deg V on the inner race and an R 6.40 arc on the outer (intake corrections 4 to 6, MEASURED). The DN24 race is axial, so its geometry is new.

## The machine as the sources describe it

The jig is a floor-standing press frame (Sean gameplan "Start here"). A precast core, 0.5 m capture or 0.75 m install, stands upright in a collet on the base and does not move. The drill hangs tip down. Its parts, from the bottom up, are: the cutter and iris head at the tip, the 6 in tube (152.4 OD, 146.05 ID, BCTJ gameplan objective 3), and the back cap at the top. S1 r10 draws the back cap as the "TOP-END BLOCK (tail) 150" above the bore ceiling at tip + 800 (`drill.bore_ceiling_above_tip` 800 ASSUMED; `drill.top_block_length` 150 ASSUMED). The lift drives the drill down over the core: 650 mm of travel (DN23 DECLARED). The core rides up inside the open tube and at capture_end stands 607.66 above the tip (S1 r10, DERIVED there). Nothing is drilled. At the bottom of the stroke the iris closes and severs the core at the iris plane (Quinn 2026-11-28; Step 12 Sever row).

DN24 moves the hold to the very back. The hat sits at the top of the drill. The planetary in the back cap sits directly under the hat: the rod runs "down inside the main drill flange to the sun gear" (DN24), so the rod is short and the cap is next to the hat. The BCTJ frame shows the same thing ("iris up on the desk; drill forward = iris down", BCTJ gameplan Gate 5+6 Q15). The N42 brim faces the iris and the crown points away from it (BCTJ: brim z 21.3 to 27.7, crown down to -20.8, collar and iris at z ~165). In the drill, then, the brim is down and the crown is up, which is a hat worn the right way. The down-facing drill bevel rests on the NEMA 23 pinions, and the ring carries the pinions (DN24). The up-facing iris bevel sits above on the race, with the NEMA 17 pinions above it. The only axial loads on the drill are its weight hanging on the drill mesh and the severing reaction, which is a torque on the core (10 N m, Detail 2 3(a)). The metal descent stop meets the ring (S1 spec `ring|descent_stop` C at capture_end).

S2 r11's envelope comes from a different machine. That machine held the drill 130 above the tip (`ring.position_above_tip`) by a collar bearing on the tube (`bearing.bore` 152.4, `ring.clearance_bore` 200). Its screws hug the tube (`jackscrew.pitch_radius` 160 = keep-out 86.2 + 21 + 10 + ...), and its pinions stand 52 above the ring top. None of those numbers was derived for a hat with a 236 OD back cap under it.

## Where the 12.1a files depart from it

| File | Assumption | Verdict | Source |
|---|---|---|---|
| manager_open | H12 and B2: "1000 N cut up-thrust" reaches the ring | Contradicts (Quinn 11-28); inherited from DN23, Detail 2 3(c), `bearing.axial_rating_up` | Correction 1 |
| manager_open | B1: S2 r11 screws at r 160 are a fixed constraint on the hat bevel | Unsupported. The r 160 basis is the tube keep-out of a bottom-held ring | proposed_params `jackscrew.pitch_radius` source |
| manager_open | Gear moves from the tube hub to the flange at the drill back | Matches | DN24 |
| orch_rulings R1 | "Screws stay where S2 r11 puts them", so bevel OD <= 288 | Unsupported. Quinn said only "a maximum of 340" | R1 text |
| orch_rulings R2, R2a | Up-thrust and 1000 N retired | Matches | Quinn 11-28 |
| orch_rulings R2a | Lift stall through the drill is a design axial load | Unsupported. The stop meets the ring, so through-drill stall is a fault case | S1 spec descent_stop contact |
| intake | N42 reported in its own frame (brim +Z); no drill orientation claimed | Matches | intake section 4 |
| intake | PSRU stack, races, flange match | Matches (MEASURED) | intake |
| loftsman corr. 6 | "N42 +Z = global +Z (brim up)": crown hangs down into the tube | Contradicts the BCTJ frame (iris up = drill inverted). Crown is up at the very back | BCTJ Q15; N42 z table |
| loftsman section 3 tie | Ring top at z_F -94 from S2 r11 `pinion.axis_above_ring_top` 52 | Unsupported carry-over; puts the ring in the z band the back cap needs | proposed_params `pinion.*` |
| loftsman R1 set | Bevel tip r <= 144 | Conditional on R1; too small to clear a 236 cap (below) | R1 |
| loftsman section 5 | Drill pinion below its bevel, iris pinion above; bevels counter-rotate at equal motor sense | Matches | DN24 facing |
| loftsman section 6 | Lift stall 1029.54 N pushes the drill down through the iris mesh | Fault case only (as R2a); "the old up-thrust chain under a new name" (loftsman corr. 2) | S3 r9 f_stall |
| motor_designer | Running torque during the sever; no axial load | Matches | Step 12 Sever row; R2a |
| fit corr. 1, `numbers.py` l.39 | "Brim underside on the tube top end" at tip + 800; S1's 150 top-end block left out | Contradicts S1 r10 (block drawn above the 800 bore ceiling) and DN24 (cap under the hat) | s1_pose_capture_end_r10.png |
| fit corr. 3, `fit.py` l.219 | Back cap moved "below the ring", inline in the drill tube | Contradicts. The back cap sits at the back, above the bore ceiling. This is "you aren't in the bore" | DN24; S1 r10 |
| fit `fit.py` l.223 | Ring bore r 100 kept from S2 r11 | Unsupported carry-over (bearing.od 200 on the tube) | proposed_params `ring.clearance_bore` |
| fit `fit.py` l.218 | Hat crown at z_F -48.45 to -6.35 (down) | Contradicts (orientation, above) | BCTJ Q15 |
| fit H12 | Weight chain hat, drill mesh, pinions, ring, screws | Matches DN24 | DN24 |
| SE review | "No cap fits under the hat"; cap closes the bore at tip + 549.35; core 58.31 into it; tube spool; F1 (a) to (c) | Contradicts. Built on fit corr. 3 | as above |

**Earliest entry.** The frame error enters in two places. (1) The up-thrust case enters at Step 0 / Detail 2 3(c), when the INSITU3 weight-on-bit was adopted as the jig load. DN23 carries it forward, and 12.1a picks it up at manager_open B2. (2) The geometry error enters at manager_open B1, where the S2 r11 bottom-held envelope is treated as fixed, and the orchestrator makes it binding in R1. The Loftsman adds the inverted hat (corr. 6) and the 52 mm pinion tie. The fit adds the hat on the bare tube top. Once the hat sits there and the ring sits at z_F -94, the 236 cap has no room, so the fit puts it into the bore.

## Conclusions that fall

| Conclusion | Depends on | With the error removed |
|---|---|---|
| Back cap "below the ring", top z_F -129 (fit) | Hat on the bare tube; ring at z_F -94; ring bore r 100 | The cap sits under the hat at the drill back, from tip + 800 up (DERIVED from S1 r10) |
| Cap closes the bore at tip + 549.35; core runs 58.31 into it; F1 options (a) drill +83.31, (b) stop shift, (c) rod running up | Cap below the ring | Bore ceiling stays at tip + 800. The 0.75 m core at 607.66 clears it by 192.34 (DERIVED). F1 is void |
| Tube spool through the ring bore, 23.8 gap; S6-1 "hat-to-spool" | Same | No spool |
| Ring raise +570.35, `ring.position_above_tip` 700.35 | Hat brim at tip + 800 (block left out); 94 mm tie | The direction stands: DN24 moves the ring to the back. The value is open. With the ring under a 128 cap at the tube top and 10 gap: ring top tip + 790, raise 648.0 (DERIVED, conditional on Q1 to Q4) |
| Top-guide raise +107.75, `jackscrew.length` 1,007.75, S3-2 margin 3.15, frame +678.10, highest point 1,963.10 z_S | Screws at r 160 (R1) and the 94 mm stack | Recompute after Q4 and Q5 |
| Bevel OD <= 288 (R1) and the Loftsman R1 set (80/16, m 3.5, tip r 140.69); race 61 balls on Ø250 | Screws at r 160 | With the cap under the hat, the pinion toe must clear r 118 + 10 = 128. That needs a heel pitch r of at least 157.4 and a bevel OD of about 316 (DERIVED, R1 proportions, face 30), inside 340 (DECLARED). The screws then sit at r 189 or more to clear the D42 guide blocks (DERIVED). The tooth set and race are re-sized |
| H6 iris flange disc at z_F 19.3 to 27.3, r 0 to 98; rod length about 148 | Inverted hat; cap below the ring | With the crown up, the crown (r <= 53.65) rises 42.10 above the brim upper face (DERIVED from N42 48.45 - 6.35) and the disc lies inside that band. The flange seats above the crown or the crown is redesigned. The rod is short, from the hat to the cap directly below |
| 1000 N cut up-thrust; `bearing.axial_rating_up` 2000; Descend row 100 to 1000 N, 5 mm/min | Drilling load | Retired (Quinn). Four upstream lines still need striking (correction 1) |
| Lift stall 1029.54 N as a design case: 343.2 N per NEMA 17 shaft, 26.9 N m to hold single-flank | Stall routed through the drill | Fault case. A stall on the stop goes ring to stop with no mesh in the path (SE review). Fix by a lift current cap and a homing rule (Q7) |

## Conclusions that stand

- Intake: PSRU counts and mesh conditions, combined 2.25, planetary core 99.7, housing OD 236, ring blank 220, CD Bearing groove forms, N42 = STL = 3mf (all MEASURED or DERIVED).
- Back cap envelope OD 236 x 128 long (DERIVED). Only its position falls.
- Bevel senses: drill pinion below, iris pinion above, the bevels counter-rotate at equal motor sense, the race runs in compression (Loftsman section 5). These do not depend on z.
- Race form: V on the drill bevel back, arc on the iris underside, axial compression only.
- Weight chain: hat, drill bevel, drill mesh x3, pinions, NEMA 23, ring, nuts, screws, anchors, frame. 26.2 N per pinion at 8 kg (ASSUMED).
- Pinion-against-cap clash under the hat, 7.40 (DERIVED). This clash is real, and it is the reason the bevel must grow toward 340.
- Motor Designer H9 30 rpm (DECLARED there), H10, and the H11 cap of 1.49 A peak for 10 N m at the drill (DERIVED).
- Rod Ø8 in 4140, SF 4.29 on 8.85 N m (DERIVED), through the N42 Ø8.6 axial path.
- R2 and R2a: retirement of the up-thrust and of 1000 N.

## Questions for Quinn

1. Does the back cap sit right under the hat at the top of the tube, where S1 draws the 150 top-end block, with the core never reaching it?
2. Is the hat crown up at the very back with the brim down on the back cap, i.e. the BCTJ flipped?
3. Is the drill 800 from tip to tube top, with the back cap and hat stacked on top of that?
4. Does the ring sit below the back cap with the NEMA 23s on posts up to the drill bevel, or does its bore open to pass the 236 cap?
5. Do the jack screws move out past the bevel (about r 190) so the bevel can grow to about 316 OD and clear the back cap?
6. Strike the Descend row's 100 to 1000 N and 5 mm/min, the DN23 "cutting force pushes the ring up" line and Sean's 1000 N bearing rating?
7. Does the lift ever push the drill onto anything except the metal stop, or is a lift current cap enough?
8. Is the iris at the cutter end, with the barrels running up to the planetary in the back cap?
9. Does the drill spin on the way down, or only during the cut?
