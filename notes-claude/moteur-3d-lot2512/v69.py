# 69 — Lendemain de réveillon : l'alcool et tes muscles. Format JAMAIS TESTÉ : « usine à muscle » (3 verres qui se remplissent au rythme de la voix, puis un engrenage d'usine qui RALENTIT pendant que le compteur de fabrication de muscle tombe de 100 % à 76 %), puis « alternance » (rangée verre / eau / verre / eau qui s'allume) + appel à taguer un pote (idée winterarc.ios « toi et ton pote »). Accent rose vin #FF5C8A. Rendus 3D squat (vue 3/4).
# Source : Parr et al. 2014, PLoS One 9(2):e88384 (alcool ~1,5 g/kg après l'effort : synthèse des protéines musculaires −24 % même avec 25 g de protéines, −37 % sans).
import sys; sys.path.insert(0,'/tmp/rf/tools'); from base import build
DUR=18.3; ENDT=13.48
css='''.gl{display:inline-block;margin-right:34px;margin-top:46px}
#big{font-family:Arch;font-stretch:125%;font-weight:900;font-size:170px;color:var(--acc);letter-spacing:-6px;line-height:1;margin-top:26px;white-space:nowrap}
#gear{position:absolute;left:600px;top:40px;width:230px;height:230px}
#bar{margin-top:30px;height:54px;border-radius:14px;background:rgba(242,241,236,.08);overflow:hidden}
#barf{height:100%;width:100%;background:var(--lime);border-radius:14px}
#withp{margin-top:34px}
.row{display:flex;gap:12px;margin-top:44px}
.ic{width:108px;height:140px;border-radius:22px;border:2px solid rgba(242,241,236,.15);display:flex;align-items:center;justify-content:center;font-size:62px;opacity:.25}
#tag{margin-top:46px}'''
def glass(i): return f'<svg class="gl" width="150" height="210" viewBox="0 0 150 210"><defs><clipPath id="g{i}"><path d="M15,10 h120 l-14,190 h-92 z"/></clipPath></defs><rect id="gf{i}" clip-path="url(#g{i})" x="0" y="210" width="150" height="210" fill="var(--acc)" opacity=".85"/><path d="M15,10 h120 l-14,190 h-92 z" fill="none" stroke="#F2F1EC" stroke-width="6" stroke-linejoin="round"/></svg>'
gear='<svg id="gear" viewBox="-100 -100 200 200"><g id="gr"><path fill="none" stroke="var(--acc)" stroke-width="10" d="'+' '.join(f'M{60*__import__("math").cos(a*0.5236):.1f},{60*__import__("math").sin(a*0.5236):.1f} L{88*__import__("math").cos(a*0.5236):.1f},{88*__import__("math").sin(a*0.5236):.1f}' for a in range(12))+'"/><circle r="62" fill="none" stroke="#F2F1EC" stroke-width="10"/><circle r="22" fill="#F2F1EC"/></g></svg>'
html=r'''
<div id="s1" class="layer" style="top:285px;height:1000px">
 <div class="chip" style="background:var(--acc)"><span class="dot"></span>LENDEMAIN DE RÉVEILLON</div>
 <div class="h" style="font-size:76px;margin-top:22px"><span class="line"><span>Séance après</span></span><span class="line"><span class="acc">l'alcool&nbsp;?</span></span></div>
 <div>'''+glass(1)+glass(2)+glass(3)+r'''</div>
</div>
<div id="s2" class="layer" style="top:285px;height:1000px">
 '''+gear+r'''
 <div class="mono">// usine à muscle · 24 h</div>
 <div id="big">100%</div>
 <div id="bar"><div id="barf"></div></div>
 <div class="mono" style="margin-top:14px">fabrication de muscle</div>
 <div id="withp"><span class="chip" id="chp" style="font-size:26px"><span class="dot"></span>MÊME AVEC DES PROTÉINES</span></div>
 <div class="mono" id="src" style="margin-top:30px;font-size:19px">Parr et al. 2014 · PLoS One</div>
</div>
<div id="s3" class="layer" style="top:285px;height:1000px">
 <div class="h" style="font-size:72px"><span class="line"><span>Ce soir&nbsp;:</span></span><span class="line"><span class="acc">1 verre, 1 eau</span></span></div>
 <div class="row">'''+''.join(f'<div class="ic" id="i{k}">{"🥂" if k%2==0 else "💧"}</div>' for k in range(6))+r'''</div>
 <div id="tag"><span class="chip" style="font-size:26px"><span class="dot"></span>TAGUE TON POTE DU RÉVEILLON</span></div>
</div>'''
cam=[[0,'main',1000,0.95,40,.85],[3.5,'main',985,1.0,40,.85],
 [3.56,"main",1180,0.72,0,.42],[9.24,"main",1170,0.75,0,.42],
 [9.28,'main',1200,0.7,0,.35],[13.43,'main',1190,0.72,0,.35],
 [13.48,'main',1100,0.72,0,.16],[DUR,'main',1100,0.75,0,.16]]
framejs=r'''function FRAME(t,c){ const sp=t<3.56?0.6:0.45; const ph=(t*sp)%1; return 16*(0.5-0.5*Math.cos(ph*2*Math.PI)); }'''
renderjs=r'''
 if(scene($('s1'),t,0.0,3.56)){ for(let i=1;i<=3;i++){ const k=eo((t-0.6-(i-1)*0.75)/0.6); $('gf'+i).setAttribute('y', 210-170*k); } }
 if(scene($('s2'),t,3.56,9.28,'slide')){ const k=eo((t-5.6)/1.6); const v=100-24*k; $('big').textContent=Math.round(v)+'%'; $('big').style.color=k>0.5?'var(--red)':'var(--acc)';
   $('barf').style.width=v+'%'; $('barf').style.background=k>0.5?'var(--red)':'var(--lime)';
   // engrenage : vitesse qui chute
   const ang=t<5.6?t*220:5.6*220+(t-5.6)*220*(1-0.6*k); $('gr').setAttribute('transform',`rotate(${ang})`);
   const c=eb((t-8.0)/.35); $('chp').style.opacity=cl(c); $('chp').style.transform=`scale(${0.7+0.3*cl(c,0,1.1)})`;
   $('src').style.opacity=eo((t-6.4)/.4); $('rflash').style.opacity=(t>7.2&&t<7.45)?0.13*(1-(t-7.2)/.25):0; }
 if(scene($('s3'),t,9.28,13.48,'zoom')){ for(let k=0;k<6;k++){ const st=11.0+k*0.3; const on=t>st; const e=$('i'+k); e.style.opacity=on?1:.25;
   e.style.borderColor=on?(k%2?'var(--lime)':'var(--acc)'):'rgba(242,241,236,.15)'; e.style.transform=`translateY(${-14*Math.sin(cl((t-st)/.3)*Math.PI)}px)`; } }
'''
build(dict(figdir='/tmp/mh/squat',words='/tmp/rf/vx/v23.words.json',accent='#FF5C8A',
  bg='radial-gradient(ellipse 60% 32% at 50% 60%,rgba(255,92,138,.10) 0%,transparent 70%),linear-gradient(#0d080a,#0B0B0F 40%,#0c080a 60%,#08080a)',
  spot='rgba(255,92,138,.12)',hudl='LABO REPFIX · LENDEMAIN',hudr='ALCOOL',html=html,css=css,dur=DUR,endt=ENDT,fh=1080,
  seq={'main':'main'},cam=cam,cuts=[3.56,9.28,13.48],framejs=framejs,renderjs=renderjs),'/tmp/rf/v69')
