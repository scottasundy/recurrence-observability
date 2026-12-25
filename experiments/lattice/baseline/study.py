import numpy as np,csv
from scipy.linalg import solve_banded
from scipy.optimize import brentq
K=.36
def mode(L,v,dx):
    # Continuous interpolation of the unrounded lattice. y=(site-v*step)/L
    x=np.arange(-round(15/dx),round(15/dx)+1)*dx
    h=1/L
    B=5
    r=np.arange(-B,B+1)
    def op(shift):
        q=shift*h/dx
        return np.array([np.prod((q-r[r!=j])/(j-r[r!=j])) for j in r])
    P=op(1); T=op(v)
    def delta(u,w):
        return sum(a*(np.roll(u,-j)-u) for j,a in zip(r,w) if j)
    U=np.pi*(1+np.tanh(1.3*x))
    free=np.abs(x)<14
    def band(u,f=0):
        plus=K*np.cos(delta(u,P))
        minus=K*np.cos(delta(u,P[::-1]))
        A=np.zeros((2*B+1,len(x)),complex)
        for j in r:
            if j:
                a=(np.exp(-1j*f*h)*T[B+j]+np.exp(1j*f*h)*T[B-j]-plus*P[B+j]-minus*P[B-j])/h**2
                A[B-j]=np.roll(a*free,j)
                A[B]-=a*free
        A[B]+=np.where(free,K*(np.cos(u)+2*np.cos(2*u))-4*np.sin(f*h/2)**2/h**2,1.)
        return A
    def solve(A,b):return solve_banded((B,B),A,b)
    for i in range(18):
        res=((delta(U,T+T[::-1])-K*(np.sin(delta(U,P))+np.sin(delta(U,P[::-1]))))/h**2+K*(np.sin(U)+np.sin(2*U)))*free
        if max(abs(res))<1.e-8:break
        a=band(U).real
        mid=len(x)//2
        for j in r:a[B-j,mid+j]=float(j==0)
        res[mid]=0
        d=solve(a,res)
        U-=(d-d[::-1])/2
    assert max(abs(res))<1.e-7
    from scipy.interpolate import CubicSpline
    width=2*brentq(lambda y:CubicSpline(x,U)(y)-1.5*np.pi,0,5)
    b=x*np.exp(-x*x)
    def inv(f):
        z=solve(band(U,f),b)
        return 1/np.vdot(b,z).real
    f=brentq(inv,.50 if v else .705,.675 if v else .79,xtol=1e-12)
    z=solve(band(U,f),b)
    z/=max(abs(z))
    residual=(np.exp(-1j*f*h)*delta(z,T)+np.exp(1j*f*h)*delta(z,T[::-1])-4*np.sin(f*h/2)**2*z-K*(np.cos(delta(U,P))*delta(z,P)+np.cos(delta(U,P[::-1]))*delta(z,P[::-1])))/h**2+K*(np.cos(U)+2*np.cos(2*U))*z
    assert max(abs(residual[free]))<1e-7
    return width,f
def legs(L,v,f):
    h=1/L
    def W(q):return 2*np.arcsin(np.sqrt(K*np.sin(q*h/2)**2+.75*K*h*h))/h
    def leg(m,s):
        q=brentq(lambda q:W(q)-s*v*q-m*f,0, min(38,L*2.0))
        vg=K*np.sin(h*q)/np.sin(h*W(q))
        return 1/(vg-s*v)
    return np.array([[leg(m,s) for s in (1,-1)] for m in (2,6)])
def row(L,dx):
    v=.36
    w0,f0=mode(L,0,dx)
    w,f=mode(L,v,dx)
    t0=legs(L,0,f0)
    t=legs(L,v,f)
    ratios=t0.sum(axis=1)*w0/(t.sum(axis=1)*w)
    R=t[1,0]+t[0,1]
    A=t[1,1]+t[0,0]
    return [L,dx,w0,f0,w/w0,f/f0,*ratios,2*(R-A)/(R+A),1-ratios[1]*f0/f]
if __name__=='__main__':
    with open('scales.csv','w') as out:
        wr=csv.writer(out)
        wr.writerow('L dx rest_width rest_freq width_ratio clock_ratio echo2 echo6 asymmetry clock_disagreement'.split())
        for dx in [.05,.025,.0125]:
            for L in [16,32,64,128,256,512,1024]:
                a=row(L,dx)
                print(*[round(t,10) for t in a])
                wr.writerow(a)
