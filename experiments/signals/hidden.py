from probes import f,s
import csv,numpy as np
# f is a permutation. Retain only entries where site 0 just changed.
label=s%512//64
P=np.argsort(f)
E=s[label!=label[P]]
prev=P[E].copy()
gap=np.ones(len(E),dtype=int)
while True:
    same=label[prev]==label[P[prev]]
    if not same.any():break
    prev[same]=P[prev[same]]
    gap[same]+=1
pred=np.searchsorted(E,prev)
assert np.array_equal(np.sort(pred),np.arange(len(E)))
# Recover PREVIOUS gap after current change using only symbols up to now.
z=label[E]
with open('hidden.csv','w') as out:
    w=csv.writer(out)
    w.writerow('events groups starts_resolved resolved_hidden_repeats total_hidden_repeats'.split())
    for m in range(1,2000):
        g=z.max()+1
        lo=np.full(g,gap.max())
        hi=np.zeros(g,dtype=int)
        np.minimum.at(lo,z,gap)
        np.maximum.at(hi,z,gap)
        ok=lo[z]==hi[z]
        row=[m,g,ok.sum(),(ok&(gap>1)).sum(),(gap>1).sum()]
        w.writerow(row)
        if m in (1,2,4,8,16,32,64): print(row)
        nxt=np.unique(z[pred]*8+label[E],return_inverse=True)[1]
        if nxt.max()==z.max():
            print('stable',row,len(E),gap.max(),gap.sum())
            break
        z=nxt
