import numpy as np
from numpy.polynomial import polynomial as p
from math import gamma,sqrt
cases=0; mx=0
for N in (41,41**2,41**3,41**4,41**5):
 h=N**-1; ws=N**(-.4); wn=h/ws; ell=N**(-.23)
 for a in (-3,-1,0,1,3):
  for b in (-2,0,2):
   c=np.array([1.+0j])
   for k in range(1,9):
    c=p.polyadd(1j*wn*p.polyder(c),p.polymul(c,[0,b*ell*ws-1j*wn,a*ws*ws]))
    d=p.polymul(c,c.conj());sq=sum((z.real*gamma((r+1)/2)/sqrt(np.pi)) for r,z in enumerate(d) if r%2==0)
    assert sq>=-1e-20
    norm=sqrt(max(0,sq)); ratio=norm/wn**k
    assert ratio < (30*k)**k
    mx=max(mx,ratio**(1/k)); cases+=1
print('PASS nonlinear canonical shear Gaussian polynomial moments',cases,'max kth root scaled norm',mx)
from fractions import Fraction as Q
b=Q(99,100); assert Q(57,100)*b>Q(55,100) and Q(8,10)*b>Q(55,100)
assert Q(4,10)+Q(23,100)>Q(6,10)>Q(57,100)>Q(55,100)
assert Q(42,100)+Q(561,1000)<1
print('PASS exact scale margin guards')
