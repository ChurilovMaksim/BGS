import numpy as np
from itertools import combinations
rng=np.random.default_rng(1284)
maxerr=0.; maxgrad=0.; adverse=0.; cases=0
for N in [3,4,5,8,11,19,31]:
  for s in [.15,.7,1.8,5.]:
    a=rng.uniform(-np.pi,np.pi,N); r=np.exp(-s/N)
    x=a[None,:]-a[:,None]; D=1-2*r*np.cos(x)+r*r
    P=((1-r*r)/D).mean(1); H=(2*r*np.sin(x)/D).mean(1)
    F=(P-1+1j*H)/2
    exact=np.mean(F*F).imag
    S=0.
    for i,j,k in combinations(range(N),3):
      x0=a[j]-a[i]; y0=a[k]-a[j]; z0=a[i]-a[k]
      S+=np.sin((x0-y0)/2)*np.sin((y0-z0)/2)*np.sin((z0-x0)/2)/(D[i,j]*D[j,k]*D[k,i])
    test=8*r*r*(1-r*r)*S/N**3
    maxerr=max(maxerr,abs(test-exact)); adverse=max(adverse,abs(exact))
    def energy(b):
      x=b[None,:]-b[:,None]; d=1-2*r*np.cos(x)+r*r
      return np.log(d[np.triu_indices(N,1)]).sum()/N
    h=1e-5
    grad=(energy(a+h*P/N)-energy(a-h*P/N))/(2*h)
    maxgrad=max(maxgrad,abs(grad+2*exact)); cases+=1
# Exact repeat label control and reflection.
for N in [3,5,8,17]:
  a=rng.uniform(-np.pi,np.pi,N);a[1]=a[0];r=.93
  def f(a):
    x=a[None,:]-a[:,None];g=r*np.exp(1j*x);return np.mean((g/(1-g)).mean(1)**2)
  assert abs(f(a)-np.conjugate(f(-a)))<1e-12
assert maxerr<1e-10 and maxgrad<1e-5 and adverse>1e-3
print(dict(cases=cases, max_triple_identity_error=maxerr, max_density_gradient_fd_error=maxgrad, largest_nonzero_skew=adverse, reflection_repeat_cases=4))
