#!/bin/bash
# planche.sh video.mp4 prefix  -> planches 4 img/s, 10 colonnes
mkdir -p /tmp/rf/pl && rm -f /tmp/rf/pl/$2_*.jpg
ffmpeg -v error -y -i "$1" -vf "fps=4,scale=162:288,tile=10x4" /tmp/rf/pl/$2_%02d.jpg
ls /tmp/rf/pl/$2_*
