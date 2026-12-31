import numpy as np
from scipy.interpolate import BSpline
L=np.array([[3,-4],[-2,3]],float);lam=3+2*np.sqrt(2);a=0.025
B=BSpline.basis_element(np.arange(9),extrapolate=False);normal=B(4.)
def g(x):
 x=np.remainder(x+.5,1.)-.5
 return np.nan_to_num(B(4.+4*x/a),nan=0.)/normal
n=241;t=np.linspace(-4*a,4*a,n);dt=t[1]-t[0];U,V=np.meshgrid(t,t,indexing='ij');P=np.stack([U,V],axis=-1)
Pw=[np.linalg.matrix_power(L,j) for j in range(-8,9)];rng=np.random.default_rng(3126);data=[]
for J in range(1,9):
 R=lam**J;theta=P/R
 for rep in range(5):
  ph=np.ones(U.shape)
  for j in range(-J,J+1):
   x=theta@Pw[j+8];m=rng.integers(1,9,size=2);ph*=g(x[...,0])**m[0]*g(x[...,1])**m[1]
  support=ph>1e-14
  assert not np.any(support[[0,-1],:]) and not np.any(support[:,[0,-1]])
  z=rng.uniform(-.1,.1,size=(24,2));mass=np.array([(ph*np.cos(2*np.pi*(U*w[0]+V*w[1]))).sum()*dt**2 for w in z]);at0=ph.sum()*dt**2
  assert np.all(mass>0.95*at0) and np.all(mass<=at0*(1+1e-14))
  data.append((J,at0,float(mass.min()),float(np.max(np.sqrt(U[support]**2+V[support]**2)))))
print(dict(scope='finite calibrated compact positive B-spline convolution core Fourier quadrature; no asymptotic or true native moment ladder',profile_count=len(data),inner_probe_count=24*len(data),min_scaled_origin=min(x[1] for x in data),max_scaled_origin=max(x[1] for x in data),min_scaled_inner=min(x[2] for x in data),max_scaled_support_radius=max(x[3] for x in data),max_boundary_contact=0))
