#!/usr/bin/env python3
"""Independent exact finite pinned-shuffle, restricted hook, and marked chain controls."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations,combinations,product
from fractions import Fraction as Q
import math,random,json
import numpy as np
rng=random.Random(2749)
cnt=dict(mask_sum=0,support_excluded=0,pole_order=0,hook_matrix_orthogonality=0,nonrelative_adverse=0,marked_signed_chain=0,stable_marks=0,cross_cycle_marks=0,global_absolute_adverse=0)
def parity(a):return (-1)**sum(a[i]>a[j]for i in range(len(a))for j in range(i+1,len(a)))
def sub(p,A):
 ss=tuple(i for i in range(len(p))if (A>>i)&1)
 out=tuple(p[i] for i in ss)
 return 0 if set(ss)!=set(out)else(-1)**len(ss)*parity(out)
def compose(p,r):return tuple(p[i]for i in r)
def det(M):
 n=len(M)
 if n==0:return 1
 return sum(parity(p)*math.prod(M[i][p[i]]for i in range(n))for p in permutations(range(n)))
def rho(p,t):
 k=len(p);r=k-1
 # sum-zero basis e_i−e_last and coefficients in first k−1 coords.
 A=[[int(p[j]==i)-int(p[-1]==i)for j in range(r)]for i in range(r)]
 inds=list(combinations(range(r),t))
 return np.array([det([[A[i][j]for j in cols]for i in rows])for rows in inds for cols in inds],dtype=np.int64)
for k in range(3,7):
 pp=list(permutations(range(k)));mask=list(range(1<<k));allsub={p:[sub(p,a)for a in mask] for p in pp}
 for trial in range(12):
  pi=rng.choice(pp);sigma0=rng.choice(pp);e=trial%min(k,4)
  I=rng.sample(range(k),e);J=set(sigma0[i]for i in I)
  comp=[p for p in pp if all(p[i]==sigma0[i]for i in I)]
  coeff=sum((np.outer(allsub[p],allsub[compose(p,pi)])for p in comp),np.zeros((1<<k,1<<k),dtype=np.int64))
  jm=sum(1<<j for j in J)
  for A,B in product(mask,repeat=2):
   a=A&~B;b=B&~A
   if (a&~jm).bit_count()>1 or (b&~jm).bit_count()>1:
    assert coeff[A,B]==0;cnt['support_excluded']+=1
   if coeff[A,B]:
    assert max(a.bit_count()-1,0)+max(b.bit_count()-1,0)<=e
    cnt['pole_order']+=1
   cnt['mask_sum']+=1
  if k<=5 and e<=k-2:
   rr={p:[rho(p,t)for t in range(k)]for p in set(comp+ [compose(p,pi)for p in comp])}
   for t,s in product(range(k),repeat=2):
    if abs(t-s)<=e:continue
    M=sum((np.outer(rr[p][t],rr[compose(p,pi)][s])for p in comp),np.zeros((len(rr[comp[0]][t]),len(rr[comp[0]][s])),dtype=np.int64))
    assert not M.any();cnt['hook_matrix_orthogonality']+=M.size
# Explicit nonrelative sign weight makes the e=0 exclusion false.
k=4;pp=list(permutations(range(k)));A=3;B=0
assert sum(sub(p,A)*sub(p,B)for p in pp)==0
assert sum(sub(p,A)*sub(p,A)*sub(p,B)for p in pp)>0
cnt['nonrelative_adverse']+=1
# Exact normalized Walsh chart K=4. Integral of T*T' over one stable
# row is 4 delta_{uv}; stable marks leave rank-one rows of size 4.
M=4;K=M
H=np.array([[(-1)**((i&j).bit_count()) for j in range(M)]for i in range(M)],dtype=np.int64)
T=2*H;assert np.array_equal(T@T.T,M*M*np.eye(M,dtype=np.int64))
def raw_cycle(q):
 dims=(M,)*(2*q);arr=np.ones(dims,dtype=np.int64)
 for i in range(q):
  ii=np.arange(M).reshape([M if a==i else 1 for a in range(2*q)])
  jj=np.arange(M).reshape([M if a==(i+1)%q else 1 for a in range(2*q)])
  ss=np.arange(M).reshape([M if a==q+i else 1 for a in range(2*q)])
  arr=arr*T[ii,ss]*T[jj,ss]
 return arr
def partial(arr,marks):
 axes=tuple(i for i in range(arr.ndim)if i not in marks)
 return arr.sum(axis=axes,dtype=np.int64) if axes else arr
for q in (2,3,4):
 base=raw_cycle(q)
 exact_unmarked=Q(int(base.sum()),M**(2*q))
 assert exact_unmarked==M
 assert Q(int(np.abs(base).sum()),M**(2*q))==M**q
 cnt['global_absolute_adverse']+=1
 for marks0 in range(1,1<<(2*q)):
  marks=[i for i in range(2*q)if marks0&(1<<i)]
  if len(marks)>3:continue
  # Coordinate multipliers and optional stable anchor factor independent
  # of the mark; all values are 0 or 1, so op contractions.
  arr=base.copy()
  for i in range(2*q):
   if rng.random()<.35:
    gate=np.array([rng.randrange(2)for _ in range(M)],dtype=np.int64)
    arr=arr*gate.reshape([M if t==i else 1 for t in range(2*q)])
  rest=partial(arr,marks)
  worst=Q(int(np.abs(rest).sum()),M**(2*q)) # choose E=sign(rest) only AFTER partial integration
  l=sum(i<q for i in marks);h=len(marks)-l
  assert worst<=K**(l+3*h);cnt['marked_signed_chain']+=1
  if h:cnt['stable_marks']+=1
# Arbitrary mark coupling between two touched cycles; solve worst absolute
# signed sum by the sign of the partially integrated product tensor.
for t1,t2 in product((0,1,2,3),repeat=2):
 r1=partial(raw_cycle(2),[t1]);r2=partial(raw_cycle(2),[t2])
 vv=np.outer(r1,r2);norm=Q(int(np.abs(vv).sum()),M**8)
 l=int(t1<2)+int(t2<2);h=2-l
 assert norm<=K**(l+3*h)
 cnt['cross_cycle_marks']+=1
print(json.dumps(dict(counts=cnt,scope='exact finite pinned arrow and Walsh marked-chain controls; no global marked permutation pressure or physical local decomposition',status='PASS'),sort_keys=True))
