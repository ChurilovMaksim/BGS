from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import isqrt
import json
cnt=Counter()
def ck(v,k):
    if not v: raise RuntimeError(k)
    cnt[k]+=1
# Exhaustive modular row implication and invalid nonunit division.
for N in (3,9,15,41):
    for A in product(range(N), repeat=2):
      for lam in range(N):
        e=tuple(lam*a%N for a in A)
        if not all(x in (0,1,N-1) for x in e) or not any(e):continue
        for h in product(range(N),repeat=2):
            b=sum(x*y for x,y in zip(A,h))%N
            ck(sum(x*y for x,y in zip(e,h))%N==lam*b%N,'weighted_modular_witness')
ck((3*3)%9==0 and 3%9!=0,'negative_nonunit_division')
# Exact Parseval on weighted coefficient sequence of degree <4: evaluate at 4th roots.
def n2(z):return z[0]**2+z[1]**2
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
for cs in product((-2,-1,0,1,2),repeat=4):
 for rho in (F(1,2),F(2,3),F(9,10),F(99,100)):
    v=[(c*rho**j,F(0)) for j,c in enumerate(cs)]
    vals=[]
    for u in ((1,0),(0,1),(-1,0),(0,-1)):
        p=(1,0);z=(0,0)
        for x in v:
            z=add(z,mul(x,p));p=mul(p,u)
        vals.append(n2(z))
    ck(sum(vals)/4==sum(map(n2,v)),'exact_parseval')
    for J in range(4):
        ck(sum(map(abs,cs[:J+1]))**2*rho**(2*J)<=(J+1)*sum(map(n2,v)),'cauchy_budget')
# Fixed half disk cannot bound protected monomial coefficients at near-unit radius with same exponential decay.
ck(F(99,100)**8>F(1,2)**8,'negative_radius_loss')
# Integer cyclic fold. Use two-dimensional integer matrices with explicit exact inverse.
I=((1,0),(0,1)); T=((3,2),(4,3)); O=((0,0),(0,0)); zero=(0,0)
def mplus(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))
def mneg(a):return tuple(tuple(-v for v in row) for row in a)
def mm(a,b):return tuple(tuple(sum(a[i][q]*b[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def mv(a,x):return tuple(sum(a[i][j]*x[j] for j in range(2)) for i in range(2))
def inv(a,x):
    d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
    return (F(a[1][1]*x[0]-a[0][1]*x[1],d),F(a[0][0]*x[1]-a[1][0]*x[0],d))
def vs(x,y):return tuple(a-b for a,b in zip(x,y))
def va(x,y):return tuple(a+b for a,b in zip(x,y))
def vp(A,n):
    p=I
    for _ in range(n):p=mm(p,A)
    return p
def adv(x,seq):
    for u in seq:x=va(mv(T,x),u)
    return x
def integer(v):return all(F(x).denominator==1 for x in v)
rng=Random(19012)
for k in range(2,8):
 for h in range(1,7):
    A=vp(T,h);P=O
    for a in range(k):P=mplus(P,vp(A,a))
    ck(mm(P,mplus(A,mneg(I)))==mplus(vp(T,k*h),mneg(I)),'geometric_matrix')
    for rep in range(80):
      ns=[(rng.randrange(-5,6),rng.randrange(-5,6)) for i in range(k*h)]
      # Force selected unequal blocks from arbitrary lifted K path with common q.
      if rep%4==0:
        K=[(rng.randrange(-3,4),rng.randrange(-3,4)) for a in range(k)];q=(2,-1)
        for a in range(k):
            b=a*h; e=b+h-1
            ns[e]=vs(va(K[(a+1)%k],q),adv(K[a],ns[b:e]+[zero]))
      w=adv(zero,ns);selected=integer(inv(P,w))
      dif=[vs(ns[((a+1)%k)*h+j],ns[a*h+j]) for a in range(k) for j in range(h)]
      r=[inv(mplus(I,mneg(vp(T,k*h))),adv(zero,dif))]
      for d in dif:r.append(va(mv(T,r[-1]),d))
      ck(r[0]==r[-1],'periodic_difference')
      ck(integer(r[0])==selected,'integer_subgroup_equivalence')
      for j in range(h):
        ck(tuple(sum(r[a*h+j][i] for a in range(k)) for i in range(2))==zero,'zero_sum_blocks')
      if selected:
        # Reconstruct q with K0=0, not the original chosen K.
        S=[zero]
        for a in range(k):S.append(va(S[-1],r[a*h]))
        ck(S[-1]==zero,'lift_seam')
        qs=[vs(adv(S[a],ns[a*h:(a+1)*h]),S[a+1]) for a in range(k)]
        ck(len(set(qs))==1,'common_q')
# Exact dual annihilator lattice orthogonality, using character exponents rather than floating points.
for k,h in ((2,1),(3,1),(2,2)):
 A=vp(T,h);P=O
 for a in range(k):P=mplus(P,vp(A,a))
 det=abs(P[0][0]*P[1][1]-P[0][1]*P[1][0]); Pt=tuple(zip(*P))
 chars=[(u,v) for u,v in product(range(det),repeat=2) if all(t%det==0 for t in mv(Pt,(u,v)))]
 ck(len(chars)==det,'annihilator_cardinality')
 for w in product(range(-4,5),repeat=2):
    exps=[(u*w[0]+v*w[1])%det for u,v in chars]
    ck(all(e==0 for e in exps)==integer(inv(P,w)),'dual_lattice_selection')
    if not integer(inv(P,w)):
        C=Counter(exps);e=next(e for e in exps if e)
        ck(all(C[j]==C[(j+e)%det] for j in range(det)),'character_nontrivial_cancellation')
# Negative control: a single congruence lift is not unique outside narrow range.
ck((-5)%9==4%9 and -5!=4,'negative_broad_lift')
# Same-sign vs opposite difference differ at odd N.
ck((1-1)%41==0 and (1+1)%41!=0,'negative_signed_difference')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
