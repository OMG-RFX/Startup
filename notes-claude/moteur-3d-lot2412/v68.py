# 68 — Tes épaules tombent vers l'avant ? Format JAMAIS TESTÉ : « balance poussée / tirage » (une balance penche du côté POUSSÉE, poids qui tombent, puis la balance se remet à l'horizontale avec le ratio 1:1), puis 3 cartes d'exos en rafale (rowing, tirage visage, élévations arrière). Accent bleu ciel #39B5FF. Rendus 3D pompe (pecs en vert = poussée).
# Sources : Kolber et al. 2009, J Strength Cond Res 23(1):148-57 (déséquilibres de force épaules chez les pratiquants de musculation) ; NSCA Essentials of Strength Training, 4e éd. (équilibre agonistes/antagonistes).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=18.4; ENDT=12.5
css='''#bal{position:absolute;left:0;top:300px;width:850px;height:420px}
#beam{position:absolute;left:105px;top:50px;width:640px;height:14px;border-radius:7px;background:var(--off);transform-origin:320px 7px}
.pan{position:absolute;top:7px;transform-origin:125px 0;width:250px;text-align:center}
.pan .w{margin:0 auto;height:0;border-radius:14px 14px 4px 4px}
.pan .lb{margin-top:10px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:40px}
.pan .str{position:absolute;left:124px;top:0;width:3px;height:90px;background:rgba(242,241,236,.5)}
#pivot{position:absolute;left:395px;top:60px;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-bottom:230px solid rgba(242,241,236,.25)}
#ratio{position:absolute;left:0;top:380px;width:850px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:120px;color:var(--lime);text-shadow:0 0 40px rgba(182,255,59,.5)}
.ex{position:absolute;left:0;width:850px;height:150px;border-radius:24px;background:rgba(242,241,236,.05);border:2px solid rgba(57,181,255,.5);display:flex;align-items:center;gap:26px;padding:0 30px}
.ex .n{font-family:Arch;font-stretch:125%;font-weight:900;font-size:80px;color:var(--acc);width:70px}
.ex .t{font-family:Arch;font-stretch:125%;font-weight:900;font-size:50px;color:var(--off);text-transform:uppercase;white-space:nowrap}
.ex .d{font-family:Mono;font-weight:500;font-size:22px;color:rgba(242,241,236,.6);letter-spacing:2px;margin-top:6px}'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TA POSTURE</div>
 <div class="h" style="font-size:76px;margin-top:22px"><span class="line"><span>Épaules</span></span><span class="line"><span class="acc">en avant&nbsp;?</span></span></div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// ta semaine d'entraînement</div>
 <div id="bal"><div id="pivot"></div>
  <div id="beam"><div class="pan" id="pL" style="left:-125px"><div class="str"></div><div style="height:90px"></div><div class="w" id="wL" style="background:var(--red);width:190px"></div><div class="lb red">POUSSÉE</div></div>
   <div class="pan" id="pR" style="left:515px"><div class="str"></div><div style="height:90px"></div><div class="w" id="wR" style="background:var(--acc);width:190px"></div><div class="lb acc">TIRAGE</div></div></div>
  <div id="ratio">1:1</div></div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// tes 3 tirages</div>
 <div class="ex" id="e1" style="top:60px"><div class="n">1</div><div><div class="t">Rowing</div><div class="d">haltère ou barre · milieu du dos</div></div></div>
 <div class="ex" id="e2" style="top:235px"><div class="n">2</div><div><div class="t">Tirage visage</div><div class="d">poulie haute · arrière d'épaule</div></div></div>
 <div class="ex" id="e3" style="top:410px"><div class="n">3</div><div><div class="t">Élévations arr.</div><div class="d">buste penché · arrière d'épaule</div></div></div>
</div>
<div id="s4" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:80px"><span class="line"><span>Le dos</span></span><span class="line"><span class="acc">rattrape</span></span><span class="line"><span class="lime">les pecs</span></span></div>
</div>'''
cam=[[0,'close',1150,0.95,40,.75],[3.6,'close',1130,1.0,40,.75],
 [3.66,'main',1260,0.75,0,.3],[6.7,'main',1250,0.78,0,.3],
 [6.74,'elev',1280,0.68,120,.25],[9.66,'elev',1270,0.7,120,.25],
 [9.7,'main',1120,0.88,0,.7],[12.45,'main',1100,0.92,0,.7],
 [12.5,'main',1180,0.72,0,.16],[DUR,'main',1180,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<3.66?0.7:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,3.66);
 if(scene($('s2'),t,3.66,6.74,'slide')){ const fall=eb((t-3.8)/.5), eq=eio(cl((t-5.3)/.9));
   $('wL').style.height=(150*cl(fall,0,1.1))+'px'; $('wR').style.height=(40+110*eq)*cl(fall)+'px';
   const ang=-14*cl(fall,0,1.08)*(1-eq) ; $('beam').style.transform=`rotate(${ang}deg)`;
   ['pL','pR'].forEach(id=>$(id).style.transform=`rotate(${-ang}deg)`);
   $('ratio').style.opacity=eo((t-6.0)/.3); $('ratio').style.transform=`scale(${0.7+0.3*cl(eb((t-6.0)/.35),0,1.1)})`; }
 if(scene($('s3'),t,6.74,9.7,'slide')){ [['e1',6.76],['e2',7.4],['e3',8.5]].forEach(([id,st])=>{const k=eb((t-st)/.4);$(id).style.opacity=cl(k);$(id).style.transform=`translateX(${(1-cl(k,0,1.1))*120}px)`;$(id).style.borderColor=t>st&&t<st+0.7?'var(--lime)':'rgba(57,181,255,.5)'}); }
 scene($('s4'),t,9.7,12.5,'zoom');
'''
build(dict(figdir=R+'rendus-3d/pompe',words='/tmp/rf/vx/v18.words.json',accent='#39B5FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 62%,rgba(57,181,255,.10) 0%,transparent 70%),linear-gradient(#080a0e,#0B0B0F 40%,#090b10 60%,#08080a)',
  spot='rgba(57,181,255,.12)',hudl='LABO REPFIX · ÉQUILIBRE',hudr='ÉPAULES',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','close':'close','elev':'elev'},cam=cam,cuts=[3.66,6.74,9.7,12.5],framejs=framejs,renderjs=renderjs),'/tmp/rf/v68')
