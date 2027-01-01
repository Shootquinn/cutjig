# Step 25.15 follow-up brief: The Engineer, individual STEP placement and the check script gap line

Same persona and CLAUDE.md rules as `step25_15_prompt_engineer_sun_seat_check.md`.

CONTEXT. Your T8 finding: the three STEP files in `wolfrom_prints/individual/` are at model position; the STL files are on the bed. Your second finding: `check_wolfrom_16.py` line 163 holds the sun hub gap in the plate as the fixed value 18.0 - 17.0; the built gap is 0.150.

TASK.
1. `export_individual.FCMacro`: write each STEP from the placed shape (same pose as its STL: centred at 180, 180, lowest face z 0, flange and top plate turned over). Rerun it. Check each STEP read-back: one solid, lowest z 0.000, same bounding box as its STL. The STL files must come out with the same volume and shell count as before.
2. `check_wolfrom_16.py` line 163: read the gap from the built shapes (counterbore radius minus hub radius). Do not rerun the full check (507 s); run that one measurement and put its value in your reply.
3. Add one line to `step25_15_engineer_check.md` for each fix, and correct the README or build record if either names the STEP pose.

RULES. No change to the build macro or the model. No .FCBak. No commits. Do not open Quinn's 3mf or gcode files. Reply in 5 lines or fewer.
