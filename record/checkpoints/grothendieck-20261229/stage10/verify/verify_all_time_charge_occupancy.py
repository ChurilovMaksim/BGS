"""Finite block Gram, actual-effect transfer, and same-system repeated measurements."""
if not __debug__: raise SystemExit('REFUSED: optimized interpreter')
import math, json, itertools as it
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(411291); C={}
def ck(z,msg):
 if not z: raise RuntimeError(msg)
 C[msg]=C.get(msg,0)+1
def adj(a): return a.conj().T
def u(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(x); return q*np.exp(-1j*np.angle(np.diag(r)))
def op(a):return np.linalg.norm(a,2)
def abtr(a):return np.linalg.norm(a,'nuc')
def H(r):
 p=np.linalg.eigvalsh((r+adj(r))/2);p=p[p>1e-14];return -float(np.sum(p*np.log(p)))
def root(a):
 p,q=np.linalg.eigh(a);return (q*np.sqrt(np.maximum(0,p)))@adj(q)
for d in (4,7,10):
 eye=np.eye(d); s0=np.roll(eye,1,axis=0); t=d-1; R=[np.diag(eye[j]) for j in range(d)]; basis=u(d)
 for e in (0.,.002,.01):
  w=(basis*np.exp(1j*e*rng.random(d)))@adj(basis);v=w@s0;vs=np.linalg.eig(v);ev,fr=vs
  def pw(h):return (fr*(ev**h))@adj(fr)
  eps=max(abs(np.diag(pw(h))).max() for h in range(1,t+1))
  W=(basis*np.exp(1j*e*rng.random(d)))@adj(basis);M=[(1-e)*W@q@adj(W)+e*eye/d for q in R];delta=sum(abtr(x-y) for x,y in zip(M,R))/d
  Sg=u(d);sig=[Sg[:,i:i+1]@adj(Sg[:,i:i+1])*rng.random()/d for i in range(d)];p=sum(np.trace(a).real for a in sig)
  for start in (-37,-1,0,9,83):
   for s in (1,2,d-1,d,d+1,2*d-1,4*d+1):
    mats=[pw(h) for h in range(start,start+s)];b=min(1.,math.ceil(s/(t+1))*(1+t*eps)/s)
    z=[sum(adj(vh)@r@vh for vh in mats)/s for r in R];am=[sum(adj(vh)@q@vh for vh in mats)/s for q in M]
    for y in z:ck(op(y)<=b+1e-9,'Gram_blocks_all_offsets')
    for L in (1,2,3):
     val=sum(sum(sorted([np.trace(a@y).real for y in am],reverse=True)[:L]) for a in sig)
     ck(val<=L*b*p+delta+1e-8,'actual_best_list_positive_subensemble')
# Actual quantum reference and single-system instrument; vary nonselective
# unital implementation while keeping the same POVM effects, no fresh system.
for d in (3,4):
 I=np.eye(d);v=np.roll(I,1,axis=0);z0=np.eye(d).reshape(-1)/math.sqrt(d);r0=z0[:,None]@z0[None,:];R=[np.diag(I[j]) for j in range(d)];t=d-1
 for e in (0.,.008):
  v0=u(d);W=(v0*np.exp(1j*e*rng.random(d)))@adj(v0);M=[(1-e)*W@q@adj(W)+e*I/d for q in R];delta=sum(abtr(x-y) for x,y in zip(M,R))/d
  for after in (I,u(d)):
   inst=[np.kron(after@root(q),I) for q in M];branches={():r0};cum=0
   for step,(a,s) in enumerate(((d+1,d+1),(-7,2*d),(5,d))):
    bb=min(1.,math.ceil(s/d)/s);cum-=math.log(min(1.,bb+delta)); Vs=[np.kron(np.linalg.matrix_power(v,h),I) for h in range(a,a+s)];new={};selectedsuccess=0.;oldsuccess=0.
    for hist,state in branches.items():
     pre=sum(vh@state@adj(vh) for vh in Vs)/s;pred=(hist[-1]+1)%d if hist else 0
     follows=all(y==(0 if j==0 else (hist[j-1]+1)%d) for j,y in enumerate(hist))
     oldsuccess+=follows*np.trace(state).real
     for y,k in enumerate(inst):
      q=k@pre@adj(k);new[hist+(y,)]=q;selectedsuccess+=follows*(y==pred)*np.trace(q).real
    ck(selectedsuccess<=bb*oldsuccess+delta+1e-9,'true_selected_conditional_path_recursion')
    branches=new;blocks=[np.trace(q.reshape(d,d,d,d),axis1=0,axis2=2) for q in branches.values()];total=sum(blocks);ck(op(total-I/d)<1e-9,'same_quantum_reference_marginal')
    ck(sum(H(q) for q in blocks)-H(total)>=cum-1e-9,'conditional_quantum_entropy_of_full_true_record')
# Exact commuting weak maximal checks. Supremum over ALL times in a finite
# cycle occurs in the first period or at its period mean, a convex combination.
for d in (36,49,64,81):
 for pat in ([0],[0,1],[0,2,5],[0,d//2],[0,d//3,2*d//3]):
  y=[F(j in pat) for j in range(d)];delta=sum(y)/d
  for eta in (F(1,3),F(1,4),F(1,5),F(1,2)):
   exc=set()
   for sg in (-1,1):
    bad=set()
    for j in range(d):
     m=max(sum(y[(j+sg*h)%d] for h in range(s))/s for s in range(1,d+1))
     if m>eta:bad.add(j)
    ck(F(len(bad),d)<=delta/eta,'exact_maximal_anchored_all_forward_horizons');exc|=bad
   ck(F(len(exc),d)<=2*delta/eta,'common_both_time_directions')
# Permutation clock shared without refresh: at every r the support has ≤d² words.
for d in (3,5,7,11):
 r=5;w={tuple((i+(t+1)*h)%d for t in range(r)) for i,h in it.product(range(d),repeat=2)};ck(len(w)==d*d<d**r,'shared_date_extensive_entropy_negative');ck(np.array_equal(np.linalg.matrix_power(np.roll(np.eye(d),1,axis=0),d),np.eye(d)),'pointwise_late_return_negative')
# One bad stationary coordinate of trace 1/d; nonunital reset every outcome
# to it. Then probability one at the next date contradicts b+delta.
d=11; T=d-2; ck(1>F(1,T+1)+F(1,d),'nonunital_reset_exception_negative')
print(json.dumps(C,sort_keys=True))
