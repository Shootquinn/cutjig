# Step 25.5d brief: The Engineer, cutaway animation of the Wolfrom gearbox

Sent by SendMessage to the 25.5b/25.5c Engineer (same persona block and CLAUDE.md lines 5 to 37 as `step25_5b_prompt_engineer_build.md`).

CONTEXT: Quinn asked for "an mp4/gif with the ring gears and spiders cut in half". Model: root `wolfrom_gearbox_16to1.FCStd` (25.5c, 32.0 per band, helix 15.0 deg). No geometry change.

TASK (Step 25.5d):
1. Frames in FreeCAD (GUI macro, saveImage), gearbox bodies only, no back cap. Iso view from above, the same colours as the root PNGs, fixed camera.
2. Cut in half by one view-fixed plane through the axis, front half removed: `wg_ring_housing`, `wg_output_ring`, `wg_carrier_upper`, `wg_carrier_lower`, washer. Whole: both sun halves, three planets, screws that are behind the plane (hide the others).
3. Motion per frame from the tooth counts: sun angle s; carrier s/6; output ring s/16; planet spin about its own pin from the sun/rim A mesh. Rotate the moving cut parts first, then cut, so the cut face stays at the view plane. The housing is cut once.
4. Loop: sun 0 to 720 deg (carrier 120 deg, output ring 45 deg = 10 teeth). The last frame joins the first. About 144 frames at 24 fps (6 s). If a frame costs more than about 5 s, cut the frame count, keep the loop.
5. Spot-check 3 frames for mesh overlap at the pose (common volume 0) before the full run. View frame 0, a middle frame and the last frame.
6. Encode: `wolfrom_gearbox_16to1_cutaway.mp4` (H.264, yuv420p, about 1280 wide) and `wolfrom_gearbox_16to1_cutaway.gif` (about 720 wide, under 20 MB) in the project root. Use ffmpeg if it is on the machine, otherwise Pillow for the GIF and state that the mp4 is not made.

RULES: macro, log and any encode script in `research/quinn/cr_scratch/step25/` (`animate_wolfrom_16.FCMacro`, `animate_wolfrom_16.log`); frames in a `frames_25_5d/` folder there (not committed). Run long jobs in the background with a sentinel line in the log. No .FCBak. Do not commit. Reply in 6 lines or fewer: files, frame count, duration, sizes, the 3-frame check.
