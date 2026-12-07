## Corrections to the brief

1. `research/sean/cr_scratch/step84_work_order.md` does not exist (MEASURED). The 31 part rows are section 1.2 of `step8.4_engineer_work_order.md`. `PARTS` in the suite holds 30 rows. The carrier is row 13 and has no solid (MEASURED).
2. Counts confirmed: 182 collected, 169 red, 13 green (MEASURED, Engineer run2.txt; my sample run below matches the same messages).

## Verdict: RETURN

The architecture is right: one part table, 12 test functions and shared predicates, each with a control. It meets the simplicity gate. Three tests go red on a correct part (FIX 1 to 3). Two contract gaps let a probe make W1 and W11 pass or fail regardless of the geometry (FIX 4, 5). One check compares a value with itself (FIX 6). Thirty-one ids exist only to report missing params keys (FIX 7). The rework is about 60 lines of the suite and a few rows of the report. No part geometry depends on it.

## 1 Defect value per test

| Test | Real defect caught | Finding |
|---|---|---|
| W0 (30) | invalid or multi-solid export | Keep as the build gate. Fold W6b into it (FIX 7) |
| W1 (29) | placement against params and layout | Real only if the probe measures each datum from the solid. The contract does not say so (FIX 5). `block_count` repeats the W4 four-hole count: cut. `lamp_hole` has no key and no geometric measure: cut (lamp hardware is G-6, 8.7). `collar_top_z_A` is the one z_A datum in a z_S probe: convert |
| W2 (16) | g_min 10 to Quinn's fixed solids and neighbours, all five poses | Real. Pairs are ambiguous where a built id equals a Quinn id (FIX 4) |
| W3 (25) | built part inside Quinn's 12.4 envelope | Real |
| W4 (16) | hole count, pitch, radius, plan points, coaxial with the mating part | Real, but hole groups are selected by diameter alone, so column-0 to column-3 fail on a correct column (FIX 1) |
| W5 (9) | 300 print volume | Volume check is real. The orientation-string compare is a tautology (FIX 6) |
| W6a (1) | W rollup against 63.668 kg | Real. `link_rod` (built at 8.6, in W at 0.737) is left out. The cut rod is shorter than the 791.5 record, so leaving it out is conservative. No fix |
| W6b (1) | none: checks that mass_kg > 0 is present | Ceremony as its own test. Merge into W0. Its red message names only the first part (star_member_c, MEASURED) |
| W7 (1), W8 (1) | banned words; motor frame DECLARED | Keep |
| W9 (7) | rating covers the params load at sf_min | column_foot has the wrong load quantity (FIX 3). No control (FIX 8) |
| W10 (31) | none per id: key present with status and source | Every geometric test already fails "ABSENT FEATURE" through `N()`. Collapse to one test (FIX 7) |
| W11 (3) | motor rear keep-out empty | Real. Fires on the coupling sleeve in its drawn position (FIX 2) |
| Z (2) | table ids resolve | `test_Z_quinn_printed_envelopes_fit_300` uses `min()` of the bbox sides, which passes almost any solid (FIX 9) |

## 2 Red on stubs (sample run, MEASURED)

Run: `pytest -p no:cacheprovider tests/test_step8_parts.py -k "<sample>"`, with D: venv, TMP/TEMP on D: and PYTHONDONTWRITEBYTECODE=1. Result: 49 failed, 13 passed. Logs: `D:/Unleashed Robotics/_scratch/cutjig/open4/s84/run_sample.txt`, `run_msgs.txt`.

- Every part-level red names the part and the missing artifact. Examples: "part column: MISSING module build_parts\frame_upper.py", "part collet: MISSING built STEP output\step8\collet.step", "motor_keepout_a (part liftmotor_a): MISSING probe ...".
- W6a reports the absent key `w.moving_mass` (not a part test; acceptable). W6b names only star_member_c (FIX 7).
- Green on a correct part, checked against synthetic probe data (script `D:/Unleashed Robotics/_scratch/cutjig/open4/s84/chk.py`):
  - **W4 column fails on a correct column.** The upper run (12) and lower run (13) both use `guide.rail_bolt_tap_drill`. With 25 correct holes of d 3.3: "25 holes of d 3.3 against 12" and "against 13". Coaxial check: 13 holes have "no coaxial mate hole" in rail_upper (MEASURED). The foot spec (d 9 = `foot.m8_hole`, count 8) also counts the gusset M8 holes and the load-cell far-wall holes (`loadcell.hole_far` 9.0, MEASURED). It fails on a correct column the same way (DERIVED).
  - **W11 fails on a correct build.** Quinn's `coupling_sleeve_a` runs z_S 1087.99 to 1123.99. `liftmotor_a` top is 1087.99 (MEASURED, solids_start.json). The sleeve sits on the keep-out top face, so its distance is 0, and `keepout_errors` requires > 0.
  - W0 goes green on any valid single solid. That is acceptable for a gate. The discriminators are W1 to W5 and W11, and W1 counts only after FIX 5.

