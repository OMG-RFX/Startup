# vérif 4 angles : 3/4, profil, face, dessus — p=0 (haut) et p=1 (bas)
V=$1; HW=$2; EBX=$3
i=0
for C in "(-3.0,-3.9,1.05)|(0,-1.05,0.28)" "(-4.6,-0.9,0.35)|(0,-0.9,0.3)" "(0,-5.2,0.45)|(0,-1.0,0.3)" "(0.02,-0.9,4.8)|(0,-0.9,0)"; do
 CAM=${C%|*} LOOK=${C#*|} HW=$HW EBX=$EBX LENS=50 python3 -I $(dirname $0)/mh_pompe_mains.py -- 0,1 480x400 12 /tmp/mh/chk/${V}_a${i}_%d.png > /tmp/mh/chk_$V.log 2>&1
 i=$((i+1))
done
