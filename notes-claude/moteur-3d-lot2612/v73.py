# 73 — Le bilan muscu avant le 31/12. Format JAMAIS TESTÉ : « fiche bilan à remplir » (compte à rebours J-5 avant le 31.12, puis formulaire en 3 lignes qui se remplit au rythme de la voix : 3 charges, semainier des séances, cible d'objectif pour mars), puis 2 colonnes « tu notes / tu notes pas » + objectif à écrire en commentaire. Inspiré mindsetandupgrade (« Fais ce bilan avant le 31 décembre », 86 k). Accent bleu glacier #8FE3FF. Rendus 3D curl.
# Source : Harkin et al. 2016, Psychological Bulletin 142(2):198-229 (méta-analyse, 138 études : suivre ses progrès augmente l'atteinte des objectifs, surtout quand on les note).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=22.2; ENDT=17.0
css='''#cd{font-family:Arch;font-stretch:125%;font-weight:900;font-size:250px;color:var(--acc);letter-spacing:-8px;line-height:1;margin-top:30px;text-shadow:0 0 40px rgba(143,227,255,.35);white-space:nowrap}
#form{margin-top:10px}
.fr{margin-top:34px;opacity:.2}
.fl{display:flex;align-items:center;gap:16px}
.n{width:62px;height:62px;border-radius:50%;background:var(--acc);color:#0B0B0F;font-family:Arch;font-stretch:125%;font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center}
.ft{font-family:Inter;font-weight:800;font-size:40px;color:var(--off)}
.fields{display:flex;gap:14px;margin-top:16px;margin-left:78px}
.fd{border-bottom:3px solid rgba(242,241,236,.35);padding:6px 4px;font-family:Mono;font-weight:700;font-size:26px;color:rgba(242,241,236,.6);width:220px;white-space:nowrap}
.fd b{color:var(--acc)}
.dots{display:flex;gap:12px;margin-top:16px;margin-left:78px}
.dd{width:70px;height:70px;border-radius:14px;border:3px solid rgba(242,241,236,.2);font-family:Mono;font-weight:700;font-size:24px;color:rgba(242,241,236,.5);display:flex;align-items:center;justify-content:center}
#tgt{margin-left:78px;margin-top:12px}
#cols{display:flex;gap:40px;align-items:flex-end;height:430px;margin-top:40px}
.col{width:260px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.bar{width:200px;border-radius:18px 18px 6px 6px}
.cl{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:2px;margin-top:14px;white-space:nowrap}'''
tgt='<svg id="tgt" width="150" height="150" viewBox="-50 -50 100 100"><g id="tg"><circle r="44" fill="none" stroke="rgba(242,241,236,.35)" stroke-width="4"/><circle r="29" fill="none" stroke="rgba(242,241,236,.35)" stroke-width="4"/><circle r="13" fill="var(--acc)"/></g><g id="arw"><line x1="-90" y1="-90" x2="-3" y2="-3" stroke="var(--lime)" stroke-width="6" stroke-linecap="round"/><path d="M-3,-3 l-4,-16 m4,16 l-16,-4" stroke="var(--lime)" stroke-width="6" stroke-linecap="round" fill="none"/></g></svg>'
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>AVANT LE 31.12</div>
 <div class="h" style="font-size:74px;margin-top:22px"><span class="line"><span>Fais ce</span></span><span class="line"><span class="acc">bilan</span></span></div>
 <div id="cd">J-5</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// fiche bilan · 2026</div>
 <div id="form">
  <div class="fr" id="f1"><div class="fl"><div class="n">1</div><div class="ft">Tes charges aujourd'hui</div></div>
   <div class="fields"><div class="fd" id="a1">SQUAT <b></b></div><div class="fd" id="a2">COUCHÉ <b></b></div></div>
   <div class="fields"><div class="fd" id="a3">TIRAGE <b></b></div></div></div>
  <div class="fr" id="f2"><div class="fl"><div class="n">2</div><div class="ft">Séances / semaine</div></div>
   <div class="dots">'''+''.join(f'<div class="dd" id="w{i}">{d}</div>' for i,d in enumerate('LMMJVSD'))+r'''</div></div>
  <div class="fr" id="f3"><div class="fl"><div class="n">3</div><div class="ft">Ton objectif pour mars</div></div>'''+tgt+r'''</div>
 </div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:66px"><span class="line"><span>Ceux qui notent</span></span><span class="line"><span class="acc">atteignent plus</span></span></div>
 <div id="cols"><div class="col"><div class="bar" id="b1" style="background:rgba(242,241,236,.18)"></div><div class="cl" style="color:rgba(242,241,236,.6)">TU NOTES PAS</div></div>
 <div class="col"><div class="bar" id="b2" style="background:var(--lime)"></div><div class="cl lime">TU NOTES</div></div></div>
 <div class="mono" id="src" style="margin-top:24px;font-size:19px">Harkin et al. 2016 · Psychological Bulletin</div>
 <div style="margin-top:26px"><span class="chip" id="chp" style="font-size:26px"><span class="dot"></span>ÉCRIS TON OBJECTIF EN COMMENTAIRE</span></div>
