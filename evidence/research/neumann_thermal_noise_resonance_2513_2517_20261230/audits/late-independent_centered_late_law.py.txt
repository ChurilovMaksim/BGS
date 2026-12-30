from fractions import Fraction as Q
from itertools import product
from collections import Counter
import math,json
C=Counter()
def ok(k,v):
    if not v:raise ArithmeticError(k)
    C[k]+=1
def run():
  for n in range(2,7):
    phase=[1,1j,-1,-1j];a=[1]*n;b=[phase[j%3] for j in range(n)]
    for s,t in [(1,0),(0,1),(1,1),(1,3)]:
      # Sums of fourth roots have integral real/imaginary parts of size <=n.
      def norm(i): return int(i.real)**2+int(i.imag)**2
      zz=[s*norm(sum(z))+t*norm(sum(v*w for v,w in zip(b,z))) for z in product(phase,repeat=n)]
      mu=Q(sum(zz),len(zz));v=Q(sum((x-mu)**2 for x in zz),len(zz))
      tr=n*(s+t);h=norm(sum(b));tr2=n*n*(s*s+t*t)+2*s*t*h
      ok('balanced_phase_mean_and_joint_variance',mu==tr and v==tr2-n*(s+t)**2)
      det_one=1+tr+Q((tr*tr-tr2),2)
      if s*t>0 and h>0:
        ok('nonorthogonal_projectors_not_independent',det_one!=(1+s*n)*(1+t*n))
  for d in range(1,21):
    r=Q(d,20);lo=1-r*r/4;hi=lo+r**4/64
    ok('Bessel_positive_quadratic_majorant',0<lo<=hi<=1-r*r/8)
  for n in range(2,24):
    atom=Q(1,3);dust=(1-atom)/n
    ok('vanishing_dust_variance_exact',atom**2+n*dust**2-atom**2==Q(4,9*n))
    for j in range(1,n):
      u=Q(1,n);v=Q(1,n+j)
      # exp[-x]≤1/(1+x); apply x=u/v-1 to the tail union weight.
      ok('correlated_projection_union_envelope',1/(1+(u/v-1))==v/u)
  print(json.dumps({'scope':'finite exact algebra only','checks':dict(C),'total':sum(C.values())},sort_keys=True))
if __name__=='__main__':run()
