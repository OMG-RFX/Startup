# 74 — Le café avant la séance. Format JAMAIS TESTÉ : « ligne du temps » (tasse fumante + réveil 7:00 barré, puis frise -90 → 0 min avec la fenêtre 30-60 min qui s'allume, la tasse glisse dedans, 2 jauges FORCE / PUISSANCE qui montent), puis « étiquettes de prix » (booster €€€ barré, café). Accent caramel #E0A86B. Rendus 3D squat (profil).
# Source : Grgic et al. 2018, Br J Sports Med 52(11):719-725 (méta-analyse : la caféine augmente force et puissance) ; ISSN 2021 (3-6 mg/kg, 30-60 min avant).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=15.0; ENDT=9.75
css='''#cupw{display:flex;align-items:center;gap:50px;margin-top:40px}
#tl{margin-top:50px}
.gz{margin-top:26px}
.gl{font-family:Mono;font-weight:700;font-size:26px;letter-spacing:2px;color:var(--off);display:flex;justify-content:space-between;width:760px}
.gb{width:760px;height:40px;border-radius:12px;background:rgba(242,241,236,.08);overflow:hidden;margin-top:10px}
.gf{height:100%;width:0;background:var(--lime);border-radius:12px}
.tagp{display:inline-block;margin-top:34px;padding:22px 34px;border-radius:20px;font-family:Arch;font-stretch:125%;font-weight:900;font-size:64px;letter-spacing:-2px;white-space:nowrap;position:relative}'''
cup='''<svg width="250" height="260" viewBox="0 0 250 260"><g id="steam" stroke="rgba(242,241,236,.5)" stroke-width="7" fill="none" stroke-linecap="round"><path d="M70,80 c-15,-20 15,-30 0,-55"/><path d="M110,80 c-15,-20 15,-30 0,-55"/><path d="M150,80 c-15,-20 15,-30 0,-55"/></g>
<path d="M30,100 h170 v70 a70,70 0 0 1 -70,70 h-30 a70,70 0 0 1 -70,-70 z" fill="var(--acc)"/><path d="M200,120 h18 a28,28 0 0 1 0,56 h-22" fill="none" stroke="var(--acc)" stroke-width="14"/></svg>'''
clock='''<svg width="230" height="230" viewBox="-60 -60 120 120"><circle r="52" fill="none" stroke="#F2F1EC" stroke-width="6"/><line x1="0" y1="0" x2="0" y2="-34" stroke="#F2F1EC" stroke-width="6" stroke-linecap="round"/><line x1="0" y1="0" x2="-20" y2="0" stroke="#F2F1EC" stroke-width="6" stroke-linecap="round" transform="rotate(-60)"/>
<text x="0" y="78" fill="rgba(242,241,236,.6)" font-family="Mono" font-size="16" text-anchor="middle">07:00</text>
<g id="xx" stroke="var(--red)" stroke-width="10" stroke-linecap="round"><line x1="-40" y1="-40" x2="40" y2="40"/><line x1="40" y1="-40" x2="-40" y2="40"/></g></svg>'''
def tx(m): return 80+680*(m+90)/90
ticks=''.join(f'<line x1="{tx(m)}" y1="70" x2="{tx(m)}" y2="100" stroke="rgba(242,241,236,.5)" stroke-width="4"/><text x="{tx(m)}" y="140" fill="rgba(242,241,236,.7)" font-family="Mono" font-size="24" text-anchor="middle">{"SÉANCE" if m==0 else str(m)+" min"}</text>' for m in (-90,-60,-30,0))
tl=f'''<svg id="tl" width="820" height="160" viewBox="0 0 820 160"><rect id="win" x="{tx(-60)}" y="50" width="{tx(-30)-tx(-60)}" height="70" rx="14" fill="rgba(182,255,59,.18)" stroke="var(--lime)" stroke-width="4"/>
<line x1="80" y1="85" x2="760" y2="85" stroke="#F2F1EC" stroke-width="5"/>{ticks}<circle cx="{tx(0)}" cy="85" r="14" fill="var(--acc)"/>
<g id="mcup"><path d="M-22,-20 h44 v18 a18,18 0 0 1 -18,18 h-8 a18,18 0 0 1 -18,-18 z" fill="var(--acc)"/></g></svg>'''
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TON CAFÉ DU MATIN</div>
 <div class="h" style="font-size:72px;margin-top:22px"><span class="line"><span>Au mauvais</span></span><span class="line"><span class="red">moment.</span></span></div>
 <div id="cupw">'''+cup+clock+r'''</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:66px"><span class="line"><span>30 à 60 min</span></span><span class="line"><span class="acc">avant la séance</span></span></div>
 '''+tl+r'''
 <div class="gz" id="g1z"><div class="gl"><span>FORCE</span><span class="lime" id="g1t"></span></div><div class="gb"><div class="gf" id="g1"></div></div></div>
 <div class="gz" id="g2z"><div class="gl"><span>PUISSANCE</span><span class="lime" id="g2t"></span></div><div class="gb"><div class="gf" id="g2"></div></div></div>
 <div class="mono" id="src" style="margin-top:26px;font-size:19px">Grgic et al. 2018 · Br J Sports Med</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:66px"><span class="line"><span>Pas besoin de</span></span><span class="line"><span class="acc">booster</span></span></div>
 <div><span class="tagp" id="p1" style="border:4px solid var(--red);color:var(--red)">BOOSTER €€€<svg style="position:absolute;left:-10px;top:50%;width:105%;height:12px;overflow:visible" ><line id="strike" x1="0" y1="6" x2="0" y2="6" stroke="var(--red)" stroke-width="10" stroke-linecap="round"/></svg></span></div>
 <div><span class="tagp" id="p2" style="background:var(--lime);color:#0B0B0F">☕ TON CAFÉ</span></div>
