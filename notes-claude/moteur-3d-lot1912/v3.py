import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=15.4; ENDT=10.3
css='''.clock{font-family:Mono;font-weight:700;letter-spacing:-6px;color:var(--acc);line-height:1}
.seg{width:110px;height:26px;border-radius:13px;background:rgba(242,241,236,.12);overflow:hidden}
.seg i{display:block;height:100%;width:0;background:var(--lime);box-shadow:0 0 20px rgba(182,255,59,.6)}'''
html=r'''
<div id="s1" class="layer" style="top:290px">
 <div class="mono">// ton record de planche&nbsp;?</div>
 <div id="clk" class="clock" style="font-size:250px;margin-top:6px">03:00</div>
 <div id="strk" style="position:absolute;left:-10px;width:820px;top:150px;height:16px;background:var(--red);transform-origin:0 50%;transform:scaleX(0) rotate(-6deg);box-shadow:0 0 30px rgba(255,77,61,.6)"></div>
 <div id="useless" class="h red" style="font-size:84px;margin-top:20px;display:none"><span class="line"><span>Presque inutile.</span></span></div>
</div>
<div id="s3" class="layer" style="top:290px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>PR STUART MCGILL · BIOMÉCANIQUE DU DOS</div>
 <div class="h" style="font-size:80px;margin-top:30px"><span class="line"><span>Le spécialiste</span></span><span class="line"><span>du dos conseille&nbsp;:</span></span></div>
 <div class="mono" style="margin-top:18px">université de waterloo · 30 ans de recherche</div>
</div>
<div id="s4" class="layer" style="top:290px">
 <div style="display:flex;align-items:flex-end;gap:26px"><div id="ten" class="clock" style="font-size:250px;color:var(--lime)">10</div><div class="h" style="font-size:90px;margin-bottom:30px">sec</div></div>
 <div class="mono" style="margin-top:4px">× répété · bien serré</div>
 <div style="display:flex;gap:14px;margin-top:26px" id="segs"><div class="seg"><i></i></div><div class="seg"><i></i></div><div class="seg"><i></i></div><div class="seg"><i></i></div><div class="seg"><i></i></div><div class="seg"><i></i></div></div>
</div>
<div id="s5" class="layer" style="top:290px">
 <div class="h" style="font-size:120px"><span class="line"><span>Plus court.</span></span><span class="line"><span class="lime">Plus fort.</span></span></div>
 <div class="mono" style="margin-top:24px">serre abdos + fessiers + poings · 10 s · repos · recommence</div>
</div>'''
cam=[[0,'orb',940,0.9,0,1],[1.45,'orb',930,0.95,0,1],
 [1.5,'orb',960,0.86,0,.35],[2.85,'orb',955,0.88,0,.35],
 [2.9,'orb',950,0.9,0,1],[4.95,'orb',935,0.97,0,1],
 [5.0,'orb',960,0.88,0,1],[8.5,'orb',940,0.96,0,1],
 [8.55,'orb',930,0.98,0,1],[10.25,'orb',920,1.04,0,1],
 [10.3,'orb',1120,0.75,0,.16],[DUR,'orb',1120,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ // orbite lente continue avec fondu entre images
  if(t<1.5) return 2+4*(t/1.5); if(t<2.9) return 6; if(t<5.0) return 16-6*((t-2.9)/2.1); if(t<8.55) return 16*(0.5-0.5*Math.cos((t-5.0)/3.55*Math.PI)); if(t<10.3) return 16-8*((t-8.55)/1.75); return 8; }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,2.9)){ const k=cl((t-0.2)/1.1); const sec=Math.max(0,180-Math.round(k*7)); $('clk').textContent='0'+Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0');
   $('strk').style.transform=`scaleX(${eo((t-1.5)/.25)}) rotate(-6deg)`; $('clk').style.opacity=t>1.55?.35:1; $('useless').style.display=t>1.5?'block':'none';
   $('useless').querySelectorAll('.line>span').forEach(s=>{const kk=eo((t-1.55)/.4); s.style.transform=`translateY(${(1-kk)*110}%)`});}
 let rf=0; {const d=t-1.5; if(d>=0&&d<.2) rf=.22*(1-d/.2)} $('rflash').style.opacity=rf;
 scene($('s3'),t,2.9,5.0,'slide');
 if(scene($('s4'),t,5.0,8.55,'zoom')){ const per=0.55; const segs=document.querySelectorAll('#segs i'); const tt=t-5.3;
   segs.forEach((s,i)=>{s.style.width=(100*cl((tt-i*per)/per))+'%'}); const cur=cl(Math.floor(tt/per),0,5); const kk=cl((tt-cur*per)/per);
   $('ten').textContent=String(Math.max(0,10-Math.floor(kk*10))).padStart(2,'0'); if(tt<0)$('ten').textContent='10';
   $('ten').style.transform=`scale(${1+0.04*Math.sin(t*20)})`; $('ten').style.transformOrigin='0 100%';}
 scene($('s5'),t,8.55,10.3,'slide');
'''
build(dict(figdir=R+'rendus-3d/gainage',words=R+'voix-stock/v3.words.json',accent='#FFB02E',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(255,176,46,.07) 0%,transparent 70%),linear-gradient(#0b0a08,#0B0B0F 40%,#0f0d0a 60%,#08080a)',
  spot='rgba(255,176,46,.11)',hudl='CHRONO · GAINAGE',hudr='MCGILL',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'orb':'orb'},cam=cam,cuts=[1.5,2.9,5.0,8.55,10.3],framejs=framejs,renderjs=renderjs),'/tmp/rf/v3')
