import sys
from fractions import Fraction as F
from itertools import product
def demand(q):
 if not q:raise ArithmeticError('counterexample to '+sys.argv[1])
k=sys.argv[1]
if k=='small_K_alias':
 K=9;r=(0,1,-1,6,-6,7,-7,8,-8)
 target=(1,-1%K)
 cand=[(a,d) for a,d in product((-1,1),r) if ((-3*a+4*d)%K,-a%K)==target]
 demand(cand==[(1,1)])
elif k=='unit_bracket_needed':
 # det 3 mod21 nonunit yet Weyl bracket phase e21(3)-1 is nonzero.
 from math import gcd
 n=21;det=3; demand((det%n!=0)==(gcd(det,n)==1))
elif k=='zero_kick_gap':
 # N=121,K=11: two Weyls have symplectic product 4h²≡0.
 N=121;K=11;h=N//K; demand((4*h*h)%N!=0)
elif k=='charge_always_absent':
 # determinant tensor of degree N has charge N; center acts trivially.
 N=11;p=N;q=0;demand((p-q)%N!=0)
elif k=='identical_dimensions_independent':
 # synchronous equal data produce equal matrix entries, not independent Haar.
 a,b=2,2;demand((a-b)**2>0)
elif k=='raw_hessian':
 # dropping ordinary half shift changes the q-Hessian at the origin;
 # q second derivative of r(p-shift removed) is 98 rather than 2.
 demand(-49+F(98,10)+F(98,100)*F(-3,5)==-F(9803,250))
elif k=='lamp_zero_implies_identity':
 # E=[[0,0],[1,0]], B=SES^-1. [B,E] diag ±16 and lower entry nonzero.
 B=(12,-16,9,-12);E=(0,0,1,0)
 def mul(a,b):
  p,q,r,s=a;x,y,z,w=b
  return(p*x+q*z,p*y+q*w,r*x+s*z,r*y+s*w)
 A=mul(B,E);C=mul(E,B);demand(A==C)
elif k=='threshold_requires_squared':
 # t=N^-3/4 gives Nt→∞ but Nt²→0: d=1 resolved.
 # for N=L^4: t=L^-3, N*t=L, N*t²=L^-2.
 L=100;N=L**4;t=F(1,L**3);demand(N*t>1 and N*t*t>1)
else:raise ValueError(k)
raise RuntimeError('mutant unexpectedly accepted')
