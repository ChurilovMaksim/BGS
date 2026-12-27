if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
import numpy as np
from sympy import Matrix
from math import gcd
from fractions import Fraction
from itertools import product
for m in (8,9):
 C=Matrix(m,m,lambda i,j:int((j-i)%m==1));H=6*Matrix.eye(m)-C-C.T
 D=int(H.det());d=D//gcd(D,*map(int,H.adjugate()))
 rad=[]
 for a,b in product(range(4),repeat=2):
  w=[(a+j*(b-a))%4 for j in range(m)]
  if m*(b-a)%4==0:
   h=H*Matrix(w);assert all(x%4==0 for x in h)
   rad.append((np.asarray(w,dtype='int64'),np.asarray([int(x//4) for x in h],dtype='int64')))
 cnt=sup=tot=0
 for aa in range(0,d,32):
  a,b=np.meshgrid(np.arange(aa,min(aa+32,d),dtype='int64'),np.arange(d,dtype='int64'),indexing='ij')
  a=a.ravel();b=b.ravel();w=[a,b]
  for _ in range(m):w.append((6*w[-1]-w[-2])%d)
  filt=(w[-2]==a)&(w[-1]==b);cnt+=filt.sum()
  Z=np.stack(w[:-2],axis=1)[filt]
  mask=np.ones(len(Z),dtype=bool)
  for y,h in rad:mask&=((d*np.dot(y,h)-2*(Z@h))%(2*d)==0)
  Z=Z[mask];sup+=len(Z);stab=np.zeros(len(Z),dtype='int64')
  for j in range(m):
   stab+=(np.roll(Z,j,axis=1)==Z).all(axis=1)
   stab+=(np.roll(Z[:,::-1],j,axis=1)==Z).all(axis=1)
  assert np.all((2*m)%stab==0)
  tot+=(2*m//stab).sum()
 assert cnt==D and sup*len(rad)==D
 print(m,D,d,sup,Fraction(int(tot),int(sup)),float(Fraction(int(tot),int(sup))),flush=True)
