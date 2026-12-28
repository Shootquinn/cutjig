# Step 22.7 Engineer: gearbox animations

Three GIFs are in the project root. Each passes the done test. Source model: `production/gearbox_R_production.FCStd`, opened and copied in memory; the file is unchanged.

## 1. Files

| GIF (project root) | Frames | Pixels | Bytes | Shown |
|---|---|---|---|---|
| `gearbox_input_stage_2.667to1.gif` | 76 | 900 x 731 | 6,375,286 | input sun 2.667 turns, input cage 1.000 turn |
| `gearbox_series_16to1.gif` | 113 | 900 x 988 | 12,500,616 | rod and input sun 4.00 turns, output spider 0.250 turn |
| `gearbox_psru_mode_2.25to1.gif` | 109 | 900 x 987 | 12,272,295 | input cage 2.25 turns, output spider 1.000 turn |

- Frame time 70 ms. The last frame stays 1.8 s, then the GIF starts again.
- Camera: orthographic, from -y, 30 deg above the horizontal, fixed.
- Cut: ring housing `SOLID010` and back cap `te_backcap` keep the half y > 0.31. The back cap is clipped below z 1695 and is 82 % transparent. GIF 1 has no back cap and no output-stage bodies.
- Transparent plates: `te_spider_in` 72 %; `te_carrier_in_low` and `te_carrier_out_top` 45 % in GIF 2 and GIF 3.
- Hidden: `SOLID004`, `SOLID007`, `te_iris_flange`, `INNER BARREL`, `te_ptfe_washer_bottom`, `te_ptfe_washer_aft`.
- Colours: the five new parts have the build colours. Planets are light blue. Gears and the ring housing are shaded without edge lines.
- Marks (bodies in memory only). Input mark red, output mark blue.
  - GIF 1: red arm on the rod above the spider; blue bar on the top face and rim of `te_spider_in`.
  - GIF 2: red arm on the rod; blue block on the rim and underside of the `te_spider_out` flange. The block moves from 225 deg to 315 deg, across the open front.
  - GIF 3: red bar on the top face and rim of `te_spider_in`; blue block on the `te_spider_out` flange.
- Caption strip (Pillow): ratio, input turns, output turns.

## 2. Speeds

Ring fixed, both stages. Carrier speed = sun speed x S / (S + R). Planet speed about its own axis, in the fixed frame = carrier speed x (1 - R / P). The planet axis also turns about the gearbox axis at carrier speed.

- Input stage: S 60, P 20, R 100. Carrier / sun = 60 / 160 = 0.375. Planet = -4 x carrier.
- Output stage: S 20, P 40, R 100. Carrier / sun = 20 / 120 = 0.16667. Planet = -1.5 x carrier.

Speeds in turns for each turn of the input member (positive = counter-clockwise from above):

| Body | GIF 1, input stage | GIF 2, series | GIF 3, PSRU mode |
|---|---|---|---|
| Input member | input sun | rod, input sun | input cage |
| Rod, input sun `te_sun_in` | 1 | 1 | 2.66667 |
| Input cage (`te_carrier_in_low`, `te_spider_in`) | 0.375 | 0.375 | 1 |
| Input planets, own axis | -1.5 | -1.5 | -4 |
| Output sun `te_sun_out` | not shown | 0.375 | 2.66667 |
| Output spider (`te_spider_out`, `te_carrier_out_top`) | not shown | 0.0625 | 0.44444 |
| Output planets, own axis | not shown | -0.09375 | -0.66667 |
| Ring housing | 0 | 0 | 0 |
| Ratio, input : output | 2.6667 | 16 | 2.25 |

Degrees for each frame step:

| | GIF 1 | GIF 2 | GIF 3 |
|---|---|---|---|
| Steps | 75 | 112 | 108 |
| Input sun | 12.800 | 12.857 | 20.000 |
| Input cage | 4.800 | 4.821 | 7.500 |
| Output spider | | 0.804 | 3.333 |
| Tooth pitches at the input meshes for each step | 1.333 | 1.339 | 2.083 |
| Tooth pitches at the output meshes for each step | | 0.223 | 0.926 |

## 3. Tooth phase

