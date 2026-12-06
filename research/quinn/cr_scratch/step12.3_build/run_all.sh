#!/bin/bash
# Step 12.3 sub-step 4: full rebuild (five poses, meshes), then the five build controls. Sentinel: RUN_ALL COMPLETE.
set -u
S3D="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/sketch3d"
HERE="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step12.3_build"
LOGF="$HERE/run_all.log"
cd "$S3D"
echo "$(date '+%F %T') RUN_ALL START pid $$" >> "$LOGF"
rm -rf out/controls
rm -f out/build.log out/fc_stage.log
python build_sketch3d.py --mesh "$HERE/mesh" >> "$LOGF" 2>&1
echo "$(date '+%F %T') main build exit $?" >> "$LOGF"
for c in keys_read drop_row shift_band move_part push_c; do
  python build_sketch3d.py --control $c >> "$LOGF" 2>&1
  echo "$(date '+%F %T') control $c exit $?" >> "$LOGF"
done
echo "$(date '+%F %T') RUN_ALL COMPLETE" >> "$LOGF"
