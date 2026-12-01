## Corrections to the brief

1. F5 and F6 stand on r2 (s6_ring_gear_r2.png, live tree; MEASURED, f56.log). In section_full roller_carrier_a is drawn solid over u 13.29 to 66.67 inside the barrel bore, dashed over u 66.67 to 76.20 and solid over u 76.20 to 83.71. hanger_90_150 and hanger_210_270 are each one solid Line2D, end to end.
2. Cause of F5. The renderer hides a beyond piece only where it overlaps a drawn cut piece in the picture (draw_beyond), or where an unsectioned row lies in front of it (render_occlusion, TP1.4-4). The far half of a revolved cut row hides by depth. The (h3) chord test in hidden_occluders is that depth test, but it serves not_drawn entries only and reads section_true rows only. drill_tube, sleeve and inner_barrel are `section:` rows, so they occlude nothing there. At r1 (R-ST) I ruled a solid result here a renderer finding of the TP1.4-4 class to me. This is that finding.
3. The Q-UNDER-Z plant does not meet its own premise. The deck crosses the path at x 170 to 200; the boss stands at (100, 100), off the deck. The admission passes it on draw rank alone.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9itop\. The copy dry\docs\sketches is the live tree of 2026-12-01, with params.yaml beside it. Logs: sups.log, f56.log, s2_dry_off.log, s2_dry_enc.log, underlay.log, underlay_enc.log, under_plant.log, nest_plant.log. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No live file edited.

## 1 SUPS (TP1.5e-1): SIGNED as landed

- Live code: checks_s6.support_sense_issue holds the lever form k = (u_j - u_m) / (u_j - u_k). Its sense is: upper = the named support when k · sign(F) > 0, the shaft otherwise. A face link on a shaft with two or more journals and no face.support is refused.
- Live spec: s6_spec l.2747 (weight, drill_bush_in_c, down) and l.2818 (stall_down, iris_bush_in_c, upper iris_bush_in_c, up). Both carry the text of p7b\s6_spec_fix.yaml.
- Run on the copy (MEASURED, sups.log, `--controls --only SUPS-*`): SUPS-Z clean; SUPS-B1 fires 1 (planted 1); SUPS-B2 fires 2 (planted 2); SUPS-PRE-Z clean (both plants are silent with SUPPORT_SENSE_OFF True). 34.2 s.
- The Systems Engineer signs the link text.
- Engineer applies: none.

## 2 K4 (q1) plan underlay: AMENDED

- **Premise as stated:** "the stack the target is drawn on". The code admits any area of lower draw rank on the path, which is wider than the premise. The crossing of an underlay is necessary only when the area encloses the target. That is the Jordan premise: every path from outside the area's outer boundary to a point inside it crosses that boundary.
- **Rule:** in plan views, an area of another row is admitted under (q1) when both of these hold:
  - (a) its draw rank is below the target's top piece (as today);
  - (b) every ink sample of the target (ink_pieces at NP_STEP_MM, the sampling npq_nested uses) lies inside, or within TOL_Z of, the area's outer boundary. A sample is inside when any ring contains it; holes are ignored, so a target in the ring bore is enclosed.
  
  Any other crossing is a (q1) firing.
- **Plant (one):** the Q-UNDER-Z figure. It is silent today and fires 1 under the amendment: "drawn leader runs 22.00 mm (130 px) through the fill of deck (K4 q, fill)" (MEASURED, under_plant.log). An enclosing deck (60 to 210 square, drawn below) is silent under both forms.
- **Dry run, S2 r13 on the copy (MEASURED):**
  - Final-draw underlay admissions: 15. Three are not enclosed: top_tie_plate over the base_plate fill (50.00 mm), operator_sector over the base_plate fill (14.25), slot_line_c over the base_plate fill (0.50) (underlay.log).
  - The other 12 are enclosed, among them every drill_tube, drill_head, stabilizer_ring and keepout crossing of the ring and base_plate fills. Those 12 are the S2 case the admission was written for.
  - K4: 4 as filed (s2_dry_off.log, the same 4 messages as the wip record). With the amendment the placer re-routes and K4 is 8 (s2_dry_enc.log). The new firings: slot_line_c ends 0.00 mm from base_frame and base_plate (p), top_tie_plate runs 31.2 mm along base_frame (n3), and 2 more. operator_sector closes.
