# Step 1.5 step 0 re-check, The Topologist (P0r)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0tr\`. Files: `t_o2.py` / `t_o2.txt` ((o2) face under a non-opaque top, live count), `t_piece.py` / `t_piece.txt` (premise (d) on an arrow that renders nothing), `t_k1.py` / `t_k1.txt` (helper defaults, direct and transitive). TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process; MPLCONFIGDIR in the scratch folder. Nothing written to C:. No edit to docs/sketches/.

Result: TP1.5-1 to -5 CLOSED. Two new findings from the fix pass, both class repeats, both 0 live: TP1.5r-1 ((o2) reads the topmost area's own face), TP1.5r-2 (premise (d) reads the artist alpha, not the rendered stroke). Signatures: TP1.5-2, -3 (a), -3 (b) runtime form, -4, -5 SIGNED; premise (d) NOT SIGNED (TP1.5r-2); (o2) premise, Z and B SIGNED, (o2) face rule NOT SIGNED (TP1.5r-1).

## Corrections to the brief

1. **The fix pass counts 26 called sketch_common functions; my step 0 file said 27 names.** The direct call sets are 12, 10, 14 and 15 functions on S1 to S4 (MEASURED, `t_k1.txt`). The one-name difference does not change the result: the numeric defaults on the direct sets are the same three exempt ones (MEASURED).
2. **K4-B93 is no red-on-pre-change B.** It fires on the pre-change code (branch existed). The opacity change is shown red by K4-Z32, which fires on the pre-change code and on the `oopaque` deletion tree (Engineer section 2, DECLARED). Accepted.

## 1 Findings raised at step 0

| Finding | Status | Control or measurement |
|---|---|---|
| TP1.5-1 premise (d), one open piece | CLOSED on its measured case | `leader_piece_issue` refuses any arrowstyle other than plain Curve and any connection other than Arc3 or Angle at rad 0; `drawn_leader` returns None on refusal (code read). K4-B88 '->' fires "arrowstyle CurveB"; clean on the pre-change code (MEASURED, `sel_run.txt`, `prered`). Remainder: TP1.5r-2. |
| TP1.5-2 (o) controls per branch | CLOSED | K4-B89 hatch, B90 equal zorder later, B91 later Axes background, B92 later Axes artist, Z30 equal zorder earlier, Z31 Polygon clip path; all match; deletion trees `ohatch`, `otie`, `olater`, `oclip` turn their controls (MEASURED, Engineer `del_summary.txt`). Engineer Correction 2 (a Rectangle clip path becomes a clip box) is right; Z31 uses a Polygon. |
| TP1.5-3 (a) opacity | CLOSED | (o) hides on `is_opaque(a) or a.get_hatch()` (l.3434); premise names a fill in (0.5, 0.75) (l.3435, l.3463). K4-Z32 alpha 0.2 clean, B93 alpha 0.95 fires, B94 alpha 0.6 premise fires (MEASURED). |
| TP1.5-3 (b) Axes clip box | CLOSED in runtime form | `_clip_ok` (l.3223) gates (n2) vertices (l.3351), (n3), (o), (o2) through `_np_drawn` (l.3238), and the (p) line test (l.3548). K4-Z33 clean now; fires on the pre-change code and on the `oclipbox` tree (MEASURED). `in_drawn`, read by K8, is unchanged; K8 was outside the finding. |
| TP1.5-4 (n1) scope | CLOSED | `NP_N1_VIEWS` = section_yz, section_xz, side_xz, side_yz (l.2999). K4-B77 S1 r10 load screw_a fires, clean on the pre-change code; K4-Z23 near-side leader clean; K4-B78 side_yz fires (MEASURED). |
| TP1.5-5 K1 helper lint | CLOSED | `helper_default_issues` iterates every called name the module holds as a function (l.2321). K1-Z3 clean on the four scripts; K1-B5 planted `draw_bevel(rise=3.0)` fires, clean on the pre-change code (MEASURED). |

## 2 Signatures

| Rule | Signature | Reason |
|---|---|---|
| Premise (d), one open piece (TP1.5-1) | NOT SIGNED | TP1.5r-2: an arrow that renders nothing passes. |
| (o) controls per branch (TP1.5-2) | SIGNED | |
| (o) opacity by the renderer rule (TP1.5-3 a) | SIGNED | |
| (o) Axes clip box, runtime form inside K4 only, K4-Z33 as Z (TP1.5-3 b) | SIGNED | The runtime form is the first of the two forms I offered; the margin case is a relief, so a Z red on the pre-change code and by deletion is the right control. |
| (n1) side views (TP1.5-4) | SIGNED | side_yz added beyond my scope; u is the view's horizontal data coordinate, and the drill axis is u = 0 in both side views (DECLARED, spec convention). |
| K1 helper lint (TP1.5-5) | SIGNED | NOTE TP1.5r-3. |
| (o2) premise: one leader stroke per figure, hatch characters from `NP_HATCH_DIRS` | SIGNED | K4-B86, B87 fire; clean on the pre-change code (MEASURED). Hatch directions are paper directions under the equal-aspect premise, which rule (l) reports (l.3300). |
| (o2) Z and B: K4-Z28 0.87 tint, K4-Z29 live S1 and S2; K4-B83 S3 r9 live, B84 0.6 face, B85 // at 10 deg | SIGNED | All match (MEASURED, `sel_run.txt`). |
| (o2) face rule (grey of the topmost area below the leader) | NOT SIGNED | TP1.5r-1. |

## 3 New findings from the fix pass

### TP1.5r-1 FIX (class repeat: renderer converse, TP1.2-15, TP1.4r2-1, Design Notes 35 R4): (o2) reads the face of the topmost area, not the face that renders

(o2) takes, per sample, the topmost area below the leader (l.3480 to 3483) and tests that one artist's facecolor composited over white paper (`_grey`, l.3253). An area that is not opaque (hatch only, or a fill below OPAQUE_ALPHA) masks the area under it, and its own face is read as if paper lay beneath. Planted plan figure, leader grey 0.35, pad 60 x 60 below it (MEASURED, `t_o2.txt`, face grey from the saved pixels off the leader):

| Stack under the leader | Face grey in pixels | Difference to 0.35 | (o2) fires | Agrees with pixels |
|---|---|---|---|---|
| fill 0.2 | 0.200 | 0.15 | 1 | yes |
| fill 0.2, unfilled `\\` hatch above it (83 deg off the leader) | 0.193 | 0.16 | 0 | **no** |
| fill 0.2, white fill alpha 0.3 above it | 0.439 | 0.09 | 0 | **no** |
| white fill alpha 0.3 over the 0.9 plate | 0.929 | 0.58 | 0 | yes |

The same mask drops a lower area's hatch seen through a non-opaque top.

Live count: 0 leader samples on S1 r10 (four poses), S2 r11, S3 r9 and S4 r2 (every Axes) where the topmost area below a leader is non-opaque over a filled area (MEASURED, `t_o2.txt`). No drawing of record changes.

Fix (either form):
- Runtime: composite the stack bottom up from paper white, g = g_below (1 - alpha) + g_a alpha over every area below the leader at the sample (hatch-only areas add alpha 0); test the hatch directions of every area whose hatch is not covered by an opaque area above it. The row judged is the topmost contributing row of another row.
- Premise: refuse a non-opaque area that lies over a filled area of another row at a leader sample.

Controls: B fill 0.2 under an unfilled `\\` hatch; B fill 0.2 under white alpha 0.3; Z white alpha 0.3 over the 0.9 plate (clean). Each B is clean on the current code (MEASURED, rows 2 and 3 above).

### TP1.5r-2 FIX (class repeat: TP1.5-1): premise (d) reads the artist alpha, not the rendered stroke

`leader_piece_issue` tests `ap.get_alpha()` and `get_linewidth()` (l.3047 to 3051). The rendered stroke alpha is the edgecolor alpha when the artist alpha is None, and a line style 'none' draws nothing at any width. Planted plan figure, leader ended at the boss centre (MEASURED, `t_piece.txt`):

| Arrow | Premise (d) | Darkest pixel at the leader midpoint | K4 reads it as drawn |
|---|---|---|---|
| as drawn (grey 0.35) | pass | 112 | yes |
| color (0.35, 0.35, 0.35, 0.0) | pass | 230 (plate) | yes; (o2) fires "over the fill of plate at grey difference 0.10" against a stroke that does not render |
| linestyle 'none' | pass | 230 (plate) | yes |

Premise (c), "an annotation off its anchor draws its leader", is satisfied by either invisible arrow. Live: the four annotate sites draw grey 0.35 at alpha 1, solid (MEASURED, `dry_np.txt` premise 0; code read sketch_common l.687, 724, 736, 1513). 0 live firings.

Fix: rendered alpha = `ap.get_alpha()` if not None, else `ap.get_edgecolor()[3]`; refuse alpha 0 and a line style in {'None', 'none', ' ', ''} or None. B: edge alpha 0; B: linestyle 'none'. Z: K4-Z21. Each B passes the current lint (MEASURED).

## 4 NOTE

- **TP1.5r-3 (S6 spec; Engineer). The K1 helper lint reads numeric scalars on the direct call set.** A tuple default of numbers escapes it, and a default inside a function that a called helper calls is never read. Transitive call sets hold 67, 93, 136 and 131 functions (harness included), with 10 numeric defaults outside the exemption and one sequence, `add_inset(rect=(0.6, 0.5, 0.36, 0.42))`, an Axes layout fraction. None is part geometry (MEASURED, `t_k1.txt`). For S6, a helper with a default such as `centre=(0, 205)` would pass. Extend the lint to sequence defaults when S6 adds helpers.

## Gameplan lines to change

1. Open-items table, after the TP1.4 row (line 798). Supersedes step1.5_engineer_step0_fixes.md item 11.
Insert after:
```
| TP1.4-6 to -8, TP1.4r2-3 to -5 (Topologist NOTEs, step1.4_topologist_crossreview.md, step1.4_topologist_recheck_r2.md) | Closed and signed at 1.4: TP1.4-3, -4, -5 (clause (6c) over four artist kinds per DN35 R4, K8-B125 to B128), TP1.4r2-1, TP1.4r2-2 (K1-B3); signed R1 12 px rule (K4-B61 to B64), placer rules, cut-body outline checks (K8-Z23, B120 to B124). Open NOTEs: TP1.4-6 far-side bore edges (Designer at M1), TP1.4-7 placer empty-side IndexError (sketch_common l.1474), TP1.4-8 r8-era section fields in plan_outline, TP1.4r2-3 non-coaxial partial front (live pairs coaxial), TP1.4r2-4 rcParams savefig.dpi key-valued assignment unlinted, TP1.4r2-5 K4 12 px boundary pair (11.5 / 12.5 px; threshold The Designer's) | as named; next harness pass | The Engineer; The Topologist re-checks |
```
New:
```
| TP1.5-1 to -10 (Topologist 1.5 step 0, step1.5_topologist_step0_check.md); TP1.5r-1 to -3 (step1.5_topologist_p0_recheck.md); P0D FIX N1-1 to P-1, O-1 (step1.5_designer_step0_signoff.md); SE P0S-b FIX 1 to 6 (step1.5_software_engineer_step0_check.md) | Closed at the step 0 fix pass (step1.5_engineer_step0_fixes.md): TP1.5-1 to -5, N1-1, N2-1, N3-1, O-1, P-1, SE FIX 1 to 6. Topologist P0r: SIGNED TP1.5-2, TP1.5-3 (a), TP1.5-3 (b) runtime form inside K4 (K4-Z33), TP1.5-4, TP1.5-5, (o2) premise, Z and B; NOT SIGNED premise (d) and the (o2) face rule. Open, class repeats for an orchestrator ruling (0 live firings): TP1.5r-1 (o2) reads the topmost area's own face, so an unfilled hatch or a fill under alpha 0.75 masks the fill below (fill 0.2 under a \\ hatch or under white alpha 0.3 is clean; renderer-converse class, DN35 R4); TP1.5r-2 premise (d) reads the artist alpha, so an arrow with edge alpha 0 or linestyle 'none' passes and K4 judges a stroke that does not render (TP1.5-1 class). Open: the K4-Z18 form at n2 1.0 mm (Designer); the routed-S3 (o2) Z (P6 routes; Designer); TP1.5-8 hatch above the leader in (o) (Designer). NOTEs: TP1.5-6 face_rises cannot state a teeth-up bevel (S6 face_sense); TP1.5-7 S6 face rise from the pitch cone (tan 16/96, 9.46 deg); TP1.5-9 straight_edges arc merge above 720 vertices per turn; TP1.5-10 K4NP_EXEMPT unbound to the accepted PNG SHA-256; TP1.5r-3 K1 helper lint skips sequence defaults and callee defaults (none part geometry today). S6 tick admission (Topologist step 0 section 3) | ruling on TP1.5r-1, -2; S6 spec | The orchestrator; The Engineer; The Designer; The Topologist re-checks |
```
