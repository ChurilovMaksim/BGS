"""Finite exact arithmetic controls for the square-root void jet readout.

Does not test native limiting void, W6 pressure or infinite product.
Uses integer recurrence, exact rational finite product jets and exact
indistinguishable abstract moment laws; no matrix or external libraries.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as Q
from math import ceil, factorial, log, prod, sqrt
from random import Random
import json

def scaled_cheb(r, x, y):
    if r == 0:
        return 1
    a, b = 1, x
    for _ in range(1, r):
        a,b = b,2*x*b-y*y*a
    return b

def cheb_test():
    points=0
    for M in [2,3,7,10,16,41,64,100,256,512,1024,1681]:
        for eps in [Q(1,4),Q(1,16),Q(1,100),Q(1,1000)]:
            # Add one for safe integer rounding; all ensuing inequalities exact.
            r=ceil(sqrt(M)/2*log(float(2/eps)))+1
            den=scaled_cheb(r,M+1,M-1)
            assert den>0
            assert Q(scaled_cheb(r,M+1,M-1),den)==1
            for q in range(1,M+1):
                assert abs(Q(scaled_cheb(r,M+1-2*q,M-1),den))<=eps
                points+=1
    return points

def polymul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def polyadd(a,b,scale=1):
    out=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,y in enumerate(b): out[i]+=y*scale
    return out

def coeff_test():
    checks=0
    for M in range(2,30):
        A=[Q(M+1,M-1),Q(-2*M,M-1)]
        T0,T1=[Q(1)],A
        for r in range(1,21):
            p=[v/sum(T1[j]*0**j for j,v in enumerate(T1)) for v in T1]
            assert p[0]==1
            assert sum(map(abs,p))<=15**r
            T0,T1=T1,polyadd([2*v for v in polymul(A,T1)],T0,scale=Q(-1))
            checks+=1
    return checks

def expt(v,r):
    return [Q(v**k,factorial(k)) for k in range(r+1)]

def marker_test():
    rng=Random(39807)
    checks=0
    for r in range(1,10):
        for _ in range(30):
            # Real formal exponential marker; the physical i is an analytic change of variable.
            values=[rng.randrange(-5,6) for _ in range(rng.randrange(1,11))]
            product={(0,0):Q(1)}
            for v in values:
                ev=expt(v,r)
                neutral=[(x+y)/2 for x,y in zip(ev,expt(-v,r))]
                factor={(k,0):neutral[k] for k in range(r+1)}
                factor.update({(k,1):ev[k]-neutral[k] for k in range(r+1)})
                out={}
                for (i,j),x in product.items():
                    for (k,l),y in factor.items():
                        if i+k<=r:
                            out[i+k,j+l]=out.get((i+k,j+l),Q(0))+x*y
                product=out
            for k in range(r+1):
                assert sum(x for (i,j),x in product.items() if i==k and j<=r)==Q(sum(values)**k,factorial(k))
                assert all(x==0 for (i,j),x in product.items() if i==k and j>k)
                checks+=1
    return checks

def indistinguishable():
    cases=0
    smallest=None
    for M in [16,64,256,1024,4096,16384]:
        for d in [1,2,3,4,8,16]:
            if d*d>M-1: continue
            # Barycentric annihilator on d+1 quadratic nodes.
            q=[1+(M-1)*j*j//(d*d) for j in range(d+1)]
            assert len(set(q))==d+1
            a=[Q(1,prod(t-u for u in q if t!=u)) for t in q]
            mass=sum(abs(z) for z in a)
            pos=[2*max(z,Q(0))/mass for z in a]
            neg=[2*max(-z,Q(0))/mass for z in a]
            assert sum(pos)==sum(neg)==1
            for degree in range(d):
                assert sum(w*t**degree for w,t in zip(pos,q))==sum(w*t**degree for w,t in zip(neg,q))
            Hplus=sum(w*(1-Q(1,t)) for w,t in zip(pos,q))
            Hminus=sum(w*(1-Q(1,t)) for w,t in zip(neg,q))
            gap=abs(Hplus-Hminus)
            assert gap>Q(1,8)
            smallest=gap if smallest is None else min(smallest,gap)
            cases+=1
    return cases,str(smallest)

if __name__=="__main__":
    pairs, gap=indistinguishable()
    print(json.dumps({"status":"PASS","exact_chebyshev_integer_values":cheb_test(),
        "exact_polynomial_coefficient_budgets":coeff_test(),
        "exact_finite_marker_jet_orders":marker_test(),
        "exact_moment_indistinguishable_mean_one_pair_laws":pairs,
        "least_void_difference_exact":gap,
        "scope":"finite exact algebra only; no native limiting statistics or infinite W6 verified"},sort_keys=True))
