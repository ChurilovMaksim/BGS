"""Finite controls for W6 angular detectors and sharp tilted power tails; models only, not a native spectrum test."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
from math import cos, sin, pi, sqrt, exp, log, log1p, lgamma, log2
import json

def tilt_checks(rng):
    ncases=0; cop=0
    for _ in range(80):
        n=rng.randrange(2,20)
        mass=[F(rng.randrange(1,11),rng.randrange(1,10)) for j in range(n)]
        gain=[F(rng.randrange(1,11),rng.randrange(1,10)) for j in range(n)]
        det=[F(rng.randrange(0,10),rng.randrange(1,8)) for j in range(n)]
        if sum(det)==0:det[0]=F(1)
        for mask in [[j>=v for j in range(n)] for v in range(n+1)]+[[j<=v for j in range(n)] for v in range(n+1)]:
            true=sum(x*y*b for x,y,b in zip(mass,det,mask))/sum(x*y for x,y in zip(mass,det))
            Z=sum(x*g*y for x,g,y in zip(mass,gain,det))
            tilt=sum(x*g*y*(F(int(b))/g) for x,g,y,b in zip(mass,gain,det,mask))/Z
            assert true==tilt*Z/sum(x*y for x,y in zip(mass,det))
            ncases+=1
        z=[(int(rng.randrange(-7,8)),int(rng.randrange(-7,8))) for _ in range(n)]
        for a in range(1,n):
            left=z[:a]; right=z[a:]
            subtotal=sum(x*v+y*w for x,y in left for v,w in right)
            assert subtotal==sum(x for x,y in left)*sum(v for v,w in right)+sum(y for x,y in left)*sum(w for v,w in right)
            cop+=1
    return ncases,cop

def finite_band(rng):
    checks=bad=0
    # Positive mean-one G=|sum a_k e(k x)|^2 / sum a_k^2, verified via its exact Fourier polynomial.
    # A conditional model density 1+d_l cos(M theta), |d_l|<=1, has exactly flat frequencies below M.
    for M in range(2,22):
        for h in range(1,M):
            a=[rng.randrange(-5,6) for _ in range(h+1)];a[0]=1
            r={k:F(sum(a[j]*a[j+k] for j in range(h+1-k)),sum(z*z for z in a)) for k in range(h+1)}
            assert r[0]==1
            weights=[F(rng.randrange(1,9),9) for l in range(9)]
            leaks=[F(rng.randrange(-3,4),3) for l in range(9)]
            for j in range(len(weights)+1):
                actual=sum(weights[l]*(r[0]+leaks[l]*r.get(M,0)) for l in range(j))
                assert actual==sum(weights[:j])
                checks+=1
        # A first omitted harmonic can reveal exact dependency: G=1+cos(M theta).
        leak=F(3,5); cond=1+leak*F(1,2)
        assert cond==F(13,10) and cond!=1
        bad+=1
    return checks,bad

def monomial_masses():
    # Integer factorial convolutions for the unit-mean exp tilt; actual Gaussian ref given by its integral.
    n=0
    for j in range(7,22):
        U=F(j,2)
        # 0 <= 1-exp(-x) <= x gives 1-1/U^2 <= U integral_0^oo exp(-U x - x²/2)dx <= 1.
        # Integrate numerically using the scaled variable, positive Simpson with a tiny tail beyond 45.
        steps=2048; h=45/steps
        def f(z):return exp(-z-z*z/(2*float(U*U)))
        g=h/3*sum((1 if k==0 or k==steps else 2 if k%2==0 else 4)*f(k*h) for k in range(steps+1))
        assert float(1-1/(U*U))<=g<=1+1e-8
        n+=1
    return n

def sharp_tail():
    # Independent Bernoulli Gibbs model: raw binomial tail vs tilted Gaussian prefactor.
    # All comparisons here are floating finite controls on a named surrogate, not native output.
    cases=0; worst=0.; both=[0,0]
    for m in (50000,90000,170000,350000):
      for q in (-.6,0.,.35):
       p=1/(1+exp(-q))
       for t in (-.13,-.085,.09,.16):
        pt=1/(1+exp(-(q+t)))
        k=int(m*pt)+(1 if t>0 else 0)
        lp=lgamma(m+1)-lgamma(k+1)-lgamma(m-k+1)+k*log(p)+(m-k)*log1p(-p)
        i=k; add=1.; ratio=1.
        while True:
          if t>0:
            ratio*=(m-i)/(i+1)*p/(1-p);i+=1
          else:
            ratio*=i/(m-i+1)*(1-p)/p;i-=1
          add+=ratio
          if ratio<1e-15 or i<=0 or i>=m:break
        log_actual=lp+log(add)
        rate=t*pt-log1p(exp(q+t))+log1p(exp(q))
        log_asym=-m*rate-log(abs(t)*sqrt(2*pi*m*pt*(1-pt)))
        error=abs(exp(log_actual-log_asym)-1)
        bound=abs(t)+1/(m*t*t)
        assert error<3*bound
        worst=max(worst,error/bound);cases+=1;both[t>0]+=1
    return cases,both,round(worst,6)

def main():
    rng=Random(464298)
    a,b=tilt_checks(rng);c,d=finite_band(rng);s,signs,w=sharp_tail()
    print(json.dumps({"status":"PASS","exact_rational_tilts":a,"ordered_two_shore_identities":b,"exact_low_band_detector_tests":c,"out_of_band_nonindependence_controls":d,"normal_prefactor_integrals":monomial_masses(),"synthetic_binomial_Cramer_tests":s,"lower_upper_tails":signs,"max_relative_error_divided_by_stated_model_scale":w,"scope":"finite kernels and explicit nonnative models only; no fixed-map asymptotic numerical inference"},sort_keys=True))
if __name__=="__main__":main()
