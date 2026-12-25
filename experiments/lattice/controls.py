"""Frequency consistency of two scalar modes with a shared or mismatched limiting speed.
Mass mixing kept fixed in scaled coordinates. Boost uses the first field's speed."""
from waves import *
def frequencies(q,L,c2):
    # physical frequencies times L. Nearest-neighbor matrix with coupled on-site terms.
    X=4*L**2*np.sum(np.sin(q/(2*L))**2,axis=-1)
    a=K*X+.48
    b=c2**2*X+.92
    gap=np.hypot(a-b,2*.13)
    E=np.stack([(a+b-gap)/2,(a+b+gap)/2],axis=-1)
    return 2*L*np.arcsin(np.sqrt(E)/(2*L))
with open('fields.csv','w') as out:
    w=csv.writer(out);w.writerow(['c2','L','mode','max_boost_residual'])
    p=4*directions()
    for c2 in [.4,.404]:
        for L in [16,32,64,128,256,512,1024]:
            for mode in [0,1]:
                f=frequencies(p,L,c2)[:,mode]
                fb=(f-.6*.4*p[:,0])/.8
                pb=p.copy()
                pb[:,0]=(p[:,0]-.6*f/.4)/.8
                w.writerow([c2,L,mode,max(abs(frequencies(pb,L,c2)[:,mode]/fb-1))])
# Same rule as the weak-wave model. Check second and fourth moments and stability.
with open('moments.csv','w') as out:
    w=csv.writer(out);w.writerow(['rule','Mxx','Myy','Mzz','Mxxxx','Mxxyy','fourth_defect','upper_bound'])
    for r in rules:
        M=sum(a*np.outer(b,b) for b,a in bonds(r))
        s=sum(a*b[0]**4 for b,a in bonds(r))
        t=sum(a*b[0]**2*b[1]**2 for b,a in bonds(r))
        top=K*(3/16**2+4*sum(max(a,0) for b,a in bonds(r)))
        assert top<4
        w.writerow([r,*np.diag(M),s,t,s-3*t,top])
