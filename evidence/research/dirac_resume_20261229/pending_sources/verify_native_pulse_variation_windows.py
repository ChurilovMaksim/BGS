"""Finite fourth-moment, signed-lag, irregular-calendar and critical clustered-clock controls.
Exact integer/rational core; separately labelled deterministic double-precision center fit.
Not a computation of the true asymptotic fixed-map energy or a test of a conjectural plateau.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import cmath
import json
import math
import random


def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def tr(A):
    return sum(row[i] for i,row in enumerate(A))


def gaussian_factors(a,b):
    """Independent exact standard complex Gaussian circular monomials."""
    return math.prod(math.factorial(k) for k in a) if a==b else 0


def quadratic(A):
    n=len(A); z=(0,)*n; p=Counter({(z,z):-tr(A)})
    for i in range(n):
        for j in range(n):
            v=tuple(int(k==i) for k in range(n)); w=tuple(int(k==j) for k in range(n)); p[v,w]+=A[i][j]
    return p


def square(p):
    result=Counter()
    for (a,b),c in p.items():
        for (u,v),d in p.items():
            key=tuple(x+y for x,y in zip(a,u)),tuple(x+y for x,y in zip(b,v)); result[key]+=c*d
    return result


def Gaussian_cov_square(A,B):
    a=square(quadratic(A)); b=square(quadratic(B))
    mu=sum(z*gaussian_factors(v,w) for (v,w),z in a.items()); nu=sum(z*gaussian_factors(v,w) for (v,w),z in b.items()); s=0
    for (i,j),u in a.items():
        for (k,l),v in b.items():
            x=tuple(a+b for a,b in zip(i,k)); y=tuple(a+b for a,b in zip(j,l)); s+=u*v*gaussian_factors(x,y)
    return s-mu*nu


def controls():
    ct=Counter(); rnd=random.Random(497855)
    for s,t in product(range(23), repeat=2):
        counted=Counter(v-r for r in range(s) for v in range(t))
        for k in range(-23,24):
            exact=max(0,min(s,t-k)-max(0,-k)); assert counted[k]==exact
            ct['signed_lag_window_cardinalities']+=1
    for _ in range(120):
        n=rnd.choice([1,2,3]); A0=[[rnd.randrange(-3,4) for _ in range(n)] for _ in range(n)]; B0=[[rnd.randrange(-3,4) for _ in range(n)] for _ in range(n)]
        A=mul(A0,list(zip(*A0))); B=mul(B0,list(zip(*B0))); AB=mul(A,B)
        grouped=tr(mul(mul(A,A),mul(B,B))); alternating=tr(mul(AB,AB)); q0=tr(AB)
        expected=2*q0*q0+4*grouped+2*alternating
        assert min(grouped,alternating,q0)>=0 and Gaussian_cov_square(A,B)==expected and expected>=2*q0*q0
        ct['exact_independent_complex_Gaussian_covariances']+=1
        ct['noncommuting_covariances']+=int(mul(A,B)!=mul(B,A))
    for d in range(2,27):
        J=max(1,d-1)
        for a,b in product(range(-d-1,d+2,2), range(1,3*d+1,3)):
            count=sum(v%d==0 for v in range(a,a+b)); assert count<=(b+J-1)//J
            ct['critical_clock_Bessel_budgets']+=1
        for L in range(1,d+1):
            # Tiles cover a whole number of d-cycles; Gram is Euclidean overlap in this model.
            H=d//math.gcd(d,L); v=[{h%d for h in range(i*L,(i+1)*L)} for i in range(H)]; g=[len(x&y) for x in v for y in v]; sq_gram=Q(sum(g),H*H*L)
            assert sq_gram==Q(L,d)
            RV=Q(sum(2*u*u+6*u for u in g),H*H*L*L); assert RV>=2*sq_gram*sq_gram
            assert RV<=8*Q(L,d)
            ct['exact_critical_means_and_variations']+=1
        for _ in range(23):
            H=rnd.randint(2*d,7*d); start=rnd.randrange(-3*d,3*d); lengths=[]; i=0
            while i<H:
                z=min(H-i,rnd.randint(1,d)); lengths.append(z); i+=z
            blocks=[]; s=start
            for u in lengths:
                blocks.append({h%d for h in range(s,s+u)}); s+=u
            # Weighted QV mean one. Direct clock 4th-moment variance cancels variable cell lengths.
            direct=Q(sum(2*len(a&b)**2+6*len(a&b) for a in blocks for b in blocks),H*H)
            visits=Counter(h%d for h in range(start,start+H)); cap=Q((2*max(lengths)+6)*sum(z*z for z in visits.values()),H*H)
            assert direct<=cap and cap<=(2*max(lengths)+6)*Q((H+d-1)//d,H)
            ct['exact_irregular_calendar_variances']+=1
    # Nonlinear rigid translation inversion: exact comparison template distinct in each group;
    # only this control uses double precision. Synthetic data, not a Floquet eigenphase evaluation.
    for J,d in [(2,11),(3,17),(5,23),(8,41)]:
        ang=[2*math.pi*a/d for a in range(d)]; n=2*J+1
        def basis(x):return [1.]+[v for j in range(1,J+1) for v in (-math.sin(j*x),math.cos(j*x))]
        b0=list(map(basis,ang)); target_shift=[(rnd.random()-.5)*1e-4 for _ in range(n)]; target_shift[0]=0.
        def shifted(p):return [x+sum(a*b for a,b in zip(p,u)) for x,u in zip(ang,b0)]
        def moment(y):
            val=[sum(q-x for q,x in zip(y,ang))/d]
            for j in range(1,J+1):
                c=sum(cmath.exp(1j*j*q) for q in y)/(j*d); val.extend([c.real,c.imag]);
            return val
        tar=moment(shifted(target_shift)); p=[0.]*n
        for _ in range(15):
            v=moment(shifted(p));p=[a+(1 if j==0 else 2)*(t-x) for j,(a,t,x) in enumerate(zip(p,tar,v))]
        fitted=shifted(p); achieved=moment(fitted)
        assert max(abs(u-v) for u,v in zip(achieved,tar))<1e-13
        assert max(abs(u-v) for u,v in zip(p,target_shift))<1e-13
        assert abs(sum(x-u for x,u in zip(fitted,ang)))<2e-13
        assert min((fitted[(j+1)%d]-fitted[j])%(2*math.pi) for j in range(d))>5/d
        ct['floating_center_fits']+=1
    assert ct['noncommuting_covariances']>25
    return {'status':'PASS','coverage':dict(sorted(ct.items())),
            'scope':'exact finite Wick, signed delay, partition, and clock identities; four synthetic floating center fits; no asymptotic or native-energy numerical inference'}


if __name__=='__main__':
    print(json.dumps(controls(),sort_keys=True))
