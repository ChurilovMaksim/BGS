import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(945)
# Random admissible port Herglotz values are enough for the scalar algebra.
M=16384
phi=(np.arange(M)+.5)*2*np.pi/M;u=np.exp(1j*phi)
err_ward=0.;err_gap=0.;max_scalar_adverse=0.;nq=0
for q in range(1,6):
  for _ in range(9):
    # Re b > -1/2, moderate to control analytic Fourier tail.
    a=rng.uniform(-.2,.9,q)+1j*rng.uniform(-.5,.5,q)
    c=rng.uniform(-.2,.9,q)+1j*rng.uniform(-.5,.5,q)
    R=np.prod((1-(u[:,None]-1)*c)/(1-(u[:,None]-1)*a),axis=1)
    G=(R-1)/(u-1)
    derivative=np.sum(a-c).real
    ward=4*np.pi*(np.mean(np.abs(G)**2)-derivative)
    # Symmetric phase grid exactly pairs cot singularities.
    direct=np.mean((np.abs(R)**2-1)/(2*np.sin(phi/2)**2))*2*np.pi
    err_ward=max(err_ward,abs(ward-direct))
    # Coefficients from the shifted grid; exponential tail in these examples.
    rr=np.fft.fft(R)/M*np.exp(-1j*np.pi*np.arange(M)/M)
    k=np.arange(128); r=rr[:128]
    gap=-2*np.pi*np.sum(np.abs(k[:,None]-k[None,:])*r[:,None]*r[None,:].conj()).real
    err_gap=max(err_gap,abs(gap-ward)); max_scalar_adverse=max(max_scalar_adverse,abs(ward));nq+=1
# Exact integral evaluation of normalized Gaussian moment with noncommuting positive B.
mx_ratio=0.;cases=0
for n in [5,8,13,23]:
  for _ in range(6):
    lam=rng.uniform(.8,1.2,n);lam/=lam.sum()
    U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    B=(U*rng.uniform(.1,2,n))@U.conj().T
    def wick(v):
      return np.trace(v[:,None]*B).real**2+np.sum(v[:,None]*v[None,:]*np.abs(B)**2)
    def det(t):return np.exp(-np.log1p(t*lam).sum())
    inv=quad(lambda t:t*det(t),0,np.inf,epsabs=1e-10)[0]
    normmom=quad(lambda t:t*det(t)*wick(lam/(1+t*lam)),0,np.inf,epsabs=1e-10)[0]
    lim=wick(lam)*inv
    mx_ratio=max(mx_ratio,normmom/lim)
    assert normmom<=lim+1e-9 and inv<=1/(1-max(lam))/(1-2*max(lam))+1e-9
    cases+=1
assert err_ward<1e-6 and err_gap<1e-9 and max_scalar_adverse>1
print(dict(optical_cases=nq,max_ward_abs_error=err_ward,max_scattering_gap_abs_error=err_gap,max_nonzero_optical= max_scalar_adverse, gaussian_cases=cases,max_normalized_bound_ratio=mx_ratio))
