if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from itertools import permutations,combinations,product
from collections import Counter
from math import prod
import json, random
import numpy as np
import numpy.linalg as la
A='2012dee2004b871a4c38f68dd246960dd651672a37ad79ac85d6481dbeb051ac';B='6641437c19df6f41e18dcca9d2d7c7741f5786d36490098c00d3d1ea39c1ae2f'
def perm_sign(x):return (-1)**sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))
def detcoef(s,A):
 return 0 if set(s[i] for i in A)!=set(A) else (-1)**len(A)*perm_sign(tuple(s[i] for i in A))
def mat(p):
 n=len(p);M=np.zeros((n,n));M[np.arange(n),p]=1;return M

def wedge(M,t):
 if t==0:return np.ones((1,1))
 subs=list(combinations(range(len(M)),t));return np.array([[la.det(M[np.ix_(X,Y)]) for Y in subs] for X in subs])

def main():
 p=Path(__file__).resolve().parents[2];assert sha256((p/'mathematics/fixed-map/general_sparse_arrow_fermionic_exclusion_and_noncommon_pole_bound.md').read_bytes()).hexdigest()==A and sha256((p/'evidence/research/dirac_20270101_native_frontier_2749_2759/raw/sparse_local_defect_signed_cycle_network_bound.md').read_bytes()).hexdigest()==B
 r=random.Random(20270101);rng=np.random.default_rng(20270101);c=Counter();errors=Counter()
 for n in (3,4,5,6):
  perms=list(permutations(range(n)));subs=[tuple(j for j in range(n) if m&(1<<j)) for m in range(1<<n)];sets=[set(x) for x in subs];D={s:np.array([detcoef(s,A) for A in subs],dtype=int) for s in perms};Q=la.qr(np.eye(n)[:,:-1]-np.eye(n)[:,-1,None])[0];hook={s:[wedge(Q.T@mat(s)@Q,t) for t in range(n)] for s in perms} if n<=5 else None
  for _ in range(15):
   pi=r.choice(perms);sigma0=r.choice(perms);e=r.randrange(n-1);I=r.sample(range(n),e);J={sigma0[i] for i in I};completions=[s for s in perms if all(s[i]==sigma0[i] for i in I)];coeff=np.zeros((1<<n,1<<n),int)
   for s in completions:tau=tuple(s[pi[i]] for i in range(n));coeff+=D[s][:,None]*D[tau][None,:]
   for i,AA in enumerate(sets):
    for j,BB in enumerate(sets):
     a=len(AA-BB);b=len(BB-AA)
     if len((AA-BB)-J)>1 or len((BB-AA)-J)>1:assert coeff[i,j]==0;c['exact_sparse_arrow_sign_reversal']+=1
     if coeff[i,j]:assert max(a-1,0)+max(b-1,0)<=e;c['exact_noncommon_poles']+=1
   if hook:
    x=rng.uniform(.2,.8,n);y=rng.uniform(.2,.8,n);u=np.ones(n)/np.sqrt(n)
    def Ms(d):
     C=Q.T@np.diag(d)@Q;b=Q.T@np.diag(d)@u;c=u@np.diag(d)@u;S=C-np.outer(b,b)/c;return [wedge(C,t)-c*wedge(S,t) for t in range(n)]
    Mx=Ms(x);My=Ms(y);acc=np.zeros((n,n))
    for s in completions:
     tau=tuple(s[pi[i]] for i in range(n));a=np.array([np.trace(Mx[t]@hook[s][t]) for t in range(n)]);b=np.array([np.trace(My[t]@hook[tau][t]) for t in range(n)]);acc+=np.outer(a,b)
    for t in range(n):
     for s in range(n):
      if abs(t-s)>e:err=abs(acc[t,s]/len(completions));errors['restricted_hook_orthogonality']=max(errors['restricted_hook_orthogonality'],err);assert err<7e-13;c['restricted_hook_exact_kill']+=1
 # signed discrete kernel chain with fixed endpoint marks; compare actual product to explicit all interior sum.
 for n in (5,8,11):
  for k in (3,4,5):
   T=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(6*np.sqrt(n));M=T@T.conj().T;op=la.norm(M,2);R=max(la.norm(z) for z in M)
   for _ in range(6):
    masks=[np.diag(rng.choice((0.,1.),n)) for i in range(k-1)];A0=M.copy()
    for mask in masks:A0=A0@mask@M
    ub=R*R*op**(k-2);assert max(abs(A0.ravel()))<=ub+1e-13;c['pointwise_marked_chain_bound']+=n*n
    a,b=r.randrange(n),r.randrange(n);val=0j
    for seq in product(range(n),repeat=k-1):
     t=(a,)+seq+(b,);term=prod(M[t[i],t[i+1]] for i in range(k));term*=prod(masks[i][t[i+1],t[i+1]] for i in range(k-1));val+=term
    err=abs(A0[a,b]-val);assert err<1e-13;errors['signed_path_combine_first']=max(errors['signed_path_combine_first'],err);c['explicit_signed_chain_sum']+=1
 print(json.dumps({'status':'PASS','arrow_source':A,'network_source':B,'counts':dict(c),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
