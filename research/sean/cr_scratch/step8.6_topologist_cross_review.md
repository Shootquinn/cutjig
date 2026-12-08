# Step 8.6 Topologist cross-review: interference, sidedness, solid validity, W4 (2026-12-08)

**Verdict: FIX.** The package has 6 real clashes, 2 weld-access defects and 3 print-orientation defects, and the suite misses 9 pairs. Every fix is a local edit to one module. None touches a Quinn-fixed item or the 12.4 layout. W4 on column a/b is a test defect; the oriented-box form of the check is in section 4.

Tags: MEASURED (read from a solid or a probe), DERIVED (computed here), DECLARED (standard or catalogue), ASSUMED (working value).

Scripts and raw output are in `D:/Unleashed Robotics/_scratch/cutjig/open4/t86/`. All of them are read-only on the repo and run under freecadcmd 1.1.4:
- `interf.py` → `interf.json`: every pair, five poses.
- `sided.py`, `sided2.py`, `hand.py`, `wn.py` → `sided.json`, `sided2.json`, `hand.json`: sidedness.
- `weld.py` → `weld.json`: fillet-bead proxies.
- `interf_common.py`: the shared loader.

## Corrections to the brief

1. **W4 does not fail on every gusset group of columns a and b.** It fails on two of the four: column_a gusset r and column_b gusset l, at 4 holes against 2 (MEASURED, world-box count). Column_a gusset l and column_b gusset r pass. On those two the rotated world box does not reach the far wall.
2. **"Quinn's fixed solids" covers 91 of Quinn's 200 ids.** 85 Quinn ids are envelopes that a built part replaces, or items deleted by ruling. The list is in `interf.json` key `superseded`:
   - suite layout envelopes (`frame_upper_x`, `rail_x`, `ring`, `screw_x`, `guide_x`, `liftmotor_x` and pilot/shaft, and so on);
   - `nut_housing_x` (M-3);
   - `stop_sleeve_x` (8.6 correction 3);
   - `park_pin*` (Design Note 55);
   - `collet`.

   The 31 same-name shadows are also out. Four more Quinn ids show up as overlaps and are superseded too, though the suite does not list them:
   - `receiver`, `receiver_shoulder` and `collar`: Step 7 placeholders, Quinn clash report G2 to G9 and G3;
   - `core_seat`: Quinn G10, "one body twice" with the collet ledge.
3. **`frame_upper.top_tie_z` source text is stale.** It says the tie underside is "2035.40 z_S". The built tie ring bottom and the column top are at z_S 2056.45 (MEASURED), which is 1975.40 + 81.05. `jig.hook_height_min` already uses 2056.45. This is a record fix only.
4. **The suite names the link hole "M8 tapped blind".** It is built through the 12 plate with an insert from the underside (8.6 report, `link.ring_hole_drill`). The test name is wrong; the geometry is correct.

## 1 Pairwise interference and gap (whole 8.5 + 8.6 build plus Quinn's kept solids, five poses)

**Method.** The set is 83 built instances, plus 91 Quinn solids from `jig3d_start.step`.
- Moving parts are offset per pose: built `moves`, at load +125, capture_end -500, park +125 and top_stop +130 (MEASURED); Quinn solids by their `solids_<pose>.json` offset.
- Every pair whose boxes come within 10 was tested by `common()` volume and `distToShape`.
- Collet against collet and Quinn against Quinn are skipped.

Result: 84 pairs over 0.1 mm3 and 219 pairs under g_min 10 (MEASURED). Classification follows.

### 1.1 Real clashes

