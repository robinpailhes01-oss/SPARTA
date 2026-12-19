#!/bin/bash
cd /home/user/SPARTA
while pgrep -f work/polo/rendu.sh >/dev/null; do sleep 20; done
for n in securite etapes; do
  p=reel-polo-$n; echo "== $p"
  python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p --sans-video 2>&1 | tail -2
  python3 tools/reel/engine.py videos/$p | tail -1
  python3 tools/reel/timeline_check.py videos/$p | tail -2
  bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/polo
done
echo POLO2-FINI
