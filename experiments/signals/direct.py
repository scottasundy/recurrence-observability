import numpy as np,csv
from run import force,unit,K
def test(v,f,D,h):
    # A moving Gaussian source at x=vt, plus two pickups at x=vt +/- D.
    # No input k, dispersion law or predicted time of arrival.
    nmax=10500
    origin=5100
    u=np.zeros(10201,dtype=np.int64)
    old=u.copy()
    obs=[]
    for n in range(nmax):
        r=origin+v*(n-4200)
        pos=r+np.array([-D,D])
        i=pos.astype(int)
        obs.append(unit*(u[i]+(pos-i)*(u[i+1]-u[i])))
        buf=old
        kick=force(u,K/256)
        if n<2100:
            j=int(r)
            sites=np.arange(j-7,j+9)
            kick[sites-1]+=1e-5*np.cos(h*f*(n-1050))*np.exp(-.5*((n-1050)/230)**2-.5*((sites-r)/1.3)**2)
        buf[1:-1]=2*u[1:-1]-old[1:-1]+np.rint(kick/unit).astype(np.int64)
        old,u=u,buf
    power=np.array(obs)**2
    t=np.arange(nmax)
    travel=t@power/power.sum(axis=0)-1050
    assert np.all(power[-200:].sum(axis=0)/power.sum(axis=0)<.001)
    return travel*f/(2*np.pi)
with open('direct.csv','w') as out:
    w=csv.writer(out)
    w.writerow('speed left2 right2 left6 right6 left_mixed right_mixed asymmetry_percent'.split())
    for r in csv.DictReader(open('summary.csv')):
        if r['L']!='16' or float(r['push']) not in (0,.35,.7):continue
        speed=float(r['speed']) if float(r['push']) else 0
        for v in ([speed,-speed] if float(r['push'])==.7 else [speed]):
            f=float(r['frequency'])
            D=64*float(r['width'])
            a,b=[test(v,f,D,h) for h in [2,6]]
            l,r2=b+a[::-1]
            row=[v,*a,*b,l,r2,200*(r2-l)/(r2+l)]
            w.writerow(row)
            out.flush()
            print(*[round(z,5) for z in row],flush=True)
