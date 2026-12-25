"""Python 3.10+. Run next to study.py. No third party packages."""
import runpy, contextlib, io, math
from collections import Counter,defaultdict
with contextlib.redirect_stdout(io.StringIO()) as log:
    base=runpy.run_path('study.py')
S,F,D,E,G,record=[base[k] for k in ('S','F','D','E','G','record')]
P={y:x for x,y in F.items()}
def ambiguous(keys):
    return sum(v for v in Counter(keys).values() if v>1)
def ahead(x,n):
    for _ in range(n): x=F[x]
    return x
def edge(x):
    return D[P[x]]!=D[x]
assert {x for x in S if edge(x)}==E
print('A. All initial states. Ambiguous with the following extra data')
R={x:record(x,True) for x in S}
for desc,extra in [('none',lambda x:0),('edge flag',edge),('previous map',lambda x:D[P[x]]),('full one-step history, two prior maps',lambda x:(D[P[x]],D[P[P[x]]]))]:
    print(desc,ambiguous((R[x],extra(x)) for x in S))
print('wait until next visible change in updates',sorted(Counter(next(k for k in range(1,13) if D[ahead(x,k)]!=D[x]) for x in S).items()))
print('sampling stride, reference edges in interval, net changes, intervals hiding >=1 edge')
for k in range(1,5):
    count=net=lost=0
    for x in S:
        y=x
        n=0
        for _ in range(k):
            y=F[y]
            n+=edge(y)
        count+=n
        net+=D[y]!=D[x]
        lost+=n>int(D[y]!=D[x])
    print(k,count,net,lost)
print('B. Memory. Event starts with m readings through current event')
pred={y:x for x,y in G.items()}
a={x:() for x in E}
for m in range(1,7):
    a={x:a[pred[x]]+(D[x],) for x in E}
    choices=defaultdict(set)
    for x in E: choices[a[x]].add(D[G[x]])
    print(m,'ambiguous states',ambiguous(a.values()),'states with multiple possible next event maps',sum(len(choices[a[x]])>1 for x in E))
print('C. Clocks. One shared gas per initial state. 36 updates cover all gas periods and all scan periods.')
# Index 0..2 is a row on the torus. Integer site of a uniform scanner.
# Log a tick when the local value differs from the preceding sample.
speeds=range(5)
paths=[[k*j//4%3 for k in range(37)] for j in speeds]
clocks=[('density',lambda d:d),('occupancy',lambda d:int(d>0))]
totals=[[0]*5 for _ in clocks]
for initial in S:
    x=initial
    for k in range(36):
        y=F[x]
        for j,path in enumerate(paths):
            b,c=D[x][path[k]],D[y][path[k+1]]
            for i,(_,sensor) in enumerate(clocks):
                totals[i][j]+=sensor(b)!=sensor(c)
        x=y
    assert x==initial
for (name,_),row in zip(clocks,totals):
    print(name,'speed, total, ticks per 100 resting ticks')
    for j,n in enumerate(row):
        print(j/4,n,round(100*n/row[0],6))
    assert all(4*n==(4-j)*row[0]+j*row[4] for j,n in enumerate(row))
# Independent comparison in a shared continuous plane with propagating signals.
# Each clock starts at its base and sends a circular front to the other endpoint.
# Arrivals immediately launch the return front. Fixed LAB arm length 1.
# Find arrival by distance to moving receiver minus expanding radius.
def travel(v,dx,dy):
    lo,hi=0.,1.
    def gap(t): return math.hypot(dx+v*t,dy)-t
    while gap(hi)>0: hi*=2
    for _ in range(65):
        mid=(lo+hi)/2
        if gap(mid)>0: lo=mid
        else: hi=mid
    return hi
print('D. Common signal field. speed, transverse, parallel, SR target per 100')
for v in (0,.25,.5,.75,.8,.95):
    rates=[200/(travel(v,x,y)+travel(v,-x,-y)) for x,y in [(0,1),(1,0)]]
    target=100*math.sqrt(1-v*v)
    print(v,*[round(a,6) for a in rates+[target]])
    assert abs(rates[0]-target)<1e-9 and abs(rates[1]-100*(1-v*v))<1e-9
print('E. Check full partitions and detector delay')
def partition(keys):
    groups=defaultdict(set)
    for x in S: groups[keys(x)].add(x)
    return {frozenset(g) for g in groups.values()}
assert partition(lambda x:(edge(x),R[x]))==partition(lambda x:record(x,False))
print('One flag + change stream recovers identical full-record classes for all starts')
# Is the flag available from just the current reading?
for label,obs in [('map',lambda x:D[x]),('one site',lambda x:D[x][0])]:
    options=defaultdict(set)
    for x in S: options[obs(x)].add(edge(x))
    print(label,'states with uncertain global flag from current sample',sum(len(options[obs(x)])>1 for x in S))
# Difference between the onset of the known pulse and a first measurable divergence.
def delay(x,y,sensor):
    seen=set()
    k=0
    while (x,y) not in seen:
        seen.add((x,y))
        if sensor(x)!=sensor(y): return k
        x,y=F[x],F[y]
        k+=1
    return 'never'
for name,sensor in [('all densities',lambda x:D[x]),('pulse site',lambda x:D[x][0]),('adjacent site',lambda x:D[x][1])]:
    print(name,'delay counts',Counter(delay(x,base['flip'](x,0),sensor) for x in sorted(S) if base['flip'](x,0)!=x))
