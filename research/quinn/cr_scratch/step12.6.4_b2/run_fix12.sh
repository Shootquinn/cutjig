cd "/c/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
FC="/c/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe"; L=research/quinn/cr_scratch/step12.6.4_b2/logs; S=research/quinn/cr_scratch/step12.6.4_b2
for p in cross_pin fastener_heads; do
  STEP8_PD_REBUILD=1 "$FC" build_parts/pd_te_$p.py > $L/pd_te_$p.log 2>&1; echo "te_$p exit $? (fix 1/2 build)" | tee -a $L/exits.txt
  grep -a "STEP8_PD_OK\|TE_B2_RECORD_OK\|STEP8_PD_FAIL\|Error" $L/pd_te_$p.log | cut -c1-200
done
B2_CHECK_PARTS=te_fastener_heads,te_cross_pin "$FC" $S/check_heads_cache.py > $L/check_heads.log 2>&1; echo "check_heads exit $?"; grep -a "B2_HEADS\|Error" $L/check_heads.log | cut -c1-200
B2_PARTS=te_cross_pin,te_fastener_heads B2_RENDER_ONLY=1 "$FC" $S/check_b2.py > $L/render_fix12.log 2>&1; echo "render exit $?"; grep -a "B2_RENDER\|Error" $L/render_fix12.log | cut -c1-200
echo B2_RUN_DONE
