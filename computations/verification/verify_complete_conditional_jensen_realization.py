"""Finite interfaces of the conditional Jensen inverse, not a proof of disk density."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("REFUSED: optimization disables the finite integrity checks")
from fractions import Fraction as Q
from math import pi, sin, cos, exp, sinh
from collections import Counter
import cmath, json

def add(u,v):return u[0]+v[0],u[1]+v[1]
def sub(u,v):return u[0]-v[0],u[1]-v[1]
def mul(u,v):return u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]
def norm(u):return u[0]*u[0]+u[1]*u[1]
def div(u,v):
    a,b=mul(u,(v[0],-v[1]));h=norm(v);assert h>0
    return a/h,b/h
def chk():
    c=Counter();one=(Q(1),Q(0));ii=(Q(0),Q(1))
    # Rational half-plane Cayley contraction, including real-boundary targets
    # and growing real drifts. Here the reference height is rescaled to one.
    for x in (Q(-151,2),Q(-4),Q(-1,5),Q(0),Q(3,8),Q(2),Q(143)):
      for y in (Q(0),Q(1,202),Q(1,2),Q(1),Q(23,5),Q(118)):
       z=x,y
       t=div(sub(z,ii),add(z,ii));assert norm(t)<=1 and t!=one
       zback=mul(ii,div(add(one,t),sub(one,t)));assert zback==z
       for h in (2,3,7,31,319):
        a=Q(h-1,h);u=mul((a,Q(0)),t)
        w=mul(ii,div(add(one,u),sub(one,u)))
        assert w[1]==(1-norm(u))/norm(sub(one,u)) and w[1]>0
        assert norm(sub(w,z))==4*norm(sub(t,u))/(norm(sub(one,u))*norm(sub(one,t)))
        c['exact_closed_halfplane_contractions']+=1
    # True two-cell step envelopes; for even M the negative Fourier coefficient
    # of each mode is i times a common real constant times 1/(s*M+j), j>0 odd.
    # Work in units where the common prefactor is one. Check O(1/M) squared
    # energy directly, including cancellation and nonzero-leakage controls.
    for mode in ((1,),(1,3),(1,-2,3),(-2,3,-4,2)):
     a=sum(abs(x) for x in mode)
     for m in (2,4,8,16,30,64,126):
      energy=Q(0)
      for j in range(1,48):
       co=sum(Q(x,j+(k+1)*m) for k,x in enumerate(mode)) if j%2 else 0
       assert abs(co)<=Q(a,j+m)
       energy+=co*co;c['exact_step_negative_modes']+=1
      assert 0<energy<Q(a*a,m);c['true_step_leakage_budgets']+=1
    # Finite z-transform and reflected coefficient identity; choose both
    # positive AND negative frequencies, not just holomorphic examples.
    for h in range(1,13):
     for seed in range(1,6):
      Z={n:(Q((seed*n*n+3)%11-5,13),Q((2*seed*n+1)%7-3,17)) for n in range(-h,h+1)}
      Z[0]=ii
      for n in range(-h,h+1):
       z=Z[n];rb=Z[-n][0],-Z[-n][1]
       hcoef=ii if n==0 else (sub(z,rb) if n>0 else (Q(0),Q(0)))
       err=sub(hcoef,z)
       want=(Q(0),Q(0)) if n==0 else ((-rb[0],-rb[1]) if n>0 else (-z[0],-z[1]))
       assert err==want;c['exact_hardy_leakage_coefficients']+=1
    # Simple equal-weight quantiles for honest analytic test profiles with
    # two different harmonics. Evaluate the Herglotz integral at the same
    # origin by two unrelated routes (individual eigenangles vs closed form).
    for K in (1,2,5,8):
     for p,q in ((.22,.13),(-.31,.11),(.17,-.28)):
      def B(a):
       return a+p*sin(2*pi*K*a)/(2*pi*K)+q*(1-cos(4*pi*K*a))/(4*pi*K)
      for n in (7,18,41,97):
       atoms=[]
       for k in range(n):
        target=(k+.5)/n;lo,hi=0.,1.
        for _ in range(55):
         mid=(lo+hi)/2
         if B(mid)<target:lo=mid
         else:hi=mid
        u=(lo+hi)/2;assert abs(B(u)-target)<2e-15
        atoms.append(cmath.exp(2j*pi*u));c['actual_simple_midpoint_roots']+=1
       for y in (.075,.25,.6,1.,2.,4.,11.):
        r=exp(-2*pi*y/n);u=2*pi*y/n
        exact=pi*pi/(n*sinh(u));assert exact<=pi/(2*y)+1e-14
        for a in range(0,23):
         w=r*cmath.exp(2j*pi*(a+.28)/23)
         hTrue=1j*pi*sum((z+w)/(z-w) for z in atoms)/n
         cont=1j*pi*(1+p*w**K)+pi*q*w**(2*K)
         assert abs(hTrue-cont)<=exact+3e-13
         c['actual_quantile_field_vs_smooth_disk']+=1
    # Finite discrete integration by parts with nontrivial high-frequency
    # kernels and demanding zero/nonzero discrepancy at the two endpoints.
    for n in range(1,75):
     d=[Q((i*i+3*i*n)%11-5,17) for i in range(n+1)]
     k=[Q((i*7+2*n)%29-13,19) for i in range(n+1)]
     for zero in (True,False):
      dd=d.copy()
      if zero:dd[0]=dd[-1]=Q(0)
      l=sum((dd[i+1]-dd[i])*k[i] for i in range(n))
      r=sum(dd[i+1]*(k[i+1]-k[i]) for i in range(n))
      assert l+r==dd[-1]*k[-1]-dd[0]*k[0]
      if zero:assert abs(l)<=max(abs(x) for x in dd)*sum(abs(k[i+1]-k[i]) for i in range(n))
      c['exact_weighted_summation_by_parts']+=1
    return {'checks':dict(sorted(c.items())),'scope':'finite deterministic interfaces, exact rational controls, analytic-disc spectral quantiles; no full formalization or native law','status':'PASS'}
if __name__=='__main__':print(json.dumps(chk(),sort_keys=True,indent=2))
