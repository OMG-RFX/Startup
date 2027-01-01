#!/usr/bin/env python3
"""Contrôle OBLIGATOIRE de la voix (ajouté le 01/01 après la vidéo de Jean : deux voix mélangées au début puis plus de voix).
usage : python3 -I verif-voix.py video.mp4 script.txt [--source clip_source.mp4]
- transcrit le son final (faster-whisper small, pip install faster-whisper) et le compare au texte prévu :
  ❌ si moins de 75 % des lettres du script sont retrouvées dans le bon ordre (voix cassée, coupée, dédoublée ou manquante)
  ❌ si le dernier mot entendu arrive bien avant la fin prévue (voix qui s'arrête en route)
- --source : ❌ si la vidéo/clip d'origine contient DÉJÀ une voix (sinon on parle par-dessus une autre voix)
Vidéo sans voix : ne pas lancer ce contrôle (mais lancer quand même --source si on y ajoute une voix plus tard)."""
import sys,subprocess,re,difflib,unicodedata
import numpy as np
from faster_whisper import WhisperModel
def pcm(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)/32768
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return re.findall(r"[a-z0-9]+",t)
a=sys.argv[1:]; src=None
if '--source' in a: i=a.index('--source'); src=a[i+1]; del a[i:i+2]
vid,scr=a[0],a[1]; attendu=norm(open(scr).read())
m=WhisperModel('small',device='cpu',compute_type='int8'); err=[]
if src:
    segs,info=m.transcribe(pcm(src),vad_filter=True,beam_size=3); txt=' '.join(s.text for s in segs)
    if len(norm(txt))>=4 and info.language_probability>0.5: err.append(f"la source contient déjà une voix ({info.language}) : « {txt[:120]} »")
segs,info=m.transcribe(pcm(vid),language='fr' if '--en' not in sys.argv else 'en',beam_size=3); segs=list(segs)
entendu=norm(' '.join(s.text for s in segs))
A=''.join(attendu); E=''.join(entendu)
sm=difflib.SequenceMatcher(None,A,E,autojunk=False); ok=sum(b.size for b in sm.get_matching_blocks())
r=ok/max(1,len(A))  # lettres du script retrouvées dans l'ordre (tolère les fautes de transcription)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',vid],capture_output=True,text=True).stdout)
fin=max([s.end for s in segs if norm(s.text)] or [0])
if r<0.75: err.append("voix cassée, dédoublée ou manquante")
if fin<dur-6: err.append(f"plus de voix après {fin:.1f} s (vidéo de {dur:.1f} s)")
for s in segs: print(f"  {s.start:5.1f}-{s.end:5.1f} {s.text}")
print(('❌ ' if err else '✅ ')+vid+f' : {r:.0%} du script entendu'+(' ; '+' ; '.join(err) if err else ''))
sys.exit(1 if err else 0)
