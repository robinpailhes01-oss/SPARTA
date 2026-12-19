#!/bin/bash
cd /home/user/SPARTA
while pgrep -f "work/polo/rendu[1-4]?.sh" >/dev/null; do sleep 20; done
p=reel-polo-confort; echo "== $p"
python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p --sans-video 2>&1 | tail -2
python3 tools/reel/engine.py videos/$p | tail -1; python3 tools/reel/timeline_check.py videos/$p | tail -2
bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/polo
p=reel-polo-responsable; echo "== $p"
python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p 2>&1 | tail -2
python3 tools/reel/engine.py videos/$p | tail -1; python3 tools/reel/timeline_check.py videos/$p | tail -2
bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/polo
echo POLO5-FINI
