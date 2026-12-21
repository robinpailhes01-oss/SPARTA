#!/bin/bash
# Refait les reels d'interventions et Mourad : carte de fin avec le logo seul (décision du 20/12).
# Reprend où il en était : saute les vidéos déjà refaites (fichier fini plus récent que liste.txt).
cd /home/user/SPARTA
mapfile -t L < work/sans_cta/liste.txt
for it in "${L[@]}"; do
  p=${it% *}; g=${it#* }
  [ rushes/finis/$g/$p.mp4 -nt work/sans_cta/liste.txt ] && { echo "déjà fait $p"; continue; }
  echo "== $p"
  python3 tools/reel/engine.py videos/$p < /dev/null | tail -1
  bash work/render_seb.sh $p < /dev/null && work/finalise.sh $p rushes/finis/$g < /dev/null
done
echo SANS-CTA-FINI
