#!/bin/sh
# Lane C3 builds: freecadcmd per part, log per part, exit code and sentinels recorded (exit 0 is not a pass: STEP8_PD_OK and TE_C3_RECORD_OK required).
cd "/c/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
FC="/c/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe"
D=research/quinn/cr_scratch/step12.6.4_c3/logs
for part in "$@"; do
  t0=$(date +%s)
  "$FC" build_parts/pd_$part.py > $D/pd_$part.log 2>&1
  ec=$?
  ok1=$(grep -c "^STEP8_PD_OK" $D/pd_$part.log); ok2=$(grep -c "^TE_C3_RECORD_OK" $D/pd_$part.log); bad=$(grep -c "STEP8_PD_FAIL" $D/pd_$part.log)
  echo "$part exit $ec STEP8_PD_OK $ok1 TE_C3_RECORD_OK $ok2 FAIL $bad $(( $(date +%s) - t0 )) s" | tee -a $D/exits.txt
done
