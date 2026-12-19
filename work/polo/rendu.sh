#!/bin/bash
# Rend les 8 reels Polo l'un après l'autre (jamais en parallèle : mémoire).
cd /home/user/SPARTA
while pgrep -f work/decembre/rendu3.sh >/dev/null; do sleep 20; done
mkdir -p rushes/finis/polo
for n in securite etapes imposteur peur prix confort responsable prof; do
  p=reel-polo-$n; echo "== $p"
  python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p 2>&1 | tail -3
  python3 tools/reel/engine.py videos/$p | tail -1
  python3 tools/reel/timeline_check.py videos/$p | tail -2
  bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/polo
done
echo POLO-FINI
