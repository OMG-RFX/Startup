# 62 — Le test de la chaise contre le mur. Format JAMAIS TESTÉ : « chrono + paliers » (anneau chronomètre qui tourne en accéléré, échelle de 3 paliers qui s'allument, rapporteur d'angle 90° au genou, mur dessiné derrière la mascotte). Accent bleu électrique #4D7CFF. Rendus 3D squat (profil, pose tenue en bas).
# Repères : tests de terrain d'endurance isométrique des quadriceps (wall-sit test, Topend Sports ; McArdle, Katch & Katch, Exercise Physiology) — présentés comme des repères indicatifs, pas des normes.
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=18.4; ENDT=13.35
css='''#wall{position:absolute;top:0;width:26px;height:600px;background:linear-gradient(90deg,rgba(77,124,255,.0),rgba(77,124,255,.35));border-right:4px solid var(--acc);box-shadow:8px 0 30px rgba(77,124,255,.35)}
#ang{position:absolute;width:220px;height:220px}
#ang path{fill:none;stroke:var(--lime);stroke-width:6;stroke-linecap:round}
#angl{position:absolute;font-family:Arch;font-stretch:125%;font-weight:900;font-size:64px;color:var(--lime);text-shadow:0 0 20px rgba(182,255,59,.6)}
#ring{position:absolute;left:0;top:70px;width:300px;height:300px}
#ring circle{fill:none;stroke-width:16}
#clk{position:absolute;left:0;top:178px;width:300px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:76px;color:var(--off);letter-spacing:-2px}
.lv{position:absolute;left:340px;width:510px;height:100px;border-radius:20px;display:flex;align-items:center;gap:18px;padding:0 22px;background:rgba(242,241,236,.05);border:2px solid rgba(242,241,236,.14)}
.lv b{font-family:Mono;font-weight:700;font-size:26px;white-space:nowrap;width:120px}
.lv span{font-family:Inter;font-weight:800;font-size:34px;color:var(--off);white-space:nowrap}
.bub{position:relative;display:inline-flex;align-items:center;gap:18px;margin-top:34px;padding:26px 34px;border-radius:30px 30px 30px 6px;background:var(--off);color:var(--bg);font-family:Inter;font-weight:800;font-size:50px}
.bub .av{width:62px;height:62px;border-radius:31px;background:var(--acc)}'''
html=r'''
<div id="wall"></div>
<svg id="ang" viewBox="0 0 220 220"><path d="M110,20 L110,110 L200,110"/><path d="M110,70 A40,40 0 0 0 150,110" style="stroke:var(--off);stroke-width:4"/></svg><div id="angl">90°</div>
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc);color:#fff"><span class="dot" style="background:#fff"></span>LE TEST DE LA CHAISE</div>
 <div class="h" style="font-size:84px;margin-top:24px"><span class="line"><span>Dos au mur.</span></span><span class="line"><span class="acc">Tu tiens</span></span><span class="line"><span class="acc">combien&nbsp;?</span></span></div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// ton chrono · repères</div>
 <svg id="ring" viewBox="0 0 300 300"><circle cx="150" cy="150" r="130" stroke="rgba(242,241,236,.1)"/><circle id="rc" cx="150" cy="150" r="130" stroke="var(--acc)" stroke-linecap="round" transform="rotate(-90 150 150)" stroke-dasharray="817" stroke-dashoffset="817"/></svg>
 <div id="clk">0:00</div>
 <div class="lv" id="v1" style="top:60px"><b style="color:var(--red)">&lt; 30 S</b><span>À la traîne</span></div>
 <div class="lv" id="v2" style="top:178px"><b style="color:#FFC23C">&gt; 1 MIN</b><span>Solide</span></div>
 <div class="lv" id="v3" style="top:296px"><b style="color:var(--lime)">&gt; 2 MIN</b><span>Au-dessus du lot</span></div>
 <div class="mono" id="src" style="position:absolute;left:0;top:440px;font-size:19px">repères indicatifs · test de terrain (wall-sit)</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// à toi</div>
 <div class="h" style="font-size:96px;margin-top:20px"><span class="line"><span>Ton temps</span></span><span class="line"><span class="acc" style="font-size:74px">en commentaire</span></span></div>
 <div class="bub" id="bub"><span class="av"></span><span>1:12 🔥</span></div>
</div>'''
cam=[[0,'side',1080,1.05,35,1],[4.4,'side',1065,1.12,35,1],
 [4.44,'side',1150,0.9,90,.55],[11.84,'side',1130,0.95,90,.55],
 [11.88,'side',1180,0.85,80,.3],[13.3,'side',1170,0.88,80,.3],
 [13.35,'main',1180,0.75,0,.16],[DUR,'main',1180,0.78,0,.16]]
