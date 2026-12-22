# 58 — Le bas des pecs : 3 exos, et c'est le dernier qui marche le mieux. Format JAMAIS TESTÉ : « cartes à débloquer » (liste 1/2/3 avec la n°3 verrouillée jusqu'à la fin = boucle ouverte), accent turquoise #21E6B5, nouvelle pose 3D dips aux barres parallèles (buste penché, bas des pecs en vert).
# Sources : Glass & Armstrong 1997, J Strength Cond Res 11(3):163-167 (développé décliné : activité EMG du faisceau inférieur du grand pectoral > incliné) ; Rodríguez-Ridao et al. 2020, IJERPH 17(19):7339 (activation des faisceaux selon l'inclinaison du banc).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=17.9; ENDT=12.95
css='''.cards{margin-top:26px;display:flex;flex-direction:column;gap:16px}
.cd{position:relative;display:flex;align-items:center;gap:22px;height:112px;border-radius:22px;padding:0 24px;background:rgba(242,241,236,.05);border:2px solid rgba(242,241,236,.14)}
.cd .n{width:72px;height:72px;border-radius:36px;display:flex;align-items:center;justify-content:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:40px;background:rgba(242,241,236,.1);color:var(--off)}
.cd .tx{font-family:Inter;font-weight:800;font-size:38px;color:var(--off);line-height:1.08;white-space:nowrap}
.cd .tx small{display:block;font-family:Mono;font-weight:500;font-size:19px;letter-spacing:2px;color:rgba(242,241,236,.55);text-transform:uppercase;margin-top:4px}
.cd.on{border-color:var(--acc);background:rgba(33,230,181,.08)}
.cd.on .n{background:var(--acc);color:var(--bg)}
.lock{position:absolute;inset:0;border-radius:20px;display:flex;align-items:center;justify-content:center;gap:16px;background:rgba(11,11,15,.82);backdrop-filter:blur(8px);font-family:Mono;font-weight:600;font-size:24px;letter-spacing:3px;color:rgba(242,241,236,.8)}
#best{position:absolute;right:18px;top:-18px;font-family:Mono;font-weight:700;font-size:19px;letter-spacing:2px;background:var(--lime);color:var(--bg);padding:6px 12px;border-radius:6px}
#ret{position:absolute;width:190px;height:190px;border:3px solid var(--acc);border-radius:50%;display:none}
#ret:before,#ret:after{content:'';position:absolute;background:var(--acc)}
#ret:before{left:50%;top:-24px;bottom:-24px;width:3px;margin-left:-1.5px;-webkit-mask:linear-gradient(#000 22px,transparent 22px,transparent calc(100% - 22px),#000 calc(100% - 22px))}
#ret:after{top:50%;left:-24px;right:-24px;height:3px;margin-top:-1.5px;-webkit-mask:linear-gradient(90deg,#000 22px,transparent 22px,transparent calc(100% - 22px),#000 calc(100% - 22px))}
#retl{position:absolute;display:none;width:400px;text-align:center;font-family:Mono;font-weight:600;font-size:21px;letter-spacing:3px;color:var(--acc);white-space:nowrap}'''
html=r'''
<div id="s1" class="layer" style="top:290px;height:900px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>ZONE · BAS DES PECS</div>
 <div class="h" style="font-size:88px;margin-top:24px"><span class="line"><span>Le trait net</span></span><span class="line"><span>sous <span class="acc">tes pecs&nbsp;?</span></span></span></div>
 <div class="mono" id="tz" style="margin-top:24px;font-size:26px;color:var(--off)">3 exos · <span class="lime">le dernier = le plus fort</span></div>
</div>
<div id="s2" class="layer" style="top:290px;height:900px">
 <div class="mono">// le classement · bas des pecs</div>
 <div class="cards">
  <div class="cd" id="c1"><div class="n">1</div><div class="tx">Dips buste penché<small>poids du corps · barres</small></div></div>
  <div class="cd" id="c2"><div class="n">2</div><div class="tx">Écarté poulie haute<small>vers le bas · câbles</small></div></div>
  <div class="cd" id="c3"><div class="n">3</div><div class="tx">Développé décliné<small>banc tête en bas</small></div><div class="lock" id="lk">🔒 &nbsp;LE PLUS EFFICACE</div><div id="best">N°1 · ÉTUDE EMG</div></div>
 </div>
 <div class="mono" id="src" style="margin-top:16px;font-size:20px">Glass &amp; Armstrong 1997 · J Strength Cond Res</div>
</div>
<div id="ret"></div><div id="retl">FAISCEAU INFÉRIEUR</div>'''
cam=[[0,'main',1090,1.0,0,.75],[4.4,'main',1075,1.06,0,.75],
 [4.45,'main',1110,0.95,0,.95],[6.6,'main',1100,0.99,0,.95],
 [6.62,'side',1110,1.15,40,.95],[9.15,'side',1100,1.2,40,.95],
 [9.2,'main',1100,1.08,0,.95],[12.9,'main',1090,1.12,0,.95],
 [12.95,'main',1180,0.8,0,.14],[DUR,'main',1180,0.83,0,.14]]
