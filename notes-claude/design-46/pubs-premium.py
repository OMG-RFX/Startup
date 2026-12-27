import re
src=open('/tmp/mk/mk.py').read()
ns={}
exec(src.split("S=[]")[0],ns)
CSS=ns['CSS'].replace('repeat(6,393px)','repeat(4,393px)').replace('width:2626px','width:1768px')
day=None
exec("day=lambda d,s,k:f'<div style=\"display:grid;justify-items:center;gap:7px;font:600 12px I;color:#8B8D97\">{d}<div style=\"width:38px;height:38px;border-radius:13px;display:grid;place-items:center;{k}\">{s}</div></div>'",ns);day=ns['day'];tab=ns['tab']
CSS+='''
.xx{position:absolute;right:8px;top:8px;width:44px;height:44px;display:grid;place-items:center;color:#A6A8B2;font:400 24px I;z-index:4}
.sec{display:inline-grid;place-items:center;height:42px;padding:0 18px;border-radius:21px;background:#30333E;font:650 15px I}
.opt{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 18px;border-radius:20px;background:#0F1015;border:1px solid #ffffff12;margin-top:10px}
.opt b{font:650 17px I;display:block}.opt .m{font-size:14px;margin-top:3px}.opt .n{font-size:20px;white-space:nowrap;text-align:right}.opt .n small{font:400 13px I;letter-spacing:0;color:#A6A8B2;display:block;margin-top:3px}
.me{margin-left:auto;background:#F2F1EC;color:#0B0B0F;border-radius:22px 22px 6px 22px;padding:12px 16px;max-width:280px;font-size:16px}
.co{max-width:310px;font-size:16px;line-height:1.42;margin:18px 0}
'''
wk='<div style="display:flex;justify-content:space-between">'+day('L','✓','background:#B6FF3B;color:#0B0B0F;font-weight:800')+day('M','✓','background:#B6FF3B;color:#0B0B0F;font-weight:800')+day('M','','background:#16171C')+day('J','','background:#F2F1EC')+day('V','','background:#16171C')+day('S','','border:2px solid #3A3D48')+day('D','','background:#16171C')+'</div>'
S=[]
# 1 accueil
S.append(f'''<div class=s><div class=st>9:41</div><div class=b style="top:70px"><h1>Salut Alex</h1><div style="margin-top:20px">{wk}</div>
<div class=c style="margin-top:20px;height:236px"><img src="fig/hpush.png" style="position:absolute;right:-62px;top:56px;height:106px"><div style="position:absolute;left:20px;top:20px"><h2 style="font-size:25px">Pecs et bras</h2><p class=m style="margin-top:5px">38 min</p></div><div class=cta style="left:16px;right:16px;bottom:16px;height:56px">Démarrer</div></div>
<div class=c style="margin-top:12px;height:244px"><div class=xx>×</div>
<div style="position:absolute;right:30px;top:0;bottom:0;width:130px;-webkit-mask:linear-gradient(#000 78%,#0000)"><img src="fig/hsq.png" style="position:absolute;right:10px;top:46px;height:236px"></div>
<div style="position:absolute;left:20px;top:20px;width:200px"><h2 style="font-size:23px">Filme ta série, le coach te corrige</h2><p class=m style="margin-top:9px;font-size:15px">Profondeur, dos, trajectoire, rep par rep.</p></div><div class=sec style="position:absolute;left:18px;bottom:18px">Voir comment</div></div></div>{tab(0)}</div>''')
# 2 coach
S.append('''<div class=s><div class=st>9:41</div><div class=b style="top:66px;display:flex;justify-content:space-between;align-items:center"><h2 style="font-size:24px">Coach</h2><span class=m style="font-size:15px">0 message restant</span></div>
<div class=b style="top:128px"><div class=me>J’ai mal dormi, je fais quand même les jambes ?</div><div class=co>Oui, mais plus léger. Garde le squat et enlève une série à chaque exercice.</div>
<div class=c style="padding:20px 14px 14px"><div style="padding:0 6px"><h2 style="font-size:23px">Tes 15 messages sont utilisés</h2><p class=m style="margin-top:8px;font-size:15px">Ils reviennent le 12 janvier. Ton programme et tes séances continuent sans limite.</p></div>
<div style="height:8px"></div>
<div class=opt><div><b>20 messages</b><div class=m>Une seule fois</div></div><div class=n>4,49 €</div></div>
<div class=opt><div><b>Premium</b><div class=m>30 messages, 2 vidéos</div></div><div class=n>16,99 €<small>par mois</small></div></div></div></div>
<div class=b style="bottom:34px"><div class=c style="min-height:58px;padding:14px 60px 14px 20px;font-size:16px">Et demain, je fais quoi pour les épaules&nbsp;?<div style="position:absolute;right:8px;bottom:8px;width:42px;height:42px;border-radius:50%;background:#2A2C35;display:grid;place-items:center;color:#6b6d77;font-weight:800">↑</div></div></div></div>''')
# 3 analyse
S.append('''<div class=s><div class=st>9:41</div><div style="position:absolute;left:0;right:0;top:0;height:470px;background:radial-gradient(90% 70% at 50% 40%,#2b2e39,#0B0B0F)"></div><div class=st>9:41</div>
<img src="fig/hsq.png" style="position:absolute;left:112px;top:78px;height:398px">
<svg viewBox="0 0 393 480" style="position:absolute;left:0;top:0;width:393px;height:480px"><line x1="66" x2="330" y1="312" y2="312" stroke="#F2F1EC" stroke-width="2.5" stroke-dasharray="2 9" stroke-linecap="round"/></svg>
<div style="position:absolute;left:22px;top:62px" class=bk>‹</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:458px;border-radius:34px 34px 54px 54px;background:linear-gradient(170deg,#20222A,#14151A);border-top:1px solid #ffffff18;padding:26px 20px">
<h1 style="font-size:27px">Ta vidéo est prête à être analysée</h1><p class=m style="margin-top:9px;font-size:16px">Squat, 8 reps. Tu peux aussi le faire plus&nbsp;tard.</p>
<div style="height:10px"></div>
<div class="opt" style="background:#F2F1EC;color:#0B0B0F"><div><b>Cette vidéo</b><div class=m style="color:#54565F">Une seule fois</div></div><div class=n>4,49 €</div></div>
<div class=opt><div><b>Essentiel</b><div class=m>1 vidéo, 15 messages au coach</div></div><div class=n>9,99 €<small>par mois</small></div></div>
<div style="position:relative;height:58px;margin-top:20px"><div class=cta style="left:0;right:0;bottom:0">Analyser pour 4,49 €</div></div><p style="text-align:center;margin-top:15px;font:600 16px I">Plus tard</p></div></div>''')
# 4 plein écran
r=lambda t,d:f'<div style="display:flex;gap:14px;align-items:flex-start;margin-top:17px"><div style="flex:none;width:24px;height:24px;border-radius:50%;background:#F2F1EC;color:#0B0B0F;display:grid;place-items:center;font:800 13px I;margin-top:1px">✓</div><div><b style="font-weight:650;font-size:17px">{t}</b><div class=m style="font-size:15px;margin-top:2px">{d}</div></div></div>'
S.append(f'''<div class=s><div class=st>9:41</div><img src="fig/squat2.png" style="position:absolute;left:6px;top:58px;height:438px"><div style="position:absolute;left:0;right:0;top:220px;height:290px;background:linear-gradient(#0B0B0F00,#0B0B0F 62%)"></div><div class=bk style="position:absolute;right:20px;top:60px;width:44px;height:44px;font-size:24px;color:#C9CBD3">×</div>
<div class=b style="top:392px"><h1 style="font-size:33px">Ton programme est prêt. Fais-le suivre.</h1>{r('Ta technique corrigée','2 vidéos par mois, rep par rep')}{r('Un coach qui adapte ta semaine','30 messages par mois')}{r('Tes repas en photo','Calories et protéines estimées')}</div>
<div class=b style="bottom:106px;display:flex;justify-content:space-between;align-items:flex-end"><div><b style="font:650 16px I">Premium</b><div class=m style="font-size:15px;margin-top:3px">Premier mois à 8,49 €</div></div><div style="text-align:right"><span class=n style="font-size:26px">16,99 €</span><span class=m style="font-size:14px"> /mois</span></div></div>
<div class=cta>Commencer avec Premium</div><div class=b style="bottom:12px;text-align:center;font-size:13px;color:#A6A8B2">Voir les 3 formules&emsp;Conditions</div></div>''')
open('p.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>'+''.join(S))
