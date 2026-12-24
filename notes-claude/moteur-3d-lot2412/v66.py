# 66 — Une nuit blanche, et ton muscle se construit moins. Format JAMAIS TESTÉ : « horloge de nuit » (réveil digital qui défile 01:00 → 06:00, lune, ciel étoilé), puis « compteur qui chute » (-18 % en rouge, jauge de fabrication du muscle qui descend), puis « chantier de nuit » (frise 23h → 7h avec blocs RÉPARATION / CONSTRUCTION qui se remplissent). Accent indigo #7B6CFF, palette nuit. Rendus 3D gainage (caméra en orbite).
# Source : Lamon et al. 2021, Physiological Reports 9(1):e14660 (une nuit sans sommeil : synthèse des protéines musculaires −18 % le lendemain).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=16.1; ENDT=10.3
css='''#stars{position:absolute;inset:0}
.st{position:absolute;border-radius:50%;background:#fff}
#moon{position:absolute;left:720px;top:760px;width:150px;height:150px;border-radius:50%;box-shadow:-34px 18px 0 0 #E8E4FF;filter:drop-shadow(0 0 30px rgba(123,108,255,.7))}
#clock{margin-top:60px;display:inline-block;padding:26px 40px;border-radius:26px;background:rgba(123,108,255,.1);border:3px solid rgba(123,108,255,.55);font-family:Mono;font-weight:700;font-size:150px;color:#E8E4FF;letter-spacing:4px;text-shadow:0 0 30px rgba(123,108,255,.9)}
#hrs{margin-top:26px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:64px;color:var(--acc)}
#big{font-family:Arch;font-stretch:125%;font-weight:900;font-size:260px;line-height:1;color:var(--red);letter-spacing:-10px;text-shadow:0 0 50px rgba(255,77,61,.45);margin-top:10px}
#gw{position:absolute;left:0;top:430px;width:850px}
#gw b{font-family:Mono;font-weight:600;font-size:22px;letter-spacing:3px;color:rgba(242,241,236,.65)}
.gb{margin-top:14px;height:56px;border-radius:16px;background:rgba(242,241,236,.08);overflow:hidden;position:relative}
.gb i{position:absolute;left:0;top:0;bottom:0;border-radius:16px}
#gtag{position:absolute;right:16px;top:10px;font-family:Mono;font-weight:700;font-size:26px;color:var(--bg)}
#tl{position:absolute;left:0;top:250px;width:850px}
.hr{display:flex;justify-content:space-between;font-family:Mono;font-weight:600;font-size:22px;color:rgba(242,241,236,.6);letter-spacing:2px}
.blk{margin-top:18px;height:84px;border-radius:18px;background:rgba(242,241,236,.05);border:2px solid rgba(242,241,236,.12);position:relative;overflow:hidden}
.blk i{position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,rgba(123,108,255,.5),var(--lime))}
.blk span{position:absolute;left:22px;top:22px;font-family:Inter;font-weight:800;font-size:34px;color:var(--off);white-space:nowrap}'''
stars=''.join(f'<div class="st" style="left:{(i*197)%1080}px;top:{(i*331)%1300+60}px;width:{2+(i%3)}px;height:{2+(i%3)}px"></div>' for i in range(46))
html=r'''<div id="stars">'''+stars+r'''</div><div id="moon"></div>
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc);color:#fff"><span class="dot" style="background:#fff"></span>TA NUIT</div>
 <div class="h" style="font-size:78px;margin-top:22px"><span class="line"><span>Tu dors 5 h</span></span><span class="line"><span class="acc">et tu t'entraînes&nbsp;?</span></span></div>
 <div id="clock">01:00</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// le lendemain d'une nuit blanche</div>
 <div id="big">-0%</div>
 <div id="gw"><b>FABRICATION DE MUSCLE</b><div class="gb"><i id="g1" style="width:100%;background:var(--lime)"></i><span id="gtag">100</span></div></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:560px;font-size:19px">Lamon et al. 2021 · Physiological Reports</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:72px"><span class="line"><span>Le chantier</span></span><span class="line"><span class="acc">c'est la nuit</span></span></div>
 <div id="tl"><div class="hr"><span>23H</span><span>2H</span><span>5H</span><span>7H</span></div>
  <div class="blk"><i id="k1"></i><span>Réparation des fibres</span></div>
  <div class="blk"><i id="k2"></i><span>Construction du muscle</span></div>
  <div class="blk"><i id="k3"></i><span>Recharge pour la séance</span></div></div>
</div>'''
cam=[[0,'orb',1180,0.8,0,.35],[2.66,'orb',1170,0.84,0,.35],
 [2.7,'orb',1240,0.75,0,.3],[7.68,'orb',1230,0.78,0,.3],
 [7.72,'orb',1250,0.75,0,.4],[10.25,'orb',1240,0.78,0,.4],
 [10.3,'orb',1180,0.72,0,.14],[DUR,'orb',1180,0.75,0,.14]]
framejs=r'''function FRAME(t,c){ return 16*cl(t/10.3,0,1); }'''
renderjs=r'''
 const night=t<ENDT; $('stars').style.display=$('moon').style.display=night?'block':'none';
 document.querySelectorAll('.st').forEach((s,i)=>{s.style.opacity=(0.25+0.6*Math.abs(Math.sin(t*1.3+i)))*(night?1:0)});
 $('moon').style.opacity=eo(t/.6)*(1-cl((t-2.5)/.3)); $('moon').style.transform=`translateY(${Math.sin(t*0.8)*8}px)`;
 if(scene($('s1'),t,0.0,2.7)){ const m=Math.floor(300*cl((t-0.4)/2.0)); const h=1+Math.floor(m/60); $('clock').textContent=String(h>6?6:h).padStart(2,'0')+':'+String(h>=6?0:m%60).padStart(2,'0');
   const k=eb((t-0.25)/.45); $('clock').style.transform=`scale(${0.8+0.2*cl(k,0,1.1)})`; $('clock').style.opacity=cl(k); }
 if(scene($('s2'),t,2.7,7.72,'slide')){ const k=eo((t-5.3)/0.9); const v=Math.round(18*k); $('big').textContent=t<5.3?'-??%':'-'+v+'%';
   $('big').style.transform=`scale(${1+0.06*Math.sin(cl((t-5.3)/0.9)*Math.PI)})`;
   $('g1').style.width=(100-v)+'%'; $('g1').style.background=v>2?'var(--red)':'var(--lime)'; $('gtag').textContent=100-v; $('src').style.opacity=eo((t-6)/.4);
   $('rflash').style.opacity=(t>6.2&&t<6.4)?0.18*(1-(t-6.2)/.2):0; }
 if(scene($('s3'),t,7.72,10.3,'zoom')){ [['k1',7.9],['k2',8.5],['k3',9.1]].forEach(([id,st])=>{$(id).style.width=(100*eio(cl((t-st)/1.0)))+'%'}); }
'''
build(dict(figdir=R+'rendus-3d/gainage',words='/tmp/rf/vx/v20.words.json',accent='#7B6CFF',
  bg='radial-gradient(ellipse 80% 40% at 50% 20%,rgba(123,108,255,.18) 0%,transparent 70%),linear-gradient(#0b0a1a,#0B0B14 45%,#08080f 70%,#060609)',
  spot='rgba(123,108,255,.14)',hudl='LABO REPFIX · NUIT',hudr='SOMMEIL',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'orb':'orb'},cam=cam,cuts=[2.7,7.72,10.3],framejs=framejs,renderjs=renderjs),'/tmp/rf/v66')