- **Engineer applies:**
  - clause (b) in c_q;
  - Q-UNDER-Z becomes a B (planted 1) and the enclosing-deck figure is the new Q-UNDER-Z;
  - Q-UNDER-B (by deletion) is re-planted on the enclosing deck;
  - the four new S2 r13 firings go to the Designer's residual table.

## 3 K4 (q3) nested target: SIGNED

- **Premise:** every ink sample of the target lies inside the other row's outline, or within TOL_Z of it. Then every leader end on the target lies inside that outline, so no clean end exists (Jordan). The code tests exactly this (npq_nested, even-odd over the rings plus edge distance TOL_Z). A target in a hole of the outline reads outside, and its leader end does too, so (q3) holds there without the admission.
- **Plant (one):** the Q-NEST figure with the bracket moved so the boss straddles its edge (MEASURED, nest_plant.log):

| Bracket low corner | Boss outside by | (q3) |
|---|---|---|
| 70 (Q-NEST-Z) | 0 | silent |
| 80.025 | TOL_Z / 2 | silent (inside the tolerance) |
| 80.10 | 2 TOL_Z | fires 1, 45.00 mm |
| 81 | 1.00 | fires 1, 45.00 mm |

- **Engineer applies:** the 1.00 mm straddle as Q-NEST-B2 (planted 1). No code change.

## 4 F5: section convention (3) by depth, for every row behind the plane

- **Rule:** in a section Axes, a drawn sample of a row behind the plane is drawn dashed exactly where it is hidden, and solid elsewhere. Rows behind the plane are section_class beyond rows and stand-in strokes. A sample is (x < -TOL_Z, u, z), taken at its own depth:
  - beyond plate or block: the front-most point of its plan footprint at that u;
  - stand-in strut: the point on its node-to-node centreline.
- A sample is hidden by:
  - (i) a drawn cut piece holding (u, z) in the picture (the cut face at x = 0, as today);
  - (ii) the far half of an axisymmetric cut row. That row has a revolve piece [a, b] at z with b > |u| + TOL_Z and a < hypot(x, u) - TOL_Z. This is the (h3) chord, read from the row's drawn u > 0 pieces;
  - (iii) an unsectioned row in front of the sample (TP1.4-4).
- **Premise:** an occluder under (ii) is axisymmetric about u = 0 (place r_in 0, theta 0, footprint round). A cut row used as a depth occluder without that place is a spec error, refused by lint. A beyond row with no plan footprint, or a stand-in with no ends, in a section Axes is a spec error.
- **Check:** each drawn sample of such a row must be dashed exactly where (i) to (iii) hide it. A hidden sample drawn solid and a visible sample drawn dashed are both refused.
- **Dry run (MEASURED, f56.log, capture_end; values from the drawn pieces):**

| Row | Hidden (dashed) | Visible (solid) | Occluder |
|---|---|---|---|
| roller_carrier_a | u 13.29 to 76.20 (front x -87.01 at u 13.29, r 88.02) | u 76.20 to 83.71 | drill_tube, sleeve, inner_barrel far halves; walls in the picture |
| hanger_90_150 | z 363.34 to 390.47 (u 70.00 to 76.20; DERIVED, sampled 390.05) | z 390.47 to 1085.34 | drill_tube far half |
| hanger_210_270 | z 1070.90 to 1085.34 (u -117.95 to -117.50) | z 363.34 to 1070.90 | back_cap wall r 110 to 118, z 1056.84 to 1133.14 |

- Occluders read: drill_tube r 73.03 to 76.20, z 314.84 to 1044.84; inner_barrel r 66.67 to 69.85; back_cap 6 pieces; stabilizer_ring r 100 to 165, z 323.34 to 343.34.
- The carrier sits on the stabilizer-ring top (z 343.34) and is not hidden by the ring.
- **Scope:** every section Axes of S1 to S6. Rows today: S6 roller_carrier_a, carrier_screw_c, the four drawn or omitted struts (two drawn); S3 standoff and home_switch_c:lever.
- **Engineer applies:**
  - (ii) in draw_beyond and in the stand-in stroke split;
  - the check with HDEP-Z (S6 after the fix, the three rows as tabled) and HDEP-B (the r2 drawing fires 3: carrier, 90_150, 210_270);
  - HDEP-PRE-Z (clause off: silent);
  - the premise lint with HDEP-B2 (drill_tube place r_in moved to 10: refused).

