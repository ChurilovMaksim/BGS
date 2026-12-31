#!/usr/bin/env python3
"""Finite author checks, not a proof of continuous DPP NA or asymptotic universality."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import combinations
import argparse, json, math, random, sys
import numpy as np
from scipy.integrate import quad

def require(condition, label):
    if not condition:
        raise RuntimeError(label)

def dist(a,b,n):
    t=(a-b)%n
    return min(t,n-t)

def counts(xs,b,m,L):
    out=[0]*m
    for x in xs:
        out[int(((x-b)%(m*L))//L)]+=1
    return tuple(out)

def run():
    rng=random.Random(920271)
    transport=0; vectors=0; tails=0; variances=0; na=0
    worst={"transport_slack":0.0,"bernoulli_min_tail":1.0,
           "variance_min_slack":float("inf"),"negative_association_max_excess":-1.0}
    for n in range(3,14):
        for m in range(2,n+1):
            L=F(n,m)
            for _ in range(12):
                x=[F(rng.randrange(0,12*n),12) for _ in range(n)]
                y=[F(rng.randrange(0,12*n),12) for _ in range(n)]
                events=sorted(set([F(0),L]+[z%L for z in x+y]))
                actual=sum((v-u)*sum(abs(a-b) for a,b in zip(counts(x,(u+v)/2,m,L),counts(y,(u+v)/2,m,L))) for u,v in zip(events,events[1:]))/L
                budget=2*sum(dist(a,b,n) for a,b in zip(x,y))/L
                require(actual<=budget,"random-boundary exact inequality")
                worst["transport_slack"]=max(worst["transport_slack"],float(actual-budget))
                rot=sorted(set([F(0),F(n)]+[(j*L-z)%n for j in range(m) for z in y]))
                possible={counts([(z+r)%n for z in y],F(0),m,L) for r in rot}
                possible|={counts([(z+(u+v)/2)%n for z in y],F(0),m,L) for u,v in zip(rot,rot[1:])}
                require(len(possible)<=2*n*m+1,"rotation finite set")
                transport+=1; vectors+=1
    # Inhomogeneous Poisson-binomial probabilities exact, tails checked using rational comparison.
    for _ in range(260):
        ps=[F(rng.randrange(21),20) for _ in range(rng.randrange(8,70))]
        mu=sum(ps); var=sum(p*(1-p) for p in ps)
        if var<1: continue
        mass=[F(1)]
        for p in ps:
            nxt=[F(0)]*(len(mass)+1)
            for i,z in enumerate(mass):
                nxt[i]+=z*(1-p); nxt[i+1]+=z*p
            mass=nxt
        hi=sum(z for i,z in enumerate(mass) if i>=mu and 64*(i-mu)**2>=var)
        lo=sum(z for i,z in enumerate(mass) if i<=mu and 64*(i-mu)**2>=var)
        require(hi>=F(1,64) and lo>=F(1,64),"two tails")
        require(sum(z*(i-mu)**4 for i,z in enumerate(mass))<=4*var*var,"fourth moment")
        worst["bernoulli_min_tail"]=min(worst["bernoulli_min_tail"],float(hi),float(lo)); tails+=1
    for n in [8,17,31,64,127]:
        for m in [2,3,4,7]:
            if m>n: continue
            L=n/m
            def k2(u):
                return 1. if u==0 else (math.sin(math.pi*u)/(n*math.sin(math.pi*u/n)))**2
            # exact continuous variance from ordered difference variable
            v=2*quad(lambda u:min(u,L)*k2(u),0,n/2,epsabs=1e-10,limit=400,points=[L] if L<n/2 else None)[0]
            lower=sum(1/(j+1) for j in range(1,math.floor(L)))/math.pi**2
            require(v+1e-9>=lower,"variance bound")
            worst["variance_min_slack"]=min(worst["variance_min_slack"],v-lower); variances+=1
    # Finite discrete Fourier projection DPP (separate numerical sanity check of NA).
    for n,M in [(3,9),(4,10),(5,12)]:
        U=np.exp(2j*np.pi*np.arange(M)[:,None]*np.arange(n)[None,:]/M)/np.sqrt(M)
        subs=np.array(list(combinations(range(M),n)))
        prob=np.array([abs(np.linalg.det(U[s]))**2 for s in subs])
        require(abs(float(prob.sum())-1)<1e-10,"discrete DPP normalization")
        ct=np.column_stack([np.sum((subs>=a)&(subs<b),axis=1) for a,b in [(0,M//3),(M//3,2*M//3),(2*M//3,M)]])
        for a,b in combinations(range(3),2):
            for i in range(1,n+1):
                for j in range(1,n+1):
                    for op in [np.greater_equal,np.less_equal]:
                        v=op(ct[:,a],i); w=op(ct[:,b],j)
                        excess=float(np.dot(prob,v*w)-np.dot(prob,v)*np.dot(prob,w))
                        require(excess<1e-10,"same-sign negative association")
                        worst["negative_association_max_excess"]=max(worst["negative_association_max_excess"],excess); na+=1
    return dict(status="PASS",transport=transport,rotations=vectors,bernoulli=tails,variance=variances,discrete_na=na,worst=worst,
                nonclaims="finite rational grid and numeric checks only; no proof of continuous negative association, asymptotic bounds, or BGS")
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args=parser.parse_args()
    require(__debug__, "optimized assertion entry forbidden")
    if args.negative_control:
        require(False,"deliberate false predicate")
    print(json.dumps(run(),sort_keys=True,indent=2))
if __name__=="__main__":
    main()
