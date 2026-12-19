#!/bin/bash
cd /home/user/SPARTA
for n in diplome ia technique; do python3 tools/reel/assemble_interview.py videos/reel-dec-$n/plan.json videos/reel-dec-$n --sans-video | grep -E "mots|^m0"; done
for n in energie reseaux sens satisfaire; do python3 tools/reel/assemble_interview.py videos/reel-dec-$n/plan.json videos/reel-dec-$n | grep -E "mots|^m0"; done
for n in diplome energie salle-seule ia technique reseaux sens satisfaire; do
  p=reel-dec-$n; echo "== $p"; python3 tools/reel/engine.py videos/$p | tail -1
  python3 tools/reel/timeline_check.py videos/$p | tail -3
  bash work/render_seb.sh $p && work/finalise.sh $p rushes/finis/decembre
done
echo DECEMBRE-FINI
