# 70 — Le shaker dans les 30 minutes ? Format JAMAIS TESTÉ : « compte à rebours brisé » (minuteur 30:00 qui défile puis se FEND en deux sur « Mythe »), puis « camembert de la journée » (4 parts de repas qui se remplissent autour d'un total), puis « frise de la journée » (7h → 23h, 4 repas qui s'allument et une barre de total qui monte jusqu'à l'objectif). Accent menthe #4BE3AC. Rendus 3D curl haltères (vue 3/4).
# Source : Schoenfeld, Aragon & Krieger 2013, JISSN 10:53 (méta-analyse : à apport protéique total égal, le moment de la prise n'a pas d'effet significatif sur la prise de muscle).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=16.8; ENDT=12.04
css='''#tw{position:relative;margin-top:50px;height:230px}
.tm{position:absolute;left:0;top:0;font-family:Mono;font-weight:700;font-size:200px;color:var(--off);letter-spacing:-4px;line-height:1;white-space:nowrap}
#tA{clip-path:polygon(0 0,100% 0,100% 38%,0 62%)} #tB{clip-path:polygon(0 62%,100% 38%,100% 100%,0 100%)}
#myth{position:absolute;left:0;top:30px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:120px;color:var(--red);letter-spacing:-3px;white-space:nowrap}
#pie{position:absolute;left:120px;top:90px;width:520px;height:520px}
#pc{position:absolute;left:120px;top:90px;width:520px;height:520px;display:flex;flex-direction:column;align-items:center;justify-content:center}
#pc b{font-family:Arch;font-stretch:125%;font-weight:900;font-size:62px;color:var(--off)} #pc i{font-family:Mono;font-style:normal;font-size:24px;letter-spacing:3px;color:var(--acc)}
.pl{position:absolute;font-family:Mono;font-weight:700;font-size:24px;letter-spacing:2px;color:var(--off);white-space:nowrap}
#nost{position:absolute;left:0;top:640px}
#fr{position:relative;margin-top:60px;height:300px}
#line{position:absolute;left:20px;right:20px;top:60px;height:4px;background:rgba(242,241,236,.2)}
.ml{position:absolute;top:36px;width:52px;height:52px;border-radius:50%;border:4px solid rgba(242,241,236,.4);background:var(--bg)}
.mh{position:absolute;top:110px;font-family:Mono;font-weight:700;font-size:24px;color:rgba(242,241,236,.6);width:120px;margin-left:-34px;text-align:center}
#tot{position:absolute;left:20px;right:20px;top:200px;height:50px;border-radius:14px;background:rgba(242,241,236,.08);overflow:hidden}
#totf{height:100%;width:0;background:var(--acc);border-radius:14px}
#obj{position:absolute;right:20px;top:262px;font-family:Mono;font-weight:700;font-size:22px;color:var(--lime);letter-spacing:2px}'''
import math
def arc(i):
    a0=-math.pi/2+i*math.pi/2+0.04; a1=a0+math.pi/2-0.08; R=250; r=150
    p=lambda a,rr:(260+rr*math.cos(a),260+rr*math.sin(a))
    x0,y0=p(a0,R);x1,y1=p(a1,R);x2,y2=p(a1,r);x3,y3=p(a0,r)
    return f'<path id="pa{i}" d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r},{r} 0 0 0 {x3:.1f},{y3:.1f} Z" fill="rgba(242,241,236,.07)" stroke="#0B0B0F" stroke-width="4"/>'
labels=[('PETIT-DÉJ',560,120),('DÉJEUNER',560,560),('COLLATION',-60,560),('DÎNER',-30,120)]
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>APRÈS LA SÉANCE</div>
 <div class="h" style="font-size:74px;margin-top:22px"><span class="line"><span>Shaker dans</span></span><span class="line"><span class="acc">les 30 min&nbsp;?</span></span></div>
 <div id="tw"><div class="tm" id="tA">30:00</div><div class="tm" id="tB">30:00</div><div id="myth">MYTHE.</div></div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// ce qui compte vraiment</div>
 <svg id="pie" viewBox="0 0 520 520">'''+''.join(arc(i) for i in range(4))+r'''</svg>
 <div id="pc"><b id="pct">TOTAL</b><i>DE LA JOURNÉE</i></div>
 '''+''.join(f'<div class="pl" id="l{i}" style="left:{x}px;top:{y}px">{t}</div>' for i,(t,x,y) in enumerate(labels))+r'''
 <div id="nost"><span class="chip" id="chp" style="font-size:26px;background:var(--red);color:#fff"><span class="dot" style="background:#fff"></span>PAS LA MINUTE EXACTE</span></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:720px;font-size:19px">Schoenfeld, Aragon &amp; Krieger 2013 · JISSN</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:70px"><span class="line"><span>Mange bien</span></span><span class="line"><span class="acc">toute la journée</span></span></div>
 <div id="fr"><div id="line"></div>'''+''.join(f'<div class="ml" id="m{k}" style="left:{40+k*230}px"></div><div class="mh" style="left:{40+k*230}px">{h}</div>' for k,h in enumerate(['7H','12H','16H','20H']))+r'''
  <div id="tot"><div id="totf"></div></div><div id="obj">OBJECTIF ✓</div></div>
