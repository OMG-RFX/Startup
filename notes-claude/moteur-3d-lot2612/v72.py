# 72 — Défi à deux du 1er janvier. Format gagnant « ancrage du jour + tague ton pote » (69), en version NOUVELLE : calendrier qui défile, graphe à 2 courbes SEUL (s'effondre avant février) vs À DEUX (tient jusqu'en mars), puis « contrat à deux » signé en direct (2 signatures qui s'écrivent). Accent bleu électrique #4D7CFF. Rendus 3D pompe.
# Source : Feltz, Kerr & Irwin 2011, J Sport Exerc Psychol 33(4):506-26 (effet Köhler : persistance à l'effort plus longue avec un partenaire un peu plus fort).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=19.1; ENDT=14.25
css='''#cal{margin-top:40px;width:330px;border-radius:26px;overflow:hidden;border:3px solid rgba(242,241,236,.2);text-align:center}
#calh{background:var(--acc);font-family:Mono;font-weight:700;font-size:34px;letter-spacing:4px;color:#0B0B0F;padding:12px 0}
#cald{font-family:Arch;font-stretch:125%;font-weight:900;font-size:170px;color:var(--off);line-height:1.1;padding:10px 0 18px;background:rgba(242,241,236,.04)}
#gr{margin-top:34px}
.lg{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:2px}
#card{margin-top:36px;border-radius:28px;border:3px solid var(--acc);background:rgba(77,124,255,.08);padding:34px 36px}
.rw{display:flex;align-items:center;gap:18px;font-family:Inter;font-weight:800;font-size:40px;color:var(--off);margin-top:16px}
.ck{width:44px;height:44px;border-radius:10px;border:3px solid var(--lime);display:flex;align-items:center;justify-content:center;color:var(--lime);font-size:32px}
.sig{display:flex;gap:30px;margin-top:34px}
.sg2{flex:1}
.sg2 svg{display:block;width:100%;height:90px;border-bottom:3px solid rgba(242,241,236,.4)}
#tag{margin-top:40px}'''
X0,X1,Y0,Y1=40,760,40,360
def px(m): return X0+(X1-X0)*m/3
grid=''.join(f'<line x1="{px(i)}" y1="{Y0}" x2="{px(i)}" y2="{Y1}" stroke="rgba(242,241,236,.1)" stroke-width="2"/><text x="{px(i)}" y="{Y1+44}" fill="rgba(242,241,236,.6)" font-family="Mono" font-size="24" text-anchor="middle">{m}</text>' for i,m in enumerate(['JAN','FÉV','MARS','AVR']))
solo=f'M{X0},{Y0+30} C{px(0.4)},{Y0+50} {px(0.7)},{Y1-60} {px(1)},{Y1-8} L{px(3)},{Y1-8}'
duo=f'M{X0},{Y0+30} C{px(0.8)},{Y0+40} {px(1.6)},{Y0+60} {px(2)},{Y0+80} L{px(3)},{Y0+110}'
graph=f'''<svg id="gr" width="800" height="420" viewBox="0 0 800 420">{grid}
<path id="pS" d="{solo}" pathLength="1" fill="none" stroke="var(--red)" stroke-width="9" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/>
<path id="pD" d="{duo}" pathLength="1" fill="none" stroke="var(--lime)" stroke-width="9" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/>
<text id="tS" x="{px(1.08)}" y="{Y1-30}" class="lg" fill="var(--red)">SEUL</text>
<text id="tD" x="{px(2.05)}" y="{Y0+60}" class="lg" fill="var(--lime)">À DEUX</text></svg>'''
SIG1='M5,60 C25,10 40,10 48,45 S70,80 90,30 S120,5 135,50 S170,70 200,25 S240,40 270,30'
SIG2='M5,50 C20,70 35,15 55,35 S80,75 100,40 C115,15 130,15 140,45 S175,70 205,35 S245,20 270,45'
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc);color:#F2F1EC"><span class="dot" style="background:#F2F1EC"></span>TA RÉSOLUTION</div>
 <div class="h" style="font-size:70px;margin-top:22px"><span class="line"><span>Tu la tiens</span></span><span class="line"><span class="acc">combien de temps&nbsp;?</span></span></div>
 <div id="cal"><div id="calh">JANVIER</div><div id="cald">01</div></div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="mono">// assiduité · janvier → mars</div>
 '''+graph+r'''
 <div id="chw"><span class="chip" id="chp" style="font-size:26px"><span class="dot"></span>NETTEMENT PLUS LONGTEMPS À DEUX</span></div>
 <div class="mono" id="src" style="margin-top:24px;font-size:19px">Feltz, Kerr &amp; Irwin 2011 · J Sport Exerc Psychol</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:74px"><span class="line"><span>Défi</span></span><span class="line"><span class="acc">à deux</span></span></div>
 <div id="card">
  <div class="rw" id="r1"><div class="ck">✓</div>3 séances / semaine</div>
  <div class="rw" id="r2"><div class="ck">✓</div>jusqu'en mars</div>
  <div class="sig"><div class="sg2"><svg viewBox="0 0 280 90"><path id="sg1" d="'''+SIG1+r'''" pathLength="1" fill="none" stroke="#F2F1EC" stroke-width="5" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/></svg><div class="mono" style="margin-top:10px">toi</div></div>
  <div class="sg2"><svg viewBox="0 0 280 90"><path id="sg2" d="'''+SIG2+r'''" pathLength="1" fill="none" stroke="var(--lime)" stroke-width="5" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/></svg><div class="mono" style="margin-top:10px">ton pote</div></div></div>
 </div>
 <div id="tag"><span class="chip" id="tg" style="font-size:28px"><span class="dot"></span>TAGUE TON POTE 👇</span></div>