| # | Pair | Volume or gap (MEASURED) | Poses | Evidence | Fix (simplest) |
|---|---|---|---|---|---|
| R1 | top_guide_x tab \| Quinn `home_switch_x` | 604.2 mm3 each, x3 | all | The tab is at abs(t) 37 to 40, z_S 1901.55 to 1914.55 (lift_stack.py line 118). The switch envelope is t -43.01 to -33.31, z_S 1901.5 to 1914.5 (column frame, MEASURED). The tab runs through the middle of the switch. | Put the 3-thick tab against one switch face, so the tab lies outside abs(t) 33.3 to 43.0. Abs(t) 43.0 to 46.0 keeps the 2 x M2.5 on the switch side. |
| R2 | roller_carrier \| Quinn `roller_stud_c` | 1704.3 mm3 | all | 1704.3 = pi (9.5² - 6²) x 10 (DERIVED). Quinn's stud is D19 through the carrier's 10 thickness, and the carrier hole is D12. This is the open R2-17f collar. a and b have no Quinn stud solid; they are the same by the 120-degree pattern. | R2-17f as written. Sean reads the INA KRE32 sheet. |
| R3 | descent_pad_x M6 heads \| drill_ring | 471.2 mm3 per head (6 heads) | capture_end | The pad holes are plain D6.6 through 12 (probe), and the post is tapped at the top. So the ISO 4762 M6 heads (dk 10, k 6, DECLARED) sit on the contact face at z_S 1244.39. The ring has no relief at r 207.7 (nearest ring hole 35.3 away, MEASURED). 471.2 = pi x 5² x 6: the whole head is inside the ring. The ring lands on the heads 6 above the designed stop. | Counterbore the pad D11 x 6.5 (5.5 left under the head), or use ISO 10642 countersunk M6. Pad thickness stays 12. |
| R4 | foot_gusset \| column foot fillet a4 | 1050.5 mm3 per side face (6 gussets) | all | Bead proxy: leg a x sqrt2 = 5.66 (DERIVED) on the tube-to-plate corner. The gusset web lies against the tube side wall (abs(t) 30) and the plate top with a square inner corner, so the whole side-face bead is inside the gusset. | Chamfer 6 x 45 along the gusset's inner corner (printed part, no cost). |
| R5 | top_guide_x M8 column through-bolts: bore blind in solid | head proxy 629.6 / 666.1 mm3 in the block, plus 104 / 130 in Quinn `guide_bearing_x` | all | Line along s at t +-15, z_S 1929.55 +-6.5: material is continuous from s 190.3 to 260. On the bolt axis the D9 bore runs only s 225 to 260 (MEASURED, `sided2.json`). The bolt has no exit and the head has no seat or access. The access ray from s 225 inboard hits top_guide at 0.0 (MEASURED). A "through-bolt, nuts outside" cannot be assembled. | Tap the bracket M8 (6.8 drill, about 33 engagement available) and put the heads outside on the column outer wall. The outer-face access ray is clear for 100 at every pose (MEASURED). Keep the 14 crush sleeve from 8.6 issue 2. |
| R6 | top_bracket_x M4 heads \| jackscrew_x | 9.10 < g_min 10 (DERIVED) | every pose (the bracket runs the whole screw) | Washer plate 3 flush in the flange slot at s 222; ISO 4762 head k 4 reaches s 218; head edge at t 9.5. That gives hypot(13, 9.5) - 7 = 9.10. `guide.block_bolt_cbore` (D8 x 4.5, DERIVED, Step 8.3) is read by no build and no test (grep). Heads are not modelled, so W2 is green. | DIN 7984 low-head M4 (k 2.8, DECLARED) on the same plate: head to s 219.2 gives hypot(14.2, 9.5) - 7 = **10.08** (DERIVED). No geometry change. Restate `guide.block_bolt_cbore` to match. |

### 1.2 Intended contacts (no action)

**Built to built.** Each of these is a bolted face or a seat at 0.00 (MEASURED):
- column to rails, seat, cleat, top guide, tie ring and star members;
- anchor block to cover, sleeve and carrier;
- brackets to stabilizer and carriage;
- pad to arm;
- star, wedge, pad and stand joints;
- collets to stand.

Designed stops:
- pad to ring at capture_end, 0.00;
- Quinn nut to the top-guide boss at top_stop, 0.00.

Declared:
- collet / holder W12 clamp, 17093 to 17147 mm3 inside the W12 bounds;
- wingnut / washer R2-18b press pads, 1.31 mm3.

**Quinn solids drawn without bores.** The overlap equals the journal cylinder exactly (DERIVED):

