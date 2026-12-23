# 63 — Tes bras ne remplissent pas tes manches ? Format JAMAIS TESTÉ : « contre-pied / le vrai coupable » (le curl barré d'un tampon, la mascotte bascule de profil et le triceps s'allume, comparatif de volume biceps vs triceps, puis 2 cartes d'exos). Accent magenta #E14BFF. Rendus 3D curl : vue 3/4 biceps en vert puis profil triceps en vert (nouveau réglage GLOWSET=triceps).
# Sources : Holzbaur et al. 2007, J Biomech 40(4):742-9 (volumes des muscles du membre supérieur : extenseurs du coude > fléchisseurs) ; Maeo et al. 2023, Eur J Sport Sci 23(7):1240-50 (extension triceps bras au-dessus de la tête = plus d'hypertrophie qu'en bras le long du corps).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=17.3; ENDT=12.25
css='''#stamp{position:absolute;left:110px;top:300px;white-space:nowrap;font-family:Arch;font-stretch:125%;font-weight:900;font-size:68px;color:var(--red);border:8px solid var(--red);border-radius:16px;padding:4px 22px;transform:rotate(-12deg);opacity:0;letter-spacing:2px}
.vb{display:flex;align-items:center;gap:20px;margin-top:26px}
.vb .lb{width:230px;font-family:Inter;font-weight:800;font-size:40px;color:var(--off)}
.vb .tr{width:560px;height:56px;border-radius:14px;background:rgba(242,241,236,.06);overflow:hidden}
.vb .tr i{display:block;height:100%;width:0;border-radius:14px}
.ex{display:flex;align-items:center;gap:22px;margin-top:22px;height:120px;border-radius:22px;padding:0 26px;background:rgba(225,75,255,.08);border:2px solid var(--acc)}
.ex .n{width:70px;height:70px;border-radius:35px;background:var(--acc);color:var(--bg);display:flex;align-items:center;justify-content:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:38px}
.ex .tx{font-family:Inter;font-weight:800;font-size:40px;color:var(--off);line-height:1.05;white-space:nowrap}
.ex .tx small{display:block;font-family:Mono;font-weight:500;font-size:19px;letter-spacing:2px;color:rgba(242,241,236,.55);text-transform:uppercase;margin-top:4px}'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>ZONE · BRAS</div>
 <div class="h" style="font-size:80px;margin-top:24px"><span class="line"><span>Tes bras ne</span></span><span class="line"><span>remplissent pas</span></span><span class="line"><span class="acc">tes manches&nbsp;?</span></span></div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:118px"><span class="line"><span>Curl</span></span><span class="line"><span>× 100</span></span></div>
 <div id="stamp">PAS QUE ÇA</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="mono">// le plus gros muscle du bras</div>
 <div class="h" style="font-size:84px;margin-top:16px"><span class="line"><span>Pas le biceps.</span></span><span class="line"><span class="acc">Le triceps.</span></span></div>
 <div class="vb" id="b1" style="margin-top:36px"><div class="lb">Biceps</div><div class="tr"><i id="i1" style="background:rgba(242,241,236,.55)"></i></div></div>
 <div class="vb" id="b2"><div class="lb">Triceps</div><div class="tr"><i id="i2" style="background:var(--acc);box-shadow:0 0 30px rgba(225,75,255,.6)"></i></div></div>
 <div class="mono" id="src1" style="margin-top:18px;font-size:19px">volume musculaire · Holzbaur et al. 2007 · J Biomech</div>
</div>
<div id="s4" class="layer" style="top:285px;height:1000px">
 <div class="mono">// ajoute</div>
 <div class="ex" id="e1" style="margin-top:20px"><div class="n">1</div><div class="tx">Extension au-dessus<br>de la tête<small>Maeo et al. 2023 · bras levés</small></div></div>
 <div class="ex" id="e2"><div class="n">2</div><div class="tx">Dips<small>poids du corps · barres</small></div></div>
 <div class="h" id="vol" style="font-size:72px;margin-top:34px"><span class="line"><span>= du <span class="lime">volume.</span></span></span></div>
</div>'''
cam=[[0,'main',980,0.92,40,.95],[1.8,'main',960,0.97,40,.95],
 [1.84,'main',1000,0.88,100,.95],[3.28,'main',990,0.92,100,.95],
 [3.32,'tri',1010,0.92,60,.8],[7.86,'tri',990,0.98,60,.8],
 [7.92,'tri',1010,0.86,60,.55],[12.2,'tri',1000,0.9,60,.55],
 [12.25,'main',1040,0.72,0,.16],[DUR,'main',1040,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<3.32?0.9:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 scene($('s1'),t,0.0,1.84);
 if(scene($('s2'),t,1.84,3.32,'slide')){ const k=eb((t-2.75)/.3); $('stamp').style.opacity=cl(k); $('stamp').style.transform=`rotate(-12deg) scale(${1.8-0.8*cl(k,0,1.1)})`;
   if(t>2.75&&t<2.9) $('rflash').style.opacity=0.22; else $('rflash').style.opacity=0; }
 if(scene($('s3'),t,3.32,7.92,'zoom')){ $('b1').style.opacity=eo((t-5.0)/.3); $('i1').style.width=(46*eo((t-5.1)/.7))+'%'; $('b2').style.opacity=eo((t-6.2)/.3); $('i2').style.width=(92*eo((t-6.3)/.8))+'%'; $('src1').style.opacity=eo((t-6.8)/.4); }
 if(scene($('s4'),t,7.92,12.25,'slide')){ [['e1',8.5],['e2',9.95]].forEach(([id,st])=>{const k=eb((t-st)/.4); $(id).style.opacity=cl(k); $(id).style.transform=`translateX(${(1-cl(k,0,1.1))*-60}px)`});
   $('vol').style.display=t>10.9?'block':'none'; $('vol').querySelectorAll('.line>span').forEach(s=>{const kk=eo((t-10.95)/.45); s.style.transform=`translateY(${(1-kk)*110}%)`}); }
'''
build(dict(figdir='/tmp/mh/fig63',words='/tmp/rf/vx/v13.words.json',accent='#E14BFF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(225,75,255,.08) 0%,transparent 70%),linear-gradient(#0c080d,#0B0B0F 40%,#0c090e 60%,#08080a)',
  spot='rgba(225,75,255,.12)',hudl='LABO REPFIX · LE VRAI COUPABLE',hudr='TRICEPS',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','tri':'side'},cam=cam,cuts=[1.84,3.32,7.92,12.25],framejs=framejs,renderjs=renderjs),'/tmp/rf/v63')
