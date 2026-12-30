#!/usr/bin/env python3
"""Finite-field direct factorial sums vs exterior alternants; exact counting
and moving-depth rational checks, not analytic relaxation or native law."""
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools,random,math,functools
from collections import Counter,defaultdict
from fractions import Fraction as Q
P=1000003
def det(M):
    a=[list(r) for r in M];n=len(a);d=1
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]%P),None)
        if k is None:return 0
        if k!=i:a[k],a[i]=a[i],a[k];d=-d
        v=a[i][i]%P;d=d*v%P;iv=pow(v,-1,P)
        for k in range(i+1,n):
            c=a[k][i]*iv%P
            for j in range(i+1,n):a[k][j]=(a[k][j]-c*a[i][j])%P
    return d%P
@functools.lru_cache(maxsize=60000)
def alt(S,z):return det([[pow(x,s,P) for x in z] for s in S])
def sign(row):return (-1)**sum(a>b for i,a in enumerate(row) for b in row[i+1:])
rng=random.Random(652139)
identities=rows=coeffs=hard=depthchecks=0
for N in (3,5,7,9):
    h=N//2; sea=tuple(range(-h,h+1)); setsea=set(sea)
    z=tuple(rng.sample(range(1,P),N)); base=alt(sea,z)
    for k in range(2,min(N,4)+1):
        agg=Counter(); counts=Counter()
        tuples=[tuple(rng.randint(-2*N,2*N) for _ in range(k-1)) for _ in range(20)]
        tuples=[m+(-sum(m),) for m in tuples]
        # Include all distinct possible m tuples in each aggregate at most once.
        tuples=list(dict.fromkeys(tuples))
        for m in tuples:
            rhs=0
            direct=sum(math.prod(pow(z[j],m_i,P) for j,m_i in zip(indices,m)) for indices in itertools.permutations(range(N),k))%P
            for inds in itertools.permutations(range(N),k):
                target=list(sea)
                for i,mi in zip(inds,m):target[i]+=mi
                rows+=1
                if len(set(target))<N:continue
                S=tuple(sorted(target));l=len(setsea-set(S))
                assert l<=k and l!=1 and sum(S)==0
                sg=sign(target)
                rhs=(rhs+sg*alt(S,z))%P
                agg[S]+=sg;counts[S]+=1
                if l and all(mi==0 or abs(mi)>=Q(5,4)*N for mi in m):
                    a=list(setsea-set(S));u=list(set(S)-setsea)
                    r2=math.prod(Q(N*N+x*x) for x in a)/math.prod(Q(N*N+x*x) for x in u)
                    kap=Q(5,4)/Q(25,16)
                    assert r2<=kap**l
                    hard+=1
            assert direct*base%P==rhs
            identities+=1
        for S,n in counts.items():
            l=len(setsea-set(S))
            assert abs(agg[S])<=n<=math.factorial(k)**2*N**(k-l)
            coeffs+=1
        for D in (1,2,3,5,10,20):
            for l in range(2,min(k,N)+1):
                subset=[S for S in counts if len(setsea-set(S))==l and sum(h-abs(a) for a in setsea-set(S))+sum(abs(u)-h for u in set(S)-setsea)<=D]
                assert len(subset)<=2**(2*l)*(D+1)**(2*l-1)
                depthchecks+=1
print(f"PASS: {identities} exact independent factorial identities, {rows} row assignments, {coeffs} aggregated coefficient bounds, {hard} rational hard-gap tests, {depthchecks} depth-cardinality controls.")
