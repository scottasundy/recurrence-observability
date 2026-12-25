import csv, numpy as np
from scipy.optimize import minimize_scalar
from walls import mode
from rules import project
import pandas as pd
wave=pd.read_csv('waves.csv')
wall=pd.read_csv('walls.csv')
assert len(wave)==378 and len(wall)==150
x=wave[(wave.q==4)&(wave.speed_fraction==.6)]
def power(t,y):
    return -np.polyfit(np.log(t),np.log(np.abs(y)),1)[0]
out=[]
for r,g in x.groupby('rule',sort=False):
    s=g[g.L.between(64,512)]
    out.append([r,*[power(s.L,s[k]) for k in x.columns[4:7]],*g[g.L==32].values[0,4:],*g[g.L==1024].values[0,4:]])
p=pd.DataFrame(out,columns=['rule','power_angle','power_freq','power_boost']+[f'{k}_{L}' for L in (32,1024) for k in x.columns[4:]])
print(p.iloc[:,:7].to_string(index=False))
p.to_csv('wave_summary.csv',index=False)
fine=wall[wall.dx==.025]
match=fine.merge(wall[wall.dx==.05],on=['rule','d','law','L'])
for k in ['width_ratio','clock_ratio','asymmetry','clock_disagreement']:
    print(k,'mesh max',abs(match[k+'_x']-match[k+'_y']).max())
out=[]
for keys,g in fine.groupby(['rule','law','d'],sort=False):
    s=g[g.L>=128]
    out.append([*keys,*[power(s.L,s[k]) for k in ['asymmetry','clock_disagreement']],*g[g.L==1024].values[0,-2:]])
p=pd.DataFrame(out,columns=['rule','law','d','power_asym','power_clock','asym1024','clock1024'])
p.to_csv('wall_summary.csv',index=False);print(p.to_string(index=False))
import sys
name=sys.argv[1] if len(sys.argv)>1 else "slab4"
slab=pd.read_csv(name+".csv")
assert len(slab)==3120
out=[]
for d in (1,2,3):
    for m in [0,.7]:
        a=slab[(slab.d==d)&(slab.drive==m)&(slab.step>=90*16)]
        t=a.step.values/16
        v=np.polyfit(t,a.center,1)[0]/16
        def fit(f):
            A=np.stack([np.ones_like(t),np.cos(f*t),np.sin(f*t)],axis=1)
            b=np.linalg.lstsq(A,a.width,rcond=None)[0]
            return np.mean((a.width-A@b)**2),b
        grid=np.arange(.20,.68,.004)
        f=min(grid,key=lambda f:fit(f)[0])
        f=minimize_scalar(lambda f:fit(f)[0],bounds=(f-.005,f+.005),method='bounded',options={'xatol':1e-11}).x
        e,b=fit(f)
        W,F=mode(16,v if m else 0,.025,project('axis',d),'sin')
        if not m: w0,f0,W0,F0=b[0],f,W,F
        out.append([d,m,v/.4,b[0]/w0,W/W0,f/f0,F/F0,np.sqrt(1-(v/.4)**2),np.sqrt(e)/np.hypot(*b[1:]),a.spread.max()])
p=pd.DataFrame(out,columns='d drive beta width_measured width_profile clock_measured clock_profile target rms_over_amplitude transverse_spread'.split())
print(p.to_string(index=False));p.to_csv(name+"_summary.csv",index=False)
