#!/usr/bin/env python3
"""Contrôle qualité OBLIGATOIRE avant de poster une vidéo RepFix (moteur cloud).
usage: python3 qa.py video.mp4 [video2.mp4 ...]   -> code 1 si un défaut bloquant
Bloquant : son cassé (paquets empilés / trous), son muet > 0,8 s pendant la vidéo,
flash blanc ou gris (pic de luminosité d'1-3 images), fin figée > 1,5 s,
débit vidéo < 8 Mbps, durées audio/vidéo différentes, pas 1080x1920 30 i/s."""
import subprocess, sys, json, re
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)
def qa(f):
    err=[]; warn=[]
    j=json.loads(sh(f"ffprobe -v error -show_entries stream=codec_type,width,height,avg_frame_rate,bit_rate,duration,start_time -show_entries format=duration -of json '{f}'").stdout)
    s={x['codec_type']:x for x in j['streams']}; D=float(j['format']['duration'])
    v=s.get('video'); a=s.get('audio')
    if not a: err.append("pas de piste audio"); return err,warn
    if (v['width'],v['height'])!=(1080,1920): err.append(f"taille {v['width']}x{v['height']}")
    if v['avg_frame_rate']!='30/1': warn.append(f"fps {v['avg_frame_rate']}")
    if int(v.get('bit_rate',0))<8e6: err.append(f"débit vidéo {int(v.get('bit_rate',0))/1e6:.1f} Mbps < 8")
    if abs(float(a['duration'])-float(v['duration']))>0.15: err.append(f"durée audio {a['duration']} ≠ vidéo {v['duration']}")
    # 1) horodatage audio : paquets empilés ou trous = coupures / sauts entendus sur TikTok
    p=[float(x.strip(',')) for x in sh(f"ffprobe -v error -select_streams a -show_entries packet=pts_time -of csv=p=0 '{f}'").stdout.split() if x.strip(',')]
    d=[b-a_ for a_,b in zip(p,p[1:])]
    piles=sum(1 for x in d if x<0.015); holes=sum(1 for x in d if x>0.05)
    if piles or holes: err.append(f"SON CASSÉ : {piles} paquets empilés, {holes} trous (coupure audio)")
    # 2) silences
    o=sh(f"ffmpeg -nostats -i '{f}' -af silencedetect=n=-42dB:d=0.8 -f null - 2>&1").stdout
    for m in re.finditer(r"silence_start: ([\d.]+)",o):
        t=float(m.group(1))
        if 0.3<t<D-0.8: err.append(f"son muet à partir de {t:.2f} s")
    # 3) flashs : pic de luminosité qui monte et redescend en 1-3 images
    o=sh(f"ffmpeg -nostats -i '{f}' -vf signalstats,metadata=print:key=lavfi.signalstats.YAVG -an -f null - 2>&1").stdout
    y=[float(x) for x in re.findall(r"YAVG=([\d.]+)",o)]
    fl=[]
    for i in range(1,len(y)-1):
        for w in (1,2,3):
            if i+w<len(y) and y[i]-y[i-1]>12 and y[i]-y[i+w]>12 and all(y[k]>y[i-1]+8 for k in range(i,i+w)): fl.append(i/30); break
    if fl: err.append("FLASH à " + ", ".join(f"{t:.2f}s" for t in sorted(set(round(t,2) for t in fl))))
    # 4) fin figée trop longue
    o=sh(f"ffmpeg -nostats -i '{f}' -vf freezedetect=n=0.003:d=1.5 -an -f null - 2>&1").stdout
    for m in re.finditer(r"freeze_start: ([\d.]+)",o): err.append(f"image figée ≥1,5 s à {float(m.group(1)):.2f} s")
    return err,warn
bad=0
for f in sys.argv[1:]:
    e,w=qa(f); bad|=bool(e)
    print(("❌ " if e else "✅ ")+f.split('/')[-1]+("" if not (e or w) else " : "+" | ".join(e+w)))
sys.exit(1 if bad else 0)
