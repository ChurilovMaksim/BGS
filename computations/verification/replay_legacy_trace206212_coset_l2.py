if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd
from sympy import Poly,cyclotomic_poly,symbols
z=symbols('z')
# Independent exact coset algebra with Gaussian rational weights (two real integer arrays).
# Norm counts in split and inert odd prime fields.
for p in (3,5,7,11,17,23,41):
 eps=1 if any(x*x%p==2 for x in range(p)) else -1
 N=Counter((x*x-2*y*y)%p for x,y in product(range(p),repeat=2))
 assert N[0]==p+(p-1)*eps and all(N[u]==p-eps for u in range(1,p))
 assert sum(n*n for n in N.values())==p**3+p*p-p
 # real W enough for exact scalar cross-term test; choose nonuniform weights including negative
 W=[F((u*u+3*u)%11-5,7) for u in range(p)]
 Z=sum(W);de=[w-Z*N[u]/p**2 for u,w in enumerate(W)]
 assert sum(de)==0 and sum(N[u]*de[u] for u in range(p))==eps*p*de[0]
 expected=Z*Z*(F(1,p)-F(1,p*p))+2*eps*Z*de[0]+p*sum(v*v for v in de)
 assert expected==p*sum(v*v for v in W)-Z*Z
 print(p,eps,expected)
# Relative phase split exact in cyclic group ring with denominator cleared:
for M in (2,14,82):
 words=[(-2,F(3,7)),(0,F(-1,3)),(M+1,F(5,6)),(2*M+1,F(-5,11))]
 for nu in range(M):
  if gcd(nu,M)!=1:continue
  # Z0*sigma_hat(delta) is unnormalized grouped mass; group multiplication by phase in Z[ζ]/(ζ^M−1).
  for delta in range(-2,3):
   G=Counter()
   for P,w in words:G[(P%M,(-nu*P)%M)]+=w
   grouped=Counter()
   for (p,k),w in G.items():grouped[(k-delta*p)%M]+=w
   direct=Counter()
   for P,w in words:direct[(-(nu+delta)*P)%M]+=w
   assert direct==grouped
print('relative grouping exact')
