from rules import *
import csv
rules=['axis','face','cube','space4','both4','biased']
def directions(N=4096):
    i=np.arange(N)
    z=(2*i+1)/N-1
    t=i*np.pi*(3-np.sqrt(5))
    x=np.sqrt(1-z*z)
    return np.vstack([np.stack([x*np.cos(t),x*np.sin(t),z],axis=1),np.eye(3),[1,1,0]/np.sqrt(2),np.ones(3)/np.sqrt(3)])
def W(rule,q,L):
    return 2*L*np.arcsin(np.sqrt(spectrum(rule,q/L,L))/2)
def sweep():
    n=directions()
    with open('waves.csv','w') as out:
        w=csv.writer(out)
        w.writerow('rule L q speed_fraction frequency_spread max_frequency_error max_boost_residual max_fixed_k_error'.split())
        for rule in rules:
            for L in (16,32,64,128,256,512,1024):
                fixed=W(rule,n*L,L)/(np.sqrt(K*(3+L**2)))-1
                for q in (2,4,8):
                    p=q*n
                    f=W(rule,p,L)
                    ref=np.sqrt(K*(q*q+3))
                    for beta in (.3,.6,.8):
                        gam=1/np.sqrt(1-beta**2)
                        err=np.zeros(len(n))
                        for j in range(3):
                            fb=gam*(f-beta*np.sqrt(K)*p[:,j])
                            pb=p.copy()
                            pb[:,j]=gam*(p[:,j]-beta*f/np.sqrt(K))
                            err=np.maximum(err,abs(W(rule,pb,L)/fb-1))
                        w.writerow([rule,L,q,beta,np.ptp(f)/ref,max(abs(f/ref-1)),max(err),max(abs(fixed))])
# Independent real-space propagation, no Fourier coefficients used in updates.
def direct(rule,N=40,L=16):
    rng=np.random.default_rng(548)
    u=rng.normal(size=(N,N,N));u/=np.std(u)
    old=u.copy()
    axis=(0,1,2)
    def op(a):
        val=3/L**2*a
        for b,w in bonds(rule):
            val+=w*(2*a-np.roll(a,b,axis)-np.roll(a,-b,axis))
        return K*val
    grid=np.stack(np.meshgrid(*([2*np.pi*np.fft.fftfreq(N)]*3),indexing='ij'),axis=-1)
    A=spectrum(rule,grid,L)
    assert A.min()>0 and A.max()<4
    f=np.arccos(1-A/2)
    init=np.fft.fftn(u)
    err=0.
    for i in range(1,65):
        B=op(u)
        if rule=='both4': B-=op(B)/12
        old,u=u,2*u-old-B
        if i in (1,16,32,64):
            pred=init*np.cos((i+.5)*f)/np.cos(f/2)
            err=max(err,np.linalg.norm(np.fft.fftn(u)-pred)/np.linalg.norm(pred))
    assert err<1e-10
    return [rule,N,L,A.min(),A.max(),err]
if __name__=='__main__':
    sweep()
    with open('direct3d.csv','w') as out:
        w=csv.writer(out);w.writerow('rule side L min_symbol max_symbol max_relative_l2'.split())
        for r in rules:
            row=direct(r);print(row);w.writerow(row)