| Pair | Volume (mm3) | Formula |
|---|---|---|
| jackscrew / anchor_bearing | 1256.6 | pi 5² x 16 |
| jackscrew / guide_bearing | 628.3 | pi 5² x 8 |
| jackscrew / anchor_locknut | 471.2 | pi 5² x 6 |
| jackscrew / coupling | 452.4 | pi 4² x 9 |
| jackscrew / Quinn nut_x | 4618.1 | pi 7² x 30 |
| liftmotor shaft / coupling | 196.3 | pi 2.5² x 10 |

**Bought blocks drawn solid over the rail.** Rail / carriage is 9534.7 mm3 per block, 19069.3 on the two-block stab carriage.

**Not a part.** liftmotor / motor_keepout is 84261.6 mm3. The prism starts at the motor face, and W11 excludes the motor.

**Hung from the stabilizer underside.** stabilizer_ring touches Quinn camera and carrier_screw_c at 0.00. carrier_screw_c at (s 104, t -23) is the roller-carrier shoulder-screw head from below, which agrees with section 2. The camera hanging from the stabilizer is Quinn S6; no suite row states it (see M9).

### 1.3 Modeling artifacts (no design action; probe and suite bookkeeping)

1. **drill_ring \| Quinn nut_x: 10236.1 mm3.** 10236 = pi (20.7² - 12.5²) x 12, so Quinn's nut is a D41.4 to 42 plain cylinder x 30 drawn through the D25 pass hole.
   - Under M-3 the real nut is a flange under the plate with a body through D25.
   - Sidedness condition: nut body OD ≤ 24.0, which leaves 0.5 radial float.
   - No nut part number is on file, so this is unverified. It goes with the batch 7/8 nut answer.
2. **Collets 090 to 097.5 \| Quinn core_750: 2337 to 103393 mm3** at load, start and capture_end. One core size (D100) is drawn against seven collet sizes. collet_100p0, 102p5 and 105p0 overlap 0.0. This is family bookkeeping.
3. **Collets \| core_seat 2241.6 (105: 1510.1); holder \| collar 48742; stand, wedges, members \| receiver and receiver_shoulder.** All are Step 7 or S4 placeholders superseded by the 8.5 stand (correction 2).
4. **column and loadcell_seat \| Quinn loadcell_clamp_x and clamp_low_x: 532.5 and 1687.0 mm3.** Quinn's S2 clamp straps wrap the tube at the two seat-bolt heights. The built seat replaces them with 2 x M8. They are superseded; Quinn or Sean confirms the retirement.

### 1.4 Gaps under g_min 10 that are not designed contacts (MEASURED, worst pose)

| Pair | Gap | Relative motion | Disposition |
|---|---|---|---|
| drill_ring \| jackscrew_x | 5.50 | yes, full stroke | D25 pass hole on D14 (by design). Not in any suite list (M1). |
| drill_ring \| top_guide_x | 9.00 | top_stop only | Stop-adjacent. At top_stop the nut gap is 0.00 and the ring gap is 9.00 > 0, so the nut lands first: the sign is correct. Keep as built and test it as an ordered pair (M2). Under the current nut this answers the 8.6 open item. |
| drill_ring M5 heads + washer plate (k 5 + 3) \| top_guide / home_switch | 7.80 / 7.30 | top_stop | Unmodelled hardware at the stop (M8). Static at the stop, with no further travel. Accept, or use a low head. |
| column \| Quinn carriage / stab_carriage | 4.30 | yes | HGR15/HGH15CA catalogue H1 (DECLARED). Declare it. |
| jackscrew \| anchor_cover, liftmotor, top_guide | 1.00, 1.00, 2.00 | rotation only | Running fits, intended. |
| liftmotor \| loadcell_carrier | 6.28 | none | Fit-up, as in the 8.6 report. |
| column \| Quinn loadcell_x | 2.00 | none | Cell end to the tube wall. Static; cell deflection under N5 is well under 2 (ASSUMED). |
| roller_carrier \| Quinn drill_tube / sleeve | 5.80 / 8.98 | none (same group) | Static within the moving group. |

### 1.5 Pairs the suite's clearance list misses

