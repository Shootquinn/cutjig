cd "/c/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
FC="/c/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe"; L=research/quinn/cr_scratch/step12.6.4_b2/logs; S=research/quinn/cr_scratch/step12.6.4_b2
job() { # name, logfile, cmd...
  n=$1; lg=$2; shift 2; t0=$(date +%s); peak=0
  "$@" > $lg 2>&1 & pid=$!
  while kill -0 $pid 2>/dev/null; do
    k=$(tasklist //FI "IMAGENAME eq freecadcmd.exe" //FO CSV //NH 2>/dev/null | awk -F'","' '{gsub(/[^0-9]/,"",$5); if ($5+0>m) m=$5+0} END{print m+0}')
    [ "$k" -gt "$peak" ] && peak=$k; sleep 2
  done
  wait $pid; ec=$?
  echo "$n exit $ec wall $(( $(date +%s)-t0 )) s peak $(awk -v k=$peak 'BEGIN{printf "%.2f", k/1048576}') GB (12.6.5 B3)" | tee -a $L/exits.txt
}
job te_iris_flange $L/pd_te_iris_flange_1265.log env STEP8_PD_REBUILD=1 "$FC" build_parts/pd_te_iris_flange.py
grep -a "STEP8_PD_OK\|TE_B2_RECORD_OK\|STEP8_PD_FAIL\|DIVERGED\|Error\|Traceback" $L/pd_te_iris_flange_1265.log | cut -c1-250
job check_cache $L/check_flange_cache_1265.log env B2_CHECK_PARTS=te_iris_flange "$FC" $S/check_heads_cache.py
grep -a "B2_HEADS\|Error\|Traceback" $L/check_flange_cache_1265.log | cut -c1-250
job render $L/render_1265.log env B2_PARTS=te_iris_flange B2_RENDER_ONLY=1 "$FC" $S/check_b2.py
grep -a "B2_RENDER\|Error\|Traceback" $L/render_1265.log | cut -c1-250
echo B2_RUN_DONE
