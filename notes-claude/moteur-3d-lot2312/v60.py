# 60 — 3 signes que tu t'entraînes pas assez dur. Format JAMAIS TESTÉ : « diagnostic / scanner » (la mascotte passe au scanner, 3 symptômes numérotés 1/3 2/3 3/3 avec un mini-visuel chacun : jauge d'effort, courbe plate, compteur de reps fantômes ; puis l'ordonnance « 1-2 reps de l'échec »). Accent orange brûlé #FF6A2B. Rendus 3D curl haltères (biceps en vert).
# Sources : Refalo et al. 2023, Sports Med 53(3):649-665 (proximité de l'échec et hypertrophie) ; Helms et al. 2016, Strength Cond J 38(4) (échelle RIR : répétitions en réserve).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=24.0; ENDT=19.1
css='''#scan{position:absolute;left:0;width:1080px;height:6px;background:var(--acc);box-shadow:0 0 30px 8px rgba(255,106,43,.6);display:none}
.sy{display:flex;align-items:center;gap:16px}
.sy .k{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:3px;color:var(--bg);background:var(--acc);padding:8px 14px;border-radius:6px}
.dots{display:flex;gap:10px}.dots i{width:16px;height:16px;border-radius:8px;background:rgba(242,241,236,.18)}
.vis{position:absolute;left:0;top:330px;width:850px;height:190px}
.rpe{display:flex;gap:10px;align-items:flex-end;height:150px}
.rpe i{width:68px;border-radius:10px 10px 4px 4px;background:rgba(242,241,236,.1)}
#ln path{fill:none;stroke:var(--acc);stroke-width:7;stroke-linecap:round;stroke-linejoin:round}
.rp{display:flex;gap:10px;flex-wrap:wrap;width:850px}
.rp b{width:66px;height:66px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-family:Mono;font-weight:700;font-size:26px;background:rgba(242,241,236,.08);color:rgba(242,241,236,.5)}
#rx{display:inline-flex;align-items:baseline;gap:18px;margin-top:34px;padding:24px 34px;border-radius:24px;background:var(--lime);color:var(--bg)}
#rx b{font-family:Arch;font-stretch:125%;font-weight:900;font-size:110px;letter-spacing:-3px;line-height:1}
#rx span{font-family:Inter;font-weight:800;font-size:40px}'''
def sy(n,h1,h2,vis):
    d=''.join(f'<i style="background:{"var(--acc)" if i<n else "rgba(242,241,236,.18)"}"></i>' for i in range(3))
    return f'''<div id="s{n+1}" class="layer" style="top:285px;height:1000px">
 <div class="sy"><span class="k">SYMPTÔME {n}/3</span><div class="dots">{d}</div></div>
 <div class="h" style="font-size:80px;margin-top:22px"><span class="line"><span>{h1}</span></span><span class="line"><span class="acc">{h2}</span></span></div>
 <div class="vis">{vis}</div></div>'''
