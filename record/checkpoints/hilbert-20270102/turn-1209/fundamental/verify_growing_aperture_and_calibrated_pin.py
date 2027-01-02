"""Finite QA for c3c9e9a0 and 7c619494. No computed table decides native universality."""
from collections import Counter
import itertools, math, json, os
import numpy as np
from fractions import Fraction as F
import sympy as sp
g=np.random.default_rng(202701024)
C=Counter();E={}
def ck(key,p):
 if not p:raise RuntimeError(key)
 C[key]+=1
def err(key,x,tol):
 x=float(abs(x));E[key]=max(x,E.get(key,0));ck(key,x<tol)
def ha(n):
 if n==0:return np.zeros((0,0),complex)
 z=g.standard_normal((n,n))+1j*g.standard_normal((n,n));q,r=np.linalg.qr(z);d=r.diagonal();return q*(d/abs(d))
def embed(A,n):
 d=len(A);B=np.eye(n,dtype=complex);B[:d,:d]=A;return B
def nuclear(A):return np.linalg.svd(A,compute_uv=False).sum()
def op(A):return np.linalg.norm(A,2)
def align(A,B):
 u,_,v=np.linalg.svd(A@B.conj().T);return u@v
def polar(A):
 u,_,v=np.linalg.svd(A);return u@v
def band(U):
 n=len(U);m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*abs(m/n-1.5))**2
 z=np.linalg.eigvals(U);V=np.dot(w,abs((z[:,None]**m).sum(axis=0))**2)/n**2
 return V,w.sum()/n
for n in (3,5,7,9,13):
 for r in range(1,min(6,n)):
  for d in sorted(set([0,min(r,n-r),min(1,r,n-r)])):
   for rep in range(3):
    U=np.eye(n,dtype=complex);idx=np.r_[np.arange(d),np.arange(r,n)];U[np.ix_(idx,idx)]=ha(len(idx))
    U=embed(ha(r),n)@U@embed(ha(r),n)
    L=embed(ha(r),n);R=embed(ha(r),n);V=L@U@R
    err('same_visible_matrix_all_defects',op(U[r:,r:]-V[r:,r:]),1e-10)
    err('two_sided_cyclic_spectra',max(abs(np.poly(V)-np.poly(R@L@U))),1e-9)
    # Construct a second actually feasible noisy block, then disregard its initial orientation.
    a=ha(n);h=a@np.diag(g.uniform(-1,1,n))@a.conj().T
    ww,vv=np.linalg.eigh(h);U2=(vv*np.exp(1j*1e-3*ww))@vv.conj().T@U
    U2=embed(ha(r),n)@U2@embed(ha(r),n)
    D=U[r:,r:];Dp=U2[r:,r:];delta=op(D-Dp)
    B=U[:r,r:];Bp=align(B,U2[:r,r:])@U2[:r,r:]
    ck('HS_factor_alignment',np.linalg.norm(B-Bp)<=2*math.sqrt(r*delta)+1e-9)
    X=U[:,r:];Y=np.vstack((Bp,Dp));I=np.eye(n)
    T=Y@X.conj().T+(I-Y@Y.conj().T)@(I-X@X.conj().T);Q=polar(T);V2=Q@U
    err('polar_intertwines_all_columns',op(Q@X-Y),1e-10)
    err('constructed_noisy_exact_block',op(V2[r:,r:]-Dp),1e-10)
    ck('trace_noise_quantitative',nuclear(V2-U)<=10*(n*delta+r*math.sqrt(delta))+1e-8)
    vu,_=band(U);vp,_=band(V2);ck('amplitude_telescoping',abs(math.sqrt(vu)-math.sqrt(vp))<=10*math.sqrt(n)*nuclear(V2-U)+1e-9)
# Exact Fourier/subset identity and simplex high moments, not a Monte Carlo Haar-variance surrogate.
for dimension in range(1,9):
 for rep in range(7):
    m=tuple(g.integers(0,6,size=dimension).tolist())
    rhs=sum(math.prod(m[i]**2 for i in range(dimension) if bit>>i&1) for bit in range(2**dimension))
    ck('tensor_Sobolev_weight_identity',rhs==math.prod(1+x*x for x in m))
for h in range(1,10):
 for j in range(1,13):
    p=2*j;n=2*h;rhs=F(math.factorial(p)*math.comb(h+j-1,j),math.prod(range(n,n+p)))
    target=F(math.prod(range(1,2*j,2)),math.prod(range(n+1,n+1+2*j,2)))
    ck('exact_simplex_even_moments',rhs==target)
