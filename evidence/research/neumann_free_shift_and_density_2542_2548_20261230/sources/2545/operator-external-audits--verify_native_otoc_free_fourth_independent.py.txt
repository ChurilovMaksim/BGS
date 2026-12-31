"""Independent exact finite Gaussian cubature / Wick with ordinary Hermitian axes, not a native limit test."""
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from itertools import product
from collections import Counter
import json
rng=np.random.default_rng(8149033); cnt=Counter(); neg=Counter(); err=Counter()
def ck(k,z,tol=3e-10):
    cnt[k]+=1;err[k]=max(err[k],float(abs(z)))
    if not abs(z)<=tol:raise ValueError((k,z,tol))
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/abs(np.diag(r)))
def adj(x): return x.swapaxes(-1,-2).conj()
def tau(x):return np.trace(x,axis1=-2,axis2=-1)/x.shape[-1]
def frame(n):
    a=np.arange(n); gg=sum(np.exp(-np.pi*(a+n*j)**2/n) for j in range(-5,6));gg/=np.linalg.norm(gg);ind=list(product(range(n),repeat=2))
    w=np.stack([np.roll(np.diag(np.exp(2j*np.pi*b*a/n)),c,axis=0) for c,b in ind])
    m=w@gg@gg.conj();q=abs(m)**4;q[0]=0
    axes=[]
    for i,(a,b) in enumerate(ind[1:],1):
       if (a,b)<((-a)%n,(-b)%n):continue
       s=w[i];axes.extend([np.sqrt(q[i]/(2*n))*(s+s.T.conj()),-1j*np.sqrt(q[i]/(2*n))*(s-s.T.conj())])
    return np.stack(axes),w,q,ind
for n in (3,5,7,9,13):
    ga,w,q,ind=frame(n); aa=q.reshape(n,n); sig=sum(q)/n; cp=lambda x:np.einsum('a,aij,...jk,alk->...il',q,w,x,w.conj(),optimize=True)/n
    tW=cp(w); b=np.einsum('aij,aij->a',w.conj(),tW).real/n
    bfull=b+1/n; neg['negative centered multiplier']+=int(min(b)<-1e-5)
    acon=np.array([np.sum(aa*np.roll(aa,(-a,-b),axis=(0,1)))/n**2 for a,b in ind])
    unit=haar(n)
    for m in (-19,-2,-1,0,1,6,23):
       v=np.linalg.matrix_power(unit,m); h=v@ga@v.conj().T; Wv=v@w@v.conj().T
       L=np.einsum('eij,dij->ed',w.conj(),Wv)/n
       dtrue=0j
       for j in range(len(ga)):
           comp=ga[j]@h
           dtrue+=np.sum(tau(comp@comp))
       mm0=sum(ga[j]@h[j] for j in range(len(ga))); mm=cp(v)@v.conj().T
       ck('physical EHHm covariance',np.linalg.norm(mm-mm0))
       de=np.dot(b,abs(L)**2@q)/n
       ck('opposite Wick index actual exact dense basis',de-dtrue)
       f=tau(mm@mm.conj().T)
       ff=np.dot(acon,np.einsum('aij,aij->a',w.conj(),v.conj().T@w@v)/n)
       ck('positive shifted Weyl autocorrelation vs exact F_m',ff-f)
       ck('M² not F_m but bounded',max(0,abs(tau(mm@mm))-f.real))
       if m:neg['square cannot replace norm']+=int(abs(tau(mm@mm)-f)>1e-5)
       # Wrong sign guard: remove -1/N term yields exactly sig/N too large, not a zero-weight correction.
       dq=np.dot(bfull,abs(L)**2@q)/n
       ck('exact finite removed scalar in opposite contraction',dq-de-sig/n)
       if n==3:
           # Independent *real* cubature, not Wick matching. Tensor product of N(0,1) exact five-degree rules.
           k=3**len(ga); digs=(np.arange(k)[:,None]//(3**np.arange(len(ga))))%3
           nodes=np.array([-np.sqrt(3),0,np.sqrt(3)]);weights=np.prod(np.array([1/6,2/3,1/6])[digs],axis=1)
           H=np.einsum('ta,aij->tij',nodes[digs],ga);V=v@H@v.conj().T
           fh=np.sum(weights*tau(H@V@H@V))
           ck('complete dense Gaussian cubature vs all 3 Wick',fh-(de+2*tau(mm@mm).real))
           cs=H@V-V@H; ck('real finite commutator sign and factor2',sum(weights*tau(adj(cs)@cs))-2*(sum(weights*tau(H@H@V@V))-fh.real))
       if m==0: ck('zero-clock consecutive gives 2sigma4',2*tau(mm@mm).real-2*sig**2)
# Direct determinant vs independent rotated Gaussian integral inverse Hessian, many anisotropies.
for lam in (1,1.3,1.9,3,7,30,51):
 for th in np.linspace(0,2.1,7):
   v=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
   D=v@np.diag([lam,1/lam])@v
   det=np.linalg.det(2*np.eye(2)+D@D.T/2)
   got=1/(2*np.sqrt(det));exact=1/np.sqrt(17+4*(lam*lam+lam**-2))
   ck('rotated reciprocal Gaussian determinant profile',got-exact)
   if lam>1.1:neg['wrong symmetric aperture output']+=int(abs(got-2/(lam+1/lam))>.0005)
for k in neg:
 if neg[k]<3:raise AssertionError((k,neg[k]))
print(json.dumps({'scope':'finite algebra and independent exact real Gaussian cubature; not a new long-time asymptotic proof','counts':dict(cnt),'negative_controls':dict(neg),'max_errors':dict(err)},sort_keys=True,indent=2))
