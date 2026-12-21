#!/bin/bash
# Refait les reels d'interventions et Mourad : carte de fin avec le logo seul (décision du 20/12).
cd /home/user/SPARTA
while read p g; do
  echo "== $p"
  python3 tools/reel/engine.py videos/$p | tail -1
  bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/$g
done < work/sans_cta/liste.txt
echo SANS-CTA-FINI
