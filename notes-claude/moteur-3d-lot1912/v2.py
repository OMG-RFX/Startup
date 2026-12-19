import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=15.6; ENDT=10.45
css='''.card{position:absolute;top:0;width:370px;height:300px;border-radius:22px;padding:26px;background:rgba(242,241,236,.05);border:2px solid rgba(242,241,236,.25)}
.card .big{font-family:Arch;font-stretch:125%;font-weight:900;font-size:120px;line-height:1}
.bar{position:absolute;bottom:0;width:150px;border-radius:14px 14px 0 0}
.step{display:flex;align-items:center;gap:22px;margin-top:22px;font-family:Inter;font-weight:800;font-size:40px;color:var(--off)}
.step b{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Mono;font-size:28px;background:rgba(242,241,236,.1);color:var(--off)}'''
html=r'''
<div id="s1" class="layer" style="top:280px">
 <div class="mono" style="margin-bottom:22px">// ce qu'on entend partout</div>
 <div class="h" style="font-size:82px"><span class="line"><span>Les pompes,</span></span><span class="line"><span>c'est pour les</span></span><span class="line"><span class="acc">débutants&nbsp;?</span></span></div>
</div>
<div id="s2" class="layer" style="top:280px;height:1100px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>ÉTUDE · CALATAYUD ET AL. · 2015</div>
 <div id="cA" class="card" style="top:90px;left:0;border-color:var(--lime)"><div class="mono" style="color:var(--lime)">A</div><div class="h" style="font-size:52px;margin-top:20px">Pompes</div><div class="mono" style="font-size:20px;margin-top:14px">poids du corps</div></div>
 <div id="vs" class="h" style="position:absolute;top:190px;left:380px;width:90px;text-align:center;font-size:58px;color:var(--acc)">VS</div>
 <div id="cB" class="card" style="top:90px;left:470px;width:380px"><div class="mono">B</div><div class="h" style="font-size:40px;margin-top:20px;letter-spacing:-1px">Développé<br>couché</div><div class="mono" style="font-size:20px;margin-top:14px">barre</div></div>
 <div class="mono" id="cond" style="position:absolute;top:430px;left:0;font-size:22px">même effort musculaire (emg) · 5 semaines</div>
</div>
<div id="s3" class="layer" style="top:280px;height:1100px">
 <div class="mono">résultat · force max</div>
 <div class="h" style="font-size:82px;margin-top:20px"><span class="line"><span>Mêmes gains</span></span><span class="line"><span class="lime">de force.</span></span></div>
 <div style="position:absolute;left:110px;top:300px;width:640px;height:560px">
  <div id="b1" class="bar" style="left:60px;background:var(--lime);box-shadow:0 0 40px rgba(182,255,59,.5)"></div>
  <div id="b2" class="bar" style="left:430px;background:var(--off)"></div>
  <div id="eq" class="h" style="position:absolute;left:250px;width:140px;text-align:center;font-size:150px;color:var(--acc)">=</div>
  <div class="mono" style="position:absolute;left:30px;width:210px;text-align:center;top:575px;color:var(--lime)">pompes</div>
  <div class="mono" style="position:absolute;left:400px;width:210px;text-align:center;top:575px">couché</div>
 </div>
</div>
<div id="s4" class="layer" style="top:280px">
 <div class="h" style="font-size:72px"><span class="line"><span>Ton poids de corps</span></span><span class="line"><span class="lime">suffit…</span></span></div>
 <div class="chip" style="margin-top:26px;background:var(--acc)">SI TU PROGRESSES ↑</div>
 <div id="steps" style="margin-top:6px">
  <div class="step"><b>1</b>Tempo lent</div><div class="step"><b>2</b>Pieds surélevés</div><div class="step"><b>3</b>Élastique ou lest</div></div>
</div>'''
cam=[[0,'main',1030,1.0,30,1],[1.8,'main',1010,1.08,30,1],
 [1.85,'close',1090,0.82,0,1],[5.3,'close',1070,0.9,0,1],
 [5.35,'main',1120,0.8,0,.18],[8.05,'main',1120,0.84,0,.18],
 [8.1,'elev',1120,0.86,40,1],[10.4,'elev',1100,0.94,40,1],
 [10.45,'main',1180,0.7,0,.16],[DUR,'main',1180,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const ph=(t*0.5)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.03,1.85);
 if(scene($('s2'),t,1.85,5.35,'slide')){ const a=eb((t-2.1)/.5), b=eb((t-3.4)/.5);
   $('cA').style.transform=`translateY(${(1-cl(a,0,1.2))*80}px)`; $('cA').style.opacity=cl(a); $('cB').style.transform=`translateY(${(1-cl(b,0,1.2))*80}px)`; $('cB').style.opacity=cl(b);
   $('vs').style.opacity=eo((t-3.0)/.3); $('vs').style.transform=`scale(${1+0.15*Math.sin(t*6)})`; $('cond').style.opacity=eo((t-4.4)/.4);}
 if(scene($('s3'),t,5.35,8.1,'zoom')){ const k1=eo((t-5.5)/1.1), k2=eo((t-5.75)/1.1);
   $('b1').style.height=(480*k1)+'px'; $('b2').style.height=(480*k2)+'px'; const e=eb((t-6.9)/.4); $('eq').style.top='150px'; $('eq').style.opacity=cl(e); $('eq').style.transform=`scale(${0.5+0.5*cl(e,0,1.2)})`;}
 if(scene($('s4'),t,8.1,10.45,'slide')){ document.querySelectorAll('#steps .step').forEach((s,i)=>{const k=eo((t-8.6-i*0.35)/.35); s.style.opacity=k; s.style.transform=`translateX(${(1-k)*-40}px)`; const on=t>8.6+i*0.35; s.querySelector('b').style.background=on?'var(--lime)':'rgba(242,241,236,.1)'; s.querySelector('b').style.color=on?'#0B0B0F':'#F2F1EC';});}
'''
build(dict(figdir=R+'rendus-3d/pompe',words=R+'voix-stock/v2.words.json',accent='#6EC1FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(110,193,255,.08) 0%,transparent 70%),linear-gradient(#08090c,#0B0B0F 40%,#0b0d11 60%,#08080a)',
  spot='rgba(110,193,255,.12)',hudl='A VS B · ÉTUDE',hudr='POMPES',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'main':'main','close':'close','elev':'elev'},cam=cam,cuts=[1.85,5.35,8.1,10.45],framejs=framejs,renderjs=renderjs),'/tmp/rf/v2')
