#!/bin/bash
cd /home/user/SPARTA
for p in temoignage-naila temoignage-juliette temoignage-mahe reel-aca-nutrition temoignage-julien-cqp temoignage-franck; do
  echo "== $p"; python3 tools/reel/assemble_interview.py videos/$p/plan.json videos/$p 2>&1 | grep -E "^m[0-9]|mots|edl|Error|error" | tail -20
done
echo ASSEMBLE-FINI
