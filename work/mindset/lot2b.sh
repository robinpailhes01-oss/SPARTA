#!/bin/bash
cd /home/user/SPARTA
for p in autoroute excuses responsabilite penseur; do
  n=reel-mindset-$p
  python3 tools/reel/engine.py videos/$n | tail -1
  bash work/render_seb.sh $n
done
echo LOT2-FINI
