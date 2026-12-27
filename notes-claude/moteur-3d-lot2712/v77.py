# 77 — Pecs 1 ou 2 fois par semaine ? + « tague ton pote ». Variante du FORMAT GAGNANT 69 (appel social « tague ton pote ») avec mise en page JAMAIS TESTÉE : « 2 plannings empilés » 1×/semaine vs 2×/semaine, cases PECS qui s'allument et jauge MUSCLE qui monte, puis bulle de commentaire « @ton_pote » qui pop. Accent rose framboise #FF6FB5. Rendus 3D pompe.
# Source : Schoenfeld, Ogborn & Krieger 2016, Sports Med 46(11):1689-1697 (méta-analyse : entraîner un muscle 2 fois par semaine donne plus d'hypertrophie qu'1 fois).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=14.9; ENDT=10.2
css='''#bad{position:absolute;left:0;right:110px;top:600px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:90px;letter-spacing:-3px;color:var(--red);line-height:.95;white-space:nowrap}
#badb{display:inline-block;border:12px solid var(--red);border-radius:28px;padding:16px 34px 6px}
.pl{margin-top:34px;padding:22px 24px;border-radius:24px;background:rgba(242,241,236,.06);width:830px}
.pt{font-family:Arch;font-stretch:125%;font-weight:900;font-size:46px;color:var(--off);letter-spacing:-1px;display:flex;justify-content:space-between;align-items:center;white-space:nowrap}
.dys{display:flex;gap:10px;margin-top:16px}
.d{flex:1;height:84px;border-radius:14px;background:rgba(242,241,236,.07);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Mono;font-weight:700;font-size:19px;color:rgba(242,241,236,.6);gap:4px}
.d b{font-family:Inter;font-weight:800;font-size:17px;color:#0B0B0F;opacity:0}
.mb{height:22px;border-radius:8px;background:rgba(242,241,236,.08);margin-top:16px;overflow:hidden}
.mf{height:100%;width:0;border-radius:8px}
#bub{position:absolute;left:60px;top:700px;background:#F2F1EC;border-radius:36px 36px 36px 8px;padding:30px 40px;font-family:Inter;font-weight:800;font-size:52px;color:#0B0B0F;white-space:nowrap}
#bub .at{color:var(--acc)}'''
def plan(i,title,on):
    ds=''.join(f'<div class="d" id="p{i}d{k}">{d}<b>PECS</b></div>' for k,d in enumerate(['LUN','MAR','MER','JEU','VEN','SAM','DIM']))
    return f'<div class="pl" id="pl{i}"><div class="pt"><span>{title}</span><span class="mono" style="font-size:22px" id="pm{i}">MUSCLE</span></div><div class="dys">{ds}</div><div class="mb"><div class="mf" id="mf{i}"></div></div></div>'
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TOI ET TON POTE</div>
 <div class="h" style="font-size:86px;margin-top:24px"><span class="line"><span>Les pecs</span></span><span class="line"><span class="acc">1 fois par</span></span><span class="line"><span class="acc">semaine ?</span></span></div>
</div>
<div id="s2" class="full"><div id="bad"><span id="badb">MAUVAISE<br>IDÉE.</span></div></div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// même muscle, combien de séances ?</div>
 '''+plan(1,'1× / SEMAINE',[0])+plan(2,'2× / SEMAINE',[0,3])+r'''
 <div class="mono" id="src" style="margin-top:24px;font-size:19px">Schoenfeld et al. 2016 · Sports Med</div>
</div>
<div id="s4" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:60px"><span class="line"><span>Tague celui</span></span><span class="line"><span>qui fait encore</span></span><span class="line"><span class="acc">son jour pecs</span></span><span class="line"><span class="acc">du lundi</span></span></div>
</div>
<div id="bub" style="display:none"><span class="at">@ton_pote</span> c'est toi 👀</div>'''
cam=[[0,'main',1080,0.85,20,.9],[2.85,'main',1065,0.9,20,.9],
 [2.9,'close',1250,0.7,0,.3],[3.92,'close',1240,0.72,0,.3],
 [3.96,'main',1380,0.55,0,.22],[7.7,'main',1370,0.57,0,.22],
 [7.72,'close',1250,0.75,0,.6],[10.15,'close',1235,0.8,0,.6],
 [10.2,'main',1130,0.7,0,.16],[DUR,'main',1130,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.9?0.8:0.55; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,2.9);
 if(scene($('s2'),t,2.9,3.96,'zoom')){ const k=eb((t-2.92)/.3); $('badb').style.transform=`scale(${2-1*cl(k,0,1.15)}) rotate(${-6+3*cl(k)}deg)`; $('bad').style.opacity=cl((t-2.9)/.1);
   $('rflash').style.opacity=(t>2.95&&t<3.2)?0.16*(1-(t-2.95)/.25):0; }
 if(scene($('s3'),t,3.96,7.72,'slide')){
   $('pl1').style.transform=`translateX(${(1-eo((t-4.0)/.4))*-900}px)`; $('pl2').style.transform=`translateX(${(1-eo((t-4.15)/.4))*-900}px)`;
   const lit=(id,on)=>{const e=$(id); e.style.background=on?'var(--acc)':''; e.style.color=on?'#0B0B0F':''; e.querySelector('b').style.opacity=on?1:0; e.style.transform=on?`scale(${1+0.04*Math.sin(t*6)})`:'none'};
   lit('p1d0',t>4.5); lit('p2d0',t>4.5); lit('p2d3',t>4.9);
   const a=eo((t-5.6)/.9); $('mf1').style.width=(15+20*a)+'%'; $('mf1').style.background='rgba(242,241,236,.45)';
   $('mf2').style.width=(15+60*a)+'%'; $('mf2').style.background='var(--lime)'; $('pm2').style.color=a>0.5?'var(--lime)':''; $('pm2').textContent=a>0.5?'MUSCLE  ++':'MUSCLE';
   $('src').style.opacity=eo((t-6.3)/.4); }
 if(scene($('s4'),t,7.72,10.2,'slide')){}
 const bon=t>8.9&&t<10.2; const bb=$('bub'); bb.style.display=bon?'block':'none'; if(bon){const k=eb((t-8.9)/.35); bb.style.transform=`scale(${0.5+0.5*cl(k,0,1.12)}) rotate(${-3+2*Math.sin(t*3)}deg)`; bb.style.transformOrigin='0 100%'; bb.style.top='1080px'; bb.style.opacity=cl(k)*(1-eo((t-10.05)/.15));}
'''
build(dict(figdir='/tmp/mh/pompe',words='/tmp/rf/vx/v32.words.json',accent='#FF6FB5',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,111,181,.10) 0%,transparent 70%),linear-gradient(#100710,#0B0B0F 40%,#0f0710 60%,#08080a)',
  spot='rgba(255,111,181,.12)',hudl='LABO REPFIX · FRÉQUENCE',hudr='PECS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','close':'close'},cam=cam,cuts=[2.9,3.96,7.72,10.2],framejs=framejs,renderjs=renderjs),'/tmp/rf/v77')
