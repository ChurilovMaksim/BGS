#!/usr/bin/env python3
"""Finite exact lattice checks and direct non-pinched native-sector open-chronology comparisons."""
import sys
if not __debug__:raise SystemExit("refuse optimized mode")
import numpy as np, itertools, math,json
rng=np.random.default_rng(202701012)
L=np.array([[3,-4],[-2,3]],dtype=object);Li=np.array([[3,4],[2,3]],dtype=object);I2=np.eye(2,dtype=int).astype(object)
LP={i:np.linalg.matrix_power(L if i>=0 else Li,abs(i)) for i in range(-48,49)}
lam=3+math.sqrt(8); qq=[1,5]
for k in range(1,24):qq.append(6*qq[-1]-qq[-2])
def qh(h):return int(np.trace(LP[h//2])) if not h%2 else qq[h//2]
s={};maxarg=0.;fd=0.;coupled=0.
def ck(k,t):
 if not t:raise AssertionError(k)
 s[k]=s.get(k,0)+1
def near(k,a,b,tol=4e-10):
 global maxarg
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));maxarg=max(maxarg,e);ck(k,e<tol)
for h in range(1,49):
 q=qh(h);A=LP[h]+I2
 ck("exact_positive_cat_factorization",np.array_equal(A,q*LP[h//2]@(L+I2 if h%2 else I2)))
 ck("root_order_formula",int(A[0,0]*A[1,1]-A[0,1]*A[1,0])==(8 if h%2 else 1)*q*q)
 ck("uniform_covering_scale",.34<q*lam**(-h/2)<1.9)
for d in range(2,24):
 pts=np.array(list(itertools.product(range(d),repeat=2)),dtype=int)
 masks=[np.all((pts@np.asarray((LP[h]+I2)%d,int).T)%d==0,axis=1) for h in range(41)]
 two=np.all((2*pts)%d==0,axis=1)
 for h in range(2,41):
  for j in range(1,h):
   g=math.gcd(h,j);choice=masks[g] if h//g%2 and j//g%2 else two
   ck("exact_intersection_on_finite_modules",np.array_equal(masks[h]&masks[j],choice))
# Simulate one-side true U cocycle, genuine finite-truncation leaf factors (p=2) and
# exact finite independent word mixtures. No claim a finite leaf truncation proves the asymptotic.
OR=np.array([[.5,1/math.sqrt(2)],[1/(2*math.sqrt(2)),.5]])
RR=np.array([[3.,-4.],[-2.,3.]]);RRI=np.array([[3.,4.],[2.,3.]])
n0=48; xx,yy=np.meshgrid(np.arange(n0)/n0,np.arange(n0)/n0,indexing="ij")
r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
sym=np.cos(14*np.pi*xx)+r(xx)/10+r(xx)*np.sin(2*np.pi*xx)/100+r(xx+.5)*((-3/5)*np.cos(2*np.pi*yy)+(4/5)*np.sin(2*np.pi*yy))/100-.1
fft=np.fft.fft2(sym)/n0**2
modes=np.array([(int(u if u<n0//2 else u-n0),int(v if v<n0//2 else v-n0)) for u,v in np.argwhere(abs(fft)>1e-10)])
coef=np.array([fft[u%n0,v%n0] for u,v in modes])
cosets=[np.array(z)/8 for z in itertools.product(range(8),repeat=2) if np.all(np.asarray((L+I2)@np.array(z),int)%8==0)]
ck("odd_cosets",len(cosets)==8)
for n in (3,5):
 ii,jj=np.indices((n,n)); bare=np.exp(-2j*np.pi*pow(8,-1,n)*(3*ii**2-2*ii*jj+3*jj**2)/n)/np.sqrt(n)
 def W(u,v):
  return np.diag(np.exp(2j*np.pi*u*(np.arange(n)+v/2)/n))@np.roll(np.eye(n),-v,axis=0)
 ws=np.stack([W(u,v) for u,v in modes]);eye=np.eye(n,dtype=complex)
 def U(y):
  y=(RR@y)%n; a=np.einsum('k,kij->ij',coef*np.exp(2j*np.pi*(modes@y)/n),ws)
  sc,V=np.linalg.eigh(a);return (V*np.exp(1j*.017*n*sc))@V.conj().T@bare
 def pf(y):
  a=eye
  for _ in range(2):a=U(y)@a;y=RR@y
  return a
 def pb(y):
  a=eye
  for _ in range(2):y=RRI@y;a=U(y).conj().T@a
  return a
 def H(y,b):
  b=np.array(b);ss=OR@b;uu=ss-b
  S=pf(y).conj().T@pf(y+ss);T=pb(y).conj().T@pb(y+uu)
  return S@W(-b[1],b[0])@T.conj().T
 def words(mid):
  P=[eye]; ds=(-3,0,3)
  for t in range(ds[0],ds[-1]+1):
   y=np.asarray(LP[t],float)@mid
   if t in ds:
    hh=H(y,(0,1) if t==0 else (1,0)); P=P+[hh@v for v in P]
   if t!=ds[-1]:
    u=U(y);P=[u@v for v in P]
  return P
 def F2(P):
  return sum(abs(np.vdot(x,y))**4 for x in P for y in P)/len(P)**2
 for h in (12,15,18,23):
  q=qh(h)
  for sample in range(4):
   p=rng.integers(0,q,2)/q+(cosets[int(rng.integers(8))]/q if h%2 else np.zeros(2))
   v=rng.uniform(-.5,.5,2)/q;y=p+v
   for t in range(-3,4):
    dv=np.asarray(LP[t],float)@v
    ck("centered_open_lift_radius",np.linalg.norm(dv)<=3*lam**abs(t)/q)
   A,B=words(p),words(y); ea=max(np.linalg.norm(a-b,2) for a,b in zip(A,B))
   dd=abs(F2(A)-F2(B));fd=max(fd,dd)
   ck("true_chronological_frame_lipschitz",dd<=8*n**4*ea+1e-9)
   X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));V=np.linalg.qr(X)[0]
   Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q=np.linalg.qr(Z)[0]
   near("unitary_only_ends_drop_F2",F2(A),F2([V@a@Q for a in A]),2e-8)
   if n==3:
    rep=lambda P:sum(np.kron(np.kron(a,a).conj(),np.kron(a,a)) for a in P)/len(P)
    RA,RB=rep(A),rep(B); near("two_copy_exact_frame_potential",sum(np.linalg.svd(RA,compute_uv=False)**2),F2(A),2e-8)
    dS=np.max(abs(np.linalg.svd(RA,compute_uv=False)-np.linalg.svd(RB,compute_uv=False)))
    ck("all_actual_coupled_singulars",dS<=4*ea+1e-10)
    coupled=max(coupled,dS)
print(json.dumps({"status":"PASS","seed":202701012,"counts":s,"largest_roundoff":float(f"{maxarg:.3g}"),"largest_observed_word_F2_difference":float(f"{fd:.4g}"),"largest_observed_singular_difference":float(f"{coupled:.4g}"),"scope":"exact integer lattice and finite-Lipschitz controls; finite leaf cutoff and moderate diagnostic coupling are not an asymptotic spectral estimate"},sort_keys=True,indent=2))
