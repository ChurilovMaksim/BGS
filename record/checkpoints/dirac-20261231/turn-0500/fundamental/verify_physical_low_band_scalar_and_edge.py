"""Exact native 32-level lower, finite convolutions and positive-edge controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import cmath
import json
import math
import random


def support_segments(N):
    lo,mi,hi=5*N//4+1, 6*N//4,(7*N-1)//4
    return [(lo,mi,4,-5*N),(mi+1,hi,-4,7*N)]


def polysum(a,b,poly,degree):
    if a>b:return 0
    n=b-a+1
    row=[poly(a+j) for j in range(degree+1)]
    out=0
    for j in range(degree+1):
        out+=row[0]*math.comb(n,j+1)
        row=[v-u for u,v in zip(row,row[1:])]
    return out


def overlaps(N,h):
    pieces=support_segments(N)
    res=0
    for a,b,q,r in pieces:
        for A,B,Q,R in pieces:
            lo,hi=max(a,A-h),min(b,B-h)
            res+=polysum(lo,hi,lambda m:(q*m+r)**2*(Q*(m+h)+R)**2,4)
    return res


def norm(N):
    return sum(polysum(a,b,lambda m:(q*m+r)**2,2) for a,b,q,r in support_segments(N))


def run():
    rng=random.Random(631234)
    sums=native=scalar=edge=convex=0
    for N in range(5,180,2):
        def raw(m):return max(0,N-abs(4*m-6*N))**2
        lo,hi=5*N//4+1,(7*N-1)//4
        assert norm(N)==sum(raw(m) for m in range(lo,hi+1))
        for h in range(0,(hi-lo)+2):
            assert overlaps(N,h)==sum(raw(m)*raw(m+h) for m in range(lo,hi+1))
            sums+=1
    lbs=[]
    for n in range(1,33):
        N=41**n; T=5*N//41
        d=F(1,10**20) if n<=24 else F(6,10**12) if n<=29 else F(965,10**7)
        lb=sum(F(2*N*overlaps(N,j*T),norm(N)**2)*(1-F(44,7)*j*d)**2 for j in range(1,5))
        assert lb>F(461,100) and lb>51*F(5,56)
        lbs.append(lb);native+=1
    # Probability identities and tangent parabola cost, all with exact rationals.
    assert 4*F(1,4)*(F(1,2*4)-F(1,4*7))==F(5,56)
    assert 36*F(2,4*5)==F(18,5) and F(18,5)-F(5,56)==F(983,280)
    for i in range(101):
        h=F(i,200)
        for j in range(151):
            d=F(j,100)
            assert max(0,h-d)<=h*(1-d)**2
            convex+=1
    # Every tested spectrum is deterministic; here are exact full matrix-phase
    # traces versus pair kernels, including double labels and m=n.
    for N in (9,13,17,21,29):
        mos=list(range(5*N//4+1,(7*N-1)//4+1))
        W=[max(0,N-abs(4*m-6*N))**2/norm(N) for m in mos]
        for trial in range(4):
            Z=[cmath.exp(2j*math.pi*rng.randrange(12*N)/(12*N)) for _ in range(N)]
            def tr(h):return sum(z**h for z in Z)
            low=(2/N)*sum((overlaps(N,h)/norm(N)**2)*abs(tr(h))**2 for h in range(1,N//2+1))
            direct=0
            rows=[[] for _ in range(7)]
            for i,z in enumerate(Z):
                for j,u in enumerate(Z):
                    if i==j:continue
                    a=sum(w*(z/u)**m for w,m in zip(W,mos))
                    direct+=abs(a)**2/N
                    for k in range(7):rows[k].append(a.real**2*((1+a.real)/2)**k/N)
            assert abs(direct-low-N*sum(w*w for w in W)+1)<8e-13
            q=[sum(row) for row in rows]
            assert all(-1e-14<=after<=before+1e-12 for before,after in zip(q,q[1:]))
            scalar+=1;edge+=len(q)
    return dict(exact_piecewise_convolutions=sums,exact_tower_positivity_levels=native,
                smallest_certified_lower=float(min(lbs)),exact_convexity_budgets=convex,
                full_spectral_pair_identities=scalar,positive_lazy_edge_moments=edge)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
