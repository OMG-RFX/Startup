# 67 — Créatine : la phase de charge, obligatoire ? Format JAMAIS TESTÉ : « course de réservoirs » (tampon MYTHE, puis 2 réservoirs CHARGE 20 g/j vs 3 g/j qui se remplissent à 2 vitesses sur un compteur de jours J1 → J28 et finissent au même niveau, ligne d'arrivée), puis « série de jours » (calendrier 28 cases cochées une à une). Accent or #FFC23C. Rendus 3D curl haltères (profil).
# Sources : Hultman et al. 1996, J Appl Physiol 81(1):232-7 (3 g/j ≈ même saturation musculaire qu'une charge de 20 g/j, atteinte en ~28 jours) ; Kreider et al. 2017, ISSN Position Stand, JISSN 14:18.
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=17.7; ENDT=12.0
css='''#stamp{position:absolute;left:330px;top:230px;padding:14px 30px;border:8px solid var(--red);border-radius:16px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:110px;color:var(--red);transform:rotate(-10deg);white-space:nowrap}
#day{position:absolute;right:0;top:-6px;font-family:Mono;font-weight:700;font-size:40px;color:var(--acc)}
.tk{position:absolute;top:90px;width:300px;height:470px;border-radius:30px;border:5px solid rgba(242,241,236,.7);overflow:hidden;background:rgba(242,241,236,.04)}
.tk i{position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(0deg,#d99a12,var(--acc))}
.tk b{position:absolute;left:0;right:0;top:84px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:56px;color:var(--off);z-index:2;text-shadow:0 3px 12px rgba(0,0,0,.8)}
.tk em{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-family:Mono;font-style:normal;font-weight:700;font-size:28px;color:var(--bg);z-index:2}
#fin{position:absolute;left:0;top:156px;width:770px;border-top:4px dashed var(--lime)}
#finl{position:absolute;left:350px;top:120px;font-family:Mono;font-weight:700;font-size:22px;color:var(--lime);letter-spacing:2px}
#cal{display:grid;grid-template-columns:repeat(7,104px);gap:14px;margin-top:40px}
.cd{height:86px;border-radius:14px;border:2px solid rgba(242,241,236,.15);display:flex;align-items:center;justify-content:center;font-family:Mono;font-weight:700;font-size:26px;color:rgba(242,241,236,.5)}'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>CRÉATINE</div>
 <div class="h" style="font-size:76px;margin-top:22px"><span class="line"><span>Phase de</span></span><span class="line"><span class="acc">charge&nbsp;?</span></span></div>
 <div id="stamp">MYTHE</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// réserve de créatine des muscles</div><div id="day">J1</div>
 <div id="finl">SATURÉ</div><div id="fin"></div>
 <div class="tk" style="left:40px"><i id="tA"></i><b>20 g/j</b><em>CHARGE</em></div>
 <div class="tk" style="left:470px"><i id="tB"></i><b>3 g/j</b><em>SANS CHARGE</em></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:600px;font-size:19px">Hultman et al. 1996 · ISSN 2017</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:70px"><span class="line"><span>Le secret&nbsp;:</span></span><span class="line"><span class="acc">tous les jours</span></span></div>
 <div id="cal">'''+''.join(f'<div class="cd" id="c{i}">{i}</div>' for i in range(1,29))+r'''</div>
</div>'''
cam=[[0,'side',1010,0.95,60,.8],[3.68,'side',990,1.03,60,.8],
 [3.72,'side',1250,0.7,0,.25],[9.24,'side',1240,0.72,0,.25],
 [9.28,'side',1300,0.65,0,.3],[11.95,'side',1290,0.68,0,.3],
 [12.0,'side',1120,0.72,0,.16],[DUR,'side',1120,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<3.72?0.7:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,3.72)){ const k=eb((t-2.72)/.25); $('stamp').style.opacity=t>2.72?cl(k):0; $('stamp').style.transform=`rotate(-10deg) scale(${2.2-1.2*cl(k,0,1.05)})`; }
 if(scene($('s2'),t,3.72,9.28,'slide')){ const d=cl((t-3.9)/3.6); const day=1+Math.round(27*d); $('day').textContent='J'+day;
   const a=cl(day/6), b=cl(day/28); $('tA').style.height=(a*100*0.86)+'%'; $('tB').style.height=(b*100*0.86)+'%';
   $('fin').style.opacity=$('finl').style.opacity=eo((t-3.8)/.4); $('src').style.opacity=eo((t-4.4)/.4);
   if(t>7.6){ document.querySelectorAll('.tk').forEach(e=>{e.style.borderColor='var(--lime)';e.style.boxShadow='0 0 30px rgba(182,255,59,.35)'}) } else document.querySelectorAll('.tk').forEach(e=>{e.style.borderColor='rgba(242,241,236,.7)';e.style.boxShadow='none'}); }
 if(scene($('s3'),t,9.28,12.0,'zoom')){ for(let i=1;i<=28;i++){ const on=t>9.5+i*0.07; const e=$('c'+i); e.style.background=on?'var(--acc)':'transparent'; e.style.color=on?'var(--bg)':'rgba(242,241,236,.5)'; e.style.borderColor=on?'var(--acc)':'rgba(242,241,236,.15)'; } }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/vx/v22.words.json',accent='#FFC23C',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,194,60,.09) 0%,transparent 70%),linear-gradient(#0b0a07,#0B0B0F 40%,#0b0a08 60%,#08080a)',
  spot='rgba(255,194,60,.12)',hudl='LABO REPFIX · MYTHE',hudr='CRÉATINE',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'side':'side'},cam=cam,cuts=[3.72,9.28,12.0],framejs=framejs,renderjs=renderjs),'/tmp/rf/v67')
