#!/usr/bin/env python3
"""Independent exact finite algebra; no native asymptotic gap simulation."""
import itertools as it, math, random
from fractions import Fraction as F
import sympy as s
def ck(v):
    if not v:raise RuntimeError('exact guard failed')
def der(p):return all(j!=a for a,j in enumerate(p))
def cyc(p):
    seen=set();count=0
    for a in range(len(p)):
        if a in seen:continue
        count+=1
        while a not in seen:seen.add(a);a=p[a]
    return count
def mul(p,q):return tuple(p[q[a]] for a in range(len(p)))
def inv(p):return tuple(p.index(a) for a in range(len(p)))
# Remove one position in physical permutation: exact partial trace on finite coordinate assignments.
count=0;eq=0
for n,r in [(3,2),(3,3),(3,4),(5,4),(3,5)]:
    perms=list(it.permutations(range(r)));xs=list(it.product(range(n),repeat=r))
    for p in perms:
      for a in range(r):
        shortened=list(p)
        if p[a]!=a:shortened[p.index(a)]=p[a];shortened[a]=a
        # Trace over a on matrix of permutation with output x and input p(x).
        got={}
        for x in xs:
          y=tuple(x[p[j]] for j in range(r))
          if x[a]!=y[a]:continue
          key=(x[:a]+x[a+1:],y[:a]+y[a+1:]);got[key]=got.get(key,0)+1
        expected={}
        for x in xs:
          if x[a]!=0:continue
          y=tuple(x[shortened[j]] for j in range(r))
          key=(x[:a]+x[a+1:],y[:a]+y[a+1:]);expected[key]=n if p[a]==a else 1
        ck(got==expected);count+=1
      if der(p):
        for a,b in it.combinations(range(r),2):
          ck(sum((x[p[a]]-x[a]-x[p[b]]+x[b])%n==0 for x in xs)*n==len(xs));eq+=1
print('exact partial-trace permutations / odd composite-compatible equal-offset overlap:',count,eq)
# Deterministic seam cyclic formula, nontrivial phases represented by powers of i.
checks=0
for n,r in [(3,2),(3,3),(3,4),(3,5)]:
    sig=tuple((a+1)%r for a in range(r));si=inv(sig)
    b=[a*a+2*a+1 for a in range(r)];bp=[b[si[a]] for a in range(r)];ph=[0,1,3]
    xs=list(it.product(range(n),repeat=r))
    for p in it.permutations(range(r)):
      if not der(p):continue
      tau=mul(mul(inv(p),sig),mul(p,si));d=[bp[p[a]]-bp[a] for a in range(r)]
      # Grouping by fixed tuples of tau; exact sum of Gaussian integers.
      counts=[0]*4
      for x in xs:
        if all(x[a]==x[tau[a]] for a in range(r)):counts[sum(ph[x[a]]*d[a] for a in range(r))%4]+=1
      re=counts[0]-counts[2];im=counts[1]-counts[3]
      ck(re*re+im*im<=n**(2*cyc(tau)))
      if tau==tuple(range(r)):
        ck(p in [tuple((a+j)%r for a in range(r)) for j in range(1,r)])
        z=1
        for a in range(r):z*=sum(s.I**((ph[x]*d[a])%4) for x in range(n))
        ck(s.expand(z)==re+s.I*im)
      checks+=1
print('exact seam cycle trace and centralizer controls:',checks)
# Forced opposite-pair offsets cancel, affine singleton factor is exact, tested exhaustively.
ct=0
for n in [3,5,9]:
 for r in [2,3,4]:
  for vals in it.product(range(n),repeat=r):
   for c in range(n):
    ck((vals[1]==(-vals[0])%n and sum(vals)%n==c)==(vals[1]==(-vals[0])%n and sum(vals[2:])%n==c));ct+=1
print('exact sparse signed-affine factorization:',ct)
# Abstract sparse refinement witness, unnormalized exact vectors.
t=s.sqrt(2); W=s.Matrix([[1,0,0],[0,1/t,1/t],[0,1/t,-1/t]])
R=s.diag(1,1,0);B=s.diag(0,0,1);u=s.Matrix([1,1,0]);P=u*u.T/2; e=s.Matrix([1,0,0])
for j in [0,1,2,10,100]:
    v=(R*W)**j*P*W*B*W*P*W*e
    ck(s.simplify(v[0])==s.Rational(1,8))
print('exact abstract sparse refined-calendar counterexample: 5 tails')
# Complex soft-gap finite rational controls; arbitrary phase retained exactly, not replacing path amplitude.
rng=random.Random(1944);ct=0
for _ in range(8):
    # Householder maps with stiff one-dimensional zero block.
    v=s.Matrix([rng.randrange(1,5) for _ in range(3)]);U=s.eye(3)-2*v*v.T/(v.T*v)[0];k2=U[0,0]**2
    ck(k2<1)
    for z in [0,s.Rational(1,2),s.I/2,(-3+4*s.I)/5,s.Rational(3,5)+s.I/5]:
     for h in [1,2,3]:
      x=s.Matrix([rng.randrange(-3,4)+s.I*rng.randrange(-3,4) for _ in range(3)])
      if x==s.zeros(3,1):continue
      T=s.diag(1,z**h,0)*U
      norm=lambda y:s.expand((y.conjugate().T*y)[0])
      n=norm(x);a=U*x;b=U*T*x
      L1=norm(s.Matrix(a[1:]));L2=norm(s.Matrix(b[1:]));r2=s.expand(z*s.conjugate(z))
      ck(L1+L2>=n*(1-k2)/3)
      ck(n-norm(T*T*x)>=(1-r2)*(L1+L2))
      ct+=1
print('exact complex attenuation Pythagorean and hard-subspace loss:',ct)
# Pure analytic boundary counterexample; radius inequality at sampled rational r via binomial inverse.
for d in range(1,200):
 for r in [F(0),F(1,4),F(1,2),F(3,4),F(999,1000),F(1)]:
    ck(r**d*(1+d*(1-r))<=1)
print('analytic monomial boundary control, 1194 exact rational samples; H(1)=L')
print('PASS: finite constituent controls, no native asymptotic evaluation')
