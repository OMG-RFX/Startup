src=open('/tmp/mk/duo.py').read().split('\nS=[]\n')[0]
ns={};exec(src,ns)
CSS=ns['CSS'];img=ns['img']
CSS+='''
.key{height:58px;border-radius:18px;background:#23252D;display:grid;place-items:center;font:700 26px A}
.val{flex:1;height:172px;border-radius:24px;background:linear-gradient(170deg,#20222A,#16171C);border:1px solid #ffffff10;position:relative;text-align:center}
.val .v{font:850 62px/1 A;font-stretch:108%;letter-spacing:-.05em;margin-top:18px}
.pm{position:absolute;left:12px;right:12px;bottom:12px;display:flex;gap:8px}.pm i{flex:1;height:54px;border-radius:18px;background:#30333E;font:600 26px I;display:grid;place-items:center;font-style:normal}
.chip{flex:1;text-align:center;border-radius:16px;padding:12px 0;font:650 15px I;background:#1D1F26;border:1px solid #ffffff10}
'''
th=lambda p,st,w=64:f'<div class=t style="width:{w}px;height:{w}px;border-radius:{int(w*.28)}px">{img(p,st)}</div>'
def ligne(p,st,t,s,r): return f'<div class=r style="padding:9px 16px 9px 10px;border-top:1px solid #ffffff0d">{th(p,st,56)}<div class=k><b>{t}</b><div class=m>{s}</div></div><span class=n style="margin-left:auto;font-size:18px;white-space:nowrap">{r}</span></div>'
S=[]
H='<div class=st>9:41</div>'
# 1 séance du jour en salle
S.append(f'''<div class=s>{H}{img('fig/s-bench','right:-8px;top:84px;height:190px')}<div class=b style="top:62px"><div class=bk>‹</div></div><div class=b style="top:150px"><h1 style="font-size:36px">Pecs et<br>triceps</h1><p class=m style="margin-top:8px;font-size:16px">6 exercices, 55 min</p></div>
<div class=b style="top:296px"><div class=seg><span class=y>À la salle</span><span>À la maison</span></div><div class=c style="margin-top:12px">{ligne('fig/s-bench','height:46px;left:-2px;top:5px','Développé couché','4 séries de 8','60 kg')}{ligne('fig/s-incline','height:44px;left:-2px;top:6px','Développé incliné','3 séries de 10','45 kg')}{ligne('fig/s-fly','height:44px;left:-2px;top:6px','Écarté à la poulie','3 séries de 12','15 kg')}{ligne('fig/s-pushdown','height:50px;left:10px;top:3px','Triceps à la corde','3 séries de 12','22,5 kg')}{ligne('fig/s-lateral','height:46px;left:6px;top:5px','Élévations latérales','3 séries de 15','10 kg')}</div></div><div class=fade style="height:120px"></div><div class=cta>Démarrer</div></div>''')
# 2 série
def saisie(v,u): return f'<div class=val><div class=v>{v}</div><div class=m style="font-size:15px;margin-top:3px">{u}</div><div class=pm><i>−</i><i>+</i></div></div>'
S.append(f'''<div class=s>{H}<div class=b style="top:62px;display:flex;justify-content:space-between;align-items:center"><div class=bk>‹</div><span class=m>Série 2 sur 4</span></div>{img('fig/s-bench','left:66px;top:100px;width:262px')}<div class=b style="top:352px"><h1>Développé couché</h1><p class=m style="margin-top:6px;font-size:16px">La dernière fois : 57,5 kg × 9</p><div style="display:flex;gap:10px;margin-top:18px">{saisie('60','kg')}{saisie('8','reps')}</div></div>
<div class=b style="bottom:178px;display:none"></div><div class=b style="bottom:110px;text-align:center;font-weight:600">Machine prise ? Remplacer</div><div class=cta>Série faite</div></div>''')
# 3 clavier
keys=''.join(f'<div class=key>{k}</div>' for k in ['1','2','3','4','5','6','7','8','9',',','0','⌫'])
S.append(f'''<div class=s>{H}<div class=b style="top:62px;display:flex;justify-content:space-between;align-items:center;opacity:.45"><div class=bk>‹</div><span class=m>Série 2 sur 4</span></div><div class=b style="top:124px;opacity:.45"><h1>Développé couché</h1></div>
<div style="position:absolute;left:8px;right:8px;bottom:8px;height:618px;border-radius:34px 34px 46px 46px;background:linear-gradient(170deg,#262932,#17181E);border:1px solid #ffffff14;padding:0 16px"><div style="width:40px;height:5px;border-radius:9px;background:#5a5c66;margin:10px auto 0"></div>
<div class=seg style="margin-top:18px"><span class=y>Poids</span><span>Reps</span></div><div style="text-align:center;margin-top:20px"><span style="font:850 84px/.95 A;font-stretch:110%;letter-spacing:-.05em">62,5</span><span class=m style="font-size:20px"> kg</span></div>
<div style="display:flex;gap:8px;margin-top:16px"><span class=chip>57,5</span><span class=chip>60</span><span class=chip style="background:#F2F1EC;color:#0B0B0F">62,5</span><span class=chip>65</span></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-top:14px">{keys}</div><div class=cta style="left:16px;right:16px;bottom:18px">Garder 62,5 kg</div></div></div>''')
# 4 repos
S.append(f'''<div class=s>{H}<div class=b style="top:62px;display:flex;justify-content:space-between;align-items:center"><div class=bk>‹</div><span class=m>Repos</span></div><div class=b style="top:134px;text-align:center"><div style="font:850 124px/.9 A;font-stretch:108%;letter-spacing:-.05em">1:24</div><div class=pb style="margin:28px 40px 0"><i style="width:44%"></i></div><div style="display:flex;gap:10px;justify-content:center;margin-top:22px"><div class=sec style="width:104px">− 15 s</div><div class=sec style="width:104px">+ 15 s</div></div></div>
<div class=b style="top:392px"><div class=c><div class=r style="padding:15px 18px"><div class=k><div class=m style="margin:0">Série 2, notée</div><b style="font:800 22px A;margin-top:4px">60 kg × 8</b></div><span class=sec style="margin-left:auto;height:42px;padding:0 18px;font-size:15px">Corriger</span></div></div>
<div class=c style="margin-top:12px;padding:16px 18px"><b style="font-weight:650;font-size:17px">C’était comment ?</b><div style="display:flex;gap:8px;margin-top:12px"><span class=chip>Facile</span><span class=chip style="background:#F2F1EC;color:#0B0B0F">Bien</span><span class=chip>Dur</span></div></div>
<div class=c style="margin-top:12px"><div class=r style="padding:10px 16px 10px 10px">{th('fig/s-bench','height:46px;left:-2px;top:9px')}<div class=k><div class=m style="margin:0">Ensuite, série 3</div><b style="margin-top:2px">60 kg × 8</b></div></div></div></div><div class=cta>Passer le repos</div></div>''')
# 5 machine prise
def alt(p,st,t,s,r,on=0): return f'<div class="c {"on" if on else ""} r" style="padding:10px 16px 10px 10px;height:98px;margin-top:10px"><div class=t style="width:78px;height:78px;{"background:#D3D2CC" if on else ""}">{img(p,st)}</div><div class=k><b>{t}</b><div class=m>{s}</div></div><span class=n style="margin-left:auto;font-size:18px;white-space:nowrap;{"padding-right:0" if on else ""}">{r}</span></div>'
S.append(f'''<div class=s>{H}<div class=b style="top:62px"><div class=bk>‹</div></div><div class=b style="top:124px"><h1>Le banc est pris ?</h1><p class=m style="margin-top:8px;font-size:16px">Mêmes muscles, sans attendre.</p><div style="margin-top:18px">{alt('fig/s-dbbench','height:58px;left:-1px;top:10px','Avec haltères','Dernière fois, lundi','22,5 kg',1)}{alt('fig/s-chest','height:66px;left:0;top:6px','À la machine','Dernière fois, le 14 déc.','55 kg')}{alt('fig/s-smithb','height:62px;left:-2px;top:8px','À la barre guidée','Jamais fait','50 kg')}</div>
<div class=c style="margin-top:22px;padding:17px 18px;display:flex"><div class=k><b>Le faire plus tard</b><div class=m>Il passe à la fin de la séance</div></div><span class=go>›</span></div></div><div class=cta>Remplacer aujourd’hui</div></div>''')
C=CSS.replace('repeat(5,393px)',f'repeat({len(S)},393px)')
open('sa.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style>'+''.join(S))
