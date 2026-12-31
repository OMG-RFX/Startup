import subprocess, json, os, sys
L='/home/user/v29/lib'
IR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ir-petite-salle.wav')
def run(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
    return r.stdout+r.stderr
def bg(d, segs, dur):
    """segs: list of dict(src, ss, t0, t1, fx='', zoom=1.0, punch=True) ; src None => color"""
    ins=[];fl=[];k=0
    for s in segs:
        L_=s['t1']-s['t0']
        if s.get('src') is None:
            fl.append(f"color=c={s.get('color','0x0B0B0F')}:s=1080x1920:r=30:d={L_:.3f},format=yuv420p,setsar=1[v{k}]")
        else:
            ins.append(f"-ss {s['ss']} -t {L_+0.2:.3f} -i '{s['src']}'")
            i=len(ins)-1; z=s.get('zoom',1.0)
            p="+0.07*exp(-9*t)" if s.get('punch',True) else ""
            fx=s.get('fx','')
            fl.append(f"[{i}:v]fps=30,scale=w='1080*({z}{p})':h=-2:eval=frame,crop=1080:1920,trim=duration={L_:.3f},setpts=PTS-STARTPTS{(','+fx) if fx else ''},format=yuv420p,setsar=1[v{k}]")
        k+=1
    cat=''.join(f'[v{j}]' for j in range(k))+f"concat=n={k}:v=1:a=0[out]"
    run(f"ffmpeg -v error -y {' '.join(ins)} -filter_complex \"{';'.join(fl)};{cat}\" -map '[out]' -t {dur} -c:v libx264 -crf 12 -preset fast {d}/bg.mp4")
def mux(d, dur, sfx, music_ss=0.0, mvol="0.16", out='final.mp4', voice_delay=0.0, music=f'{L}/musique-trap-elevenlabs.mp3', reverb=0.14, pitch=1.0):
    """sfx: list of (name,t,vol)"""
    ins=[f"-i {d}/bg.mp4", f"-framerate 30 -i {d}/ov/%04d.png", f"-i {d}/voix.mp3", f"-ss {music_ss} -stream_loop 1 -i {music}", f"-i {IR}"]
    fl=[f"[0:v][1:v]overlay=0:0,noise=alls=6:allf=t,format=yuv420p[vv]",
        # 31/12 VOIX (Jean : « écho bizarre, on dirait qu'on est loin ») : fini le débruiteur + la porte (afftdn/agate) qui
        # hachaient la voix et la rendaient « isolée ». Chaîne propre : corps (120 Hz), moins de carton (350 Hz), présence (3,5 kHz),
        # de-esser, compresseur doux, puis une PETITE pièce stéréo (IR 0,45 s, ~14 %) pour que la voix sonne « dans la pièce ».
        f"[2:a]aresample=48000,"+(f"rubberband=pitch={pitch}:formant=preserved," if pitch!=1.0 else "")+"highpass=f=70,equalizer=f=120:t=q:w=0.8:g=2,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2.5,deesser=i=0.4,acompressor=threshold=0.12:ratio=3:attack=5:release=80:makeup=2,volume=0.8,aformat=channel_layouts=stereo,asplit[vd][vw];[vw][4:a]afir=dry=0:wet=1,volume="+str(reverb)+f"[vr];[vd][vr]amix=inputs=2:normalize=0,adelay={int(voice_delay*1000)}|{int(voice_delay*1000)},apad,asetpts=N/SR/TB[vo]",
        f"[3:a]aresample=48000,volume='{mvol}':eval=frame,afade=t=in:d=0.05,afade=t=out:st={dur-0.6}:d=0.6,asetpts=N/SR/TB[mu]"]
    mix=['[vo]','[mu]']
    for j,(n,t,v) in enumerate(sfx):
        ins.append(f"-i {L}/{n}.mp3"); idx=len(ins)-1; ms=int(t*1000)
        fl.append(f"[{idx}:a]aresample=48000,volume={v},adelay={ms}|{ms},apad,asetpts=N/SR/TB[s{j}]"); mix.append(f'[s{j}]')
    # 31/12 : le son est rendu À PART en WAV (horloge échantillon par échantillon), contrôlé, PUIS assemblé.
    # Avant, tout passait dans une seule commande : sur fr-04 et fr-05 (30/12) l'horodatage audio s'est empilé
    # -> voix coupée net au milieu de la vidéo sur TikTok/Insta.
    fl.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0,atrim=0:{dur},asetpts=N/SR/TB,loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000,asetpts=N/SR/TB,apad,atrim=0:{dur}[a]")
    afl=[x for x in fl if not x.startswith('[0:v]')]
    ains=ins[:1]+['-f lavfi -i anullsrc=r=48000:cl=mono:d=0.1']+ins[2:]  # garde les index des entrées
    run(f"ffmpeg -v error -y {' '.join(ains)} -filter_complex \"{';'.join(afl)}\" -map '[a]' -ac 2 -ar 48000 -c:a pcm_s16le {d}/mix.wav")
    sd=float(run(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {d}/mix.wav").strip().split()[0])
    if abs(sd-dur)>0.05: print('ERREUR durée son',sd,'≠',dur); raise SystemExit(1)
    run(f"ffmpeg -v error -y -i {d}/bg.mp4 -framerate 30 -i {d}/ov/%04d.png -i {d}/mix.wav -filter_complex \"{fl[0]}\" -map '[vv]' -map 2:a -c:v libx264 -preset medium -b:v 10M -maxrate 12M -bufsize 20M -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -t {dur} {d}/{out}")
    r=subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'qa.py'),f'{d}/{out}'],capture_output=True,text=True); print(r.stdout.strip())
    if r.returncode: print('QA ÉCHOUÉ : ne pas poster cette vidéo, corriger puis relancer'); raise SystemExit(1)
def check(f):
    o=run(f"ffprobe -v error -show_entries stream=codec_type,bit_rate,start_time,width,height -show_entries format=duration,size -of json {f}")
    j=json.loads(o.split('\n',)[0] if False else o[o.index('{'):])
    lo=run(f"ffmpeg -nostats -i {f} -af ebur128=peak=true -f null - 2>&1 | tail -12")
    I=[l for l in lo.split('\n') if 'I:' in l or 'Peak:' in l]
    s={x['codec_type']:x for x in j['streams']}
    print(f, 'dur',j['format']['duration'],'size MB',round(int(j['format']['size'])/1e6,1),'vbr Mbps',round(int(s['video']['bit_rate'])/1e6,2),'a_start',s['audio']['start_time'],'v_start',s['video']['start_time'],[l.strip() for l in I])
def planche(f,outp,fps=4,cols=10):
    run(f"ffmpeg -v error -y -i {f} -vf fps={fps},scale=216:384,tile={cols}x{6} {outp}_%02d.jpg")
