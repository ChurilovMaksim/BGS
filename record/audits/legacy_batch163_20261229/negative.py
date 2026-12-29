"""Deliberate invalid narrow identities must be rejected in both Python modes."""
from fractions import Fraction as F
import sys
def ck(x):
 if not x:raise ArithmeticError(sys.argv[1]+' rejected')
k=sys.argv[1]
if k=='insufficient_transport':
 p,k0,s=F(5),3,F(2)
 ck(s*(1-F(k0,p))+(k0-1)/p>=k0-1)
elif k=='echo_sign':
 # j=2 finite-difference degree plus oriented integration produces negative parity for epsilon=-1.
 ck((-1)**2==(-1)**3)
elif k=='coarse_IE':
 N=9;K=3;w=(3,6)
 ck(all(z%N==0 for z in w)==all(z%K==0 for z in w))
elif k=='raw_cardinality_after_F':
 N=9;K=3;h=N//K;d=2
 actual=sum((x,y)!=(0,0) for x in range(0,N,K) for y in range(0,N,K))
 ck(actual==h**d)
elif k=='drop_primitive_content':
 p=5;m=3;roots=sum(p*x*x%p**m==0 for x in range(p**m))
 ck(roots<=2*p**(m//2))
elif k=='too_short_cubic_cut':
 p=41;M=7;h=2
 ck(3*h>=M)
elif k=='omit_cayley_pole':
 # At a bare pole not occupied by actual eigenvalue, negative inertia jumps +rank.
 # Formula without pole correction would count -1 eigenvalue.
 ck(-1==0)
else:raise ValueError(k)
