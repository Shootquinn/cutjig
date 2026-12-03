## Corrections to the brief

1. The fix pass files no overlay leaves for the pad offset (my FIX 1 (a)). S6-13 computes the pad offset from the filed geometry, about the bolt-group centroid (step2_engineer_rfixes.md Correction 4). This is accepted: a hand-set offset leaf would be a second source for a geometric value. The gate value moves from my 963.7 N (offset to the member centre, N5 1974.63 N) to 904.8 N (offset to the centroid, N5 2037.72 N). Both are DERIVED; the second is checked by hand in section 1.
2. The pin-engagement threshold is park_pin.engagement 20, not park_pin.switch_engagement 15 as my FIX 5 named. Design Note 47 addendum 2 (g) retired switch_engagement after I wrote the FIX.

## Verdict

**SIGNED.** All 6 FIX closed. No class repeats. No new FIX. 3 NOTE (section 3).

Sources: the live docs/sketches/ (s6_spec.yaml S6-13, S6-14, chains landing_a/b/c, park_pin_down/up, chain_closure; checks_s6.py _bolt_points, _bolt_tmax, s6_13_spec_issues, stack_pin_issue, s6_14_spec_issues; proposed_params.yaml frame_upper, descent, park_pin, jackscrew). Also The Engineer's logs in D:\Unleashed Robotics\_scratch\cutjig\open2\pf_r\logs\ (sel3.log, redfirst_pre.log, dry.log). Controls run this spawn: none. TMP held 2 entries before and 2 after (MEASURED).

## 1 FIX status

| FIX | Status | Control or measurement |
|---|---|---|
| 1 My term in the S6-13 bolt gate | CLOSED | `_bolt_tmax` returns Mx y_max / Σy² + My x_max / Σx² about the bolt-point centroid; S6-13-B4 (slot_x 0) passes before the change (redfirst_pre.log: "pass n=0, T_max 479.2 N") and fires after it (sel3.log, 2 of 2) |
| 2 Landing loops closed through the screws | CLOSED | landing_a/b/c are in chain_closure.closed; S6-13-B5 (nut_housing_c\|ring removed) fires (sel3.log) |
| 3 Member c foot rated | CLOSED | S6-13 feet a, b, c; foot c 12 x M8 690.4 N against 1755 N; landing_c carries the branch foot_moment_c |
| 4 Park-pin chains by sense, three screws | CLOSED | park_pin_down / park_pin_up with sense_forbid; parallels screw_b and screw_c in both; S6-14-B3, B4, B5 fire (sel3.log) |
| 5 Pin engagement at park | CLOSED | certifiers "S6 stack park ..."; stack_pin_issue reads the z band, the engagement and the pin through the block from the park stack; S6-14-B6 (lug_drop 10) fires, and the pre-change code reads neither key (redfirst_pre.log l.5 to 6) |
| 6 Enable window | CLOSED | park_pin.switch_withdrawn_clear 10 is filed; no switch_engagement leaf in the overlay (MEASURED, grep); withdrawn tip 286, 12 clear of the lug; S6-14-B7 fires (sel3.log) |

### Hand checks

All values below are DERIVED from the overlay values as filed.

**FIX 1, foot a.**
- Bolt centroid (-232, 137): frame.end_x and frame_upper.radius 274 sin 150.
- Pad centre at r 207.5, theta 176: (-207.00, 14.47).
- Offset (25.00, -122.53). Mx 249.68 N m, My 50.94 N m at N5 2037.72 N.
- Σy² 46800, y_max 90, so the Mx term is 480.2 N. Σx² 1800, x_max 15, so the My term is 424.5 N.
- T_max 904.7 N, against 904.8 in dry.log. SF 1.94 on 1755 N.
- The My term is 47 percent of the total. That share is the term the filed gate left out.

