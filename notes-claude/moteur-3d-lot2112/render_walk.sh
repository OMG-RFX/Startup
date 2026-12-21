while [ ! -f /tmp/mh/curl/FIN ]; do sleep 10; done
mkdir -p /tmp/mh/walk
PL=$(python3 -c "print(','.join(str(i/16) for i in range(17)))")
GLOW=4.5 GLOWSET=legs CAM="(-2.4,-3.6,1.15)" LOOK="(0,0,0.92)" LENS=48 python3 -I mh_walk.py -- $PL 1080x1080 32 /tmp/mh/walk/main_%02d.png > /tmp/mh/walk.log 2>&1
echo FIN > /tmp/mh/walk/FIN
