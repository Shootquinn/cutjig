# Step 12.5 close: buildability review and shopping list (The Manager, 2026-12-09)

## Verdict

READY. The shopping list goes to the shed on 2026-12-10. Every Done clause in the open (section 1) is met except the signature line on the test plan, which is clerical (Quinn item Q1).

## Done clause

| Clause | State | Evidence |
|---|---|---|
| Test plan signed | MET, clerical gap | `step12.5_test_plan.md`: 59 tests, red run 58 of 59 failed on stubs, 7 controls recorded. No signature line in the file. |
| Green on the integrated deliverable | MET | `python research/quinn/cr_scratch/step12.5_check.py`: `TOTAL: 0 failed, 59 passed, 59 tests` |
| Every control fires | MET | `--selftest`: `FIXTURE: 0 failed, 59 passed`; K1 to K7 fire on C9, M2, O2, C10, P1, P4, A1 |
| Designer gate PASS or PASS WITH FIXES, fixes landed | MET | `step12.5_designer_gate.md` PASS WITH FIXES, D1 to D9 and d1 to d5 found in the shopping list (page breaks 5, Found/Size/Where lines, status capitals, "same as" lines for the doubles, screw totals line 186, wire-pair note line 238, motor readings register, pinion bar line, dowel count ASSUMED, units and walk order line 3). Visual gate NOT RUN. |
| Shopping list committed | MET | `research/quinn/shopping_list_2026-12-10.md` in d5a0b16 |
| Sean's findings at the top of his gameplan | MET | second note block, 853188e: all 16 Sean-owned findings (F2, F3, F4, F5, F6, F8, F9, F10, F15, F16, F17, F18, F19, F20, F21, F29) plus Designer d2 (30-6060 is 60 x 60) |
| Manager close | MET | this file |

d5 against P6: the Designer cut "12.1" from the shopping lines; P6 keys on find-list names, seven of which carried "12.1". The orchestrator renamed the seven top-end items in `step12.5_engineer_findlist.md` and `step12.5_buildability.md`; the checker stayed 59/59. Residue: line 44 item name "Race insert ring stock, hardened steel (12.1)" (find list line 29, buildability line 33), lines 46 and 179 cite "step12.1" in the `sub:` text, line 92 cites `print_list.md` (D8).

## Test plan against DN 30 finding (2)

One plan for the deliverable, 59 tests against the ceiling of 70. It earned its tests on coverage: C1 to C12, A1, A2, P6 and G1 tie every release row, every ASSUMED purchase row and the six top-end parts to a shopping line, a count no reader checks by hand across 106 release rows and 61 operations. Its Required shape was the column contract for the three Wave 1 files and the integration. X1 passes on a stub, so it did not earn its place at the red run.

The checker cannot see reader defects: all 9 Designer majors (doubles, ambiguous quantities, cross-file citations, contradictions with the gap list) passed 59/59. The Designer gate is the test for those.

Common cause, two instances: the plan keys on release names (Problem 3). That key forced one shopping line per duplicate release row (D4 doubles, patched with "same as" lines) and collided with d5 (names carrying "12.1"). Rule for the next reader-facing deliverable: the checker keys on release row ids or line numbers, and the shopping list carries reader names.

## Open items by owner

### Quinn

| No | Item |
|---|---|
| Q1 | Add the Software Engineer's signature line to `step12.5_test_plan.md`. |
| Q2 | Cut the residual "12.1" and file citations from shopping list lines 44, 46, 92, 179 with the matching find-list renames; re-run the checker. Not blocking for the shed trip. |
| Q3 | F7: drill_ring D6.6 support-box holes with no support box and no fastener row. |
| Q4 | F11, F22: no step turns 12.1 values into a shop release (bevels, pinions, race inserts, back cap, sun shaft, rod); bevel thickness, pinion bar section, insert ring section, dowel length, PSRU ring count undefined. Needs a step (human gate item H2). |
| Q5 | F12, F24: back cap and PSRU prints (about 66 h, DERIVED) sit outside the 297.1 of 300 h print budget. |
| Q6 | F23: gear cutting (m 3.5), insert hardening, back cap lathe work FLAG. |
| Q7 | F25: barrels and iris head (R14) unscheduled. |
| Q8 | F27: `pinion.motor_length` 76 has no source and no outboard clearance on record. |
| Q9 | F28: iris torque demand has no source; the 0.40 N m floor sets the spider hold. |

### Sean (delivered, 853188e)

F2, F3, F4, F5, F6, F8, F9, F10, F15, F16, F17, F18, F19, F20, F21, F29, d2. F15 (12.7 or 19.05 plate for the 12 and 20 rings) needs his word before ring plate is bought. All fold into his Step 8.75 release repair.

### Human

| No | Item |
|---|---|
| H-1 | F1: state the tools on hand; every Tool on hand cell is UNKNOWN. |
| H-2 | F13: count the NEMA 17s; 3 lift plus 3 iris uses all 6. |
| H-3 | F14: identify the printer (290 x 290 bed, z 300, hardened nozzle for CF-PC). |
| H-4 | F26, F30: weigh each motor found, read D1's label into the motor readings table. |

## Items for the human at the inter-step gate

1. Shopping list ready for 2026-12-10. Print it and look at it before the trip: the Designer gate was text-only (visual gate NOT RUN).
2. In the shed: tools on hand (F1), NEMA 17 count (F13), printer model (F14), weigh motors and read labels (F26, F30). Write them on the list; they close four findings.
3. Open a step for the 12.1 top-end shop release (F22), including print budget (F24) and gear cutting and hardening routes (F23)? It is Quinn's; it opens on your word.
4. Barrels and iris head (F25) belong to the other developer under R14 and nobody schedules them. Your call who.
5. Ring plate: do not buy 12.7 or 19.05 plate for the 12 and 20 rings until Sean rules (F15).
