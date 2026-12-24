# 64 — 1 min ou 3 min de repos ? Format : « duel de chronos » (2 anneaux chrono côte à côte qui tournent, 1:00 s'arrête, 3:00 continue) puis « tableau de résultats » (2 colonnes, barres muscle/force qui montent, gagnant tamponné), puis batterie qui se recharge. Accent orange #FF8A1F. Rendus 3D squat (profil puis 3/4).
# Source : Schoenfeld et al. 2016, J Strength Cond Res 30(7):1805-12 (repos 3 min vs 1 min, 8 semaines : + de force au squat/couché et + d'épaisseur musculaire de la cuisse avec 3 min).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=18.3; ENDT=12.5
css='''.duo{position:absolute;left:0;top:300px;width:850px;display:flex;justify-content:space-between}
.ck{width:400px;text-align:center}
.ck svg{width:300px;height:300px}
.ck circle{fill:none;stroke-width:18}
.ck .t{font-family:Arch;font-stretch:125%;font-weight:900;font-size:78px;color:var(--off);margin-top:-205px;height:205px}
.ck .l{font-family:Mono;font-weight:600;font-size:24px;letter-spacing:3px;color:rgba(242,241,236,.6);margin-top:8px}
.vs{position:absolute;left:385px;top:420px;width:80px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:54px;color:var(--acc)}
.col{position:absolute;top:150px;width:395px;height:470px;border-radius:26px;background:rgba(242,241,236,.04);border:2px solid rgba(242,241,236,.14);padding:26px}
.col h3{font-family:Arch;font-stretch:125%;font-weight:900;font-size:64px;color:var(--off)} .col h3.red{color:var(--red)} .col h3.lime{color:var(--lime)}
.row{margin-top:34px}.row b{display:block;font-family:Mono;font-weight:600;font-size:22px;letter-spacing:3px;color:rgba(242,241,236,.6)}
.bar{margin-top:12px;height:44px;border-radius:12px;background:rgba(242,241,236,.08);overflow:hidden}
.bar i{display:block;height:100%;width:0;border-radius:12px}
.stamp{position:absolute;right:22px;bottom:26px;padding:10px 18px;border:5px solid var(--lime);border-radius:12px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:40px;color:var(--lime);transform:rotate(-8deg);white-space:nowrap}
#bat{position:absolute;left:250px;top:330px;width:340px;height:170px;border:8px solid var(--off);border-radius:28px}
#bat:after{content:'';position:absolute;right:-30px;top:48px;width:18px;height:58px;border-radius:0 8px 8px 0;background:var(--off)}
#batf{position:absolute;left:10px;top:10px;bottom:10px;width:0;border-radius:14px;background:var(--lime);box-shadow:0 0 30px rgba(182,255,59,.6)}
#batp{position:absolute;left:0;top:520px;width:850px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:90px;color:var(--lime)}'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>LE DUEL DU REPOS</div>
 <div class="h" style="font-size:80px;margin-top:22px"><span class="line"><span>1 min ou</span></span><span class="line"><span class="acc">3 min&nbsp;?</span></span></div>
 <div class="duo" id="duo"><div class="ck"><svg viewBox="0 0 300 300"><circle cx="150" cy="150" r="130" stroke="rgba(242,241,236,.1)"/><circle id="ra" cx="150" cy="150" r="130" stroke="var(--red)" stroke-linecap="round" transform="rotate(-90 150 150)" stroke-dasharray="817" stroke-dashoffset="817"/></svg><div class="t" id="ta">0:00</div><div class="l">REPOS A</div></div>
 <div class="ck"><svg viewBox="0 0 300 300"><circle cx="150" cy="150" r="130" stroke="rgba(242,241,236,.1)"/><circle id="rb" cx="150" cy="150" r="130" stroke="var(--lime)" stroke-linecap="round" transform="rotate(-90 150 150)" stroke-dasharray="817" stroke-dashoffset="817"/></svg><div class="t" id="tb">0:00</div><div class="l">REPOS B</div></div></div>
 <div class="vs" id="vs">VS</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// étude · 8 semaines</div>
 <div class="col" id="cA" style="left:0"><h3 class="red">1:00</h3>
  <div class="row"><b>MUSCLE</b><div class="bar"><i id="a1" style="background:var(--red)"></i></div></div>
  <div class="row"><b>FORCE</b><div class="bar"><i id="a2" style="background:var(--red)"></i></div></div></div>
 <div class="col" id="cB" style="left:455px"><h3 class="lime">3:00</h3>
  <div class="row"><b>MUSCLE</b><div class="bar"><i id="b1" style="background:var(--lime)"></i></div></div>
  <div class="row"><b>FORCE</b><div class="bar"><i id="b2" style="background:var(--lime)"></i></div></div>
  <div class="stamp" id="stB">GAGNANT</div></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:650px;font-size:19px">Schoenfeld et al. 2016 · J Strength Cond Res</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// entre deux séries</div>
 <div class="h" style="font-size:76px;margin-top:20px"><span class="line"><span>Le repos,</span></span><span class="line"><span class="acc">ça recharge</span></span></div>
 <div id="bat"><div id="batf"></div></div><div id="batp">100%</div>
</div>'''
cam=[[0,'side',1200,0.82,0,.35],[2.4,'side',1190,0.86,0,.35],
 [2.45,'main',1230,0.8,0,.3],[8.8,'main',1215,0.84,0,.3],
 [8.84,'side',1180,0.9,0,.45],[12.45,'side',1170,0.94,0,.45],
 [12.5,'main',1180,0.75,0,.16],[DUR,'main',1180,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<8.84?0.55:(t<12.5?0.85:0.6); const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,2.45)){ const k=cl((t-0.35)/1.9); const sa=Math.min(60,Math.floor(180*k)), sb=Math.floor(180*k);
   $('ta').textContent=Math.floor(sa/60)+':'+String(sa%60).padStart(2,'0'); $('tb').textContent=Math.floor(sb/60)+':'+String(sb%60).padStart(2,'0');
   $('ra').style.strokeDashoffset=817*(1-sa/60); $('rb').style.strokeDashoffset=817*(1-sb/180);
   const d=eb((t-0.15)/.5); $('duo').style.transform=`scale(${0.85+0.15*cl(d,0,1.1)})`; $('duo').style.opacity=cl(d);
   $('vs').style.transform=`scale(${1+0.15*Math.sin(t*10)})`; $('vs').style.opacity=eo((t-0.4)/.3);
   $('ta').style.color=sa>=60?'var(--red)':'var(--off)'; }
 if(scene($('s2'),t,2.45,8.84,'slide')){ 
   [['cA',2.5],['cB',2.7]].forEach(([id,st])=>{const k=eb((t-st)/.45);$(id).style.transform=`translateY(${(1-cl(k,0,1.1))*60}px)`;$(id).style.opacity=cl(k)});
   const g=eo((t-4.9)/1.2), f=eo((t-7.1)/1.0);
   $('a1').style.width=(55*g)+'%'; $('b1').style.width=(82*g)+'%'; $('a2').style.width=(50*f)+'%'; $('b2').style.width=(88*f)+'%';
   const s=eb((t-8.1)/.3); $('stB').style.opacity=cl(s); $('stB').style.transform=`rotate(-8deg) scale(${2-cl(s,0,1.05)})`;
   $('cB').style.borderColor=t>8.1?'var(--lime)':'rgba(242,241,236,.14)'; $('cB').style.boxShadow=t>8.1?'0 0 40px rgba(182,255,59,.25)':'none';
   $('src').style.opacity=eo((t-5.2)/.4); }
 if(scene($('s3'),t,8.84,12.5,'zoom')){ const k=eio(cl((t-9.2)/2.4)); $('batf').style.width=(306*k)+'px'; $('batp').textContent=Math.round(100*k)+'%';
   $('bat').style.borderColor=k>=1?'var(--lime)':'var(--off)'; $('batp').style.transform=`scale(${k>=1?1+0.05*Math.sin(t*12):1})`; }
'''
build(dict(figdir=R+'rendus-3d/squat',words='/tmp/rf/vx/v21.words.json',accent='#FF8A1F',
  bg='radial-gradient(ellipse 60% 32% at 50% 62%,rgba(255,138,31,.10) 0%,transparent 70%),linear-gradient(#0a0908,#0B0B0F 40%,#0b0a09 60%,#08080a)',
  spot='rgba(255,138,31,.12)',hudl='LABO REPFIX · DUEL',hudr='REPOS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.45,8.84,12.5],framejs=framejs,renderjs=renderjs),'/tmp/rf/v64')