framejs=r'''function FRAME(t,c){ const ph=(t*0.5)%1; return 7.999*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.03,4.45);
 if(t<4.45) $('tz').style.opacity=eo((t-2.0)/.35);
 if(scene($('s2'),t,4.45,12.95,'slide')){
   [['c1',4.5],['c2',6.64],['c3',9.2]].forEach(([id,st],i)=>{const e=$(id); const k=eo((t-4.55-i*0.12)/.4); e.style.opacity=k; e.style.transform=`translateX(${(1-k)*-60}px)`;
     const on=t>=st&&(i==2||t<[6.64,9.2][i]); e.classList.toggle('on',on); if(on){const p=eb((t-st)/.35); e.style.transform=`scale(${1+0.03*Math.sin(cl(p)*Math.PI)})`}});
   const u=eo((t-9.2)/.35); $('lk').style.opacity=1-u; $('lk').style.transform=`scale(${1+0.2*u})`;
   const b=eb((t-9.55)/.4); $('best').style.opacity=cl(b); $('best').style.transform=`scale(${0.6+0.4*cl(b,0,1.1)})`;
   $('src').style.opacity=eo((t-10.6)/.4);
   const f=t>=9.2&&t<9.35?(1-(t-9.2)/.15):0; $('flash').style.opacity=Math.max(+$('flash').style.opacity||0,f*0.35); }
 const r=$('ret'),rl=$('retl'); const ron=t>=6.62&&t<12.9;
 r.style.display=ron?'block':'none'; rl.style.display=ron?'block':'none';
 if(ron){ const c=camAt(t); const cx=540+c.x+RX[c.seq]*c.s, cy=c.y+RY[c.seq]*c.s; const k=eb((t-(t<9.2?6.62:9.2))/.45);
   r.style.left=(cx-95)+'px'; r.style.top=(cy-95)+'px'; r.style.transform=`scale(${1.6-0.6*cl(k,0,1.1)}) rotate(${t*30}deg)`; r.style.opacity=cl(k)*0.9;
   rl.style.left=(cx-200)+'px'; rl.style.top=(cy+128)+'px'; rl.style.opacity=eo((t-(t<9.2?6.9:9.5))/.3); }
'''
build(dict(figdir='/tmp/mh/dips',words=R+'voix-stock/v6.words.json',accent='#21E6B5',
  bg='radial-gradient(ellipse 60% 32% at 50% 62%,rgba(33,230,181,.08) 0%,transparent 70%),linear-gradient(#080c0b,#0B0B0F 40%,#090c0c 60%,#08080a)',
  spot='rgba(33,230,181,.12)',hudl='LABO REPFIX · CLASSEMENT',hudr='GRAND PECTORAL',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[4.45,6.62,9.2,12.95],framejs=framejs,renderjs=renderjs),'/tmp/rf/v58')
# position du bas des pecs dans l'image (px depuis le centre de l'image), à caler sur les stills
import re
p='/tmp/rf/v58/index.html'; s=open(p).read(); s=s.replace('const DUR=','const RX={"main":RXM,"side":RXS},RY={"main":RYM,"side":RYS};const DUR=',1)
for k,v in dict(RXM='-8',RYM='-66',RXS='5',RYS='-95').items(): s=s.replace(k,v,1)
open(p,'w').write(s)