The W2 `clear` lists plus W11 and W12 do not hold these:
- **M1** drill_ring \| jackscrew_x: running clearance, lower bound > 0.5 float.
- **M2** drill_ring \| top_guide_x: ordered stop check, ring gap > 0 when the nut gap is 0.
- **M3** drill_ring \| Quinn nut_x: nut body ≤ D24 through D25.
- **M4** top_guide_x \| Quinn home_switch_x (R1).
- **M5** roller_carrier_x \| roller stud collar (R2).
- **M6** descent_pad heads \| drill_ring (R3).
- **M7** top_bracket M4 heads \| jackscrew_x (R6).
- **M8** fastener heads in general: no head is modelled, so W2 cannot see R3, R5, R6 or the M5 heads at the stop. Add head proxies (dk, k from the standard) to the probe for every hole spec with a `mate`.
- **M9** stabilizer_ring \| Quinn camera: undeclared contact (mount statement).

The weld-bead check (R4) belongs with M8.

## 2 Sidedness (sign checks)

**Passes (MEASURED, `sided.json` and probe holes in the column frame):**

| Check | Sign test | Result |
|---|---|---|
| Rail counterbore opens toward the carriage, 6 runs | (s_cbore - s_thru)(s_carriage - s_thru) > 0: (247.65 - 255.15)(243.85 - 255.15) = +84.8 | pass x6 |
| Rail M4 taps in the rail-side wall, 3 columns | s_tap 262.0 inside the inboard wall s 260 to 264 | pass x3 |
| Near-wall D14.2 (sleeve) holes on the mating part's side | t_hole x t_mate > 0: seat 28.0 x 42.3 (a), -28.0 x -42.3 (b, c); arm 28.0 x 84.99 (a, c), -28.0 x -84.99 (b) | pass x12 |
| Blind tapped holes open on the mating face | anchor M3 (D2.5) span z_S 1124 to 1131.99 opens down to the motor standoffs; anchor M4 (D3.3) 1137 to 1147 opens up to the cover; post M6 (D5.0) 1220.39 to 1232.39 opens up to the pad; anchor side M4 at t +14.5 on the carrier side (SIDE_CARRIER) | pass |
| Insert bores on the mating face | top-bracket D6.4 through the 8 pad, top face z_S 1744.39 = ring underside; bottom-bracket D6.4 top face 982.39 = stabilizer underside | pass |
| Home-switch tab and M2.5 on the switch side | tab t sign -1 = Quinn switch t -38.1 sign (a, b, c) | pass on side (location clashes, R1) |
| Roller-carrier shoulder screws from below | Quinn carrier_screw_c head z_S 977.9 to 982.4 under the stabilizer at (104, -23), coaxial with stabilizer D5 and carrier D3.3 | pass |
| Threads right-handed | ridge start z climbs with +theta at r 85.2 / 85.6: stand 215.572 → 215.795 (+10°) → 217.572 (+90°); wingnut 235.278 → 235.500 → 237.278. dz per 10° = 0.222 = +P/36 at P 8 (DERIVED) | right-hand, both; engaged z_S 230.1 to 261.5 at start |
| Access, foot plate M8 (24) and gusset-flange M8 heads (12) | ray +z, 100: clear | pass |
| Access, gusset-flange nuts under the plate | ray -z: 55.2 to the plywood | pass |
| Access, cleat M8 both faces; top-guide outer face | ray +-t / +s, 100: clear at every pose | pass |
| Access, bottom-bracket M4 through the D10 driver holes | ray -s: clear ≥ 105.98 at every pose | pass |
| Access, ring M5, stabilizer M5, carrier M6, seat shelf M6, anchor cover M4 | ray: clear 100, except the cover at 77.4 (Quinn nut) | pass |
| Access, carrier M4 to the anchor (a, b) | ray +t: descent arm at 33.46 / 47.11 | pass for a hex key short leg; tight |

