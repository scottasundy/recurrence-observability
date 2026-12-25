from pathlib import Path
import numpy as np,csv
src=Path('run.py').read_text().split("if __name__")[0]
src=src.replace('run(L,push,sharp=False)','run(L,push,m,sharp=False)').replace('-110*L,145*L','-110*L*m,145*L*m').replace("'track'","'box'+str(m)")
exec(src)
with open('size.csv','w') as out:
    w=csv.writer(out)
    w.writerow(['sites','push','speed','width','frequency','max_trace_difference'])
    for p in (0,1.1):
        for m in (1,2,4,8):
            v,d,f,*_=run(16,p,m)
            a=np.loadtxt('box%d_16_%g.csv'%(m,p),delimiter=',',skiprows=1)
            if m==1: base=a
            row=[255*16*m+1,p,v,d,f,np.max(abs(a-base))]
            w.writerow(row)
            print(row,flush=True)
