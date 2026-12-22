# rendus 9 images (p 0 -> 1, courbe (1-cos)/2) : pompes mains serrées / écartées, vue de face 3/4
D=$(dirname $0); mkdir -p /tmp/mh/mains
P=(0.0000 0.0381 0.1464 0.3087 0.5000 0.6913 0.8536 0.9619 1.0000)
PL=$(IFS=,; echo "${P[*]}")
V=$1; HW=$2; EBX=$3
CAM="(-1.2,-4.5,1.05)" LOOK="(0,-0.75,0.28)" LENS=60 HW=$HW EBX=$EBX python3 -I $D/mh_pompe_mains.py -- $PL 1080x900 28 /tmp/mh/mains/${V}_%02d.png > /tmp/mh/mains_$V.log 2>&1
echo FIN > /tmp/mh/mains/FIN_$V
