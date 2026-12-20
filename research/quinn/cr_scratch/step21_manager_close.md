# Step 21 close: motor electrics and instrumentation (Manager, 2026-12-19)

## Verdict

READY. Every done criterion in `step21_manager_open.md` is met or retired by Quinn's 2026-12-19 ruling. No finding is open in an owner file. Revision commit 2689993.

## Done criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | `release/instrumentation_plan.md` exists; every IP test passes | MET | IP 25 PASS, 5 RETIRED (IP-3, 7, 25, 26, 27; Quinn ruling); `step21_engineer_integration.md` IP table |
| 2 | Plan states cut power against baseline, split and signs, resolution margin, route ruling, reduction equations, run sequence, parts list | MET | Plan sections 1 to 9. Holder reaction torque is the primary route (Motor Designer ruling); trunk shunt is the cross-check. Floor 2.2 J per close at the holder, 29 J at the trunk; full scale 4.05 N m at 2.1 A. The UCS relation and its sources are retired: each sample arrives with a lab UCS, a supplied column of the result table |
| 3 | Literature summaries for each primary source the plan cites | RETIRED | The plan cites component documentation only (SLYS021A, DM556 manual V1.0, HX711 data sheet, Marlin M400/M118/M410) |
| 4 | Feed change in `release/electrical.md` and drawn | MET | Single high-side trunk shunt S1 with INA228 U2 ahead of DB1 and F1 to F6; `grep -c INA228 release/electrical.md` 7; SC-10 PASS |
| 5 | Schematic: Designer PASS with image gate; every SC test passes | MET | Designer PASS WITH FIXES, image gate run; D-1 (74HCT244 over its output rating) resolved by the ULN2803A; F1 to F6 drawn; SC 11 of 11 PASS with SC-6 amended (grep ULN2803A 5, "680 ohm" 3, 74HCT244 0) |
| 6 | Fact-Checker SIGNED; Systems Engineer SIGN; findings closed | MET | Fact-Checker SIGNED, nine corrections applied. Systems Engineer SIGN WITH EDITS: SE-1 to SE-5 applied in 2689993; SE-6 NOTE accepted as low-side for range sizing |
| 7 | Plain-order report disposed | MET | 5 FLAG kept with reasons; COLON, SEMI, PUNCT, PERSON rows 0 |
| 8 | Accumulator entries | MET | Written at this close |

`python release/release_check.py` exit 0.

## Rulings carried into the files

- Drill DM556 at 2.1 A peak (SW1 ON, SW2 OFF, SW3 OFF). 2.1 A gives 10.1 N m pull-out against the 10 N m collet hold, so a holder-torque trip at 9.0 N m (180 N on the 50 mm arm) sends M410 with `EMERGENCY_PARSER` enabled (Systems Engineer). In the plan, `release/electrical.md` and schematic note 6.
- Test plan amended at close: IP-3, 7, 25, 26 and 27 marked RETIRED with the ruling.

## Routed items

| Item | Owner | Written into |
|---|---|---|
| `params.yaml` `iris.face_radius_core` 71.4375 and `face_radius_rock` 74.6125 are 7 in model values; the BCTJ2 6 in iris measures 67.5785 and 70.7535 (Space Resources Engineer correction 3). The plan uses the BCTJ2 values | The Fact-Checker, Step 18 | Gameplan Detail 15 to 20, item 18 |

## Decisions only Quinn can make

None. The buy rows (ULN2803A, INA228 breakout, shunt, HX711, distribution block, Raspberry Pi) are in the release BOM.
