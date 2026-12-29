"""Independent exact complex Fourier and endpoint counterchecks (finite ingredients only)."""
from itertools import product
from collections import Counter
import sympy as S
from sympy import I,Rational as Q
import json
C=Counter()
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
grid=list(product(range(4),repeat=2)); H=list(product(range(-1,2),repeat=2)); B=list(product(range(2),repeat=2)); phases=[1,I,-1,-I]
def wave(x,h):return phases[(x[0]*h[0]+x[1]*h[1])%4]
for seed in range(3):
 # asymmetric sparse contamination makes complex, not merely real, Fourier weights.
 p={x:Q(1,16) for x in grid}; ix=[seed+1,seed+3,seed+6,seed+9];p[grid[ix[0]]]+=Q(1,400);p[grid[ix[1]]]-=Q(1,400);p[grid[ix[2]]]+=Q(1,1000);p[grid[ix[3]]]-=Q(1,1000)
 def mom(h):return sum(t*wave(x,h) for x,t in p.items()).expand(complex=True)
 ck('complex phase present',any(mom(h).as_real_imag()[1]!=0 for h in H))
 T=S.Matrix([[mom((h[0]-u[0],h[1]-u[1])) for u in H] for h in H])
 y=T.inv(method='DM')*S.Matrix([int(h==(0,0)) for h in H]); z={}
 ck('Hermitian moment system',T==T.H)
 for x in grid:
  f=S.expand_complex(sum(c*wave(x,(-h[0],-h[1])) for c,h in zip(y,H))).expand(); z[x]=f
  ck('independent exact positive density on support',f.is_real and Q(9,10)<f<Q(11,10))
 for h in H:
  assert sum(p[x]*z[x]*wave(x,h) for x in grid).expand()==int(h==(0,0)); C['complex oriented corrected signed moments']+=1
 for h,u in product(B,repeat=2):
  ck('register isometry',sum(p[x]*z[x]*wave(x,(h[0]-u[0],h[1]-u[1])) for x in grid).expand()==int(h==u))
 reflection=dict(zip(H,y))
 ck('conjugate reflection real globally',all(reflection[(-i,-j)]==S.conjugate(v) for (i,j),v in reflection.items()))
for m in (9,17,29):
 for q in range(1,7):
  for A in (-4,-1,1,5):
   for j in range(q*abs(A)):
    # exact major-arc endpoints included and on wrong side excluded (threshold < 1/2)
    for sign in (-1,1):
     c=Q(j,q*abs(A));r=Q(2,m*q*abs(A));th=c+sign*r;tol=Q(2,m)
     d=lambda v: min(v%1,(-v)%1)
     ck('closed major arc includes exact threshold',d(q*A*th)==tol)
     ck('strict major arc excludes adjacent point',d(q*A*(th+sign*r/20))>tol)
print(json.dumps(dict(C),sort_keys=True))
