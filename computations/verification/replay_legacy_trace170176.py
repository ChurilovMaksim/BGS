if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import factorial
import numpy as np
T=[2,6]
for j in range(2,130):T.append(6*T[-1]-T[-2])
A=[0,1];B=[1,0]
for j in range(2,65):A.append(6*A[-1]-A[-2]);B.append(6*B[-1]-B[-2])
cnt=0
for m in range(3,62,2):
 h=__import__('math').isqrt((T[m]-2)//4)
 assert 4*h*h==T[m]-2
 bad=0
 for d in range((m-1)//2+1):
  for a,b in product(range(-18,19),repeat=2):
   if (d==0 and a+b==0) or (d>0 and a==b==0):continue
   bad+= (a+b*B[d])%h==0 and (b*A[d])%h==0
   cnt+=1
 assert (bad==0)==(m>=5)
 if m>=9: assert 324*(2+T[(m-1)//2])<h*h
print('short relation boxes',cnt)
for m in (3,5,7,9):
 h=__import__('math').isqrt((T[m]-2)//4);total=0;E=0;diag=0;par=0
 for aa in range(0,h,32):
  a,b=np.meshgrid(np.arange(aa,min(aa+32,h),dtype=np.int64),np.arange(h,dtype=np.int64),indexing='ij');a=a.ravel();b=b.ravel()
  w=[a,b]
  for _ in range(m):w.append((6*w[-1]-w[-2])%h)
  assert np.array_equal(w[-2],a) and np.array_equal(w[-1],b)
  Z=np.stack(w[:-2],axis=1);stab=np.zeros(len(Z),dtype=np.int64); parity=np.zeros(len(Z),dtype=bool)
  for j in range(m):
   for Y in (np.roll(Z,j,axis=1),np.roll(Z[:,::-1],j,axis=1)):
    stab+=(Z==Y).all(axis=1);parity|=((Z+Y)%h==0).all(axis=1)
  assert np.all((2*m)%stab==0);sz=2*m//stab
  diag+=sz.sum();par+=parity.sum()
  E+=(2*m-np.where(parity,0,sz)).sum();total+=len(Z)
 assert total==h*h and E<=4*m*m*h
 print('parity',m,h,'Bsym',F(int(diag),h*h),'overlap',par,'max error',F(int(E),h*h),'bound',F(4*m*m,h))
# exact conditional M_k formula for arbitrary finite weights
def weakcomp(k,n):
 if n==1:yield (k,);return
 for i in range(k+1):
  for rest in weakcomp(k-i,n-1):yield (i,)+rest
for weights in [(F(1),F(1),F(1)),(F(1,7),F(2,3),F(4,5)),tuple(F(i+1,11) for i in range(8))]:
 B=sum(weights);mx=max(weights)
 for k in range(1,7):
  M=sum(F(factorial(k),__import__('math').prod(factorial(x) for x in a))**2*__import__('math').prod(w**p for w,p in zip(weights,a)) for a in weakcomp(k,len(weights)))
  assert factorial(k)*B**k*(1-k*k*mx/B)<=M<=factorial(k)*B**k
print('moment weights 18 exact rational boxes')
