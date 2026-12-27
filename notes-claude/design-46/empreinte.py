import numpy as np, random
from skimage import measure
random.seed(7); np.random.seed(7)
W,H=200,250; S=2
y,x=np.mgrid[0:H*S,0:W*S]/S
cx,cy=100,112
X=x-cx; Y=y-cy
# doux gauchissement
X=X+3.2*np.sin(y/23+.6)+2.2*np.sin(x/31+y/47); Y=Y+2.6*np.sin(x/27)+1.6*np.cos(y/33)
up=np.sqrt(X**2+(Y*0.86)**2)
leg=np.abs(X)*(1-0.0016*np.clip(Y,0,None))+0.10*np.clip(Y,0,None)*np.exp(-np.abs(X)/26)
f=np.where(Y<0,up,leg)
from scipy.ndimage import gaussian_filter
f=gaussian_filter(f,3)
step=10.2
def inside(px,py,m=0): return ((px-cx)/(84-m))**2+((py-124)/(112-m))**2<=1
paths=[]
for k in range(12):
    lv=4.5+k*step
    for c in measure.find_contours(f,lv):
        pts=[(p[1]/S,p[0]/S) for p in c]
        runs=[];cur=[]
        for p in pts:
            if inside(*p,3): cur.append(p)
            else:
                if len(cur)>1: runs.append(cur)
                cur=[]
        if len(cur)>1: runs.append(cur)
        for r in runs:
            # longueur cumulée et coupures naturelles
            d=[0]
            for a,b in zip(r,r[1:]): d.append(d[-1]+np.hypot(a[0]-b[0],a[1]-b[1]))
            L=d[-1]
            if L<9: continue
            cuts=[];t=random.uniform(45,120)
            while t<L-14: cuts.append(t); t+=random.uniform(55,150)
            seg=[];ci=0
            for p,dd in zip(r,d):
                if ci<len(cuts) and dd>=cuts[ci]:
                    if dd<cuts[ci]+11: 
                        if len(seg)>1: paths.append(seg)
                        seg=[]; continue
                    ci+=1
                seg.append(p)
            if len(seg)>1: paths.append(seg)
def smooth(s):
    s=s[::7]+[s[-1]]
    o=f'M{s[0][0]:.1f} {s[0][1]:.1f}'
    for i in range(1,len(s)-1):
        mx=(s[i][0]+s[i+1][0])/2;my=(s[i][1]+s[i+1][1])/2
        o+=f'Q{s[i][0]:.1f} {s[i][1]:.1f} {mx:.1f} {my:.1f}'
    return o+f'L{s[-1][0]:.1f} {s[-1][1]:.1f}'
P=[smooth(s) for s in paths if sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(s,s[1:]))>8]
d=''.join(P); open('d.txt','w').write(d)
open('empreinte.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 250" fill="none" stroke="#F2F1EC" stroke-width="5.4" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>')
print(len(P),len(d))
