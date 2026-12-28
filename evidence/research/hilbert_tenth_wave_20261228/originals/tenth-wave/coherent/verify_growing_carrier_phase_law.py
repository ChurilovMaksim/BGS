"""Exact finite carrier, quotient, and charge-budget constituent tests.
No approximation of native W6 asymptotics is attempted.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from collections import defaultdict, Counter
from fractions import Fraction
from math import gcd, factorial
from random import Random
from functools import lru_cache
rng=Random(19211227)
@lru_cache(None)
def sums(n,p,q):
    z={0:1}
    for sign in [1]*p+[-1]*q:
        w=defaultdict(int)
        for a,v in z.items():
            for b in range(n):w[a+sign*b]+=v
        z=dict(w)
    assert sum(z.values())==n**(p+q)
    return z
pair_checks=carrier_cases=0
for n in range(2,26):
    for k in range(2,13):
        s=2*k;total=sums(n,k,k)[0];P=Fraction(total,n**s)
        # Broad finite absolute bounds, no asymptotic constants inferred.
        assert P*P*n*n*k>=Fraction(1,100)
        for p,q,si,sj in [(k-2,k,1,1),(k-1,k-1,1,-1),(k,k-2,-1,-1)]:
            rest=sums(n,p,q);maxp=Fraction(max(rest.values()),n**(s-2))
            assert maxp*maxp*n*n*(s-2)<=100
            probs={(u,v):Fraction(rest.get(-si*u-sj*v,0),total) for u,v in product(range(n),repeat=2)}
            assert sum(probs.values())==1
            assert all(pv<=Fraction(10,n*n) for pv in probs.values())
            # Shift interval to positive macroscopic-style integers; pair gcd expectation.
            shift=2*n
            avg=sum(Fraction(gcd(shift+u,shift+v),n*n) for u,v in probs)
            actual=sum(gcd(shift+u,shift+v)*pv for (u,v),pv in probs.items())
            assert actual<=10*avg
            pair_checks+=len(probs)
        carrier_cases+=1
print('Exact balanced clock carrier cases / pair conditional probabilities:',carrier_cases,pair_checks)
# Explicit enumeration of carrier row budget/Markov, duplicates become bad.
rows=markov=duplicates=0
for n,s in [(4,4),(5,4),(6,4),(4,6),(5,6),(6,6)]:
    base=10;T=9;hist=Counter();total_budget=0
    for xs in product(range(base,base+n),repeat=s):
        if sum(xs[:s//2])!=sum(xs[s//2:]):continue
        g=[sum(gcd(x,y) for j,y in enumerate(xs) if j!=i) for i,x in enumerate(xs)]
        bad=[i for i,v in enumerate(g) if v>T]
        assert len(bad)*T<=sum(g)
        for i,x in enumerate(xs):
            if xs.count(x)>1:
                assert i in bad;duplicates+=1
        hist[len(bad)]+=1;total_budget+=sum(g);rows+=1
    count=sum(hist.values());assert count==sums(n,s//2,s//2)[0]
    for L in range(1,s+1):
        # Exact deterministic bad count budget plus averaging Markov.
        assert sum(v for j,v in hist.items() if j>=L)*L*T<=total_budget
        markov+=1
print('Exact carrier row budget tuples / Markov thresholds / duplicate slots forced bad:',rows,markov,duplicates)
# Exact independent quartet sign construction for fixed balanced sign positions.
quartets=0
for q in (1,2):
    seen=set()
    for flips in product(range(2),repeat=q):
        plus=[];minus=[]
        for j,f in enumerate(flips):
            a=10+4*j;outer=(a,a+3);inner=(a+1,a+2)
            if f:outer,inner=inner,outer
            plus+=outer;minus+=inner
        for x,y in product(permutations(plus),permutations(minus)):
            assert len(set(x+y))==4*q and sum(x)==sum(y)
            assert (x,y) not in seen;seen.add((x,y))
    assert len(seen)==2**q*factorial(2*q)**2
    quartets+=len(seen)
print('Explicit ordered distinct quartet carrier assignments:',quartets)
# Exact conditional quotient pullback of original outside-image preimage.
L=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(c,a):return tuple(c*x for x in a)
def mm(a,b):
    p,q,r,s=a;u,v,w,z=b
    return p*u+q*w,p*v+q*z,r*u+s*w,r*v+s*z
def det(a):return a[0]*a[3]-a[1]*a[2]
def pw(k):
    a=I;b=L if k>=0 else Li;k=abs(k)
    while k:
        if k&1:a=mm(a,b)
        k//=2;b=mm(b,b)
    return a
def mv(a,x,d):return ((a[0]*x[0]+a[1]*x[1])%d,(a[2]*x[0]+a[3]*x[1])%d)
def plus(a,b,d):return tuple((x+y)%d for x,y in zip(a,b))
def sub(a,b,d):return tuple((x-y)%d for x,y in zip(a,b))
def sumset(a,b,d):return {plus(u,v,d) for u in a for v in b}
def roots(m,d):return [x for x in product(range(d),repeat=2) if mv(pw(m),x,d)==x]
def sig(v,gs,d):return tuple(sum(a*b for a,b in zip(v,x))%d for x in gs)
quotient_cases=preimage_members=quotient_fibers=affine_checks=0
for d in (4,6,8,10,12):
    chars=list(product(range(d),repeat=2));G={m:roots(m,d) for m in range(1,13)}
    for _ in range(20):
        s=rng.randint(3,8);ms=[rng.randint(1,12) for j in range(s)]
        cs=[rng.choice([-3,-2,-1,1,2,3]) for j in range(s)];cols=[sc(c,pw(rng.randint(-6,6))) for c in cs]
        As=[{mv(C,x,d) for x in G[m]} for C,m in zip(cols,ms)]
        good=set(rng.sample(range(s),rng.randint(1,s-1)));bad=set(range(s))-good
        Bbad={(0,0)}
        for j in bad:Bbad=sumset(Bbad,As[j],d)
        # Choose quotient representatives uniformly by subtracting one original
        # outside-image character per attainable bad restriction.
        bins=defaultdict(list);Bgen=sorted(Bbad)
        for a in chars:bins[sig(a,Bgen,d)].append(a)
        annih={a for a in chars if all(v==0 for v in sig(a,Bgen,d))}
        for vs in bins.values():
            a=vs[0];assert {sub(x,a,d) for x in vs}==annih
            quotient_fibers+=1
        # Original fiber of a randomly chosen attainable eta: every good root
        # projects to an affine coset of its full outside preimage.
        samples=[rng.choice(G[m]) for m in ms];eta=(0,0)
        for C,x in zip(cols,samples):eta=plus(eta,mv(C,x,d),d)
        for j in good:
            B=Bbad
            for u in good-{j}:B=sumset(B,As[u],d)
            K=[x for x in G[ms[j]] if mv(cols[j],x,d) in B]
            Q=I
            for u,n in enumerate(ms):
                if u!=j:Q=mm(Q,add(pw(gcd(ms[j],n)),sc(-1,I)))
            T=mm(cols[j],Q);D=abs(det(T));assert D>0
            assert all(mv(T,x,d)==(0,0) and all(t*D%d==0 for t in x) for x in K)
            preimage_members+=len(K)
            feasible={x for x in G[ms[j]] if sub(eta,mv(cols[j],x,d),d) in B}
            assert feasible=={plus(samples[j],x,d) for x in K}
            affine_checks+=len(feasible)
        quotient_cases+=1
print('Native grid good/bad quotient cases / bad-restriction character fibers / full preimage members / original affine projection checks:',quotient_cases,quotient_fibers,preimage_members,affine_checks)
# Nonconstant Fourier charge budget: multiply per-factor coefficient norm
# polynomial; compare with direct expansion for small dimensions and exact
# growing polynomial recurrence for large dimensions.
charge_checks=0
for _ in range(220):
    l=rng.randint(1,45);A=[Fraction(rng.randint(0,10),10) for _ in range(l)];B=[Fraction(rng.randint(0,10),10) for _ in range(l)]
    rho=Fraction(1,rng.randint(2,20));poly=[Fraction(1)];cap=[Fraction(1)]
    for a,b in zip(A,B):
        q=[Fraction(0)]*(len(poly)+1);r=[Fraction(0)]*(len(cap)+1)
        for k,x in enumerate(poly):q[k]+=a*x;q[k+1]+=b*x
        for k,x in enumerate(cap):r[k]+=x;r[k+1]+=b*x
        poly=q;cap=r
    lhs=sum(poly[k]*rho**k for k in range(1,l+1));rhs=sum(cap[k]*rho**k for k in range(1,l+1))
    prod=Fraction(1)
    for b in B:prod*=1+b*rho
    assert lhs<=rhs==prod-1
    if l<=10:
        direct=Fraction(0)
        for v in product((0,1),repeat=l):
            if not any(v):continue
            z=Fraction(1)
            for j,w in enumerate(v):z*=B[j]*rho if w else A[j]
            direct+=z
        assert direct==lhs
    charge_checks+=1
print('Exact growing nonconstant Fourier charge budgets:',charge_checks)
print('PASS: finite constituent checks; no native W6 limit inferred.')
