from itertools import product
import numpy as np
K=.16
def bonds(rule):
    for b in product((-1,0,1),repeat=3):
        s=sum(abs(i) for i in b)
        if not s or next(i for i in b if i)<0:continue
        w={'axis':(1,0,0),'face':(1/3,1/6,0),'cube':(4/9,1/9,1/36),
           'space4':(4/3,0,0),'both4':(4/3,0,0),'biased':(1,0,0)}[rule][s-1]
        if rule=='biased' and b[2]: w*=1.1
        if w: yield np.array(b),w
        if rule in ('space4','both4') and s==1:yield 2*np.array(b),-1/12
def project(rule,d):
    a={}
    for b,w in bonds(rule):
        j=abs(sum(b[:d]))
        if j:a[j]=a.get(j,0)+w
    return [(j/np.sqrt(d),w) for j,w in a.items()]
def spectrum(rule,k,L):
    A=K*(3/L**2+sum(4*w*np.sin(np.sum(k*b,axis=-1)/2)**2 for b,w in bonds(rule)))
    return A*(1-A/12) if rule=='both4' else A
