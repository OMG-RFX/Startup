# 59 — Le test des pompes avant le 31 décembre. Format JAMAIS TESTÉ : « test + jauge de score » (compteur qui défile, jauge 0 → 40+ avec curseur, électrocardiogramme animé, bulle « ton score » en commentaire). Accent rose-rouge cardio #FF3B6B. Rendus 3D pompe (main/close/elev).
# Source : Yang J. et al. 2019, JAMA Network Open 2(2):e188341 — 1 104 pompiers hommes actifs, suivi 10 ans : ≥ 40 pompes = −96 % d'événements cardiovasculaires vs < 10 pompes.
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=18.9; ENDT=13.85
css='''#ecg{position:absolute;left:60px;top:1250px;width:850px;height:80px;opacity:.55}
#ecg path{fill:none;stroke:var(--acc);stroke-width:4;stroke-linejoin:round;filter:drop-shadow(0 0 8px rgba(255,59,107,.8))}
.cnt{font-family:Arch;font-stretch:125%;font-weight:900;font-size:230px;line-height:.9;color:var(--off);letter-spacing:-6px}
.gauge{position:absolute;left:0;top:250px;width:120px;height:620px;border-radius:60px;background:rgba(242,241,236,.06);border:2px solid rgba(242,241,236,.18);overflow:hidden}
.zone{position:absolute;left:0;right:0;display:flex;align-items:center;justify-content:center;font-family:Mono;font-weight:700;font-size:24px;color:rgba(242,241,236,.75);border-top:2px solid rgba(11,11,15,.6)}
#cur{position:absolute;left:-26px;width:172px;height:8px;border-radius:4px;background:var(--off);box-shadow:0 0 18px #fff}
.lab{position:absolute;left:160px;font-family:Inter;font-weight:800;font-size:40px;color:var(--off);white-space:nowrap}
.lab small{display:block;font-family:Mono;font-weight:500;font-size:20px;letter-spacing:2px;color:rgba(242,241,236,.55);text-transform:uppercase}
#big96{font-family:Arch;font-stretch:125%;font-weight:900;font-size:150px;line-height:.9;color:var(--lime);letter-spacing:-4px;text-shadow:0 0 40px rgba(182,255,59,.45)}
.bub{position:relative;display:inline-flex;align-items:center;gap:18px;margin-top:34px;padding:26px 34px;border-radius:30px 30px 30px 6px;background:var(--off);color:var(--bg);font-family:Inter;font-weight:800;font-size:50px}
.bub .av{width:62px;height:62px;border-radius:31px;background:var(--acc)}
#caret{display:inline-block;width:5px;height:52px;background:var(--bg);margin-left:4px}'''
html=r'''
<svg id="ecg" viewBox="0 0 850 120" preserveAspectRatio="none"><path id="ecgp" d=""/></svg>
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>LE TEST · AVANT LE 31/12</div>
 <div class="h" style="font-size:86px;margin-top:24px"><span class="line"><span>Combien de</span></span><span class="line"><span><span class="acc">pompes</span> d'affilée&nbsp;?</span></span></div>
 <div class="cnt" id="cnt" style="margin-top:30px">00</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>ÉTUDE · JAMA NETW OPEN · 2019</div>
 <div class="h" style="font-size:150px;margin-top:30px;letter-spacing:-5px"><span class="line"><span id="n1104">0</span></span></div>
 <div class="h" style="font-size:62px;margin-top:6px"><span class="line"><span>hommes actifs</span></span></div>
 <div class="mono" id="suiv" style="margin-top:22px;font-size:28px;color:var(--off)">suivis pendant <span class="acc">10 ans</span></div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// ton score · risque cardiaque</div>
 <div class="gauge" id="gg">
  <div class="zone" style="top:0;height:124px;background:var(--lime);color:var(--bg)">40+</div>
  <div class="zone" style="top:124px;height:124px;background:rgba(182,255,59,.45)">31-40</div>
  <div class="zone" style="top:248px;height:124px;background:rgba(255,200,60,.4)">21-30</div>
  <div class="zone" style="top:372px;height:124px;background:rgba(255,120,80,.45)">11-20</div>
  <div class="zone" style="top:496px;height:124px;background:var(--acc);color:var(--bg)">&lt;10</div>
 </div>
 <div id="cur" style="top:0"></div>
 <div class="lab" id="l40" style="top:250px">Plus de 40<small>pompes d'affilée</small></div>
 <div id="r96" style="position:absolute;left:160px;top:345px"><div id="big96">−96&nbsp;%</div><div class="mono" style="font-size:22px;margin-top:8px;color:var(--off)">d'accidents cardiaques</div></div>
 <div class="lab" id="l10" style="top:770px">Moins de 10<small>le groupe à risque</small></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:900px;font-size:19px">Yang et al. 2019 · 1 104 pompiers · vs &lt;10 pompes</div>
</div>
<div id="s4" class="layer" style="top:285px;height:1000px">
 <div class="mono">// à toi</div>
 <div class="h" style="font-size:96px;margin-top:20px"><span class="line"><span>Ton score</span></span><span class="line"><span class="acc" style="font-size:74px">en commentaire</span></span></div>
 <div class="bub" id="bub"><span class="av"></span><span id="typ"></span><span id="caret"></span></div>
</div>'''
cam=[[0,'main',1120,0.86,10,.5],[4.4,'main',1100,0.92,10,.5],
 [4.45,'close',1100,0.8,40,.55],[6.15,'close',1090,0.85,40,.55],
 [6.2,'elev',1120,0.72,170,.35],[12.2,'elev',1110,0.76,170,.35],
 [12.27,'main',1180,0.7,0,.16],[13.8,'main',1180,0.72,0,.16],
 [13.85,'main',1180,0.7,0,.14],[DUR,'main',1180,0.73,0,.14]]