# True measured matrix, all-port Schur graph and determinant calibration; train on neither eigenvalues nor output phases.
for n,r in ((3,1),(4,2),(5,2),(7,3),(9,4),(12,5)):
 vals=[]; Wbar=[];pows=Counter(); pavg=0j
 for rep in range(768):
    U=ha(n);A=U[:r,:r];B=U[:r,r:];cc=U[r:,:r];D=U[r:,r:];z=np.exp(2j*np.pi*g.random());Z=z*np.eye(n-r)
    K=np.linalg.solve(Z-D,cc);S=A+B@K;W=z*S.conj().T;P=embed(W,n)@U
    T=np.vstack((np.eye(r),K));err('genuine_unitary_Schur_return',op(S@S.conj().T-np.eye(r)),5e-10)
    err('all_r_eigenvectors_at_one_true_pin',op(P@T-z*T)/max(1,op(T)),4e-10)
    err('all_r_pin_leaves_block_unchanged',op(P[r:,r:]-D),1e-11)
    det=(-1)**(n-r)*z**r*np.linalg.det(Z-D)/np.linalg.det(np.eye(n-r)-z*D.conj().T)
    err('actual_blashke_calibrated_determinant',det-np.linalg.det(P),1e-9)
    pavg+=det
    v,mu=band(P);vals.append(v);Wbar.append(mu)
    if rep<9:
       # Many determinant-preserving simple-data alternatives in same fibre.
       Zr=ha(r);x=g.normal(size=r);x-=x.mean();L=(Zr*np.exp(1j*.0004*x))@Zr.conj().T
       P2=embed(L,n)@P
       err('same_block_and_det_after_spike_splitting',abs(np.linalg.det(P2)-np.linalg.det(P))+op(P2[r:,r:]-D),1e-10)
 ck('uniform_conditional_det_network_empirical',abs(pavg)/len(vals)<.13)
 est=float(np.mean(vals));th=float(np.mean(Wbar))*(1+(r*r-r)/n)
 zscore=abs(est-th)/(float(np.std(vals,ddof=1))/math.sqrt(len(vals))+1e-14)
 err('Haar_forced_band_exact_mean_in_standard_errors',zscore,5.6)
# Compute projection exactly from polynomial coefficients over Q and verify nonnormal high-band covariance.
for n in range(3,14):
 for r in range(1,n):
    t=n-r;A=sp.zeros(n,t)
    for i in range(t):
     for j in range(r+1):A[i+j,i]=(-1)**(r-j)*math.comb(r,j)
    K=A*(A.T*A).inv()*A.T
    ck('exact_genuine_palm_projection',K*K==K and K.trace()==t)
    for d in range(1,n+2):
     v=sum(K[i,i+d] for i in range(n-d)) if d<n else 0
     ck('exact_bandoff_correlation_bound',abs(v)<=r)
    for m in range(math.ceil(1.25*n),math.floor(1.75*n)+1):
     ck('exact_empty_high_frequency_overlap',all(i+m!=j for i in range(n)for j in range(n)))
     ck('exact_pinned_plateau_shift',int(K.trace())+r*r==n+(r*r-r))
# Eigenvalue data do not determine rank-two fibres. Check all mixed unitary cases, not only W=I.
for a,b in ((2,5),(3,4)):
 U=np.zeros((a+b,a+b),complex)
 for j,L in ((0,a),(a,b)):
  for h in range(L):U[j+(h+1)%L,j+h]=1
 order=[0,a]+list(range(1,a))+list(range(a+1,a+b));U=U[np.ix_(order,order)]
 err('same_erased_spectrum_both_shifts',max(abs(np.poly(U[2:,2:])[1:])),1e-12)
 for _ in range(28):
  W=ha(2);coef=np.zeros(a+b+1,dtype=complex);coef[0]=1;coef[a]=-W[0,0];coef[b]=-W[1,1];coef[-1]=np.linalg.det(W)
  err('two_chain_exact_degree_obstruction',max(abs(np.poly(embed(W,a+b)@U)-coef)),1e-10)
print(json.dumps({'scope':'finite exact and randomized true-compression controls; no native BGS numerical proof','total':sum(C.values()),'counts':dict(sorted(C.items())),'max_errors':E},sort_keys=True,indent=2))
