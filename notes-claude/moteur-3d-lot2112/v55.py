# 55 — Défi 30 jours ép.2 : 50 squats par jour (série « défi 30 jours », habillage violet de la 53, mascotte squat vue de profil puis 3/4 ; nouveau : jauge de « difficulté » plate vs escalier).
# Sources : ACSM Position Stand 2009 (surcharge progressive, Med Sci Sports Exerc 41(3)) ; Schoenfeld et al. 2017 (dose-réponse volume, J Sports Sci) ; adaptations neurales des premières semaines (Moritani & deVries 1979).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=19.8; ENDT=15.24
css='''#cal{display:grid;grid-template-columns:repeat(7,104px);gap:12px;margin-top:30px}
#cal div{height:78px;border-radius:14px;background:rgba(242,241,236,.07);font-family:Mono;font-size:22px;color:rgba(242,241,236,.45);display:flex;align-items:flex-end;justify-content:flex-start;padding:8px 10px}
.tag{position:absolute;font-family:Inter;font-weight:800;font-size:36px;padding:10px 20px;border-radius:12px}
.st{display:flex;align-items:center;gap:20px;margin-top:30px}
.st .lb{width:330px;font-family:Inter;font-weight:800;font-size:38px;color:var(--off)}
.st .tr{width:440px;height:34px;border-radius:17px;background:rgba(242,241,236,.08);overflow:hidden}
.st .tr i{display:block;height:100%;width:0;border-radius:17px}
#gr{position:absolute;top:300px;left:0;width:840px;height:300px}
.step{position:absolute;bottom:0;width:190px;border-radius:12px 12px 0 0;background:var(--acc);box-shadow:0 0 30px rgba(178,140,255,.45);font-family:Mono;font-weight:700;font-size:23px;color:var(--bg);display:flex;align-items:flex-start;justify-content:center;padding-top:14px;text-align:center}'''
cells=''.join(f'<div>J{i}</div>' for i in range(1,31))
html=r'''
<div id="s1" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>DÉFI 30 JOURS · ÉPISODE 2</div>
 <div class="h" style="font-size:150px;margin-top:24px;white-space:nowrap" id="big">50 × 30</div>
 <div class="h" style="font-size:66px;margin-top:6px"><span class="line"><span>squats par jour,</span></span><span class="line"><span class="acc">pendant un mois&nbsp;?</span></span></div>
 <div class="mono" id="tot" style="margin-top:22px;font-size:28px">= 1 500 squats</div>
</div>
<div id="s2" class="layer" style="top:280px;height:1000px">
 <div class="mono">le journal du défi</div>
 <div id="cal">CELLS</div>
 <div id="t1" class="tag" style="top:540px;left:0;background:var(--red);color:#fff">Semaine 1 : les cuisses brûlent</div>
 <div id="t2" class="tag" style="top:630px;left:0;background:var(--lime);color:var(--bg)">Semaine 2 : ça devient facile</div>
</div>
<div id="s3" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>JOUR 30 · LE BILAN</div>
 <div class="h" style="font-size:76px;margin-top:22px"><span class="line"><span>Après un mois…</span></span></div>
 <div class="st" id="a1"><div class="lb">Endurance</div><div class="tr"><i id="i1" style="background:var(--lime)"></i></div></div>
 <div class="st" id="a2"><div class="lb">Volume jambes</div><div class="tr"><i id="i2" style="background:var(--red)"></i></div></div>
 <div class="h" id="peu" style="font-size:60px;margin-top:40px;color:var(--red)"><span class="line"><span>…si la difficulté</span></span><span class="line"><span>reste la même.</span></span></div>
</div>
<div id="s4" class="layer" style="top:280px;height:1000px">
 <div class="mono">le secret</div>
 <div class="h" style="font-size:92px;margin-top:10px"><span class="line"><span>La</span></span><span class="line"><span class="acc">surcharge.</span></span></div>
 <div id="gr">
  <div class="step" id="p1" style="left:0">+ CHARGE</div>
  <div class="step" id="p2" style="left:215px">+ LENT</div>
  <div class="step" id="p3" style="left:430px">+ PAUSE<br>EN BAS</div>
  <div class="step" id="p4" style="left:645px">1 JAMBE</div>
 </div>
</div>'''.replace('CELLS',cells)
cam=[[0,'side',1130,1.2,0,.95],[2.6,'side',1110,1.26,0,.95],
 [2.64,'main',1260,0.9,0,.4],[7.1,'main',1240,0.95,0,.4],
 [7.16,'side',1230,1.0,-60,.5],[13.04,'side',1210,1.05,-60,.5],
 [13.08,'main',1230,0.95,0,.55],[15.2,'main',1210,1.0,0,.55],
 [15.24,'main',1180,0.75,0,.16],[DUR,'main',1180,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.64?0.8:(t<7.16?1.05:(t<13.08?0.45:0.8)); const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,2.64)){ const k=eb((t-0.05)/.4); $('big').style.transform=`scale(${0.7+0.3*cl(k,0,1.1)})`; $('big').style.transformOrigin='0 50%'; $('big').style.opacity=cl(k);
   $('tot').style.opacity=eo((t-1.6)/.3);}
 if(scene($('s2'),t,2.64,7.16,'slide')){ const n=Math.floor(cl((t-2.75)/4.0)*30); document.querySelectorAll('#cal div').forEach((d,i)=>{const on=i<n; const w1=i<7, w2=i>=7&&i<14;
     d.style.background=on?(w1?'rgba(255,77,61,.85)':(w2?'rgba(182,255,59,.9)':'rgba(178,140,255,.85)')):'rgba(242,241,236,.07)'; d.style.color=on?'#0B0B0F':'rgba(242,241,236,.45)'; d.style.transform=(i===n-1)?'scale(1.12)':'none';});
   const a=eb((t-3.55)/.35), b=eb((t-5.05)/.35); $('t1').style.opacity=cl(a); $('t1').style.transform=`scale(${0.7+0.3*cl(a,0,1.15)})`; $('t2').style.opacity=cl(b); $('t2').style.transform=`scale(${0.7+0.3*cl(b,0,1.15)})`;}
 if(scene($('s3'),t,7.16,13.08,'zoom')){ [['a1','i1',8.25,.9],['a2','i2',9.5,.12]].forEach(([r,i,st,v])=>{const k=eo((t-st)/.8); $(r).style.opacity=eo((t-st+0.2)/.3); $(i).style.width=(100*v*k)+'%'});
   $('peu').style.display=t>10.4?'block':'none'; $('peu').querySelectorAll('.line>span').forEach((s,k)=>{const kk=eo((t-10.45-k*0.08)/.45); s.style.transform=`translateY(${(1-kk)*110}%)`});}
 if(scene($('s4'),t,13.08,15.24,'slide')){ [['p1',13.4,110],['p2',13.65,170],['p3',13.9,240],['p4',14.15,300]].forEach(([id,st,h])=>{const k=eb((t-st)/.4); $(id).style.height=(h*cl(k,0,1.1))+'px'; $(id).style.opacity=cl(k*3)});}
'''
build(dict(figdir=R+'rendus-3d/squat',words=R+'voix-stock/v10.words.json',accent='#B28CFF',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(178,140,255,.09) 0%,transparent 70%),linear-gradient(#0a090d,#0B0B0F 40%,#0d0b11 60%,#08080a)',
  spot='rgba(178,140,255,.13)',hudl='DÉFI 30 JOURS · EP.2',hudr='SQUATS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.64,7.16,13.08,15.24],framejs=framejs,renderjs=renderjs),'/tmp/rf/v55')
