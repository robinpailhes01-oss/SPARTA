#!/bin/bash
# finalise.sh <projet> <dossier_sortie> : remplace les images noires du tout début par la 1re vraie image, copie le fichier fini.
cd /home/user/SPARTA; p=$1; f=videos/$p/renders/$p-v2-leger.mp4; mkdir -p $2
e=$(ffmpeg -i $f -t 1 -vf blackdetect=d=0.02:pix_th=0.1 -an -f null - 2>&1 | grep -o "black_start:0 black_end:[0-9.]*" | head -1 | cut -d: -f3)
if [ -n "$e" ]; then n=$(python3 -c "print(round($e*30))")
  ffmpeg -v error -i $f -vf "trim=start_frame=$n,setpts=PTS-STARTPTS,tpad=start=$n:start_mode=clone" -c:v libx264 -crf 23 -preset medium -c:a copy -movflags +faststart -y $2/$p.mp4
else cp $f $2/$p.mp4; fi
echo "$p : $n images noires remplacées, $(ffprobe -v error -show_entries format=duration -of csv=p=0 $2/$p.mp4) s"
