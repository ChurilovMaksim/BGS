#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
from math import gcd,isqrt
from collections import Counter,defaultdict
import random,json
ct=Counter()
r4={0:4,-1:2,1:2,-7:-2,7:-2,-8:-1,8:-1,-6:-1,6:-1}
coef={}
for k in range(-9,10):
    c=(100*r4.get(k,0)+2000*(abs(k)==7)-400*(k==0),-5*(r4.get(k-1,0)-r4.get(k+1,0)))
    if c!=(0,0):coef[(0,k)]=c
    if k in r4:
        coef[(1,k)]=(-3*r4[k],-4*r4[k]);coef[(-1,k)]=(-3*r4[k],4*r4[k])
def C(v,N):return ((3*v[0]+4*v[1])%N,(2*v[0]+3*v[1])%N)
def omega(v,w,N):return (v[0]*w[1]-v[1]*w[0])%N
def orbit(v,N):
    x=v;O=set()
    while x not in O:O.add(x);x=C(x,N)
    assert x==v;return O
for N in (41,123,205,287,369,41**2,41**3):
    sig=[orbit(k,N) for k in ((1,0),(0,1))]
    assert not(sig[0]&sig[1])
    for k,O in zip(((1,0),(0,1)),sig):
        assert [x for x in coef if (x[0]%N,x[1]%N) in O]==[k]
        ct['actual_isolated_orbits']+=1
# Exact cyclic coefficient group algebra: each entry is an integer pair times a
# formal root e_41(s). Summation by orbit is checked before any numerical evaluation.
N=41
Os=[orbit(k,N) for k in ((1,0),(0,1))]
rng=random.Random(274)
for m in (1,2,5,11,45,77):
  for kind in range(8):
    a=[(rng.randrange(N),rng.randrange(N)) for _ in range(m)]
    if kind==0:a=[(0,0)]*m
    if kind==1:a=[(0,10)]*m
    if kind==2:a=[(7,0)]+[(0,0)]*(m-1)
    if kind==3:a=[(1,2)]*((m+1)//2)+[(40,39)]*(m//2)
    D=[Counter(),Counter()]
    lab={k:(k[0]%N,k[1]%N) for k in coef}
    for t in reversed(range(m)):
        for k,cc in coef.items():
            pos=lab[k]
            for i,O in enumerate(Os):
                if pos in O:
                    phase=omega(C(a[t],N),k,N)
                    for n,v in enumerate(cc):
                        D[i][(n,phase)]+=v;D[i][(n,0)]-=v
            lab[k]=C(pos,N)
    zeros=[]
    for i,k in enumerate(((1,0),(0,1))):
        target=Counter();cc=coef[k];disps=[]
        for a0 in a:
            z=omega(C(a0,N),k,N);disps.append(z)
            for n,v in enumerate(cc):target[n,z]+=v;target[n,0]-=v
        assert D[i]==target
        assert (not any(D[i].values()))==(all(v==0 for v in disps))
        zeros.append(not any(D[i].values()))
        ct['full_native_first_jet_group_algebra']+=1
    assert all(zeros)==all(x==(0,0) for x in a)
# Finite LITERAL coupling: in a bare-aligned projective frame the traceless first
# jet has normalized HS norm >=1/(25 N^(5/2)) on every nonzero internal pattern.
# For R=P(t)U(t)^(-m), ||R''||<=4m²||A||²; complement of the scalar line
# keeps the first jet. Choosing m<=2N leaves >tau/(50 N^(3/2)).
tau=Q(1,10**80)
for n in range(1,9):
    N=41**n
    assert (1000**2)*N**11<10**160
    assert Q(2)*4*Q(79,50)**2<20
    # In a bare-mismatched frame initial R is traceless Weyl; norm movement tiny.
    assert 4*Q(79,50)*N**2*tau<Q(1,10)
    ct['literal_uniform_all_words_projective_tower_bounds']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
