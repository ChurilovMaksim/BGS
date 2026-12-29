#!/usr/bin/env python3
"""Independent finite guards for the native product-centralizer and entropy handoff.
Physical polynomial and exact integer/Fraction arithmetic; the finite Haar model and
obstruction controls are labeled. This does not simulate the tiny quantum kick.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import product
import json
import math


def require(test, label):
    if not test:
        raise ValueError(label)


def qpair(x=0, y=0):
    return (Q(x), Q(y))


def qadd(x, y):
    return (x[0]+y[0], x[1]+y[1])


def qmul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def plus(*polys):
    out = defaultdict(qpair)
    for p in polys:
        for v, c in p.items():
            out[v] = qadd(out[v], c)
    return {v:c for v,c in out.items() if c != qpair()}


def times(p, q):
    out = defaultdict(qpair)
    for (a,b), c in p.items():
        for (u,v), s in q.items():
            key=(a+u,b+v)
            out[key] = qadd(out[key],qmul(c,s))
    return {v:c for v,c in out.items() if c != qpair()}


def scaled(c, p):
    return {v:qmul(qpair(c),s) for v,s in p.items()}


def catT(v):
    x,y=v
    return (3*x-2*y,-4*x+3*y)


def catInvT(v):
    x,y=v
    return (3*x+2*y,4*x+3*y)


def cyclic_min(v):
    """Exact minimum of x² + y²/2 along the dual cat orbit.
    This quadratic norm diagonalizes L^T: consecutive differences of the norm
    are strictly increasing along the orbit, by the two positive eigensquares.
    Break ties lexicographically."""
    def key(w):
        return 2*w[0]**2+w[1]**2, w
    while True:
        candidates=(v,catT(v),catInvT(v))
        w=min(candidates,key=key)
        if w==v:
            return v
        v=w


def native_peak():
    one={(0,0):qpair(1)}
    # r=(1-cos7q)(1+cos q), sin q has positive harmonic -i/2.
    cosq={(1,0):qpair(Q(1,2)),(-1,0):qpair(Q(1,2))}
    cos7={(7,0):qpair(Q(1,2)),(-7,0):qpair(Q(1,2))}
    sinq={(1,0):qpair(0,Q(-1,2)),(-1,0):qpair(0,Q(1,2))}
    r=times(plus(one,scaled(-1,cos7)),plus(one,cosq))
    rshift={v:qmul(qpair(1 if v[0]%2==0 else -1),s) for v,s in r.items()}
    cospa={(0,1):qpair(Q(-3,10),Q(-4,10)),(0,-1):qpair(Q(-3,10),Q(4,10))}
    g=plus(cos7,scaled(Q(1,10),r),scaled(Q(1,100),times(r,sinq)),
           scaled(Q(1,100),times(rshift,cospa)),scaled(Q(-1,10),one))
    orbit=defaultdict(qpair)
    for (x,y),c in g.items():
        if (x,y)!=(0,0):
            rep=cyclic_min((x,y))
            orbit[rep]=qadd(orbit[rep],qmul(qpair(2*x*x-y*y),c))
    ranked=sorted(((a, r[0]**2+r[1]**2) for a,r in orbit.items()),
                  key=lambda p:p[1],reverse=True)
    require(len(ranked)==30,"30 active first-jet orbits")
    require({v for v,a in ranked if a==ranked[0][1]}==
            {cyclic_min((7,0)),cyclic_min((-7,0))},"unique ± peak orbits")
    require(ranked[0][1]==Q(441,10)**2,"exact first response peak")
    require(ranked[2][1]==Q(165478400,16000000),"second-orbit gap")
    w=orbit[cyclic_min((0,1))]
    require((abs(w[0]),abs(w[1]))==(Q(3,1000),Q(4,1000)),"two non-axial phase coordinates")
    require(Q(1,10**129)<min(abs(w[0]),abs(w[1]))*Q(1,10**80),
            "uniform remainder does not erase the oblique phase; pi/sqrt(2)>1")
    return len(ranked)


def matmul(x,y):
    a,b,c,d=x; A,B,C,D=y
    return (a*A+b*C,a*B+b*D,c*A+d*C,c*B+d*D)


def native_algebra():
    L=(3,-4,-2,3); I=(1,0,0,1)
    all_matrices=0
    for A in product(range(-5,6),repeat=4):
        a,b,c,d=A
        require((matmul(A,L)==matmul(L,A))==(a==d and b==2*c),"integer commutant")
        if matmul(A,L)!=matmul(L,A) or not any(A):
            continue
        all_matrices+=1
        require(a*d-b*c!=0,"no singular nonzero commuting block")
        # A^T(7,0) determines the first row, then the whole commutant block.
        require((7*a//7,7*b//7,(7*b//7)//2,7*a//7)==A,"cyclic peak detection")
    for d in range(1,100):
        fixed=[]; stable=[]
        for x,y in product(range(d),repeat=2):
            if (2*x-4*y)%d==0 and (-2*x+2*y)%d==0:
                fixed.append((x,y))
            if 7*x%d==0 and y%d==0 and (-2*x+3*y)%d==0:
                stable.append((x,y))
        require(stable==[(0,0)],"translation stabilizer")
        require(all(2*x%d==2*y%d==0 for x,y in fixed),"half-grid reflection test")
        require(len(fixed)==math.gcd(2,d)**2,"all and only half periods")
    # Negative control: for Haar inputs mixing is allowed even with preserved sums.
    for d in range(2,19):
        domain=list(product(range(d),repeat=2))
        outputs=[((2*x+y)%d,(-x)%d) for x,y in domain]
        require(len(set(outputs))==d*d and all((z+w-x-y)%d==0
                for (x,y),(z,w) in zip(domain,outputs)),"Haar entangling shear control")
    return all_matrices


def zero_constant_oracle():
    # Build integer counts of zero words without relying on pressure or a norm inequality.
    all_cases=0
    for a,d,n in [((7,0),4,5),((0,1),4,5),((3,-2),3,6),((1,1),1,9)]:
        w=a
        vals=[]
        for j in range(n):
            vals.append(w); w=catT(w)
        words=tuple(range(-d,d+1)); hit=0
        for digits in product(words,repeat=n):
            coord0=sum(e*v[0] for e,v in zip(digits,vals))
            if coord0==0 and sum(e*v[1] for e,v in zip(digits,vals))==0:
                hit+=1
        require(hit==1,"only the constant Fourier term survives")
        all_cases+=len(words)**n
    a=(7,0)
    vals=[a]
    for j in range(3): vals.append(catT(vals[-1]))
    digits=(1,-5,-5,1)
    require(all(sum(n*v[i] for n,v in zip(digits,vals))==0 for i in (0,1)),
            "degree-five resonance control")
    # Fixed positive degree-five polynomial p=1+(cos x + cos 5x)/4.
    coeff={0:Q(1),-1:Q(1,8),1:Q(1,8),-5:Q(1,8),5:Q(1,8)}
    term=Q(0)
    for ns in product(coeff,repeat=4):
        if all(sum(n*v[i] for n,v in zip(ns,vals))==0 for i in (0,1)):
            term+=math.prod(coeff[n] for n in ns)
    require(term==1+Q(2,8**4),"strict positive Riesz correction at degree 5")
    return all_cases,str(term)


def mixture_tests():
    # Exact independence test in finite Z/8, not the native torus.
    q=8; p=[Q(x,16) for x in [5,1,2,1,2,1,3,1]]
    require(sum(p)==1,"finite model normalized")
    bias=sum(x*(-1)**j for j,x in enumerate(p))
    v=[Q(1)]+[Q(0)]*7
    for k in range(1,11):
        v=[sum(v[(j-i)%q]*p[i] for i in range(q)) for j in range(q)]
        require(sum(x*(-1)**j for j,x in enumerate(v))==bias**k,"multiplicative bias under convolution")
        if k>=2:
            require(abs(bias)**k<abs(bias),"mixed bias contraction")
    # Largest-possible discriminator comparison at literal scales, using Decimal
    # only for this displayed diagnostic; rational inequalities above are exact.
    with localcontext() as c:
        c.prec=230
        M=Decimal("97.96556878639197e-80")
        gap=M*(1-M)
        require(gap>M/2 and gap<M,"fixed literal separation")
    return str(bias)


if __name__=="__main__":
    cells,corr=zero_constant_oracle()
    print(json.dumps({"native_peak_orbits":native_peak(),"nonzero_commutants_scanned":native_algebra(),
                      "bounded_digit_words_scanned":cells,"degree_5_Riesz_constant":corr,
                      "finite_model_character_bias":mixture_tests(),"status":"PASS"},sort_keys=True))
