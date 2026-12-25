from pathlib import Path
import pandas as pd
import numpy as np
def load(f):return pd.read_csv(f+'.csv')
assert np.allclose(load('baseline/scales'),load('old'),atol=1.e-10,rtol=1.e-8)
a,b=load('slab4_summary'),load('slab6_summary')
assert len(a)==len(b)==6
delta=np.max(abs(a.clock_measured-b.clock_measured))
print('Maximum clock-ratio shift between slab runs',delta)
assert delta<.0001
for tab in [a,b]:
    assert (abs(tab.clock_measured-tab.clock_profile)<.0002).all()
    assert (abs(tab.width_measured-tab.width_profile)<.0004).all()
    assert (tab.transverse_spread<1e-4).all()
wave=load('waves')
assert len(wave)==6*7*3*3
assert (load('direct3d').max_relative_l2<1e-10).all()
w=load('wave_summary').set_index('rule')
for r,n in zip(['axis','face','cube','space4','both4','biased'],[2,2,2,2,4,0]):
    assert abs(w.loc[r,'power_boost']-n)<.02
wall=load('wall_summary')
assert len(wall)==15
assert np.max(abs(wall.power_asym-2))<.02 and np.max(abs(wall.power_clock-2))<.02
f=load('fields')
assert f[(f.c2==.4)&(f.L==1024)].max_boost_residual.max()<3e-6
assert f[(f.c2>.4)&(f.L==1024)].max_boost_residual.max()>.01
p=wave.groupby(['rule','L']).max_boost_residual.max().unstack('rule')
p.to_csv('worst.csv')
print('Worst over all tested directions, 3 speeds, axes and wave numbers')
print(p.to_string())
for r in p:
    print(r,'first passing scale for 1e-3, 1e-6, 1e-9',*[next((L for L in p.index if (p.loc[L:,r]<e).all()),'none') for e in (.001,1.e-6,1.e-9)])
print('All numerical checks passed.')