**Fails:**
- **S1 = R3.** The pad head is on the contact face.
- **S2 = R5.** The top-guide bolt has no head side.
- **S3 = R6.** The top-bracket head is on the screw side inside g_min.
- **S4, print orientation of top_bracket and bottom_bracket (all 6).** Both rows of `*.print_orientation` are DECLARED "flange face on the bed". After `PRINT_PLACEMENT`, the bed faces have column-frame normal (-1, 0, 0):
  - top_bracket: s 190 pad and bar ends, 2 x 422 + 2 x 197.6 mm2;
  - bottom_bracket: s 125 outer wall, 23565 mm2.

  The flange face (s 232, normal +s, 6706 / 13142 mm2) is the **top** face (MEASURED). `print_rot` applies Ry(-90), which gives z' = +s. It should be Ry(+90), which gives z' = -s and puts s 232 on the bed. The bbox is the same either way, so W5 cannot see it.
- **S5, foot_gusset print orientation (all 6).** DECLARED "web face on the bed". The bed face is the abs(t) 80 flange-edge strip (1300 mm2). The web face at abs(t) 30 (9736.5 mm2) is on top (MEASURED). The web prints 42 in the air over a 10-wide strip. In `print_rot_gusset`, Rx(-sg 90) should be Rx(+sg 90).
- **S6, wingnut.** The internal thread ridge (BSpline helicoid) hangs 4.19 below the skirt bed face: z_S 225.95 against 230.139 (MEASURED). The declared "skirt bottom on the bed" is not the lowest face. Trim the ridge to z ≥ the skirt plane (common with the body envelope) before export.

**Weld callouts on accessible faces:**
- **S7, tie ring stub outer face.** The stub's outer face is 1.60 (at abs(t) 30) to 3.00 (at t 0) from the outer web inner face at r 323 (DERIVED: 323 - hypot(320, 30)). An a3 fillet (leg 4.24) does not fit, and no torch reaches it.
- **S8, tie ring sequence.** `frame_upper.weld_sequence` reads "stubs to both flanges, top flange last". Once the top flange is placed, the stub-to-top-flange fillets and the inside web-to-top-flange fillets are inside a closed box; their access is gone.
- **Simplest fix for S7 and S8:**
  - fillet the stubs on three faces (inboard and the two sides) to the bottom flange before closing;
  - join the top flange to each stub by 2 laser-cut slots (plug or slot welds from outside);
  - weld the webs to the top flange from outside only.
- Column foot a4 and column top a4: the beads are clear except at the gussets (R4). Top bead to the tie ring is 0.00, which is the joint itself.

## 3 Solid validity (MEASURED, `interf.json` key `valid`)

- All 83 built instances are `isValid`, one solid, one shell, closed, with volume > 0. Positive volume means outward orientation.
- 8.6 parts: `BOPCheck` clean on every instance.
- **15 8.5 instances report `BOPAlgo_InvalidCurveOnSurface`** (5 edges / faces each): collets x7, node wedges x4, star_member_a/b, stand_receiver and wingnut. Quinn's Step 7 `receiver` reports the same.
  - No SelfIntersect, no free edges, no open shell.
  - It is pcurve tolerance after STEP re-import, a modeling artifact. The solids boolean correctly in every pair above.
  - Run `ShapeFix_Shape` (or `fix(1e-4, ...)`) at export if CAM import complains.

## 4 W4 column a/b hole groups: test defect, holes correctly placed

Ruling: **test defect.** No hole is misplaced. In the column frame (MEASURED, all three columns identical):
- Tube-wall D8.5 holes at (s 290, t +-28, z_S 121.05 / 161.05), axis +-t.
- Gusset D8.5 holes at (290, +-34, same z), axis +-t, coaxial.
- Gusset-flange holes (375, +-60) and (300, +-65) over plate D9.0 at the same points.

`zone_filter` takes Quinn's world AABB of the gusset (grow 5). On columns a (150°) and b (30°) that box spans the tube diagonal. For a-r and b-l it takes the far-wall bore of the same through-bolt: 4 holes against 2 (MEASURED). Column c is axis-aligned and passes.

**Oriented-box form.** Use Quinn's `col_box` (s, t in the column frame) and the bbox z. With it, all six groups count 2 (MEASURED):

