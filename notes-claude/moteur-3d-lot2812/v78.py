# 78 — « Pose ton téléphone : 10 squats avec moi ». Format JAMAIS TESTÉ : interactif « fais-le en même temps » (inspiré winterarc.ios 27/12, 71,9 k) :
# téléphone qui tombe au sol, compteur géant 1→10 calé sur la voix, anneau de 10 crans, mascotte squat synchronisée (3/4 puis profil). Accent aqua #4DFFD2.
# Pas de chiffre ni de conseil santé → pas de source nécessaire.
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=19.4; ENDT=14.4
C=[3.76,4.52,5.4,6.28,7.16,8.16,8.92,9.72,10.6,11.48,12.3]
css='''#cnt{position:absolute;left:0;right:110px;top:300px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:330px;line-height:1;color:var(--acc);letter-spacing:-10px;text-shadow:0 0 60px rgba(77,255,210,.45)}
#ring{position:absolute;left:345px;top:690px;width:280px;height:60px;display:flex;gap:8px;justify-content:center}
.tk{width:22px;height:22px;border-radius:50%;background:rgba(242,241,236,.15);margin-top:18px}
#ud{position:absolute;left:0;right:110px;top:250px;text-align:center}
#phone{position:absolute;left:330px;top:900px;width:150px;height:270px;border-radius:28px;border:8px solid var(--off);background:#15151b}
#phone:after{content:"";position:absolute;left:45px;top:12px;width:44px;height:10px;border-radius:5px;background:var(--off)}
#floor{position:absolute;left:80px;right:560px;top:1225px;height:6px;border-radius:3px;background:rgba(242,241,236,.25)}
.ans{display:inline-flex;align-items:center;justify-content:center;width:300px;height:120px;border-radius:60px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:56px;margin:0 14px}'''
ticks=''.join(f'<div class="tk" id="k{i}"></div>' for i in range(10))
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>MAINTENANT. PAS DEMAIN.</div>
 <div class="h" style="font-size:100px;margin-top:24px"><span class="line"><span>Pose ton</span></span><span class="line"><span>téléphone.</span></span><span class="line"><span class="acc">10 squats</span></span><span class="line"><span>avec moi</span></span></div>
</div>
<div id="s1b" class="full"><div id="phone"></div><div id="floor"></div></div>
<div id="s2" class="full">
 <div id="ud"><span class="chip" id="udc" style="font-size:28px"><span class="dot"></span><span id="udt">EN BAS</span></span></div>
 <div id="cnt">1</div><div id="ring">'''+ticks+'''</div>
</div>
<div id="s3" class="layer" style="top:330px;height:1000px;text-align:center">
 <div class="h" style="font-size:92px"><span class="line"><span>T'as tenu</span></span><span class="line"><span class="acc">le rythme ?</span></span></div>
 <div style="margin-top:60px"><span class="ans" id="a1" style="background:var(--acc);color:#0B0B0F">OUI ✓</span><span class="ans" id="a2" style="background:rgba(242,241,236,.1);color:var(--off)">NON ✗</span></div>
 <div class="mono" id="cm" style="margin-top:40px;font-size:30px;color:var(--off)">// réponds en commentaire</div>
</div>'''
cam=[[0,'main',1180,0.62,150,.95],[3.7,'main',1180,0.64,150,.95],
 [3.74,'main',1150,0.6,0,1],[8.1,'main',1150,0.6,0,1],
 [8.14,'side',1150,0.6,-20,1],[12.1,'side',1150,0.6,-20,1],
 [12.14,'main',1230,0.5,0,.3],[14.35,'main',1230,0.52,0,.3],
 [14.4,'main',1130,0.7,0,.16],[DUR,'main',1130,0.73,0,.16]]
framejs=r'''const CC=%s;
function cidx(t){for(let i=0;i<10;i++){if(t>=CC[i]&&t<CC[i+1])return i}return -1}
function FRAME(t,c){const i=cidx(t); if(i<0) return 0; const ph=(t-CC[i])/(CC[i+1]-CC[i]); return 16*Math.sin(Math.PI*cl(ph));}''' % C
renderjs=r'''
 scene($('s1'),t,0.0,3.7);
 if(scene($('s1b'),t,0.6,3.7)){ const f=cl((t-0.8)/0.55); const land=f>=1; const sq=land?Math.max(0,1-(t-1.35)/.25):0;
   $('phone').style.left='170px'; $('phone').style.top=(land?1010:lerp(780,1010,f*f))+'px'; $('phone').style.opacity=cl((t-0.8)/.12);
   $('phone').style.transform=`rotate(${land?-90:-15-60*f*f}deg) scaleX(${1-0.15*sq})`; $('floor').style.opacity=eo((t-0.9)/.3);}
 const i=cidx(t);
 if(scene($('s2'),t,3.72,12.12,'zoom')){ const n=Math.max(0,i)+1; const k=i<0?1:eb((t-CC[i])/.28);
   $('cnt').textContent=t>=11.48?'10':String(n); $('cnt').style.transform=`scale(${0.55+0.45*cl(k,0,1.15)})`;
   for(let j=0;j<10;j++){const on=j<n; $('k'+j).style.background=on?'var(--acc)':''; $('k'+j).style.boxShadow=on?'0 0 14px var(--acc)':'';}
   const ph=i<0?0:(t-CC[i])/(CC[i+1]-CC[i]); $('udt').textContent=ph<0.5?'EN BAS':'EN HAUT'; $('udc').style.background=ph<0.5?'var(--acc)':'var(--lime)';
   $('sub').style.display='none'; }
 if(scene($('s3'),t,12.12,14.4,'zoom')){ const a=eb((t-12.6)/.35), b=eb((t-12.8)/.35); $('a1').style.transform=`scale(${0.5+0.5*cl(a,0,1.1)})`; $('a2').style.transform=`scale(${0.5+0.5*cl(b,0,1.1)})`;
   $('a1').style.opacity=cl(a); $('a2').style.opacity=cl(b); $('cm').style.opacity=eo((t-13.3)/.3); }
'''
build(dict(figdir='/tmp/mh/squat',words='/tmp/rf/voix/v33.words.json',accent='#4DFFD2',
  bg='radial-gradient(ellipse 60% 32% at 50% 62%,rgba(77,255,210,.10) 0%,transparent 70%),linear-gradient(#070d0c,#0B0B0F 40%,#070e0c 60%,#08080a)',
  spot='rgba(77,255,210,.12)',hudl='LABO REPFIX · EN DIRECT',hudr='SQUATS ×10',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[3.74,8.14,12.14,14.4],framejs=framejs,renderjs=renderjs),'/tmp/rf/v78')