- `phase_check.py`, log `phase_check_log.txt`: one planet of each stage against its sun and the ring, in a 12 mm slab, at carrier angles 0, 1.3, 4.8, 37.7, 123.4 and 360 deg. Overlap 0.000000 mm³ in all 24 pairs.
- Control, planet turned in the wrong direction at carrier 4.8 deg: 93.5 mm³ (input stage), 74.0 mm³ (output stage).
- The three modes use the same relative motion in each stage, so the result applies to all three GIFs.

## 4. Done test

Mark angles come from the mark body placements in FreeCAD, written for each frame in `gifs/gif_frames_run_log.txt`. Numbers from `gifs/make_gifs_log.txt`:

| GIF | Input mark turned | Output mark turned | Input / ratio | Worst error, all frames | Frames | MB | Result |
|---|---|---|---|---|---|---|---|
| Input stage | 960.000 deg (2.6667 turns) | 360.000 deg (1.0000 turn) | 960 / 2.6667 = 360.000 | 0.000000 deg | 76 | 6.38 | PASS |
| Series | 1440.000 deg (4.0000 turns) | 90.000 deg (0.2500 turn) | 1440 / 16 = 90.000 | 0.000044 deg | 113 | 12.50 | PASS |
| PSRU mode | 810.000 deg (2.2500 turns) | 360.000 deg (1.0000 turn) | 810 / 2.25 = 360.000 | 0.000033 deg | 109 | 12.27 | PASS |

- The errors are the 4-decimal rounding of the log.
- Each GIF opens in Pillow. Frame 0, the middle frame and the last frame of each were extracted and examined (`gifs/*_look_f*.png`): caption correct, marks at the logged angles, gears in mesh, cut and transparency as in section 1.

## 5. Problems

1. Tooth motion strobes. The input-stage meshes move 1.33 tooth pitches for each frame in GIF 1 and GIF 2, and 2.08 in GIF 3. The output meshes in GIF 3 move 0.93. By this arithmetic the teeth appear to creep slowly, and in the GIF 3 output stage backward. I did not play the GIFs; I examined still frames only. The marks, cages and planet orbits move correctly. Cause: the brief's output turn with a 120-frame limit. Smooth teeth need less than 0.5 pitch for each frame: about 4 times the frames (file over 15 MB as a GIF, small as an MP4) or a shorter part of the turn. The output stage in GIF 2 (0.22 pitch) is smooth.
2. GIF 3: the blue output mark is behind the gear stack near 0.5 output turn. It is in view at the start and at the end. The caption gives the count.
3. GIF 3 shows a mode that the concept R parts cannot run. In the model the suns are two parts and the hex bore of `te_carrier_in_low` is on the hex boss of `te_sun_out`. In the GIF the cage turns at 1 and the output sun at 2.667, so the bore and the boss turn through each other. This is inside the stack and not in view.
4. The GIFs do not loop without a step. At the last frame the input mark is at 240 deg (GIF 1) and 90 deg (GIF 3) from its start. GIF 2 stops at a quarter output turn.
5. Palette is 80 colours to keep GIF 2 and GIF 3 below 15 MB (128 colours gave 15.9 and 15.5 MB).
6. `te_thrust_washer_out_lo_a` is not in the model (22.5b open item 4). The GIFs show two of the three lower output washers.

## 6. Working files (`gifs/`)

| File | Use |
|---|---|
| `gif_frames.FCMacro` | FreeCAD GUI macro: in-memory copy, cut, marks, placements, `saveImage` 1400 x 1300 |
| `gif_frames_run_log.txt` | Frames log: 298 frames, angles of each group and both marks. `ALL_DONE run 136.2 s` |
| `gif_frames_test_log.txt` | Test frames log |
| `make_gifs.py`, `make_gifs_log.txt` | Pillow: crop, 900 px, caption, GIF, done test. `SENTINEL_GIFS OK` |
| `phase_check.py`, `phase_check_log.txt` | Tooth overlap check. `SENTINEL_PHASE worst overlap 0.000000 mm3, 261.5 s` |
| `dump_bodies.py`, `dump_bodies_log.txt` | Body list with bounding boxes |
| `g1_input_stage/`, `g2_series/`, `g3_psru/` | Frames from FreeCAD |
| `*_test/`, `*_look_f*.png` | Test frames; frames extracted from the GIFs |

SIGNED, The Engineer, 2026-12-28.
