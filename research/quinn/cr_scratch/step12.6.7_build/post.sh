#!/bin/bash
# 12.6.7 build post chain for the top ring (serial): sharp edges, motor envelopes, neighbours, check STEP refresh, GUI renders. Logs in logs/post_*.log
cd "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
B="C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin"
D=research/quinn/cr_scratch/step12.6.7_build
"$B/freecadcmd.exe" $D/top_ring_sharp.py > $D/logs/post_sharp.log 2>&1;  tr '\r' '\n' < $D/logs/post_sharp.log | grep -a "TOP_RING_SHARP" | cut -c1-200
"$B/freecadcmd.exe" $D/check_top_ring_motors.py > $D/logs/post_motors.log 2>&1; tr '\r' '\n' < $D/logs/post_motors.log | grep -a "TOP_RING_MOTORS" | cut -c1-200
"$B/freecadcmd.exe" $D/check_top_ring_neigh.py > $D/logs/post_neigh.log 2>&1; tr '\r' '\n' < $D/logs/post_neigh.log | grep -a "TOP_RING_NEIGH" | cut -c1-200
"$B/freecadcmd.exe" research/quinn/cr_scratch/step12.6.6a_style/refresh_top_ring_check_step.py > $D/logs/post_checkstep.log 2>&1; tr '\r' '\n' < $D/logs/post_checkstep.log | grep -a "TOP_RING_CHECK_STEP" | cut -c1-200
"$B/freecad.exe" tests/probes/render_top_ring_gui.FCMacro > $D/logs/post_render.log 2>&1; tr '\r' '\n' < $D/logs/post_render.log | grep -a "TOP_RING_GUI_RENDER_OK\|TOP_RING_GUI_RENDER_FAIL" | cut -c1-200
echo POST_DONE