framejs=r'''function FRAME(t,c){ const sp=t<4.45?0.75:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 // électrocardiogramme qui défile (plus rapide pendant l'étude)
 { let d=''; const off=(t*(t>6.2&&t<12.27?260:180))%170; for(let x=-170;x<=1020;x+=170){const b=x-off; d+=(x==-170?'M':'L')+(b)+',60 L'+(b+60)+',60 L'+(b+72)+',40 L'+(b+84)+',60 L'+(b+96)+',60 L'+(b+104)+',10 L'+(b+114)+',112 L'+(b+124)+',60 L'+(b+170)+',60 ';} $('ecgp').setAttribute('d',d);
   $('ecg').style.opacity=t<ENDT?0.55:0; }
 if(scene($('s1'),t,0.0,4.45)){ const n=Math.floor(40*eio(cl((t-0.3)/3.6))); $('cnt').textContent=String(n).padStart(2,'0');
   $('cnt').style.color=n>=40?'var(--lime)':'var(--off)'; $('cnt').style.transform=`scale(${1+0.04*Math.sin(t*18)*(n<40?1:0)})`; }
 if(scene($('s2'),t,4.45,6.2,'slide')){ $('n1104').textContent=Math.floor(1104*eo((t-4.55)/0.9)).toLocaleString('fr-FR'); $('suiv').style.opacity=eo((t-5.1)/.35); }
 if(scene($('s3'),t,6.2,12.27,'zoom')){
   const up=eio((t-6.9)/0.9), down=eio((t-10.9)/0.8); const y=lerp(lerp(600,40,up),560,down);
   $('cur').style.top=(250+y)+'px'; $('cur').style.background=down>0.5?'var(--acc)':(up>0.95?'var(--lime)':'#fff');
   $('l40').style.opacity=eo((t-7.3)/.35)*(1-0.6*down); $('r96').style.opacity=eo((t-8.0)/.35)*(1-0.6*down);
   const p=eb((t-8.0)/.45); $('big96').style.transform=`scale(${0.6+0.4*cl(p,0,1.1)})`;
   $('l10').style.opacity=eo((t-11.0)/.35); $('src').style.opacity=eo((t-8.6)/.4);
   $('gg').style.boxShadow=down>0.5?'0 0 50px rgba(255,59,107,.5)':`0 0 ${40*up}px rgba(182,255,59,.4)`;
   if(t>11.4&&t<11.55) $('rflash').style.opacity=0.25; else $('rflash').style.opacity=0; }
 if(scene($('s4'),t,12.27,13.85,'slide')){ const s='40 💪'; const k=Math.floor(cl((t-12.7)/0.6)*s.length); $('typ').textContent=[...s].slice(0,Math.ceil(k*[...s].length/s.length)).join('');
   $('caret').style.opacity=(Math.floor(t*4)%2)?1:0; const b=eb((t-12.4)/.4); $('bub').style.transform=`scale(${0.7+0.3*cl(b,0,1.1)})`; $('bub').style.opacity=cl(b); }
'''
build(dict(figdir=R+'rendus-3d/pompe',words='/tmp/rf/vx/v14.words.json',accent='#FF3B6B',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,59,107,.08) 0%,transparent 70%),linear-gradient(#0c0809,#0B0B0F 40%,#0d090b 60%,#08080a)',
  spot='rgba(255,59,107,.12)',hudl='LABO REPFIX · LE TEST',hudr='CŒUR + POMPES',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'main':'main','close':'close','elev':'elev'},cam=cam,cuts=[4.45,6.2,12.27,13.85],framejs=framejs,renderjs=renderjs),'/tmp/rf/v59')
