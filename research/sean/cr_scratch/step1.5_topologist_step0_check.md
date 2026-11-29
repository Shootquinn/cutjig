# Step 1.5 step 0, The Topologist: K4 (n) to (p), R8, S6 tick admission

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0t\` (`t_o.py`, `t_o4.py` render agreement of (o); `t_o5b.py` and `clipbox.png` the Axes clip box case; `t_n1.py` (n1) on S1 side views; `t_s4.py` artists past the Axes limits). TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process. Nothing written to C:. No edit to docs/sketches/.

Signatures: premise lint FIX (TP1.5-1); n1 FIX (TP1.5-4); n2 SIGNED; n3 SIGNED; o FIX (TP1.5-2, TP1.5-3); p SIGNED (its end read under TP1.5-1); R8 FIX (TP1.5-5). FIX count 5.

## Corrections to the brief

1. **A hatch over a leader does not hide it.** On the planted plan figure, a '//' hatch at zorder 200 over the leader leaves 0.96 of the leader's 1 px samples red in the saved pixels (168 samples, MEASURED). Clause (o) as worded counts a hatch as hiding. That is a legibility rule, not an occlusion rule. The clause keeps the wording; NOTE TP1.5-8 sends it to The Designer.
2. **The "1.4 section tick admission" is the slits form.** `slit_issues` admits slit lines plus a wall tick. The gear tick admission, `ticks_admission_issue`, admits `<row>:ticks` in plan_xy only. Neither admits a bevel or pinion tooth tick in a side or section view (code read, DECLARED). Section 3 has the rule S6 needs.
3. **The S6 view is not ruled.** The Designer's P1 proposes section_yz x = 0 with three Axes (gameplan Progress Log 1.5 (a)). The view and plane sit at STOP S6-A item 1 (gameplan detail 1.5 Shows). Section 3 covers both views.
4. **(n1) was dry-run on section views only.** On S1 r10, the side_xz drawing of record, one leader crosses x = 0 at each of the four poses: `screw_a`, x -124.6 to 371.7 (MEASURED, `t_n1.py`). Finding TP1.5-4 covers it.

## 1 K4 clauses (n1), (n2), (n3), (o), (p) and the premise

Notation:
- P is the drawn leader: the FancyArrowPatch path after `update_positions` and the shrink, at the figure dpi, mapped to Axes data. `drawn_leader` reads P from the artist; it does not read the nominal xy and xytext segment (code read).
- e is the drawn end of P.
- t_k is clause k's threshold in paper mm, converted per Axes.

| Clause | Predicate on the drawn path | Form | Reads the drawn artist | Signature |
|---|---|---|---|---|
| n1 | min_u P < -t1 and max_u P > t1 | Half-space: P meets both open half-planes {u < -t1} and {u > t1} | Yes. Data u of the Axes; premise: u = 0 is the drill axis (spec section.plane "x = 0 through the drill axis"; render_section mirrors about u = 0) | FIX TP1.5-4 (scope) |
| n2 | There is a vertex v of another row with d(v, P) < t2 and \|v - e\| > t2. A vertex is a ring corner turning 30 deg or more, or a polyline end, inside the artist's clip region | Containment: v in the tube P ⊕ B(t2) | Yes: drawn path, drawn vertices, clip region | SIGNED |
| n3 | There is a run R of P, at least 2.0756 mm long, whose samples all lie in the part's even-odd interior and clip region. There is also a straight edge E of that part with \|sin∠(R, E)\| ≤ sin 5 deg | Containment plus a direction sign | Yes | SIGNED ("at any distance" is The Designer's, Engineer Correction 9) |
| o | A sample s of P (every 0.25 mm) is hidden when either: (i) an area artist A of another row has rank(A) > rank(L) and s lies in A's interior and clip region, with rank = (zorder, child index) compared lexicographically, the order Axes.draw uses; or (ii) s lies in a later Axes: in its box with a visible facecolor, or in an area artist of it | Draw-order sign plus containment | Yes: drawn path, zorder and child order, clip path, figure Axes order | FIX TP1.5-2, TP1.5-3 |
| p | d(e, own ink) ≤ t_p1, and every other row's drawn line is more than t_p2 from e | Metric | Yes. The end is read correctly only under the one-piece premise (TP1.5-1) | SIGNED |
| premise | Refuses three cases: a label: or leader: gid on a non-text artist; a label: Text that is not an annotation; an annotation off its anchor with no arrow | Lint | Yes | FIX TP1.5-1 |

**Red on the pre-change code.** K4-B65 to B76 are red by "error" on the pre-change code, because the clause functions are absent there. Each B selects its issues by the tag "(K4 <clause>" (`step15_fixtures._np_select`). Only that clause's branch of `leader_drawn_issues` emits the tag. Deleting the branch therefore empties the B's selection, which makes the error-red equivalent to a branch deletion by construction (DERIVED, code read). Accepted.

**(o) against the rendered pixels.** Planted plan figure, leader red, 1.0 px samples along the full drawn path inside the covering artist, with a 3 x 3 px window (MEASURED, `t_o4.py`):

| Case | (o) fires | Leader visible in the covered region | Predicate agrees with the pixels |
|---|---|---|---|
| Fill at equal zorder (100), added after the annotation | 1 | 0.00 | yes |
| Fill at equal zorder, added before | 0 | 1.00 | yes |
| Fill at zorder 200 whose clip path excludes the leader | 0 | 1.00 | yes |
| Later Axes over the leader, facecolor white | 1 | 0.00 | yes |
| Later Axes with no patch; filled artist of it over the leader | 1 | 0.00 | yes |
| '//' hatch at zorder 200, no fill | 1 | 0.96 | legibility only (Correction 1) |
| Fill at alpha 0.2, zorder 200 | 1 | 1.00 | **no** (TP1.5-3) |
| Fill at zorder 200 lying past the Axes x limit, leader running in the label margin | 1 (87.8 mm) | the fill is not rendered (saved PNG `clipbox.png`) | **no** (TP1.5-3) |

### TP1.5-1 FIX: the premise lint does not hold the leader to one open piece

`drawn_leader` concatenates the polygons of every path the arrow draws into one polyline. Under arrowstyle '-' (all four annotate sites today, sketch_common l.687, 724, 736, 1513) that is one piece. For a head style ('->'), P becomes shaft, then head, joined by a fake segment, and e becomes the last head-wing vertex. The planted leader, drawn to its anchor with shrink 0 and '->', returns 6 points: shaft 3, head 3. Its e is at display (651.5, 628.0), 8.6 px from the anchor (646.9, 620.7). (p) fires falsely ("ends 1.44 mm off its part"), and (n2), (n3) and (o) read the head wings as leader (MEASURED, `t_o.py` case arrow). The unsafe direction also exists: (p)'s other-row test measures from a wing vertex, not from the tip.

Fix. Add a premise clause (d): the arrow of a label: annotation is one open piece. That means arrowstyle '-', a straight or polyline connection, arrow patch visible, line width > 0 and alpha > 0. `drawn_leader` returns None for any other path, and the lint names the label.
- B: a label annotation drawn '->' is refused. It is clean on the current lint (DERIVED, the lint reads no arrowstyle).
- Z: the live S4 premise (K4-Z21).

### TP1.5-2 FIX: four (o) branches carry no control

K4-B69 and K4-B73 each plant a filled Patch at zorder 200. The following branches of (o) have no B or Z:
- the hatch branch (`is_area` via `get_hatch`);
- the equal-zorder tie broken by child index;
- the later-Axes background;
- the later-Axes area artist;
- the clip-region relief.

Rule (h) requires a control per branch, and the rule-scope line (Design Notes 35 R4 precedent: clause (6c) over every artist kind) sets the same bar. The five scratch cases above behave correctly against pixels, so the fix adds controls and changes no code:
- B: hatch only (zorder 200); equal zorder drawn later; later Axes background; later Axes filled artist.
- Z: equal zorder drawn earlier; fill whose clip path excludes the leader.

Each B is red on the pre-change code by error, selected by the (o) tag.

### TP1.5-3 FIX: (o) counts as hiding what the renderer does not draw

(a) **Opacity.** `is_area` counts any fill with alpha > 0. A fill at alpha 0.2 above the leader fires (o) while the leader shows at full contrast (table above). The renderer's visibility rule in force is `is_opaque`: rendered alpha ≥ OPAQUE_ALPHA 0.75 (TP1.2-19, K8 row). Its premise band (TRANSLUCENT_MAX 0.5 to 0.75) is linted in plan only.

Fix. In (o), an artist hides when it satisfies `is_opaque(a)` or it carries a hatch. The hatch condition keeps the clause's wording pending NOTE TP1.5-8. Add a K4 premise clause: no fill with rendered alpha in (0.5, 0.75) renders above a leader sample.
- Z: alpha 0.2 fill above a leader.
- B: alpha 0.95 fill above a leader.
- B: alpha 0.6 fill above a leader (premise).

(b) **Axes clip box.** `in_drawn` and `drawn_region` read the artist's clip path only. matplotlib 3.11 clips an added Patch with the Axes clip box: `get_clip_path()` is None and `drawn_region` returns None. A fill lying past the Axes limits therefore counts as drawn, yet it is not rendered (`clipbox.png`). This matters because leaders run in the label margin outside the Axes box (annotation_clip False). The same read feeds (n2) `drawn_vertices`, (n3) and (p).

Live count: 0 tagged artists lie past the Axes limits in S1 r10 load, S2 r11, S3 r9 (section and inset_plan) and S4 r2 (carrier, liner) (MEASURED, `t_s4.py`). No drawing of record fires.

Fix (either form): `in_drawn`, `drawn_vertices` and the (p) line test also require the point inside the artist's clip box when `get_clip_on()` holds; or a K4 premise lint refuses a tagged artist that reaches past its Axes limits.
- B: the margin case above.
- Z: the live four.

### TP1.5-4 FIX: (n1) scope stops at section views

Finding S4 r2 F1 is a leader crossing the drill axis into the mirrored half, which makes it ambiguous which instance the leader names. In side_xz the drill axis is the drawn line x = 0, and parts are mirrored about it: draw_gear_section draws two pieces mirrored about x = 0, and K8 requires the gear pieces mirrored at equal z. The class therefore covers side_xz.

S1 r10, the only side_xz record, has one crossing per pose: `screw_a`, x -124.6 to 371.7, at load, start, capture_end and park (MEASURED). Plan stays out because the axis is a point there and the half-plane is undefined. K4-Z16 stays as written.

Fix. Change n1's scope to `ctx.view in SECTION_VIEWS + ("side_xz",)`, with u read as data x.
- B: S1 r10 load `screw_a` (n1), with the record name not exempt.
- Z: a planted side figure with the leader taken from the near-side instance.

S1 r10 is in K4NP_EXEMPT, so the drawing of record is not affected until S1 r11. This also settles S6 if S6 is ruled side_xz.

## 2 R8: draw_gear_section inside the K1 scan

What R8 now does (code read):
- `draw_gear_section(ax, fid, r_in, r_out, z0, z1, rise, **kw)`: `rise` has no default and raises on None.
- `helper_default_issues` refuses a default on a GEOM_HELPERS parameter of a helper the script calls.
- K1-Z2 is clean on the live S1 and S3 scripts. K1-B4 plants the old default and is clean on the pre-change code, which is red for a B (Engineer section 10).
- PNGs are byte-equal (Engineer R9).

The rule form is right for the one helper it names.

### TP1.5-5 FIX: the K1 helper lint is a hand list

Finding TP1.1-6 belongs to a class: a geometric number held as a default inside a sketch_common function, where the K1 scan of the script never sees it. GEOM_HELPERS names one function. S6 adds new geometry (two bevels, pinions, race, stabilizer), and a new helper with a numeric default would pass this lint.

The four drawing scripts call 27 sketch_common names. Of their parameters, exactly three have numeric defaults, each a tolerance or sampling step (MEASURED, AST scan):
- `poly_chord` tol 1e-09;
- `union_boundary` tol 1e-06;
- `sector_boundary` step 1.0.

Fix. `helper_default_issues` runs over every sketch_common function in the script's AST call set, which the function already computes as `called`. It refuses any numeric default unless the parameter is listed in a declared exemption {function: {param: reason}} holding those three. GEOM_HELPERS then serves only to name the required parameters of draw_gear_section.
- Z: the live four scripts (three exempt defaults).
- B: a planted `draw_bevel(ax, fid, r_in, r_out, z0, z1, rise=3.0)` called from a script. It is not in GEOM_HELPERS, so it is clean on the current lint, which is red (DERIVED: the current loop iterates GEOM_HELPERS only).

## 3 Tick admission for S6

**section_yz.** Neither 1.4 admission covers bevel or pinion tooth ticks. `slits` is a wall tick form, and `:ticks` is plan_xy only (Correction 2). A bevel tooth tick behind the plane is also back-facing:
- The face cone's outward normal is n = n_r ê_r(φ) + n_z ẑ, with n_r > 0 on both bevels. For the drill bevel (teeth down, face rising outward) the face line runs (+Δr, +Δz) and the normal away from the material is (+, -). The iris bevel is the same with n_z > 0.
- The viewer is at +X looking toward -X, with x > 0 removed.
- So n · X = n_r cos φ < 0 for every tooth behind the plane (cos φ < 0).
- No solid tooth tick on a cut bevel is admissible in section_yz. A tooth tick there is a hidden feature: dashed under the 1.4 `omit: hidden` convention, or not drawn.

Recommended S6 section form: the pitch-cone line as a reference row, with no tooth ticks.

The pinion at θ 90 has its axis in the plane at u = +205 (DERIVED from r 205, θ 90). It is an unsectioned row under the S3 convention. The pinion at 330 lies in front (x > 0, not drawn), and the one at 210 lies behind at u = -102.5 (DERIVED).

**side_xz, or any tick S6 admits in either view.** The admission needs a new sub-artist rule. Clauses (DERIVED):
- **(t0)** Row kind gear (bevel or pinion), with spec fields `teeth: up | down` (t = +1 or -1) and `apex_z` (expression), and the K8 predicates `face_sense` (TP1.5-6) and `ticks_apex` on the row. Otherwise the admission fails as "premise unenforced", following the `ticks_admission_issue` pattern.
- **(t1)** One LineCollection; every segment has two vertices.
- **(t2) Incidence.** The line of every segment passes within TOL_Z of the apex A = (0, apex_z). Every generator of a cone passes through its apex, and a parallel projection keeps incidence.
- **(t3) Ends.** The toe end lies at the drawn face's toe z, and the heel end at its heel z. The two ends have equal sign of u and \|u_heel\| / \|u_toe\| = r_heel / r_toe, which places them at one azimuth.
- **(t4) Apex sense.** (apex_z - z_face_mid) · t > 0, so the apex lies on the pinion side. apex_z equals the meshing pinion's axis z (common apex of a bevel pair). The rule covers both the drill pair (apex below) and the iris pair (apex above).
- **(t5) Visibility.** The spec lists tick azimuths φ_i, because a projected u = r sin φ cannot tell φ from π - φ. A tick is solid only where n · v > 0, i.e. ê_r(φ_i) · v > 0 for the view direction v, and dashed or absent elsewhere. For side_xz this means the near half is solid.

## 4 NOTEs

- **TP1.5-6 (S6 spec; Designer, Engineer). `face_rises` cannot state a teeth-up bevel.** It takes the toe as the lowest vertex. On a teeth-up piece (flat back below, face on top) that vertex is a back-face corner, and Δz = 0. The correct teeth-up piece and the reversed one return the same issue under both "outward" and "inward" (MEASURED, r_in 100, r_out 168, h 20, rise 10).

  Predicate for S6, `face_sense`:
  - The face edge is the piece edge whose ends differ in both \|u\| and z.
  - n is its outward normal, taken away from the piece centroid.
  - Require n_z · t > 0, and require the face line, extended to u = 0, to meet the axis at z_A with (z_A - z_face_mid) · t > 0.

  `draw_gear_section` draws teeth down only. The iris bevel needs a `teeth` argument, which comes under the TP1.5-5 lint.
- **TP1.5-7 (S6; Engineer). The callers' `(z1 - z0) / 2` passes K1 only because 2 is an allowed literal.** The face slope is still a drawing convention, not geometry. For the S6 bevel pair, module 3.5, 96 T / 16 T, the gear pitch cone lies 9.46 deg off the gear plane, from tan δ = 16/96 (DERIVED). rise should come from that key and the face width, or (t4) and the S6 apex check will not close.
- **TP1.5-8 (Designer). Hatch in (o) is legibility (Correction 1).** Rule on it as a separate clause, together with the Engineer's contrast question (Engineer Correction 1).
- **TP1.5-9 (Engineer).** `straight_edges` merges consecutive edges turning less than 0.5 deg. A ring with more than 720 vertices per turn would merge an arc into one chord edge. `flatten_path` gives about 5.6 deg per Bezier sub-step today, so there is no live instance.
- **TP1.5-10 (orchestrator).** K4NP_EXEMPT relieves by record name. Its premise is that the figure judged under s<k>_checks_r<rev>.json is the accepted figure. R9 shows the four byte-equal, but no check binds the relief to the accepted PNG SHA-256.

## Gameplan lines to change

1. K table, K4 row (line 169), B column end. Supersedes step1.5_engineer_step0.md item 4.
Old:
```
K4-B53 to B56 on the r10 slot_line_c form; re-counts K4-B6, B8 to B10, B14, B17 to B19, B23, B28, B30, B32 to B36, B43, B54, B55 |
```
New:
```
K4-B53 to B56 on the r10 slot_line_c form; re-counts K4-B6, B8 to B10, B14, B17 to B19, B23, B28, B30, B32 to B36, B43, B54, B55; 1.5 step 0 (Step 1.4 gate D3 A): K4 reads the drawn leader (the FancyArrowPatch path after shrink, display coordinates of the saved figure, artists as drawn): (n1) section and side views (Topologist TP1.5-4): a leader crosses the drill axis u = 0 (x = 0 in side_xz; reaches 0.5 mm past it on both sides); (n2) a leader passes within 0.5 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, its own end excepted; (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, at any distance; (o) a sample of the drawn leader lies, inside the artist's drawn region (clip path and Axes clip box), under an opaque fill (rendered alpha 0.75 or more, the renderer rule) or a hatch of another row that renders above it (zorder, then child order), or under a later Axes (its background or such an artist of it) (TP1.5-2, TP1.5-3); (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 1.0 mm of it; thresholds in paper mm at the figure dpi, px printed (DECLARED, Designer to sign at P0D); premise lint: every leader is an annotation K4 reads (a label: or leader: gid on a non-text artist refused), its arrow one open piece (arrowstyle '-', visible, line width > 0; TP1.5-1), no fill of rendered alpha in (0.5, 0.75) above a leader (TP1.5-3); s1_checks_r10.json, s2_checks_r11.json, s3_checks_r9.json, s4_checks_r2.json read exempt by record name (K4NP_EXEMPT); K4-B65 S4 collet d 100 (n1), K4-B66 S4 core stop leader moved to 0.25 mm of the spigot corner (n2; as drawn 0.555 mm), K4-B67 S4 spigot OD 160 (n3), K4-B68 S3 S3-2 span (n3), K4-B69 S3 compression per screw under motor23_c raised to zorder 200 (o; as drawn the leader renders above), K4-B70 S1 r10 load tube OD (p, 2), K4-B71 to B74 planted plan n2, n3, o, p, K4-B75 bare Line2D leader (premise), K4-B76 s4_checks_r3.json not exempt; Topologist 1.5 step 0 controls (ids at the fix pass): premise B label leader drawn '->'; (o) B hatch only, equal zorder drawn later, later Axes background, later Axes filled artist, alpha 0.95 fill, fill past the Axes limits under a margin leader, alpha 0.6 fill (premise); (o) Z equal zorder drawn earlier, fill outside its clip path, alpha 0.2 fill; (n1) B S1 r10 load screw_a, Z planted side figure |
```
2. K table, K1 row (line 164). Supersedes step1.5_engineer_step0.md item 5.
Old:
```
| K1 | Literals and soft keys: AST scan of the sketch script for numeric literals outside {0, 1, -1, 2, 0.5};
```
New:
```
| K1 | Literals and soft keys (1.5 step 0 R8: every geometric parameter of a drawing helper the script calls, draw_gear_section's face rise included, is an argument with no default, K1-Z2, K1-B4; Topologist TP1.5-5: the helper lint covers every sketch_common function the script calls, a numeric default refused unless the parameter is in the declared tolerance and sampling-step exemption (poly_chord tol, union_boundary tol, sector_boundary step), B a planted draw_bevel with a numeric default outside GEOM_HELPERS): AST scan of the sketch script for numeric literals outside {0, 1, -1, 2, 0.5};
```
3. Open-items table, after the TP1.4 row (line 796).
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md) | FIX: TP1.5-1 K4 premise, a label leader one open piece (arrowstyle '-'; '->' misreads the end 8.6 px); TP1.5-2 (o) controls per branch (hatch, equal zorder, later Axes background and artist, clip relief); TP1.5-3 (o) hides by the renderer rule (alpha 0.75, Axes clip box; alpha 0.2 and off-limits fills fire today, 0 live firings); TP1.5-4 (n1) scope side_xz (S1 r10 screw_a crosses x = 0 at four poses); TP1.5-5 K1 helper lint over every called sketch_common function (3 exempt defaults). NOTEs: TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense: n_z t > 0, apex on the tooth side); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg), not (z1 - z0) / 2; TP1.5-8 hatch in (o) is legibility (Designer); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256. S6 tick admission (section 3): none in section_yz (back-facing, n_r cos phi < 0); side ticks through the common apex with listed azimuths | FIX at the step-0 fix pass; NOTEs at S6 spec | The Engineer; The Topologist re-checks |
```