**FIX 3, foot c.**
- 12 points: 8 at x ±60 / ±90 on y -259 and -289, and 4 at x ±97 on y -214 and -189. Centroid (0, -249.83).
- Pad c at theta 296: (90.96, -186.50). Mx 129.05 N m, My 185.35 N m.
- Σy² 16441.8, y_max 60.83, so the Mx term is 477.5 N. Σx² 84436, x_max 97, so the My term is 212.9 N.
- T_max 690.4 N, SF 2.54. This matches the S6-13 Z text.

**FIX 2, landing loops by sense.**
- landing_a main path:
  - Pad a is in compression, and member a, foot a and base_plate carry it down.
  - base_frame passes through foot_bolt_c in tension to member c, which screw c pulls up at the anchor locknut (S3-3 segment, the down sense).
  - The path returns nut c, the counterbore face, ring.
- Parallels:
  - screw_a closes on member a, so member a is self-equilibrated for its own screw.
  - screw_b goes through foot b in tension to base_frame.
- landing_b mirrors landing_a.
- landing_c returns through foot a in tension and screw a.
- Every link carries the stall-down sense of Design Note 47 addendum (d). No lifting-sense certifier appears in any landing chain.

**FIX 4, park-pin chains by sense.**
- Down chain: the pin pushes member a down and screw a pulls it up, which closes in member a. Screws b and c pull members b and c up, then the load goes foot bolts in tension to base_frame to base_plate to foot a in compression.
- Up chain:
  - Member a is pulled up 418.91 N at the block and pushed down by screw a 409.44 N through anchor bearing a.
  - Members b and c are pushed down onto their feet.
  - The return goes into foot a bolts in tension. The net uplift on member a is 9.47 N.
- Every link sense matches its certifier. sense_forbid catches the swap both ways: B3 and B4.

**FIX 5 and 6, pin geometry.**
- Lug plan s runs 195 to 274. The L-shaped foot (lug_foot_s_out 225, LF2R-3) stays inside that range, so the stack's lug outer s is still 274.
- Engaged tip at 254 gives 20 of engagement.
- Withdrawn tip at 286: 12 outside the lug and 2 inside the block (284 to 304).
- The switch text has the contacts open at tip 285, which is stricter than the rule's 284.

## 2 New findings from the fix pass

None at FIX level.

## 3 NOTE

- **R1. The S6-14 enable window is 0 by construction.**
  - s6_14_spec_issues computes the window as max(0, -clear) unless a switch_engagement leaf exists.
  - The numeric gate is tip_withdrawn - lug_s_out ≥ switch_withdrawn_clear.
  - The switch trip point itself (contacts open at tip 285, positive opening at 283) exists only as text in park_pin.switch_operating.
  - The gate is consistent with addendum 2 (g), which defines the trip as s ≥ lug_s_out + clear. To make the window a measurement rather than a definition, file the trip as a numeric key at the drawing pass (owner The Designer), with S6-14 reading it against lug_s_out.
- **R2. The one-pad foot bound leaves out the screw pull on the same member. This is on the safe side.**
  - In a pad-a landing, screw a pulls member a up by F_stall 409.44 N at r 205, theta 150. The anchor sits (54.5, -34.5) from the foot a centroid.
  - The couple reduces the foot a moment to Mx 235.56 and My 28.63 N m, against the 249.68 and 50.94 filed (DERIVED). S6-13 therefore overstates foot a.
  - Feet b and c each see F_stall uplift plus that couple, about 264 N per bolt at foot b (DERIVED). That is below the one-pad 904.8 N.
  - No change asked.
- **N3 carried.**
  - The stall_up top-stop load is now 139.64 N per screw above the static share (Correction 7 of the fix pass).
  - The sleeve plate bears on the guide-block underside in compression, so the 3 x M4 are not in tension. The guide-block mounting to the member takes the load.
  - No rating is filed. The Designer confirms at the drawing pass.
- N1 and N2 are closed in the fix pass: S6-12 reports the 229.13 N/µm residual, owner Quinn, batch 6; the end fittings are massed at 5.546 kg in R1j. N4 is with Sean (fix pass section 3).

## Gameplan lines to change

none
