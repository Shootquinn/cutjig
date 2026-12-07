#!/bin/bash
# Step 12.4 sub-step 4: layer, smoke test at capture_end, full rebuild (five poses, meshes), the five build controls,
# reports, renders, DOCX data and DOCX. Each stage logs the exit code captured straight after the call; any nonzero
# stage makes the final line "RUN_ALL COMPLETE FAIL=<n>" and the script exit 1. Usage: run_all.sh [report_render]
# (second form skips the builds). bash reads this file while it runs: do not edit it during a run.
set -u
ROOTD="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
S3D="$ROOTD/research/quinn/sketch3d"
HERE="$ROOTD/research/quinn/cr_scratch/step12.4_build"
LOGF="$HERE/run_all.log"
FAIL=0
cd "$S3D"
stage() {   # stage <label> <cmd...>; EXPECT_RC (default 0) is the passing exit code
  local label=$1; shift
  "$@" >> "$LOGF" 2>&1
  local rc=$?
  echo "$(date '+%F %T') $label exit $rc (expect ${EXPECT_RC:-0})" >> "$LOGF"
  [ $rc -ne ${EXPECT_RC:-0} ] && FAIL=$((FAIL + 1))
  return 0
}
echo "$(date '+%F %T') RUN_ALL START pid $$ mode ${1:-full}" >> "$LOGF"
if [ "${1:-full}" != "report_render" ]; then
  stage "make_layer" python "$HERE/make_layer.py"
  rm -rf out/controls
  rm -f out/build.log out/fc_stage.log
  stage "smoke capture_end" python build_sketch3d.py --poses capture_end --stages solids,clash
  rm -f out/build.log out/fc_stage.log
  stage "main build" python build_sketch3d.py --mesh "$HERE/mesh"
  # keys_read: the T3D-0 gate stops the build with exit 2 (the control firing); the other four build to the sentinel
  EXPECT_RC=2 stage "control keys_read" python build_sketch3d.py --control keys_read
  for c in drop_row shift_band move_part push_c; do
    stage "control $c" python build_sketch3d.py --control $c
  done
fi
stage report python s3d_report.py
# R1-only figures of deleted parts (stabilizer drop bracket, receiver seat) retire with R2
rm -f closeup_top_bracket_b_load.png closeup_top_bracket_c_load.png closeup_bottom_bracket_b_load.png closeup_bottom_bracket_c_load.png   # 6b Y9: one close-up per bracket type
rm -f closeup_stab_bracket_a_load.png closeup_stab_bracket_a_tz.png plan_receiver_seat.png section_screw_c_s_c.png out/seat_plan.json out/tz_distances.json
stage render python s3d_render.py "$HERE/mesh"
stage docx_data python "$HERE/docx_data.py"
stage docx env NODE_PATH="$(npm root -g)" node "$HERE/make_docx.js"
if [ $FAIL -ne 0 ]; then
  echo "$(date '+%F %T') RUN_ALL COMPLETE FAIL=$FAIL" >> "$LOGF"
  exit 1
fi
echo "$(date '+%F %T') RUN_ALL COMPLETE FAIL=0" >> "$LOGF"
