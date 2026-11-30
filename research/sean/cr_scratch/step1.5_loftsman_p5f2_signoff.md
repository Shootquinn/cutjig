## Corrections to the brief

None.

Run (TMP and TEMP on D:; log D:\Unleashed Robotics\_scratch\cutjig\open15\p5gl\s68.log): `--controls --only "S6-8-*" --jobs 12` on the live tree. Z 2/2 clean, B 5/5 fired with planted counts, 24.1 s (MEASURED). Partial file controls_results_partial_20261130T130333Z_4148_3d3d73.json.

## 1 Findings

| Finding | Status | Evidence |
|---|---|---|
| NOTE 2, S6-8 torque basis | **CLOSED** | s6_spec l.2478, premise clause (3): "delta_rot is taken at the 10 N m core holding torque (NEMA 23 driver cap, handoff H11) ... at Quinn's 20.1 N m running torque the torque term reads 0.1435 and the rule sum 0.407, report only, not gated". |

Checks on the clause text:
- Basis source: handoff H11 reads the NEMA 23 driver cap holding the drill to 10 N m at the core (DECLARED). It agrees with `loads.torque_target` 10 (overlay l.20) and the s6_drill_torque note (s6_spec l.127).
- The rule text (l.2477) names delta_rot(10 N m). Clause (3) states the same basis. Rule and premise agree.
- Arithmetic (DERIVED): the torque term is linear in T. 0.0714 x 20.1 / 10 = 0.1435. Lateral 0.263 + 0.1435 = 0.4065, which reads 0.407. These match my P5 table.
- The gated value is unchanged. S6-8-Z still reads lateral 0.263 at 5.12e8. Z2 still reads 0.300 at 2.47e8 (MEASURED, s68.log).

## 2 Signatures

- **S6-8 premise clause (3), torque basis: SIGNED.**

New findings from the fix pass: none.

## Gameplan lines to change

none
