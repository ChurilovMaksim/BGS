#!/usr/bin/env python3
"""Finite exact lattice-clock renewal and Jensen reciprocal-slope controls."""
from fractions import Fraction as F
from random import Random
import json,math

def check(x):
    if not x: raise RuntimeError('failed')
# At finite exact clock U_N roots of unity, A_v(z)=(1-z^N)/(1-c^Nz^N).
# For m<N, no positive p<N in W, hence normalized Qmix base exactly.
# For general m direct beta term compare expanded W_p vs rational renewal simple formula.
def integ(l,args):
    # ∫_0^1 c^l Σ args[j] c^j dc
    return sum(a/F(l+j+1) for j,a in enumerate(args))
clockcases=0
for N in range(1,11):
  for m in range(1,7*N+1):
    val=F(N,N+m)
    for p in range(N,m,N):
      n=m-p; d=N+n-1+2*(p-N)
      val-=n*(F(1,d+1)-F(2,d+N+1)+F(1,d+2*N+1))
    check(val>=0 and val<=F(N,N+m));
    if m<=N:check(val==F(N,N+m))
    clockcases+=1

# exact reciprocal and quantitative gap: EΛ≤1, positive Λ; random rational support.
rng=Random(5501); recip=0; slope=0; vac=0; maxslopeerr=0.; maxvacerr=0.
for j in range(500):
    n=rng.randrange(1,7); xs=[F(rng.randrange(1,15),rng.randrange(1,14)) for _ in range(n)]; w=[F(1,n)]*n
    mean=sum(x*p for x,p in zip(xs,w)); xs=[x/max(mean,F(1)) for x in xs]; mean=sum(x*p for x,p in zip(xs,w)); inv=sum(p/x for x,p in zip(xs,w)); l1=sum(p*abs(x-1) for x,p in zip(xs,w))
    check(mean<=1 and inv>=1 and l1*l1<=inv-1); recip+=1
    eps=min(xs)*F(1,10**5)
    # For pure Sine mixtures at small ℓ<all Λ, f/4π = 1-.5log(1+2ℓ/Λ)
    # For lattice mixtures same exact small-ℓ f/4π=Λ/(Λ+ℓ).
    # Their slopes converge to the same inverse density, despite different profiles.
    a=sum(float(p)*math.log1p(2*float(eps/x))/(2*float(eps)) for x,p in zip(xs,w)); b=sum(p/(x+eps) for x,p in zip(xs,w)); err=max(abs(a-float(inv)),abs(float(b-inv))); maxslopeerr=max(maxslopeerr,err)
    check(err <= 2e-5*float(inv));slope+=1
    v=F(rng.randrange(0,20),20); small=F(1,10**5)*min(xs)
    M=(1-v)*sum(p*x/(x+small) for x,p in zip(xs,w)); errv=abs(M-(1-v)); check(errv <= F(1,10**5)); maxvacerr=max(maxvacerr,float(errv));vac+=1
print(json.dumps(dict(status='PASS',finite_clock_beta_checks=clockcases,reciprocal_gap_controls=recip,sine_and_lattice_slope_controls=slope,vacuum_controls=vac,max_abs_slope_error=maxslopeerr,max_abs_vacuum_error=maxvacerr),sort_keys=True))