## 3 Z/B controls (MEASURED)

All 11 controls and 2 Z tests pass: each good value passes and each planted bad value fires (envelope, clearance, placement eq/le/ge, hole pattern and coaxial, print, W rollup, banned word, rail hole count, keep-out and motor frame, stub gate). Gaps:
- No control for the W9 predicate. Its asserts are inline (FIX 8).
- No control for two hole groups that share a diameter. FIX 1 adds one.
- The W1 special case for the rail (the rules list is rebuilt inside the test) has no control. It is correct as written (upper/lower length by instance id), so no fix.

## 4 Change-list section 5 holds

Section 4 of the work order disposes T-001, T-004, T-006, T-018, T-029 to T-031, T-033, T-036 to T-042, T-044, T-045, T-047, T-049, T-050 and T-052 to T-055 as a test or a named write-back. Two gaps:
- **T-001 / R2-16g:** the test named for it (W9 column_foot) checks the wrong quantity (FIX 3).
- **T-032 is missing.** The change list says the strap clearance is "measured on the 12.4 parts by the 8.4 suite". The suite has no strap test. Quinn's solids have no strap or handle id (MEASURED, solids_park.json). A1e reads probe_poses, which retires at 8.5 (T-052). FIX 10.

## 5 Size

After FIX 7 and 8: 152 collected (DERIVED: 182 - 30 - 1 + 1), 138 red and 14 green on stubs (DERIVED). The upkeep is in the `PARTS` table and the probe contract. The number of test ids does not drive it. Two people can maintain this through 8.5 and 8.6. The risk is the probe: one JSON, about 80 instances, min_dist at five poses, and 88 keep-out ids per motor (DERIVED). FIX 4 and 5 put that risk in writing before the probe is written.

## 6 FIX items

1. **W4 hole groups by diameter alone.** Basis: section 2, column-0/1/3 red on a correct column. Edit: add an optional `zone` to each hole spec. A zone is a Quinn solid id template; its start-pose bbox grown by 2 mm filters the holes before the count, pitch and coaxial checks. Column zones: upper `"rail_{x}"`, lower `"rail_low_{x}"`, load-cell `"loadcell_seat_leg_{x}"`, foot `"foot_plate_{x}"`. When `points` is given, `pattern_errors` counts only holes within POS_TOL of a point. Add to `test_control_hole_pattern_and_coaxial_fire` two groups of d 3.3 in separate zones: each spec passes, and a hole moved into the wrong zone fires.
2. **W11 fires on the coupling sleeve.** Basis: section 2 (z 1087.99 contact, MEASURED). Edit: in `test_W11_...`, `ids = [i for i in ALL_INST if i not in (f"liftmotor_{x}", f"coupling_sleeve_{x}")] + ...`, with the comment "sleeve seats on the face plane above the zone; W3 holds its lower face to Quinn's 1087.99".
3. **W9 column_foot checks a force against a moment rating.** Basis: R2-16g is a foot moment; `icd.column_foot_moment` is in N m, value 100, ASSUMED placeholder (MEASURED params). Edit: `RATINGS_DUE["column_foot"] = ("icd.column_foot_moment", "8.6", "R2-16g, T-001")`. Rating entries become `{"load", "capacity", "unit", "basis"}`. Assert `unit` equals the params leaf unit. For column_foot, also assert that the leaf status is not ASSUMED (the 8.6 write-back of the one-pad moment).
4. **Built ids collide with Quinn ids.** Basis: 31 built instance ids equal Quinn solid ids (MEASURED: bottom_bracket_a/b/c, top_bracket_a/b/c, coupling_sleeve_a/b/c, foot_gusset_l/r_a/b/c, loadcell_seat_a/b/c, roller_carrier_a/b/c, liftmotor_a/b/c, descent_arm_b/c, stabilizer_ring, loadcell_box, holder, washer, wingnut). If the probe measures Quinn's `bottom_bracket_x`, W11 stays red after the 37.0 drop. Edit: add one docstring contract line, "min_dist keys found in ALL_INST name the built instance; the probe does not measure the Quinn solid of the same id (Quinn ids are read only by W3 through quinn())".
5. **W1 datums have no measurement definition.** Basis: the contract lists `datums {<name>: value}` with no source. A probe that copies params makes all 29 W1 tests green on any solid. Edit: add `DATUMS = {name: "how the probe measures it from the solid"}`, one line per datum name used in `place`. Extend `test_Z_layout_ids_...` to assert every place datum name is in DATUMS. Delete `block_count` (bottom_bracket) and `lamp_hole` (loadcell_box). Holder: rename `collar_top_z_A` to `collar_top_z`, with want `K("stop.height_z") - K("stop.g_stop") + D(p)`.
6. **W5 orientation compare is a tautology.** Basis: the module writes the params text and the probe returns it. Edit: delete the orientation assert in `print_errors` and its control line, and delete the K/N switch line in W5. Contract: `print_bbox` is the bbox of the solid after the module's exported `PRINT_PLACEMENT[<part id>]`. The `*.print_orientation` keys stay as shop text.
7. **Ceremony ids.** Basis: section 1. Edit: replace parametrized W10 with one `test_W10_new_keys_written_back` that lists every absent or sourceless key with its step. Delete W6b and add `mass_kg > 0` to `solid_errors` (message "part <id>/<inst>: no mass_kg"). Restate the counts in work order section 3 and gameplan lines 1 and 5: 152 collected, 138 red, 14 green.
8. **W9 has no control.** Basis: LLM-PLM 7.x Z/B rule; W9 is the only predicate without one. Edit: extract `rating_errors(rid, r, load, sf, unit)` and add `test_control_rating_fires`: good passes; capacity below sf x load fires; load below the params load fires; wrong unit fires.
9. **Printed-envelope invariant uses min.** Basis: `min(dx, dy, dz) <= 300` passes almost any solid. Edit: `max(...)`. All five Quinn envelopes pass (largest 295.7, bottom_bracket_a, MEASURED).
10. **T-032 not disposed.** Basis: section 4. Edit: add a work order section 4 row: "T-032 | strap clearance, 8.4 suite named | Named write-back: no strap solid in 12.4; A1e loses its measure when probe_poses retires at 8.5; Sean to rule at the 8.4 gate: measured at 8.7 assembly, or RETIRE with R2-16c."

