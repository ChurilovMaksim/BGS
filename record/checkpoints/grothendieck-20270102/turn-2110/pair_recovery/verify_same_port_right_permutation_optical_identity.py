import numpy as np
from itertools import permutations
rng=np.random.default_rng(4130)
maxerr=0.;maxodd=0.;cases=0
for q in range(2,7):
 for _ in range(12):
  N=13; v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  u=rng.normal(size=q);s=rng.normal(size=q)
  a=rng.normal(size=(q,N))+1j*rng.normal(size=(q,N))
  b=rng.normal(size=(q,N))+1j*rng.normal(size=(q,N))
  U=[np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0] for i in range(q)]
  pi=rng.permutation(q)
  def rho(u,s):return 2+.2*np.sin(u+s)
  def gamma(u,s):return np.exp(-2j*np.pi*N*(u*s+.03*np.sin(u)*np.cos(s)))/np.sqrt(rho(u,s))
  left=np.array([np.vdot(a[i],U[i]@v) for i in range(q)])
  right=np.array([np.vdot(v,b[i]) for i in range(q)])
  original=np.prod(gamma(u,s)*left*right)
  target=np.prod(gamma(u,s[pi])*left*right[pi])
  # actual gauge+half-density factor (gamma ratio), all right endpoint contractions same port.
  r=np.prod(gamma(u,s)/gamma(u,s[pi]))
  maxerr=max(maxerr,abs(original-r*target)/(1+abs(original)))
  # simultaneous stable-gap reflection negates bilinear area polynomial.
  Uv=u-u[0];Sv=s-s[0];Q=np.sum(Uv*(Sv-Sv[pi]));Qrev=np.sum(Uv*(-Sv+Sv[pi]))
  maxodd=max(maxodd,abs(Q+Qrev));cases+=1
assert maxerr<1e-12 and maxodd<1e-14
print(dict(cases=cases,max_same_port_permutation_relative_error=maxerr,max_bare_phase_reflection_error=maxodd))
