if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod
import json

def w(t): return 16*max(0,1-4*abs(t-F(3,2)))**2

def run():
 R=Random(7412); cap=0; masks=0; aliases=0; periodic_profiles=0; tail=0
 for N in range(1,151):
  u=[w(F(m,N)) for m in range(1,2*N+1)]; mass=sum(u);assert mass<=16*N; cap+=1
  # Four exact root-of-unity frequencies, with strong cancellation possible; triangle before sum.
  for v in range(4):
   re=sum(t*[1,0,-1,0][v*m%4] for m,t in enumerate(u,1));im=sum(t*[0,1,0,-1][v*m%4] for m,t in enumerate(u,1));assert re*re+im*im<=mass*mass;masks+=1
 for N in range(1,12):
  for L in range(1,5):
   b={a:F(R.randrange(1,9),9) for a in range(-L,L+1)}; p=[sum(t for a,t in b.items() if a%N==q) for q in range(N)]
   B=max(p);b1=sum(b.values()); assert sum(p)==b1
   for k in (2,3,4):
    for _ in range(12):
     x=tuple(R.randrange(N) for _ in range(k)); C=sum(prod(p[(a-y)%N] for a in x)for y in range(N))/N
     assert C<=b1*B**(k-1)/N;periodic_profiles+=1
     # Rectangular unit-cell model: sum over distinct period images of the same label <= entire pair-overlap (which is exactly zero past support diameter).
     e=0
     for y in range(N):
      candidates=[[(a,wt)for a,wt in b.items() if a%N==(x0-y)%N]for x0 in x]
      for row in product(*candidates):
       if x[0]==x[1] and row[0][0]!=row[1][0]: e+=prod(t for _,t in row)
     if x[0]==x[1]:
      energy=sum(v*v2 for a,v in b.items() for a2,v2 in b.items() if a!=a2 and (a-a2)%N==0);assert e<=B**(k-2)*energy
      if N>2*L:assert e==energy==0
      aliases+=1
 for _ in range(3200):
  x=F(R.randint(-65,65),R.randrange(1,12)); n=R.randrange(1,17);h=R.choice([1,-1,2,-2,7,-7]);D=R.randrange(1,9)
  assert (1+abs(x))*(1+abs(x+n*h))>=1+abs(n*h)
  assert F(1,(1+abs(x))**(D+2)*(1+abs(x+n*h))**(D+2))<=F(1,(1+abs(n*h))**D*(1+abs(x))**2);tail+=1
 return dict(actual_window_coefficient_mass_cases=cap,exact_fourth_root_Fourier_caps=masks,exact_factorial_profile_tuples=periodic_profiles,exact_repeated_alias_tests=aliases,pointwise_Schwartz_tail_controls=tail,scope='finite caps and alias kernels; the quantum scarcity exponent is an analytic input')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
