"""Independent exact grid-polarization, non-identical diagonal interpolations,
cyclic-shell estimates and dyadic seam controls for the common native response."""
from fractions import Fraction as Q
from collections import Counter
from math import floor,ceil
from itertools import product
import random,json
rg=random.Random(942163);ct=Counter()
# Four torsion eigenphases. Construct true matrix spectral character response
# by complex integers and take direct cross-products; compare only afterwards.
u=[(1,0),(0,1),(-1,0),(0,-1)]
for N in range(3,35):
 C=Counter(rg.randrange(4) for _ in range(N)); D=N*N-1; J=2*N+1
 pair=[sum(C[a]*C[(a+k)%4] for a in range(4)) for k in range(4)]
 vals=[[(sum(u[i*h%4][0] for h in range(j)),sum(u[i*h%4][1] for h in range(j))) for i in range(4)] for j in range(J)]
 def K(j,k):return Q(sum(pair[n]*sum(a*b for a,b in zip(vals[j][n],vals[k][n])) for n in range(4)),D*N)
 S=[K(j,j) for j in range(J)]
 for j in range(J):
  for k in range(j+1):
   assert 2*K(j,k)==S[j]+S[k]-S[j-k];ct['exact_two_time_spectral_products']+=1
 for j in range(J-1):
  t=Q(3,7);si=(1-t)*S[j]+t*S[j+1];ki=(1-t)**2*S[j]+2*t*(1-t)*K(j,j+1)+t*t*S[j+1]
  assert si-ki==t*(1-t)*S[1] and si>ki;ct['distinct_interpolation_diagonals']+=1
 bins=[rg.randrange(N) for _ in range(N)]; ns=Counter(bins);tot=sum(x*x for x in ns.values())
 for k in range(N):assert sum(n*ns[(i+k)%N] for i,n in ns.items())<=tot;ct['translated_shell_cauchy']+=1
 for h in range(1,3*N+1):
  z=h*h+sum(min(h*h,Q(N*N,d*d)) for d in range(1,N+1))
  assert z<=6*N*h;ct['exact_short_span_nh_bounds']+=1
# Deterministic interpolation across two adjacent small pieces: sqrt(a)+sqrt(b)
# <=sqrt(2(a+b)); after linear interpolation each coefficient length discharges
# its own square-root estimate.
for s in range(1,70):
 for t in range(s+1):
  a=Q(t,s);b=1-a
  assert a*a<=a and b*b<=b and 4*a*b<=(a+b)**2;ct['partial_seam_rational_guards']+=1
print(json.dumps(dict(**ct,status='PASS'),sort_keys=True))
