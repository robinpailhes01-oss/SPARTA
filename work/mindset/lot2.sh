#!/bin/bash
# Lot 2 : réassemble « penseur » (coupe allongée), puis moteur + rendu des 5 reels, sans musique.
cd /home/user/SPARTA
python3 tools/reel/assemble_interview.py videos/reel-mindset-penseur/plan.json videos/reel-mindset-penseur
for p in le-pire autoroute excuses responsabilite penseur; do
  n=reel-mindset-$p
  python3 tools/reel/engine.py videos/$n | tail -1
  bash work/render_seb.sh $n
done
echo LOT2-FINI
