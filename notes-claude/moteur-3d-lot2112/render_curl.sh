mkdir -p /tmp/mh/curl
P=(0.0000 0.0096 0.0381 0.0843 0.1464 0.2222 0.3087 0.4025 0.5000 0.5975 0.6913 0.7778 0.8536 0.9157 0.9619 0.9904 1.0000)
for v in main side; do
 if [ $v = main ]; then C="(-1.6,-3.0,1.5)"; L="(0,0,1.1)"; LN=50; else C="(-3.5,-0.25,1.3)"; L="(0,-0.05,1.15)"; LN=58; fi
 PL=$(IFS=,; echo "${P[*]}")
 GLOW=4.5 GLOWSET=biceps CAM="$C" LOOK="$L" LENS=$LN python3 -I mh_curl.py -- $PL 1080x1080 40 /tmp/mh/curl/${v}_%02d.png > /tmp/mh/curl_$v.log 2>&1
done
echo FIN > /tmp/mh/curl/FIN