rpe='<div class="rpe" id="rpe">'+''.join(f'<i style="height:{20+i*13}px"></i>' for i in range(10))+'</div><div class="mono" style="margin-top:12px;font-size:20px">effort ressenti · 1 → 10</div>'
ln='<svg id="ln" viewBox="0 0 850 190" width="850" height="190"><path id="lp" d="M10,120 L170,118 L330,121 L490,119 L650,120 L840,119"/></svg><div class="mono" style="font-size:20px">ta charge · 4 dernières semaines</div>'
rp='<div class="rp" id="rp">'+''.join(f'<b>{i}</b>' for i in range(1,16))+'</div>'
html=r'''<div id="scan"></div>
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>DIAGNOSTIC · 3 SIGNES</div>
 <div class="h" style="font-size:84px;margin-top:24px"><span class="line"><span>Tu t'entraînes</span></span><span class="line"><span class="acc">pas assez dur&nbsp;?</span></span></div>
 <div class="mono" id="n3" style="margin-top:24px;font-size:26px;color:var(--off)">le n°3 · <span class="acc">tu le fais à chaque séance</span></div>
</div>'''+sy(1,'Tu finis','sans grimacer.',rpe)+sy(2,'Tes charges','bloquées depuis 1 mois.',ln)+sy(3,'Tu stoppes à 10…','il en restait 5.',rp)+r'''
<div id="s5" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--lime)"><span class="dot"></span>L'ORDONNANCE</div>
 <div class="h" style="font-size:80px;margin-top:22px"><span class="line"><span>Finis tes séries</span></span><span class="line"><span>à…</span></span></div>
 <div id="rx"><b>1-2</b><span>reps de l'échec</span></div>
 <div class="mono" id="src" style="margin-top:22px;font-size:19px">Refalo et al. 2023 · Sports Med · échelle RIR</div>
</div>'''
cam=[[0,'main',1110,0.95,30,.9],[5.15,'main',1090,1.0,30,.9],
 [5.2,'main',1150,0.82,160,.6],[8.25,'main',1140,0.86,160,.6],
 [8.28,'main',1150,0.82,-150,.6],[11.32,'main',1140,0.86,-150,.6],
 [11.36,'main',1170,0.78,160,.55],[15.24,'main',1160,0.82,160,.55],
 [15.28,'main',1130,0.92,0,.75],[19.05,'main',1110,0.98,0,.75],
 [19.1,'main',1180,0.72,0,.16],[DUR,'main',1180,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ let sp=0.55; if(t>=11.36&&t<15.24) sp=0.95; if(t>=15.28&&t<19.1) sp=0.4; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 const sc=$('scan'); const son=t<5.15&&t>0.2; sc.style.display=son?'block':'none'; if(son){ const y=900+500*(0.5-0.5*Math.cos((t-0.2)*1.6)); sc.style.top=y+'px'; sc.style.opacity=0.8; }
 if(scene($('s1'),t,0.0,5.2)){ $('n3').style.opacity=eo((t-2.5)/.35); }
 if(scene($('s2'),t,5.2,8.28,'slide')){ document.querySelectorAll('#rpe i').forEach((e,i)=>{const on=i<Math.round(4*eo((t-5.6)/1.2)); e.style.background=on?'var(--acc)':'rgba(242,241,236,.1)'; e.style.boxShadow=on?'0 0 16px rgba(255,106,43,.5)':'none';}); }
 if(scene($('s3'),t,8.28,11.36,'slide')){ const L=1100; const p=$('lp'); p.style.strokeDasharray=L; p.style.strokeDashoffset=L*(1-eio((t-8.6)/1.4)); }
 if(scene($('s4'),t,11.36,15.28,'slide')){ document.querySelectorAll('#rp b').forEach((e,i)=>{ const done=i<Math.min(10,Math.floor((t-11.6)/0.1)); const ghost=i>=10&&t>13.8;
   e.style.background=done?'var(--off)':(ghost?'rgba(255,106,43,.15)':'rgba(242,241,236,.08)'); e.style.color=done?'var(--bg)':(ghost?'var(--acc)':'rgba(242,241,236,.5)');
   e.style.border=ghost?'2px dashed var(--acc)':'2px solid transparent'; e.style.transform=ghost?`scale(${1+0.06*Math.sin(t*8+i)})`:'none'; }); }
 if(scene($('s5'),t,15.28,19.1,'zoom')){ const b=eb((t-16.3)/.45); $('rx').style.transform=`scale(${0.6+0.4*cl(b,0,1.1)})`; $('rx').style.opacity=cl(b); $('src').style.opacity=eo((t-17.2)/.4); }
'''
build(dict(figdir='/tmp/mh/curl',words='/tmp/rf/vx/v12.words.json',accent='#FF6A2B',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,106,43,.08) 0%,transparent 70%),linear-gradient(#0d0a08,#0B0B0F 40%,#0d0a09 60%,#08080a)',
  spot='rgba(255,106,43,.12)',hudl='LABO REPFIX · DIAGNOSTIC',hudr='BICEPS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main'},cam=cam,cuts=[5.2,8.28,11.36,15.28,19.1],framejs=framejs,renderjs=renderjs),'/tmp/rf/v60')
