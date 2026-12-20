# 51 — Courbatures = bonne séance ? (MYTHE OU VÉRITÉ n°2, rouge, gainage en orbite)
# Source : Schoenfeld & Contreras 2013 (Strength Cond J, « Is postexercise muscle soreness a valid indicator of muscular adaptations? ») ; effet de la répétition (Nosaka & Clarkson).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=15.6; ENDT=10.38
css='''.row{display:flex;align-items:center;gap:22px;margin-top:26px;font-family:Inter;font-weight:800;font-size:44px;color:var(--off)}
.row b{min-width:84px;height:84px;border-radius:20px;display:flex;align-items:center;justify-content:center;font-family:Arch;font-stretch:125%;font-size:46px}
#gr{position:absolute;left:0;top:300px;width:850px;height:520px}
#gr text{font-family:Mono;font-size:22px;letter-spacing:2px;fill:rgba(242,241,236,.55)}'''
html=r'''
<div id="s1" class="layer" style="top:280px">
 <div class="chip" style="background:var(--red);color:#fff"><span class="dot" style="background:#fff"></span>MYTHE OU VÉRITÉ · N°2</div>
 <div class="h" style="font-size:80px;margin-top:30px"><span class="line"><span>Pas de courbatures</span></span><span class="line"><span class="red">= séance ratée&nbsp;?</span></span></div>
 <div class="mono" style="margin-top:18px">// ce que tout le monde croit</div>
</div>
<div id="s2" class="full">
 <div id="stamp" class="h" style="position:absolute;left:0;right:150px;top:640px;text-align:center;font-size:220px;color:var(--red);letter-spacing:-8px;text-shadow:0 0 60px rgba(255,77,61,.6)">FAUX</div>
 <div id="stampb" style="position:absolute;left:170px;width:570px;top:600px;height:310px;border:14px solid var(--red);border-radius:20px"></div>
</div>
<div id="s3" class="layer" style="top:280px">
 <div class="chip"><span class="dot"></span>SOURCE · SCHOENFELD & CONTRERAS · 2013</div>
 <div class="mono" style="margin-top:28px">les courbatures viennent surtout…</div>
 <div class="row" id="r1"><b style="background:var(--lime);color:var(--bg)">✓</b>d'un mouvement nouveau</div>
 <div class="row" id="r2"><b style="background:rgba(255,77,61,.18);color:var(--red);border:3px solid var(--red)">✗</b><span id="r2t">pas d'un muscle qui grossit</span></div>
</div>
<div id="s4" class="layer" style="top:280px;height:900px">
 <div class="h" style="font-size:70px"><span class="line"><span>Elles disparaissent.</span></span><span class="line"><span class="lime">Tu progresses.</span></span></div>
 <svg id="gr" viewBox="0 0 850 520">
  <line x1="40" y1="460" x2="830" y2="460" stroke="rgba(242,241,236,.25)" stroke-width="3"/>
  <path id="pr" d="M40 90 C 180 120, 260 330, 420 400 S 700 450, 830 452" fill="none" stroke="#FF4D3D" stroke-width="10" stroke-linecap="round"/>
  <path id="pl" d="M40 430 C 200 410, 330 330, 480 260 S 720 150, 830 110" fill="none" stroke="#B6FF3B" stroke-width="12" stroke-linecap="round" style="filter:drop-shadow(0 0 14px rgba(182,255,59,.7))"/>
  <text x="40" y="500">S1</text><text x="430" y="500">S4</text><text x="790" y="500">S8</text>
  <text id="lr" x="560" y="430" style="fill:#FF4D3D">COURBATURES</text>
  <text id="ll" x="560" y="90" style="fill:#B6FF3B">MUSCLE</text>
 </svg>
</div>'''
cam=[[0,'orb',940,0.9,0,1],[2.05,'orb',925,0.96,0,1],
 [2.1,'orb',960,0.86,0,.25],[2.78,'orb',960,0.86,0,.25],
 [2.8,'orb',1000,0.92,0,.55],[6.5,'orb',985,0.98,0,.55],
 [6.55,'orb',1150,0.8,0,.2],[10.33,'orb',1150,0.84,0,.2],
 [10.38,'orb',1120,0.75,0,.16],[DUR,'orb',1120,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ return 16*(0.5-0.5*Math.cos(t/9*Math.PI*2)); }'''
renderjs=r'''
 scene($('s1'),t,0.03,2.1);
 if(scene($('s2'),t,2.1,2.8,'zoom')){const k=eb((t-2.12)/.22); const sc=`scale(${2.2-1.2*cl(k,0,1.2)}) rotate(-8deg)`; $('stamp').style.transform=$('stampb').style.transform=sc; $('stamp').style.opacity=$('stampb').style.opacity=cl((t-2.11)/.08);}
 let rf=0; {const d=t-2.15; if(d>=0&&d<.2) rf=.35*(1-d/.2)} $('rflash').style.opacity=rf;
 if(scene($('s3'),t,2.8,6.55,'slide')){ const a=eb((t-3.9)/.45), b=eb((t-5.1)/.45);
   $('r1').style.opacity=cl(a); $('r1').style.transform=`translateX(${(1-cl(a,0,1.1))*-60}px) scale(${1+0.05*Math.max(0,1-Math.abs(t-4.3)*3)})`;
   $('r2').style.opacity=cl(b); $('r2').style.transform=`translateX(${(1-cl(b,0,1.1))*-60}px)`;
   $('r2t').style.textDecoration=t>5.9?'line-through':'none'; $('r2t').style.textDecorationColor='#FF4D3D'; $('r2t').style.textDecorationThickness='6px';}
 if(scene($('s4'),t,6.55,10.38,'zoom')){ for(const [id,st] of [['pr',6.8],['pl',7.6]]){const p=$(id); const L=p.getTotalLength(); const k=eio((t-st)/1.6); p.style.strokeDasharray=L; p.style.strokeDashoffset=L*(1-k);}
   $('lr').style.opacity=eo((t-8.0)/.4); $('ll').style.opacity=eo((t-8.9)/.4);}
'''
build(dict(figdir=R+'rendus-3d/gainage',words=R+'voix-stock/v8.words.json',accent='#FF4D3D',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(255,77,61,.08) 0%,transparent 70%),linear-gradient(#0a090b,#0B0B0F 40%,#100c0d 60%,#08080a)',
  spot='rgba(255,90,70,.12)',hudl='MYTHE OU VÉRITÉ',hudr='COURBATURES · N°2',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'orb':'orb'},cam=cam,cuts=[2.1,2.8,6.55,10.38],framejs=framejs,renderjs=renderjs),'/tmp/rf/v51')
