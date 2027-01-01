#!/usr/bin/env python3
import json, math, random, itertools
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
if not __debug__: raise SystemExit('FAIL: optimized Python disables assertions')
rng=random.Random(3107)
def poch(a,k):
 if k<0: return (a*0+1)/poch(a+k,-k)
 out=a*0+1
 for j in range(k): out*=a+j
 return out
def multiplier(a,g,lam):
 N=len(lam);out=a*0+1
 for i,l in enumerate(lam):out*=poch(a+(N-i-1)*g,l)/poch(a+(N-i)*g,l)
 return out
def qcoeff(g,lam):
 n=len(lam); d=[lam[i]-lam[i+1] for i in range(n-1)]; result={}
 for ks in itertools.product(*(range(v+1) for v in d)):
  m=sum(ks);v=F(1);prev=0
  for j,k in enumerate(ks,1):
   v*=math.comb(d[j-1],k)*poch(j*g+prev,k);prev+=k
  v/=poch(n*g,m)
  for l in range(m+1):
   ix=l+lam[-1];result[ix]=result.get(ix,F(0))+v*math.comb(m,l)*(-1)**(m-l)
 return result
exact=0;spectral=0;numerical=0;mx=0.;bound=0.;g1=0
for n in (2,3,4,5):
 for g in (F(1,4),F(1,2),F(1),F(3,2),F(2),F(5,2)):
  for t in range(10):
   lam=tuple(sorted([rng.randint(-3,4) for _ in range(n)],reverse=True));C=qcoeff(g,lam); assert sum(C.values())==1
   for a in (F(11,2),F(41,7)):
    lhs=sum(v*poch(a,l)/poch(a+n*g,l) for l,v in C.items()); rhs=multiplier(a,g,lam)
    assert lhs==rhs,(n,g,lam,a,lhs,rhs);exact+=1
   for gam in (.4,1.5,2.1*n):
    a=(1-float(n*g))/2-1j*gam; lhs=sum(complex(v)*poch(a,l)/poch(a+float(n*g),l) for l,v in C.items());rhs=multiplier(a,float(g),lam)
    error=abs(lhs-rhs)/(1+abs(rhs));mx=max(mx,error);spectral+=1;assert error<2e-8
    beta_bound=float(g)*sum(abs(l) for l in lam)/abs(gam); obs=abs(math.log(abs(rhs)));bound=max(bound,obs/(beta_bound or 1));assert obs<=beta_bound+2e-12
    if g==1:
     p=np.prod([(a+n-i-1)/(a+n-i-1+l) for i,l in enumerate(lam)]);assert abs(rhs-p)/(1+abs(p))<2e-12;g1+=1
   if t==0:
    s=float(n*g)-1;gam=.71
    def den(x):return math.sin(x/2)**s*math.exp(gam*(x-math.pi))
    def poly(x):return sum(float(v)*np.exp(1j*l*x) for l,v in C.items())
    normal=quad(den,0,2*math.pi,epsabs=1e-10,epsrel=1e-10,limit=400)[0]
    re=quad(lambda x:den(x)*poly(x).real,0,2*math.pi,epsabs=1e-10,epsrel=1e-10,limit=400)[0]/normal
    im=quad(lambda x:den(x)*poly(x).imag,0,2*math.pi,epsabs=1e-10,epsrel=1e-10,limit=400)[0]/normal
    rhs=multiplier((1-float(n*g))/2-1j*gam,float(g),lam);err=abs(re+1j*im-rhs)/(1+abs(rhs));mx=max(mx,err); numerical+=1; assert err<1e-8,(n,g,lam,err)
print(json.dumps({'exact_rational_neutral_ratio_cases':exact,'complex_phase_moment_cases':spectral,'direct_phase_integral_cases':numerical,'beta2_telescopes_cases':g1,'max_scaled_error':mx,'max_inverse_logbound_ratio':bound,'result':'PASS'},sort_keys=True,indent=2))
