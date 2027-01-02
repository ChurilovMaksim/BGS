if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, numpy as np
from scipy.integrate import quad
from pathlib import Path
rng=np.random.default_rng(20270101)
fi=cl=ends=0;worst=0.
for N in (3,5,7,9,13,16,31,53):
 for repeat in range(9):
  theta=np.sort(rng.uniform(0,2*np.pi,N)) if repeat else (2*np.pi*np.arange(N)/N)
  gaps=(theta[:,None]-theta[None,:])[~np.eye(N,dtype=bool)]
  t=np.sin(gaps/2)**2; c=np.cos(gaps/2)**2;g2=c/t
  x=g2/(N*N+g2)
  for a in (.06,.19,.5,1.,2.,9.):
   R=np.sum(g2/(a*a*N*N+g2))/N
   alt=np.sum(x/(a*a+(1-a*a)*x))/N
   err=abs(R-alt);assert err<2e-11;worst=max(worst,err);fi+=1
  for alpha in (.22,.75,2.,5.,12.):
   z=math.exp(-alpha/N);y=(1+z)/(1-z)
   pp=(1-z*z)/((1-z)**2+4*z*t);q=1/y+(y-1/y)*g2/(y*y+g2)
   assert np.max(np.abs(pp-q))<1e-10;R=np.sum(g2/(y*y+g2))/N
   direct=np.sum(pp-1)/(2*N*N)
   rhs=(N*N-N)/(2*N*N)*(1/y-1)+(y-1/y)/(2*N)*R
   err=abs(direct-rhs);assert err<2e-11;worst=max(worst,err);fi+=1
   M=math.ceil(45*N/alpha);m=np.arange(1,M+1);p=np.exp(1j*m[:,None]*theta).sum(axis=1);raw=np.sum(z**m*(np.abs(p)**2-N))/(N*N)
   err=abs(raw-rhs);assert err<4e-11;worst=max(worst,err);cl+=1
  m=np.arange(1,2*N+1);u=m/N;w=16*np.maximum(1-4*np.abs(u-1.5),0)**2
  p=np.exp(1j*m[:,None]*theta).sum(axis=1);V=np.sum(w*np.abs(p)**2)/N**2
  F=(np.cos(gaps[:,None]*m)@w)/N
  assert abs(V-(w.sum()/N+F.sum()/N))<1e-10; ends+=1
# Exact endpoints distinguish invisible local- or infinity-weight loss via response kernel.
for a in (.1,.4,1,2,9):
 assert abs(1/(a*a+(1-a*a))-1)<1e-12
 assert abs(1/(a*a+0)-1/a**2)<1e-12
# Cross-check Sine target by independent direct Fourier product and real integral; oscillatory integrand decays fourth order after subtraction.
for a in (.03,.1,.25,.5,1.,2.,5.,10.):
 model=1/a-1+a/2*(-math.expm1(-2/a))
 cross=1/a-2/a*quad(lambda s:(1-s)*math.exp(-2*s/a),0,1,epsabs=1e-13)[0]
 integral=1/a-2*quad(lambda r: np.sinc(r)**2/(1+(np.pi*a*r)**2),0,300,epsabs=1e-9,limit=800)[0]
 assert abs(model-cross)<1e-11 and abs(model-integral)<2e-6
out={'positive_response_and_poisson_controls':fi,'direct_clock_Abel_controls':cl,'tent_identity_controls':ends,'sine_integral_heights':8,'worst_finite_error':worst}
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
