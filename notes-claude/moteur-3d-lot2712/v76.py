# 76 — Protéines avant de dormir. Format JAMAIS TESTÉ : « le pot de la nuit » : accroche lune + ventre vide, puis pot de fromage blanc qui se remplit (compteur 0 → 27,5 g), compteur semaines S1 → S12 et 2 jauges FORCE / MUSCLE, puis « au lit » (lit + zZz). Accent crème #F3E3C0 + bleu nuit. Rendus 3D curl (face).
# Source : Snijders et al. 2015, J Nutr 145(6):1178-1184 (27,5 g de caséine avant le coucher pendant 12 semaines : plus de force et plus de masse musculaire qu'un placebo).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=14.6; ENDT=9.98
css='''#moon{position:absolute;right:190px;top:300px}
#potw{display:flex;align-items:flex-end;gap:40px;margin-top:30px}
#gr{font-family:Arch;font-stretch:125%;font-weight:900;font-size:120px;color:var(--acc);letter-spacing:-4px;white-space:nowrap;line-height:1}
.gz{margin-top:22px}
.gl{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:2px;color:var(--off);display:flex;justify-content:space-between;width:800px}
.gb{width:800px;height:38px;border-radius:12px;background:rgba(242,241,236,.08);overflow:hidden;margin-top:10px}
.gf{height:100%;width:0;background:var(--lime);border-radius:12px}
#wk{font-family:Mono;font-weight:700;font-size:34px;color:var(--off);margin-top:26px;letter-spacing:3px}
.zz{position:absolute;font-family:Arch;font-stretch:125%;font-weight:900;color:var(--acc)}'''
moon='''<svg id="moon" width="150" height="150" viewBox="0 0 100 100"><path d="M70 10 A42 42 0 1 0 90 72 A34 34 0 1 1 70 10 Z" fill="#F3E3C0"/></svg>'''
pot='''<svg width="260" height="300" viewBox="0 0 260 300"><defs><clipPath id="cp"><path d="M40 70 L220 70 L200 280 L60 280 Z"/></clipPath></defs>
<rect id="fill" x="0" y="280" width="260" height="0" fill="#F3E3C0" clip-path="url(#cp)"/>
<path d="M40 70 L220 70 L200 280 L60 280 Z" fill="none" stroke="var(--off)" stroke-width="8" stroke-linejoin="round"/>
<rect x="28" y="44" width="204" height="30" rx="10" fill="var(--acc)"/><text x="130" y="200" fill="#0B0B0F" font-family="Mono" font-size="28" font-weight="700" text-anchor="middle" id="pl" opacity="0">CASÉINE</text></svg>'''
bed='''<svg width="420" height="230" viewBox="0 0 420 230" fill="none" stroke="var(--off)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"><path d="M20 40 V210 M20 160 H400 V210 M20 120 H400 V160"/><rect x="40" y="80" width="90" height="40" rx="16" fill="var(--acc)" stroke="none"/><path d="M140 120 Q260 70 400 120" /></svg>'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>APRÈS TA SÉANCE DU SOIR</div>
 <div class="h" style="font-size:100px;margin-top:24px"><span class="line"><span>Au lit</span></span><span class="line"><span>le ventre</span></span><span class="line"><span class="red">vide ?</span></span></div>
</div>'''+moon+r'''
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// avant de dormir</div>
 <div id="potw">'''+pot+r'''<div><div id="gr">0 g</div><div class="mono" style="font-size:24px;margin-top:10px">PROTÉINES LENTES</div></div></div>
 <div id="wk">SEMAINE 01 / 12</div>
 <div class="gz" id="g1z"><div class="gl"><span>FORCE</span><span class="lime" id="g1t"></span></div><div class="gb"><div class="gf" id="g1"></div></div></div>
 <div class="gz" id="g2z"><div class="gl"><span>MUSCLE</span><span class="lime" id="g2t"></span></div><div class="gb"><div class="gf" id="g2"></div></div></div>
 <div class="mono" id="src" style="margin-top:22px;font-size:19px">Snijders et al. 2015 · J Nutr · 27,5 g caséine</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:80px"><span class="line"><span>Un fromage</span></span><span class="line"><span>blanc</span></span><span class="line"><span class="acc">et au lit.</span></span></div>
 <div style="margin-top:170px;position:relative">'''+bed+r'''<div class="zz" id="z1" style="left:300px;top:20px;font-size:50px">Z</div><div class="zz" id="z2" style="left:345px;top:-30px;font-size:64px">Z</div><div class="zz" id="z3" style="left:400px;top:-90px;font-size:80px">Z</div></div>
</div>'''
cam=[[0,'main',1010,0.88,0,.9],[2.6,'main',995,0.93,0,.9],
 [2.62,'main',1380,0.55,0,.25],[7.96,'main',1370,0.57,0,.25],
 [8.0,'main',1300,0.6,0,.3],[9.95,'main',1290,0.62,0,.3],
 [9.98,'main',1130,0.7,0,.16],[DUR,'main',1130,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.62?0.8:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 const mo=t<2.62?eo(t/.5):(t<8.0?1-eo((t-2.62)/.3):0); $('moon').style.opacity=mo; $('moon').style.transform=`translateY(${Math.sin(t*1.5)*10}px) rotate(${Math.sin(t)*6}deg)`;
 $('moon').style.filter=`drop-shadow(0 0 ${30+15*Math.sin(t*3)}px rgba(243,227,192,.6))`;
 scene($('s1'),t,0.0,2.62);
 if(scene($('s2'),t,2.62,8.0,'slide')){ const f=eio((t-3.0)/1.4); $('fill').setAttribute('y',280-210*f); $('fill').setAttribute('height',210*f); $('pl').setAttribute('opacity',cl((t-4.2)/.3));
   $('gr').textContent=(27.5*f).toFixed(1).replace('.',',')+' g'; $('gr').style.transform=`scale(${1+0.06*Math.sin(cl((t-4.3)/.3)*Math.PI)})`;
   const w=Math.min(12,1+Math.floor(11*cl((t-4.8)/2.3))); $('wk').textContent='SEMAINE '+String(w).padStart(2,'0')+' / 12'; $('wk').style.opacity=eo((t-4.6)/.3); $('wk').style.color=w===12?'var(--lime)':'var(--off)';
   const a=eo((t-5.3)/.9), b=eo((t-6.1)/.9); $('g1').style.width=(30+55*a)+'%'; $('g2').style.width=(30+55*b)+'%'; $('g1t').textContent=a>0.3?'+':''; $('g2t').textContent=b>0.3?'+':'';
   $('g1z').style.opacity=eo((t-4.9)/.3); $('g2z').style.opacity=eo((t-5.1)/.3); $('src').style.opacity=eo((t-6.4)/.4); }
 if(scene($('s3'),t,8.0,9.98,'zoom')){ ['z1','z2','z3'].forEach((z,i)=>{const k=((t-8.3-i*0.25)%1.2)/1.2; $(z).style.opacity=t>8.3+i*0.25?Math.sin(cl(k)*Math.PI):0; $(z).style.transform=`translateY(${-40*k}px)`}); }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/vx/v28.words.json',accent='#F3E3C0',
  bg='radial-gradient(ellipse 70% 40% at 50% 25%,rgba(90,110,200,.16) 0%,transparent 70%),linear-gradient(#070a14,#0B0B0F 45%,#090b12 70%,#08080a)',
  spot='rgba(120,140,230,.12)',hudl='LABO REPFIX · NUIT',hudr='PROTÉINES',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main'},cam=cam,cuts=[2.62,8.0,9.98],framejs=framejs,renderjs=renderjs),'/tmp/rf/v76')