Notes (no fix): the node-wedge hole pitch 50.0 is a literal in the table; give it a key when the wedge geometry is written at 8.5. Re-run the 663-id collect check after the rework.

## Gameplan lines to change

none (the Engineer's proposed lines 1 and 5 restate their counts after FIX 7)

## Re-check (2026-12-07, after the fix pass in work order section 6)

### Corrections to the brief

None. Counts confirmed: 171 collected, 152 failed, 19 passed (MEASURED, full file, D: venv, `-p no:cacheprovider`, 3.4 s; log `D:/Unleashed Robotics/_scratch/cutjig/open4/s84/recheck_run.txt`). Synthetic correct-part checks: `chk2.py` to `chk5.py`, same folder.

### SE FIX status

| FIX | Status | Evidence |
|---|---|---|
| 1 hole groups | **OPEN** (new defect below) | `zone_filter` and `hole_groups` work, and the control passes. On column c, a correct hole drops out of its zone. Column c faces are axis-aligned (bbox x -30 to 30, y -320 to -260, MEASURED). The contract puts a hole's centre at the bore midpoint, 2.0 inside the 4 mm wall (`frame_upper.member_wall` 4, MEASURED). ZONE_GROW is also 2.0, so the hole sits exactly on the zone edge, and float error in the Quinn bboxes puts it outside. Synthetic correct column c (exact positions): seat-leg group "0 holes of d 14.2 against 2", gusset-l group "0 holes of d 8.5 against 2". With 1e-6 mm noise, the upper-rail group and the cleat group also go to 0 (MEASURED, chk5.py). Columns a and b (azimuth 150 and 30 deg) have margin because their bboxes are rotated (MEASURED, chk3.py) |
| 2 keep-out sleeve | CLOSED | `keepout_ids` drops `liftmotor_x` and `coupling_sleeve_x`; `test_control_keepout_ids_exclude_the_seated_sleeve` green |
| 3 column_foot unit | CLOSED | reads `icd.column_foot_moment` (N m); unit checked; fails while ASSUMED (`RATING_NOT_ASSUMED`) |
| 4 id collision | CLOSED | docstring lines 21 to 22 |
| 5 datums | CLOSED, but one new datum is ceremony (OPEN 2) | `DATUMS` covers every place datum; Z test and control green; block_count, lamp_hole and collar_top_z_A removed |
| 6 orientation | CLOSED | `print_errors` checks volume only; PRINT_PLACEMENT is in the contract |
| 7 ceremony ids | CLOSED | W10 is one test (53 keys, "+52 more" in the message); W6b deleted; mass check is in `solid_errors` and has a control |
| 8 W9 control | CLOSED | `test_control_rating_fires` green (good, low capacity, low load, wrong unit, missing fields) |
| 9 min to max | CLOSED | line 806 |
| 10 T-032 | CLOSED | section 4 row; decision D6 |

### Designer-fix tests: green only on a correct part

| Added test | Finding |
|---|---|
| Stand pockets (W1 flange_thickness, pocket_floor; W4 stand_receiver 4 x 6.6, mate stand_node_pad) | Discriminating. Both datums are defined from the solid. The holes must match the count and be coaxial with the pad's tapped holes |
| Descent cleat joint (column 14.2 in the descent_arm zone; arm 9.0, mate column; W9 `descent_cleat_joint` on `descent.cleat_moment` N m) | Discriminating on columns a and b. On column c it has the OPEN 1 edge problem. The 14.2 groups (seat leg, z 970 to 1040; cleat, z 1115 to 1136) are 75 apart in z (MEASURED), so they do not mix |
| Ring holes (pass hole 25, nut flange 4.2, bracket clearance 5.5, support box; plan zones) | Discriminating. `nut_housing_a` lies inside `top_bracket_a` in plan (MEASURED), and the diameters keep the groups apart. The nut-flange PCD of 32 (r 16) falls inside the ±25 nut-housing zone (DERIVED, `ring.nut_screw_pcd` 32). The lobe and top-bracket zones do not overlap in plan (MEASURED). The support-box group reads absent until the D2 step (`nonempty`) |
| Gusset, stabilizer and top-guide holes | Discriminating, apart from the OPEN 1 edge problem on column c (gusset l and r, top guide). Residual: at the rotated columns, zones gusset_l and gusset_r reach the edges of each other's tube faces (6 of 27 face points at grow 5, MEASURED chk3g5.py). Bolts near the face centre group correctly. No fix |
| Weld straightness (W1 `rail_seat_straightness` le 0.283) | **Ceremony (OPEN 2).** A CAD seat face is a plane, so the measured flatness is 0 on any solid. Weld distortion exists only on the shop part. The 0.283 belongs on the 8.7 inspection record. `frame_upper.weld_sequence` and the fitted-after-welding rule stay as keys |

Controls: all 16 green, and each planted bad value fires (MEASURED).

### Final verdict: FIX

Two small edits. After them the suite can be signed without another review pass, provided the column-c check below passes. Counts stay at 171 / 152 / 19.

1. **ZONE_GROW sits on the hole-centre convention** (OPEN 1). Basis: above. A correct column c fails W4 column-2, -4, -5, -6 and -7 (DERIVED from chk5.py and the zone table).

Old:
```
ZONE_GROW = 2.0    # mm, hole zone = Quinn start-pose bbox grown by this
```
New:
```
ZONE_GROW = 5.0    # mm, hole zone = Quinn start-pose bbox grown by this: bore midpoint sits half the 4 mm tube wall inside the mating face, plus 3 (column c faces are axis-aligned)
```
Add to `test_control_hole_groups_by_zone_share_a_diameter`:
```
    q = quinn("start")
    assert zone_filter([{"d": 14.2, "c": [-28.0 - 1e-6, -276.0, 1005.0]}], q["loadcell_seat_leg_c"]["bbox"])  # column c mid-wall hole stays in its zone
```
A 5.0 grow keeps the groups apart. Upper and lower rail runs are 205 apart in z; the seat leg and the cleat are 75 apart; gusset l and r on column c are at x -28 and +28 (DERIVED from the MEASURED bboxes).

2. **Weld straightness datum measures nothing in CAD** (OPEN 2). Basis: above.

Old (column `place`):
```
                ("rail_seat_straightness", lambda p: N("guide.rail_seat_straightness", p), 0.0, "le")],
```
New:
```
                ],
```
Delete the `"rail_seat_straightness"` entry from `DATUMS`. `guide.rail_seat_straightness` stays in NEW_KEYS (W10). Add to work order section 6.2 row 14: "rail seat straightness 0.283 is an 8.7 inspection value on the welded column (dial along each run before the rails are fitted); not a CAD datum".

## Gameplan lines to change

none (the Engineer's section 6.6 lines stand; counts unchanged by these two edits)
