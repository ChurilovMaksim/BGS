"""Finite CUE projection approximation, disjoint-bin NA, kernel and clipping checks."""
import numpy as np, itertools, math, sys, json
from scipy.special import roots_legendre
rng=np.random.default_rng(20270102); counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
for n in [8,16,32,64,128,256]:
 x,w=roots_legendre(64); x/=2;w/=2
 for L in [.2,.7,1.0]:
  xx=L*x;W=L*w
  A=np.sqrt(W)[:,None]*np.exp(2j*np.pi*xx[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
  ev=np.linalg.svd(A,compute_uv=False)**2
  for k in range(min(n,len(w),22)):
   bd=np.exp(2*np.pi)*np.pi**(2*k)/math.factorial(k)**2
   check("finite_singular_value_envelope",max(0,ev[k]-bd),3e-13)
# Exact true discrete Fourier projection measure on fixed-size subsets, approximating CUE.
for L in range(5,13):
 for n in range(2,min(6,L)):
  z=np.exp(2j*np.pi*np.arange(L)/L)
  subsets=np.array(list(itertools.combinations(range(L),n)))
  prob=[]
  for s in subsets:
   V=z[s,None]**np.arange(n)[None,:]/np.sqrt(L)
   prob.append(abs(np.linalg.det(V))**2)
  prob=np.array(prob)
  check("discrete_projection_total",sum(prob)-1,3e-13)
  for groups in [2,3,4]:
   bins=(subsets*groups)//L
   C=np.stack([np.sum(bins==i,axis=1) for i in range(groups)],axis=1)
   for K in [1,2,3]:
    for t in [.05,.4,.9]:
     vals=np.exp(t*C*C*(C>K))
     joint=np.sum(prob*np.prod(vals,axis=1))
     pr=np.prod(np.sum(prob[:,None]*vals,axis=0))
     check("true_disjoint_bin_NA",max(0,joint-pr),3e-7*max(1,pr))
def w(m,n):return 16*np.maximum(0,1-4*np.abs(np.asarray(m)/n-1.5))**2
def J(n,x):
 ms=np.arange(0,2*n+1);ww=w(ms,n)
 return np.sum(ww*np.exp(2j*np.pi*x[...,None]*ms/n),axis=-1)/n
def V(n,x):
 if not len(x):return 0.
 return float(np.sum(J(n,x[:,None]-x[None,:])).real/n)
def clipped(n,x,K):
 bins=np.floor(x%n).astype(int);C=np.bincount(bins,minlength=n)
 return x[C[bins]<=K],C
for n in [8,17,31,64]:
 ms=np.arange(-2,2*n+3);delta=np.diff(w(ms,n),2)
 check("second_difference_variation",max(0,np.sum(abs(delta))-512/n),1e-9)
 for x in np.linspace(-n/2,n/2,80):
  check("true_canonical_kernel_decay",max(0,abs(J(n,np.array(x)))*(1+x*x)-128),1e-9)
 j=np.minimum(np.arange(n),n-np.arange(n));S=np.sum(512/(1+j*j))
 for mode in range(5):
  for rep in range(6):
   x=rng.uniform(0,n,n)
   if mode:x[:mode*n//5]=rng.uniform(.01,.99,mode*n//5)
   vm=V(n,x); m=np.arange(0,2*n+1);p=np.sum(np.exp(2j*np.pi*x[:,None]*m/n),axis=0)
   check("actual_pair_trace_identity",vm-np.sum(w(m,n)*abs(p)**2)/n**2,2e-10)
   for K in [1,2,4,8]:
    y,C=clipped(n,x,K); vc=V(n,y);tail=np.sum(C[C>K]**2)/n
    check("actual_dense_bin_deletion",max(0,abs(vm-vc)-2*S*tail),1e-10)
    xp=x.copy();xp[rep%n]=rng.uniform(0,n)
    yp,Cp=clipped(n,xp,K)
    check("actual_clipping_Hamming",max(0,abs(V(n,yp)-vc)-8*K*(K+1)*S/n),1e-10)
# CUE reference ensemble: exact band trace via actual Haar matrices, no random replacement of native model.
def haar(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(x);d=np.diag(r);return q*np.conj(d/abs(d))[None,:]
for n in [8,16,32]:
 m=np.arange(0,2*n+1)
 true_mean=np.sum(w(m,n)*np.minimum(m,n))/n**2
 obs=[];cl=[]
 for j in range(150):
  x=np.mod(np.angle(np.linalg.eigvals(haar(n)))*n/(2*np.pi),n)
  obs.append(V(n,x)); y,C=clipped(n,x,5);cl.append(V(n,y))
 se=np.std(obs,ddof=1)/math.sqrt(len(obs))
 check("actual_CUE_mean_within_six_SE",max(0,abs(np.mean(obs)-true_mean)-6*se),1e-8)
 check("fixed_threshold_CUE_clipping",max(0,abs(np.mean(obs)-np.mean(cl))-.6),1e-8)
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
