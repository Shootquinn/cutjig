cd "/c/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
FC="/c/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe"; L=research/quinn/cr_scratch/step12.6.4_b2/logs/export; mkdir -p $L
GEARS=$(grep -l '"teeth"' parts_cache/topend/*.json | sed 's#.*/##; s#\.json##' | grep -v '^te_sun_shaft$'); GEARS="$GEARS te_sun_shaft"
PLAIN=$(for f in parts_cache/topend/*.FCStd; do b=$(basename $f .FCStd); grep -q '"teeth"' parts_cache/topend/$b.json || echo $b; done)
T0=$(date +%s); n=0
for p in $PLAIN $GEARS; do
  lg=$L/$p.log; t0=$(date +%s); peak=0; last=$t0
  TE_EXPORT_PART=$p "$FC" build_parts/te_export_step.py > $lg 2>&1 & pid=$!
  while kill -0 $pid 2>/dev/null; do
    k=$(tasklist //FI "IMAGENAME eq freecadcmd.exe" //FO CSV //NH 2>/dev/null | awk -F'","' '{gsub(/[^0-9]/,"",$5); if ($5+0>m) m=$5+0} END{print m+0}')
    [ "$k" -gt "$peak" ] && peak=$k
    if [ "$k" -gt 41943040 ]; then taskkill //F //IM freecadcmd.exe >/dev/null 2>&1; echo "KILLED $p at 40 GB"; fi
    now=$(date +%s); if [ $((now-last)) -ge 600 ]; then last=$now; echo "ALIVE $p $((now-t0)) s ws $(awk -v k=$k 'BEGIN{printf "%.2f", k/1048576}') GB"; fi
    sleep 2
  done
  wait $pid; ec=$?; w=$(( $(date +%s)-t0 ))
  s=$(grep -a "TE_EXPORT_OK\|TE_EXPORT_FAIL" $lg | tail -1 | cut -c1-200)
  echo "PART $p exit $ec wall $w s peak $(awk -v k=$peak 'BEGIN{printf "%.2f", k/1048576}') GB :: ${s:-NO SENTINEL}" | tee -a $L/summary.txt
  case "$s" in TE_EXPORT_OK*) n=$((n+1));; *) grep -a "Error\|Traceback" $lg | tail -3 | cut -c1-250; echo "EXPORT_STOP $p"; break;; esac
done
echo "EXPORT_DONE $n parts total $(( $(date +%s)-T0 )) s steps $(ls output/topend/*.step | wc -l)"
