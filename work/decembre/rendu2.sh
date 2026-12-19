#!/bin/bash
cd /home/user/SPARTA
while pgrep -f work/decembre/rendu.sh >/dev/null; do sleep 20; done
for n in diplome ia technique; do
  p=reel-dec-$n; echo "== $p"
  python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p --sans-video | grep -E "mots" 
  python3 tools/reel/engine.py videos/$p | tail -1
  python3 tools/reel/timeline_check.py videos/$p | tail -2
  bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/decembre
done
echo RENDU2-FINI
