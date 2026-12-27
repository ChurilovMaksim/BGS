#!/usr/bin/env python3
"""Independent finite exact controls for FLOW-017–021.
Stdlib integer/Fraction polynomial algebra; no inherited verifier calls,
no proof of asymptotic limits or physical trace estimates.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product
from collections import defaultdict,Counter
from math import factorial,comb
def ck(h,label):
    if not h:raise AssertionError(label)
def parts(n,lo=1):
    if n==0:yield ();return
    for j in range(lo,n+1):
        for p in parts(n-j,j):yield (j,)+p
def plus(d,k,v):
    d[k]+=v
def clean(d):return {k:v for k,v in d.items() if v}
# H_m from expansion product exp[(1-y^j)p_j x^j/j]; quotient by (1-y).
def hook_poly(m):
    hs=[defaultdict(F) for _ in range(m)]
    for part in parts(m):
        poly=[F(1)]
        for j,a in Counter(part).items():
            for idx in range(a):
                new=[F(0)]*(len(poly)+j)
                for k,v in enumerate(poly):new[k]+=v;new[k+j]-=v
                poly=new
            fac=j**a*factorial(a)
            poly=[v/fac for v in poly]
        # Divide by 1-y: quotient coefficients are cumulative sums.
        for k in range(m):hs[k][part]=sum(poly[:k+1])
        ck(sum(poly)==0,'divisible by 1-y')
    return [clean(h) for h in hs]
def zpart(p):return __import__('math').prod(j**a*factorial(a) for j,a in Counter(p).items())
def inner(a,b):return sum(v*b.get(p,0)*zpart(p) for p,v in a.items())
def cj(p):
    d=defaultdict(F)
    for i,u in enumerate(p):
        for k in range(1,u):
            d[tuple(sorted(p[:i]+p[i+1:]+(k,u-k)))]+=F(u,2)
    for i,j in product(range(len(p)),repeat=2):
        if i<j:
            d[tuple(sorted(tuple(v for k,v in enumerate(p) if k not in (i,j))+(p[i]+p[j],)))]+=p[i]*p[j]
    return clean(d)
def cpj(h):
    d=defaultdict(F)
    for p,v in h.items():
        for k,w in cj(p).items():d[k]+=v*w
    return clean(d)
def eval_hook(h,y):
    d=defaultdict(F)
    for r,pol in enumerate(h):
        for p,v in pol.items():d[p]+=v*y**r
    return clean(d)
def wick_pair(p,q):
    c,d=Counter(p),Counter(q);common=sorted(c.keys()&d.keys())
    for choices in product(*(range(min(c[j],d[j])+1) for j in common)):
        cc,dd=c.copy(),d.copy();coef=1
        for j,r in zip(common,choices):
            coef*=(-j)**r*factorial(r)*comb(c[j],r)*comb(d[j],r);cc[j]-=r;dd[j]-=r
        yield (tuple(sorted(cc.elements())),tuple(sorted(dd.elements()))),coef
def sqraw(h):
    return {(p,q):a*b for p,a in h.items() for q,b in h.items()}
H={m:hook_poly(m) for m in range(1,9)}
cases=0
for m,h in H.items():
    for r,v in enumerate(h):
        for j,w in enumerate(h):
            ck(inner(v,w)==int(r==j),'hook Gram')
        ck(cpj(v)==clean({p:a*F(m*(m-1-2*r),2) for p,a in v.items()}),'hook cut-and-join eig')
    for y in [F(0),F(1),F(3,2),F(2),F(-1)]:
        f=eval_hook(h,y);lhs=defaultdict(F);rhs=defaultdict(F,sqraw(f))
        for p,a in f.items():
            for q,b in f.items():
                for k,v in wick_pair(p,q):lhs[k]+=a*b*v
        rhs[(),()]-=m*y**(m-1)
        for k in range(1,m):
            fac=(1-y)**2*(m-k)*y**(m-k-1)
            for pq,v in sqraw(eval_hook(H[k],y)).items():rhs[pq]-=fac*v
        ck(clean(lhs)==clean(rhs),'all Wick contractions H3')
        cases+=1
print('FLOW021 exact hook Gram, cut/join eigenvectors m=1..8 and H3 Wick:',cases,'parameter cases')
# Clock mesh mass identity in pure arithmetic: geometric square requires
# convolution count N-|d| for d in -(N-1)..N-1.
for N in range(3,28,2):
    M=(N-1)//2
    for x in (F(1,2),F(2,3),F(4,5),F(1)):
        lhs=sum(F(N-abs(d),N*N)*x**d for d in range(-N+1,N))
        rhs=(sum(x**l for l in range(-M,M+1))/N)**2
        ck(lhs==rhs,'S5 mesh mass')
print('FLOW018 exact clock mesh square S5:',13*4,'cases')
# H27 exponent identity checked using rational normalized indices.
for N in range(7,26):
    for m in range(1,N//2+1):
        xi=F(m,N);t=F(3,7)
        first=-t*(m+F(m*(m-1),N))+F(N,2)*t*xi+F(3*m,2)*t*xi
        ck(first==-F(N,2)*t*xi*(1-xi)+t*xi,'first H27 exponent')
        for k in range(1,m):
            contraction=-t*(m+F(m*(m-1),N))+F(N,2)*t*xi+F(3*k,2)*t*xi+t*(m-k-1)*xi
            ck(contraction==-F(N,2)*t*xi*(1-F(k,N)),'contraction H27 exponent')
print('FLOW021 exact H27 exponent normalization')
# Cut/join operator self-adjointness, row sums under permutation class sizes,
# and extremal constant/sign eigenvectors, separately from hooks.
for q in range(1,9):
    pp=list(parts(q))
    # Under map T, constant function = sum p_lambda/z_lambda;
    # sign equals (-1)^(q-number of cycles).
    for sign in (1,-1):
        v={p:F(sign**(q-len(p)),zpart(p)) for p in pp}
        ck(cpj(v)==clean({p:a*sign*F(q*(q-1),2) for p,a in v.items()}),'cut/join extrema')
    for p in pp:
        d=cj(p)
        ck(sum(d.values())==q*(q-1)//2,'transposition count')
        for r in pp:
            ck(d.get(r,0)*zpart(r)==cj(r).get(p,0)*zpart(p),'Gram self-adjoint')
print('FLOW020 independent cut/join class counts and extrema q=1..8')
# G13 polynomial floor via interval endpoint (analytic proof in audit),
# and clock evaluation kernel exact at p_j=0, count partitions.
for Q in range(24):
    L=0
    while (L+1)*(L+2)<=Q:L+=1
    ck(L*(L+1)<=Q<(L+1)*(L+2),'G13 floor')
    ck(sum(1 for q in range(Q+1) for p in parts(q))>=F(33,32)**L,'clock kernel lower control')
print('FLOW020 exact degree budget and clock evaluation lower controls')