</div>'''
cam=[[0,'side',1170,0.75,40,.8],[2.8,'side',1160,0.8,40,.8],
 [2.85,'main',1330,0.55,0,.22],[8.08,'main',1320,0.57,0,.22],
 [8.12,'side',1300,0.6,0,.25],[9.7,'side',1290,0.62,0,.25],
 [9.75,'main',1130,0.7,0,.16],[DUR,'main',1130,0.73,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<2.85?0.7:0.5; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,2.85)){ document.querySelectorAll('#steam path').forEach((p,i)=>{p.setAttribute('transform',`translate(0,${-((t*30+i*12)%24)})`); p.style.opacity=0.4+0.4*Math.sin(t*4+i)});
   const x=eb((t-2.0)/.3); $('xx').setAttribute('transform',`scale(${cl(x,0,1.2)})`); $('xx').style.opacity=cl(x); $('rflash').style.opacity=(t>2.0&&t<2.2)?0.12*(1-(t-2.0)/.2):0; }
 if(scene($('s2'),t,2.85,8.12,'slide')){ const w=t>3.6?(0.6+0.4*Math.abs(Math.sin(t*3))):cl((t-3.1)/.5)*0.6; $('win').style.opacity=w;
   const m=-90+45*eio((t-3.8)/1.0); const X=80+680*(m+90)/90; $('mcup').setAttribute('transform',`translate(${X},40)`); $('mcup').style.opacity=cl((t-3.6)/.2);
   const a=eo((t-6.1)/.7), b=eo((t-7.2)/.7); $('g1').style.width=(25+60*a)+'%'; $('g2').style.width=(25+60*b)+'%'; $('g1t').textContent=a>0.3?'↑':''; $('g2t').textContent=b>0.3?'↑':'';
   $('g1z').style.opacity=eo((t-5.4)/.3); $('g2z').style.opacity=eo((t-5.6)/.3); $('src').style.opacity=eo((t-6.4)/.4); }
 if(scene($('s3'),t,8.12,9.75,'zoom')){ const s=eo((t-8.7)/.35); $('strike').setAttribute('x2', (document.getElementById('p1').offsetWidth+20)*s);
   const c=eb((t-9.1)/.3); $('p2').style.opacity=cl(c); $('p2').style.transform=`scale(${0.7+0.3*cl(c,0,1.1)})`; }
'''
build(dict(figdir='/tmp/mh/squat',words='/tmp/rf/vx/v29.words.json',accent='#E0A86B',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(224,168,107,.10) 0%,transparent 70%),linear-gradient(#0e0a07,#0B0B0F 40%,#0d0a07 60%,#08080a)',
  spot='rgba(224,168,107,.12)',hudl='LABO REPFIX · TIMING',hudr='CAFÉINE',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main','side':'side'},cam=cam,cuts=[2.85,8.12,9.75],framejs=framejs,renderjs=renderjs),'/tmp/rf/v74')
