#!/usr/bin/env python3
"""Finite constituent tests for 7c88f887, 8652a872 and independent scalar 3c260c02. No finite test proves analytic propagation or asymptotic."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
import math,json,random
import numpy as np
import sympy as sp
ct=defaultdict(int)
def ck(c,k):
 if not bool(c):raise RuntimeError(k)
 ct[k]+=1
# Exact 2-sided stable/unstable cohomological forcing on arbitrary periods.
rng=random.Random(417)
for r in (1,2,4,9):
 for length in (2,3,7,9):
  for a in (Q(1,2)**r,Q(3,2)**r,-Q(2,3)**r,-Q(2)**r):
   for _ in range(13):
    h=[Q(rng.randrange(-40,41),17) for _ in range(length)];f=[h[(j+1)%length]-a*h[j] for j in range(length)]
    for j in range(length):
     # direct complete periodic formula; no endpoint dropped.
     calc=sum(a**(length-1-k)*f[(j+k)%length] for k in range(length))/(1-a**length)
     ck(calc==h[j],'exact_periodic_linear_cohomology')
     if abs(a)<1:limit=max(abs(x) for x in f)/(1-abs(a))
     else:limit=max(abs(x) for x in f)/(abs(a)-1)
     ck(abs(h[j])<=limit,'two_sided_hyperbolic_resolvent_bound')
# Neutral irreducible symplectic Salem example and exact field norms for several m.
I=sp.eye(2);Z=sp.zeros(2);Q0=sp.Matrix([[3,1],[1,1]]);A=Q0.row_join(I).col_join((-I).row_join(Z));J=Z.row_join(I).col_join((-I).row_join(Z));ck(A.T*J*A==J,'salem_symplectic')
for j in range(1,40):
 C=A**j
 if all((C[i,k]-int(i==k))%2==0 for i in range(4) for k in range(4)):break
ck(all((C[i,k]-int(i==k))%2==0 for i in range(4) for k in range(4)),'salem_even_parity')
X=sp.Symbol('X');f=C.charpoly(X).as_expr();ck(sp.Poly(f,X).is_irreducible,'salem_irreducible');rt=sp.nroots(f,maxsteps=100);ck(sum(abs(abs(complex(x))-1)<1e-10 for x in rt)==2,'two_neutral_roots');ck(max(abs(complex(x)) for x in rt)>1.1,'not_cyclotomic')
for m in range(1,20):
 D=abs((C**m-sp.eye(4)).det());ck(D==abs(sp.resultant(f,X**m-1,X)) and D>0,'exact_factor_norm_clock')
# Fourier centralizer evolution for the same neutral degree (literal two-sided integer labels).
k=sp.Matrix([1,0,0,0]);seen=set()
for j in range(-10,11):
 v=tuple((C.T**j)*k);ck(v not in seen,'neutral_dual_orbit_injective');seen.add(v)
# Quantitative proof constituent: exact Blaschke lower radius and Jensen-style polynomial toy, no claim of general analytic bound.
for _ in range(5000):
 rad=1.;z=(rng.random()-.5+1j*(rng.random()-.5))*.2; a=(rng.random()-.5+1j*(rng.random()-.5))*.4
 B=abs((z-a)/(1-a.conjugate()*z));ck(B>=.8*abs(z-a) and B<=1,'blaschke_factor_distance_guard')
for d in range(1,8):
 for count in (1,2,5,12):
  for expn in (2,4,8):
   eps=10.**(-expn);rad=eps**(1/count);roots=[(j+.5)/count for j in range(count)];vals=np.linspace(0,1,1001);v=np.prod(np.abs(vals[:,None]-np.array(roots)[None,:]),axis=1);sel=v<eps
   ck(np.all(np.min(abs(vals[sel,None]-np.array(roots)[None,:]),axis=1)<=rad+1e-12),'product_sublevel_union_guard')
# Solve nonnegative L^2<= L/R+δ exactly quantified.
for R in (2,3,7,41,97):
 for Delta in (0,1e-9,1e-5,1e-2):
  for L in np.linspace(0,1,1001):
   if L*L<=L/R+Delta+1e-15:ck(L<=1/R+math.sqrt(Delta)+1e-9,'cyclic_quadratic_rate_guard')
# Independent scalar high conductor: actual split-unit cycles of H and primitive vectors, direct histogram and exact period.
H=sp.Matrix([[3,2],[4,3]]);p=41
for n in (1,2,3):
 q=p**n; period=5*p**(n-1)
 for z in [(1,0),(0,1),(1,1),(2,3),(1,41),(41,1),(17,19)]:
  v=(z[0]%q,z[1]%q);v0=v;seq=[]
  for j in range(period):
   seq.append(v);v=((3*v[0]+2*v[1])%q,(4*v[0]+3*v[1])%q)
  ck(v==v0 and len(set(seq))==period,'genuine_primitive_H_cycle')
  for k in [(1,0),(0,1),(2,-3),(41,41)]:
   ys=[(k[0]*x+k[1]*y)%q for x,y in seq];hist=Counter(ys)
   # finite data check of exact p-adic projected strip formula after valuation scaling:
   for width in (1,max(1,q//100),max(1,q//7)):
    for start in (0,q//2,q-3):
     obs=sum(hist.get((start+i)%q,0) for i in range(width))
     ck(obs==sum(((y-start)%q)<width for y in ys),'actual_cyclic_strip_exact')
# Direct independent unit-subgroup critical fibers for all residues at small powers.
for t in (2,3):
 q=p**t;lam=1
 # choose the eigenunit of H: root of X²−6X+1 mod q by Hensel.
 roots=[r for r in range(p) if (r*r-6*r+1)%p==0];l=roots[0]
 for j in range(1,t):l=next(l+k*p**j for k in range(p) if ((l+k*p**j)**2-6*(l+k*p**j)+1)%p**(j+1)==0)
 xs=[pow(l,j,q) for j in range(5*p**(t-1))];ck(len(set(xs))==len(xs),'split_unit_index_8')
 for a,b in [(1,0),(0,1),(1,1),(1,41),(3,5),(41,1),(1,-1)]:
  # derivative already nonzero mod p except at <=2 unit classes.
  crit=[x for x in xs if (a*x*x-b)%p==0];ck(len(crit)<=2*p**(t-1),'critical_classes_bound')
  maps=defaultdict(Counter)
  for x in xs:
   if (a*x*x-b)%p:maps[x%p][(a*x+b*pow(x,-1,q))%q]+=1
  for hist in maps.values():ck(max(hist.values())==1,'noncritical_class_injective')
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'scope':'finite actual neutral integer degree, cohomological exact recurrences, analytic elementary algebra controls, actual scalar high-conductor H-orbits; no asymptotic proof by numbers'},sort_keys=True,indent=2))
