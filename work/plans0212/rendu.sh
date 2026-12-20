#!/bin/bash
cd /home/user/SPARTA
for p in temoignage-naila temoignage-juliette temoignage-mahe reel-aca-nutrition temoignage-julien-cqp temoignage-franck; do
  echo "== $p"; bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/academie-temoignages
done
echo RENDU-FINI
