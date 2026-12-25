import numpy as np, csv
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
Q=2**36
unit=2*np.pi/Q
K=.36
# Integer phase in units of turns with Q bins. Fixed end sites.
def force(u,g):
    b=u[1:-1]*unit
    return K*np.diff(np.sin(np.diff(u)*unit))-g*(np.sin(b)+np.sin(2*b))
def run(L,push,sharp=False):
    g=K/L**2
    x=np.arange(-110*L,145*L+1)
    u=np.pi*(1+np.clip(x/(4*L),-1,1))
    if sharp: u=np.where(x<0,0.,np.where(x==0,np.pi,2*np.pi))
    # Relax a broad ramp, then perturb its internal separation.
    for i in range(35*L*L):
        # restrict to core during preparation
        mid=len(x[x<0]) if not i else mid
        a=u[mid-12*L:mid+12*L+1]
        a[1:-1]+=force(a/unit,g)
    u+=.022*(x/L)*np.exp(-.25*(x/L)**2)
    u=np.rint(u/unit).astype(np.int64)
    old=u.copy()
    buf=u.copy()
    data=[]
    N=180*L
    for n in range(N):
        if n%L==0:
            h=np.array([Q//4,Q//2,3*Q//4])
            j=u.searchsorted(h)
            z=x[j-1]+(h-u[j-1])/(u[j]-u[j-1])
            data.append((n,z[1],z[2]-z[0]))
        kick=force(u,g)/unit
        if n<40*L:
            kick-=push*.6*(1-np.cos(2*np.pi*n/(40*L)))/(40*L)*.5*(u[2:]-u[:-2])
        inc=np.rint(kick).astype(np.int64)
        buf[1:-1]=2*u[1:-1]-old[1:-1]+inc
        if n>=40*L and n%100==0:
            assert np.array_equal(old[1:-1],2*u[1:-1]-buf[1:-1]+inc)
        old,u,buf=u,buf,old
    t,c,w=np.array(data).T
    np.savetxt((('sharp' if sharp else 'track')+'_%d_%g.csv')%(L,push),data,delimiter=',',header='step,center,width',comments='')
    t,c,w=t[60:],c[60:],w[60:]
    v=np.polyfit(t,c,1)[0]
    def fit(f):
        A=np.column_stack([np.ones_like(t),np.cos(f*t/L),np.sin(f*t/L)])
        b=np.linalg.lstsq(A,w,rcond=None)[0]
        return np.mean((w-A@b)**2),b
    freqs=np.arange(.08,1.3,.015)
    f=min(freqs,key=lambda a:fit(a)[0])
    f=minimize_scalar(lambda a:fit(a)[0],bounds=(f-.02,f+.02),method='bounded').x
    e,b=fit(f)
    return v,b[0],f/L,np.hypot(*b[1:]),np.sqrt(e),np.polyfit(t[60:],c[60:],1)[0]-np.polyfit(t[:60],c[:60],1)[0]
if __name__=='__main__':
    with open('summary.csv','w') as out:
        writer=csv.writer(out)
        writer.writerow('L sharp push speed width frequency amplitude rms speed_drift width_ratio clock_ratio'.split())
        for L,sharp in [(6,True),(4,False),(8,False),(16,False),(32,False)]:
            for p in ([0,.7] if sharp else [0,.35,.7,1.1,1.45]+([-1.1] if L==16 else [])):
                v,w,f,a,e,d=run(L,p,sharp)
                if not p: w0,f0=w,f
                row=[L,int(sharp),p,v,w,f,a,e,d,w/w0,f/f0]
                writer.writerow(row)
                out.flush()
                print(*[round(i,6) for i in row],flush=True)
