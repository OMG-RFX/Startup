# 71 — Combien de séries par semaine pour tes pecs ? Format JAMAIS TESTÉ : « jauge à paliers » (compteur qui défile, puis barre de 12 crans qui monte : 0-4 rouge « PEU », 5-9 ambre, 10+ vert « NETTEMENT PLUS »), puis « semainier » (7 jours, les séries s'empilent jusqu'à 10) + question fermée en commentaire (idée languedemuscu) et « avec ton pote » (idée winterarc.ios). Accent jaune #FFD23F. Rendus 3D pompe (pecs en vert, vue 3/4 puis gros plan).
# Source : Schoenfeld, Ogborn & Krieger 2017, J Sports Sci 35(11):1073-82 (méta-analyse dose-réponse : ≥ 10 séries/semaine/muscle → plus d'hypertrophie que < 5).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=15.8; ENDT=11.0
css='''#roll{font-family:Arch;font-stretch:125%;font-weight:900;font-size:230px;color:var(--acc);letter-spacing:-8px;line-height:1;margin-top:30px;text-shadow:0 0 40px rgba(255,210,63,.4)}
#num{font-family:Arch;font-stretch:125%;font-weight:900;font-size:190px;color:var(--off);letter-spacing:-6px;line-height:1;margin-top:20px;white-space:nowrap}
#num small{font-family:Mono;font-size:30px;letter-spacing:3px;color:rgba(242,241,236,.6);margin-left:16px}
#seg{display:flex;gap:10px;margin-top:30px}
.sg{width:58px;height:110px;border-radius:10px;background:rgba(242,241,236,.08)}
#zl{position:relative;height:60px;margin-top:16px}
.zz{position:absolute;top:0;font-family:Mono;font-weight:700;font-size:24px;letter-spacing:2px;white-space:nowrap}
#big2{margin-top:40px}
#wk{display:flex;gap:14px;margin-top:50px;align-items:flex-end;height:330px}
.dc{width:104px;display:flex;flex-direction:column-reverse;align-items:center;gap:8px}
.dc b{font-family:Mono;font-weight:700;font-size:26px;color:rgba(242,241,236,.6);margin-top:8px}
.st{width:84px;height:44px;border-radius:10px;background:var(--acc);opacity:0}
#cnt{position:absolute;right:0;top:0;font-family:Mono;font-weight:700;font-size:44px;color:var(--acc)}
#ask{margin-top:34px}'''
SEG=''.join(f'<div class="sg" id="g{i}"></div>' for i in range(12))
plan=[('L',3),('M',0),('M',3),('J',0),('V',4),('S',0),('D',0)]
WK=''.join('<div class="dc"><b>'+d+'</b>'+''.join(f'<div class="st" id="d{k}_{j}"></div>' for j in range(n))+'</div>' for k,(d,n) in enumerate(plan))
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TES PECS</div>
 <div class="h" style="font-size:62px;margin-top:22px"><span class="line"><span>Combien de séries</span></span><span class="line"><span class="acc">par semaine&nbsp;?</span></span></div>
 <div id="roll">?</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// séries par semaine · par muscle</div>
 <div id="num"><span id="nv">0</span><small>SÉRIES</small></div>
 <div id="seg">'''+SEG+r'''</div>
 <div id="zl"><div class="zz" id="z1" style="left:0;color:var(--red)">0-4 · PEU</div><div class="zz" id="z2" style="left:300px;color:var(--acc)">5-9</div><div class="zz" id="z3" style="left:610px;color:var(--lime)">10+ ✓</div></div>
 <div id="big2"><span class="chip" id="chp" style="font-size:26px"><span class="dot"></span>NETTEMENT PLUS DE MUSCLE</span></div>
 <div class="mono" id="src" style="margin-top:26px;font-size:19px">Schoenfeld, Ogborn &amp; Krieger 2017 · J Sports Sci</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:70px"><span class="line"><span>Compte-les</span></span><span class="line"><span class="acc">cette semaine</span></span></div>
 <div style="position:relative"><div id="cnt">0/10</div></div>
 <div id="wk">'''+WK+r'''</div>
 <div id="ask"><span class="chip" style="font-size:26px"><span class="dot"></span>T'ES À COMBIEN ? AVEC TON POTE ?</span></div>
</div>'''
cam=[[0,'main',1180,0.9,20,.85],[2.36,'main',1165,0.95,20,.85],
 [2.4,'close',1260,0.66,0,.3],[9.26,'close',1250,0.7,0,.3],
 [9.3,'main',1260,0.62,0,.3],[10.95,'main',1250,0.65,0,.3],
 [11.0,'main',1180,0.7,0,.16],[DUR,'main',1180,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.4?0.75:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,2.4)){ const r=Math.floor(t*14)%21; $('roll').textContent=t<1.95?String(r):'?'; }
 if(scene($('s2'),t,2.4,9.3,'slide')){ const a=eo((t-2.6)/0.8)*4, b=eo((t-5.0)/1.3)*6.5; const v=a+b; const n=Math.floor(v+0.001);
   $('nv').textContent=n>=10?'10+':String(n); $('nv').style.color=n<5?'var(--red)':(n<10?'var(--acc)':'var(--lime)');
   for(let i=0;i<12;i++){ const on=v>i+0.5; $('g'+i).style.background=on?(i<4?'var(--red)':(i<9?'var(--acc)':'var(--lime)')):'rgba(242,241,236,.08)'; $('g'+i).style.boxShadow=(on&&i>=9)?'0 0 22px rgba(182,255,59,.5)':'none'; }
   const z1=t>3.9&&t<4.6?(0.5+0.5*Math.abs(Math.sin(t*12))):1; $('z1').style.opacity=z1*eo((t-2.7)/.3); $('z2').style.opacity=eo((t-5.2)/.3); $('z3').style.opacity=eo((t-6.2)/.3);
   const c=eb((t-7.9)/.35); $('chp').style.opacity=cl(c); $('chp').style.transform=`scale(${0.7+0.3*cl(c,0,1.1)})`; $('src').style.opacity=eo((t-7.0)/.4);
   $('rflash').style.opacity=(t>3.9&&t<4.1)?0.12*(1-(t-3.9)/.2):0; }
 if(scene($('s3'),t,9.3,11.0,'zoom')){ const plan=[3,0,3,0,4,0,0]; let k=0,c=0; for(let d=0;d<7;d++) for(let j=0;j<plan[d];j++){ const st=9.5+k*0.1; const e=$('d'+d+'_'+j); const kk=eb((t-st)/.2); e.style.opacity=cl(kk); e.style.transform=`scaleY(${cl(kk,0,1.1)})`; if(t>st)c++; k++; }
   $('cnt').textContent=c+'/10'; $('cnt').style.color=c>=10?'var(--lime)':'var(--acc)'; }
'''
build(dict(figdir='/tmp/mh/pompe',words='/tmp/rf/vx/v25.words.json',accent='#FFD23F',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,210,63,.09) 0%,transparent 70%),linear-gradient(#0c0b06,#0B0B0F 40%,#0b0a07 60%,#08080a)',
  spot='rgba(255,210,63,.12)',hudl='LABO REPFIX · LE CHIFFRE',hudr='VOLUME',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'main':'main','close':'close'},cam=cam,cuts=[2.4,9.3,11.0],framejs=framejs,renderjs=renderjs),'/tmp/rf/v71')
