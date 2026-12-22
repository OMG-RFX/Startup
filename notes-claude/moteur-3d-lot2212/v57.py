# 57 — Pompes mains serrées ou écartées ? Format JAMAIS TESTÉ : « banc d'essai EMG » (sélecteur SERRÉES/ÉCARTÉES qui bascule + 2 oscilloscopes d'activité musculaire), accent jaune #FFD60A, nouvelle pose 3D (largeur des mains réglable, vue de face 3/4).
# Sources : Cogley et al. 2005, J Strength Cond Res 19(3):628-633 (EMG pectoral et triceps plus élevée mains serrées vs écartées) ; bonus chiffre : Ebben et al. 2011, JSCR 25(10):2891-2894 (pompe = ~64 % du poids du corps en haut, ~75 % en bas).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=14.2; ENDT=8.9
css='''#tog{display:inline-flex;margin-top:30px;border-radius:40px;background:rgba(242,241,236,.08);border:2px solid rgba(242,241,236,.18);padding:6px;position:relative}
#tog .o{position:relative;z-index:2;width:330px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:36px;padding:16px 0;color:var(--off)}
#knob{position:absolute;z-index:1;top:6px;bottom:6px;border-radius:34px;background:var(--acc)}
.osc{position:relative;height:200px;margin-top:14px;border-radius:18px;background:rgba(242,241,236,.04);border:2px solid rgba(242,241,236,.12);overflow:hidden}
.osc svg{position:absolute;left:0;top:56px}
.osc .t{position:absolute;left:18px;top:12px;font-family:Mono;font-weight:600;letter-spacing:3px;font-size:22px}
.osc .v{position:absolute;right:18px;top:10px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:32px}
.gl{position:absolute;inset:0;background-image:linear-gradient(rgba(242,241,236,.06) 1px,transparent 1px);background-size:100% 30px}'''
html=r'''
<div id="s1" class="layer" style="top:290px;height:900px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>BANC D'ESSAI · EMG</div>
 <div class="h" style="font-size:92px;margin-top:24px"><span class="line"><span>Tes pompes,</span></span><span class="line"><span><span class="acc">mains</span> comment&nbsp;?</span></span></div>
 <div id="tog"><div id="knob"></div><div class="o" id="tA">SERRÉES</div><div class="o" id="tB">ÉCARTÉES</div></div>
</div>
<div id="s2" class="layer" style="top:290px;height:900px">
 <div class="mono">// activité des muscles · électrodes</div>
 <div class="osc" id="o1"><div class="gl"></div><svg width="850" height="150"><polyline id="p1" fill="none" stroke="#FFD60A" stroke-width="4"/></svg><div class="t" style="color:#FFD60A">MAINS SERRÉES</div><div class="v acc" id="v1">PECS + TRICEPS ▲</div></div>
 <div class="osc" id="o2"><div class="gl"></div><svg width="850" height="150"><polyline id="p2" fill="none" stroke="#8a8a90" stroke-width="4"/></svg><div class="t" style="color:#b9b9bf">MAINS ÉCARTÉES</div><div class="v" id="v2" style="color:#b9b9bf">MOINS ▼</div></div>
 <div class="mono" id="src" style="margin-top:12px;font-size:20px">Cogley et al. 2005 · J Strength Cond Res</div>
</div>
<div id="s3" class="layer" style="top:290px;height:900px">
 <div class="chip"><span class="dot"></span>LE BON RÉGLAGE</div>
 <div class="h" style="font-size:84px;margin-top:22px"><span class="line"><span>Mains sous</span></span><span class="line"><span class="lime">ta poitrine.</span></span></div>
 <div class="mono" id="bon" style="margin-top:22px;font-size:24px;letter-spacing:2px;color:rgba(242,241,236,.75)">bonus · 1 pompe = ~64 % de ton poids (Ebben 2011)</div>
</div>'''
# caméra : bascule serrées/écartées pendant l'accroche, puis suit la voix
sw=[[0,'serre',1060,1.05,0,.95],[1.5,'serre',1055,1.07,0,.95],[1.55,'large',1060,1.05,0,.95],[2.4,'large',1055,1.07,0,.95]]
cam=sw+[[2.45,'serre',1030,1.15,0,.95],[5.4,'serre',1020,1.18,0,.95],
 [5.45,'large',1030,1.15,0,.95],[7.1,'large',1020,1.18,0,.95],
 [7.12,'serre',1000,1.3,0,.95],[8.85,'serre',990,1.35,0,.95],
 [8.9,'serre',1180,0.8,0,.14],[DUR,'serre',1180,0.83,0,.14]]
framejs=r'''function FRAME(t,c){ const ph=(t*0.6)%1; return 7.999*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,2.45)){ const c=camAt(t); const on=c.seq==='serre'; const a=$('tA'),b=$('tB');
   const kn=$('knob'); kn.style.left=(on?6:336)+'px'; kn.style.width='330px'; a.style.color=on?'#0B0B0F':'#F2F1EC'; b.style.color=on?'#F2F1EC':'#0B0B0F';
   $('tog').style.opacity=eo((t-0.35)/.3); }
 if(scene($('s2'),t,2.45,7.1,'slide')){
   const amp=(i,A,sp)=>{let pts=[];for(let x=0;x<=850;x+=10){const u=x/850; const y=75+A*Math.sin(u*22+t*sp)*Math.sin(u*5+t*1.3)*(0.6+0.4*Math.sin(x*0.37+t*9)); pts.push(x+','+y.toFixed(1))} return pts.join(' ')};
   const r1=eo((t-2.6)/.6), r2=eo((t-5.5)/.6);
   $('p1').setAttribute('points',amp(1,58*r1,9)); $('p2').setAttribute('points',amp(2,24*r2,7));
   $('o1').style.opacity=eo((t-2.5)/.3); $('o2').style.opacity=eo((t-5.45)/.3);
   const hl=t>2.6&&t<5.45; $('o1').style.borderColor=hl?'rgba(255,214,10,.75)':'rgba(242,241,236,.12)'; $('o1').style.boxShadow=hl?`0 0 ${30+15*Math.sin(t*8)}px rgba(255,214,10,.3)`:'none';
   $('v1').style.opacity=eo((t-3.3)/.3); $('v2').style.opacity=eo((t-6.2)/.3); $('src').style.opacity=eo((t-6.5)/.3);
   const ff=t>=5.45&&t<5.6?0.6*(1-(t-5.45)/.15):0; $('rflash').style.opacity=ff*0.25; }
 if(scene($('s3'),t,7.1,8.9,'zoom')){ $('bon').style.opacity=eo((t-7.6)/.3); }
 if(t>=7.1&&t<8.9){ $('figw').style.filter='none'; }
'''
build(dict(figdir='/tmp/mh/mains',words=R+'voix-stock/v4.words.json',accent='#FFD60A',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,214,10,.07) 0%,transparent 70%),linear-gradient(#0c0b08,#0B0B0F 40%,#0b0b0d 60%,#08080a)',
  spot='rgba(255,214,10,.11)',hudl='LABO REPFIX · EMG',hudr='PECS · TRICEPS',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'serre':'serre','large':'large'},cam=cam,cuts=[1.55,2.45,5.45,7.12,8.9],framejs=framejs,renderjs=renderjs),'/tmp/rf/v57')
# anti-fantôme : fondu entre 2 images resserré (gros déplacement entre images)
import re
_f='/tmp/rf/v57/index.html'; _h=open(_f).read().replace("$('figB').style.opacity=k;","$('figB').style.opacity=(k<0.5?0:1);"); open(_f,'w').write(_h)
