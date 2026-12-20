# 52 — Lourd ou léger ? (format « TEAM A ou B » + vote en commentaire, orange, squat)
# Source : Schoenfeld et al. 2015, JSCR 29(10) « Effects of low- vs high-load resistance training… » (18 hommes entraînés, 8 semaines, 8-12 vs 25-35 reps à l'échec : hypertrophie similaire) ; Morton et al. 2016, J Appl Physiol.
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=17.9; ENDT=13.05
css='''.team{position:absolute;top:0;width:395px;height:290px;border-radius:26px;padding:28px;border:3px solid rgba(242,241,236,.25);background:rgba(11,11,15,.55);backdrop-filter:blur(6px)}
.team .n{font-family:Arch;font-stretch:125%;font-weight:900;font-size:86px;color:var(--off);line-height:1.1;letter-spacing:-4px;white-space:nowrap;margin:18px 0 8px}
.bar{position:absolute;bottom:0;width:170px;border-radius:16px 16px 0 0}
.gauge{position:relative;width:840px;height:46px;border-radius:23px;background:linear-gradient(90deg,#2b2b33,#6b6b3b 55%,#FF9F1C 80%,#FF4D3D);overflow:hidden}
#gk{position:absolute;top:-14px;width:8px;height:74px;border-radius:4px;background:#F2F1EC;box-shadow:0 0 20px #fff}'''
html=r'''
<div id="s1" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>T'ES TEAM QUOI&nbsp;?</div>
 <div class="h" style="font-size:72px;margin-top:26px"><span class="line"><span>Lourd ou léger</span></span><span class="line"><span>pour prendre</span></span><span class="line"><span class="acc">du muscle&nbsp;?</span></span></div>
 <div id="tA" class="team" style="top:400px;left:0;border-color:var(--acc)"><div class="mono" style="color:var(--acc)">TEAM LOURD</div><div class="n" id="nA" style="color:var(--acc)">8-12</div><div class="mono" style="font-size:22px">répétitions</div></div>
 <div id="tB" class="team" style="top:400px;left:455px"><div class="mono">TEAM LÉGER</div><div class="n" id="nB">25-35</div><div class="mono" style="font-size:22px">répétitions</div></div>
</div>
<div id="s2" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>ÉTUDE · SCHOENFELD ET AL. · 2015 · JSCR</div>
 <div class="h" style="font-size:66px;margin-top:26px"><span class="line"><span>8 semaines,</span></span><span class="line"><span>pratiquants entraînés</span></span></div>
 <div style="display:flex;gap:60px;margin-top:40px">
  <div><div class="mono" style="color:var(--acc)">groupe lourd</div><div class="h acc" id="cA" style="font-size:150px">0</div><div class="mono" style="font-size:22px">reps / série</div></div>
  <div><div class="mono">groupe léger</div><div class="h" id="cB" style="font-size:150px">0</div><div class="mono" style="font-size:22px">reps / série</div></div>
 </div>
</div>
<div id="s3" class="layer" style="top:280px;height:1000px">
 <div class="mono">résultat · prise de muscle</div>
 <div class="h" style="font-size:80px;margin-top:16px"><span class="line"><span>La même.</span></span></div>
 <div style="position:absolute;left:90px;top:230px;width:660px;height:470px">
  <div id="b1" class="bar" style="left:60px;background:var(--acc);box-shadow:0 0 40px rgba(255,159,28,.5)"></div>
  <div id="b2" class="bar" style="left:430px;background:var(--off)"></div>
  <div id="eq" class="h" style="position:absolute;left:250px;width:160px;text-align:center;top:140px;font-size:150px;color:var(--lime)">=</div>
 </div>
 <div id="fail" class="chip" style="position:absolute;top:740px;left:0;font-size:30px">⚠ SI TU VAS PROCHE DE L'ÉCHEC</div>
</div>
<div id="s4" class="layer" style="top:280px;height:1000px">
 <div class="h" style="font-size:96px"><span class="line"><span>L'effort</span></span><span class="line"><span class="lime">&gt; le poids.</span></span></div>
 <div class="mono" style="margin-top:40px">jauge d'effort</div>
 <div class="gauge" style="margin-top:16px"><div id="gk"></div></div>
 <div style="display:flex;justify-content:space-between;width:840px;margin-top:12px"><span class="mono" style="font-size:20px">facile</span><span class="mono" style="font-size:20px;color:var(--red)">0-2 reps en réserve</span></div>
</div>'''
cam=[[0,"main",1290,0.8,0,.5],[2.3,"main",1280,0.84,0,.5],
 [2.35,'side',1150,0.9,10,.5],[6.45,'side',1130,0.96,10,.5],
 [6.5,'main',1250,0.72,0,.22],[10.35,'main',1250,0.76,0,.22],
 [10.4,'side',1110,0.95,10,1],[13.0,'side',1090,1.03,10,1],
 [13.05,'main',1180,0.7,0,.16],[DUR,'main',1180,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<6.5?0.55:0.4; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,2.35)){ const a=eb((t-0.35)/.45), b=eb((t-0.6)/.45);
   $('tA').style.opacity=cl(a); $('tA').style.transform=`translateX(${(1-cl(a,0,1.2))*-80}px) rotate(${-2*(1-cl(a))}deg)`;
   $('tB').style.opacity=cl(b); $('tB').style.transform=`translateX(${(1-cl(b,0,1.2))*80}px) rotate(${2*(1-cl(b))}deg)`;
   const pulseA=t>0.0&&t<0.6, pulseB=t>0.7&&t<1.2; $('tA').style.boxShadow=pulseA?'0 0 50px rgba(255,159,28,.5)':'none'; $('tB').style.boxShadow=pulseB?'0 0 50px rgba(242,241,236,.35)':'none';}
 if(scene($('s2'),t,2.35,6.5,'slide')){ const ka=eo((t-3.2)/.7), kb=eo((t-4.9)/1.0); $('cA').textContent=Math.round(12*ka); $('cB').textContent=Math.round(35*kb);}
 if(scene($('s3'),t,6.5,10.4,'zoom')){ const k1=eo((t-7.0)/1.0), k2=eo((t-7.2)/1.0); $('b1').style.height=(420*k1)+'px'; $('b2').style.height=(420*k2)+'px';
   const e=eb((t-7.7)/.4); $('eq').style.opacity=cl(e); $('eq').style.transform=`scale(${0.5+0.5*cl(e,0,1.2)})`;
   const f=eb((t-8.85)/.4); $('fail').style.opacity=cl(f); $('fail').style.transform=`scale(${0.7+0.3*cl(f,0,1.15)})`; }
 if(scene($('s4'),t,10.4,13.05,'slide')){ const k=eio((t-10.9)/1.3); $('gk').style.left=(20+790*k)+'px'; }
'''
build(dict(figdir=R+'rendus-3d/squat',words=R+'voix-stock/v7.words.json',accent='#FF9F1C',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(255,159,28,.08) 0%,transparent 70%),linear-gradient(#0b0a08,#0B0B0F 40%,#0f0d0a 60%,#08080a)',
  spot='rgba(255,159,28,.12)',hudl='TEAM LOURD VS LÉGER',hudr='HYPERTROPHIE',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.35,6.5,10.4,13.05],framejs=framejs,renderjs=renderjs),'/tmp/rf/v52')
