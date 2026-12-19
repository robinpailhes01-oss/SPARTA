#!/bin/bash
cd /home/user/SPARTA
while pgrep -f work/parcours/rendu.sh >/dev/null; do sleep 20; done
n=reel-parcours-jamais-de-zero
python3 tools/reel/assemble_interview.py videos/$n/plan.json videos/$n | tail -12
python3 tools/reel/engine.py videos/$n | tail -1
python3 tools/reel/timeline_check.py videos/$n | tail -4
bash work/render_seb.sh $n && work/finalise.sh $n rushes/finis/parcours
echo P6-FINI
