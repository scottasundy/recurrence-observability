import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks
with open('checks.csv','w') as out:
    wr=csv.writer(out)
    wr.writerow(['speed','peak_clock_ratio','spring_speed','spring_length_ratio','spring_clock_ratio'])
    for r in csv.DictReader(open('field.csv')):
        if float(r['spacing'])!=.0125: continue
        v=float(r['speed'])
        t,c,w=np.loadtxt('trace_0.0125_%g.csv'%float(r['push']),delimiter=',',skiprows=1).T
        t,w=t[t>=36],w[t>=36]
        idx=find_peaks(w,prominence=.002)[0]
        assert len(idx)>=6
        tp=t[idx]+.05*(w[idx-1]-w[idx+1])/(w[idx-1]-2*w[idx]+w[idx+1])
        period=np.polyfit(np.arange(len(tp)),tp,1)[0]
        if float(r['push'])==0: p0=period
        assert abs(p0/period-float(r['clock_ratio']))<.003
        # Equal masses, rest separation 1, stiffness 1.5. Same force per mass.
        def rhs(t,q):
            x,y,a,b=q
            drive=v/24*(1-np.cos(2*np.pi*t/24)) if t<24 else 0.
            tension=1.5*(y-x-1)
            return a,b,drive+tension,drive-tension
        time=np.arange(0,100,.01)
        x,y,a,b=solve_ivp(rhs,(0,100),[-.51,.51,0,0],t_eval=time,rtol=1e-10,atol=1e-12,max_step=.05).y[:,3600:]
        z=y-x
        length=(max(z)+min(z))/2
        per=np.mean(np.diff(find_peaks(z)[0]))
        if float(r['push'])==0: s0=per
        assert abs(length-1)<.0001 and abs(s0/per-1)<.001
        row=[v,p0/period,np.mean((a+b)/2),length,s0/per]
        print(*[round(i,6) for i in row])
        wr.writerow(row)
