"""Finite six-degree Gaussian integral against independently reduced, correctly centered oriented Weyl graphs."""
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
import hashlib,sys,itertools as it,math,json
import numpy as np
from pathlib import Path
from collections import Counter
C=Counter();E={};N=3
def ck(k,b):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def near(k,e,t=2e-11):
 e=float(np.max(np.abs(e)));E[k]=max(E.get(k,0),e);ck(k,e<t)
def file_sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
here=Path(__file__).resolve().parent
source=(here.parents[1] / 'mathematics' / 'fixed-map' / 'native_all_four_alternating_spectral_blocks_and_sharp_projection_scrambling.md')
ck('exact_source',file_sha(source)=='7be9738ebcf15d141f7aaf4fe1e2fb9a736755ec3c779a9ea5d8d90f944c3ce8')
# Real frozen field, actual ordinary finite Weyls and all their opposing labels.
idx=np.arange(N);X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*np.pi*idx/N))
def W(a,b):return np.exp(1j*np.pi*a*b/N)*np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b))
def tau(x):return np.trace(x,axis1=-2,axis2=-1)/N
reps=np.array([(a,b) for a,b in it.product([-1,0,1],repeat=2) if (a,b)!=(0,0)])
W0=np.array([W(*x) for x in reps]);st=np.arange(-9,10)
g=np.exp(-np.pi*(idx[:,None]+N*st[None,:])**2/N).sum(1);g=g/np.linalg.norm(g)
p=np.abs(np.einsum('a,dab,b->d',g,W0,g))**2/N
herm=[]
for d,(a,b) in enumerate(reps):
 if (a,b)>(0,0):
  V=W0[d];r=np.sqrt(p[d]/2);herm.extend([r*(V+V.conj().T),1j*r*(V-V.conj().T)])
herm=np.array(herm);mu2=sum(p);deglist=[(2,1,2,1),(2,2,1,1),(3,1,1,1)]
rng=np.random.default_rng(358);Cmat=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
Vlist=[np.eye(N),np.fft.fft(np.eye(N))/np.sqrt(N),np.linalg.qr(Cmat)[0]]
Y=[[W0,v[None,:,:]@W0@v.conj().T[None,:,:]] for v in Vlist]
def pairings(z):
 if not z:yield []
 else:
  a=z[0]
  for i,b in enumerate(z[1:]):
   for rest in pairings(z[1:i+1]+z[i+2:]):yield [(a,b)]+rest
gx,gw=np.polynomial.hermite.hermgauss(4);gx*=np.sqrt(2);gw/=np.sqrt(np.pi)
all8=np.array(list(it.product(range(4),repeat=8)),dtype=np.int8); sums=np.zeros((len(deglist),len(Vlist)),complex)
for start in range(0,len(all8),1024):
 inds=all8[start:start+1024];ww=np.prod(gw[inds],axis=1)
 H=np.einsum('bi,ixy->bxy',gx[inds],herm);H2=H@H;H3=H2@H
 for j,v in enumerate(Vlist):
  h=v@H@v.conj().T;h2=h@h
  sums[0,j]+=np.dot(ww,tau((H2-mu2*np.eye(N))@h@(H2-mu2*np.eye(N))@h))
  sums[1,j]+=np.dot(ww,tau((H2-mu2*np.eye(N))@(h2-mu2*np.eye(N))@H@h))
  sums[2,j]+=np.dot(ww,tau(H3@h@H@h))
ls=np.array(list(it.product(range(len(reps)),repeat=3)));w=np.prod(p[ls],axis=1);oppos=np.array([next(j for j,u in enumerate(reps) if np.all(u==-v)) for v in reps])
for x,degs in enumerate(deglist):
 blocks=np.repeat(np.arange(4),degs)
 for j,v in enumerate(Vlist):
  graph=0j;isolmass=0j
  for P in pairings(list(range(6))):
   neighbours=[set() for _ in range(4)]
   for a,b in P:
    if blocks[a]!=blocks[b]:neighbours[blocks[a]].add(blocks[b]);neighbours[blocks[b]].add(blocks[a])
   vals=[None]*6
   for k,(a,b) in enumerate(P):
    vals[a]=Y[j][blocks[a]%2][ls[:,k]]
    vals[b]=Y[j][blocks[b]%2][oppos[ls[:,k]]]
   tt=vals[0]
   for o in vals[1:]:tt=tt@o
   z=np.dot(w,tau(tt))
   if all(neighbours):graph+=z;C['retained_nonisolated_pairings']+=1
   else:isolmass+=z;C['removed_whole_block_pairings']+=1
  near('true_degree_six_cubature_equals_only_nonisolated_graphs',graph-sums[x,j])
  if abs(isolmass)>1e-10:ck('no_centering_would_be_wrong',abs(graph+isolmass-sums[x,j])>1e-10)
# Verify the unabsorbed W_(k-a) phase matters on literal integer lifts incl aliases, and phases in squared norms do not.
for _ in range(230):
 a,b,k=rng.integers(-8,9,(3,2));omega=lambda u,v:u[1]*v[0]-u[0]*v[1]
 phase=np.exp(1j*np.pi*omega(-a,k)/N)
 near('actual_Weyl_lift_phase_before_separation',W(*(-a))@W(*k)-phase*W(*(k-a)))
 if abs(phase-1)>.25:ck('missing_high_winding_projective_phase_is_detected',np.linalg.norm(W(*(-a))@W(*k)-W(*(k-a)))>.2)
# Finite sharp projections: noncommuting commutator identity and reference polynomial at independent rational masses.
for n in [3,5,11]:
 for r in range(1,n):
  for s in range(1,n):
   V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   P=np.diag(np.arange(n)<r).astype(float);Q=V[:,:s]@V[:,:s].conj().T;p0=r/n;q0=s/n
   M=P@Q-Q@P
   near('exact_projector_commutator',np.trace(M.conj().T@M)/n-2*np.trace(P@Q-P@Q@P@Q)/n)
   near('sharp_reference_reduces_all_lower_blocks',p0*p0*q0*q0+q0*q0*p0*(1-p0)+p0*p0*q0*(1-q0)-p0*q0*(p0+q0-p0*q0))
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'cubic_and_quadratic_wick':sums.real.tolist(),'scope':'finite actual ordinary-Weyl complete real cubature, sextic graph cancellation and exact projection identities; not an asymptotic freeness proof'},indent=2,sort_keys=True))
