"""Finite author gate: literal period groups with stress weights; exact shifted Cauchy, factor entropy, and rare-event selection.
The stress weights on literal groups are not the tiny nonlinear physical coefficient."""
import sys
if not __debug__ or sys.flags.optimize: raise SystemExit("finite verifier requires unoptimized Python")
import numpy as np, math,json,itertools
from collections import Counter
from fractions import Fraction as F
from scipy.special import logsumexp
rng=np.random.default_rng(20261230)
C=Counter();mx={}; rows=[]
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def err(k,x,t):
 x=float(abs(x));mx[k]=max(mx.get(k,0.),x);ck(k,x<t)
def ent(a):
 a=np.asarray(a);a=a[a>0];return -float(a@np.log(a))
def kl(a,b):
 mask=a>0;return a[mask]@np.log(a[mask]/b[mask])
def law(z):
 z=np.exp(z-np.max(z));return z/z.sum()
# All inequalities with hostile sparse/completely complex phases; alternative exact chi and information.
for n in [2,3,5,7,9,13,16,19,25]:
 y,d=np.indices((n,n)); idx=(y-d)%n
 for j in range(28):
  pi=law(rng.normal(0,1.14,n));rho=law(rng.normal(0,1.44,n));a=rng.random(n)**2
  a[rng.random(n)<.38]=0
  if not a.any():a[j%n]=1
  a=a/a.sum();beta=np.sqrt(pi)*np.exp(1j*rng.uniform(-np.pi,np.pi,n))
  vec=beta[(y+d)%n]/rho[:,None];gram=vec.conj().T@(vec*rho[:,None]);diag=np.real(np.diag(gram))@(a*a)
  b=(pi[:,None]/rho[idx]).sum(axis=0);z=np.array([sum(pi[p]*a[(p-i)%n] for p in range(n)) for i in range(n)])
  err('raw-diagonal-identity',diag-b@(a*a),1e-10)
  err('chi-square-normalization',diag-1-(pi[:,None]*((a[None,:]-rho[idx])**2/rho[idx])).sum(),1e-10)
  err('actual-complex-double-Gram',a@gram@a-np.sum(rho*abs(vec@a)**2),1e-10)
  ck('Cauchy-raw-smaller',abs(beta.sum())**2<=np.real(a@gram@a)+1e-11)
  ap=(1/b)/(1/b).sum()
  err('completed-squares-minimizer',b@(a*a)-1/(1/b).sum()-b@((a-ap)**2),2e-10)
  ck('sparse-library-floor',diag*sum(a>0)>=np.sqrt(pi).sum()**2-1e-9)
  E=sum(pi[i]*kl(a,rho[idx[i]]) for i in range(n))
  err('Rho-KL-information-split',E-(ent(z)-ent(a)+kl(z,rho)),2e-12)
  ck('double-Jensen-data-processing',math.log(diag)+1e-12>=E>=ent(z)-ent(a)-1e-12)
  uh=np.ones(n)/n
  err('uniform-reference-floor',math.fsum((pi[:,None]/uh[idx]*(uh**2)).flat)-1,3e-15)
  mixed=.5*uh;mixed[0]+=.5
  ck('reference-not-forced-Haar',sum((pi[:,None]/mixed[idx]*(uh**2)).flat)<=2)
  if j%2==0:
   inds=rng.integers(0,n,3*n);v=rng.random(len(inds));v/=v.sum();agg=np.bincount(inds,weights=v,minlength=n)
   split=sum(v*v*b[inds]);full=b@(agg*agg)
   ck('duplicate-label-cross-diagonal-positive',full>split)
# Exact abstract Bernoulli group factors and product pressure with arbitrary nonuniform phases.
for g in [2,3,4,5,7]:
 idx=(np.arange(g)[:,None]-np.arange(g)[None,:])%g
 for p in [np.arange(g)**2*.23+np.sin(np.arange(g)),rng.normal(size=g)]:
  pi=law(-p);sig=(pi[:,None]*pi[idx]).sum(0)
  ck('entropy-lies-strictly-between',ent(pi)<ent(sig)<math.log(g)-1e-10)
  err('factor-Fourier-real-and-positive',max(abs(np.fft.fft(sig)-abs(np.fft.fft(pi))**2)),2e-15)
  for t in [-2.,-.3,0.,.04,.5,1.4]:
   rh=law(-t*p);d=(pi[:,None]/rh[idx]).sum(0);c0=logsumexp(-t*p)-logsumexp(-t*(pi[:,None]*p[idx]).sum(axis=0))
   rr=-math.log((1/d).sum())
   ck('single-letter-lower-pressure-bound',rr>=c0-1e-12)
   if t:
    ck('strict-pressure-gap',c0>1e-9)
   else:err('flat-pressure-zero',rr,1e-13)
   for m in [2,3,4,5]:
    sums=0.
    for dword in itertools.product(range(g),repeat=m):sums+=math.prod(1/d[alpha] for alpha in dword)
    err('exact-arbitrary-library-pressure-tensorization',-math.log(sums)-m*rr,4e-12)
