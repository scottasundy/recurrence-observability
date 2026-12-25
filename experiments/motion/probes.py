import numpy as np,csv
from run import force,unit,Q,K
def mode(L,m):
    N=256
    k=2*np.pi*m/N
    shape=np.cos(k*np.arange(N))
    u=np.rint(.0005*shape/unit).astype(np.int64)
    old=u.copy()
    a=[]
    for _ in range(400):
        a.append(shape@u)
        old,u=u,2*u-old+np.rint(force(np.pad(u,1,mode='wrap'),K/L**2)/unit).astype(np.int64)
    a=np.array(a)
    b=a[1:-1]
    omega=np.arccos((b@(a[2:]+a[:-2]))/(2*(b@b)))
    return k,omega
with open('signal.csv','w') as out:
    w=csv.writer(out)
    w.writerow('L mode k omega gap effective_speed'.split())
    for L in (4,8,16,32):
        gap=mode(L,0)[1]
        for m in (1,2,4,8,16,32,64,96):
            k,f=mode(L,m)
            c=np.sqrt(f*f-gap*gap)/k
            w.writerow([L,m,k,f,gap,c])
            if m in (1,64): print(L,m,c)
# Finite-state check. Same nearest-neighbor rule with coarse quantization.
B=8
x=np.arange(B**3)
a=np.column_stack([x//64,x//8%8,x%8])
u=np.pad(a,((0,0),(1,1)),mode='wrap')*(2*np.pi/B)
z=u[:,1:-1]
kick=np.rint((K*np.diff(np.sin(np.diff(u,axis=1)),axis=1)-K/16*(np.sin(z)+np.sin(2*z)))*B/(2*np.pi)).astype(int)
s=np.arange(B**6)
now=s%512
f=now*512+((2*a[now]-a[s//512]+kick[now])%B)@np.array([64,8,1])
assert len(np.unique(f))==len(f)
from collections import Counter
used=np.zeros(len(f),bool)
hist=Counter()
for i in s:
    if used[i]: continue
    j=i
    path=[]
    while not used[j]:
        path.append(j%512)
        used[j]=True
        j=f[j]
    assert j==i
    hist[(len(path),int(len(set(path))<len(path)))]+=1
print('cycles, max period, cycles repeating visible angles early',sum(hist.values()),max(hist)[0],sum(n for (p,r),n in hist.items() if r))
with open('cycles.csv','w') as out:
    w=csv.writer(out)
    w.writerow(['period','early_repeat','cycles'])
    for (p,r),n in sorted(hist.items()): w.writerow([p,r,n])
