#!/usr/bin/env python3
"""Independent finite-dimensional controls for the four connected/rare source notes. No large-N inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib
import itertools as it
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]/'evidence/research/grothendieck_recovered_hilbert_2658_2677_20270101/source_bound_connected'
FILES={
"native_complementary_connected_logical_tomography.md":"9c52bead8870053257b73540853cf21370a4893cc87a17e24ae57cfd1a14c586",
"native_rare_triple_or_connected_logical_purity.md":"df8a0ef24fcea8baf39601d2468f4002d06a9c98dd9280565a68d994bca8a95c",
"native_rank_and_compact_obstructions_to_rare_triples.md":"40c9d8df3d690ce7339e45f6141c2db872c2b0ba7919f59e46b30ad3e252d190",
"general_sharp_rare_rectangle_clipping_code.md":"7e6d4ab7ae9c9d6fb6de346aa26bd7d519a4fbfcf83faebda46391e3c09254b5"}
for k,v in FILES.items(): assert hashlib.sha256((ROOT/k).read_bytes()).hexdigest()==v
rng=np.random.default_rng(2027010118); count={}
def bump(k,n=1):count[k]=count.get(k,0)+n
def check(v,k): assert v,k; bump(k)
def near(a,b,t=5e-9):return np.max(np.abs(np.asarray(a)-np.asarray(b)))<t
def posroot(a):
 y,u=np.linalg.eigh((a+a.conj().T)/2); assert y.min()>-1e-10
 return (u*np.sqrt(np.maximum(y,0)))@u.conj().T
def random_iso(m,n):
 x=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n)); return np.linalg.qr(x)[0]
def marg(T,I):
 I=tuple(I);J=tuple(a for a in range(T.ndim) if a not in I)
 w=T.transpose(I+J).reshape(math.prod(T.shape[i] for i in I),-1)
 return w@w.conj().T
def purity(h):return np.linalg.norm(h,'fro')**2
def calcC(F,n,r,I):
 J=tuple(j for j in range(4) if j not in I)
 w=F.reshape([n]*4+[r]).transpose(I+J+(4,)).reshape(n**len(I),-1,r)
 return sum(purity(A-np.trace(A)*np.eye(r)/r)/r for a,b in it.product(w,repeat=2) for A in [a.conj().T@b])
for n,r in [(2,1),(2,2),(2,5),(3,2),(3,5),(3,13)]:
 for trial in range(4):
  F=random_iso(n**4,r);T=F.reshape([n]*4+[r])/math.sqrt(r);cc=[];dd=[]
  for i in range(4):
   h=marg(T,(i,4));rh=posroot(h)
   tr=np.einsum('akal->kl',rh.reshape(n,r,n,r))/math.sqrt(n)
   E=rh-np.kron(np.eye(n)/math.sqrt(n),tr); ee=purity(E); dd.append(ee)
   check(near(np.eye(r)/r,tr@tr+np.einsum('akal->kl',(E@E).reshape(n,r,n,r))),'sqrt_partial_trace_squares')
   check(purity(rh-np.eye(n*r)/math.sqrt(n*r))<=2*ee+1e-8,'squared_reference_flatness')
   cs=calcC(F,n,r,(i,));cc.append(cs)
   check(near(cs,r*purity(h-np.kron(marg(T,(i,)),np.eye(r)/r))),'one_body_unit_calibration')
   vals=np.linalg.eigvalsh(h);k0=3.5
   check(sum(float(z) for z in vals if z>k0/(n*r)) <= (1-1/math.sqrt(k0))**(-2)*purity(rh-np.eye(n*r)/math.sqrt(n*r))+1e-8,'spectral_cap_at_squared_error')
  for I in it.combinations(range(4),2):
   J=tuple(a for a in range(4) if a not in I)
   pA=purity(marg(T,I));pB=purity(marg(T,J));cs=calcC(F,n,r,I)
   check(near(cs,r*pB-pA),'complementary_logical_parseval')
   check(cs-(cc[I[0]]+cc[I[1]])/n>=-1e-8,'connected_trace_removal')
   hRS=marg(T,I+(4,)); pair=marg(T,I)
   check(near(cs,r*purity(hRS-np.kron(pair,np.eye(r)/r))),'nonnative_full_Choi_dictionary')
# Synchronized MUBs, also tested in composite dimensions without a field assumption.
for n in [3,5,9,15,25,41]:
 j=np.arange(n);D=np.exp(2j*np.pi*np.outer(j,j)/n)/np.sqrt(n)
 bases=[np.eye(n,dtype='complex'),D,np.exp(2j*np.pi*j*j/n)[:,None]*D]
 for A,B in it.combinations(bases,2):
  check(near(abs(A.conj().T@B)**2,1/n),'composite_MUB_pairs')
 if n in [3,5]:
  worlds=[]
  for side in range(2):
   L=random_iso(n,n); bas=[L@(b if side==0 else b.conj()) for b in bases]
   ident=np.eye(n).reshape(-1)/np.sqrt(n); Q0=np.eye(n*n)-np.outer(ident,ident)
   Ds=[];Os=[]
   for b in bas:
    s=np.stack([(a[:,None]*a.conj()[None,:]).reshape(-1) for a in b.T],axis=1)
    diag=s@s.conj().T-np.outer(ident,ident);Ds.append(diag);Os.append(Q0-diag)
   worlds.append((Ds,Os,Q0))
  (D1,A,P),(D2,B,Qm)=worlds
  target=np.kron(P,Qm); ans=sum(np.kron(a,b) for a,b in zip(A,B))
  check(np.linalg.eigvalsh(ans-target).min()>-1e-8 and np.linalg.eigvalsh(3*target-ans).min()>-1e-8,'full_synchronized_frame_bounds')
  miss=np.kron(D1[0],D2[1]);check(near((np.kron(A[0],B[0])+np.kron(A[1],B[1]))@miss,0) and np.trace(miss).real>.5,'two_setting_exact_blind_corner')
# Sharp static one-erasure control and random coupled rare-effect second moments.
for n in [5,7,9,41]:
 z=[(a,b,(a+b)%n,(a+2*b)%n,(a+3*b)%n) for a,b in it.product(range(n),repeat=2)]
 if n%3:
  for i,j in it.combinations(range(5),2):
   check(len({(v[i],v[j]) for v in z})==n*n,'static_all_pair_couplings')
 else:
  check(len({(v[0],v[4]) for v in z})<n*n,'nonunit_determinant_negative_control')
for n in [3,5,7]:
 x=np.arange(n)
 for psize in range(1,n):
  P=random_iso(n,psize);A=P@P.conj().T; p=psize/n
  U=random_iso(n,n);B=U@A@U.conj().T
  H=np.zeros((n*n,n*n),complex)
  for k,l in it.product(range(n),repeat=2):
   W=np.roll(np.diag(np.exp(2j*np.pi*l*x/n)),k,axis=0)
   H+=np.kron(W@A@W.conj().T,W.conj()@B@W.T)/(n*n)
  check(near(np.trace(H).real/(n*n),p*p) and purity(H)/(n*n)<=p**3+1e-9,'genuinely_tied_rare_second_moments')
  for h in [random_iso(n*n,1) for _ in range(6)]:
   rho=h@h.conj().T; bound=p*p+p**1.5*math.sqrt(n*n*purity(rho)-1)
   check(np.trace(rho@H).real<=bound+1e-9,'rare_pair_Choi_Cauchy')
# True cyclic commutator, actual optimized threshold, all six purities, erasures, firing charge.
l=Q(13,41); K=set(range(0,37,3)); assert len(K)==13
def W(w):return (w in K)*1
ords=np.array([(a,b) for a,b in it.product(range(41),repeat=2)],dtype='int64')
z=np.array([[W(a)+W(b),W((a+1)%41)+W((b+1)%41),W(a)+W((b+1)%41),W((a+1)%41)+W(b)] for a,b in ords])
sgn=np.array([1,1,-1,-1]);check(np.all(z@sgn==0),'actual_additive_rectangle')
check(Q(sum(int(v*v) for v in ((z>0).astype(int)@sgn)),41**2)==4*l*l,'exact_clipped_rectangle')
for q in [11,23,41,83,169,1681]:
 # squared gamma=3/2 objective, exact rational all atoms.
 pts=[(0,(1-l)**2),(1,2*l*(1-l)*(1-Q(1,q))),(2,l*l*(1-Q(1,q))),(q-1,2*l*(1-l)/q),(2*(q-1),l*l/q)]
 scores={x:x**3*sum(v for y,v in pts if y>=x)**2 for x,_ in pts}
 check(max(scores,key=scores.get)==q-1,'true_spectral_threshold')
 c=np.arange(q);g=-c;dt=.0001/(2*q)
 for h in range(3):
  B=np.exp(1j*dt*g*h)
  ph=B*np.roll(B.conj(),1);D=(q*(c==0)-1)*h
  check(near(np.angle(ph)/dt,D,9e-6),'principal_log_commutator_actual_seam')
 check(Q(1,q)*(2*l-l*l)==sum(v for y,v in pts if y>=q-1),'spectral_rank_fraction')
 check(sum(x*v for x,v in pts)==4*l*(1-Q(1,q)) and sum(x*x*v for x,v in pts)==(q-1)*(2*l+2*l*l),'physical_marker_moments')
for s in [2,3,5,7,8,11,41]:
 T=[(y,(y+u+v)%s,(y+u)%s,(y+v)%s) for u,v,y in it.product(range(s),repeat=3)]
 for I in it.combinations(range(4),3):
  check(len({tuple(z[i] for i in I) for z in T})==s**3,'true_erased_code_complement')
 for I in it.combinations(range(4),2):
  x=np.array([z[I[0]]*s+z[I[1]] for z in T]);hist=np.bincount(x,minlength=s*s)
  check(np.all(hist==s),'all_six_uniform_tail_purities')
 # phase cancellation on every true codeword (including composite, even s)
 check(all((a+b-c-d)%s==0 for a,b,c,d in T),'all_tail_character_Wards')
for i,j in it.combinations(range(4),2):
 def quad(a,b):return ((a,b),((a+1)%41,(b+1)%41),(a,(b+1)%41),((a+1)%41,b))
 c=[quad(a,b) for a,b in ords]
 check(len({(x[i],x[j]) for x in c})==41**2,'all_six_head_purities')
def partitions(s,top=None):
 if not s:yield ();return
 for a in range(min(s,top or s),0,-1):
  for b in partitions(s-a,a):yield (a,)+b
for k in (2,4):
 for part in partitions(k):
  for n in range(8,132):
   dim=Q(1)
   for i,w in enumerate(part):
    for j in range(w):
     hook=w-j+sum(int(v>j) for v in part[i+1:]);dim*=Q(n+j-i,hook)
   check(dim.denominator==1 and dim>=Q((n-3)**k,math.factorial(k)),'exact_compact_hook_contents')
print(json.dumps({"checks":count,"source_bindings":FILES,"status":"PASS"},sort_keys=True,indent=2))
