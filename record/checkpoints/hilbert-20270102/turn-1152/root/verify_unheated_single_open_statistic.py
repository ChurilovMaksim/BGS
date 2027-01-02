"""Finite actual CUE Fredholm blocks, cold common-origin gradients and Casimir checks."""
import itertools, math, json, sys
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
rng=np.random.default_rng(20270102)
counts={}; maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol: raise RuntimeError(f"{label}: {e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
for n in range(2,9):
 for a in itertools.combinations_with_replacement(range(-4,5),n):
  if sum(a): continue
  l=list(reversed(a)); k=sum(max(0,x) for x in l)
  p=sum(x>0 for x in l); q=sum(x<0 for x in l)
  positive=sum((n-1-2*i)*x for i,x in enumerate(l) if x>0)
  negative=sum((n-1-2*i)*x for i,x in enumerate(l) if x<0)
  C=sum(x*x for x in l)+positive+negative
  check("positive_chebyshev",max(0,(n-p)*k-positive))
  check("negative_chebyshev",max(0,(n-q)*k-negative))
  check("casimir_Nk",max(0,n*k-C))
def bump(x,L,A):
 t=x/L; y=np.zeros_like(t); dy=np.zeros_like(t)
 idx=abs(t)<1
 D=1-t[idx]**2
 y[idx]=A*np.exp(1-1/D)
 dy[idx]=y[idx]*(-2*t[idx]/(L*D**2))
 return y,dy
def cold_test(angles,n,L,A,M=32768):
 xs=angles*n/(2*np.pi); origins=np.arange(M)*n/M
 d=(xs[:,None]-origins[None,:]+n/2)%n-n/2
 phi,der=bump(d,L,A); f=np.exp(-np.sum(phi,axis=0))
 grad=-(n/(2*np.pi))*np.mean(der*f,axis=1)
 return np.mean(f),grad
for n in [8,13,31]:
 for mode in [0,1,2]:
  for A in [.4,1.3,3.0]:
   for L in [.4,1.6]:
    angles=rng.uniform(-np.pi,np.pi,n)
    if mode==1:angles[:n//2]=angles[0]
    if mode==2:angles[:]=angles[0]
    f,grad=cold_test(angles,n,L,A)
    bound=2*A/(2*np.pi) # total variation of this bump is 2*A
    check("cold_gradient_bound",max(0,np.max(abs(grad))-bound),2e-8)
    check("cold_gradient_energy",max(0,np.sum(grad**2)-n*bound**2),2e-8)
    check("common_origin_rotation",sum(grad),2e-8)
    for j in [0,n//2,n-1]:
      h=2e-6; plus=angles.copy(); minus=angles.copy(); plus[j]+=h;minus[j]-=h
      numerical=(cold_test(plus,n,L,A)[0]-cold_test(minus,n,L,A)[0])/(2*h)
      check("true_cold_gradient",numerical-grad[j],3e-8)
# True finite-rank CUE projection, deterministic Gauss-Legendre on disjoint supports.
nodes,ww=roots_legendre(64)
def K(n,x,y):
 z=np.exp(2j*np.pi*(x[:,None]-y[None,:])/n)
 coef=np.arange(n)
 return np.sum(z[:,:,None]**coef[None,None,:],axis=2)/n
def determinant(M): return float(np.linalg.det(M).real)
for n in [8,16,31,64]:
 for L in [.25,.8,1.3]:
  x=L*nodes; weights=L*ww
  for A in [.2,1.2,2.7]:
   g=1-np.exp(-bump(x,L,A)[0]); b=np.sqrt(weights*g)
   Ax=np.eye(len(x))-b[:,None]*K(n,x,x)*b[None,:]
   da=determinant(Ax)
   for d in np.linspace(2.1*L,n/2,5):
    y=x+d
    Bx=np.eye(len(y))-b[:,None]*K(n,y,y)*b[None,:]
    C=b[:,None]*K(n,x,y)*b[None,:]
    whole=np.block([[Ax,-C],[-C.conj().T,Bx]])
    true=determinant(whole); db=determinant(Bx)
    schur=Bx-C.conj().T@np.linalg.solve(Ax,C)
    check("fredholm_schur",true-da*determinant(schur),2e-9)
    cov=true-da*db
    check("disjoint_negative_covariance",max(0,cov),1e-10)
    check("fredholm_covariance_bound",max(0,abs(cov)-np.exp(2*A)*np.sum(abs(C)**2)),2e-10)
    # Independent finite-rank determinant from Fourier basis, not the Nystrom block.
    xy=np.r_[x,y]; scale=np.r_[b,b]
    E=scale[:,None]*np.exp(2j*np.pi*xy[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
    check("true_finite_rank_projection",true-determinant(np.eye(n)-E.conj().T@E),4e-9)
# Actual marginal CUE DPP Laplace determinant via periodic quadrature; numerical integration (grid error separate).
def cup_det(n,shift,L,A,M=2048):
 x=np.arange(M)*n/M; dp=(x+n/2)%n-n/2; dq=(x-shift+n/2)%n-n/2
 g=1-np.exp(-bump(dp,L,A)[0]-bump(dq,L,A)[0])
 E=np.exp(2j*np.pi*x[:,None]*np.arange(n)[None,:]/n)
 return determinant(np.eye(n)-(E.conj().T@(g[:,None]*E))/M)
for n in [8,16,32]:
 L=.6; A=.9
 x=np.arange(4096)*n/4096; g=1-np.exp(-bump((x+n/2)%n-n/2,L,A)[0])
 E=np.exp(2j*np.pi*x[:,None]*np.arange(n)[None,:]/n)
 mean=determinant(np.eye(n)-E.conj().T@(g[:,None]*E)/len(x))
 # One identical window gives E F^2, so the positive variance is genuine.
 cov0=cup_det(n,0,L,A)-mean**2
 check("same_window_positive_covariance",max(0,-cov0),1e-8)
 d=np.arange(129)*n/129
 cov=np.array([cup_det(n,s,L,A)-mean**2 for s in d])
 var=float(np.mean(cov))
 check("actual_spatial_variance_nonnegative",max(0,-var),2e-7)
 check("actual_spatial_variance_budget",max(0,n*var-8),2e-7)
# Toy independent-origin vs one-common-origin control: all particles coalesced.
n=13; L=.6; A=2.; f,_=cold_test(np.zeros(n),n,L,A)
marg,_=cold_test(np.zeros(1),n,L,A)
if abs(f-marg**n)<.05: raise RuntimeError("false iid origins were not separated")
counts["wrong_independent_origin_rejected"]=1
if "--bad" in sys.argv: check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
