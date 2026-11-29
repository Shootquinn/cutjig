# Step 12.1a Topologist cross-review, gears and race (2026-11-29)

Frame per R6/R7; n = outward normal of the named solid. Values DERIVED unless tagged.

## 1. Senses (pass)

| Check | Expression | Value |
|---|---|---|
| Drill tooth face | n . Z = -sin Gamma | -0.986 |
| Iris tooth face | n . Z = +sin Gamma | +0.986 |
| Drill pinion, a = -e_r, P - O_p = +hZ | v . e_theta = +wh | omega_d . Z = +1 |
| Iris pinion, P - O_p = -hZ | v . e_theta = -wh | omega_i . Z = -1 |
| Idle, n17 = -n23 i_i/i_d | omega_i . Z = -n17/i_i = +n23/i_d | = omega_d . Z |
| Mesh thrust, apex to heel | drill apex -32 below back 12; iris apex 59.91 above underside 15.91 | +1 / -1 |
| Pinion thrust | +e_r onto hub face r 177.33 (A) | class C |

Apexes on the drill axis; pinion axes pass through them. Heel z = apex ± 28: -4.00 and 31.91. The drill pinion is below its bevel and the iris pinion above.

## 2. Race (pass)

- V opens +Z and arc opens -Z (CD +r maps to +Z), so the grooves face each other.
- Ball centre 13.48 lies 1.48 outside the drill solid and 2.43 outside the iris solid, inside the 3.91 gap slab.
- Face entry: ball section 6.18 < V half-width 7.50 and 5.867 < arc half-width 5.900 (margin 0.033).
- The V faces up, so the 74 balls (gap 8.68) load loose. M6 heads go in first.

## 3. Back cap envelope (pass)

- Drill pinion toe 19.72, skirt 13.72.
- NEMA 23: 66.83 in DECL and (B), 139.83 in (A).
- NEMA 17 77.26; (A) inner bushing plate 60.83.
- Iris pinion: Loftsman 26.91 is a z gap; Fit 33.37 is the r-z distance (sqrt(19.72² + 26.91²)). Basis difference; both pass >= 10.

## 4. H12 chains

- Flags pass: (A) drill mesh true, (B) false, iris mesh false under both, `bearing.*` in (B).

Cap-to-flange link in DECL and (A): the cap hangs below the flange. Through face z_F 0 the force on the cap is -Z (flange underside n = -Z), but support needs +Z, so the named face is in the wrong half-space. The real path is cap M6 threads → bolts in tension → head underside on flange top z_F 12.

## 5. Rod path

- Cap wall and input spider: Ø12 bores, gap 2.0, pass.
- Drill flange: "bronze bushing 8/12" (Fit H6; Loftsman sec. 5) puts an Ø8 bore on the Ø8 rod, gap 0, class C. That breaks no-contact.

## 6. Sun helical thrust

- With the input carrier free, the output sun on `COMPOUND001` carries all rod torque, unbalanced (intake P110 balance needs both stages loaded).
- Output sun: r 20, beta 21.2 deg L (MEASURED). At 10.62 N m the axial force is 206 N against 24.9 N iris mesh axial.
- The sign flips with stroke and both strokes run. On the +Z stroke the pinned rod lifts the iris flange once T > W_iris / 17.05 m (W_iris not on file).
- Sec. 7 "race in compression for either motor sense" fails on that stroke.

## Verdict: FIX, 3

1. **Engineer.** In H12 (i), DECL and (A), replace "12 x M6 (cap aft face / flange underside, z_F 0)" with "cap M6 threads → bolt shanks, tension → head underside / flange top, z_F 12". In (B) item 6, "hang on" becomes "sit on, face z_F 0". In chain (iv), name the "input sun hub top face, z_F -27.06" under the bushing flange.
2. **Engineer.** Fit H6 "bronze bushing 8/12" becomes "clear bore Ø12, gap 2.0". Strike the Loftsman sec. 5 "with bushing" to match.
3. **Loftsman.** Add the sun thrust, ±206 N at 10.62 N m, to sec. 4 and sec. 7. Smallest edit: make the rod-to-sun joint axially free (double-D slip, no pin) and locate the sun shaft axially in the cap both ways. The alternative is a race keeper >= 206 N up.

## Sign-off on replies

1. **SIGN.** DECL and (A) chain (i) close through the head underside on the flange top, z_F 12, n = +Z under the head (DECLARED). (B) sits on z_F 0. Chain (iv) names the z_F -27.06 face.
2. **SIGN.** Ø12 bore in both files, gap 2.0 to Ø8 (DERIVED). Hex corners Ø9.24 pass Ø12 with 1.38 (DERIVED).
3. **Defect remains, bounded.** The hex slip locks under torque. Flat-contact normal >= 10.62 / 0.00231 = 4597 N; at mu 0.10 (ASSUMED) friction holds 460 N against 206 N (DERIVED). On the T < 0 stroke the rod rides the sun through the 0.30 float (DERIVED) and lifts the iris up to 0.30 when W_iris + 24.9 N < 206 N. Fix: shim the sun float to <= 0.05 (race play), H7 row.

Loose ends:
- Output planets ±68.7 N = 206/3 (DERIVED). This is spider-pin retention and sits outside every weight chain. Does not block.
- Chain (iii) edit: consistent with 5a. Chain (iv) still ends "→ (iii)". The sun shaft left (iii), so (iv) now ends at the output sun hub bottom face z_F -101.17 → washer → output spider → (ii). This is a one-line text edit. It blocks the handoff until made.

## Orchestrator ruling (2026-11-29)

Fix round spent; both remaining items ruled ACCEPTED and applied. Item 3: sun shaft float shimmed to at most 0.05 (Loftsman r6 section 5a line). Chain (iv): now ends output sun hub bottom face z_F -101.17, 1.0 washer, output spider, chain (ii) (fit r6 H12 table). Sub-step 7 closed.
