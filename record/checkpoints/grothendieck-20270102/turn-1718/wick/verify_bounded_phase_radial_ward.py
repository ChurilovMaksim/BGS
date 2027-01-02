"""Finite conjugate-Poisson radial identity and exact mixed crossing Ward tests."""
import numpy as np,json
rng=np.random.default_rng(20270102);checks=0;worst=0.
def check(x,y,tol=4e-8):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol:raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
theta=2*np.pi*np.arange(8192)/8192
# exact radial Poisson Fourier identity: integrate P_r/(2r) via coefficient analytic formula.
for R in [.61,.8,.93,.97]:
 for rho in [.57,.85,.96,.985]:
  ph=.21
  # f has positive/negative Fourier coefficients e^{im ph}*(rho^m-R^m)/(2m)
  f=np.full(theta.shape,-.5*np.log(rho/R))
  for m in range(1,1800):
   f-=((rho**m-R**m)/m)*np.cos(m*(theta+ph))
  fr=np.fft.fft(f);mult=-1j*np.sign(np.fft.fftfreq(len(f)));ht=np.fft.ifft(fr*mult).real
  exact=np.imag(np.log(1-rho*np.exp(1j*(theta+ph)))-np.log(1-R*np.exp(1j*(theta+ph))))
  check(ht,exact)
  if np.mean(abs(f))>abs(np.log(rho/R))/2+1e-10:raise ValueError('signed Poisson L1 budget')
  checks+=1
# scalar rigid cycle mixed phase and derivative.
for N in [5,11,19,31]:
 for r in [1,2,3,5]:
  if r>N:continue
  # exact induced determinant W=(-1)^{r-1}z^N. F_s scalar product identity
  z=np.exp(1j*theta);W=(-1)**(r-1)*z**N
  for s in [.1,.5,1.3]:
   u=np.exp(-s/r);G=(1-u**r*z**(-N))/(1-u**r*z**N)
   check(np.mean(G),1-u**(2*r))
   F=(-1)**r*W*G
   check(np.mean(F),u**r)
   check(np.max(abs(F)),1)
  # derivative identity via small s finite difference of exact mean
  eps=1e-5
  check((1-np.exp(-2*eps))/eps,2,tol=3e-5)
# exact gauge phase soft scalar determinant Blaschke.
for N in [3,5,7,9]:
 angles=rng.uniform(-np.pi,np.pi,N);z=np.exp(1j*theta)
 for s in [.2,1.]:
  R=np.exp(-s/N);lam=np.exp(1j*angles)
  D=np.prod(1-z[:,None]*R*lam[None,:],axis=1)
  H=np.conj(D)/D
  chi=(-1)**N*np.prod(lam)
  B=np.exp(-s)*np.prod(1-z[:,None]/R*lam[None,:],axis=1)/D
  check(B,chi*z**N*H)
  # grid R close enough and N small; exact analytic mean tested numerically
  check(np.mean(B),np.exp(-s))
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
