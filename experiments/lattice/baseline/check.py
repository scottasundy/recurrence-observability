from study import *
import math
d=np.loadtxt('scales.csv',delimiter=',',skiprows=1)
a=d[-7:]
print('exponents',np.polyfit(np.log(a[-4:,0]),np.log(a[-4:,-2:]),1)[0])
print('coeffs',a[-1,-2:]*1024**2)
assert max(abs(a[:,4:]-d[-14:-7,4:]).ravel())<1e-8
with open('limits.csv','w') as out:
    wr=csv.writer(out)
    wr.writerow('L rest_width_sites stepsize_over_onsite fixed_band_asymmetry'.split())
    for L,dx,w,*_ in a[1:]:
        def delay(s,m):
            W=lambda k:2*np.arcsin(np.sqrt(K*np.sin(k/2)**2+.75*K/L**2))
            k=brentq(lambda k:W(k)-s*.36*k-m*.7459/32,0,1.5)
            return 1/(K*np.sin(k)/np.sin(W(k))-s*.36)
        R=delay(1,6)+delay(-1,2)
        A=delay(-1,6)+delay(1,2)
        row=[int(L),w*L,2*np.pi/2**36*L**2/K,2*(R-A)/(R+A)]
        print(row)
        wr.writerow(row)
for eps in (1.e-3,1.e-6,1.e-9,1.e-12,1.e-18):
    print(eps,math.ceil(math.sqrt(28/eps)))
