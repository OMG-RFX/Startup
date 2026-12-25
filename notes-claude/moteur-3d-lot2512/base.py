# Construit une page HTML (1080x1920) à partir d'un fichier de config par vidéo.
import json, sys, os, shutil
FP='/tmp/rf/fp/node_modules/@fontsource-variable/'
CSS=r'''
@font-face{font-family:Arch;src:url(arch.woff2);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:Inter;src:url(inter.woff2);font-weight:100 900}
@font-face{font-family:Mono;src:url(mono.woff2);font-weight:100 900}
:root{--lime:#B6FF3B;--bg:#0B0B0F;--off:#F2F1EC;--red:#FF4D3D;--acc:ACCENT}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:var(--bg);overflow:hidden;font-family:Inter;-webkit-font-smoothing:antialiased}
#stage{position:absolute;inset:0;overflow:hidden}
#bg{position:absolute;inset:0;background:BGCSS}
#grid{position:absolute;inset:0;opacity:.0;background-image:linear-gradient(rgba(242,241,236,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(242,241,236,.05) 1px,transparent 1px);background-size:60px 60px}
#spot{position:absolute;left:140px;width:800px;height:800px;top:560px;border-radius:50%;background:radial-gradient(circle,SPOTC,transparent 65%);filter:blur(30px)}
#parts{position:absolute;inset:0}
.p{position:absolute;border-radius:50%;background:#dfffb0}
#figw{position:absolute;left:0;top:0;width:1080px;transform-origin:540px 50%}
.fig{position:absolute;left:0;top:0;width:1080px;-webkit-mask-image:radial-gradient(ellipse 55% 52% at 50% 52%,#000 60%,rgba(0,0,0,.6) 80%,transparent 100%)}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 48%,transparent 55%,rgba(0,0,0,.8) 100%);pointer-events:none}
.layer{position:absolute;left:60px;right:170px;display:none}
.full{position:absolute;inset:0;display:none}
.h{font-family:Arch;font-stretch:125%;font-weight:900;text-transform:uppercase;color:var(--off);line-height:.92;letter-spacing:-2px}
.line{display:block;overflow:hidden;padding:.2em 4px .08em;margin:-.2em 0 -.08em}
.line>span{display:inline-block}
.lime{color:var(--lime)} .red{color:var(--red)} .acc{color:var(--acc)}
.mono{font-family:Mono;font-weight:500;letter-spacing:3px;text-transform:uppercase;color:rgba(242,241,236,.6);font-size:24px}
.chip{display:inline-flex;align-items:center;gap:14px;font-family:Mono;font-weight:600;font-size:24px;letter-spacing:3px;color:var(--bg);background:var(--lime);padding:10px 18px;border-radius:6px}
.dot{width:10px;height:10px;border-radius:50%;background:var(--bg)}
#hud{position:absolute;inset:0;pointer-events:none}
.br{position:absolute;width:46px;height:46px;border-color:rgba(242,241,236,.35);border-style:solid;border-width:0}
#hudbl{position:absolute;left:66px;bottom:440px;font-size:20px}
#hudtr{position:absolute;right:176px;bottom:440px;font-size:20px;text-align:right}
#prog{position:absolute;left:66px;width:844px;bottom:432px;height:3px;background:rgba(242,241,236,.12)}
#progf{height:100%;width:0;background:var(--lime)}
#sub{position:absolute;left:60px;right:170px;top:1336px;text-align:center;font-family:Inter;font-weight:800;font-size:47px;line-height:1.25;color:var(--off);letter-spacing:-.5px;text-shadow:0 4px 18px rgba(0,0,0,.95)}
#sub span{display:inline-block;padding:0 8px;border-radius:10px;opacity:.28}
#sub span.on{opacity:1}
#sub span.cur{background:var(--lime);color:var(--bg)}
#flash{position:absolute;inset:0;background:var(--lime);mix-blend-mode:overlay;opacity:0}
#rflash{position:absolute;inset:0;background:var(--red);mix-blend-mode:screen;opacity:0}
#safe{position:absolute;inset:0;pointer-events:none;display:none}
/* fin */
#end .logo{position:absolute;left:0;right:110px;top:430px;text-align:center;font-family:Arch;font-stretch:125%;font-weight:900;font-size:190px;letter-spacing:-8px;color:var(--lime)}
#end .tag{position:absolute;left:0;right:110px;top:640px;text-align:center}
#end .soon{position:absolute;left:0;right:110px;top:760px;text-align:center}
#end .sub{position:absolute;left:150px;right:260px;top:1000px;height:130px;border-radius:65px;background:#F2F1EC;display:flex;align-items:center;justify-content:center;gap:22px;font-family:Inter;font-weight:800;font-size:44px;color:#0B0B0F}
'''
BODY_COMMON_TOP='''<div id="stage"><div id="bg"></div><div id="grid"></div><div id="spot"></div><div id="parts"></div>
<div id="figw"><img class="fig" id="figA"><img class="fig" id="figB"></div><div id="vig"></div>'''
END_HTML='''<div id="end" class="full">
 <div class="mono" style="position:absolute;left:0;right:110px;top:360px;text-align:center">// l'appli arrive</div>
 <div class="logo"><span class="line"><span>REPFIX</span></span></div>
 <div class="tag h" style="font-size:64px"><span class="line"><span>ton coach muscu</span></span></div>
 <div class="soon"><span class="chip" style="font-size:30px"><span class="dot"></span>SORT DANS MOINS D'UNE SEMAINE</span></div>
 <div class="sub" id="subbtn"><svg width="54" height="54" viewBox="0 0 24 24"><path fill="#0B0B0F" d="M12 22a2.5 2.5 0 0 0 2.45-2h-4.9A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.84V3.5a1.5 1.5 0 0 0-3 0v.66A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>Abonne-toi pour pas la rater</div>
</div>'''
BODY_COMMON_BOTTOM='''<div id="hud">
 <div class="br" style="left:60px;top:262px;border-left-width:3px;border-top-width:3px"></div>
 <div class="br" style="right:170px;top:262px;border-right-width:3px;border-top-width:3px"></div>
 <div class="br" style="left:60px;bottom:426px;border-left-width:3px;border-bottom-width:3px"></div>
 <div class="br" style="right:170px;bottom:426px;border-right-width:3px;border-bottom-width:3px"></div>
 <div id="hudbl" class="mono">HUDL <span class="lime">●</span> <span id="tc">00:00</span></div>
 <div id="hudtr" class="mono">HUDR</div>
 <div id="prog"><div id="progf"></div></div>
</div><div id="sub"></div><div id="flash"></div><div id="rflash"></div>
<div id="safe"><div style="position:absolute;left:0;right:0;top:0;height:250px;background:rgba(255,0,0,.25)"></div><div style="position:absolute;left:0;right:0;bottom:0;height:420px;background:rgba(255,0,0,.25)"></div><div style="position:absolute;right:0;top:0;bottom:0;width:150px;background:rgba(255,0,0,.25)"></div></div></div>'''
JS_COMMON=r'''
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eo=x=>1-Math.pow(1-cl(x),4); const eio=x=>{x=cl(x);return x<.5?8*x*x*x*x:1-Math.pow(-2*x+2,4)/2};
const eb=x=>{x=cl(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const lerp=(a,b,k)=>a+(b-a)*k;
function scene(el,t,a,b,mode){
  const i=cl((t-a)/.55), o=cl((t-b+.12)/.18); const on=t>=a-0.01 && t<b+0.1;
  el.style.display=on?'block':'none'; if(!on) return 0;
  const ex=eo(o);
  if(mode==='slide'){el.style.opacity=1-ex; el.style.transform=`translateX(${-120*ex}px)`;}
  else if(mode==='zoom'){el.style.opacity=1-ex; el.style.transform=`scale(${1+0.15*ex})`; el.style.filter=ex>0?`blur(${8*ex}px)`:'none';}
  else {el.style.opacity=1-ex; el.style.transform=`translateY(${-30*ex}px)`;}
  el.querySelectorAll('.line>span').forEach((s,k)=>{const kk=eo((t-a-k*0.07)/.5); s.style.transform=`translateY(${(1-kk)*100}%)`});
  el.querySelectorAll('.mono,.chip').forEach((s,k)=>{if(s.closest('#hud'))return; const kk=eo((t-a-0.05-k*0.08)/.45); s.style.opacity=kk; s.style.transform=`translateX(${(1-kk)*-30}px)`});
  return 1;}
const P=[];for(let i=0;i<34;i++){const d=document.createElement('div');d.className='p';const r=(Math.sin(i*12.9898)*43758.5453)%1, r2=(Math.sin(i*78.233)*12345.678)%1;
 const a=Math.abs(r), b=Math.abs(r2); P.push({d,x:a*1080,y:b*1920,v:6+a*18,al:.08+b*.3,sz:2+a*5,bl:a>.7?3:0});$('parts').appendChild(d)}
const phrases=[];let cur=[];W.forEach(w=>{const len=cur.reduce((a,x)=>a+x.text.length+1,0);if(cur.length&&len+w.text.length>30&&!/^[?!:;.,]$/.test(w.text)){phrases.push(cur);cur=[]} cur.push(w);if((/[.?!…]$/.test(w.text))||(/[,:]$/.test(w.text)&&cur.length>2)){phrases.push(cur);cur=[]}});if(cur.length)phrases.push(cur);
const allImgs=[];const IMC={};function img(s){if(!IMC[s]){const im=new Image();im.src=s;IMC[s]=im;allImgs.push(im)}return s}
for(const k of Object.keys(SEQ)) for(let i=0;i<=16;i++) img(`fig/${SEQ[k]}_${String(i).padStart(2,'0')}.png`);
let lastA='',lastB='';function setFig2(seq,f){const a=Math.floor(f),b=Math.min(16,a+1),k=f-a;const sa=fr(seq,a),sb=fr(seq,b);if(sa!==lastA){$('figA').src=sa;lastA=sa}if(sb!==lastB){$('figB').src=sb;lastB=sb}$('figB').style.opacity=k;}
function fr(seq,i){return `fig/${SEQ[seq]}_${String(i).padStart(2,'0')}.png`}
function pingpong(t,speed){const i=Math.floor(t*speed)%32;return i<=16?i:32-i}
function camAt(t){let a=CAM[0],b=CAM[0];for(let i=0;i<CAM.length-1;i++){if(t>=CAM[i][0]&&t<CAM[i+1][0]){a=CAM[i];b=CAM[i+1];break} if(t>=CAM[CAM.length-1][0]){a=b=CAM[CAM.length-1]}}
 const k=a===b?0:eio((t-a[0])/(b[0]-a[0])); const sm=a[1]===b[1]?k:0;
 return {seq:a[1],y:lerp(a[2],b[2],sm),s:lerp(a[3],b[3],sm),x:lerp(a[4],b[4],sm),o:lerp(a[5],b[5],sm),t0:a[0]};}
function common(t){
  const c=camAt(t); const since=t-c.t0; const pop=eo(since/.5);
  setFig2(c.seq, FRAME(t,c));
  const s=c.s*(0.94+0.06*pop)*(1+0.012*Math.sin(t*0.9));
  $('figw').style.transform=`translate(${c.x}px,${c.y-FH/2}px) scale(${s})`; $('figw').style.opacity=c.o*pop;
  $('figw').style.filter=pop>0.995?'none':`blur(${(1-pop)*10}px)`;
  $('spot').style.top=(c.y-400)+'px';
  P.forEach(p=>{let y=(p.y - t*p.v)%1920; if(y<0)y+=1920; p.d.style.transform=`translate(${p.x+Math.sin(t*.7+p.x)*14}px,${y}px)`;p.d.style.opacity=p.al;p.d.style.width=p.d.style.height=p.sz+'px';p.d.style.filter=`blur(${p.bl}px)`});
  let fl=0; for(const ct of CUTS){const d=t-ct; if(d>=0&&d<.12) fl=.12*(1-d/.12)} $('flash').style.opacity=fl;
  $('progf').style.width=(100*t/DUR)+'%'; $('tc').textContent='00:'+String(Math.floor(t)).padStart(2,'0');
  let ph=null; for(const p of phrases){ if(t>=p[0].start-0.12 && t<=p[p.length-1].end+0.2) ph=p }
  $('sub').style.display=t>=ENDT?'none':'block';
  $('sub').innerHTML=!ph?'':ph.map(w=>`<span class="${t>=w.start?'on':''} ${t>=w.start&&t<w.end+0.06?'cur':''}">${w.text}</span>`).join(' ');
  if(scene($('end'),t,ENDT,DUR+1,'zoom')){ const k=eb((t-ENDT-0.1)/.5); document.querySelector('#end .logo').style.transform=`scale(${0.8+0.2*cl(k,0,1.2)})`;
    document.querySelector('#end .logo').style.textShadow=`0 0 ${50+25*Math.sin(t*5)}px rgba(182,255,59,.5)`;
    const b=$('subbtn'); const kb=eb((t-ENDT-1.6)/.5); b.style.opacity=cl(kb); b.style.transform=`scale(${0.6+0.4*cl(kb,0,1.1)}) rotate(${Math.sin(t*14)*(t>ENDT+2.2&&t<ENDT+2.8?2:0)}deg)`;}
}
window.ready=()=>Promise.all(allImgs.map(i=>i.decode().catch(()=>0))).then(()=>document.fonts.ready);
'''
def build(cfg, out):
    os.makedirs(out, exist_ok=True)
    for src,dst in [('archivo/files/archivo-latin-wdth-normal.woff2','arch.woff2'),('inter/files/inter-latin-opsz-normal.woff2','inter.woff2'),('geist-mono/files/geist-mono-latin-wght-normal.woff2','mono.woff2')]:
        shutil.copy(FP+src, os.path.join(out,dst))
    if not os.path.exists(out+'/fig'): os.symlink(cfg['figdir'], out+'/fig')
    words=json.load(open(cfg['words']))
    css=CSS.replace('ACCENT',cfg['accent']).replace('BGCSS',cfg['bg']).replace('SPOTC',cfg['spot'])+'#figw{height:%dpx}'%cfg['fh']+cfg.get('css','')
    bottom=BODY_COMMON_BOTTOM.replace('HUDL',cfg['hudl']).replace('HUDR',cfg['hudr'])
    html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{BODY_COMMON_TOP}{cfg['html']}{END_HTML}{bottom}
<script>const W={json.dumps(words,ensure_ascii=False)};const DUR={cfg['dur']};const ENDT={cfg['endt']};const FH={cfg['fh']};
const SEQ={json.dumps(cfg['seq'])};const CAM={json.dumps(cfg['cam'])};const CUTS={json.dumps(cfg['cuts'])};
{cfg['framejs']}
{JS_COMMON}
window.render=function(t){{common(t);{cfg['renderjs']}}};
</script></body></html>'''
    open(out+'/index.html','w').write(html)
