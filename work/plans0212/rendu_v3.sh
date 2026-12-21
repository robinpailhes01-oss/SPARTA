#!/bin/bash
# Retours de Robin du 21/12 : les 6 vidéos Académie, puis la suite du lot « logo seul ».
cd /home/user/SPARTA
while pgrep -f "assemble_interview.py" >/dev/null; do sleep 15; done
for p in temoignage-franck temoignage-julien-cqp; do
  python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p --seulement-broll < /dev/null 2>&1 | grep -E "edl|rror"
done
for p in temoignage-naila temoignage-juliette temoignage-mahe reel-aca-nutrition temoignage-julien-cqp temoignage-franck; do
  echo "== $p"
  python3 tools/reel/engine.py videos/$p < /dev/null | tail -1
  bash work/render_seb.sh $p < /dev/null && work/finalise.sh $p rushes/finis/academie-temoignages < /dev/null
done
echo ACADEMIE-V3-FINI
bash work/sans_cta/rendu.sh < /dev/null
