import numpy as np
from math import pi
cnt=0; ratio=0.
for depth in range(1,9):
 Q=3**depth;j=np.arange(Q); allowed=np.ones(Q,dtype=bool);x=j.copy()
 for _ in range(depth):allowed &= x%3!=1;x//=3
 inc=allowed.astype(float)/(2**depth);f0=np.r_[0,np.cumsum(inc)[:-1]]
 assert abs(inc.sum()-1)<1e-14
 for n in range(1,depth+1):
  cover=2**n; mass=0.;length=(2/3)**n
  for M in (10,30,100,300,1000,3000,10000):
   for a in (-2.,-.3,.3,2.):
    for b in (-2.,0.,2.):
     ph=M*(a*j/Q+b*f0); step=M*(a/Q+b*inc)
     integ=np.sum(np.exp(1j*(ph+step/2))*np.sinc(step/(2*pi)))/Q
     s=pi/(M*abs(a));bound=2*s+2*(length+2*cover*s)+M*abs(b)*s*mass
     assert 2*abs(integ)<=bound+1e-10
     ratio=max(ratio,2*abs(integ)/bound);cnt+=1
print('PASS Cantor staircase covered-singularity oscillatory shift controls',cnt,'max ratio',ratio)
print('Adverse: f(q)=q,a=1,d=-1 has I_M=|I|, uncovered Lebesgue df.')
