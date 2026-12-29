#!/usr/bin/env python3
"""Sample-support norm controls and a genuine non-rejection Weyl-closure bridge sampler."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import product,permutations
from random import Random
from math import prod
import json
rng=Random(601);ct=Counter()
def inn(x,y):return sum(u*v for u,v in zip(x,y))
# Exact Rademacher contraction for deterministic nonorthogonal finite direction sets.
for d in range(1,5):
  for m in range(1,8):
    for fixture in range(3):
      X=[tuple(rng.randrange(-3,4) for _ in range(d)) for _ in range(m)]
      A=[tuple(rng.randrange(-2,3) for _ in range(d)) for _ in range(7)];A+=[tuple(-a for a in v) for v in A]+[tuple(0 for _ in range(d))]
      vals=[tuple(inn(a,x) for x in X) for a in A]
      lo=hi=0
      for eps in product((-1,1),repeat=m):
        lo+=max(abs(sum(e*abs(v) for e,v in zip(eps,row))) for row in vals)
        hi+=max(sum(e*v for e,v in zip(eps,row)) for row in vals)
        ct['exact_rademacher_signs']+=1
      assert lo<=2*hi
# Finite full 3D orthogonal channel feature dictionary (U(2) projective rotations).
G=[]
for p in permutations(range(3)):
    sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
    for s in product((-1,1),repeat=3):
        if prod(s)*sign==1:G.append((1,*(s[i] if j==p[i] else 0 for i in range(3) for j in range(3))))
V=(1,1,0,0,0,1,0,0,0,1)
def rank(rows):
    a=[list(map(Q,v)) for v in rows]; n=len(a);i=0
    for j in range(10):
        k=next((k for k in range(i,n) if a[k][j]),None)
        if k is None:continue
        a[k],a[i]=a[i],a[k];pivot=a[i][j];a[i]=[x/pivot for x in a[i]]
        for k in range(i+1,n):
            c=a[k][j];a[k]=[x-c*y for x,y in zip(a[k],a[i])]
        i+=1
    return i
assert rank(G)==10 and rank([x for x in G if x!=V])==10
for _ in range(70):
    rng.shuffle(G);sel=[]
    for v in G:
        if v!=V and rank(sel+[v])>len(sel):sel.append(v)
        if len(sel)==10:break
    assert len(sel)==10 and rank(sel[:-1])==9 and V not in sel
    ct['rank_minimal_full_dictionary_excluding_target']+=1
# Exact closed physical two-component calendar sampler, avoiding cost N² per accepted path.
def calendar(N,ell,target,off):
    K=41;h=N//K;i4=pow(4,-1,K)
    C=lambda v,n:((3*v[0]+4*v[1])%n,(2*v[0]+3*v[1])%n)
    w=[(0,1)]
    for j in range(ell-1):w.append(C(w[-1],N))
    w=w[::-1]
    sub=lambda x,y,n:tuple((a-b)%n for a,b in zip(x,y))
    r0=tuple((target[k]-sum(w[j][k]*off[j] for j in range(ell)))%N for k in range(2))
    suffix=[None]*(ell+1);suffix[ell]={(0,0):1}
    for j in reversed(range(ell)):
        d=Counter()
        for v,c in suffix[j+1].items():
            d[v]+=c;d[tuple((a+b)%h for a,b in zip(v,w[j]))]+=c
        suffix[j]=d
    res=tuple(x%h for x in r0)
    if not suffix[0].get(res):return 0,None
    den=suffix[0][res]
    def draw():
        r=res;rN=r0;bits=[]
        for j in range(ell):
            c=suffix[j+1].get(r,0);d=suffix[j+1].get(sub(r,w[j],h),0)
            b=int(rng.randrange(c+d)>=c);bits.append(b)
            if b:r=sub(r,w[j],h);rN=sub(rN,w[j],N)
        assert r==(0,0) and all(t%h==0 for t in rN)
        rH=[v//h for v in rN];high=[rng.randrange(K) for _ in range(ell-2)]
        for j,u in enumerate(high):rH=[(x-u*y)%K for x,y in zip(rH,w[j])]
        a=i4*rH[0]%K;b=(rH[1]-3*a)%K;high+=[a,b]  # terminal columns Ce=(4,3), e=(0,1).
        word=[off[j]+h*high[j]+bits[j] for j in range(ell)]
        end=tuple(sum(w[j][k]*word[j] for j in range(ell))%N for k in (0,1))
        assert end==target
        return high,bits
    return den*41**(ell-2),draw
N=41**2;h=N//41;v=[(24,17),(4,3),(0,1)]
labels=[h*j+b for j in range(41) for b in (0,1)]
hist=Counter()
for word in product(labels,repeat=3):
   y=tuple(sum(w[k]*a for w,a in zip(v,word))%N for k in (0,1));hist[y]+=1
for i,y in enumerate(hist):
    got,draw=calendar(N,3,y,[0]*3)
    assert got==hist[y];ct['literal_nonrejection_native_fibre_counts']+=1
    if i%43==0:draw();ct['literal_sampled_exact_native_endpoints']+=1
for n in (2,3,4):
    N=41**n
    for ell in (4,8,12):
        # prescribed offsets + constructed nonempty target, not just closure zero
        off=[rng.randrange(7) for _ in range(ell)];v0=(0,0)
        for k in off:v0=((3*v0[0]+4*v0[1])%N,(2*v0[0]+3*v0[1]+k+rng.randrange(2)+N//41*rng.randrange(41))%N)
        den,draw=calendar(N,ell,v0,off)
        assert den>0
        for _ in range(90):draw();ct['literal_sampled_exact_native_endpoints']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
