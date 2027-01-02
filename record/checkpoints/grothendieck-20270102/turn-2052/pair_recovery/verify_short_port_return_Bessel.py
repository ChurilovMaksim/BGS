import numpy as np
rng=np.random.default_rng(1284)
err=0.;boundratio=0.
for N in [11,21,41,81]:
 for _ in range(10):
  # Arbitrary actual matrix case; choose jittered clock to model small short Gram row.
  theta=2*np.pi*np.arange(N)/N+rng.uniform(-.3,.3,N)/N
  L=min(5,(N-1)//4);m=np.r_[np.arange(-L,0),np.arange(1,L+1)]
  F=np.exp(-1j*theta[:,None]*m[None,:])/np.sqrt(N)
  E=rng.normal(size=N)+1j*rng.normal(size=N)
  lhs=np.linalg.norm(F.conj().T@E)**2
  gram=F.conj().T@F;rhs=np.linalg.norm(gram,2)*np.linalg.norm(E)**2
  boundratio=max(boundratio,lhs/rhs);assert lhs<=rhs+1e-8
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  P=np.outer(v,v.conj());t=rng.integers(-7,8,4)
  A=np.eye(N,dtype=complex);prod=1
  for x in t:
   D=np.exp(1j*x*theta);A=A@P@np.diag(D);prod*=np.vdot(v,D*v)
  err=max(err,abs(np.trace(A)-prod))
  u=np.exp(1j*.7);assert np.linalg.norm((np.eye(N)+(u-1)*P)@(np.eye(N)+(u.conjugate()-1)*P)-np.eye(N))<1e-12
assert err<1e-12
print(dict(cases=40,max_bessel_ratio=boundratio,max_rank_one_return_word_error=err))
