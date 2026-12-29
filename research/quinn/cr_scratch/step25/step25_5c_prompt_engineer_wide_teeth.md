TASK (Step 25.5c), same persona, same rules and same CLAUDE.md text as `step25_5b_prompt_engineer_build.md`.

Quinn, 2026-12-28, on the 25.5b model: "use the extra height to thicken up the gears so the bevel angle isn't as steep". He asked for herringbone to get room for wider teeth; the 47.39 saved is to be spent on tooth width.

Change the 25.5b model, same tooth counts (20/40/20/100/80, three planets), same transverse module 2.0, same interfaces:
- Tooth width 32.0 per band (two halves of 16.0), up from 16.0, on both bands (rim A with the sun and fixed ring; rim B with the output ring).
- Helix angle 15.0 deg, down from 21.5. Overlap ratio per half goes from 0.50 to 0.68 (b tan(beta) / (pi m_t)). Normal module 2.0 cos(15 deg).
- Stack the added 32 upward from the cap floor; every z above the output ring floor plate moves. The stack stays under the drill bevel underside (z 1820.39) with the clearance you had to the present parts; state the new stack against 102.50.
- Keep the one-piece output ring if the planets still enter both rings at one radius; keep the split sun. Lengthen the pins, posts, sun halves and screws to suit. Give the new rod length needed.
- If the housing M6 height (z 1767.49) now lands in the fixed-ring teeth, move the tooth band or the lip so the screws miss the teeth, and say what you did.

Rerun the build, both renders and checks C1 to C6. Overwrite the four root files (`wolfrom_gearbox_16to1.FCStd`, `.step`, `_section.png`, `_iso.png`); look at both images. Keep the macro and check script names; the 16.0 and 21.5 values become parameters at the top of the macro. Update `step25_5b_engineer_build_record.md` in place (50 lines or fewer) with the new numbers. Do not commit. No .FCBak in the root.

Reply with 10 lines or fewer: new stack and margin, each check pass or fail, rod length, and anything that did not fit.
