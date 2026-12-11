#!/bin/sh
# Lane C3 12.6.5 B3 gear queue: one job at a time; stop on the first job without both sentinels.
cd "/c/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
unset STEP8_PD_REBUILD
for p in "$@"; do
  line=$(powershell -NoProfile -ExecutionPolicy Bypass -File research/quinn/cr_scratch/step12.6.4_c3/run_one.ps1 $p | tr -d '\r')
  echo "QUEUE $line"
  echo "$line" | grep -q "STEP8_PD_OK [1-9].*TE_C3_RECORD_OK [1-9]" || { echo "QUEUE STOP at $p"; exit 1; }
done
echo "QUEUE DONE"
