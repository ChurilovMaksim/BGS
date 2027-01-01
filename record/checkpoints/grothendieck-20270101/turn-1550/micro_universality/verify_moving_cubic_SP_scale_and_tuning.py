#!/usr/bin/env python3
'''Finite model/algebra tests only: not actual physical chart-loop estimates or Gamma kernels.''' 
import json, math, random
from fractions import Fraction as Q
checks={}
R=random.Random(31017)
def ck(tag,p):
    if not p: raise ArithmeticError(tag)
    checks[tag]=checks.get(tag,0)+1
# Exact algebra of common-angle cubic symmetric sample (real version) and its uniform minimum.
for _ in range(1200):
    u=Q(R.randrange(100),100);v=Q(R.randrange(100),100)
    ck('exact_cubic_simplex',4*(u**3+v**3)-(u+v)**3==3*(u+v)*(u-v)**2>=0)
    Yd=Q(R.randrange(1,150),100);a=Q(R.randrange(1,100),100)
    y=1/(1+Yd);s=a*(1-y)
    ck('exact_true_symmetric_Beta_point',s==a*Yd*y)
    coeff={k:Q(R.randrange(-30,31),k) for k in range(2,12)}
    ck('even_pressure_cancellation_exact',sum(c*(s**k-(-s)**k) for k,c in coeff.items())==2*sum(c*s**k for k,c in coeff.items() if k%2))
# toy actual-parameter IVT: leading available critical quadratic + coarse tunable quadratic
# plus smooth small errors; leading cubic bound strict over entire fraction interval.
for j in range(600):
    lam=R.uniform(.2,1.);p=.02;eta=.001;D=R.uniform(1e3,1e6);Dc=lam/eta**2*D
    e=R.uniform(-.01,.01)
    f=lambda q:lam*p*p*D*(1+e)-q*q*Dc*(1+.015*math.sin(1000*q))
    lo=eta*p/2;hi=eta*p*2
    ck('toy_tuning_bracket',f(lo)>0>f(hi))
    for _ in range(72):
        c=(lo+hi)/2
        if f(c)>0:lo=c
        else:hi=c
    ck('toy_tuning_root',abs(f((lo+hi)/2))<1e-12*lam*p*p*D)
    ck('toy_strict_cubic_margin',(-139/1125)*p**3*D+2*(2*eta*p)**3*Dc < -.09*p**3*D)
# Undamped symmetric simplex product >= exp(-2 C D t^3), including adverse large quadratic.
for j in range(1200):
    D=R.uniform(1e2,1e4);t=R.uniform(.001,.03);y=R.random();u=t*(1-y);v=t*y
    log=lambda a,b:sum(c*(a**k-(-b)**k) for k,c in coeffs.items())
    coeffs={k:R.uniform(-D,D) for k in range(2,8)}
    A=log(u,v);B=log(v,u);bound=sum(2*D*t**k for k in range(3,8,2))
    ck('symmetric_product_pressure_bound',abs(A+B)<=bound+1e-10)
    ck('undamped_positive_pair_lower',.5*(math.exp(A)+math.exp(B))>=math.exp(-bound/2)-1e-12)
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite algebra and toy tuning only; no physical W6 or native density certification'},sort_keys=True))
