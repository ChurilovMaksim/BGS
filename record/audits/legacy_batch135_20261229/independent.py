#!/usr/bin/env python3
"""Exact independent controls: synthetic finite algebra only, not native asymptotics."""
import itertools as it
import random, math
import sympy as s
from fractions import Fraction as F
from collections import Counter
def ck(x):
    if not x: raise RuntimeError('exact control failed')
rng=random.Random(19371938)
# Rational nonflat orthogonal maps in four chosen exterior labels, including disjoint labels.
labels=[(0,1),(1,2),(2,3),(3,0)]
I=s.eye(4)
def hh(v):
    x=s.Matrix(v);return I-2*x*x.T/(x.T*x)[0]
S=hh([1,2,3,4])*hh([2,-1,4,1]);ck(S.T*S==I)
coords=list(it.product(range(4),repeat=2)); V=s.kronecker_product(S,S)
R=s.zeros(16)
for a,(i,j) in enumerate(coords): R[coords.index((j,i)),a]=1
E=[a for a,(i,j) in enumerate(coords) if len(set(labels[i]+labels[j]))==4]
P=s.diag(*[int(a in E) for a in range(16)]); A=P*V*P; C=s.eye(16)-P
ck(R*P==P*R and R*V==V*R)
# Formal log of compressed collision resolvent, use recurrence H' H^-1.
H=[C]+[C*V**j*C for j in range(1,7)]
G=[C]
for n in range(1,7): G.append(-sum((H[k]*G[n-k] for k in range(1,n+1)),s.zeros(16)))
for j in range(1,7):
    deriv=sum((k*H[k]*G[j-k] for k in range(1,j+1)),s.zeros(16))
    for sign in [1,-1]:
        Rz=(s.eye(16)+sign*R)/2
        ck(s.trace(Rz*(V**j-A**j))==s.trace(Rz*deriv))
    ck(s.trace(R*(V**j-A**j))==s.trace(R*deriv))
print('exact character Jacobi coefficient identities:',18)
# rank/orbit counting directly (small N,r), exact character multiplicities via orbit lengths
ct=0
for n,r in [(3,2),(4,2),(4,3),(5,3),(3,4)]:
    ext=list(it.permutations(range(n),2));seen=set(); lens=Counter(); collision=0
    for x in it.product(ext,repeat=r):
        if len(set(sum(x,())))==2*r: continue
        collision+=1
        if x in seen: continue
        orb={x[t:]+x[:t] for t in range(r)};seen.update(orb);lens[len(orb)]+=1
    ck(collision==len(seen));ck(collision==len(ext)**r-math.prod(range(n-2*r+1,n+1)) if n>=2*r else collision==len(ext)**r)
    for k in range(1,r):
        ck(sum(l*z for l,z in lens.items() if k%l==0)==len(ext)**math.gcd(k,r))
        ct+=1
print('exact collision orbit fixed-point checks:',ct)
# Loss transfer via random rational reflections, no normalization needed.
ct=0
for n in range(3,8):
    I=s.eye(n)
    for t in range(30):
        x=s.Matrix([rng.randint(-4,4) for _ in range(n)])
        if x==s.zeros(n,1):continue
        U=I-2*x*x.T/(x.T*x)[0]
        p=rng.randrange(1,n);r=rng.randrange(p,n+1)
        P=s.diag(*([1]*p+[0]*(n-p)));R=s.diag(*([1]*r+[0]*(n-r)))
        a=P*s.Matrix([rng.randrange(-4,5) for _ in range(n)])
        norm=lambda y:(y.T*y)[0]
        ck(norm(a)-norm((R*U*R)**2*a)<=3*(norm(a)-norm((P*U*P)**2*a)));ct+=1
print('exact nested loss controls:',ct)
# Counterexample to wrong compression monotonicity: cyclic permutation with inner P = {0,1}, outer R={0,1,2} cannot show B>A here:
# orthogonal map with A^2 zero but P A P squared nonzero: A rank-one u v^T, perpendicular u,v.
u=s.Matrix([1,1]);v=s.Matrix([1,-1]);G=u*v.T/2
ck(G*G==s.zeros(2) and G[0,0]**2!=0)
# Exact sign partition IE with nonzero record labels, sign determined by odd modulus.
checks=0
for n in [3,5,7]:
 for k in range(1,7):
    # all signed representative assignments, and equivalent event graph exact on finite alphabet
    for tup in it.product(range(1,n),repeat=k):
        reps=[];sgns=[]
        for a in tup:
            if min(a,n-a) not in reps:reps.append(min(a,n-a))
            sgns.append((reps.index(min(a,n-a)),1 if a<=n//2 else -1))
        ck(all(((tup[i]-tup[j])%n==0)==(sgns[i]==sgns[j]) for i in range(k) for j in range(k)))
        ck(all(((tup[i]+tup[j])%n==0)==(sgns[i][0]==sgns[j][0] and sgns[i][1]!=sgns[j][1]) for i in range(k) for j in range(k)))
        checks+=1
print('exact odd nonzero signed classification:',checks)
# All matchings q<=4: count Bell loop components; actual rational rotation factors for q<=3.
def pair(xs):
    if not xs:yield [];return
    for y in xs[1:]:
        for p in pair([x for x in xs[1:] if x!=y]):yield [(xs[0],y)]+p
Q=s.Matrix([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])
ct=0;loops=0
for q in range(1,5):
 for pairs in pair(list(range(2*q))):
    cls={a:j for j,p in enumerate(pairs) for a in p}; par=list(range(2*q))
    def root(x):
        while par[x]!=x:x=par[x]
        return x
    for t in range(2*q):par[root(cls[t])]=root(q+cls[(t+1)%(2*q)])
    c=len({root(x) for x in range(2*q)})
    anti=all(cls[t]==cls[(t+q)%(2*q)] for t in range(2*q));ck((c==q)==anti);loops+=1
    if q<=3:
      gaps=[rng.randrange(5) for _ in range(2*q)]; mats=[Q**j for j in gaps]
      z=sum(math.prod(mats[t][a[q+cls[(t+1)%(2*q)]],a[cls[t]]] for t in range(2*q)) for a in it.product(range(2),repeat=2*q))/2**q
      ck(abs(z)<=s.Rational(2)**(c-q))
      if anti:ck(z==math.prod(s.trace(Q**(gaps[t]-gaps[t+q]))/2 for t in range(q)))
      ct+=1
print('exact Bell seam contraction / cycle characterization:',ct,loops)
print('PASS: finite algebra only; no native gap or unmarked remainder evaluation')
