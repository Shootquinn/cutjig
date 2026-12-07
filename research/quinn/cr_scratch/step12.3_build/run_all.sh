#!/bin/bash
# Step 12.3 sub-step 6b: full rebuild (five poses, meshes), the five build controls, then reports and renders. Sentinel: RUN_ALL COMPLETE.
# Each stage logs the python exit code captured straight after the call; any nonzero stage makes the final line
# "RUN_ALL COMPLETE FAIL=<n>" and the script exit 1. Usage: run_all.sh [report_render] (second form skips the builds).
# bash reads this file while it runs: do not edit it during a run.
set -u
S3D="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/sketch3d"
HERE="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step12.3_build"
LOGF="$HERE/run_all.log"
FAIL=0
cd "$S3D"
stage() {   # stage <label> <cmd...>
  local label=$1; shift
  "$@" >> "$LOGF" 2>&1
  local rc=$?
  echo "$(date '+%F %T') $label exit $rc" >> "$LOGF"
  [ $rc -ne 0 ] && FAIL=$((FAIL + 1))
  return 0
}
echo "$(date '+%F %T') RUN_ALL START pid $$ mode ${1:-full}" >> "$LOGF"
if [ "${1:-full}" != "report_render" ]; then
  rm -rf out/controls
  rm -f out/build.log out/fc_stage.log
  stage "main build" python build_sketch3d.py --mesh "$HERE/mesh"
  for c in keys_read drop_row shift_band move_part push_c; do
    stage "control $c" python build_sketch3d.py --control $c
  done
fi
stage report python s3d_report.py
# r2 X2: receiver-seat plan dimensions off jig3d_load.FCStd (freecadcmd exits 0 on exceptions: the JSON is the check)
rm -f out/seat_plan.json
stage seat_plan "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" s3d_seat_plan.py
if [ ! -s out/seat_plan.json ]; then echo "$(date '+%F %T') seat_plan: out/seat_plan.json missing" >> "$LOGF"; FAIL=$((FAIL + 1)); fi
stage render python s3d_render.py "$HERE/mesh"
if [ $FAIL -ne 0 ]; then
  echo "$(date '+%F %T') RUN_ALL COMPLETE FAIL=$FAIL" >> "$LOGF"
  exit 1
fi
echo "$(date '+%F %T') RUN_ALL COMPLETE FAIL=0" >> "$LOGF"
