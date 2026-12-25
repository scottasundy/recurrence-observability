import numpy as np
from scipy.optimize import minimize_scalar
import csv
def experiment(h,push):
    dt=h/2
    x=np.arange(-120,160,h)
    u=np.tanh(x)+.012*np.tanh(x)/np.cosh(x)
    def accel(u,t):
        d=u[1:-1]
        a=(u[2:]-2*d+u[:-2])/h**2+2*d*(1-d*d)
        if t<24:
            a-=push*(1-np.cos(2*np.pi*t/24))/24*(u[2:]-u[:-2])/(2*h)
        return a
    prev=u.copy()
    prev[1:-1]+=.5*dt**2*accel(u,0)
    buf=u.copy()
    series=[]
    for n in range(round(100/dt)):
        t=n*dt
        if n%round(.1/dt)==0:
            j=np.searchsorted(u,[-.5,0,.5])
            # Field is monotone over the core. Radiation stays far from thresholds.
            z=x[j-1]+h*(np.array([-.5,0,.5])-u[j-1])/(u[j]-u[j-1])
            series.append([t,z[1],z[2]-z[0]])
        buf[1:-1]=2*u[1:-1]-prev[1:-1]+dt**2*accel(u,t)
        prev,u,buf=u,buf,prev
    arr=np.array(series)
    np.savetxt('trace_%g_%g.csv'%(h,push),arr,delimiter=',',header='time,center,width',comments='')
    t,c,w=arr[arr[:,0]>=36].T
    speed=np.polyfit(t,c,1)[0]
    def fit(f):
        A=np.column_stack([np.ones_like(t),np.cos(f*t),np.sin(f*t)])
        b=np.linalg.lstsq(A,w,rcond=None)[0]
        return np.mean((w-A@b)**2),b
    grid=np.arange(.3,2.6,.02)
    g=min(grid,key=lambda f:fit(f)[0])
    freq=minimize_scalar(lambda f:fit(f)[0],bounds=(g-.03,g+.03),method='bounded').x
    err,b=fit(freq)
    return speed,b[0],freq,np.hypot(*b[1:]),np.sqrt(err)
with open('field.csv','w') as out:
    writer=csv.writer(out)
    writer.writerow('spacing push speed width omega amplitude rms width_ratio clock_ratio target'.split())
    for h in (.05,.025,.0125):
        for p in (0,.35,.7,1.1,1.5):
            v,w,f,a,e=experiment(h,p)
            if p==0: w0,f0=w,f
            row=[h,p,v,w,f,a,e,w/w0,f/f0,np.sqrt(1-v*v)]
            writer.writerow(row)
            print(*[round(i,6) for i in row],flush=True)
