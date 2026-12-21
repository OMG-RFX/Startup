# 54 — Penser au muscle pendant la série (connexion esprit-muscle). Format JAMAIS TESTÉ : « duel en écran partagé » (2 groupes côte à côte), accent cyan, nouvelle pose 3D curl haltères (biceps en vert).
# Source : Schoenfeld et al. 2018, Eur J Sport Sci 18(5):705-712 — 8 semaines, biceps +12,4 % (focus muscle) vs +6,9 % (focus charge) ; pas de différence nette sur les quadriceps.
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=19.4; ENDT=14.84
css='''.pan{position:absolute;top:470px;width:410px;height:560px;border-radius:26px;overflow:hidden;background:rgba(242,241,236,.04);border:2px solid rgba(242,241,236,.14)}
.pan img{position:absolute;width:820px;left:-205px;top:-40px}
.pan .lab{position:absolute;left:0;right:0;bottom:0;padding:16px 18px;font-family:Inter;font-weight:800;font-size:30px;line-height:1.15;color:var(--off);background:linear-gradient(transparent,rgba(0,0,0,.85) 40%)}
.pan .gp{position:absolute;left:16px;top:14px}
#vs{position:absolute;left:400px;top:700px;width:110px;height:110px;border-radius:55px;background:var(--bg);border:3px solid var(--acc);display:flex;align-items:center;justify-content:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:40px;color:var(--acc);z-index:3}
.bar{display:flex;align-items:center;gap:18px;margin-top:26px}
.bar .lb{width:230px;font-family:Inter;font-weight:800;font-size:34px;color:var(--off);line-height:1.1}
.bar .tr{width:300px;height:44px;border-radius:22px;background:rgba(242,241,236,.08);overflow:hidden}
.bar .tr i{display:block;height:100%;width:0;border-radius:22px}
.bar .v{font-family:Arch;font-stretch:125%;font-weight:900;font-size:46px;width:260px;white-space:nowrap}'''
html=r'''
<div id="s1" class="layer" style="top:290px;height:900px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TES BRAS GROSSISSENT PAS&nbsp;?</div>
 <div class="h" style="font-size:96px;margin-top:26px"><span class="line"><span>Penser au</span></span><span class="line"><span class="acc">muscle,</span></span><span class="line"><span>ça sert à rien&nbsp;?</span></span></div>
</div>
<div id="s2" class="full">
 <div class="mono" style="position:absolute;left:66px;top:300px">// l'étude · 8 semaines de curls</div>
 <div class="h" style="position:absolute;left:66px;top:350px;font-size:70px"><span class="line"><span>2 groupes. <span class="acc">1 détail.</span></span></span></div>
 <div class="pan" id="pa" style="left:60px"><img id="dA"><div class="chip gp" style="background:#8a8a90">GROUPE A</div><div class="lab" id="la">« Je soulève<br>la charge »</div></div>
 <div class="pan" id="pb" style="left:510px;border-color:var(--acc)"><img id="dB"><div class="chip gp" style="background:var(--acc)">GROUPE B</div><div class="lab" id="lb">« Je pense<br>à mon biceps »</div></div>
 <div id="vs">VS</div>
</div>
<div id="s3" class="layer" style="top:290px;height:900px">
 <div class="mono">// résultat · taille du biceps</div>
 <div class="bar" id="b1"><div class="lb">Groupe A<br><span class="mono" style="font-size:20px">charge</span></div><div class="tr"><i id="i1" style="background:#8a8a90"></i></div><div class="v" id="n1" style="color:#b9b9bf">+0 %</div></div>
 <div class="bar" id="b2"><div class="lb">Groupe B<br><span class="mono" style="font-size:20px">muscle</span></div><div class="tr"><i id="i2" style="background:var(--lime)"></i></div><div class="v lime" id="n2">+0 %</div></div>
 <div id="x2" class="h" style="font-size:120px;margin-top:30px;color:var(--lime);white-space:nowrap">×1,8</div>
 <div class="mono" id="src" style="margin-top:8px;font-size:21px">Schoenfeld et al. 2018 · effet net sur les bras, pas sur les cuisses</div>
</div>'''
cam=[[0,'main',1250,0.95,0,.55],[2.95,'main',1230,1.0,0,.55],
 [3.0,'main',1250,0.9,0,0],[9.75,'main',1250,0.9,0,0],
 [9.8,'side',1300,1.0,120,.42],[14.8,'side',1280,1.06,120,.42],
 [14.84,'main',1180,0.8,0,.16],[DUR,'main',1180,0.83,0,.16]]
framejs=r'''function FRAME(t,c){ const ph=(t*0.55)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.03,3.0);
 if(scene($('s2'),t,3.0,9.8,'slide')){ const f=Math.round(FRAME(t)); const s=fr('main',f); if($('dA').src.indexOf(s)<0){$('dA').src=s;$('dB').src=s}
   const a=eb((t-3.1)/.45), b=eb((t-3.3)/.45); $('pa').style.transform=`translateY(${(1-cl(a))*80}px)`; $('pa').style.opacity=cl(a); $('pb').style.transform=`translateY(${(1-cl(b))*80}px)`; $('pb').style.opacity=cl(b);
   $('dA').style.filter='grayscale(1) brightness(.75)';
   const lb=eo((t-5.55)/.35), la=eo((t-7.5)/.35); $('lb').style.opacity=lb; $('la').style.opacity=la;
   const hl=t>5.55&&t<7.5; $('pb').style.boxShadow=hl?`0 0 ${40+20*Math.sin(t*8)}px rgba(61,217,255,.45)`:'none';
   const v=eb((t-3.6)/.4); $('vs').style.transform=`scale(${cl(v,0,1.15)})`; }
 if(scene($('s3'),t,9.8,14.84,'zoom')){ [['b1','i1','n1',10.6,6.9],['b2','i2','n2',11.3,12.4]].forEach(([r,i,n,st,v])=>{const k=eo((t-st)/.9); $(r).style.opacity=eo((t-st+0.25)/.3); $(i).style.width=(100*v/14*k)+'%'; $(n).textContent='+'+(v*k).toFixed(1).replace('.',',')+' %'});
   const k=eb((t-12.45)/.45); $('x2').style.opacity=cl(k); $('x2').style.transform=`scale(${0.6+0.4*cl(k,0,1.12)})`; $('x2').style.transformOrigin='0 50%'; $('src').style.opacity=eo((t-13.0)/.4);}
'''
build(dict(figdir='/tmp/mh/curl',words=R+'voix-stock/v9.words.json',accent='#3DD9FF',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(61,217,255,.08) 0%,transparent 70%),linear-gradient(#090b0d,#0B0B0F 40%,#0a0c10 60%,#08080a)',
  spot='rgba(61,217,255,.12)',hudl='LABO REPFIX · ÉTUDE',hudr='BICEPS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[3.0,9.8,14.84],framejs=framejs,renderjs=renderjs),'/tmp/rf/v54')
