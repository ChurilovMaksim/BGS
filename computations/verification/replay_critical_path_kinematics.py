#!/usr/bin/env python3
"""Independent controls for periodic visitation, projected mass, and weak chain rule.
All geometric integrations use fractions.Fraction; no physical-spectrum inference."""
from fractions import Fraction as F
import hashlib, json, math, random
from pathlib import Path
C = Path(__file__)
rng = random.Random(20261210)
T = [F(0), F(1,5), F(1,2), F(4,5), F(1)]
def need(ok, what):
    if not ok:
        raise ArithmeticError(what)
def hat(x): return max(F(0), 1-abs(x))
def pm(t): return 1+t+t*t
def datax(t,r,d):
    k=min(3,next((k for k in range(4) if T[k+1]>=t),3))
    return r+d[k]+(d[k+1]-d[k])*(t-T[k])/(T[k+1]-T[k])
def visitor_check(n,r,d,K):
    l,h=K
    lo=r+min(d)-h; hi=r+max(d)-l
    mlist=range(math.floor(-hi/n)-1,math.ceil((n-lo)/n)+2)
    cuts={F(0),F(n)}
    for m in mlist:
        for x in (lo+m*n,hi+m*n):
            if 0<x<n: cuts.add(x)
    ints=sorted(cuts); mass=F(0); peak=0
    for a,b in zip(ints,ints[1:]):
        o=(a+b)/2
        # Independently test collision with spatial K on each affine time segment.
        cnt=sum(any(min(r+m*n+d[k]-o,r+m*n+d[k+1]-o)<=h and
                    max(r+m*n+d[k]-o,r+m*n+d[k+1]-o)>=l
                    for k in range(4)) for m in mlist)
        peak=max(peak,cnt); mass+=(b-a)*cnt
    need(mass==h-l+max(d)-min(d), "visitor identity")
    return peak
def kinetic_check(n,r,d,origin):
    # Test (1+t+t²) hat(x). Integrate both derivative terms, exact Simpson on
    # every affine/time cell of a fixed spatial face; usable also at crossings.
    lo=r+min(d)-origin; hi=r+max(d)-origin
    mlist=range(math.floor((-1-hi)/n)-1,math.ceil((1-lo)/n)+2)
    flux=F(0); endpoints=F(0); nonzero=0
    for m in mlist:
        p=r+m*n-origin
        endpoints+=pm(T[-1])*hat(p+d[-1])-pm(T[0])*hat(p+d[0])
        for k in range(4):
            t0,t1=T[k:k+2]; v=(d[k+1]-d[k])/(t1-t0); y=p+d[k]
            cuts={t0,t1}
            if v:
                for x in (-1,0,1):
                    tc=t0+(x-y)/v
                    if t0<tc<t1: cuts.add(tc)
            cuts=sorted(cuts)
            for a,b in zip(cuts,cuts[1:]):
                mid=(a+b)/2; xx=y+v*(mid-t0)
                if not(-1<xx<1): continue
                slope=F(1) if xx<0 else F(-1)
                def integrand(t):
                    f=1+slope*(y+v*(t-t0))
                    return (1+2*t)*f+pm(t)*slope*v
                flux+=(b-a)*(integrand(a)+4*integrand(mid)+integrand(b))/6
                nonzero+=1
    need(flux==endpoints, (flux,endpoints))
    return nonzero
def fixed_time_projection(n,x):
    imgs=range(math.floor((-1-x)/n)-1,math.ceil((n+1-x)/n)+2)
    cuts=sorted({F(0),F(n)}|
                {x+m*n+h for m in imgs for h in (-1,0,1) if 0<x+m*n+h<n})
    y=lambda o:sum(hat(x+m*n-o) for m in imgs)
    need(sum((b-a)*(y(a)+y(b))/2 for a,b in zip(cuts,cuts[1:]))==1, "projected mass")
def run():
    visits=fluxes=projections=faces=many=maximage=0
    for _ in range(96):
        n=rng.choice([3,5,7,9,13]); r=F(rng.randrange(9*n),9)
        d=[F(0)]+[F(rng.randint(-6*n,6*n),3) for _ in range(4)]
        K=(F(-rng.randrange(18),7),F(1+rng.randrange(18),7))
        peak=visitor_check(n,r,d,K); visits+=1; maximage=max(maximage,peak)
        many+=(peak>1)
        for o in (F(rng.randrange(8*n),8),F(0)):
            faces+=kinetic_check(n,r,d,o); fluxes+=1
        for t in (F(0),F(3,10),F(9,10),F(1)):
            fixed_time_projection(n,datax(t,r,d)); projections+=1
    # Bounded-slope multimotion path: quadratic variation exact from piecewise-linear
    # paths interpolated at knots chosen on each 30*2^k-grid. Integer factor 30
    # avoids rounding so the expected factor 1/2 is exact.
    r,d=F(2,7),[F(0),F(4),F(-2),F(3,4),F(5)]
    def qv(M):
        pts=[datax(F(i,M),r,d) for i in range(M+1)]
        return sum((q-p)**2 for p,q in zip(pts,pts[1:]))
    Q=[qv(30*2**k) for k in range(6)]
    need(all(2*b==a for a,b in zip(Q,Q[1:])), "quadratic variation halvings")
    return dict(periodic_visitation_identities=visits, multi_image_families=many,
         max_simultaneous_visiting_images=maximage,
         spacetime_chain_rule_identities=fluxes, nonzero_affine_test_cells=faces,
         fixed_time_projection_identities=projections,
         piecewise_linear_dyadic_quadratic_variations=list(map(str,Q)))
if __name__=="__main__":
    out=run()
    print(json.dumps(dict(status="passed",exact_geometry=True,seed=20261210,
        source_sha256=hashlib.sha256(C.read_bytes()).hexdigest(),
        results=out,
        scope="Rational synthetic kinematics only; not a computation of any physical autocorrelation or limiting law."),indent=2))
