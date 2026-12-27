# 75 — Le cardio tue tes muscles ? Format JAMAIS TESTÉ : « feu tricolore / verdict » : accroche plein écran + tampon FAUX géant, puis tableau 2 lignes VÉLO / COURSE avec feux (vert / orange) qui s'allument, puis semainier où le cardio glisse loin du jour JAMBES. Accent corail #FF7A59. Rendus 3D squat (profil).
# Source : Wilson et al. 2012, J Strength Cond Res 26(8):2293-2307 (méta-analyse entraînement concurrent : interférence avec l'hypertrophie surtout avec la course, faible avec le vélo ; dépend de la durée et de la fréquence du cardio).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=16.3; ENDT=11.5
css='''#faux{position:absolute;left:0;right:110px;top:560px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:180px;letter-spacing:-6px;color:var(--red);white-space:nowrap}
#fauxb{display:inline-block;border:14px solid var(--red);border-radius:30px;padding:10px 40px 0}
.row{display:flex;align-items:center;gap:30px;margin-top:40px;padding:26px 30px;border-radius:26px;background:rgba(242,241,236,.06);width:830px}
.rl{font-family:Arch;font-stretch:125%;font-weight:900;font-size:62px;color:var(--off);letter-spacing:-2px;flex:1;white-space:nowrap}
.rs{font-family:Mono;font-weight:600;font-size:22px;letter-spacing:2px;color:rgba(242,241,236,.65);margin-top:6px}
.feu{display:flex;flex-direction:column;gap:10px;background:#16161c;border-radius:22px;padding:12px}
.lt{width:44px;height:44px;border-radius:50%;background:rgba(242,241,236,.08)}
.wk{display:flex;gap:12px;margin-top:60px}
.dy{width:106px;height:170px;border-radius:18px;background:rgba(242,241,236,.06);display:flex;flex-direction:column;align-items:center;padding-top:16px;font-family:Mono;font-weight:700;font-size:24px;color:rgba(242,241,236,.7);position:relative}
.bl{position:absolute;bottom:16px;left:8px;right:8px;height:58px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-family:Inter;font-weight:800;font-size:19px}'''
bike='''<svg width="120" height="80" viewBox="0 0 120 80" fill="none" stroke="var(--off)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><circle id="wh1" cx="25" cy="55" r="20"/><circle cx="95" cy="55" r="20"/><path d="M25 55 L50 20 L80 20 L95 55 M50 20 L62 55 L80 20 M44 12 h14 M80 20 l-6 -10 h12"/></svg>'''
run='''<svg width="120" height="80" viewBox="0 0 120 80" fill="none" stroke="var(--off)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><circle cx="70" cy="12" r="8" fill="var(--off)" stroke="none"/><g id="rleg"><path d="M64 26 L54 48 L36 60 M54 48 L66 62 L60 76"/></g><path d="M64 26 L80 40 L94 36 M64 26 L48 34 L40 26"/></svg>'''
def feu(i): return f'<div class="feu"><div class="lt" id="r{i}"></div><div class="lt" id="o{i}"></div><div class="lt" id="g{i}"></div></div>'
days=''.join(f'<div class="dy" id="d{k}">{d}</div>' for k,d in enumerate(['LUN','MAR','MER','JEU','VEN','SAM','DIM']))
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TU ÉVITES LE CARDIO ?</div>
 <div class="h" style="font-size:96px;margin-top:24px"><span class="line"><span>Le cardio</span></span><span class="line"><span>tue tes</span></span><span class="line"><span class="red">muscles ?</span></span></div>
</div>
<div id="s2" class="full"><div id="faux"><span id="fauxb">FAUX.</span></div>
 <div class="mono" id="sib" style="position:absolute;left:0;right:110px;top:880px;text-align:center;font-size:30px;color:var(--off)">// si tu le fais bien</div></div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// interférence avec la prise de muscle</div>
 <div class="row" id="row1">'''+bike+'''<div style="flex:1"><div class="rl">VÉLO</div><div class="rs" id="rs1">GÊNE BEAUCOUP MOINS</div></div>'''+feu(1)+'''</div>
 <div class="row" id="row2">'''+run+'''<div style="flex:1"><div class="rl">COURSE</div><div class="rs" id="rs2">GÊNE PLUS</div></div>'''+feu(2)+'''</div>
 <div style="margin-top:40px"><span class="chip" id="court" style="font-size:28px"><span class="dot"></span>SÉANCES COURTES = PRESQUE RIEN</span></div>
 <div class="mono" id="src" style="margin-top:22px;font-size:19px">Wilson et al. 2012 · J Strength Cond Res</div>