</div>'''
cam=[[0,'main',1000,0.95,30,.85],[3.85,'main',985,1.0,30,.85],
 [3.9,'main',1230,0.66,0,.3],[9.12,'main',1220,0.68,0,.3],
 [9.16,'main',1180,0.75,0,.45],[11.99,'main',1170,0.78,0,.45],
 [12.04,'main',1100,0.72,0,.16],[DUR,'main',1100,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<3.9?0.7:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,3.9)){ const run=cl((t-0.4)/2.7); const sec=Math.max(0,Math.round(1800-run*1800*0.93)); const s=String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0');
   const fixed=t>=3.12?$('tA').dataset.v||s:s; if(t<3.12){$('tA').dataset.v=s} $('tA').textContent=$('tB').textContent=fixed;
   const k=eo((t-3.12)/.45); $('tA').style.transform=`translate(${-160*k}px,${-20*k}px) rotate(${-10*k}deg)`; $('tB').style.transform=`translate(${90*k}px,${140*k}px) rotate(${12*k}deg)`; $('tA').style.opacity=$('tB').style.opacity=1-cl((t-3.3)/.3);
   $('tA').style.color=$('tB').style.color=t>=3.12?'var(--red)':'var(--off)';
   const m=eb((t-3.3)/.3); $('myth').style.opacity=t>=3.3?cl(m):0; $('myth').style.transform=`scale(${1.8-0.8*cl(m,0,1.05)})`;
   $('rflash').style.opacity=(t>3.12&&t<3.35)?0.16*(1-(t-3.12)/.23):0; }
 if(scene($('s2'),t,3.9,9.16,'slide')){ for(let i=0;i<4;i++){ const st=4.4+i*0.45; const k=eo((t-st)/.35); $('pa'+i).setAttribute('fill', k>0.05?`rgba(75,227,172,${0.25+0.6*k})`:'rgba(242,241,236,.07)'); $('l'+i).style.opacity=0.25+0.75*k; }
   const c=eb((t-7.8)/.35); $('chp').style.opacity=cl(c); $('chp').style.transform=`scale(${0.7+0.3*cl(c,0,1.1)})`; $('src').style.opacity=eo((t-6.2)/.4);
   $('pct').style.color=t>6.0?'var(--lime)':'var(--off)'; }
 if(scene($('s3'),t,9.16,12.04,'zoom')){ for(let k=0;k<4;k++){ const st=9.6+k*0.45; const on=t>st; const e=$('m'+k); e.style.background=on?'var(--acc)':'var(--bg)'; e.style.borderColor=on?'var(--acc)':'rgba(242,241,236,.4)'; e.style.transform=`scale(${1+0.35*Math.sin(cl((t-st)/.3)*Math.PI)})`; }
   $('totf').style.width=(100*eio((t-9.6)/1.9))+'%'; $('obj').style.opacity=eo((t-11.4)/.3); if(t>11.4) $('totf').style.background='var(--lime)'; else $('totf').style.background='var(--acc)'; }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/vx/v24.words.json',accent='#4BE3AC',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(75,227,172,.09) 0%,transparent 70%),linear-gradient(#070c0a,#0B0B0F 40%,#080b0a 60%,#08080a)',
  spot='rgba(75,227,172,.12)',hudl='LABO REPFIX · MYTHE N°3',hudr='PROTÉINES',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main'},cam=cam,cuts=[3.9,9.16,12.04],framejs=framejs,renderjs=renderjs),'/tmp/rf/v70')