## 5 F6: node on a partner drawn only behind the plane

- **Facts (MEASURED, f56.log):**
  - The top node of hanger_210_270 is at (x -203.52, u -117.50, z 1085.34), under ring_lobe_a.
  - In section_full the ring is drawn only as its cut pieces, u -180 to -130 and 130 to 230 at z 1085.34 to 1097.34. The node is 12.50 from the nearest ring ink.
  - The node lies behind the back-cap wall (|u| 117.50 < 118.00), so it is hidden.
  - Below z 1070.90 the strut runs at u -117.95 to -118.76 beside the cap edge u -118.00 down to the cap bottom at z 1044.84. That near-coincidence is the true projection: no coordinate moves.
- **Rule:** when a drawn strut node's C partner has no drawn piece holding the node's projected point, the partner's edge through the node is drawn:
  - along the partner face (here the ring underside, z ring_bottom);
  - from the partner's nearest drawn piece to the node;
  - split by section 4: solid where visible, dashed where hidden.
  
  Ring here: the far-bore underside edge, solid u -130.00 to -118.00, dashed u -118.00 to -117.50 (DERIVED: cap r 118 hides |u| < 118; the bore r 130 is open between them).
- **Check (K7 C-pair converse, node form, section Axes):** each drawn strut end lies within TOL_Z of a drawn line of its C partner, and that line meets a drawn piece of the partner within TOL_Z. Nodes whose partner is omitted under the band convention and listed in not_drawn are judged by their entry (node_block_150 for the 90_150 bottom node, which is also hidden by the barrel under section 4).
- **Dry run:** r2 fires 1 (hanger_210_270 top, 12.50 from ring ink). The 90_150 top node on ring_lobe_c (u 235 in 230 to 262) holds.
- **Engineer applies:**
  - sub-artist ring:beyond_edge in section_full;
  - the check with NODE-Z (S6 after the fix) and NODE-B (r2, fires 1);
  - NODE-PRE-Z (clause off).
  
  A node marker is the Designer's to add or decline. It is a style item, outside this sense rule.

## Selection

Run on the copy only:
- `--controls --only SUPS-*` (4 controls);
- one S6 build (f56.py, twice);
- check_sketch s2 --rev 13, twice (instrumented underlay, clause off and on);
- the q1 and q3 plant scripts.

No full or fast tier was run.

## Gameplan lines to change

1. Progress Log, insert after line 695.
Insert after:
```
| 1.5 | 2026-11-30 | Paused (Sean: weekly token budget). The four r2 input passes (Designer A, Software Engineer, Topologist, Systems Engineer; briefs `_scratch/cutjig/open15/p9i{des,swe,top,sys}/brief.md`) were stopped before writing; no partial output. Resume point: re-spawn those four from their briefs, then P9b (Engineer) on their files to green, then P7r re-checks and P8r (fresh M1, new control round), then the pre-M2 run of record and STOP M2. |
```
New:
```
| 1.5 | 2026-12-01 | P9i-top (Topologist r2 inputs, `step1.5_topologist_r2_inputs.md`): SUPS signed as landed (SUPS-Z, B1 1, B2 2, PRE-Z on the copy). K4 (q1) plan underlay amended: admitted only when the area encloses the target's ink (outer boundary), the Q-UNDER-Z figure becomes the plant (fires 1); S2 r13 K4 4 to 8 on the copy (top_tie_plate, operator_sector, slot_line_c crossed non-enclosing base_plate fill). K4 (q3) nested signed (straddle plant fires at 2 TOL_Z, silent at TOL_Z / 2). F5: section convention (3) by depth, (h3) chord for axisymmetric cut rows on every beyond row and stand-in stroke (carrier dashed u 13.29 to 76.20, 90_150 z 363.34 to 390.47, 210_270 z 1070.90 to 1085.34; HDEP-Z, B, PRE-Z, B2). F6: partner edge through a strut node (ring far-bore underside, solid u -130 to -118, dashed to -117.50; NODE-Z, B, PRE-Z); no coordinate moves. |
```
