#!/usr/bin/env python3
"""Exact deck/hidden prior horizontal guards; physical and counterexample controls.
Reuses only the separately frozen genuine physical matrix constructor 3c03a1b9."""
if not __debug__: raise RuntimeError("Optimized mode forbidden: deck verification requires normal execution.")
import hashlib,itertools,json,math,random
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.linalg import eigvals
from scipy.optimize import linear_sum_assignment
from verify_clean_force_transfer_spectral_equivalence import physical,ctr
def ck(x,msg):
 if not x:raise RuntimeError(str(msg))
def check_register_words():
 C=0;rev=0;neg=False;fails=0
 for n in [3,5,7,9,13]:
  h4=pow(n,-1,4)
  for m in [1,2,3,4,5]:
   h=math.gcd(4,3**m-1)
   rr=random.Random(2777100+n*23+m)
   words=(itertools.product(range(n),repeat=m) if n**m<=9000 else (tuple(rr.randrange(n) for _ in range(m)) for _ in range(5000)))
   for d in words:
    r=[ctr(6*d[j]-d[j-1]-d[(j+1)%m],n) for j in range(m)]
    v=sum(3**(m-1-j)*h4*x for j,x in enumerate(r))%h
    counts=0;counts_rev=0
    for start in range(4):
     end=end2=start
     for a,b in zip(r,reversed(r)):
      end=(3*end+h4*a)%4;end2=(3*end2+h4*b)%4
     counts+=int(end==start);counts_rev+=int(end2==start)
    ck(counts==h*(v==0) and counts_rev==counts,'deck cyclic roots/reversal')
    neg|=v!=0
    if sum(3**(m-1-j)*h4*(x%n) for j,x in enumerate(r))%h!=v:fails+=1
    C+=1;rev+=4*m
 ck(neg and fails>100,'signed centered r, not arbitrary residue representative')
 return [C,rev,fails]

def check_consistency():
 c=w=over=0
 for n,eps in [(73,1),(107,2),(131,2),(211,4)]:
  rng=random.Random(93555+n);h4=pow(n,-1,4);samples={}
  # Build all near predecessors of each sampled stored memory. Include
  # all first horizontals for each previous vertical; do not retain them in phi.
  for r in range(750):
   p=rng.randrange(n);a=rng.randrange(n)
   e,f=(rng.randint(-eps,eps) for _ in range(2))
   k,b=(3*p+2*a+e)%n,(4*p+3*a+f)%n
   pset=[pp for pp in range(n) if max(abs(ctr(k-3*pp-2*a,n)),abs(ctr(b-4*pp-3*a,n)))<=eps]
   residues={ctr(b-4*pp-3*a,n)%4 for pp in pset};ck(len(residues)==1 and f%4 in residues,'hidden horizontal gauge well-defined')
   over+=len(pset)>1
   for h,l in itertools.product(range(-eps,eps+1),repeat=2):
    nk,nb=(3*k+2*b+h)%n,(4*k+3*b+l)%n
    rr=ctr(6*b-a-nb,n);ck(rr==-4*e+3*f-l,'true integer identity')
    for s in [0,1,2,3]:
     u=(3*s+h4*rr+h4*l)%4;v=3*(s+h4*f)%4;ck(u==v,'gauge transport');c+=1
    w+=abs(4*p+3*a+f-b)>=n
 ck(over>0 and w,'hidden-source branching and real wraps realized')
 return [c,w,over]

def physical_trace():
 mp.mp.dps=145;out=[]
 for n,t in [(3,'1e-80'),(3,'.031'),(5,'.014')]:
  u,_,q,_=physical(n,mp.mpf(t));U=np.array(u.tolist(),complex);Q=np.array(q.tolist(),complex)
  p=n*n;D=4*n*p;n4=pow(n,-1,4);delta=0 if t=='1e-80' else 1
  L=np.zeros((D,D),complex);V=np.zeros((4,4),complex);L0=np.zeros_like(L);Q0=np.zeros_like(Q)
  for s in range(4):V[3*s%4,s]=1
  for i,j in itertools.product(range(p),repeat=2):
   l,k=divmod(i,n);b,k0=divmod(j,n);core=i==((4*k0+3*b)%n)*n+(3*k0+2*b)%n
   if core:Q0[i,j]=Q[i,j]
   for a in range(n):
    r=ctr(6*b-a-l,n)
    if abs(r)>delta:continue
    for s in range(4):
     idx=(4*(b*p+i)+(3*s+n4*r)%4,4*(a*p+j)+s)
     L[idx]=Q[i,j]
     if core:L0[idx]=Q[i,j]
  # Here deliberately zero-innovation core is used, including moderate-coupling tests.
  truth=np.kron(Q0,V);fast=eigvals(L0);idx=np.argsort(abs(fast));slow=fast[idx[-4*p:]];ss=eigvals(truth)
  rows,cols=linear_sum_assignment(abs(slow[:,None]-ss[None,:]));ck(max(abs(slow[rows]-ss[cols]))<4e-7 and max(abs(fast[idx[:-4*p]]))<4e-7,'actual four-sheet eigenvalue multiplicities')
  scalar=[4*(a*p)+s for a in range(n) for s in range(4)];e=eigvals(L[np.ix_(scalar,scalar)])
  ck(len([y for y in e if abs(y-1)<1e-12])==3 and len([y for y in e if abs(y+1)<1e-12])==1,'scalar copies')
  ct=0
  for m in [1,2,3,4]:
   h=math.gcd(4,3**m-1)
   W={z:math.prod(U[z[j],z[(j+1)%m]] for j in range(m)) for z in itertools.product(range(n),repeat=m)}
   acc=0j
   for d in itertools.product(range(n),repeat=m):
    r=[ctr(6*d[j]-d[j-1]-d[(j+1)%m],n) for j in range(m)]
    if any(abs(a)>delta for a in r) or sum(3**(m-1-j)*n4*a for j,a in enumerate(r))%h:continue
    ct+=len(W);acc+=sum(w*np.conj(W[tuple((x[i]+d[i])%n for i in range(m))]) for x,w in W.items())
   ck(abs(h*acc-np.trace(np.linalg.matrix_power(L,m)))<5e-11,'literal full clean+liftable signed trace')
  out.append([n,t,delta,ct,len(slow),len(fast)-len(slow)])
 return out
def go():
 sha=hashlib.sha256(Path(__file__).with_name('verify_clean_force_transfer_spectral_equivalence.py').read_bytes()).hexdigest();ck(sha=='3c03a1b9f7c1a0fca96979d5cbf76c57efb2f8f7e7b7a57de664ebd572d2fdb9','exact native physical builder')
 return {'result':'PASS','reviewed_source_sha256':'4d9dca3e51a0f4a8ca41fe488db166a804fce1d5674dd173f4456c17041a2613','exact_register_words_states_and_uncentered_negative':check_register_words(),'finite_hidden_predecessor_cocycle_checks_wraps_ambiguous_origins':check_consistency(),'true_and_control_N_tau_cutoff_raw_position_pairs_slow_fast_dimensions':physical_trace(),'scope':'Cyclic/finite/result-specific exact checks and deliberately moderate-coupling stress; not an asymptotic verification by simulation.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
