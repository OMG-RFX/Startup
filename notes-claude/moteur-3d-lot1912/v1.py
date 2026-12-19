import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=17.0; ENDT=11.75
html=r'''
<div id="kl" style="position:absolute;width:0;border-left:5px dashed var(--red);display:none"></div>
<div id="klab" class="mono" style="position:absolute;display:none;font-size:22px;color:var(--red)">pointe des pieds</div>
<div id="s1" class="layer" style="top:280px">
 <div class="chip" style="background:var(--red);color:#fff"><span class="dot" style="background:#fff"></span>MYTHE OU VÉRITÉ · N°1</div>
 <div class="h" style="font-size:76px;margin-top:30px"><span class="line"><span>Genoux jamais</span></span><span class="line"><span class="red">devant les pieds&nbsp;?</span></span></div>
 <div class="mono" style="margin-top:18px">// la règle que tout le monde répète</div>
</div>
<div id="s2" class="full">
 <div id="stamp" class="h" style="position:absolute;left:0;right:150px;top:640px;text-align:center;font-size:220px;color:var(--red);letter-spacing:-8px;text-shadow:0 0 60px rgba(255,77,61,.6)">FAUX</div>
 <div id="stampb" style="position:absolute;left:170px;width:570px;top:600px;height:310px;border:14px solid var(--red);border-radius:20px"></div>
</div>
<div id="s3" class="layer" style="top:280px">
 <div class="chip"><span class="dot"></span>ÉTUDE · FRY ET AL. · 2003 · JSCR</div>
 <div class="h" style="font-size:76px;margin-top:30px"><span class="line"><span>Ils ont bloqué</span></span><span class="line"><span>les genoux</span></span></div>
 <div class="mono" style="margin-top:18px">derrière la pointe des pieds</div>
</div>
<div id="s4" class="layer" style="top:280px">
 <div class="mono">contrainte hanches + bas du dos</div>
 <div class="h red" id="pct" style="font-size:140px;white-space:nowrap;letter-spacing:-7px;line-height:1;margin-top:10px">+0%</div>
 <div style="display:flex;gap:16px;align-items:center;margin-top:16px"><div class="chip" id="knee" style="font-size:22px">GENOU : −22 %</div><div class="mono" style="font-size:20px">la charge se déplace</div></div>
</div>
<div id="s5" class="layer" style="top:280px">
 <div class="chip"><span class="dot"></span>VÉRITÉ</div>
 <div class="h" style="font-size:76px;margin-top:30px"><span class="line"><span>Laisse tes genoux</span></span><span class="line"><span class="lime">avancer.</span></span></div>
 <div class="mono" style="margin-top:18px">talons au sol · genoux dans l'axe des pieds</div>
</div>'''
cam=[[0,'side',1010,0.92,10,1],[3.2,'side',990,1.0,10,1],
 [3.25,'side',1060,0.9,10,.22],[3.88,'side',1060,0.9,10,.22],
 [3.9,'side',1020,0.92,10,1],[5.7,'side',1000,1.0,10,1],
 [5.75,'main',1000,1.05,0,1],[9.45,'main',975,1.16,0,1],
 [9.5,'side',1020,0.92,10,1],[11.7,'side',1000,1.0,10,1],
 [11.75,'main',1180,0.7,0,.16],[DUR,'main',1180,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ if(t>=3.9&&t<5.75) return 16*eio((t-3.95)/.9); if(t>=3.25&&t<3.9) return 16;
 const ph=(t*0.42)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 const c=camAt(t); const pop=eo((t-c.t0)/.5); const s=c.s*(0.94+0.06*pop)*(1+0.012*Math.sin(t*0.9));
 const X=ix=>540+c.x+(ix-540)*s, Y=iy=>c.y+(iy-540)*s;
 const showL=(c.seq==='side') && !(t>=3.25&&t<3.9) && t<ENDT;
 const kl=$('kl'),lb=$('klab'); kl.style.display=lb.style.display=showL?'block':'none';
 if(showL){ const solid=t>=3.9&&t<5.75, ok=t>=9.5;
   kl.style.left=X(598)+'px'; kl.style.top=Y(520)+'px'; kl.style.height=(Y(792)-Y(520))+'px';
   kl.style.borderLeftStyle=solid?'solid':'dashed'; kl.style.borderLeftWidth=solid?'10px':'5px';
   const col=ok?'var(--lime)':'var(--red)'; kl.style.borderLeftColor=col; lb.style.color=col;
   kl.style.opacity=pop*(solid?1:0.85); kl.style.boxShadow=solid?'0 0 30px rgba(255,77,61,.7)':'none';
   lb.textContent=solid?'genoux bloqués ici':(ok?'genoux devant : OK ✓':'pointe des pieds'); lb.style.left=(X(600)+18)+'px'; lb.style.top=(Y(792)-40)+'px'; lb.style.opacity=pop;}
 scene($('s1'),t,0.03,3.25);
 if(scene($('s2'),t,3.25,3.9,'zoom')){const k=eb((t-3.27)/.22); $('stamp').style.transform=`scale(${2.2-1.2*cl(k,0,1.2)}) rotate(-8deg)`; $('stampb').style.transform=`scale(${2.2-1.2*cl(k,0,1.2)}) rotate(-8deg)`; $('stamp').style.opacity=$('stampb').style.opacity=cl((t-3.26)/.08);}
 let rf=0; {const d=t-3.3; if(d>=0&&d<.2) rf=.35*(1-d/.2)} $('rflash').style.opacity=rf;
 scene($('s3'),t,3.9,5.75,'slide');
 if(scene($('s4'),t,5.75,9.5)){ const k=eo((t-5.9)/1.9); $('pct').textContent='+'+Math.round(1070*k).toLocaleString('fr-FR').replace(/\u202f|\u00a0/g,' ')+' %';
   $('pct').style.transform=`scale(${1+0.06*Math.max(0,1-Math.abs(t-7.85)*3)})`; $('pct').style.transformOrigin='0 50%';
   $('knee').style.opacity=eo((t-7.3)/.4);}
 scene($('s5'),t,9.5,11.75,'slide');
'''
build(dict(figdir=R+'rendus-3d/squat',words=R+'voix-stock/v1.words.json',accent='#FF4D3D',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(255,77,61,.08) 0%,transparent 70%),linear-gradient(#0a090b,#0B0B0F 40%,#100c0d 60%,#08080a)',
  spot='rgba(255,90,70,.12)',hudl='MYTHE OU VÉRITÉ',hudr='SQUAT · N°1',html=html,dur=DUR,endt=ENDT,fh=1080,
  seq={'side':'side','main':'main'},cam=cam,cuts=[3.25,3.9,5.75,9.5,11.75],framejs=framejs,renderjs=renderjs),'/tmp/rf/v1')