```python
def zone_filter(holes, qsolid, grow=ZONE_GROW, axes="xyz"):
    """Holes whose centre lies in the Quinn solid's box grown by `grow`, tested in the solid's own column frame when it has one."""
    cb, bb = qsolid.get("col_box"), qsolid["bbox"]
    if not cb:                                           # axis-aligned solids: world box as before
        ks = ["xyz".index(a) for a in axes]
        return [h for h in holes if all(bb[k] - grow <= h["c"][k] <= bb[k + 3] + grow for k in ks)]
    th = math.radians(cb["theta"])
    s0, s1 = sorted(cb["s"]); t0, t1 = sorted(cb["t"])
    out = []
    for h in holes:
        x, y, z = h["c"]
        s, t = x * math.cos(th) + y * math.sin(th), -x * math.sin(th) + y * math.cos(th)   # rotate by -theta
        ok = s0 - grow <= s <= s1 + grow and t0 - grow <= t <= t1 + grow
        if "z" in axes:
            ok = ok and bb[2] - grow <= z <= bb[5] + grow
        if ok:
            out.append(h)
    return out
```

W4 passes `q[zone]` (the solid) where it now passes `q[zone]["bbox"]`. Add a control: a planted far-wall bore at t -28 under a gusset at t +30..+80 on theta 150 must be dropped. One extra sign check makes the group unambiguous: sign(t_hole) = sign(t_mid of col_box).

## 5 Carried items

- **Design Note 61 (e), Step 7 keys re-derived under D5 B and not written** (holder.length, thread.*, receiver.*).
  - The built 8.5 solids come from `step8lib.derived()` (r_maj 86.43, r_min 83.93, DERIVED). `params.thread.major` / 2 is 74.79. A reader of params gets a thread 11.6 smaller in radius than the one built.
  - Topologically the built pair is consistent: right-hand, 0.106 gap, no overlap. The record is not.
  - Write the keys with the Step 7 pins re-pinned in the same change.
- **Drill ring top 9.0 under the stop boss at top_stop:** keep as built. Section 1.4 and M2 cover it.

## 6 Findings (numbered)

1. R1 top-guide tab through the home switch, 604.2 mm3 x3. Fix the tab location.
2. R2 roller stud collar through the carrier, 1704.3 mm3 (R2-17f, open).
3. R3 descent-pad M6 heads inside the ring at capture_end, 471.2 mm3 per head. Counterbore the pad.
4. R4 foot gusset square corner over the a4 foot fillet, 1050.5 mm3 per face. Chamfer 6 x 45.
5. R5 top-guide M8 bore blind in solid; the through-bolt cannot be assembled. Tap the bracket M8, heads outside.
6. R6 top-bracket M4 heads 9.10 from the screw. Use DIN 7984 low heads (10.08); restate `guide.block_bolt_cbore`.
7. S4 bracket print placement inverted (flange on top). Ry(+90).
8. S5 gusset print placement inverted (web on top). Rx(+sg 90).
9. S6 wingnut thread ridge 4.19 below the bed face. Trim.
10. S7 / S8 tie-ring stub and top-flange welds inaccessible. Slot welds; three-face stub fillets.
11. W4 test defect. Oriented-box `zone_filter` (section 4).
12. Suite misses M1 to M9. Add head proxies and the ordered stop pair.
13. Record fixes: `frame_upper.top_tie_z` source text 2035.40 → 2056.45 z_S; link-hole test name.
14. Validity: all 83 valid; 15 8.5 solids carry pcurve-tolerance BOP warnings (artifact).

Rejected alternatives:
- R5: a counterbored head pocket inboard. It cuts the bearing seat wall and needs a 60-long driver path through the block.
- R6: a deeper 7 pocket. It leaves 3 of the 10 flange.
- S7: deleting the stubs. That changes the tie-ring load path (8.6 rating basis).

## 7 Gameplan lines to change

1.
```
Old: | 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 409.44 N per screw; controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` | as 8.5 | as 8.5 | Not started |
New: | 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 409.44 N per screw; controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` | as 8.5 | as 8.5 | Exploratory pass built; Topologist cross-review FIX (step8.6_topologist_cross_review.md): R1 switch tab, R3 pad heads, R4 gusset weld corner, R5 top-guide bolt, R6 M4 heads 9.10, S4/S5 print placement inverted, S6 wingnut ridge, S7/S8 tie-ring welds, W4 test defect (oriented box), suite pairs M1 to M9; R2 = R2-17f open |
```
