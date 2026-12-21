# 56 — NEAT : 1 h de cardio mais assis le reste de la journée ? Format JAMAIS TESTÉ : « tableau de bord de ta journée » (barre 24 h + compteur kcal + anneau de pas façon montre), accent rose, nouvelle pose 3D marche en boucle (jambes en vert).
# Sources : Levine et al. 1999, Science 283:212-214 (NEAT : de -98 à +692 kcal/j selon les personnes) ; Levine et al. 2005, Science 307:584-586 (2 h de plus assis/jour ≈ 350 kcal de moins).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
R='/mnt/project-files/repfix-videos/'
DUR=17.9; ENDT=13.2
css='''#day{display:flex;gap:6px;margin-top:34px}
#day i{display:block;width:29px;height:70px;border-radius:7px;background:rgba(242,241,236,.08)}
.lg{display:flex;gap:26px;margin-top:18px;font-family:Inter;font-weight:800;font-size:30px;color:var(--off)}
.lg b{display:inline-block;width:22px;height:22px;border-radius:6px;margin-right:10px;vertical-align:-3px}
.ic{display:inline-flex;align-items:center;gap:12px;font-family:Inter;font-weight:800;font-size:34px;color:var(--bg);background:var(--off);padding:12px 22px;border-radius:40px;margin:0 12px 14px 0}
#kc{font-family:Arch;font-stretch:125%;font-weight:900;font-size:190px;color:var(--acc);letter-spacing:-6px;line-height:.9;white-space:nowrap;margin-top:20px}
#ring{position:absolute;right:0;top:250px}
.vs2{display:flex;align-items:center;gap:16px;margin-top:20px;font-family:Inter;font-weight:800;font-size:36px;color:var(--off)}
.vs2 .t{padding:10px 18px;border-radius:12px}'''
day=''.join('<i></i>' for _ in range(24))
html=r'''
<div id="s1" class="layer" style="top:290px;height:900px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>TA JOURNÉE, VUE DU LABO</div>
 <div class="h" style="font-size:92px;margin-top:22px"><span class="line"><span>1 h de cardio…</span></span><span class="line"><span class="acc">et assis tout</span></span><span class="line"><span class="acc">le reste&nbsp;?</span></span></div>
 <div id="day">DAY</div>
 <div class="lg"><span id="lg1"><b style="background:var(--lime)"></b>cardio</span><span id="lg2"><b style="background:#55555c"></b>assis</span></div>
</div>
<div id="s2" class="layer" style="top:290px;height:900px">
 <div class="mono">// tout ce que tu bouges hors du sport</div>
 <div style="margin-top:22px" id="ics"><span class="ic">marcher</span><span class="ic">escaliers</span><span class="ic">rester debout</span><span class="ic">ranger</span></div>
 <div id="kc">+0</div>
 <div class="h" style="font-size:56px;margin-top:6px"><span class="line"><span>kcal par jour</span></span></div>
 <div class="mono" id="src" style="margin-top:16px;font-size:21px">jusqu'à ~700 kcal/j d'écart selon les gens · Levine et al. 1999, Science</div>
</div>
<div id="s3" class="layer" style="top:290px;height:900px">
 <div class="mono">// le plus simple pour sécher</div>
 <div class="h" style="font-size:84px;margin-top:12px"><span class="line"><span>Marche</span></span><span class="line"><span class="acc">plus.</span></span></div>
 <div class="vs2" id="cmp"><span class="t" style="background:var(--acc);color:var(--bg)">+ de pas chaque jour</span><span>&gt;</span><span class="t" style="background:rgba(242,241,236,.1)">+1 séance cardio</span></div>
 <svg id="ring" width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="150" r="120" stroke="rgba(242,241,236,.1)" stroke-width="26" fill="none"/><circle id="rc" cx="150" cy="150" r="120" stroke="var(--acc)" stroke-width="26" fill="none" stroke-linecap="round" stroke-dasharray="754" stroke-dashoffset="754" transform="rotate(-90 150 150)"/><text id="rt" x="150" y="158" text-anchor="middle" font-family="Arch" font-stretch="125%" font-weight="900" font-size="54" fill="#F2F1EC">0</text><text x="150" y="200" text-anchor="middle" font-family="Mono" font-size="20" letter-spacing="3" fill="rgba(242,241,236,.6)">PAS</text></svg>
</div>'''.replace('DAY',day)
cam=[[0,'main',1280,0.95,0,.55],[4.35,'main',1260,1.0,0,.55],
 [4.4,'main',1330,0.9,-170,.45],[9.35,'main',1310,0.95,-170,.45],
 [9.4,'main',1220,1.18,-40,.9],[13.15,'main',1200,1.24,-40,.9],
 [13.2,'main',1180,0.8,0,.16],[DUR,'main',1180,0.83,0,.16]]
framejs=r'''function FRAME(t,c){ return (t*0.95*16)%16; }'''
renderjs=r'''
 if(scene($('s1'),t,0.03,4.4)){ const cells=document.querySelectorAll('#day i'); const n=Math.floor(cl((t-2.3)/1.6)*23);
   cells.forEach((d,i)=>{ let col='rgba(242,241,236,.08)'; if(i===8 && t>1.0) col='var(--lime)'; else if(i!==8 && (i<8?i:i-1)<n) col='#55555c'; d.style.background=col; d.style.transform=(i===8&&t>1&&t<1.5)?`scaleY(${1+0.3*Math.sin((t-1)*6)})`:'none'});
   $('lg1').style.opacity=eo((t-1.0)/.3); $('lg2').style.opacity=eo((t-2.4)/.3);}
 if(scene($('s2'),t,4.4,9.4,'slide')){ document.querySelectorAll('#ics .ic').forEach((e,i)=>{const k=eb((t-4.9-i*0.22)/.35); e.style.opacity=cl(k); e.style.transform=`scale(${0.6+0.4*cl(k,0,1.12)})`});
   const k=eo((t-6.1)/2.2); $('kc').textContent='+'+Math.round(700*k); $('src').style.opacity=eo((t-7.6)/.4);}
 if(scene($('s3'),t,9.4,13.2,'zoom')){ const c=eb((t-10.2)/.4); $('cmp').style.opacity=cl(c); $('cmp').style.transform=`translateX(${(1-cl(c))*-40}px)`;
   const k=eo((t-9.6)/2.8); $('rc').setAttribute('stroke-dashoffset',754*(1-k)); $('rt').textContent=Math.round(10000*k).toLocaleString('fr-FR').replace(/\u202f|\u00a0/g,' ');}
'''
build(dict(figdir='/tmp/mh/walk',words=R+'voix-stock/v11.words.json',accent='#FF5FA2',
  bg='radial-gradient(ellipse 60% 32% at 50% 55%,rgba(255,95,162,.08) 0%,transparent 70%),linear-gradient(#0d090b,#0B0B0F 40%,#100a0d,#08080a)',
  spot='rgba(255,95,162,.12)',hudl='LABO REPFIX · NEAT',hudr='SÈCHE',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main'},cam=cam,cuts=[4.4,9.4,13.2],framejs=framejs,renderjs=renderjs),'/tmp/rf/v56')
