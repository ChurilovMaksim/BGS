"""Finite permutation-sector, likelihood normalization, spectator and sharpness checks."""
import sys
if not __debug__:raise SystemExit('REFUSED: optimized interpreter')
import numpy as np,itertools as it,math,random,json
from fractions import Fraction as F
C={};rng=np.random.default_rng(20261230);rg=random.Random(921)
def ck(x,s):
 if not x:raise ValueError(s)
def cnt(k,n=1):C[k]=C.get(k,0)+int(n)
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
def adj(q):return q.conj().T
def inv(pi):return tuple(np.argsort(pi))
def compose(p,q):return tuple(p[q[i]] for i in range(len(p)))
def mult(P,Q):
 R={}
 for p,v in P.items():
  for q,w in Q.items():
   r=compose(p,q);R[r]=R.get(r,0)+v*w
 return R
def dstar(P):return {inv(p):np.conj(v) for p,v in P.items()}
def cycles(p):
 l=[];seen=set()
 for a in range(len(p)):
  if a in seen:continue
  q=[];u=a
  while u not in seen:seen.add(u);q.append(u);u=p[u]
  l.append(q)
 return l
def word(pi,x):return tuple(x[inv(pi)[a]] for a in range(len(x)))
# Signed/symmetric projector coefficient bounds, including a noncentral
# continuous conjugate of (I+swap12)/2 not equal to an irrep projector.
for k in range(2,7):
 e=tuple(range(k));p=(1,0)+e[2:];t=(2,1,0)+e[3:] if k>=3 else p
 for b in (.127,.438,1.3):
  S={e:.5,p:.5};w={e:math.cos(b),t:1j*math.sin(b)};h=mult(mult(w,S),dstar(w));h2=mult(h,h)
  ck(all(abs(h.get(z,0)-h2.get(z,0))<1e-12 for z in set(h)|set(h2)),'idempotent')
  ck(all(abs(h.get(z,0)-a)<1e-12 for z,a in dstar(h).items()),'selfadjoint')
  ck(max(abs(z) for z in h.values())<=h[e].real+1e-12,'coefficient two word minor')
  if k>=3:
   zz=mult({p:1},h);yy=mult(h,{p:1});ck(any(abs(zz.get(z,0)-yy.get(z,0))>1e-10 for z in set(zz)|set(yy)),'noncentral control');cnt('noncentral_projection_controls')
  for n in (k,k+3,41,97):
   ratio=sum(v*n**(len(cycles(s))-k) for s,v in h.items())/h[e]
   if k/math.sqrt(n)<=1/3:
    B=k*k/n/(1-k/math.sqrt(n));ck(abs(1-ratio)<=B+1e-12,'exact normalized sector rank')
   cnt('regular_orbit_normalizations')
# Actual matrix cycle integrals with distinct weights/outcome alphabets;
# trace of nonnegative kernel product = direct independent product integral.
for n in (2,3,7,17,41,113):
 for d in (2,3,4,5):
  # Each tight weighted frame is a union of two distinct bases with unequal weights.
  f=[np.hstack([U(n),U(n)]) for _ in range(d)]
  w=[np.r_[np.ones(n)*.37/n,np.ones(n)*.63/n] for _ in range(d)]
  A=[]
  for a in range(d):
   b=(a+1)%d;K=np.abs(adj(f[a])@f[b])*np.sqrt(np.outer(w[a],w[b]))
   ck(abs(np.linalg.norm(K)**2-1/n)<1e-10,'weighted HS identity');A.append(K);cnt('tight_frame_HS_controls')
  prod=A[0]
  for y in A[1:]:prod=prod@y
  val=np.trace(prod).real
  ck(0<=val<=n**(-d/2)+1e-11,'cycle Schatten estimate')
  if n<=3:
   direct=0
   for idx in it.product(range(2*n),repeat=d):
    direct+=math.prod(A[a][idx[a],idx[(a+1)%d]] for a in range(d))
   ck(abs(direct-val)<1e-11,'independent full cycle enumeration');cnt('direct_cycle_words',(2*n)**d)
  cnt('rank_free_cycle_estimates')
# Actual full product POVM likelihood of a two-body antisymmetrizer vs
# tracial product for differing local frame choices including the sharp common basis.
for n in (5,17,37,41,67):
 A=U(n);B=U(n)
 for X,Y in [(A,A),(A,B)]:
  W=abs(adj(X)@Y)**2;q=(1-W)/(n*(n-1));mu=np.ones((n,n))/n**2
  tv=np.abs(q-mu).sum()/2
  ck(abs(q.sum()-1)<1e-10 and tv<=1/n+1e-10,'two-body TV')
  if X is Y:ck(abs(tv-1/n)<1e-10,'sharp overlap under same basis')
  cnt('actual_antisymmetric_product_measurements')
for n in range(2,70):
 for k in range(2,min(n,15)+1):
  distinct=math.prod(range(n-k+1,n+1));p=F(distinct,n**k);tv=1-p
  x=F(k*(k-1),2*n);ck(max(F(0),x-x*x/2)<=tv<=min(F(1),x),'birthday sharpness')
  cnt('exact_wedge_and_birthday_checks')
# Mixed Bell negative: invariant U⊗bar U does not have a nearly Haar local arc
# on that one-dimensional subspace.
for n in (2,3,7,11):
 u=U(n);v=np.eye(n).reshape(-1)/math.sqrt(n)
 ck(np.linalg.norm(np.kron(u,np.conj(u))@v-v)<1e-10,'fixed Bell vector');cnt('mixed_commutant_negatives')
# Tensor spectral direct sum on an arbitrary basis of the spectator and
# rank-two one-leg packet from two zero-transport cyclic comparators.
for n in (5,7,13):
 f=np.fft.fft(np.eye(n))/math.sqrt(n);n0=2*n
 packet=np.eye(n0)[:,[0,n]];sp=U(4);ph=rng.random(4);x=np.arange(n)/n
 for _ in range(14):
  l,w=rng.random(2);h=np.zeros((n0*4,n0*4),complex)
  for b in range(4):
   ix=((x+ph[b]-l)%1<w);q=f[:,ix]@adj(f[:,ix]);h+=np.kron(np.kron(np.eye(2),q),np.outer(sp[:,b],sp[:,b].conj()))
  p=np.kron(packet,np.eye(4));err=np.linalg.norm(adj(p)@h@p-w*np.eye(8),2);ck(err<=1/n+1e-10,'arbitrary spectator arc law')
  cnt('spectator_full_operator_windows')
# Exact boundaries for the random final-grid shift, both on translated and on
# wrapped source+spectator coordinates. Use a discretized torus with all offsets.
for M in (9,12,24):
 for fine in (1,2,3):
  if M%fine:continue
  for x in range(M):
   for y in range(M):
    t=(x//fine)*fine;w=3;grid=lambda z,a:((z-a)%M)//w
    prob=F(sum(grid(x+y,a)!=grid(t+y,a) for a in range(w)),w)
    ck(prob<=F(fine-1,w),'offset rounding both side labels');cnt('exact_spectator_grid_offset')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite algebra and negative/comparator checks; no full native limit by numerics'},sort_keys=True))
