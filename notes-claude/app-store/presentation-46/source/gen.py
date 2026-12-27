# Captures App Store RepFix : 10 vues FR + EN, 1320x2868. Voir LISEZMOI.md
import json,os
S=json.load(open('slides.json'))
H=[17,24,28,37,40,49,53,61,65,73,79]
CSS='''
@font-face{font-family:A;src:url(node_modules/@fontsource-variable/archivo/files/archivo-latin-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:I;src:url(node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0}
body{width:1320px;height:2868px;background:#0B0B0F;overflow:hidden;position:relative;color:#F2F1EC;font-family:I}
.k{position:absolute;inset:0;background:#B6FF3B}
.t{position:absolute;left:84px;right:84px;top:150px}
h1{font:900 152px/.94 A;font-stretch:112%;letter-spacing:-.035em;margin-left:-6px}
h1 b{font-weight:900;color:#B6FF3B;white-space:nowrap}
h1 span{display:block;white-space:nowrap;width:max-content}
.s{margin-top:34px;font:500 56px/1.25 I;color:#C4C5CC;letter-spacing:-.01em;text-wrap:balance}
.p{position:absolute;left:155px;width:1010px;height:2196px;border-radius:158px;background:linear-gradient(135deg,#5b5d66,#1b1c21 30%,#1b1c21 70%,#4b4d55);padding:19px;box-shadow:0 60px 120px rgba(0,0,0,.55)}
.p i{display:block;width:100%;height:100%;border-radius:141px;overflow:hidden;background:#0B0B0F;border:6px solid #000}
.p img{width:100%;display:block}
.w{position:absolute;left:300px;width:720px;height:880px;border-radius:210px;background:linear-gradient(135deg,#5b5d66,#1b1c21 30%,#1b1c21 70%,#4b4d55);padding:44px;box-shadow:0 60px 120px rgba(0,0,0,.55)}
.w i{display:block;width:100%;height:100%;border-radius:168px;overflow:hidden;background:#000}.w img{width:100%;display:block}
.ph{height:100%;display:grid;place-items:center;font:600 60px I;color:#555}
.f{position:absolute;filter:drop-shadow(0 40px 50px rgba(0,0,0,.6))}
'''
JS='''<script>document.fonts.ready.then(()=>{const h=document.querySelector('h1');let f=152;
const w=()=>Math.max(...[...h.children].map(s=>s.offsetWidth));while(w()>1150&&f>100){f--;h.style.fontSize=f+'px'}
const t=document.querySelector('.t'),p=document.querySelector('.p,.w');p.style.top=(150+t.offsetHeight+(p.className=='w'?420:92))+'px'})</script>'''
for l in S:
  for i,s in enumerate(S[l]):
    a,b=H[i],H[i+1]
    ui=next((u for u in (f"ui/{s['ui']}-{l}.png",f"ui/{s['ui']}.png") if os.path.exists(u)),None)
    scr=f'<img src="{ui}">' if ui else '<div class=ph>écran du build 46</div>'
    fig=f'<img class=f src="fig/{s["fig"]}.png" style="{s["fx"]}">' if 'fig' in s else ''
    c=s.get('cadre','p')
    open(f'{l}-{i+1:02d}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=k style="clip-path:polygon(0 {100-a}%,100% {100-b}%,100% 100%,0 100%)"></div><div class=t><h1>'+''.join(f'<span>{x}</span>' for x in s['h'])+f'</h1><div class=s>{s["s"]}</div></div><div class={c}><i>{scr}</i></div>{fig}{JS}')
