import numpy as np
from itertools import permutations, product
rng=np.random.default_rng(945817)
max_ie=0.; max_det=0.; max_fdiff_scaled=0.; max_clark=0.; checks=[0,0,0,0]
for N in [3,5,9,17]:
  for _ in range(10):
    x=rng.uniform(-2,2,N)
    if _%2==0:x[1]=x[0]
    f=np.exp(-x*x);g=np.exp(-(x-.3)**2);h=np.exp(-(x+.8)**2)
    a=sum(f[i]*g[j]*h[k] for i,j,k in permutations(range(N),3))
    b=f.sum()*g.sum()*h.sum()-(f*g).sum()*h.sum()-(f*h).sum()*g.sum()-(g*h).sum()*f.sum()+2*(f*g*h).sum()
    max_ie=max(max_ie,abs(a-b));checks[0]+=1
    t=1e-3; S=np.array([f.sum(),g.sum(),h.sum()]);eta=.3;X=N
    direct=np.exp(-eta*X)*np.prod(-np.expm1(-t*S)/t)
    signed=np.exp(-eta*X)*sum((-1)**sum(bit)*np.exp(-t*(S@bit)) for bit in map(np.array, product([0,1],repeat=3)))/t**3
    assert abs(direct-signed)<2e-6
    target=np.exp(-eta*X)*np.prod(S)
    bound=.5*t*np.exp(-eta*X)*np.prod(S)*S.sum()
    max_fdiff_scaled=max(max_fdiff_scaled,abs(target-direct)/bound);assert abs(target-direct)<=bound+1e-10;checks[1]+=1
    F=.2+.6*f
    V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    B=(V*np.expm1(F))@V.conj().T
    det=np.linalg.det(np.eye(N)+B)
    max_det=max(max_det,abs(1/det-np.exp(-F.sum())));checks[2]+=1
    U=(V*np.exp(1j*x))@V.conj().T
    e=rng.normal(size=N)+1j*rng.normal(size=N);e/=np.linalg.norm(e)
    aphi=.61;Q=np.outer(e,e.conj()); z=.91*np.exp(.3j)
    ratio=np.linalg.det(np.eye(N)-z*(np.eye(N)+np.expm1(1j*aphi)*Q)@U)/np.linalg.det(np.eye(N)-z*U)
    H=np.vdot(e,(np.eye(N)+z*U)@np.linalg.solve(np.eye(N)-z*U,e))
    r2=1+(1-np.exp(1j*aphi))*(H-1)/2
    max_clark=max(max_clark,abs(ratio-r2));checks[3]+=1
assert max_ie<2e-12 and max_det<1e-12 and max_clark<1e-11
print(dict(checks=checks, max_ie=max_ie,max_det=max_det,max_fdiff_error_bound_ratio=max_fdiff_scaled,max_clark=max_clark))
