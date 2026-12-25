"""Python 3.10+ standard library. Run python study.py. No files required.
Independent HPP implementation following Scott Sundy's recurrence-dynamics-study
https://github.com/scottasundy/recurrence-dynamics-study
State = sorted tuple of four occupied channels, 4*site+direction (N,E,S,W).
"""
from itertools import combinations
from collections import Counter
from math import hypot,sqrt
V=[(0,-1),(1,0),(0,1),(-1,0)]
def allowed(x):
    d=[i%4 for i in x]
    return d.count(0)==d.count(2) and d.count(1)==d.count(3)
def density(x):
    return tuple(sum(i//4==j for i in x) for j in range(9))
def flip(x,j):
    dirs={i%4 for i in x if i//4==j}
    if dirs in ({0,2},{1,3}):
        return tuple(sorted(i^1 if i//4==j else i for i in x))
    return x
def move(i):
    j,d=divmod(i,4)
    u,v=V[d]
    return 4*(3*((j//3+v)%3)+(j%3+u)%3)+d
def advance(x):
    for j in range(9):
        x=flip(x,j)
    return tuple(sorted(map(move,x)))
S=set(filter(allowed,combinations(range(36),4)))
F={x:advance(x) for x in S}
assert len(S)==9153 and set(F.values())==S
D={x:density(x) for x in S}
cycles=[]
left=S.copy()
while left:
    x=min(left)
    orbit=[]
    while x in left:
        left.remove(x)
        orbit.append(x)
        x=F[x]
    assert x==orbit[0]
    cycles.append(orbit)
print('Physical cycles by length',sorted(Counter(map(len,cycles)).items()))
def period(word):
    return next(k for k in range(1,len(word)+1) if word==word[k:]+word[:k])
def record(x,event):
    # Compare infinite periodic records using their shortest repeating words.
    y=x
    a=[]
    while True:
        if not event or not a or D[y]!=a[-1]:
            a.append(D[y])
        y=F[y]
        if y==x: break
    if event and len(a)>1 and a[0]==a[-1]: a.pop()
    return tuple(a[:period(a)])
for event in (False,True):
    groups=Counter(record(x,event) for x in S)
    counts=Counter(groups.values())
    print('Changes only' if event else 'Every update',len(groups),'classes. Size -> count',sorted(counts.items()))
    assert counts==({1:8793,2:162,4:9} if event else {1:9099,2:27})
# Event graph. Only states entered through a density change occur as event starts.
# Traverse graph edges until a new label appears. No durations on resulting edges.
E={F[x] for x in S if D[x]!=D[F[x]]}
G={}
for x in E:
    y=F[x]
    while D[y]==D[x]: y=F[y]
    G[x]=y
assert set(G.values())==E
stats=Counter()
example=None
for o in cycles:
    a=[x for x in o if x in E]
    assert a and all(G[x]==y for x,y in zip(a,a[1:]+a[:1]))
    w=[D[x] for x in a]
    stats[len(o),len(a),period(w)]+=1
    if len(a)<len(o) and example is None: example=o
print('Physical length, event length, observed word period -> cycles',sorted(stats.items()))
print('One example (site densities in row order)', [''.join(map(str,D[x])) for x in example])
print('Cycles invisible at site 0',sum(len({D[x][0] for x in o})==1 for o in cycles))
print('Cycles with repeated density before physical return',sum(len({D[x] for x in o})<len(o) for o in cycles))
print('Cycles with repeated density at distinct event starts',sum(len({D[x] for x in o if x in E})<sum(x in E for x in o) for o in cycles))
# One detector pulse at site zero. Copy density, then rotate an isolated
# opposed pair by 90 degrees, once. Compare identical initial conditions.
# Counterfactuals evolve under the same ordinary update after the pulse.
pairs=[(x,flip(x,0)) for x in S if x!=flip(x,0)]
assert all(y in S and D[x]==D[y] and flip(y,0)==x for x,y in pairs)
print('Pulse-affected initial states',len(pairs),'of',len(S))
for k in range(13):
    diff=[sum(abs(a-b) for a,b in zip(D[x],D[y]))/8 for x,y in pairs]
    print('Updates, different density maps, mean and max displaced fraction conditional on pulse acting',k,sum(d>0 for d in diff),round(sum(diff)/len(diff),6),max(diff))
    pairs=[(F[x],F[y]) for x,y in pairs]
# Transverse light-clock geometry. Units are one mirror spacing.
# Solve h = hypot(1,beta*h) by bisection, h = lab path per moving half-tick.
for beta in [0,.6,.8,.99]:
    lo,hi=1.,100.
    for _ in range(80):
        h=(lo+hi)/2
        if hypot(1,beta*h)>h: lo=h
        else: hi=h
    assert abs(1/h-sqrt(1-beta**2))<1e-12
    print('Speed/c, moving ticks per 100 lab ticks',beta,round(100/h,6))
# Matched comparison with an observer starting precisely at a visible change.
for event in (False,True):
    c=Counter(record(x,event) for x in E)
    print('Event starts',len(E),'changes only?',event,'ambiguous',len(E)-sum(v==1 for v in c.values()),'class sizes',sorted(Counter(c.values()).items()))
# Finite internal memory on closed histories: previous m observations via inverse edges.
def memory_classes(graph,m):
    pred={y:x for x,y in graph.items()}
    tokens={x:() for x in graph}
    for _ in range(m):
        tokens={x:tokens[pred[x]]+(D[x],) for x in graph}
    return len(set(tokens.values()))
print('Distinct memory records for lengths 1..6', [memory_classes(G,m) for m in range(1,7)])
# Equality of partitions, stronger than matching counts
def partition(keys):
    b={}
    for x in E: b.setdefault(keys(x),set()).add(x)
    return {frozenset(v) for v in b.values()}
assert partition(lambda x:record(x,False))==partition(lambda x:record(x,True))
print('Identical event-start partitions confirmed')
