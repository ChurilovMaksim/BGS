#!/usr/bin/env python3
from fractions import Fraction as F
from math import comb,factorial
from collections import Counter
import json,mpmath as mp
mp.mp.dps=75;u=F(5,41);C=Counter(); ms=lambda r:mp.mpf(r.numerator)/r.denominator
def ck(b,k):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def w(v):return 16*max(0,1-4*abs(F(3,2)-v))**2
cs={}; full=F(0)
for j,rho in zip(range(11,15),[6032,5551,5036,4489]):
 bmax=j*u/25;bmin=j*u/50;x=bmax*u
 c=(1-bmax/82)*8*u*(1-x)*(1-(j+6)*x/2)*(1-F(7,2)*(j-1)*x/(1-x))-F(15,164)-F(44,7)*F(39,10**6)/bmin
 cs[j]=str(c); ck(c>F(rho,10000),'exact_threshold'); ck(0<x<F(1,120) and F(7,2)*(j-1)*x/(1-x)<1,'alternating_main_term');full+=w(j*u)*(1-bmax/41)*c*c
 for h in range(13):
  b=bmin+(bmax-bmin)*F(h,12);R=mp.exp(-ms(b*u)/2); den=[(-R)**s*comb(8,s) for s in range(9)];num=[(-1)**s*R**(8-s)*comb(8,s) for s in range(9)]; cc=[]
  for l in range(j+1):
   cc.append((num[l] if l<9 else 0)-sum(den[s]*cc[l-s] for s in range(1,min(8,l)+1)))
  low=mp.exp(-ms(b)/82)*abs(cc[j])-mp.sqrt(j)*ms(b)/41-2*mp.pi*mp.mpf(39)/10**6
  ck(low/ms(b)>ms(c),'independent_recurrence_through_common_times');
ck(full>F(62186,10000)>F(31,5),'exact_canonical_lower');
for n in range(1,34):
 N=41**n; T=5*N//41;q=(N-1)//4
 ck(N-8*T==N//41 and N%4==1,'residual_rank_and_Haar_tower');
 H=F(512,N**3)*(F(q*(q-1)*(2*q-1),6)+F(3,4)*q*(q-1)+F(9,16)*q)
 ck(F(8,3)-H==F(128*q+8,3*N**3),'exact_finite_haar_gap');
 for b,k in [(F(1,100),30),(F(1,2),20)]:
  xx=F(80,41)+b*(1+F(1,N)); lo=sum((-xx)**h/factorial(h) for h in range(18)); out=256*F(96415,100000)**2*lo
  ck(out>k,'finite_tower_strict_global')
for N in [41,165,329,501]:
 q=(N-1)//4; ck(sum(w(F(m,N)) for m in range(1,2*N+1))/N==F(512,N**3)*sum((F(h)+F(3,4))**2 for h in range(q)),'direct_haar_clock_sum')
print(json.dumps({'counts':dict(sorted(C.items())),'four_clock_lower':str(full),'decimal_lower':float(full),'individual_constants':cs},sort_keys=True,indent=2))
