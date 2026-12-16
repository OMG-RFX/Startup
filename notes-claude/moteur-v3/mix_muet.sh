#!/bin/bash
# mix_muet.sh MUSIQUE VIDEO SORTIE : vidéo sans voix + phonk en boucle (fondu, -14 LUFS)
M=$1; VID=$2; OUT=$3
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VID")
ffmpeg -loglevel error -y -stream_loop -1 -i "$M" -i "$VID" -filter_complex "[0:a]atrim=0:$DUR,asetpts=N/SR/TB,highpass=f=35,afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($DUR-1.2)"):d=1.2,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]" \
  -map 1:v -map "[a]" -c:v libx264 -preset slow -b:v 9M -maxrate 12M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest "$OUT"
