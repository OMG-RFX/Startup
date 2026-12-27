ns={}
exec(open('/tmp/mk/mk.py').read().split("S=[]")[0],ns)
CSS=ns['CSS'].replace('repeat(6,393px)','repeat(3,393px)').replace('width:2626px','width:1339px')
d=open('/tmp/mk/emp/d.txt').read()
def fp(w,base,op,fill=None,pct=0,sw=5.4):
    s=f'<svg viewBox="0 0 200 250" width={w} fill=none stroke-width={sw} stroke-linecap=round stroke-linejoin=round style="display:block"><path d="{d}" stroke="{base}" opacity="{op}"/>'
    if fill: s+=f'<defs><linearGradient id=gg x1=0 x2=0 y1=0 y2=1><stop offset="{(1-pct)-.05}" stop-color="#fff" stop-opacity=0 /><stop offset="{(1-pct)+.05}" stop-color="#fff"/></linearGradient><mask id=mm><rect width=200 height=250 fill="url(#gg)"/></mask></defs><path d="{d}" stroke="{fill}" mask="url(#mm)"/>'
    return s+'</svg>'
li=lambda t:f'<div style="display:flex;align-items:center;gap:13px;padding:15px 18px;border-top:1px solid #ffffff0d;font:600 17px I">{t}</div>'
card='<div class=c style="margin-top:24px">'+li('4 séances par semaine')+li('À la maison, 40 minutes')+li('Jusqu’au 28 mars')+'</div>'
S=[]
for k in (0,1):
    S.append(f'''<div class=s><div class=st>9:41</div><div class=b style="top:96px"><h1 style="font-size:36px">Alex,<br>tu t’engages&nbsp;?</h1>{card}</div>
<div style="position:absolute;left:0;right:0;bottom:122px;display:grid;justify-items:center">{fp(196,'#F2F1EC',.34 if k else .8,'#B6FF3B' if k else None,.62)}</div>
<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font:650 18px I">{"Continue d’appuyer" if k else "Pose ton doigt pour signer"}</div></div>''')
S.append(f'''<div class=s style="background:#B6FF3B;color:#0B0B0F"><div class=st style="color:#0B0B0F">9:41</div><style>.k:after{{background:#0B0B0F}}</style>
<div style="position:absolute;left:0;right:0;top:150px;display:grid;justify-items:center">{fp(250,'#0B0B0F',1)}</div>
<div class=b style="bottom:142px"><h1 style="font-size:46px">C’est signé.</h1><p style="margin-top:12px;font-size:19px;line-height:1.4">Alex, le 27 décembre 2026.<br>4 séances par semaine jusqu’au 28 mars.</p></div>
<div class=cta style="background:#0B0B0F;color:#F2F1EC">Voir mon programme</div></div>'''.replace('class=st ','class="st k" '))
open('e.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>'+''.join(S))
