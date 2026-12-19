#!/bin/bash
cd /home/user/SPARTA
for n in diplome energie salle-seule ia technique reseaux sens satisfaire; do
  echo "== reel-dec-$n"; python3 tools/reel/assemble_interview.py videos/reel-dec-$n/plan.json videos/reel-dec-$n | grep -E "^m[0-9]|mots"
done
echo ASSEMBLE-FINI
