if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from pathlib import Path
import json, numpy as np
rng=np.random.default_rng(413702)
def native(N):
 p=np.arange(N);x=p/N;h=pow(2,-1,N);ang=(-3-4j)/5
 rr=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
 A=np.diag((np.cos(14*np.pi*x)+rr(x)*(.1+.01*np.sin(2*np.pi*x))-.1).astype(complex));a=rr(((p+h)%N)/N)*ang/200
 for j in range(N):A[j,(j+1)%N]+=a[j];A[(j+1)%N,j]+=a[j].conjugate()
 u=p[:,None];v=p[None,:];M=np.exp(-2j*np.pi*((3*u*u-2*u*v+3*v*v)*pow(8,-1,N)%N)/N)/np.sqrt(N)
 return A,M

def types(k):
 if k==1:yield (0,);return
 for p in types(k-1):
  for j in range(max(p)+2):yield p+(j,)

def equality_polynomial(a,b,coeff):
 return sum(coeff[d]*sum(a**(d-1-h)*b**h for h in range(d)) for d in range(1,len(coeff)))

def char_poly(z):
 c=[1]
 for r in z:
  cc=[0]*(len(c)+1)
  for j,x in enumerate(c):cc[j]-=r*x;cc[j+1]+=x
  c=cc
 return c

# Exact equality selector on roots, and partition projector/annihilator classification.
sel=partition=0
for N in range(2,7):
 z=tuple(range(-N//2, -N//2+N)); coeff=char_poly(z)
 E=[[equality_polynomial(a,b,coeff) for b in z] for a in z]
 for i,j in product(range(N),repeat=2):
  assert (E[i][j]!=0)==(i==j);sel+=1
 for k in range(1,6):
  for p in types(k):
   b=max(p)+1
   if b>N:continue
   reps=[p.index(c) for c in range(b)]
   edges=[(reps[p[j]],j) for j in range(k) if j!=reps[p[j]]]
   cross=list(combinations(reps,2));hits=0
   for t in product(range(N),repeat=k):
    D=1
    for i,j in edges:D*=E[t[i]][t[j]]
    for i,j in cross:D*=z[t[i]]-z[t[j]]
    yes=all((p[i]==p[j])==(t[i]==t[j]) for i,j in combinations(range(k),2));assert (D!=0)==yes;hits+=yes;partition+=1
   assert hits==np.prod(np.arange(N-b+1,N+1))

rank=schur=0;worst=1.
for N in (3,5):
 A,M=native(N);e,R=np.linalg.eigh(A)
 for t in (.7,1.3,3.2):
  U=(R*np.exp(1j*t*e))@R.conj().T@M;z,V=np.linalg.eig(U);V/=np.linalg.norm(V,axis=0);assert np.linalg.norm(V.conj().T@V-np.eye(N))<1e-8
  for k in range(1,6):
   for p in types(k):
    b=max(p)+1
    if b>N:continue
    T=np.array([tuple(x[c] for c in p) for x in permutations(range(N),b)]);d=len(T)
    for q in (0,k//2,k):
     K=np.ones((d,d),complex)
     for j in range(k):
      B=V.conj() if j<q else V;K*=B[T[:,j,None],T[None,:,j]]
     s=np.linalg.svd(K,compute_uv=False);worst=min(worst,float(s[-1]));assert s[-1]>1e-11;rank+=1
  for p,q in ((1,1),(2,2),(4,4),(9,9),(15,15),(9,3),(3,9),(10,0),(0,10)):
   K=V**p*V.conj()**q
   s=np.linalg.svd(K,compute_uv=False);assert s[-1]>1e-25;schur+=1
# Nontrivial root-of-unity spectra are not enough: balanced all-equal Fourier block singular all tested powers.
for N in (3,5,7):
 V=np.exp(2j*np.pi*np.arange(N)[:,None]*np.arange(N)[None,:]/N)/np.sqrt(N)
 for r in (1,2,7):assert np.linalg.matrix_rank(abs(V)**(2*r),tol=1e-12)==1
out=dict(exact_divided_difference_controls=sel,exact_partition_classifications=partition,moderate_native_partition_blocks=rank,mixed_schur_power_controls=schur,flat_fourier_adverse=9,min_float_partition_singular=worst,scope='moderate times only; exact arbitrary k proof uses valuation flags and LW')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
