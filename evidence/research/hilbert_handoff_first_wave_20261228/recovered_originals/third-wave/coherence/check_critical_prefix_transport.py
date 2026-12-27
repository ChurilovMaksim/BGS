#!/usr/bin/env python3
"""Finite exact counting, cutoff, transport and level-33 arithmetic; labeled floating Fourier smoke."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
from math import sin,cos,pi
import json
from collections import Counter
rng=Random(170033)
N=41**33; B=8*33+1; J=0;K=1
while 4*K<N:J+=1;K*=2
assert J==175 and B==265
v=8*(279+33*B)*F(233,1000)**2+2*(558*J+198*B)*F(1614,100000)
assert v==F('8765.105088')<F(937,10)**2 and 14<F(15,4)**2 and (F(937,10)+F(15,4))**2<9500
sd=ng=gm=pts=0
for N in range(5,151):
    ks=[]; k=1
    while 4*k<N:ks.append(k);k*=2
    assert sum(F(k,N) for k in ks)<F(1,2)
    assert sum(F(k*k,N*N) for k in ks)<F(1,12);sd+=1
    for k in ks:
        t=F(N,k)
        for _ in range(7):
            a=F(rng.randrange(1,100*N),100);b=F(rng.randrange(1,100*N),100)
            s=(a+b)*F(rng.randrange(1,100),100)
            assert min(4*s*s/t,s)<=2*(4*a*a/t+b);gm+=1
        # All N uniform reference labels shifted independently; F coordinates in unfolded units.
        offsets=[F(rng.randrange(-3*N,3*N+1),6) for i in range(N)]
        x=[(i+u)%N for i,u in enumerate(offsets)]
        large=[i for i in range(N) if abs(offsets[i])>t/4]; small=[i for i in range(N) if i not in set(large)]
        for indices,z in [(large,[F(i) for i in range(N)]),(large,x)]:
            bins={}
            for i in indices:bins.setdefault(int(z[i]//t),[]).append(i)
            for ix,rr in bins.items():
                ss=sorted(abs(offsets[i]) for i in rr)
                if z==x:
                    assert all(j<=t+1+2*dist for j,dist in enumerate(ss,1))
                    assert len(ss)**2<=2*(t+1)*len(ss)+4*sum(ss)
                else: assert len(rr)<=t+1
                ng+=1
        q2=sum(v*v for v in Counter(int(x[i]//t) for i in small).values())
        # Same-cell pairs of small motions originate at distance ≤t+t/2 even with circle wrap.
        assert q2<=sum(1 for i in small for j in small if min((i-j)%N,(j-i)%N)<=F(3,2)*t);pts+=1
# Sharp repeated clusters stay simple on a circumference-N circle and have exact coincident center phase at q multiples.
cc=0
for k in range(2,34):
 for q in (3,7,17,31):
    n=k*q;eps=F(1,100*n*n*k);old=list(map(F,range(n)))
    new=[F(a*k)+F(k-1,2)+(2*j+1-k)*eps for a in range(q) for j in range(k)]
    assert len(set(new))==n and max(abs(x-y) for x,y in zip(old,new))<=k
    assert all(new[a*k+j]-new[j]==a*k for a in range(q) for j in range(k));cc+=1
# Mixed W1/W2 cannot be replaced by a W2 presumption: a sparse long move can have large squared cost.
assert F(10000**2,10**6)>90 and F(10000,10**6)<F(1,50)
fd=0;worst=0
for n in (17,31,53,79):
 for _ in range(6):
    vs=[rng.random()*n/3-n/6 for i in range(n)]
    ni=[i+vs[i] for i in range(n)];k=1
    while 4*k<n:
        t=n/k; lhs=0
        for m in range(k,2*k):
            d=sum(complex(cos(2*pi*m*x/n),sin(2*pi*m*x/n))-complex(cos(2*pi*m*i/n),sin(2*pi*m*i/n)) for i,x in enumerate(ni));lhs+=abs(d)**2/m
        rhs=(558+396/t)*sum(min(4*s*s/t,abs(s)) for s in vs);assert lhs<=rhs+1e-8;worst=max(worst,lhs/rhs);fd+=1;k*=2
print(json.dumps({'status':'pass','exact_dyadic_sum_pairs':sd,'exact_source_or_destination_cells':ng,'exact_small_pair_caps':pts,'exact_mixed_distance_cost_checks':gm,'exact_repeated_simple_clock_grids':cc,'exact_level33_mixed_budget':str(v),'level33_native_upper':9500,'no_W2_from_W1_negative_guard':True,'separate_floating_octave_checks':fd,'maximum_floating_measured_to_upper_ratio':round(worst,8),'native_N33_matrix_simulated':False},sort_keys=True))
