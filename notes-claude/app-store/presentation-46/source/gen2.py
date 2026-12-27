import os
F='''@font-face{font-family:A;src:url(node_modules/@fontsource-variable/archivo/files/archivo-latin-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:I;src:url(node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{background:#0B0B0F;overflow:hidden;position:relative;color:#F2F1EC}.k{position:absolute;inset:0;background:#B6FF3B}
.f{position:absolute;filter:drop-shadow(0 50px 60px rgba(0,0,0,.55))}'''
open('header.html','w').write(f'''<meta charset=utf-8><style>{F}body{{width:3840px;height:1646px}}</style>
<div class=k style="clip-path:polygon(0 90%,28% 82%,50% 76%,72% 52%,100% 34%,100% 100%,0 100%)"></div>
<img class=f src="fig/squat2.png" style="left:1360px;top:150px;height:1440px">''')
T={'fr':['Filme ta série,','corrige ta','<b>technique</b>'],'en':['Film your set,','fix your','<b>form</b>']}
for l in T:
  ui=f'ui/b-{l}.png' if os.path.exists(f'ui/b-{l}.png') else 'ui/b.png'
  open(f'search-{l}.html','w').write(f'''<meta charset=utf-8><style>{F}body{{width:3840px;height:2560px}}
h1{{position:absolute;left:330px;top:640px;font:900 236px/.95 A;font-stretch:112%;letter-spacing:-.035em}}h1 b{{font-weight:900;color:#B6FF3B}}h1 span{{display:block;white-space:nowrap}}
.p{{position:absolute;left:2340px;top:330px;width:1130px;height:2457px;border-radius:176px;background:linear-gradient(135deg,#5b5d66,#1b1c21 30%,#1b1c21 70%,#4b4d55);padding:21px;box-shadow:0 70px 140px rgba(0,0,0,.55)}}
.p i{{display:block;height:100%;border-radius:157px;overflow:hidden;border:7px solid #000;background:#0B0B0F}}.p img{{width:100%;display:block}}</style>
<div class=k style="clip-path:polygon(0 88%,30% 80%,52% 74%,78% 50%,100% 36%,100% 100%,0 100%)"></div>
<h1>{''.join(f'<span>{x}</span>' for x in T[l])}</h1><div class=p><i><img src="{ui}"></i></div>
''')
