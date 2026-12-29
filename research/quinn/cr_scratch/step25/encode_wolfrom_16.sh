#!/bin/sh
# Step 25.5d / 25.9 Engineer: frames_25_5d/f%04d.png (2560 x 2080) to the project-root mp4 and gif. Run from this folder with Git Bash.
# Crop 1480 x 1120 at (540, 360), then scale. 24 fps mp4; the gif runs at 25 fps (4 cs per frame, the GIF time step).
set -e
ROOT="../../../.."
CROP="crop=1480:1120:540:360"
ffmpeg -y -loglevel error -framerate 24 -i frames_25_5d/f%04d.png -vf "$CROP,scale=1280:968:flags=lanczos" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart "$ROOT/wolfrom_gearbox_16to1_cutaway.mp4"
ffmpeg -y -loglevel error -framerate 25 -i frames_25_5d/f%04d.png \
  -vf "$CROP,scale=720:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" \
  -loop 0 "$ROOT/wolfrom_gearbox_16to1_cutaway.gif"
ls -l "$ROOT/wolfrom_gearbox_16to1_cutaway.mp4" "$ROOT/wolfrom_gearbox_16to1_cutaway.gif"