framejs=r'''function FRAME(t,c){ if(t>=13.35){const ph=(t*0.6)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI));} const down=eio(cl(t/0.9)); return 16*down + (t>1?0.25*Math.sin(t*40)*cl((t-6)/6):0); }'''
renderjs=r'''
 const c=camAt(t); const S=c.s, X=540+c.x, Y=c.y;
 // mur derrière le dos de la mascotte (profil) + angle au genou, calés sur les stills
 const won=t<ENDT; $('wall').style.display=won?'block':'none'; $('wall').style.left=(X+WX*S-26)+'px'; $('wall').style.top=(Y+(270-540)*S)+'px'; $('wall').style.height=(570*S)+'px'; $('wall').style.opacity=eo(t/.4)*c.o*1.0;
 const aon=t>0.9&&t<4.44; $('ang').style.display=$('angl').style.display=aon?'block':'none';
 if(aon){ const k=eb((t-0.95)/.4); $('ang').style.left=(X+KX*S-110)+'px'; $('ang').style.top=(Y+KY*S-110)+'px'; $('ang').style.transform=`scale(${0.6+0.4*cl(k,0,1.1)})`; $('ang').style.opacity=cl(k);
   $('angl').style.left=(X+KX*S+40)+'px'; $('angl').style.top=(Y+KY*S-150)+'px'; $('angl').style.opacity=eo((t-1.3)/.3); }
 scene($('s1'),t,0.0,4.44);
 if(scene($('s2'),t,4.44,11.88,'slide')){ const sec=Math.floor(150*cl((t-4.6)/6.2)); $('clk').textContent=Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0');
   $('rc').style.strokeDashoffset=817*(1-(sec%60)/60); $('rc').style.stroke=sec<30?'var(--red)':(sec<60?'#FFC23C':(sec<120?'var(--acc)':'var(--lime)'));
   [['v1',4.5,'var(--red)'],['v2',7.2,'#FFC23C'],['v3',9.04,'var(--lime)']].forEach(([id,st,col])=>{const k=eb((t-st)/.4); const e=$(id); e.style.opacity=0.25+0.75*cl(k); e.style.transform=`translateX(${(1-cl(k,0,1.1))*40}px) scale(${1+0.03*Math.sin(cl(k)*Math.PI)})`; e.style.borderColor=t>st?col:'rgba(242,241,236,.14)'; e.style.boxShadow=t>st?`0 0 24px ${col}55`:'none';});
   $('src').style.opacity=eo((t-9.8)/.4); }
 if(scene($('s3'),t,11.88,13.35,'slide')){ const b=eb((t-12.1)/.4); $('bub').style.transform=`scale(${0.7+0.3*cl(b,0,1.1)})`; $('bub').style.opacity=cl(b); }
'''
build(dict(figdir='/tmp/mh/ws',words='/tmp/rf/vx/v17.words.json',accent='#4D7CFF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(77,124,255,.09) 0%,transparent 70%),linear-gradient(#08090e,#0B0B0F 40%,#090a10 60%,#08080a)',
  spot='rgba(77,124,255,.13)',hudl='LABO REPFIX · LE TEST',hudr='QUADRICEPS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[4.44,11.88,13.35],framejs=framejs,renderjs=renderjs),'/tmp/rf/v62')
p='/tmp/rf/v62/index.html'; s=open(p).read()
s=s.replace('const DUR=','const WX=WXV,KX=KXV,KY=KYV;const DUR=',1).replace('WXV','-108',1).replace('KXV','35',1).replace('KYV','85',1)
open(p,'w').write(s)