</div>'''
cam=[[0,'main',1230,0.78,40,.8],[3.0,'main',1220,0.82,40,.8],
 [3.04,'close',1300,0.6,0,.28],[9.7,'close',1290,0.63,0,.28],
 [9.74,'main',1300,0.6,0,.28],[14.2,'main',1290,0.62,0,.28],
 [14.25,'main',1180,0.7,0,.16],[DUR,'main',1180,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<3.04?0.8:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,3.04)){ const k=eio((t-0.9)/1.8); const d=1+Math.floor(k*30); $('cald').textContent=String(d).padStart(2,'0'); $('cald').style.color=d>20?'var(--red)':'var(--off)';
   if(t>2.75){$('calh').textContent='FÉVRIER';$('cald').textContent='01';$('calh').style.background='var(--red)';} else {$('calh').textContent='JANVIER';$('calh').style.background='var(--acc)';}
   $('cal').style.transform=`rotate(${Math.sin(t*3)*2}deg)`; }
 if(scene($('s2'),t,3.04,9.74,'slide')){ $('pS').setAttribute('stroke-dashoffset',1-eio((t-3.2)/1.6)); $('pD').setAttribute('stroke-dashoffset',1-eio((t-5.5)/2.0));
   $('tS').style.opacity=eo((t-4.2)/.3); $('tD').style.opacity=eo((t-6.4)/.3);
   $('rflash').style.opacity=(t>4.6&&t<4.85)?0.12*(1-(t-4.6)/.25):0;
   const c=eb((t-8.0)/.35); $('chp').style.opacity=cl(c); $('chp').style.transform=`scale(${0.7+0.3*cl(c,0,1.1)})`; $('src').style.opacity=eo((t-7.2)/.4); }
 if(scene($('s3'),t,9.74,14.25,'zoom')){ const tg=eb((t-9.95)/.35); $('tg').style.opacity=cl(tg); $('tg').style.transform=`scale(${0.6+0.4*cl(tg,0,1.15)}) rotate(${t>10.4&&t<11?Math.sin(t*30)*3:0}deg)`;
   $('r1').style.opacity=eo((t-11.8)/.3); $('r2').style.opacity=eo((t-13.0)/.3);
   $('sg1').setAttribute('stroke-dashoffset',1-eio((t-10.4)/0.8)); $('sg2').setAttribute('stroke-dashoffset',1-eio((t-11.1)/0.8)); }
'''
build(dict(figdir='/tmp/mh/pompe',words='/tmp/rf/vx/v27.words.json',accent='#4D7CFF',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(77,124,255,.12) 0%,transparent 70%),linear-gradient(#07091a,#0B0B0F 40%,#08091a 60%,#08080a)',
  spot='rgba(77,124,255,.14)',hudl='LABO REPFIX · DÉFI',hudr='À DEUX',html=html,css=css,dur=DUR,endt=ENDT,fh=900,
  seq={'main':'main','close':'close'},cam=cam,cuts=[3.04,9.74,14.25],framejs=framejs,renderjs=renderjs),'/tmp/rf/v72')
