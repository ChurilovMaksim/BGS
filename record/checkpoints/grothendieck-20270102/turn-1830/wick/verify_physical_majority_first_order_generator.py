import json,numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(20270102)
cnt={'shifted_generator':0,'truncation':0,'physical_removal':0}; errs={k:0. for k in cnt}
def check(k,e,tol):
 cnt[k]+=1;errs[k]=max(errs[k],float(e));
 if not e<=tol: raise RuntimeError((k,e,tol))
# Exact one-ratio rational cot integral and scaled Poisson density, translated gauge.
for repeat in range(24):
 A=rng.normal()+1j*rng.uniform(.5,2); C=rng.normal()+1j*rng.uniform(.5,2);Y=rng.normal()*3
 def p(u): return (abs(u-C)**2/abs(u-A)**2)-1
 J=np.pi*(abs(C-A)**2+2*A.imag*(C.imag-A.imag))/A.imag
 ref=quad(lambda u:p(u)+p(-u),0,np.inf,epsabs=1e-10)[0]
 check('shifted_generator',abs(ref-J),1e-8)
 for a in (.01,.003,.001):
  s=(1-a)/a; f=lambda z:1/(np.pi*(1-a)*(1+(z/s)**2))
  z=quad(lambda u:p(u)*f(u-Y)+p(-u)*f(-u-Y),0,np.inf,epsabs=1e-9,limit=250)[0]
  check('shifted_generator',abs(z-J/np.pi),Ctol if (Ctol:=10*a*(1+abs(Y)+abs(A)+abs(C))**3) else 1e-8)
# Remove a selected physical Haar vector component: norm and spectral weight TV bound.
for n in (13,41,97):
 for _ in range(16):
  x=rng.normal(size=n)+1j*rng.normal(size=n); x/=np.linalg.norm(x)
  q=rng.normal(size=n)+1j*rng.normal(size=n); q/=np.linalg.norm(q)
  c=np.vdot(q,x);h=(x-q*c)/np.sqrt(1-abs(c)**2)
  e=np.linalg.norm(h-x);tv=np.sum(abs(abs(h)**2-abs(x)**2))
  check('physical_removal',max(tv-2*e,0),1e-12)
  check('physical_removal',max(e-np.sqrt(2)*abs(c),0),1e-12)
# Error rates at actual a=loglog^-2; test algebraic inequalities, not huge finite-asymptotic onset.
for k in (1e16,1e24,1e40,1e64):
 a=1/np.log(k)**2;R=k**.25;eta=k**(-.125);sig2=1/(a*k)
 x=np.sqrt(R*sig2/eta);y=(R*sig2+eta)/a
 check('truncation',x,4.)
 check('truncation',y,20.)
print(json.dumps({'counts':cnt,'max_values':errs},sort_keys=True))
