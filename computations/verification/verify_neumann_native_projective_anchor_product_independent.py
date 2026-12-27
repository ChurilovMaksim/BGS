"""Finite exact or numerical scoped verification, not the analytic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools, numpy as np
rng=np.random.default_rng(1807)
checks=[0,0,0,0]
mx=[0.,0.,0.,0.]
def req(b, m):
    if not b: raise RuntimeError(m)
def unit(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def hs(a):return np.linalg.norm(a)
def ab(a):
    _,s,v=np.linalg.svd(a,full_matrices=False)
    return (v.conj().T*s)@v
B=np.array([[3,2],[4,3]],dtype=int);l=np.array([7,0]);k=np.array([0,1]);req(np.array_equal(l-3*(B@k)+9*k,[1,0]),'lattice identity')
for m in range(2,81):
    for i,j in itertools.product(range(m),repeat=2):
        x,y=np.exp(2j*np.pi*np.array([i,j])/m)
        d=abs(x*x*y**4-1)+abs(x*x*y*y-1)
        r1=abs(y*y-1);r2=abs(x*x-1)
        req(r1<=d+1e-12 and r2<=2*d+1e-12,'phase restriction')
        for z in [x,y]:req(min(abs(z-1),abs(z+1))<=abs(z*z-1)/np.sqrt(2)+1e-12,'nearest sign')
        checks[0]+=1
for n in range(2,10):
  for _ in range(60):
    W,Q=unit(n),unit(n);A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A/=hs(A)
    V=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));V/=hs(V)
    z,a=np.exp(2j*np.pi*rng.random(2))
    R=lambda x:W@x@W.conj().T; C=lambda x:Q@x@Q.conj().T; CI=lambda x:Q.conj().T@x@Q
    l=C(R(CI(A)))-a*A
    r=C(R(CI(A)-z.conjugate()*A))+z.conjugate()*C(R(A)-a*A)+z.conjugate()*a*(C(A)-z*A)
    v=hs(l-r);mx[1]=max(mx[1],v);req(v<1e-12,'covariance identity')
    h=abs(np.trace(W@A@A.conj().T)-a*np.trace(W@A.conj().T@A)-np.trace((W@A-a*A@W)@A.conj().T));mx[1]=max(mx[1],h);req(h<1e-12,'trace identity');checks[1]+=1
    dl=hs(ab(A)-ab(V))**2+hs(ab(A.conj().T)-ab(V.conj().T))**2;dr=2*hs(A-V)**2
    req(dl<=dr+1e-12,'dilation inequality')
    P=ab(A);s=np.trace(P).real/np.sqrt(n);pure=np.eye(n)/np.sqrt(n)
    req(hs(P-pure)**2<=2*(1-s*s)+1e-12,'scalar Pythagoras')
    req(np.linalg.svd(A.conj().T@A-np.eye(n)/n,compute_uv=False).sum()<=2*hs(P-pure)+1e-12,'trace norm Hölder');checks[2]+=1
for r in range(2,8):
 for _ in range(100):
    dim=3;U=unit(dim);vec=[]
    for j in range(r):
      v=rng.normal(size=dim)+1j*rng.normal(size=dim);v/=hs(v);vec.append(v)
    z=np.exp(2j*np.pi*rng.random());ovs=[np.vdot(v,U@v) for v in vec];prod=np.prod(ovs)
    e2=2-2*np.real(np.conj(z)*prod)
    for w in ovs:req(2-2*abs(w)<=e2+1e-12,'one-leg phase defect')
    masses=[abs(v[0])**2 for v in vec];req(1-np.prod(masses)<=sum(1-t for t in masses)+1e-12,'product scalar complement');checks[3]+=1
print('PASS phase grids, covariance/trace, dilation/Hölder, product scalar overlap:',checks,'max identities residual',mx[1])
