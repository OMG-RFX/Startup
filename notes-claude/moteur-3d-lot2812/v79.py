# 79 — Résolution du 1er janvier : 6 séances ? Commence par 2. Format JAMAIS TESTÉ : « post-it de résolution + jauge des 66 jours » :
# post-it 2027 avec 6 cases → 4 cases arrachées qui s'envolent, compteur 0→66 jours dans un anneau qui se remplit,
# puis frise JAN-FÉV-MAR : la ligne « 6 » se casse en février, la ligne « 2 » continue jusqu'en mars. Accent lilas #C6A7FF. Mascotte pompe.
# Source : Lally, van Jaarsveld, Potts & Wardle 2010, Eur J Soc Psychol 40(6):998-1009 (automatisme atteint en 66 jours en médiane, 18 à 254 jours).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=16.2; ENDT=11.3
css='''#note{position:absolute;left:120px;top:700px;width:560px;padding:34px 40px;border-radius:12px;background:#F2E9A8;transform:rotate(-4deg);box-shadow:0 30px 60px rgba(0,0,0,.6)}
#note .nt{font-family:Arch;font-stretch:110%;font-weight:900;font-size:44px;color:#1a1a1a;letter-spacing:-1px}
.cases{display:flex;gap:16px;margin-top:22px}
.cb{width:62px;height:62px;border-radius:10px;border:5px solid #1a1a1a;position:relative}
.cb.ok:after{content:"✓";position:absolute;left:8px;top:-12px;font-size:60px;font-weight:900;color:#1a1a1a}
#big2{position:absolute;left:0;right:110px;top:300px;text-align:center}
#ringw{position:absolute;left:250px;top:340px;width:470px;height:470px}
#ringn{position:absolute;left:250px;width:470px;top:430px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:190px;color:var(--off);letter-spacing:-6px;line-height:1}
#ringl{position:absolute;left:250px;width:470px;top:640px;text-align:center}
.tl{position:relative;height:170px;margin-top:60px}
.tlab{font-family:Arch;font-stretch:125%;font-weight:900;font-size:58px;color:var(--off);white-space:nowrap}
.bar{position:absolute;left:0;top:76px;height:40px;border-radius:20px}
.mo{display:flex;justify-content:space-between;width:840px;font-family:Mono;font-weight:700;font-size:26px;color:rgba(242,241,236,.6);margin-top:50px}'''
cases=''.join(f'<div class="cb" id="c{i}"></div>' for i in range(6))
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>RÉSOLUTION 2027</div>
 <div class="h" style="font-size:84px;margin-top:24px"><span class="line"><span>6 séances</span></span><span class="line"><span class="acc">par&nbsp;semaine&nbsp;?</span></span></div>
</div>
<div id="s1n" class="full"><div id="note"><div class="nt">MOI EN 2027 :</div><div class="cases">'''+cases+'''</div></div></div>
<div id="s2" class="full"><div id="big2" class="h" style="font-size:110px"><span class="line"><span>Commence</span></span><span class="line"><span class="acc">par 2.</span></span></div></div>
<div id="s3" class="full">
 <svg id="ringw" viewBox="0 0 470 470"><circle cx="235" cy="235" r="200" fill="none" stroke="rgba(242,241,236,.1)" stroke-width="34"/><circle id="arc" cx="235" cy="235" r="200" fill="none" stroke="var(--acc)" stroke-width="34" stroke-linecap="round" stroke-dasharray="1257" stroke-dashoffset="1257" transform="rotate(-90 235 235)"/></svg>
 <div id="ringn">0</div><div id="ringl" class="mono" style="font-size:30px;color:var(--off)">JOURS</div>
 <div class="mono" id="aut" style="position:absolute;left:60px;right:170px;top:880px;text-align:center;font-size:28px;color:var(--off)">pour qu'une habitude devienne automatique</div>
 <div class="mono" id="src" style="position:absolute;left:60px;right:170px;top:940px;text-align:center;font-size:19px">Lally et al. 2010 · Eur J Soc Psychol · médiane</div>
