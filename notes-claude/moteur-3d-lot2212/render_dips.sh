# dips : 9 images (p 0 -> 1, courbe (1-cos)/2), vues 3/4 (main) et profil (side)
D=$(dirname $0); mkdir -p /tmp/mh/dips
P=(0.0000 0.0381 0.1464 0.3087 0.5000 0.6913 0.8536 0.9619 1.0000)
PL=$(IFS=,; echo "${P[*]}")
for v in main side; do
 if [ $v = main ]; then C="(-2.3,-3.0,1.85)"; L="(0,-0.12,1.2)"; LN=52; else C="(-3.9,-0.35,1.45)"; L="(0,-0.12,1.2)"; LN=50; fi
 CAM="$C" LOOK="$L" LENS=$LN python3 -I $D/mh_dips.py -- $PL 1080x1080 24 /tmp/mh/dips/${v}_%02d.png > /tmp/mh/dips_$v.log 2>&1
done
echo FIN > /tmp/mh/dips/FIN