</div>'''
cam=[[0,'main',1060,0.76,40,.85],[2.4,'main',1050,0.8,40,.85],
 [2.45,'side',1120,0.5,150,.2],[12.85,'side',1110,0.52,150,.2],
 [12.9,'main',1320,0.55,0,.25],[16.95,'main',1310,0.57,0,.25],
 [17.0,'main',1150,0.7,0,.16],[DUR,'main',1150,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.45?0.8:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,2.45)){ const d=t<0.6?9:(t<1.2?(9-Math.floor((t-0.6)*7)):5); $('cd').textContent='J-'+Math.max(5,d); $('cd').style.transform=`scale(${1+0.04*Math.sin(t*9)})`; }
 if(scene($('s2'),t,2.45,12.9,'slide')){ const rows=[[2.45,'f1'],[6.55,'f2'],[10.05,'f3']];
   rows.forEach(([st,id],i)=>{const nx=i<2?rows[i+1][0]:99; const e=$(id); e.style.opacity=t<st?.2:(t<nx?1:.55); e.style.transform=`translateX(${t>=st&&t<st+.3?(1-eo((t-st)/.3))*-30:0}px)`});
   const typ=(id,st,txt)=>{const n=Math.floor(cl((t-st)/.5)*txt.length); const cur=(t>st&&t<st+1.2&&Math.floor(t*4)%2==0)?'|':''; document.querySelector('#'+id+' b').textContent=txt.slice(0,n)+cur;};
   typ('a1',3.5,'__ kg'); typ('a2',4.25,'__ kg'); typ('a3',4.95,'__ kg');
   for(let i=0;i<7;i++){ const on=[0,2,4].includes(i)&&t>7.7+i*0.25; const e=$('w'+i); e.style.background=on?'var(--acc)':'transparent'; e.style.color=on?'#0B0B0F':'rgba(242,241,236,.5)'; e.style.borderColor=on?'var(--acc)':'rgba(242,241,236,.2)'; }
   const a=eo((t-11.3)/.45); $('arw').setAttribute('transform',`translate(${(1-a)*-60},${(1-a)*-60})`); $('arw').style.opacity=cl((t-11.3)/.1);
   $('tg').setAttribute('transform',`scale(${1+(t>11.75&&t<12.1?0.12*Math.sin((t-11.75)/.35*Math.PI):0)})`); }
 if(scene($('s3'),t,12.9,17.0,'zoom')){ $('b1').style.height=(eo((t-13.4)/.6)*150)+'px'; $('b2').style.height=(eo((t-14.6)/.8)*360)+'px';
   $('b2').style.boxShadow=t>15.3?'0 0 40px rgba(182,255,59,.45)':'none'; $('src').style.opacity=eo((t-14.2)/.4);
   const c=eb((t-15.6)/.35); $('chp').style.opacity=cl(c); $('chp').style.transform=`scale(${0.7+0.3*cl(c,0,1.1)})`; }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/vx/v30.words.json',accent='#8FE3FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(143,227,255,.10) 0%,transparent 70%),linear-gradient(#070c10,#0B0B0F 40%,#070b0e 60%,#08080a)',
  spot='rgba(143,227,255,.12)',hudl='LABO REPFIX · BILAN',hudr='31.12',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.45,12.9,17.0],framejs=framejs,renderjs=renderjs),'/tmp/rf/v73')
