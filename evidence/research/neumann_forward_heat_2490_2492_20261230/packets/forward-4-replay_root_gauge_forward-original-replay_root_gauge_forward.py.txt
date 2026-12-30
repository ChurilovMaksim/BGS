import numpy as np
import math
rng=np.random.default_rng(20261230)
count=0;tvchecks=0;ratio=0;shiftchecks=0
for n in [21,41,97,211]:
 h=2*np.pi/n
 for L in [2.,5.,8.]:
  if h*L>1: continue
  for _ in range(10):
   th=rng.uniform(-np.pi,np.pi,n)
   if _%3==0:th[:n//4]=0
   root=np.linspace(0,n,30000,endpoint=False)
   a=2/h*np.tan((th[None,:]-h*root[:,None])/2)
   F=a/(1+a*a)
   yt=np.where(abs(a)>L,F,0).sum(axis=1)
   # exact per-label TV integral + jumps = 4 f(L) for L>=1 (two monotone tails, two jumps)
   bound=4*L/(1+L*L)
   # discrete sum TV underestimates exact TV
   tv=np.abs(np.diff(yt,append=yt[0])).sum()/n
   assert tv<=bound+1e-8;tvchecks+=1
   for s in [.2,1.1]:
    xx=root+s*yt
    for k in [1,3,7]:
     g=np.exp(2j*np.pi*k*xx/n)
     # root integral small quadrature residual; bound from BV
     assert abs(g.mean())<=s*bound+1e-3;count+=1
   # direct compact ratio compensated log identity on several roots
   for j in [17,241,970]:
    aa=a[j];far=aa[abs(aa)>L];z=.1+.4j;w=-.2-.5j
    lhs=np.sum(np.log(1-z/far)-np.log(1-w/far)) if len(far) else 0
    e=lhs+(z-w)*np.sum(far/(1+far*far))
    assert abs(e)<=3*np.sum(1/(far*far))+1e-12;ratio+=1
    u=.31;loc=aa[abs(aa)<=L]
    actual=2/h*np.tan(np.arctan(h*loc/2)-h*u/2)
    assert np.max(np.abs(actual-(loc-u)),initial=0)<=h*h*(1+L*L)*3
    shiftchecks+=len(loc)
print({'BV_tail_cases':tvchecks,'pushforward_Fourier_cases':count,'far_ratio_cases':ratio,'local_shift_nodes':shiftchecks})