</div>
<div id="s4" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:76px"><span class="line"><span>Loin de ta</span></span><span class="line"><span class="acc">séance jambes</span></span></div>
 <div class="wk">'''+days+'''</div>
 <div class="bl" id="bj" style="position:absolute;background:var(--lime);color:#0B0B0F">JAMBES</div>
 <div class="bl" id="bc" style="position:absolute;background:var(--acc);color:#0B0B0F">CARDIO</div>
</div>'''
cam=[[0,'side',1060,0.88,10,.9],[2.4,'side',1045,0.93,10,.9],
 [2.44,'main',1250,0.7,0,.35],[3.98,'main',1240,0.72,0,.35],
 [4.0,'side',1380,0.55,0,.28],[8.88,'side',1370,0.57,0,.28],
 [8.9,'main',1330,0.55,0,.2],[11.45,'main',1320,0.57,0,.2],
 [11.5,'main',1130,0.7,0,.16],[DUR,'main',1130,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.44?0.8:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,2.44);
 if(scene($('s2'),t,2.44,4.0,'zoom')){ const k=eb((t-2.46)/.35); $('fauxb').style.transform=`scale(${2.2-1.2*cl(k,0,1.15)}) rotate(${-8+4*cl(k)}deg)`; $('faux').style.opacity=cl((t-2.44)/.1);
   $('rflash').style.opacity=(t>2.5&&t<2.75)?0.18*(1-(t-2.5)/.25):0; $('sib').style.opacity=eo((t-3.0)/.3); }
 if(scene($('s3'),t,4.0,8.9,'slide')){
   $('row1').style.transform=`translateX(${(1-eo((t-4.05)/.4))*-900}px)`; $('row2').style.transform=`translateX(${(1-eo((t-5.9)/.4))*-900}px)`;
   const g1=t>4.9, o2=t>6.4; $('g1').style.background=g1?'#3BFF7A':''; $('g1').style.boxShadow=g1?`0 0 ${20+10*Math.sin(t*6)}px #3BFF7A`:'';
   $('o2').style.background=o2?'#FFB020':''; $('o2').style.boxShadow=o2?`0 0 ${20+10*Math.sin(t*6)}px #FFB020`:'';
   $('rs1').style.opacity=eo((t-4.8)/.3); $('rs2').style.opacity=eo((t-6.4)/.3);
   document.getElementById('wh1').setAttribute('transform',`rotate(${t*360} 25 55)`); $('rleg').setAttribute('transform',`rotate(${Math.sin(t*12)*12} 54 48)`);
   const c=eb((t-7.1)/.35); $('court').style.opacity=cl(c); $('court').style.transform=`scale(${0.6+0.4*cl(c,0,1.1)})`; $('src').style.opacity=eo((t-7.5)/.4); }
 if(scene($('s4'),t,8.9,11.5,'zoom')){ const wk=document.querySelector('#s4 .wk'); const base=wk.offsetTop;
   const d0=$('d0'), x0=d0.offsetLeft, xd=(k)=>$('d'+k).offsetLeft;
   for(let k=0;k<7;k++){ $('d'+k).style.opacity=eo((t-8.95-k*0.04)/.3); }
   $('bj').style.left=(x0+8)+'px'; $('bj').style.width='90px'; $('bj').style.top=(base+96)+'px'; $('bj').style.opacity=eo((t-9.2)/.3);
   const m=eio((t-9.7)/0.9); const xc=lerp(xd(1),xd(4),m); $('bc').style.left=(xc+8)+'px'; $('bc').style.width='90px'; $('bc').style.top=(base+96)+'px'; $('bc').style.opacity=eo((t-9.4)/.3);
   const bad=t<9.7; $('d1').style.boxShadow=bad&&t>9.4?'inset 0 0 0 4px var(--red)':'none'; $('d4').style.boxShadow=m>0.98?'inset 0 0 0 4px var(--lime)':'none'; }
'''
build(dict(figdir='/tmp/mh/squat',words='/tmp/rf/vx/v26.words.json',accent='#FF7A59',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,122,89,.10) 0%,transparent 70%),linear-gradient(#0f0907,#0B0B0F 40%,#0e0907 60%,#08080a)',
  spot='rgba(255,122,89,.12)',hudl='LABO REPFIX · VERDICT',hudr='CARDIO',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.44,4.0,8.9,11.5],framejs=framejs,renderjs=renderjs),'/tmp/rf/v75')