# Genuine two-sheet factor F(x)_i=x_i XOR x_{i+1}; cyclic parity constraint and conditional exact entropy.
for m in range(3,14):
 n=2**m;ids=np.arange(n,dtype=int);pop=np.array([int(x).bit_count() for x in ids]);rot=((ids<<1)%n)+(ids>>(m-1));dest=ids^rot
 for p in [.12,.31,.52,.79]:
  w=p**pop*(1-p)**(m-pop);q=np.bincount(dest,weights=w,minlength=n)
  ck('non-iid-factor-parity-uses-past',sum(q==0)==n//2)
  l=q[dest];err('exact-pair-fiber',max(abs(l-w-w[::-1])),1e-13)
  err('conditional-factor-Shannon',ent(w)-ent(q)-sum(w*np.log(l/w)),2e-12)
  ck('factor-entropy-two-label-loss',ent(q)>=ent(w)-math.log(2)-1e-12)
  for pm in [np.arange(n)%5!=0,pop>=m//2]:
   wp=w*pm;wp/=wp.sum();q2=np.bincount(dest,weights=wp,minlength=n)
   mix=wp.copy();tmp=wp.copy()
   for _ in range(m-1):tmp=tmp[rot];mix+=tmp
   mix/=m; qm=np.bincount(dest,weights=mix,minlength=n)
   ck('conditioning-cyclic-mixture-cost',-1e-11<=ent(qm)-ent(q2)<=math.log(m)+1e-11)
# Genuine hidden two-chain factor with correlated transitions; compute every finite periodic word by two separate routes.
K=np.array([[.91,.09],[.31,.69]])
for m in range(3,10):
 n=2**m;ids=np.arange(n);bits=((ids[:,None]>>np.arange(m))&1);wt=np.prod(K[bits,np.roll(bits,-1,axis=1)],axis=1);z=wt.sum();wt/=z
 qm=np.zeros(n)
 for i in range(n):qm+=wt[i]*wt[ids^i]
 for word,bv in enumerate(bits):
  M=np.eye(2)
  for aa,bb in zip(bv,np.roll(bv,-1)):
   i,j=np.indices((2,2));M=M@(K*K[i^aa,j^bb])
  err('actual-cyclic-two-chain-hidden-factor',np.trace(M)/z**2-qm[word],3e-13)
 ck('correlated-hidden-entropy-between',ent(wt)<ent(qm)<m*math.log(2))
# Exact rational finite-group tensor information spectra vs Hoeffding, unlike high entropic labels.
p=F(19,100);s=2*p*(1-p);sig=[1-s,s];mu=float((1-2*p)**2)
for m in range(12,156,3):
 weights=[math.comb(m,j)*sig[1]**j*sig[0]**(m-j) for j in range(m+1)]
 ck('rational-factor-exact-unit-mass',sum(weights)==1)
 bset=[j for j in range(m+1) if 1-2*j/m>=mu/2]
 un=sum(math.comb(m,j) for j in bset)/2**m;ph=sum(float(weights[j]) for j in bset)
 ck('true-vs-uniform-displacement-selector',un<=math.exp(-m*mu**2/8)+1e-14 and 1-ph<=math.exp(-m*mu**2/8)+1e-14)
# Literal G_m exact integer roots, cyclic shifts/symmetrization and a NONphysical stress potential.
S=np.array([[3,4],[2,3]],dtype=int)
for m in range(1,5):
 A=np.linalg.matrix_power(S,m)-np.eye(2,dtype=int);n=abs(round(np.linalg.det(A)));adj=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]]);seen={(0,0)};st=[(0,0)]
 while st:
  v=np.asarray(st.pop())
  for j in range(2):
   w=tuple((v+adj[:,j])%n)
   if w not in seen:seen.add(w);st.append(w)
 pts=np.array(sorted(seen));lookup={tuple(z):j for j,z in enumerate(pts)}
 ck('true-period-group-cardinality',len(pts)==n);ck('true-period-root-equation',not np.any(pts@A.T%n))
 perm=np.array([lookup[tuple(z)] for z in pts@S.T%n]); cost=np.sin(2*np.pi*pts[:,0]/n)+.37*np.cos(2*np.pi*(pts[:,0]-pts[:,1])/n)
 v=cost.copy();sm=cost.copy()
 for i in range(1,m):v=v[perm];sm+=v
 pi=law(-sm); ids=np.arange(n); a=rng.random(n);a/=a.sum(); rho=law(rng.normal(size=n))
 minus=np.array([[lookup[tuple(z)] for z in (y-pts)%n] for y in pts]);rhos=rho.copy();aa=a.copy();x=rho.copy();z=a.copy()
 for _ in range(1,m):aa=aa[perm];rhos=rhos[perm];x+=rhos;z+=aa
 x/=m;z/=m
 err('true-cyclic-stress-Gibbs-invariance',max(abs(pi-pi[perm])),2e-12)
 ck('joint-quadratic-perspective-cyclic-convex',sum((pi[:,None]/rho[minus]*a**2).flat)>=sum((pi[:,None]/x[minus]*z**2).flat)-1e-12)
 sig=(pi[:,None]*pi[minus]).sum(0);f=np.exp(2j*np.pi*pts[:,0]/n)
 err('literal-torus-character-difference',sig@f-abs(pi@f)**2,3e-12)
 rows.append({'m':m,'G':n,'root_shannon_per_m':ent(pi)/m,'difference_shannon_per_m':ent(sig)/m,'uniform_rate':math.log(n)/m})
print(json.dumps({'total':sum(C.values()),'cases':dict(sorted(C.items())),'worst_errors':dict(sorted(mx.items())),'literal_groups_with_stress_potential':rows,'scope':'finite algebra and diagnostic controls; no finite-rate proof of the nonlinear asymptotic or effective fixed-tau entropy'},indent=2,sort_keys=True))
