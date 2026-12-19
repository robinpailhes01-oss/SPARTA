#!/bin/bash
cd /home/user/SPARTA
for p in competence veille; do python3 tools/reel/assemble_interview.py videos/reel-parcours-$p/plan.json videos/reel-parcours-$p | grep -E "voulus|m02|m03|m04"; done
for p in competence niveau veille cours-vivants a-fond; do
  n=reel-parcours-$p; python3 tools/reel/engine.py videos/$n | tail -1
  bash work/render_seb.sh $n && work/finalise.sh $n rushes/finis/parcours
done
echo PARCOURS-FINI
