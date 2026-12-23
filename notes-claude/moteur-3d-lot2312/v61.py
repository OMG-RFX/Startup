# 61 — Défi 30 jours ép.3 : 1 minute de gainage par jour (série « défi 30 jours », habillage violet des 53/55). Nouveau : frise des semaines avec tremblement, barres bilan, puis curseur « taux de gras » qui révèle les 6 carrés d'abdos.
# Sources : Vispute et al. 2011, J Strength Cond Res 25(9):2559-64 (6 semaines d'exercices abdominaux : pas de baisse du gras abdominal) ; McGill S. 2010, Strength Cond J 32(3) (gainage = endurance et stabilité du tronc).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=20.2; ENDT=15.38
css='''.wk{display:flex;align-items:center;gap:22px;margin-top:34px}
.wk .n{width:150px;height:150px;border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(242,241,236,.06);border:2px solid rgba(242,241,236,.16);font-family:Mono;font-size:22px;color:rgba(242,241,236,.6)}
.wk .n b{font-family:Arch;font-stretch:125%;font-weight:900;font-size:64px;color:var(--off);line-height:1}
.wk .tx{font-family:Inter;font-weight:800;font-size:46px;color:var(--off);white-space:nowrap}
.st{display:flex;align-items:center;gap:20px;margin-top:30px}
.st .lb{width:330px;font-family:Inter;font-weight:800;font-size:38px;color:var(--off)}
.st .tr{width:440px;height:34px;border-radius:17px;background:rgba(242,241,236,.08);overflow:hidden}
.st .tr i{display:block;height:100%;width:0;border-radius:17px}
#abs{display:grid;grid-template-columns:repeat(2,120px);gap:14px;position:absolute;left:560px;top:250px}
#abs div{height:96px;border-radius:26px;background:rgba(242,241,236,.06);border:2px solid rgba(242,241,236,.14)}
#sl{position:absolute;left:0;top:300px;width:480px;height:14px;border-radius:7px;background:linear-gradient(90deg,var(--lime),#ffd23c,var(--red))}
#kn{position:absolute;top:-23px;width:60px;height:60px;border-radius:30px;background:var(--off);box-shadow:0 0 20px rgba(255,255,255,.6)}
#pct{position:absolute;left:0;top:350px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:120px;color:var(--off);letter-spacing:-3px}'''
html=r'''
<div id="s1" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>DÉFI 30 JOURS · ÉPISODE 3</div>
 <div class="h" style="font-size:116px;margin-top:24px;white-space:nowrap" id="big">1 MIN × 30</div>
 <div class="h" style="font-size:66px;margin-top:6px"><span class="line"><span>de gainage</span></span><span class="line"><span class="acc">par jour&nbsp;?</span></span></div>
</div>
<div id="s2" class="layer" style="top:280px;height:1000px">
 <div class="mono">le journal du défi</div>
 <div class="wk" id="w1"><div class="n">SEM.<b>1</b></div><div class="tx" id="tr1">Tu <span class="red">trembles.</span></div></div>
 <div class="wk" id="w2"><div class="n">SEM.<b>2</b></div><div class="tx">Tu tiens <span class="lime">sans forcer.</span></div></div>
</div>
<div id="s3" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>JOUR 30 · LE BILAN</div>
 <div class="h" style="font-size:76px;margin-top:22px"><span class="line"><span>Après un mois…</span></span></div>
 <div class="st" id="a1"><div class="lb">Tronc solide</div><div class="tr"><i id="i1" style="background:var(--lime)"></i></div></div>
 <div class="st" id="a2"><div class="lb">Abdos visibles</div><div class="tr"><i id="i2" style="background:var(--red)"></i></div></div>
 <div class="h" id="peu" style="font-size:58px;margin-top:40px;color:var(--red)"><span class="line"><span>…si ton ventre</span></span><span class="line"><span>ne fond pas.</span></span></div>
</div>
<div id="s4" class="layer" style="top:280px;height:1000px">
 <div class="mono">ce qui les révèle</div>
 <div class="h" style="font-size:86px;margin-top:10px"><span class="line"><span>Ton taux</span></span><span class="line"><span class="acc">de gras.</span></span></div>
 <div id="sl"><div id="kn"></div></div>
 <div id="pct">22 %</div>
 <div id="abs"><div></div><div></div><div></div><div></div><div></div><div></div></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:610px;font-size:19px">Vispute et al. 2011 · J Strength Cond Res</div>
</div>'''
cam=[[0,'orb',950,0.92,0,1],[2.6,'orb',935,0.98,0,1],
 [2.64,'orb',990,0.86,0,.45],[6.85,'orb',975,0.9,0,.45],
 [6.9,'orb',1000,0.84,0,.4],[12.1,'orb',985,0.88,0,.4],
 [12.14,'orb',1010,0.82,0,.35],[15.34,'orb',1000,0.86,0,.35],
 [15.38,'orb',1120,0.75,0,.16],[DUR,'orb',1120,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ const s=t<6.9?t/6.9:(t<15.38?1-(t-6.9)/8.48:0.5); return 16*cl(s,0,1); }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,2.64)){ const k=eb((t-0.05)/.4); $('big').style.transform=`scale(${0.7+0.3*cl(k,0,1.1)})`; $('big').style.transformOrigin='0 50%'; $('big').style.opacity=cl(k);}
 if(scene($('s2'),t,2.64,6.9,'slide')){ [['w1',2.7],['w2',4.56]].forEach(([id,st])=>{const k=eb((t-st)/.4); $(id).style.opacity=cl(k); $(id).style.transform=`translateX(${(1-cl(k,0,1.1))*-60}px)`;
     $(id).querySelector('.n').style.borderColor=t>st?(id=='w1'?'var(--red)':'var(--lime)'):'rgba(242,241,236,.16)'});
   const sh=t>3.7&&t<4.56?Math.sin(t*90)*6:0; $('tr1').style.transform=`translate(${sh}px,${Math.cos(t*77)*sh*0.5}px)`;
   $('figw').style.marginLeft=(t>3.7&&t<4.56?Math.sin(t*70)*4:0)+'px'; }
 else $('figw').style.marginLeft='0px';
 if(scene($('s3'),t,6.9,12.14,'zoom')){ [['a1','i1',8.08,.88],['a2','i2',9.8,.08]].forEach(([r,i,st,v])=>{const k=eo((t-st)/.8); $(r).style.opacity=eo((t-st+0.2)/.3); $(i).style.width=(100*v*k)+'%'});
   $('peu').style.display=t>10.8?'block':'none'; $('peu').querySelectorAll('.line>span').forEach((s,k)=>{const kk=eo((t-10.85-k*0.08)/.45); s.style.transform=`translateY(${(1-kk)*110}%)`});}
 if(scene($('s4'),t,12.14,15.38,'slide')){ const k=eio((t-12.9)/1.6); const pc=Math.round(22-10*k); $('pct').textContent=pc+' %'; $('kn').style.left=(420*(1-k))+'px';
   $('pct').style.color=pc<=13?'var(--lime)':'var(--off)';
   document.querySelectorAll('#abs div').forEach((d,i)=>{const on=k>(0.25+i*0.12); d.style.background=on?'var(--lime)':'rgba(242,241,236,.06)'; d.style.boxShadow=on?'0 0 26px rgba(182,255,59,.55)':'none'; d.style.borderColor=on?'var(--lime)':'rgba(242,241,236,.14)';});
   $('src').style.opacity=eo((t-13.6)/.4); }
'''
build(dict(figdir=R+'rendus-3d/gainage',words='/tmp/rf/vx/v15.words.json',accent='#B28CFF',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(178,140,255,.09) 0%,transparent 70%),linear-gradient(#0a090d,#0B0B0F 40%,#0d0b11 60%,#08080a)',
  spot='rgba(178,140,255,.13)',hudl='DÉFI 30 JOURS · EP.3',hudr='GAINAGE',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'orb':'orb'},cam=cam,cuts=[2.64,6.9,12.14,15.38],framejs=framejs,renderjs=renderjs),'/tmp/rf/v61')
