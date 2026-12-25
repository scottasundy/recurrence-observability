import csv,numpy as np
from scipy.signal import find_peaks
signal=list(csv.DictReader(open('signal.csv')))
with open('comparison.csv','w') as out:
    w=csv.writer(out)
    w.writerow('L push speed_fraction width_ratio clock_ratio target peak_count peak_ratio rms_over_amplitude'.split())
    for r in csv.DictReader(open('summary.csv')):
        if int(r['sharp']): continue
        L=int(r['L'])
        p=float(r['push'])
        c=float(next(z['effective_speed'] for z in signal if int(z['L'])==L and z['mode']=='1'))
        v=abs(float(r['speed']))/c
        a=float(r['amplitude'])
        t,x,d=np.loadtxt('track_%d_%g.csv'%(L,p),skiprows=61,delimiter=',').T
        idx=find_peaks(d,prominence=a)[0]
        if len(idx)>2:
            peaks=t[idx]+L*.5*(d[idx-1]-d[idx+1])/(d[idx-1]-2*d[idx]+d[idx+1])
            per=np.polyfit(np.arange(len(idx)),peaks,1)[0]
        else: per=np.nan
        if p==0: base=per
        row=[L,p,v,float(r['width_ratio']),float(r['clock_ratio']),np.sqrt(1-v*v),len(idx),base/per,float(r['rms'])/a]
        if L==32: assert abs(row[4]-row[7])<.005
        w.writerow(row)
        print(*[round(i,5) for i in row])
