# 53 — 100 pompes par jour pendant 30 jours (format JAMAIS TESTÉ : « défi 30 jours / calendrier », violet, pompe)
# Source : surcharge progressive (ACSM Position Stand 2009, Med Sci Sports Exerc 41(3)) ; Schoenfeld 2017 (dose-réponse volume) ; adaptations neurales des premières semaines (Moritani & deVries 1979).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=19.1; ENDT=14.15
css='''#cal{display:grid;grid-template-columns:repeat(7,104px);gap:12px;margin-top:30px}
#cal div{height:78px;border-radius:14px;background:rgba(242,241,236,.07);font-family:Mono;font-size:22px;color:rgba(242,241,236,.45);display:flex;align-items:flex-end;justify-content:flex-start;padding:8px 10px}
.tag{position:absolute;font-family:Inter;font-weight:800;font-size:36px;padding:10px 20px;border-radius:12px}
.st{display:flex;align-items:center;gap:20px;margin-top:30px}
.st .lb{width:250px;font-family:Inter;font-weight:800;font-size:38px;color:var(--off)}
.st .tr{width:520px;height:34px;border-radius:17px;background:rgba(242,241,236,.08);overflow:hidden}
.st .tr i{display:block;height:100%;width:0;border-radius:17px}
.step{position:absolute;bottom:0;width:180px;border-radius:12px 12px 0 0;background:var(--acc);box-shadow:0 0 30px rgba(178,140,255,.45);font-family:Mono;font-weight:700;font-size:24px;color:var(--bg);display:flex;align-items:flex-start;justify-content:center;padding-top:14px}'''
cells=''.join(f'<div>J{i}</div>' for i in range(1,31))
html=r'''
<div id="s1" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>DÉFI 30 JOURS · ÉPISODE 1</div>
 <div class="h" style="font-size:150px;margin-top:24px;white-space:nowrap" id="big">100 × 30</div>
 <div class="h" style="font-size:66px;margin-top:6px"><span class="line"><span>pompes par jour,</span></span><span class="line"><span class="acc">pendant un mois&nbsp;?</span></span></div>
 <div class="mono" id="tot" style="margin-top:22px;font-size:28px">= 3 000 pompes</div>
</div>
<div id="s2" class="layer" style="top:280px;height:1000px">
 <div class="mono">le journal du défi</div>
 <div id="cal">CELLS</div>
 <div id="t1" class="tag" style="top:540px;left:0;background:var(--red);color:#fff">Semaine 1 : courbatures</div>
 <div id="t2" class="tag" style="top:630px;left:0;background:var(--lime);color:var(--bg)">Semaine 2 : tu vas plus vite</div>
</div>
<div id="s3" class="layer" style="top:280px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>JOUR 30 · LE BILAN</div>
 <div class="h" style="font-size:76px;margin-top:22px"><span class="line"><span>Après un mois…</span></span></div>
 <div class="st" id="a1"><div class="lb">Force</div><div class="tr"><i id="i1" style="background:var(--lime)"></i></div></div>
 <div class="st" id="a2"><div class="lb">Endurance</div><div class="tr"><i id="i2" style="background:var(--lime)"></i></div></div>
 <div class="st" id="a3"><div class="lb">Volume pecs</div><div class="tr"><i id="i3" style="background:var(--red)"></i></div></div>
 <div class="h" id="peu" style="font-size:64px;margin-top:40px;color:var(--red)"><span class="line"><span>…si l'effort ne monte</span></span><span class="line"><span>jamais.</span></span></div>
</div>
<div id="s4" class="layer" style="top:280px;height:1000px">
 <div class="mono">le secret</div>
 <div class="h" style="font-size:92px;margin-top:10px"><span class="line"><span>La</span></span><span class="line"><span class="acc">surcharge.</span></span></div>
 <div style="position:absolute;top:420px;left:0;width:860px;height:330px">
  <div class="step" id="p1" style="left:0">+ REPS</div>
  <div class="step" id="p2" style="left:220px">+ LENT</div>
  <div class="step" id="p3" style="left:440px">+ PIEDS ↑</div>
  <div class="step" id="p4" style="left:660px">+ LEST</div>
 </div>
</div>'''.replace('CELLS',cells)
cam=[[0,'main',1220,0.82,0,.5],[2.4,'main',1210,0.86,0,.5],
 [2.45,'close',1240,0.78,0,.25],[6.15,'close',1230,0.82,0,.25],
 [6.2,'main',1260,0.78,0,.3],[12.1,'main',1240,0.84,0,.3],
 [12.15,'elev',1240,0.86,40,.35],[14.1,'elev',1220,0.92,40,.35],
 [14.15,'main',1180,0.7,0,.16],[DUR,'main',1180,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.45?0.9:(t<6.2?1.1:0.5); const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,2.45)){ const k=eb((t-0.05)/.4); $('big').style.transform=`scale(${0.7+0.3*cl(k,0,1.1)})`; $('big').style.transformOrigin='0 50%'; $('big').style.opacity=cl(k);
   $('tot').style.opacity=eo((t-1.5)/.3);}
 if(scene($('s2'),t,2.45,6.2,'slide')){ const n=Math.floor(cl((t-2.6)/3.2)*30); document.querySelectorAll('#cal div').forEach((d,i)=>{const on=i<n; const w1=i<7, w2=i>=7&&i<14;
     d.style.background=on?(w1?'rgba(255,77,61,.85)':(w2?'rgba(182,255,59,.9)':'rgba(178,140,255,.85)')):'rgba(242,241,236,.07)'; d.style.color=on?'#0B0B0F':'rgba(242,241,236,.45)'; d.style.transform=(i===n-1)?'scale(1.12)':'none';});
   const a=eb((t-2.9)/.35), b=eb((t-4.35)/.35); $('t1').style.opacity=cl(a); $('t1').style.transform=`scale(${0.7+0.3*cl(a,0,1.15)})`; $('t2').style.opacity=cl(b); $('t2').style.transform=`scale(${0.7+0.3*cl(b,0,1.15)})`;}
 if(scene($('s3'),t,6.2,12.15,'zoom')){ [['a1','i1',7.6,.78],['a2','i2',7.9,.95],['a3','i3',9.1,.12]].forEach(([r,i,st,v])=>{const k=eo((t-st)/.8); $(r).style.opacity=eo((t-st+0.2)/.3); $(i).style.width=(100*v*k)+'%'});
   $('peu').style.display=t>10.1?'block':'none'; $('peu').querySelectorAll('.line>span').forEach((s,k)=>{const kk=eo((t-10.15-k*0.08)/.45); s.style.transform=`translateY(${(1-kk)*110}%)`});}
 if(scene($('s4'),t,12.15,14.15,'slide')){ [['p1',12.5,110],['p2',12.75,170],['p3',13.0,240],['p4',13.25,320]].forEach(([id,st,h])=>{const k=eb((t-st)/.4); $(id).style.height=(h*cl(k,0,1.1))+'px'; $(id).style.opacity=cl(k*3)});}
'''
build(dict(figdir=R+'rendus-3d/pompe',words=R+'voix-stock/v5.words.json',accent='#B28CFF',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(178,140,255,.09) 0%,transparent 70%),linear-gradient(#0a090d,#0B0B0F 40%,#0d0b11 60%,#08080a)',
  spot='rgba(178,140,255,.13)',hudl='DÉFI 30 JOURS · EP.1',hudr='POMPES',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'main':'main','close':'close','elev':'elev'},cam=cam,cuts=[2.45,6.2,12.15,14.15],framejs=framejs,renderjs=renderjs),'/tmp/rf/v53')
