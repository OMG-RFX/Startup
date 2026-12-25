#!/bin/bash
# mux.sh raw.mp4 voix.mp3 musique.mp3 dur out.mp4 [music_offset]
RAW=$1; V=$2; M=$3; D=$4; OUT=$5; OFF=${6:-0}
ffmpeg -v error -y -i "$RAW" -i "$V" -ss $OFF -i "$M" -filter_complex "[1:a]aresample=48000,highpass=f=70,volume=1.0,apad[v];[2:a]aresample=48000,volume=0.14,afade=t=in:d=0.3,afade=t=out:st=$(echo "$D-1.2"|bc):d=1.2[m];[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:$D,alimiter=limit=0.95[a];[0:v]noise=alls=4:allf=t,format=yuv420p[vv]" -map "[vv]" -map "[a]" -c:v libx264 -preset medium -b:v ${BV:-10M} -maxrate 12M -bufsize 20M -c:a aac -b:a 256k -movflags +faststart -t $D "$OUT"
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,bit_rate,width,height -of compact "$OUT"
