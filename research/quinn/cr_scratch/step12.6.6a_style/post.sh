#!/bin/bash
# post.sh <part>: STEP export, local neighbour check, GUI renders (serial). Logs in logs/<part>_{export,local,render}.log
cd "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
B="C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin"
LD=research/quinn/cr_scratch/step12.6.6a_style/logs
P=$1
TE_EXPORT_PART=$P "$B/freecadcmd.exe" build_parts/te_export_step.py > $LD/${P}_export.log 2>&1
tr '\r' '\n' < $LD/${P}_export.log | grep -a "TE_EXPORT_OK\|TE_EXPORT_FAIL" | cut -c1-200
TE6A_PART=$P "$B/freecadcmd.exe" tests/probes/probe_te_6a_local.py > $LD/${P}_local.log 2>&1
tr '\r' '\n' < $LD/${P}_local.log | grep -a "TE6A_LOCAL" | cut -c1-200
TE6A_PART=$P "$B/freecad.exe" tests/probes/render_te_6a.py > $LD/${P}_render.log 2>&1
grep -a "TE6A_RENDER" output/topend/renders/12.6.6a/${P}_render_log.txt | cut -c1-200
