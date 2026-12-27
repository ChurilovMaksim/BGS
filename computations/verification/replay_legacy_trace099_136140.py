if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
import itertools as it, math
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
import numpy as np
def rk(A,p):
 A=[list(map(lambda x:int(x)%p,r)) for r in A]; i=0
 for j in range(len(A[0])):
  q=next((k for k in range(i,len(A)) if A[k][j]),None)
  if q is None: continue
  A[i],A[q]=A[q],A[i]; v=pow(A[i][j],-1,p); A[i]=[(v*x)%p for x in A[i]]
  for k in range(i+1,len(A)):
   v=A[k][j]; A[k]=[(a-v*b)%p for a,b in zip(A[k],A[i])]
  i+=1
  if i==len(A): break
 return i
def mat(s):
 n=len(s); a=np.zeros((n,n),dtype=int)
 for i,j in enumerate(s):a[i,j]=1
 return a
def long(s):
 return all(s[i]!=i and s[s[i]]!=i for i in range(len(s)))
cnt=Counter()
for p in (3,5,7):
 for n in range(3,7):
  S=tuple(range(1,n))+(0,); P=mat(S)
  for T in it.permutations(range(n)):
   R=P-mat(T)
   for seed in (np.array([[0,1],[-1,0]]),np.array([[1,1],[0,1]])):
    sym=seed[0,0]==0
    if sym and not long(T):continue
    Q=R-R.T if sym else np.kron(R,seed)+np.kron(R.T,seed.T)
    b=1 if sym else 2
    r=rk(Q,p)
    assert (r==0)==(S==T)
    assert (np.any(Q%p,axis=0).reshape(n,b).any(axis=1).sum()<=4*r)
    for i,j in it.combinations(range(n),2):
     # restriction x_j=x_i
     H=np.eye(n,dtype=int)[:,[k for k in range(n) if k!=j]]
     H[j,i]=1
     H=np.kron(H,np.eye(b,dtype=int))
     rr=rk(H.T@Q@H,p)
     assert r-2*b<=rr<=r
     if not np.any(Q[:,i*b:(i+1)*b]%p) or not np.any(Q[:,j*b:(j+1)*b]%p):assert rr==r
     cnt['restriction']+=1
    cnt['symplectic ranks' if sym else 'generic ranks']+=1
# direct exact zero classifications and character sum for TRACE140
for p in (3,5,7,11):
 for n in range(2,6):
  C=mat(tuple((i-1)%n for i in range(n)))
  perms=list(map(mat,it.permutations(range(n))))
  for l in range(1,p):
   A=np.eye(n,dtype=int)-l*C
   zero=sum(not np.any((A@P-Q@A)%p) for P in perms for Q in perms)
   assert zero==(n if l!=p-1 else (2*n if n>=3 else 4)),(p,n,l,zero)
   cnt['momentum zero classes']+=1
print(cnt)
