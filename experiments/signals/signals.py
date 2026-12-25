"""Small-signal time of flight test. Numerical packet propagation on a uniform chain."""
from run import K,Q,unit,force
from scipy.optimize import brentq
import numpy as np,csv
L=16
g=K/L**2
def omega(k):
    return 2*np.arcsin(np.sqrt(K*np.sin(k/2)**2+.75*g))
def root(v,f,s):
    ks=np.linspace(0,np.pi,5001)
    e=omega(ks)-s*v*ks-f
    j=np.where((e[1:]>0)&(e[:-1]<=0))[0][0]
    return brentq(lambda k:omega(k)-s*v*k-f,ks[j],ks[j+1])
def packet(k,sigma):
    x=np.arange(-1400,1401)
    group=K*np.sin(k)/np.sin(omega(k))
    def wave(t):
        return np.rint(.001*np.exp(-.5*((x-group*t)/sigma)**2)*np.cos(k*x-omega(k)*t)/unit).astype(np.int64)
    old,u=wave(-1),wave(0)
    z=[]
    for n in range(1001):
        if n%10==0:
            p=(u*unit)**2
            z.append((n,x@p/p.sum()))
        buf=old
        buf[1:-1]=2*u[1:-1]-old[1:-1]+np.rint(force(u,g)/unit).astype(np.int64)
        old,u=u,buf
    return np.polyfit(*np.array(z).T,1)[0],group
rows=[r for r in csv.DictReader(open('summary.csv')) if r['L']=='16' and float(r['push']) in (0,.35,.7)]
for r in rows:
    if r['push']=='0': r['speed']='0'
rows.append(dict(rows[-1],speed=str(-float(rows[-1]['speed']))))
with open('flights.csv','w') as out,open('readout.csv','w') as result:
    w=csv.writer(out); q=csv.writer(result)
    w.writerow('sigma speed harmonic direction k measured_group theoretical_group leg_in_ticks'.split())
    q.writerow('sigma speed harmonic vibration_rate echo_rate ratio_shift_percent'.split())
    for sigma in [70,120]:
        base={}
        for r in rows:
            v=float(r['speed'])
            f=float(r['frequency'])
            D=64*float(r['width'])
            T={}
            for h in (2,4,6):
                for s in (1,-1):
                    k=s*root(v,h*f,s)
                    vel,theory=packet(k,sigma)
                    assert abs(vel-theory)<.004
                    T[h,s]=D/(s*(vel-v))
                    w.writerow([sigma,v,h,s,k,vel,theory,T[h,s]*f/(2*np.pi)])
                rt=T[h,1]+T[h,-1]
                if v==0: base[h]=rt
                b=base[h]/rt
                a=float(r['clock_ratio'])
                q.writerow([sigma,v,h,a,b,100*(b/a-1)])
            right=T[6,1]+T[2,-1]
            left=T[6,-1]+T[2,1]
            print(sigma,v,'mixed trip ticks',right*f/(2*np.pi),left*f/(2*np.pi),'difference % of mean',200*(right-left)/(right+left),flush=True)
