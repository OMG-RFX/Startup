# 65 — Tu fais toute ta séance sans boire ? Format JAMAIS TESTÉ : « jauge d'eau » (grande gourde SVG avec vague animée qui se vide de 100 % à 98 %, alarme -2 %), puis 2 jauges FORCE / ENDURANCE qui chutent, puis « compteur de séries » (5 séries, une gorgée à chaque série, la gourde tient jusqu'à la dernière). Accent cyan #2EC5FF. Rendus 3D curl haltères (vue 3/4, biceps en vert).
# Sources : Judelson et al. 2007, Sports Med 37(10):907-21 (déshydratation ≈2-3 % : force, puissance et endurance en baisse) ; ACSM Position Stand « Exercise and fluid replacement » 2007 (seuil 2 % du poids).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=16.4; ENDT=10.7
css='''#bot{position:absolute;left:560px;top:120px;width:260px;height:520px}
#pct{position:absolute;left:0;top:250px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:150px;color:var(--acc);letter-spacing:-6px;text-shadow:0 0 40px rgba(46,197,255,.5)}
#alarm{position:absolute;left:0;top:430px;padding:12px 22px;border-radius:10px;background:var(--red);font-family:Mono;font-weight:700;font-size:28px;color:#fff;letter-spacing:3px;white-space:nowrap}
.gg{margin-top:40px}.gg b{font-family:Mono;font-weight:600;font-size:24px;letter-spacing:3px;color:rgba(242,241,236,.65)}
.gt{margin-top:12px;height:60px;border-radius:16px;background:rgba(242,241,236,.08);overflow:hidden}
.gt i{display:block;height:100%;border-radius:16px;background:var(--lime)}
.sets{display:flex;gap:18px;margin-top:40px}
.set{width:150px;height:190px;border-radius:22px;border:2px solid rgba(242,241,236,.15);background:rgba(242,241,236,.04);text-align:center;padding-top:20px}
.set .n{font-family:Arch;font-stretch:125%;font-weight:900;font-size:70px;color:var(--off)}
.set .d{font-size:52px;margin-top:4px;opacity:.15}'''
wave='<svg id="bot" viewBox="0 0 260 520"><defs><clipPath id="cp"><path d="M90,10 h80 v60 q60,30 60,90 v320 q0,30 -30,30 h-140 q-30,0 -30,-30 v-320 q0,-60 60,-90 z"/></clipPath></defs><g clip-path="url(#cp)"><rect x="0" y="0" width="260" height="520" fill="rgba(46,197,255,.06)"/><path id="wv" fill="rgba(46,197,255,.75)"/></g><path d="M90,10 h80 v60 q60,30 60,90 v320 q0,30 -30,30 h-140 q-30,0 -30,-30 v-320 q0,-60 60,-90 z" fill="none" stroke="#F2F1EC" stroke-width="6"/></svg>'
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TA GOURDE</div>
 <div class="h" style="font-size:78px;margin-top:22px"><span class="line"><span>Séance</span></span><span class="line"><span class="acc">sans boire&nbsp;?</span></span></div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// eau de ton corps</div>'''+wave+r'''
 <div id="pct">100%</div><div id="alarm">⚠ −2 % D'EAU</div>
</div>
<div id="s2b" class="layer" style="top:285px;height:1000px">
 <div class="mono">// ce qui baisse</div>
 <div class="gg"><b>FORCE</b><div class="gt"><i id="gf"></i></div></div>
 <div class="gg"><b>ENDURANCE</b><div class="gt"><i id="ge"></i></div></div>
 <div class="mono" id="src" style="margin-top:40px;font-size:19px">Judelson et al. 2007 · ACSM 2007</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:70px"><span class="line"><span>1 série</span></span><span class="line"><span class="acc">= 1 gorgée</span></span></div>
 <div class="sets">'''+''.join(f'<div class="set" id="z{i}"><div class="n">{i}</div><div class="d">💧</div></div>' for i in range(1,6))+r'''</div>
</div>'''
cam=[[0,'main',1000,0.95,20,.85],[2.1,'main',985,1.0,20,.85],
 [2.16,'main',1080,0.8,-200,.5],[4.4,'main',1070,0.84,-200,.5],
 [4.44,'main',1150,0.75,0,.3],[6.64,'main',1140,0.78,0,.3],
 [6.68,'main',1180,0.75,0,.4],[10.65,'main',1170,0.78,0,.4],
 [10.7,'main',1100,0.72,0,.16],[DUR,'main',1100,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.16?0.75:0.55; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,2.16);
 if(scene($('s2'),t,2.16,4.44,'slide')){ const k=eo((t-2.7)/1.2); const lvl=1-0.02*k*12; // niveau visuel amplifié
   const y=60+460*(1-lvl); let d=`M0,${y}`; for(let x=0;x<=260;x+=10){ d+=` L${x},${y+8*Math.sin(x/26+t*5)}`;} d+=' L260,520 L0,520 Z'; $('wv').setAttribute('d',d);
   $('pct').textContent=(100-2*k).toFixed(0)+'%'; $('pct').style.color=k>0.9?'var(--red)':'var(--acc)';
   const a=eb((t-3.6)/.3); $('alarm').style.opacity=cl(a)*(0.6+0.4*Math.abs(Math.sin(t*8))); $('alarm').style.transform=`scale(${0.7+0.3*cl(a,0,1.1)})`;
   $('rflash').style.opacity=(t>3.6&&t<3.8)?0.15*(1-(t-3.6)/.2):0; }
 if(scene($('s2b'),t,4.44,6.68,'slide')){ const f=eo((t-4.75)/0.7), e=eo((t-5.2)/0.7); $('gf').style.width=(100-22*f)+'%'; $('ge').style.width=(100-30*e)+'%';
   $('gf').style.background=f>.3?'var(--red)':'var(--lime)'; $('ge').style.background=e>.3?'var(--red)':'var(--lime)'; $('src').style.opacity=eo((t-5.4)/.4); }
 if(scene($('s3'),t,6.68,10.7,'zoom')){ for(let i=1;i<=5;i++){ const st=7.6+(i-1)*0.5; const k=eb((t-st)/.3); const z=$('z'+i);
   z.querySelector('.d').style.opacity=0.15+0.85*cl(k); z.style.borderColor=t>st?'var(--acc)':'rgba(242,241,236,.15)'; z.style.transform=`translateY(${-14*Math.sin(cl(k)*Math.PI)}px)`;
   z.style.boxShadow=(i===5&&t>st)?'0 0 30px rgba(182,255,59,.5)':'none'; if(i===5&&t>st) z.style.borderColor='var(--lime)'; } }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/vx/v19.words.json',accent='#2EC5FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(46,197,255,.10) 0%,transparent 70%),linear-gradient(#070a0e,#0B0B0F 40%,#080b10 60%,#08080a)',
  spot='rgba(46,197,255,.12)',hudl='LABO REPFIX · HYDRATATION',hudr='EAU',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main'},cam=cam,cuts=[2.16,4.44,6.68,10.7],framejs=framejs,renderjs=renderjs),'/tmp/rf/v65')