</div>
<div id="s4" class="layer" style="top:300px;height:1000px">
 <div class="mono">// ce qui tient jusqu'au printemps</div>
 <div class="mo" style="margin-top:80px"><span>JAN</span><span>FÉV</span><span>MAR</span></div>
 <div class="tl"><div class="tlab" id="l6">6 / SEMAINE</div><div class="bar" id="b6" style="background:var(--red)"></div><div class="bar" id="b6b" style="background:var(--red);opacity:.35"></div><div id="x6" class="h red" style="position:absolute;top:50px;font-size:90px">✗</div></div>
 <div class="tl"><div class="tlab" id="l2">2 / SEMAINE</div><div class="bar" id="b2" style="background:var(--acc)"></div><div id="v2" class="h acc" style="position:absolute;top:40px;left:850px;font-size:110px">✓</div></div>
 <div style="margin-top:50px"><span class="chip" id="win" style="font-size:30px;background:var(--acc)"><span class="dot"></span>2 TENUES &gt; 6 ABANDONNÉES</span></div>
</div>'''
cam=[[0,'main',1060,0.95,40,.95],[3.2,'main',1050,1.0,40,.95],
 [3.24,'elev',1220,0.75,0,.4],[4.38,'elev',1220,0.77,0,.4],
 [4.42,'main',1250,0.6,0,.18],[7.95,'main',1250,0.62,0,.18],
 [8.0,'close',1300,0.6,0,.2],[11.25,'close',1300,0.62,0,.2],
 [11.3,'main',1130,0.75,0,.16],[DUR,'main',1130,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ const ph=(t*0.6)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,3.24);
 if(scene($('s1n'),t,0.5,4.38)){ const k=eb((t-0.6)/.4); $('note').style.transform=`rotate(-4deg) scale(${0.6+0.4*cl(k,0,1.1)})`; $('note').style.opacity=cl(k);
   for(let i=0;i<6;i++){ const ck=t>1.9+i*0.12; $('c'+i).className='cb'+(ck?' ok':'');
     const fly=i>=2?cl((t-3.35-(i-2)*0.08)/.55):0; $('c'+i).style.transform=`translate(${fly*(200+i*40)}px,${-fly*(500+i*60)}px) rotate(${fly*(140+i*30)}deg)`; $('c'+i).style.opacity=1-fly; }
   $('note').style.top=(t>3.24? lerp(700,960,eio((t-3.24)/.4)) : 700)+'px'; }
 scene($('s2'),t,3.24,4.42,'zoom');
 if(scene($('s3'),t,4.42,8.0,'zoom')){ const k=eio((t-4.7)/1.2); const n=Math.round(66*k); $('ringn').textContent=n; $('arc').setAttribute('stroke-dashoffset',1257*(1-k));
   $('ringn').style.transform=`scale(${n===66?1+0.06*Math.sin((t-5.9)*10)*Math.max(0,1-(t-5.9)):1})`; $('aut').style.opacity=eo((t-6.2)/.3); $('src').style.opacity=eo((t-6.8)/.4); }
 if(scene($('s4'),t,8.0,11.3,'slide')){
   const k6=eio((t-8.1)/.7), k2=eio((t-8.3)/1.6);
   $('b6').style.width=(560*Math.min(k6,1)*0.62)+'px'; const brk=t>8.95; $('b6').style.width=(brk?347:560*k6*0.62)+'px';
   $('b6b').style.left='370px'; $('b6b').style.width='120px'; $('b6b').style.opacity=brk?0.35*cl(1-(t-9.0)/.6):0; $('b6b').style.transform=`translateY(${brk?60*cl((t-9.0)/.6):0}px) rotate(${brk?20*cl((t-9.0)/.6):0}deg)`;
   $('x6').style.left='360px'; $('x6').style.opacity=eo((t-9.6)/.25); $('rflash').style.opacity=(t>9.6&&t<9.85)?0.15*(1-(t-9.6)/.25):0;
   $('b2').style.width=(720*k2)+'px'; $('v2').style.opacity=eo((t-9.9)/.25); $('v2').style.left='735px';
   const c=eb((t-10.2)/.35); $('win').style.opacity=cl(c); $('win').style.transform=`scale(${0.6+0.4*cl(c,0,1.1)})`; }
'''
build(dict(figdir='/tmp/mh/pompe',words='/tmp/rf/voix/v34.words.json',accent='#C6A7FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(198,167,255,.10) 0%,transparent 70%),linear-gradient(#0c0a10,#0B0B0F 40%,#0c0a10 60%,#08080a)',
  spot='rgba(198,167,255,.12)',hudl='LABO REPFIX · 2027',hudr='HABITUDE',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'main':'main','elev':'elev','close':'close'},cam=cam,cuts=[3.24,4.42,8.0,11.3],framejs=framejs,renderjs=renderjs),'/tmp/rf/v79')
