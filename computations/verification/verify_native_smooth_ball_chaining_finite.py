if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import comb,factorial
from random import Random
import json

def run():
 r=Random(5137); paths=local=0; jensen=0
 for L in range(1,8):
  for trial in range(12):
   # Correlated increments within/across levels; no independent indices are assumed.
   layers=[[F(0)]]; edges=[F(0)]
   for ell in range(1,L+1):
    inc=[F((r.randrange(-8,9) if trial%3 else (1 if v==trial%2 else -1)*(ell+1)),2**ell) for v in range(2**ell)]
    edges.append(max(map(abs,inc)));layers.append([layers[-1][v//2]+a for v,a in enumerate(inc)])
   assert max(map(abs,layers[-1]))<=sum(edges);paths+=1
   for ell in range(L+1):
    near=max([F(0)]+[abs(x-y) for x,y in zip(layers[ell][1:],layers[ell][:-1])]);tail=sum(edges[ell+1:]);Q=2**(L-ell)
    for i,x in enumerate(layers[-1]):
     for k in range(i,min(len(layers[-1]),i+Q+1)):
      assert abs(x-layers[-1][k])<=near+2*tail;local+=1
 for n in range(1,21):
  for trial in range(20):
   x=[F(r.randrange(-12,13),r.randrange(1,9)) for j in range(n)]; w=[r.randrange(1,9) for j in range(n)];z=sum(w)
   assert sum(a*t for a,t in zip(w,x))**2<=z*sum(a*t*t for a,t in zip(w,x));jensen+=1
 # Finite cell Taylor+quantization control in two variables, derivative orders <=r=2.
 terms=[(i,j)for i in range(5)for j in range(5-i)]; djet=0
 # Keep all polynomial coefficients and all divisions exact rational (avoid floor on rational multiply).
 def ev(p,i,j,x,y):return sum(F(c*factorial(a)*factorial(b),factorial(a-i)*factorial(b-j))*x**(a-i)*y**(b-j) for (a,b),c in p.items() if a>=i and b>=j)
 for trial in range(32):
  p={ab:r.randrange(-2,3)for ab in terms}; n=r.randrange(3,14);h=F(1,n); e=h*h; x0=F(r.randrange(n),n); y0=F(r.randrange(n),n);dx=h*F(r.randrange(6),5);dy=h*F(r.randrange(6),5)
  for i,j in [(0,0),(1,0),(0,1),(0,2),(1,1),(2,0)]:
   approx=sum((ev(p,i+a,j+b,x0,y0)//e)*e*dx**a*dy**b/(factorial(a)*factorial(b)) for a in range(4-i-j) for b in range(4-i-j-a))
   actual=ev(p,i,j,x0+dx,y0+dy); assert abs(actual-approx)<=128*e;djet+=1
 for ell in range(1,401):assert 64*(ell+2)<=98*(ell+1) # entropy-edge ratio <=7/8 after squaring
 # Adversarial quantifier exchange: Y_j(b_i) singles out j=i. Every fixed exp-square
 # moment <=2 at scale 1/sqrt(log N), but the levelwise supremum has moment N.
 for n in range(2,257):assert F(n+(n-1),n)<2 and n>F(n+(n-1),n)
 return dict(correlated_complete_chains=paths,nearby_leaf_pair_moduli=local,weighted_segment_Jensen_cases=jensen,exact_two_dimensional_rounded_Taylor_jets=djet,dyadic_entropy_ratios=400,adversarial_fixed_vs_worst_parameter_controls=255,scope='finite classical inequalities; no finite model is a test of the actual field tightness')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
