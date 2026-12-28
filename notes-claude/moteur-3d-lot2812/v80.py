# 80 — Lourd ou léger pour prendre du muscle ? Format JAMAIS TESTÉ : « tableau de score / match en 2 manches » : LOURD (rouge) vs LÉGER (bleu),
# manche 1 MUSCLE → 1-1 « ÉGALITÉ » + condition « près de l'échec », manche 2 FORCE → 2-1 pour LOURD. Accent bleu #4DA3FF. Mascotte curl.
# Source : Schoenfeld, Grgic, Ogborn & Krieger 2017, J Strength Cond Res 31(12):3508-3523 (méta-analyse charges faibles vs élevées : hypertrophie similaire, force supérieure avec charges lourdes).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=16.4; ENDT=11.4
css='''#stamp{position:absolute;left:0;right:110px;top:600px;text-align:center;white-space:nowrap}
#stampb{display:inline-block;border:12px solid var(--acc);border-radius:26px;padding:16px 36px 6px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:96px;line-height:.95;color:var(--acc);letter-spacing:-3px}
#board{width:850px;border-radius:30px;background:#121218;border:3px solid rgba(242,241,236,.12);padding:30px 30px 34px;margin-top:26px}
.tm{display:flex;justify-content:space-between;align-items:center}
.tn{font-family:Arch;font-stretch:125%;font-weight:900;font-size:58px;letter-spacing:-1px;width:300px}
.sc{font-family:Arch;font-stretch:125%;font-weight:900;font-size:230px;line-height:1;color:var(--off);width:170px;text-align:center}
.dash{font-family:Arch;font-weight:900;font-size:120px;color:rgba(242,241,236,.35)}
.rnd{display:inline-flex;font-family:Mono;font-weight:700;font-size:26px;letter-spacing:3px;padding:10px 18px;border-radius:8px;background:rgba(242,241,236,.1);color:var(--off)}'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>LOURD OU LÉGER ?</div>
 <div class="h" style="font-size:90px;margin-top:24px"><span class="line"><span>Faut soulever</span></span><span class="line"><span><span class="red">lourd</span> pour</span></span><span class="line"><span>prendre du</span></span><span class="line"><span>muscle&nbsp;?</span></span></div>
</div>
<div id="s2" class="full"><div id="stamp"><span id="stampb">PAS<br>FORCÉMENT</span></div></div>
<div id="s3" class="layer" style="top:290px;height:1000px">
 <span class="rnd" id="rlab">MANCHE 1 · MUSCLE</span>
 <div id="board">
  <div class="tm"><div class="tn red">LOURD</div><div class="tn" style="text-align:right;color:var(--acc)">LÉGER</div></div>
  <div class="tm" style="margin-top:6px;justify-content:center;gap:40px"><div class="sc" id="sa">0</div><div class="dash">–</div><div class="sc" id="sb">0</div></div>
 </div>
 <div style="margin-top:34px" id="eqw"><span class="chip" id="eq" style="font-size:34px;background:var(--off)"><span class="dot"></span><span id="eqt">ÉGALITÉ</span></span></div>
 <div style="margin-top:20px"><span class="chip" id="cond" style="font-size:26px;background:var(--acc)"><span class="dot"></span>SI TU VAS PRÈS DE L'ÉCHEC</span></div>
 <div class="mono" id="src" style="margin-top:22px;font-size:19px">Schoenfeld et al. 2017 · J Strength Cond Res · méta-analyse</div>
</div>'''
cam=[[0,'main',1110,0.82,150,.95],[2.6,'main',1100,0.86,150,.95],
 [2.64,'side',1250,0.6,0,.35],[3.5,'side',1250,0.62,0,.35],
 [3.54,'main',1360,0.48,0,.32],[11.35,'main',1350,0.5,0,.32],
 [11.4,'main',1130,0.7,0,.16],[DUR,'main',1130,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const ph=(t*0.75)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,2.64);
 if(scene($('s2'),t,2.64,3.54,'zoom')){ const k=eb((t-2.66)/.32); $('stampb').style.transform=`scale(${1.5-0.5*cl(k,0,1.15)}) rotate(${-6+3*cl(k)}deg)`; $('stamp').style.opacity=cl((t-2.64)/.08); }
 if(scene($('s3'),t,3.54,11.4,'slide')){
   const m2=t>8.5; $('rlab').textContent=m2?'MANCHE 2 · FORCE':'MANCHE 1 · MUSCLE'; $('rlab').style.background=m2?'rgba(255,77,61,.25)':'';
   const a=t>=10.4?2:(t>=5.4?1:0), b=t>=5.6?1:0; $('sa').textContent=a; $('sb').textContent=b;
   const pa=t>=10.4?eb((t-10.4)/.3):(t>=5.4?eb((t-5.4)/.3):1), pb=t>=5.6?eb((t-5.6)/.3):1;
   $('sa').style.transform=`scale(${t<5.4?1:0.6+0.4*cl(pa,0,1.2)})`; $('sb').style.transform=`scale(${t<5.6?1:0.6+0.4*cl(pb,0,1.2)})`;
   $('sa').style.color=t>=10.4?'var(--red)':''; $('sa').style.textShadow=t>=10.4?`0 0 ${30+15*Math.sin(t*6)}px rgba(255,77,61,.7)`:'';
   const e=eb((t-6.5)/.35); $('eqw').style.opacity=cl(e); $('eq').style.transform=`scale(${0.6+0.4*cl(e,0,1.1)})`;
   $('eqt').textContent=t>=10.4?'LA FORCE : LOURD GAGNE':'ÉGALITÉ'; $('eq').style.background=t>=10.4?'var(--red)':'var(--off)';
   const c=eb((t-7.2)/.35); $('cond').style.opacity=cl(c)*(t>8.5?0.4:1); $('cond').style.transform=`scale(${0.6+0.4*cl(c,0,1.1)})`; $('src').style.opacity=eo((t-7.6)/.4);
   const fl=(t>8.5&&t<8.62)?0.15:0; $('rflash').style.opacity=t>10.4&&t<10.6?0.15*(1-(t-10.4)/.2):fl; }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/voix/v35.words.json',accent='#4DA3FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(77,163,255,.10) 0%,transparent 70%),linear-gradient(#070a10,#0B0B0F 40%,#070a10 60%,#08080a)',
  spot='rgba(77,163,255,.12)',hudl='LABO REPFIX · MATCH',hudr='CHARGES',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.64,3.54,8.5,11.4],framejs=framejs,renderjs=renderjs),'/tmp/rf/v80')
