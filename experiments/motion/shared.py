from run import Q,K,unit,force
import numpy as np,csv
L=16
x=np.arange(-420*L,420*L+1)
centers=np.array([-240,0,240])*L
u=np.zeros(len(x))
for c in centers:
    r=(x-c)/L
    u+=np.pi*(1+np.clip(r/4,-1,1))
    mid=c-x[0]
    a=u[mid-12*L:mid+12*L+1]
    for _ in range(35*L*L): a[1:-1]+=force(a/unit,K/L**2)
    u+=.022*r*np.exp(-.25*r*r)
u=np.rint(u/unit).astype(np.int64)
old=u.copy()
buf=u.copy()
h=np.array([Q//4,Q//2,3*Q//4])[None,:]+Q*np.arange(3)[:,None]
push=np.where(x[1:-1]<-120*L,-1.1,np.where(x[1:-1]>120*L,1.1,0))
data=[]
events=[[],[],[]]
with open('events.csv','w') as out:
    w=csv.writer(out)
    w.writerow(['observer','own_count','peak_width'])
    for n in range(180*L):
        if n%L==0:
            j=u.searchsorted(h)
            z=x[j-1]+(h-u[j-1])/(u[j]-u[j-1])
            widths=z[:,2]-z[:,0]
            data.append([n,*z[:,1],*widths])
            if len(data)>2:
                for i in range(3):
                    a,b,d=[r[4+i] for r in data[-3:]]
                    if a<b and b>=d:
                        events[i].append(n-L)
                        w.writerow([i,len(events[i]),b])
        kick=force(u,K/L**2)/unit
        if n<40*L: kick-=push*.6*(1-np.cos(2*np.pi*n/(40*L)))/(40*L)*.5*(u[2:]-u[:-2])
        buf[1:-1]=2*u[1:-1]-old[1:-1]+np.rint(kick).astype(np.int64)
        old,u,buf=u,buf,old
np.savetxt('shared.csv',data,delimiter=',',header='step,left,rest,right,width_left,width_rest,width_right',comments='')
for i,e in enumerate(events):
    ticks=[n for n in e if n>=60*L]
    a=np.array(data)[60:]
    print(i,len(ticks),np.polyfit(a[:,0],a[:,1+i],1)[0],np.polyfit(range(len(ticks)),ticks,1)[0])
